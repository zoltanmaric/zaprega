"""Project manual weekly reset decisions at a constant observed usage rate."""

from collections.abc import Sequence
from typing import Literal, TypedDict


class ResetSuggestion(TypedDict):
    """Deadline or estimated depletion time for a manually redeemed weekly refill."""

    expiresAt: int
    checkAt: int
    reason: Literal["depletion", "beforeExpiry", "checkEligibility"]


class ResetPlan(TypedDict):
    """Manual refill checks and the first projected shortfall if they succeed."""

    suggestions: list[ResetSuggestion]
    unfundedDepletionAt: int | None


def depletion_time(now: float, remaining: float, points_per_hour: float | None) -> float | None:
    """An empty balance is depleted even when no burn rate can be measured."""
    if remaining == 0:
        return now
    if not points_per_hour:
        return None
    return now + remaining * 3600 / points_per_hour


def plan_weekly_resets(
    *, now: float, remaining: float, refresh_at: int, points_per_hour: float | None,
    expiries: Sequence[int],
) -> ResetPlan:
    """Spend earliest-expiring credits within the active weekly window. Times are Unix seconds."""
    balance_at = now
    refresh = float(refresh_at)
    suggestions: list[ResetSuggestion] = []
    for expiry in sorted(expiry for expiry in expiries if expiry > now):
        if expiry >= refresh:
            break
        empty_at = depletion_time(balance_at, remaining, points_per_hour)
        reason: Literal["depletion", "beforeExpiry"]
        if empty_at is not None and empty_at < expiry:
            check = empty_at
            reason = "depletion"
        else:
            check = float(expiry)
            reason = "beforeExpiry"
        suggestion = ResetSuggestion(expiresAt=expiry, checkAt=int(check), reason=reason)
        suggestions.append(suggestion)

        if points_per_hour is None and remaining > 0:
            # Show the first deadline; later eligibility depends on unobserved usage.
            break
        spent = (check - balance_at) * (points_per_hour or 0) / 3600
        if remaining - spent >= 80:
            suggestion["reason"] = "checkEligibility"
            continue
        remaining = 100
        balance_at = check
        refresh = check + 7 * 86400
        if points_per_hour is None:
            break

    empty_at = depletion_time(balance_at, remaining, points_per_hour)
    return ResetPlan(
        suggestions=suggestions,
        unfundedDepletionAt=int(empty_at) if empty_at is not None and empty_at < refresh else None,
    )
