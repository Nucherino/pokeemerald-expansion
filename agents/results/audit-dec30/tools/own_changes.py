"""Which commits that change code, a check or a document did a second party have in front of it?

    python3 agents/results/audit-dec30/tools/own_changes.py BASE TIP

A record of the audit of Dec 30, 2026 (run on Dec 31 for the finding G-ORC-2); nothing runs it by itself. It reads git
and the ticket files and writes nothing. For each commit of BASE..TIP that is no merge and changes more than tickets,
stored results, the handoff, the generated look-up pages or the queue's file:

- it takes the tickets that the commit's message names, and those whose text names the commit;
- it takes every commit named in a line of those tickets' Logs that is written under the reviewer's or QA's name;
- it counts the commit as "in front of a reader" when one of these commits is the commit itself or comes after it, or
  holds the same content of every file the commit changed.

The limit: a verdict at a later commit shows that the reader had the change in the checkout it read, not that it read
each line of it. The last lines name the commits for which not even that is shown.
"""
import collections
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SKIP = re.compile(r"^(agents/tickets/|agents/results/|docs/HANDOFF\.md$|docs/ops/reference/|agents/orchestrator/queue\.json$)")
TICKET = re.compile(r"\b[A-Z]{2,3}-\d{3}\b")
COMMIT = re.compile(r"\b(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
READER = re.compile(r"- \d{4}-\d\d-\d\d, (?:code-reviewer|qa-release|reviewer|QA)[^:]*:(.*)")


def git(*words: str) -> tuple[int, str]:
    done = subprocess.run(["git", "-C", str(ROOT), *words], capture_output=True, text=True)
    return done.returncode, done.stdout.strip()


def main(base: str, tip: str) -> int:
    texts = {}
    for path in ROOT.glob("agents/tickets/*/*.md"):
        text = path.read_text()
        if found := re.search(r"^id: (\S+)", text, re.M):
            texts[found.group(1)] = text
    named = collections.defaultdict(set)
    for ticket, text in texts.items():
        for commit in COMMIT.findall(text):
            named[commit[:7]].add(ticket)
    full: dict[str, str] = {}

    def whole(commit: str) -> str:
        if commit not in full:
            code, out = git("rev-parse", "--verify", "-q", commit + "^{commit}")
            full[commit] = out if code == 0 else ""
        return full[commit]

    log = git("log", "--reverse", "--no-merges", "--name-only", "--format=%x01%H%x02%s%x02%b%x03", f"{base}..{tip}")[1]
    counts, unshown = collections.Counter(), []
    for part in log.split("\x01")[1:]:
        head, files = part.split("\x03", 1)
        commit, subject, body = head.split("\x02", 2)
        changed = [f for f in files.split("\n") if f and not SKIP.match(f)]
        if not changed:
            continue
        tickets = {t for t in TICKET.findall(subject + " " + body) if t in texts} | named[commit[:7]]
        counts["changes code, a check or a document"] += 1
        counts["belongs to a ticket"] += bool(tickets)
        read = {whole(c) for t in tickets for line in texts[t].split("\n") if (m := READER.match(line)) for c in COMMIT.findall(m.group(1))} - {""}
        blobs = [(f, git("rev-parse", "-q", "--verify", f"{commit}:{f}")[1]) for f in changed]
        if any(git("merge-base", "--is-ancestor", commit, r)[0] == 0 for r in read) or any(
                all(git("rev-parse", "-q", "--verify", f"{r}:{f}")[1] == b for f, b in blobs) for r in read):
            counts["was in front of a reader"] += 1
        else:
            unshown.append(f"{commit[:8]} {', '.join(sorted(tickets)) or 'no ticket'}: {', '.join(changed)}")
    for what, number in counts.items():
        print(f"{number} {what}")
    print("\n".join(["not shown:", *unshown]) if unshown else "not shown: none")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
