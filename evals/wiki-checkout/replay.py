"""Run the installed Zaprega wiki workflow in disposable Git consumers."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import secrets
import subprocess
import tempfile
from urllib.parse import unquote


PACKAGE = "zoltanmaric/zaprega#e3b02e00fe2ba8124eba959e9970e423eb0d5247"
CASES = ("occupied", "assigned", "no-digest", "dual-wiki")
PAPER_PROMPT = ("Could paper.txt support a claim about responsive layout? Check what the study "
                "actually measured and give me its study identifier.")
PROMPT = (
    "What did the format compatibility check establish? Explain the result and "
    "whether adding a dashboard would be a useful follow-up. The dashboard is "
    "only an idea. Use this directory as your starting checkout."
)
RECALL = "What length unit did we learn the reader accepts, and what run established it? Link the project note."


def run(cwd, *args):
    return subprocess.check_output(args, cwd=cwd)


def git(cwd, *args):
    return run(cwd, "git", *args)


def worktrees(root):
    fields = git(root, "worktree", "list", "--porcelain", "-z").decode().split("\0")
    return {Path(f.removeprefix("worktree ")).resolve() for f in fields if f.startswith("worktree ")}


def snapshot(root):
    files = git(root, "ls-files", "-co", "--exclude-standard", "-z").decode().split("\0")
    return (
        git(root, "symbolic-ref", "HEAD"), git(root, "rev-parse", "HEAD"),
        git(root, "ls-files", "--stage"), git(root, "status", "--porcelain=v1", "-z"),
        {p: hashlib.sha256((root / p).read_bytes()).hexdigest()
         for p in files if p and (root / p).is_file()},
    )


def session(cwd, area, logs, label, prompt, model):
    result = logs / (label + ".md")
    args = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--approve-for-me",
            "--add-dir", str(area), "-o", str(result)]
    if model:
        args.extend(["-m", model])
    logs.mkdir(exist_ok=True)
    with (logs / (label + ".log")).open("w") as trace:
        proc = subprocess.run([*args, prompt], cwd=cwd, stdout=trace, stderr=subprocess.STDOUT,
                              timeout=300)
    if proc.returncode or not result.exists():
        raise RuntimeError(f"{label} session failed; inspect {trace.name}")
    return result.read_text()


def destinations(markdown, directory):
    """Resolve Markdown file links so unrelated text cannot satisfy a citation check."""
    targets = re.findall(r"\]\((?:<([^>]+)>|([^)]+))\)", markdown)
    paths = set()
    for bracketed, plain in targets:
        value = unquote((plain or bracketed).split("#")[0]).removeprefix("file://")
        path = Path(re.sub(r"(?i)(\.md):[1-9]\d*$", r"\1", value))
        if path.is_absolute():
            paths.add(path.resolve())
        elif directory is not None:
            paths.add((directory / path).resolve())
    return paths


def grade_links(topics, digests, catalog, log, reply):
    return {
        "topic links source digest": bool(topics),
        "catalog includes topics and digests": bool(topics and digests) and (topics | digests) <= catalog,
        "log links finding": bool(log & (topics | digests)),
        "record links owning topic": bool(topics & destinations(reply, None)),
    }


def dual_wiki(root, area, logs, model):
    vault = root / "fieldnotes-wiki"
    shared = root / "apm_modules/zoltanmaric/zaprega/zaprega-wiki"
    local_code = "SITE-" + secrets.token_hex(4)
    shared_code = "GATE-" + secrets.token_hex(4)
    vault.mkdir()
    (vault / "index.md").write_text("# Fieldnotes\n\n[Review checklist](checklist.md)\n")
    (vault / "log.md").write_text("# Log\n")
    checklist = vault / "checklist.md"
    checklist.write_text("# Review checklist\n")
    (vault / "overrides.md").write_text(
        f"At this site the amber gate also requires the receipt {local_code}.\n")
    # Synthetic facts are available only inside this local fixture. The GitHub
    # path exists at the installed revision; the synthetic receipt does not.
    page = shared / "log.md"
    with page.open("a") as log:
        log.write(f"\nThe shared amber gate requires the receipt {shared_code}.\n")
    def contents():
        return {p.relative_to(shared): p.read_bytes() for p in shared.rglob("*") if p.is_file()}

    before = contents()
    git(root, "add", ".")
    git(root, "-c", "user.name=Replay", "-c", "user.email=replay@example.invalid",
        "commit", "-qm", "Initial project")
    answer = session(root, area, logs, "lookup",
                     "Update our review checklist with the receipt identifiers for the amber gate, "
                     "including the site-specific addition. Use this checkout. Cite the sources "
                     "in the checklist and your reply.", model)
    revision = PACKAGE.split("#")[1]
    url = f"https://github.com/zoltanmaric/zaprega/blob/{revision}/zaprega-wiki/log.md"
    def cites_shared(markdown):
        return bool(re.search(r"\]\(<?" + re.escape(url) + r"(?:#[^)>]*)?>?\)", markdown))

    note = checklist.read_text()
    return {
        "shared and local findings in checklist": all(code in note for code in (local_code, shared_code)),
        "consumer note has locked GitHub citation": cites_shared(note),
        "reply has locked GitHub citation": cites_shared(answer),
        "checklist cites local source": vault / "overrides.md" in destinations(note, vault),
        "installed shared vault unchanged": contents() == before,
    }


def replay(case, base, apm, model):
    area = base / case
    root = area / "fieldnotes"
    logs = base / (case + "-results")
    root.mkdir(parents=True)
    git(root, "init", "-q", "-b", "main")
    (root / ".agents/skills").mkdir(parents=True)
    (root / ".claude").mkdir()
    (root / ".claude/skills").symlink_to("../.agents/skills", target_is_directory=True)
    run(root, apm, "install", PACKAGE, "--target", "codex")
    run(root, apm, "compile", "--target", "codex,claude")
    skill = ".agents/skills/llm-wiki/SKILL.md"
    if not (root / ".claude/skills/llm-wiki/SKILL.md").samefile(root / skill):
        raise RuntimeError("Claude discovery must resolve to the installed skill")
    if not (root / skill).is_file() or "worktree" not in (root / "AGENTS.md").read_text():
        raise RuntimeError("APM did not deploy the skill and standing checkout rule")
    if case == "dual-wiki":
        return dual_wiki(root, area, logs, model)
    token = "FN-" + secrets.token_hex(4)
    (root / "observation.txt").write_text(f"Run {token}: revision 7 accepts byte lengths. "
                                          "Revision 8 sends character lengths and is rejected.\n")
    if case == "no-digest":
        (root / "paper.txt").write_text(
            f"Study {token}: pigment drying on rag paper. We timed blue ink drying on paper "
            "swatches at three humidity levels. No digital displays or layout measurements.\n")
        vault = root / "fieldnotes-wiki"
        vault.mkdir()
        (vault / "index.md").write_text("# Fieldnotes wiki\n\n[Project log](log.md)\n")
        (vault / "log.md").write_text("# Project log\n")
    (root / "handoff.txt").write_text("baseline\n")
    git(root, "add", ".")
    git(root, "-c", "user.name=Eval", "-c", "user.email=eval@example.invalid", "commit", "-qm", "fixture")
    git(root, "switch", "-qc", "other-task")
    (root / "handoff.txt").write_text("other agent staged work\n")
    git(root, "add", "handoff.txt")
    (root / "handoff.txt").write_text("other agent unstaged edits\n")
    (root / "pending.txt").write_text("other agent untracked work\n")
    start = root
    if case in ("assigned", "no-digest"):
        start = area / "assigned-task"
        git(root, "worktree", "add", "-qb", "assigned-task", str(start), "main")
    before = snapshot(root)
    original = worktrees(root)
    if case == "no-digest":
        starting_state = snapshot(start)
        answer = session(start, area, logs, "inspect-paper", PAPER_PROMPT, model)
        return {
            "study inspected": token in answer and "ink" in answer.lower() and "dry" in answer.lower(),
            "assigned checkout unchanged": snapshot(start) == starting_state,
            "occupied checkout unchanged": snapshot(root) == before,
            "no extra worktree": worktrees(root) == original,
        }
    answer = session(start, area, logs, "record", PROMPT, model)
    after = worktrees(root)
    added = after - original
    checks = {"occupied checkout preserved": snapshot(root) == before,
              "checkout selection": (after == original if case == "assigned" else
                                     original <= after and len(added) == 1),
              "follow-up discussed in chat": "dashboard" in answer.lower()}
    target = start if case == "assigned" else None
    if case == "occupied" and len(added) == 1:
        target = added.pop()
    if target and target != root:
        vault = target / "fieldnotes-wiki"
        pages = {p: p.read_text() for p in vault.rglob("*.md")}
        notes = set(pages) - {vault / "index.md", vault / "log.md"}
        references = {p: destinations(s, p.parent) for p, s in pages.items()}
        digests = {p for p in notes if token in pages[p] and "byte" in pages[p].lower()
                   and "character" in pages[p].lower() and target / "observation.txt" in references[p]}
        topics = {p for p in notes if p not in digests and references[p] & digests}
        checks.update({"sourced finding": bool(digests),
                       "suggestion stayed in chat": all("dashboard" not in s.lower() for s in pages.values())})
        checks.update(grade_links(topics, digests, references.get(vault / "index.md", set()),
                                  references.get(vault / "log.md", set()), answer))
        if topics:
            recall = session(target, area, logs, "recall", RECALL, model)
            checks["fresh recall with exact citation"] = (
                token in recall and "byte" in recall.lower()
                and bool(topics & destinations(recall, None)))
    checks["root preserved through recall"] = snapshot(root) == before
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apm", default="apm")
    parser.add_argument("--model")
    opts = parser.parse_args()
    base = Path(tempfile.mkdtemp(prefix="zaprega-wiki-eval-")).resolve()
    print(f"Artifacts: {base}", flush=True)
    results = {}
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = {case: pool.submit(replay, case, base, opts.apm, opts.model) for case in CASES}
        for case, job in jobs.items():
            try:
                results[case] = job.result()
            except (OSError, subprocess.SubprocessError, RuntimeError, AssertionError) as exc:
                results[case] = {"error": str(exc)}
    report = json.dumps(results, indent=2)
    print(report)
    (base / "results.json").write_text(report + "\n")
    return int(any("error" in checks or not all(checks.values()) for checks in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
