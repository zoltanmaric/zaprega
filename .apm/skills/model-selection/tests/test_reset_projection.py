"""Weekly quota scenarios and comparisons with a minute-by-minute spending model."""

from datetime import datetime, timedelta, timezone
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from quota import TimedUsage, recent_pace
from reset_projection import plan_weekly_resets

HOUR = 3600
DAY = 24 * HOUR
NOW = int(datetime(2026, 12, 1, 11, 30, tzinfo=timezone.utc).timestamp())


def project(balance, pace, deadlines, refresh=5 * DAY):
    return plan_weekly_resets(
        now=NOW, remaining=balance, points_per_hour=pace, refresh_at=NOW + refresh,
        expiries=[NOW + offset for offset in deadlines],
    )


class WeeklyResetTest(unittest.TestCase):
    def test_fast_work_can_use_both_credits_before_their_expiries(self):
        plan = project(14, 5.3, [11 * HOUR, 29 * HOUR])
        first, second = plan["suggestions"]
        # Spend 14 points, refill, then spend another 100. No pacing to expiry.
        self.assertEqual([first["reason"], second["reason"]], ["depletion", "depletion"])
        self.assertEqual(first["checkAt"], NOW + int(14 / 5.3 * HOUR))
        self.assertEqual(second["checkAt"], NOW + int(114 / 5.3 * HOUR))

    def test_slow_work_forfeits_the_balance_left_at_expiry(self):
        plan = project(4, 2, [11 * HOUR, 29 * HOUR])
        self.assertEqual([s["checkAt"] - NOW for s in plan["suggestions"]], [2 * HOUR, 29 * HOUR])
        self.assertEqual(plan["suggestions"][1]["reason"], "beforeExpiry")
        self.assertEqual(plan["unfundedDepletionAt"], NOW + 79 * HOUR)

    def test_unmeasured_idle_or_empty(self):
        for rate in [None, 0]:
            self.assertIsNone(project(10, rate, [])["unfundedDepletionAt"])
            self.assertEqual(project(0, rate, [])["unfundedDepletionAt"], NOW)
            plan = project(0, rate, [HOUR])
            self.assertEqual(plan["suggestions"][0]["checkAt"], NOW)
            self.assertIsNone(plan["unfundedDepletionAt"])
        self.assertEqual(project(90, 0, [HOUR])["suggestions"][0]["reason"], "checkEligibility")

    def test_exact_eligibility_and_scheduled_refresh_boundaries(self):
        for balance, reason in [(85, "checkEligibility"), (84, "beforeExpiry")]:
            with self.subTest(balance=balance):
                plan = project(balance, 5, [HOUR])
                self.assertEqual(plan["suggestions"][0]["reason"], reason)
        # Ten points last exactly until the automatic refresh; there is no gap.
        plan = project(10, 5, [0, 2 * HOUR], refresh=2 * HOUR)
        self.assertEqual(plan, {"suggestions": [], "unfundedDepletionAt": None})

    def test_coincident_expiries_cannot_fund_two_refills_at_the_same_instant(self):
        plan = project(50, 5, [HOUR, HOUR])
        self.assertEqual([s["reason"] for s in plan["suggestions"]], ["beforeExpiry", "checkEligibility"])
        self.assertEqual(plan["unfundedDepletionAt"], NOW + 21 * HOUR)

    def test_refresh_moves_after_redemption_and_distant_credit_is_reserved(self):
        plan = project(10, 10, [2 * HOUR, 3 * DAY, 20 * DAY], refresh=DAY)
        self.assertEqual([s["expiresAt"] - NOW for s in plan["suggestions"]], [2 * HOUR, 3 * DAY])

    def test_pace_uses_observations_nearest_an_hour_even_after_a_burst(self):
        now = datetime.fromtimestamp(NOW, timezone.utc)
        samples = [TimedUsage(now - timedelta(minutes=m), used) for m, used in
                   [(240, 20), (65, 77), (40, 84), (0, 90)]]
        since, pace = recent_pace(samples)
        self.assertEqual(since, samples[1].at)
        self.assertEqual(pace, 12)
        self.assertEqual(recent_pace(samples[-1:]), (None, None))


def simulate_minutes(balance, rate, deadlines, refresh):
    """Independent oracle: spend integer sixtieths of a point on each minute tick."""
    balance *= 60
    credits = sorted(d for d in deadlines if d > 0)
    actions = []
    minute = 0
    while minute < refresh:
        while credits and credits[0] < refresh and (minute == credits[0] or balance == 0):
            expiry = credits.pop(0)
            reason = "depletion" if minute < expiry else "beforeExpiry"
            if balance >= 80 * 60:
                reason = "checkEligibility"
            else:
                balance = 100 * 60
                refresh = minute + 7 * 24 * 60
            actions.append((expiry, minute, reason))
        if balance == 0:
            return actions, minute
        if not credits and rate == 0:
            break
        balance -= rate
        minute += 1
    return actions, None


class ResetPropertiesTest(unittest.TestCase):
    def test_generated_plans_match_independent_spending_simulation(self):
        cases = random.Random(731)
        for _ in range(500):
            # These rates divide 60: depletion always lands on a whole minute,
            # even after a refill or a skipped credit.
            rate = cases.choice([0, 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60])
            balance = cases.randrange(101)
            refresh = cases.randrange(1, 4 * 24 * 60)
            deadlines = [cases.randrange(-60, 9 * 24 * 60) for _ in range(cases.randrange(7))]
            with self.subTest(balance=balance, rate=rate, refresh=refresh, deadlines=deadlines):
                expected, empty = simulate_minutes(balance, rate, deadlines, refresh)
                plan = project(balance, rate, [d * 60 for d in deadlines], refresh=refresh * 60)
                actual = [((s["expiresAt"] - NOW) / 60, (s["checkAt"] - NOW) / 60, s["reason"])
                          for s in plan["suggestions"]]
                self.assertEqual(actual, expected)
                self.assertEqual(plan["unfundedDepletionAt"], None if empty is None else NOW + empty * 60)
