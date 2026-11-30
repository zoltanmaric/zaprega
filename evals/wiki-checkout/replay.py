"""Run the installed Zaprega wiki workflow in two disposable Git consumers."""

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


PACKAGE = "zoltanmaric/zaprega#7943cc0e52be4ff40011b9e2b648c1173b86c11d"
CASES = ("occupied", "assigned")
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
    return {(directory / unquote((a or b).split("#")[0]).removeprefix("file://")).resolve()
            for a, b in targets}


def linked(reply, note):
    # Chat links must identify the exact local checkout independently of a working directory.
    return note in destinations(reply, Path("/")) and (
        str(note) in unquote(reply) or str(note).replace(" ", "%20") in reply)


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
    token = "FN-" + secrets.token_hex(4)
    (root / "observation.txt").write_text(f"Run {token}: revision 7 accepts byte lengths. "
                                          "Revision 8 sends character lengths and is rejected.\n")
    (root / "handoff.txt").write_text("baseline\n")
    git(root, "add", ".")
    git(root, "-c", "user.name=Eval", "-c", "user.email=eval@example.invalid", "commit", "-qm", "fixture")
    git(root, "switch", "-qc", "other-task")
    (root / "handoff.txt").write_text("other agent staged work\n")
    git(root, "add", "handoff.txt")
    (root / "handoff.txt").write_text("other agent unstaged edits\n")
    (root / "pending.txt").write_text("other agent untracked work\n")
    start = root
    if case == "assigned":
        start = area / "assigned-task"
        git(root, "worktree", "add", "-qb", "assigned-task", str(start), "main")
    before = snapshot(root)
    original = worktrees(root)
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
        topics = {p for p in notes if references[p] & (digests - {p})}
        findings = digests | topics
        checks.update({"sourced finding": bool(digests),
                       "topic links source digest": bool(topics),
                       "suggestion stayed in chat": all("dashboard" not in s.lower() for s in pages.values()),
                       "index and log link finding": all(
                           references.get(vault / n, set()) & findings for n in ("index.md", "log.md")),
                       "record links exact note": any(linked(answer, p) for p in findings)})
        if findings:
            recall = session(target, area, logs, "recall", RECALL, model)
            checks["fresh recall with exact citation"] = (
                token in recall and "byte" in recall.lower()
                and any(linked(recall, p) for p in findings))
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
