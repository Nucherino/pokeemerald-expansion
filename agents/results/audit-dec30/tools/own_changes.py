"""Which commits that change code, a check or a document did a second party have in front of it?

    python3 agents/results/audit-dec30/tools/own_changes.py BASE TIP

A record of the audit of Dec 30, 2026 (run on Dec 31 for the finding G-ORC-2); nothing runs it by itself. It reads git
and the ticket files and writes nothing. For each commit of BASE..TIP that is no merge and changes more than tickets,
the folder `agents/results/` (stored results, and the audit's own pages and scripts, this one among them), the handoff,
the generated look-up pages or the queue's file:

- its tickets are those that its message names; where the message names none, those whose text names the commit;
- a reader's line is a line of a ticket's Log under the reviewer's or QA's name, whatever its verdict. It is about the
  commit its verdict names; a line without a verdict in that form (most are older than the form) is about every commit
  it names, also in passing;
- the commit counts as "in front of a reader" when a reader's line of any ticket is about the commit itself, or when
  one of its own tickets is about a later commit that contains it, or about a commit where every file it changed has
  the same content. A file it deleted counts only in the first two ways.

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
VERDICT = re.compile(r"\s*verdict [a-z-]+ for commit ([0-9a-f]{40}):")


def git(*words: str) -> tuple[int, str]:
    done = subprocess.run(["git", "-C", str(ROOT), *words], capture_output=True, text=True, check=False)
    return done.returncode, done.stdout.strip()


def about(text: str) -> list[str]:
    """The commits that the readers' lines of a ticket are about."""
    found = []
    for line in text.split("\n"):
        if said := READER.match(line):
            verdict = VERDICT.match(said.group(1))
            found += [verdict.group(1)] if verdict else COMMIT.findall(said.group(1))
    return found


def main(base: str, tip: str) -> int:
    texts = {}
    for path in ROOT.glob("agents/tickets/*/*.md"):
        text = path.read_text()
        if found := re.search(r"^id: (\S+)", text, re.MULTILINE):
            texts[found.group(1)] = text
    named = collections.defaultdict(set)
    for ticket, text in texts.items():
        for commit in COMMIT.findall(text):
            named[commit[:7]].add(ticket)
    readers = {ticket: about(text) for ticket, text in texts.items()}
    full: dict[str, str] = {}

    def whole(commit: str) -> str:
        if commit not in full:
            code, out = git("rev-parse", "--verify", "-q", commit + "^{commit}")
            full[commit] = out if code == 0 else ""
        return full[commit]

    direct = {whole(c) for commits in readers.values() for c in commits} - {""}
    log = git("log", "--reverse", "--no-merges", "--name-only", "--format=%x01%H%x02%s%x02%b%x03", f"{base}..{tip}")[1]
    counts, unshown = collections.Counter(), []
    for part in log.split("\x01")[1:]:
        head, files = part.split("\x03", 1)
        commit, subject, body = head.split("\x02", 2)
        changed = [f for f in files.split("\n") if f and not SKIP.match(f)]
        if not changed:
            continue
        tickets = {t for t in TICKET.findall(subject + " " + body) if t in texts} or named[commit[:7]]
        counts["changes code, a check or a document"] += 1
        counts["belongs to a ticket"] += bool(tickets)
        read = {whole(c) for t in tickets for c in readers[t]} - {""}
        blobs = [(f, git("rev-parse", "-q", "--verify", f"{commit}:{f}")[1]) for f in changed]
        if commit in direct or any(git("merge-base", "--is-ancestor", commit, r)[0] == 0 for r in read) or any(
                all(b and git("rev-parse", "-q", "--verify", f"{r}:{f}")[1] == b for f, b in blobs) for r in read):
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
