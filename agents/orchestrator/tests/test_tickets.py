"""agents/tickets/ticket.py on made-up tickets in a folder of their own, and its check on the real ones.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import datetime
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
TOOL = REPO / "agents/tickets/ticket.py"

THREE = """# The balance lead, round 6

## Roxanne's Nosepass walls a Fire team for twelve turns
team: balance
priority: high
size: normal
seen: 4
needs_owner: yes
evidence: agents/results/rounds/6/digest.md, table 2
paths: app/src/monotype/data/bosses.h

### What
Four of six Fire games needed more than twelve turns against Nosepass.

### Expected outcome
The fight is decided within eight turns either way.

### Accepted when
The simulator's table for the fight moves into the band; `make check` passes.

## The mentor's line after the second Gym names a move no Fire team has
team: text
evidence: agents/results/rounds/6/interviews.md, question 4

### What
The line names Rock Tomb.

### Expected outcome
The line names a move the player's type can learn.

## A third proposal
team: tools
depends_on: TLS-001
evidence: the lead's own run

### What
Something.

### Expected outcome
Something else.
"""


def load(folder: Path, fixed_day: str | None = "2026-12-29"):
    """The tool as a module of its own, looking at `folder` instead of the real tickets. Its today is `fixed_day`, the
    one the made-up tickets are written around; None leaves it the real day."""
    spec = importlib.util.spec_from_file_location("ticket_checked", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.HERE = folder
    if fixed_day:
        module.today = lambda: fixed_day
    return module


def listing_faults(tool, folder: Path) -> list[str]:
    """What BOARD.md and CLOSED.md of `folder` do not say as its tickets are: an open ticket is one row of the board and
    a closed one one row of CLOSED.md, no other row is in either, and every count is the number of its tickets."""
    pages = {name: (folder / name).read_text() for name in ("BOARD.md", "CLOSED.md")}
    rows = tool.tickets()
    out = []
    for path, t in rows:
        home = "CLOSED.md" if t["status"] in tool.CLOSED else "BOARD.md"
        link = f"| [{t['id']}]({path.relative_to(folder).as_posix()}) |"
        found = {name: sum(line.startswith(link) for line in text.splitlines()) for name, text in pages.items()}
        if found != {name: int(name == home) for name in pages}:
            out.append(f"{t['id']}: its row belongs once in {home}, and the rows found are {found}")
    listed = sum(len(re.findall(r"^\| \[", text, re.M)) for text in pages.values())
    if listed != len(rows):
        out.append(f"{listed} rows for {len(rows)} tickets")
    for state in tool.BOARD:
        number, name = sum(t["status"] == state for _, t in rows), state.capitalize()
        home = "CLOSED.md" if state in tool.CLOSED else "BOARD.md"
        for page, text in pages.items():
            said = re.findall(rf"^## {name} \((\d+)\)$", text, re.M)
            if said != ([str(number)] if number and page == home else []):
                out.append(f"{page}: the heading of {state} counts {said}, and there are {number}")
        if state in tool.CLOSED:
            said = re.findall(rf"^- {name}: (\d+), in \[CLOSED\.md\]\(CLOSED\.md\)$", pages["BOARD.md"], re.M)
            if said != [str(number)]:
                out.append(f"BOARD.md: the line of {state} counts {said}, and there are {number}")
    return out


class Made(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.here = Path(folder.name)
        self.t = load(self.here)

    def new(self, title: str = "A fault", team: str = "tools", **more) -> str:
        return self.t.read(self.t.new(team, title, what="What is wrong.", **more))["id"]

    def get(self, ticket_id: str) -> dict:
        return self.t.find(ticket_id)[1]

    def body(self, ticket_id: str) -> str:
        return self.t.body_of(self.t.find(ticket_id)[0])

    def fill(self, ticket_id: str) -> None:
        """Writes what is empty of the four sections, which a yes asks for; `new` here writes What only."""
        path, t = self.t.find(ticket_id)
        body = self.t.body_of(path)
        for name in self.t.PROPOSAL_SECTIONS:
            if not self.t.section(body, name):
                body = self.t.add_to(body, name, "- the check passes")
        self.t.write(path, t, body)

    def to(self, ticket_id: str, state: str) -> None:
        """Along the legal way to `state`, giving each step what it needs. A ticket it closes gets a document's paths: it
        closes on the reviewer's word, and no QA verdict can be logged where there is no repository."""
        path, t = self.t.find(ticket_id)
        if not self.t.section(self.t.body_of(path), "Accepted when"):
            self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Accepted when", "- the check passes"))
        for name, value in (("assignee", "coder-1"), ("paths", f"{'docs' if state == 'complete' else 'app'}/{ticket_id}/"), ("tests", "make check"), ("reviewer", "code-reviewer")):
            if self.get(ticket_id)[name] == "-":
                self.t.set_field(ticket_id, name, value)
        for step in self.t.ORDER[self.t.ORDER.index(self.get(ticket_id)["status"]) + 1:self.t.ORDER.index(state) + 1]:
            self.t.move(ticket_id, step, why="it is done" if step == "complete" else "")

    def refused(self, why: str):
        return self.assertRaisesRegex(self.t.No, why)

    def snapshot(self) -> dict:
        return {path.relative_to(self.here).as_posix(): path.read_text() for path in self.here.rglob("*.md")}


class States(Made):
    def test_a_ticket_goes_through_every_state(self) -> None:
        one = self.new()
        self.assertEqual((one, self.get(one)["status"], self.get(one)["owner_team"]), ("TLS-001", "discovered", "engineering"))
        self.to(one, "complete")
        path, t = self.t.find(one)
        self.assertEqual((t["status"], path.parent.name), ("complete", "archive"))
        log = self.t.section(self.body(one), "Log").splitlines()
        moves = [line.split(": ", 1)[1] for line in log if " to " in line and "set to" not in line]
        self.assertEqual([move.split(".")[0] for move in moves], [f"{a} to {b}" for a, b in zip(self.t.ORDER, self.t.ORDER[1:])])
        self.assertTrue(all(line.startswith("- 2026-12-29, the orchestrator: ") for line in log))
        self.assertEqual(self.t.section(self.body(one), "Decided"), "2026-12-29: complete. it is done")
        self.assertEqual(self.t.faults(), [])

    def test_every_move_that_is_not_legal_is_refused(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        tried = 0
        for state in self.t.STATES:
            for goal in self.t.STATES:
                held = state in self.t.HELD
                if goal in self.t.MOVES[state] or (held and goal == "approved"):
                    continue
                home = (self.t.folders()[1] if state in self.t.CLOSED else self.t.folders()[0])
                home.mkdir(exist_ok=True)
                path = path.rename(home / path.name)
                self.t.write(path, {**t, "status": state, "resume": "approved" if held else "-"}, self.t.body_of(path))
                before = self.snapshot()
                with self.subTest(state=state, goal=goal), self.refused(f"{one} is {state}: from there it moves to"):
                    self.t.move(one, goal, why="because")
                self.assertEqual(self.snapshot(), before)
                tried += 1
        self.assertEqual(tried, 11 * 11 - sum(len(moves) for moves in self.t.MOVES.values()) - 2)

    def test_what_a_move_needs(self) -> None:
        one = self.new()
        with self.refused("a move to rejected says why"):
            self.t.move(one, "rejected")
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        with self.refused("nothing under 'Accepted when'"):
            self.t.move(one, "approved")
        path, t = self.t.find(one)
        self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Accepted when", "- the check passes"))
        self.t.move(one, "approved")
        with self.refused("no builder or no paths"):
            self.t.move(one, "implementing")
        self.t.set_field(one, "assignee", "coder-1")
        self.t.set_field(one, "paths", "app/src/monotype/")
        self.t.move(one, "implementing")
        with self.refused("does not say which tests"):
            self.t.move(one, "testing")
        self.t.set_field(one, "tests", "make check")
        self.t.move(one, "testing")
        with self.refused("has no reviewer"):
            self.t.move(one, "review")
        empty = self.new("Nothing said")
        path, t = self.t.find(empty)
        self.t.write(path, t, self.t.body_of(path).replace("What is wrong.", ""))
        self.t.move(empty, "analyzed")
        with self.refused("nothing under 'What'"):
            self.t.move(empty, "proposed")

    def test_the_owners_yes(self) -> None:
        one = self.new(owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        self.fill(one)
        with self.refused("needs the owner's yes, and none is recorded"):
            self.t.move(one, "approved")
        for date, words, why in (("2026-12-30", "yes", "not a day up to today"), ("2026-13-01", "yes", "not a day"), ("Dec 29", "yes", "not a day"),
                                 ("2026-12-29", " ", "the owner's own words"), ("2026-12-29", "yes\nand more", "the owner's own words")):
            with self.subTest(date=date, words=words), self.refused(why):
                self.t.owner_yes(one, date, words)
        with self.refused("is not set this way"):
            self.t.set_field(one, "owner_yes", "2026-12-29: yes")
        self.t.owner_yes(one, "2026-12-28", "Yes, lower Nosepass by two levels.")
        self.assertEqual(self.get(one)["owner_yes"], "2026-12-28: Yes, lower Nosepass by two levels.")
        self.t.move(one, "approved")
        self.assertIn("the owner's yes of 2026-12-28 recorded", self.body(one))
        path, t = self.t.find(one)  # a ticket that got past `proposed` some other way is still a fault to `check`
        self.t.write(path, {**t, "owner_yes": "-"}, self.t.body_of(path))
        self.assertEqual(self.t.faults(), [f"{path.name}: it needs the owner's yes and is approved without one"])

    def test_the_builder_is_not_the_reviewer(self) -> None:
        one = self.new()
        self.t.set_field(one, "assignee", "coder-1")
        for spelled in ("coder-1", "Coder-1", "`coder-1`", "coder-1.", "the coder 1", "CODER_1"):  # the same one, however it is written
            with self.subTest(spelled=spelled), self.refused("built TLS-001 at some time \\(its Log says so\\) and cannot be its reviewer"):
                self.t.set_field(one, "reviewer", spelled)
        self.assertEqual(self.get(one)["reviewer"], "-")
        self.t.set_field(one, "reviewer", "code-reviewer")
        with self.refused("Code-Reviewer. is both its builder and its reviewer"):
            self.t.set_field(one, "assignee", "Code-Reviewer.")
        self.to(one, "review")
        with self.refused("TLS-001 is review: its builder does not change now. Move it back to implementing first"):
            self.t.set_field(one, "assignee", "coder-2")  # the way to make the builder the reviewer: change the builder first
        self.t.move(one, "implementing")
        self.t.set_field(one, "assignee", "coder-2")
        with self.refused("coder-1 built TLS-001 at some time"):
            self.t.set_field(one, "reviewer", "coder-1")  # it built the first version: its Log still says so
        self.t.move(one, "testing")
        self.t.move(one, "review")
        path, t = self.t.find(one)
        for written in ("coder-2", "`Coder-2`."):  # written past the tool
            self.t.write(path, {**t, "reviewer": written}, self.t.body_of(path))
            self.assertEqual(self.t.faults(), [f"{path.name}: coder-2 is both its builder and its reviewer"])
            with self.refused("built TLS-001 and cannot be its reviewer"):
                self.t.move(one, "complete", why="done")
        self.t.write(path, {**t, "reviewer": "coder-1"}, self.t.body_of(path))  # the earlier builder, written past the tool
        with self.refused("coder-1 built TLS-001 and cannot be its reviewer"):
            self.t.move(one, "complete", why="done")

    def test_a_name_is_written_so_that_the_log_can_be_read_again(self) -> None:
        """What got past the second version: a builder named o'neil was not found in the Log again, and reviewed its own work."""
        one = self.new()
        for name in ("o'neil", "a|b", "x\ny", "`coder`", "-"):
            with self.subTest(name=name), self.refused("a builder's or a reviewer's name is letters, digits, spaces, dots, dashes and underscores"):
                self.t.set_field(one, "assignee", name)
        self.assertEqual(self.get(one)["assignee"], "-")
        self.t.set_field(one, "assignee", "theo")
        self.t.set_field(one, "reviewer", "o")  # two people: `the` is taken off only as a word of its own
        self.assertEqual((self.t.person("theo"), self.t.person("the orchestrator"), self.t.person("The-Orchestrator."), self.t.person("coder-01") == self.t.person("coder-1")),
                         ("theo", "orchestrator", "orchestrator", False))

    def test_what_is_too_odd_to_read_is_refused_in_one_line(self) -> None:
        tool = self.here / "ticket.py"
        shutil.copy(TOOL, tool)
        run = lambda *words: subprocess.run([sys.executable, str(tool), *words], capture_output=True, text=True)  # noqa: E731
        self.assertEqual(run("new", "tools", "A fault").returncode, 0)
        for words, why in ((("propose", "/nonexistent/file.md"), "refused: [Errno 2] No such file or directory"), (("propose", str(self.here)), "refused: [Errno 21] Is a directory"),
                           (("set", "TLS-001", "seen", "9" * 5000), "refused: seen is a number"), (("set", "TLS-001", "tokens", "1" * 16), "refused: tokens is a number")):
            done = run(*words)
            with self.subTest(words=words[:2]):
                self.assertEqual((done.returncode, done.stderr.strip()[:len(why)]), (1, why), done.stderr[-300:])
                self.assertNotIn("Traceback", done.stderr)
        path = self.here / "open/TLS-001-a-fault.md"
        path.write_text(path.read_text().replace("seen: 1\n", f"seen: {'9' * 5000}\n"))
        checked = run("check")
        self.assertEqual((checked.returncode, checked.stdout.splitlines()[0][:60]), (1, "TLS-001-a-fault.md: seen is not a number"))
        board = run("board")
        self.assertEqual(board.returncode, 1)
        self.assertNotIn("Traceback", board.stderr)
        path.write_text(path.read_text().replace(f"seen: {'9' * 5000}\n", "seen: 1\n"))
        (self.here / "migration.tsv").write_text("id\told status\tnew state\njunk\n")
        for word in ("check", "board"):
            done = run(word)
            self.assertEqual((done.returncode, done.stderr.strip()), (1, "refused: migration.tsv cannot be read: each of its lines is a ticket's id, its old status and its new state, with tabs between them"))
        (self.here / "migration.tsv").unlink()
        (self.here / "BOARD.md").unlink()
        (self.here / "BOARD.md").mkdir()
        done = run("log", "TLS-001", "a line")  # the ticket is written before the board is: no refusal
        self.assertEqual((done.returncode, done.stderr.strip()[:44]), (1, "not finished: TLS-001-a-fault.md is written."))
        self.assertIn("[Errno 21] Is a directory", done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        self.assertIn("a line", path.read_text())

    def test_one_writer_at_a_time_and_not_without_end(self) -> None:
        """The lock itself: while another writer holds it, a command waits its limit and is refused, and nothing is written."""
        import fcntl
        one = self.new()
        self.t.main_checkout = lambda: True
        self.t.LOCK_SECONDS = 0.3
        before = self.snapshot()
        other = os.open(self.here, os.O_RDONLY)  # another command, in the middle of its writing
        self.addCleanup(lambda: os.close(other) if other is not None else None)
        fcntl.flock(other, fcntl.LOCK_EX)
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors), contextlib.redirect_stdout(io.StringIO()):
            code = self.t.main(["log", one, "a line"])
        self.assertEqual((code, errors.getvalue().strip()), (1, "refused: another ticket command has been writing for 0.3 seconds"))
        self.assertEqual(self.snapshot(), before)
        fcntl.flock(other, fcntl.LOCK_UN)
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.t.main(["log", one, "a line"]), 0)
        self.assertIn("a line", self.body(one))

    def test_a_migrated_ticket_keeps_its_three_sections(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\topen\tdiscovered\n")
        self.assertEqual(self.t.faults(), [])
        self.t.write(path, t, "\n## What\nSomething.\n")
        self.assertEqual(self.t.faults(), [f"{path.name}: it has no section Proposed change, Log"])
        self.t.write(path, t, "")
        self.assertEqual(self.t.faults(), [f"{path.name}: it has no section What, Proposed change, Log"])

    def test_the_owners_yes_is_not_taken_back_with_set(self) -> None:
        one = self.new(owner=True)
        for value in ("no", "No", "maybe", ""):
            with self.subTest(value=value), self.refused("needs_owner is yes or no, and a yes is not taken back here"):
                self.t.set_field(one, "needs_owner", value)
        self.assertEqual(self.get(one)["needs_owner"], "yes")
        two = self.new("Another")
        self.t.set_field(two, "needs_owner", "yes")  # the other way is always open

    def test_a_value_that_looks_like_the_end_of_the_header(self) -> None:
        one, two = self.new(), self.new("Another")
        for value in ("---", "make check ---", "--- make check", "a: b: ---"):
            with self.subTest(value=value):
                self.t.set_field(one, "tests", value)
                self.assertEqual((self.get(one)["tests"], self.get(one)["tokens"], self.t.faults()), (value, "0", []))
                self.assertIn("## What\nWhat is wrong.", self.body(one))  # the body is still the body
        self.t.log(two, "the other ticket is still read and written")
        for value in ("---", "many", "1e6", "-5", "²", ""):
            with self.subTest(tokens=value), self.refused("tokens is a number"):
                self.t.set_field(one, "tokens", value)
        for value in ("lots", "²", "1.5", ""):
            with self.subTest(seen=value), self.refused("seen is a number"):
                self.t.set_field(one, "seen", value)

    def test_two_tickets_with_a_path_in_common_are_not_built_at_once(self) -> None:
        one, two, three = self.new("One"), self.new("Two"), self.new("Three")
        self.t.set_field(one, "paths", "`agents/tickets/`, `docs/WORKFLOWS.md`")
        self.t.set_field(two, "paths", "agents/tickets/ticket.py")
        self.t.set_field(three, "paths", "agents/orchestrator/")
        self.to(one, "implementing")
        self.to(two, "approved")
        before = self.snapshot()
        with self.refused("TLS-002 and TLS-001, which is implementing, share a path: agents/tickets/ticket.py and agents/tickets/"):
            self.t.move(two, "implementing")
        self.assertEqual(self.snapshot(), before)
        self.to(three, "implementing")  # nothing in common: both are built at once
        with self.refused("TLS-001 and TLS-003 are both being built and share a path"):
            self.t.set_field(three, "paths", "docs/")
        self.to(one, "testing")
        with self.refused("which is testing, share a path"):
            self.t.move(two, "implementing")
        self.to(one, "review")
        self.t.move(two, "implementing")  # once the first is out of the builders' hands

    def test_a_path_is_written_one_way(self) -> None:
        """Paths that name a folder another way would pass each other unseen: they are refused where they are set."""
        one, two = self.new("One"), self.new("Two")
        self.t.set_field(one, "paths", "app/src/")
        self.to(one, "implementing")
        for value in ("./app/src/x.c", "app//src/x.c", "/app/src/x.c", "docs/../app/src/x.c", "app/src/x.c;docs/", "{app,docs}/x", "app/./src", "~/app", "app\\src",
                      ",", " , ", "`,`", "$HOME/app", "app/src/x.c docs/..", "app/src/x.c,/etc"):
            with self.subTest(value=value), self.refused("its paths are files, folders or patterns of the repository, written from its root"):
                self.t.set_field(two, "paths", value)
        self.assertEqual(self.get(two)["paths"], "-")
        self.t.set_field(two, "paths", "`app/src/x.c`, docs/*.md  .claude/agents/")  # commas, spaces and the marks around a path are fine
        self.to(two, "approved")
        with self.refused("TLS-002 and TLS-001, which is implementing, share a path: app/src/x.c and app/src/"):
            self.t.move(two, "implementing")
        path, t = self.t.find(two)
        self.t.write(path, {**t, "paths": "./app/src/x.c"}, self.t.body_of(path))  # written past the tool
        with self.refused("TLS-002: its paths are files, folders or patterns .* './app/src/x.c' is not one"):
            self.t.move(two, "implementing")
        self.t.write(path, {**t, "paths": "./app/src/x.c", "status": "implementing", "assignee": "coder-2"}, self.t.body_of(path))
        self.assertEqual(self.t.faults(), [f"{path.name}: it is implementing, and its paths are files, folders or patterns of the repository, written from its root, "
                                           f"with commas between them: './app/src/x.c' is not one"])

    def test_which_paths_overlap(self) -> None:
        for one, other, same in (("agents/tickets/", "agents/tickets/ticket.py", True), ("docs", "docs/", True), ("docs/a.md", "docs/a.md", True),
                                 ("docs/a.md", "docs/b.md", False), ("agents/tick", "agents/tickets/", False), ("tests/*.py", "tests/tools_check.py", True),
                                 ("app/src/a*.c", "app/src/b.c", False), ("app/**", "app/src/monotype/sim.c", True), ("*", "anything", True),
                                 (".", "docs/a.md", True), ("agents/sim/cal*", "agents/sim/calibration/x.py", True), ("app/", "apps/x", False)):
            with self.subTest(one=one, other=other):
                self.assertEqual(self.t.overlap(one, other), same)
                self.assertEqual(self.t.overlap(other, one), same)

    def test_a_ticket_waits_for_what_it_depends_on(self) -> None:
        one, two = self.new("One"), self.new("Two")
        with self.refused("depends on TLS-009, which is not a ticket"):
            self.t.set_field(two, "depends_on", "TLS-009")
        self.t.set_field(two, "depends_on", one)
        self.to(two, "approved")
        with self.refused("TLS-002 depends on TLS-001, which is not complete"):
            self.t.move(two, "implementing")
        self.to(one, "complete")
        self.t.move(two, "implementing")

    def test_blocked_and_deferred_go_back_to_where_they_were(self) -> None:
        one = self.new()
        self.to(one, "implementing")
        with self.refused("a move to blocked says why"):
            self.t.move(one, "blocked")
        self.t.move(one, "blocked", why="waits for the owner's decision D3")
        self.assertEqual((self.get(one)["status"], self.get(one)["resume"]), ("blocked", "implementing"))
        with self.refused("from there it moves to rejected or implementing, not to review"):
            self.t.move(one, "review")
        other = self.new("Other")
        self.t.set_field(other, "paths", f"app/{one}/x.c")
        self.to(other, "approved")
        self.t.move(other, "implementing")  # a blocked ticket holds no path
        with self.refused("share a path"):
            self.t.move(one, "implementing")
        self.to(other, "review")
        self.t.move(one, "implementing")
        self.assertEqual((self.get(one)["status"], self.get(one)["resume"]), ("implementing", "-"))

    def test_a_closed_ticket_is_reopened_and_only_gains_lines(self) -> None:
        one = self.new()
        self.to(one, "complete")
        before = self.body(one).splitlines()
        with self.refused("TLS-001 is complete: reopen it first"):
            self.t.set_field(one, "paths", "docs/")
        self.t.set_field(one, "tokens", "120000")  # what its agents cost is known only afterwards
        self.t.log(one, "QA ran the checks again\n on the merged commit: they pass.", by="qa-release")
        self.assertEqual(self.t.section(self.body(one), "Log").splitlines()[-1],
                         "- 2026-12-29, qa-release: QA ran the checks again on the merged commit: they pass.")
        with self.refused("a move to discovered says why"):
            self.t.move(one, "discovered")
        self.t.move(one, "discovered", why="the fault is back in round 7")
        self.assertEqual(self.t.find(one)[0].parent.name, "open")
        again = self.get(one)  # what belonged to the closed work does not carry over to the new work
        self.assertEqual((again["owner_yes"], again["assignee"], again["reviewer"], again["tests"]), ("-", "-", "-", "-"))
        self.assertIn("Set aside with the closed work: assignee was 'coder-1'; reviewer was 'code-reviewer'; tests was 'make check'.", self.body(one))
        with self.refused("coder-1 built TLS-001 at some time"):
            self.t.set_field(one, "reviewer", "coder-1")
        self.t.move(one, "rejected", why="a duplicate of TLS-002")
        after = iter(self.body(one).splitlines())
        self.assertTrue(all(line in after for line in before))
        self.assertEqual(self.t.section(self.body(one), "Decided").splitlines(),
                         ["2026-12-29: complete. it is done", "2026-12-29: rejected. a duplicate of TLS-002"])


class Proposals(Made):
    def file(self, text: str) -> Path:
        path = self.here / "proposals.md"
        path.write_text(text)
        return path

    def test_three_proposals_become_three_tickets_numbered_by_the_tool(self) -> None:
        self.new("Earlier")  # TLS-001
        made = self.t.propose(self.file(THREE))
        self.assertEqual([path.name.split("-")[0] + "-" + path.name.split("-")[1] for path in made], ["BAL-001", "TXT-001", "TLS-002"])
        first, second, third = (self.get(name) for name in ("BAL-001", "TXT-001", "TLS-002"))
        self.assertEqual({name: first[name] for name in ("status", "priority", "size", "seen", "needs_owner", "owner_team", "found_by", "paths")},
                         {"status": "proposed", "priority": "high", "size": "normal", "seen": "4", "needs_owner": "yes", "owner_team": "balance",
                          "found_by": "The balance lead, round 6", "paths": "app/src/monotype/data/bosses.h"})
        self.assertEqual((second["owner_team"], second["priority"], third["depends_on"]), ("player-experience", "normal", "TLS-001"))
        body = self.body("BAL-001")
        self.assertEqual(self.t.section(body, "Expected outcome"), "The fight is decided within eight turns either way.")
        self.assertIn("filed as proposed from proposals.md", self.t.section(body, "Log"))
        self.assertEqual(self.t.faults(), [])
        with self.refused("needs the owner's yes"):  # a proposal is not an approval
            self.t.move("BAL-001", "approved")

    def test_whatever_goes_wrong_while_they_are_written_nothing_stays(self) -> None:
        self.new("Earlier")
        before, real, calls = self.snapshot(), self.t.write, []

        def write(path, fields, body):
            calls.append(path.name)
            if len(calls) == 2:
                raise OSError("the disk is full")
            real(path, fields, body)

        self.t.write = write
        with self.assertRaisesRegex(OSError, "the disk is full"):
            self.t.propose(self.file(THREE))
        self.t.write = real
        (self.here / "proposals.md").unlink()
        self.assertEqual((len(calls), self.snapshot()), (2, before))  # the first was written, and taken back

    def test_a_file_with_a_fault_files_nothing(self) -> None:
        self.new("Earlier")
        for change, why in ((lambda text: text.replace("seen: 4\n", "seen: ²\n"), "has a value the tool does not know"),
                            (lambda text: text.replace("evidence: the lead's own run\n", "evidence: the lead's own run\nseen: ٣\n"), "has a value the tool does not know"),
                            (lambda text: text.replace("paths: app/src/monotype/data/bosses.h", "paths: ./app/src/monotype/data/bosses.h"), "its paths are files, folders or patterns"),
                            (lambda text: text.replace("evidence: the lead's own run\n", "evidence: the lead's own run\ntests: \t\n"), "is not one of its lines"),
                            (lambda text: text.replace("team: text\n", "team: text\nid: TXT-044\n"), "does not name its number or its state"),
                            (lambda text: text.replace("## A third proposal", "## TLS-044 A third proposal"), "a title and no number"),
                            (lambda text: text.replace("team: text\n", "team: text\nstatus: approved\n"), "does not name its number or its state"),
                            (lambda text: text.replace("team: text\n", "team: cooking\n"), "its team is one of"),
                            (lambda text: text.replace("team: text\n", "team: text\nassignee: me\n"), "is not one of its lines"),
                            (lambda text: text.replace("priority: high\n", "priority: urgent\n"), "has a value the tool does not know"),
                            (lambda text: text.replace("### Expected outcome\nSomething else.\n", ""), "it has no Expected outcome"),
                            (lambda text: text.replace("evidence: the lead's own run\n", ""), "it has no evidence"),
                            (lambda text: text.replace("### What\nSomething.", "### Fix\nSomething."), "its sections are"),
                            (lambda text: text.replace("# The balance lead, round 6\n", ""), "starts with one line"),
                            (lambda text: text.replace("## A third proposal", "## Earlier"), "is already a ticket \\(TLS-001\\)"),
                            (lambda text: text.replace("## A third proposal", "## The mentor's line after the second Gym names a move no Fire team has"),
                             "is already a ticket \\(earlier in this file\\)"),
                            (lambda text: text.replace("depends_on: TLS-001", "depends_on: TLS-077"), "depends on TLS-077, which is not a ticket"),
                            (lambda text: "# The balance lead\n\nNothing to propose.\n", "has no proposal")):
            before = self.snapshot()
            changed = change(THREE)
            self.assertNotEqual(changed, THREE)
            with self.subTest(why=why), self.refused(why):
                self.t.propose(self.file(changed))
            (self.here / "proposals.md").unlink()
            self.assertEqual(self.snapshot(), before)
        self.assertEqual(len(self.t.tickets()), 1)


STORY_AND_MAPS = """# Two leads, a proposal round

## A villain arrives unexplained
team: story
needs_owner: yes
evidence: docs/STORY.md, one scene

### What
Nothing says why he is there.

### Expected outcome
A scene says why.

## Two towns look alike
team: maps
needs_owner: yes
evidence: agents/results/album, one sheet

### What
One town looks like its neighbour.

### Expected outcome
Each town has a look of its own.
"""


class Teams(Made):
    def test_a_new_story_or_maps_ticket_has_its_prefix_and_owner_team(self) -> None:
        tool = self.here / "ticket.py"
        shutil.copy(TOOL, tool)
        for team, ticket_id, owner_team in (("story", "STY-001", "player-experience"), ("maps", "MAP-001", "art")):
            with self.subTest(team=team):
                made = subprocess.run([sys.executable, str(tool), "new", team, "A fault"], capture_output=True, text=True)
                self.assertEqual(made.returncode, 0, made.stderr)
                t = self.get(ticket_id)
                self.assertEqual((t["team"], t["owner_team"]), (team, owner_team))

    def test_a_proposals_file_names_both_new_teams(self) -> None:
        path = self.here / "proposals.md"
        path.write_text(STORY_AND_MAPS)
        self.t.propose(path)
        self.assertEqual([(self.get(name)["team"], self.get(name)["owner_team"], self.get(name)["status"]) for name in ("STY-001", "MAP-001")],
                         [("story", "player-experience", "proposed"), ("maps", "art", "proposed")])
        self.assertEqual(self.t.faults(), [])

    def test_an_id_is_told_by_its_prefix(self) -> None:
        prefixes = list(self.t.TEAMS.values())
        for prefix in prefixes:
            self.assertRegex(prefix, r"\A[A-Z]{2,3}\Z")  # `propose` tells a number in a title by `[A-Z]{2,3}-\d+`
        for at, one in enumerate(prefixes):
            for other in prefixes[:at] + prefixes[at + 1:]:
                self.assertFalse(other.startswith(one), f"{one} is {other} or its beginning")

    def test_every_team_has_a_brief_a_row_and_an_owner_team(self) -> None:
        guide = (REPO / "agents/teams/README.md").read_text()
        first_table = re.search(r"(?:^\|.*\n)+", guide, re.M).group()
        rows = [line.split("|")[1].strip() for line in first_table.splitlines()[2:]]
        for team in self.t.TEAMS:
            with self.subTest(team=team):
                self.assertTrue((REPO / f"agents/teams/{team}.md").is_file(), f"agents/teams/{team}.md is missing")
                self.assertEqual(rows.count(team), 1, "its rows in the first table of agents/teams/README.md")
        self.assertEqual(set(self.t.LENS), set(self.t.TEAMS))
        self.assertLessEqual(set(self.t.LENS.values()), set(self.t.OWNER_TEAMS))


class Check(Made):
    def test_what_check_finds(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        body = self.t.body_of(path)
        for change, why in (({"priority": "unknown"}, "priority is not one of"), ({"assignee": "unknown"}, "which only a ticket migrated from the old form may say"),
                            ({"status": "complete"}, "a ticket that is complete belongs in archive/"), ({"status": "done"}, "has a value the tool does not know"),
                            ({"resume": "approved"}, "resume names a state exactly while"), ({"status": "blocked"}, "resume names a state exactly while"),
                            ({"owner_yes": "yes"}, "owner_yes is not a day and the owner's words"), ({"owner_yes": "2026-02-30: yes"}, "owner_yes is not a day"),
                            ({"status": "implementing"}, "it is implementing without a builder or without its paths"),
                            ({"status": "review", "assignee": "a", "paths": "b", "tests": "c"}, "it is review without a reviewer"),
                            ({"team": "ui"}, "its id, its team and its file's name do not agree"), ({"owner_team": "everyone"}, "has a value the tool does not know")):
            with self.subTest(change=change):
                self.t.write(path, {**t, **change}, body)
                self.assertTrue(any(why in fault for fault in self.t.faults()), self.t.faults())
        self.t.write(path, t, body)
        path.write_text(path.read_text().replace("priority: normal\n", ""))
        self.assertIn("its fields are not", self.t.faults()[0])
        self.t.write(path, t, body)
        (self.here / "migration.tsv").write_text("id\told status\tnew state\nUI-003\tdone\tcomplete\n")
        self.assertEqual(self.t.faults(), ["UI-003: the ticket was migrated and its file is gone"])
        stray = self.here / path.name  # a ticket beside the tool instead of in open/
        path.rename(stray)
        self.assertIn("belongs in open/", self.t.faults()[0])

    def test_a_header_someone_wrote_into_by_hand(self) -> None:
        """Whatever is in a ticket's file, `check` says so, and no command fails with anything but a refusal."""
        one, two = self.new("One"), self.new("Two")
        path, t = self.t.find(one)
        text = path.read_text()
        (self.here / "proposals").mkdir()
        for change, why in ((lambda x: x.replace("status: discovered", "status:discovered"), "its fields are not"),
                            (lambda x: x.replace("---\n", "", 1), "its fields are not"), (lambda x: "", "its fields are not"),
                            (lambda x: x.replace("id: TLS-001\n", "id: TLS-001\nid: TLS-001\n"), "its fields are not"),
                            (lambda x: x.replace("tokens: 0\n---\n", "tokens: 0\n"), "its fields are not"),
                            (lambda x: x.replace("seen: 1", "seen: lots"), "seen is not a number"), (lambda x: x.replace("tokens: 0", "tokens: many"), "tokens is not a number"),
                            (lambda x: x.replace("owner_yes: -", "owner_yes: 2031-01-01: yes, later"), "owner_yes is dated 2031-01-01, after today"),
                            (lambda x: x.replace("\n## Accepted when\n", "\n").replace("\n## Log\n", "\n"), "it has no section Accepted when, Log"),
                            (lambda x: x.replace("priority: normal", "priority: urgent"), "priority is not one of")):
            with self.subTest(why=why):
                path.write_text(change(text))
                self.assertTrue(any(why in fault for fault in self.t.faults()), self.t.faults())
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as said:
                    self.assertEqual(self.t.main(["check"]), 1)
                    self.assertEqual(self.t.main(["log", two, "the other ticket is still written"]), 0)  # and says what is still wrong
                    self.assertEqual(self.t.main(["board"]), 1)
                self.assertIn("faults that were there before", said.getvalue())
                self.assertIn(f"[{two}]", (self.here / "BOARD.md").read_text())
        path.write_text(text.replace("status: discovered", "status:discovered"))
        with self.refused("its header cannot be read as a ticket's. Put it right by hand first"):
            self.t.set_field(one, "size", "hard")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(len(self.t.board()), 1)
        self.assertIn("Not on the board, because their headers cannot be read: TLS-001-one.md.", (self.here / "BOARD.md").read_text())
        three = self.t.read(self.t.new("tools", "Three"))["id"]
        self.assertEqual(three, "TLS-003")  # the damaged ticket still has its number
        path.write_text(text)
        (self.here / "open/notes.md").write_text("not a ticket\n")
        self.assertEqual(self.t.faults(), ["open/notes.md: not a ticket's file (TEAM-NUMBER-title.md). It is not read, and it does not belong there"])

    def test_a_title_with_a_bar_in_it_does_not_break_the_board(self) -> None:
        self.new("Either | or")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.t.board(), [])
        self.assertIn("| Either \\| or | normal |", (self.here / "BOARD.md").read_text())

    def test_the_board_has_the_open_tickets_and_the_other_file_the_closed_ones(self) -> None:
        still, done, dropped, later = (self.new(title) for title in ("Still open", "Done", "Dropped", "Done later"))
        self.to(done, "complete")
        self.t.move(dropped, "rejected", why="a duplicate")

        def written() -> tuple[str, str]:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(self.t.board(), [])
            return (self.here / "BOARD.md").read_text(), (self.here / "CLOSED.md").read_text()

        board, closed = written()
        self.assertEqual(listing_faults(self.t, self.here), [])
        self.assertIn("## Closed\n\n- Complete: 1, in [CLOSED.md](CLOSED.md)\n- Rejected: 1, in [CLOSED.md](CLOSED.md)\n", board)
        for wrong, page, change, said in (
                ("an open ticket in neither file", "BOARD.md", lambda text: re.sub(rf"\| \[{still}\].*\n", "", text), f"{still}: its row belongs once in BOARD.md"),
                ("a closed ticket in neither file", "CLOSED.md", lambda text: re.sub(rf"\| \[{done}\].*\n", "", text), f"{done}: its row belongs once in CLOSED.md"),
                ("a closed ticket in both", "BOARD.md", lambda text: text + re.search(rf"\| \[{done}\].*\n", closed).group(), f"{done}: its row belongs once in CLOSED.md"),
                ("a wrong count on the board", "BOARD.md", lambda text: text.replace("- Complete: 1,", "- Complete: 2,"), "BOARD.md: the line of complete counts ['2'], and there are 1"),
                ("a count that is gone", "BOARD.md", lambda text: re.sub(r"- Rejected: .*\n", "", text), "BOARD.md: the line of rejected counts [], and there are 1"),
                ("a wrong heading", "CLOSED.md", lambda text: text.replace("## Rejected (1)", "## Rejected (3)"), "CLOSED.md: the heading of rejected counts ['3'], and there are 1")):
            written()
            text = (self.here / page).read_text()
            self.assertNotEqual(change(text), text)
            (self.here / page).write_text(change(text))
            with self.subTest(wrong=wrong):
                found = listing_faults(self.t, self.here)
                self.assertTrue(any(fault.startswith(said) for fault in found), found)
        self.to(later, "complete")  # one more closed ticket adds a row to CLOSED.md and nothing to the board but the count
        board_now, closed_now = written()
        self.assertLess(len(board_now), len(board))
        self.assertGreater(len(closed_now), len(closed))
        self.assertEqual(listing_faults(self.t, self.here), [])

    def test_eight_tickets_made_at_once_get_eight_numbers(self) -> None:
        """One writer at a time: without the lock two of them would read the same highest number."""
        tool = self.here / "ticket.py"
        shutil.copy(TOOL, tool)
        made = [subprocess.Popen([sys.executable, str(tool), "new", "tools", f"Fault {n}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for n in range(8)]
        ended = [process.communicate(timeout=120) and process.returncode for process in made]
        self.assertEqual(ended, [0] * 8)
        self.assertEqual(sorted(t["id"] for _, t in self.t.tickets()), [f"TLS-00{n}" for n in range(1, 9)])
        self.assertEqual(sorted(t["title"] for _, t in self.t.tickets()), [f"Fault {n}" for n in range(8)])

    def test_only_a_migrated_ticket_may_say_unknown(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\topen\tdiscovered\n")
        self.t.write(path, {**t, "priority": "unknown", "assignee": "unknown", "paths": "unknown", "reviewer": "unknown", "tests": "unknown"}, self.t.body_of(path))
        self.assertEqual(self.t.faults(), [])
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        path, t = self.t.find(one)
        self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Accepted when", "- it passes"))
        self.t.move(one, "approved")
        with self.refused("no builder or no paths"):  # unknown is a record of the past, not a way past a gate
            self.t.move(one, "implementing")

    def test_the_command_line(self) -> None:
        tool = self.here / "ticket.py"
        shutil.copy(TOOL, tool)
        run = lambda *words: subprocess.run([sys.executable, str(tool), *words], capture_output=True, text=True)  # noqa: E731
        made = run("new", "ui", "The clock overlaps the money", "--seen", "3", "--priority", "high")
        self.assertEqual(made.returncode, 0, made.stderr)
        self.assertTrue(made.stdout.splitlines()[0].endswith("/open/UI-001-the-clock-overlaps-the-money.md"), made.stdout)
        self.assertIn("| [UI-001](open/UI-001-the-clock-overlaps-the-money.md) | ui | art | The clock overlaps the money | high | 3 |", (self.here / "BOARD.md").read_text())
        before = self.snapshot()
        for words, why in ((("move", "UI-001", "review"), "refused: UI-001 is discovered: from there it moves to analyzed or rejected or blocked or deferred, not to review"),
                           (("set", "UI-001", "status", "complete"), "refused: status is not set this way"),
                           (("set", "UI-009", "size", "hard"), "refused: there is no ticket UI-009"),
                           (("yes", "UI-001", "2030-01-01", "yes"), "refused: '2030-01-01' is not a day up to today")):
            done = run(*words)
            self.assertEqual((done.returncode, done.stderr.strip()[:len(why)]), (1, why), done.stdout)
            self.assertEqual(self.snapshot(), before)
        self.assertEqual(run("check").stdout.splitlines()[-1], "1 tickets, 0 faults")
        (self.here / "open/UI-001-the-clock-overlaps-the-money.md").rename(self.here / "UI-001-the-clock-overlaps-the-money.md")
        self.assertEqual((run("check").returncode, run("check").stdout.splitlines()[-1]), (1, "1 tickets, 1 faults"))

    def test_a_linked_worktree_reads_and_does_not_write(self) -> None:
        git = lambda where, *words: subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t", *words],  # noqa: E731
                                                   capture_output=True, text=True, check=True)
        main = self.here / "main"
        (main / "agents/tickets").mkdir(parents=True)
        shutil.copy(TOOL, main / "agents/tickets/ticket.py")
        git(main, "init", "-q")
        run = lambda where, *words: subprocess.run([sys.executable, str(where / "agents/tickets/ticket.py"), *words], capture_output=True, text=True)  # noqa: E731
        self.assertEqual(run(main, "new", "tools", "One").returncode, 0)
        git(main, "add", "-A")
        git(main, "commit", "-q", "-m", "one")
        linked = self.here / "linked"
        git(main, "worktree", "add", "-q", str(linked), "-b", "t/one")
        for words in (("new", "tools", "Two"), ("set", "TLS-001", "size", "hard"), ("move", "TLS-001", "analyzed"), ("board",)):
            done = run(linked, *words)
            self.assertEqual((done.returncode, done.stderr.strip()), (1, "refused: this is a linked worktree: tickets are written in the main checkout only, by the orchestrator"))
        self.assertEqual(git(linked, "status", "--porcelain").stdout, "")
        self.assertEqual(run(linked, "check").stdout.splitlines()[-1], "1 tickets, 0 faults")
        self.assertEqual(run(main, "new", "tools", "Two").returncode, 0)


class Audit(Made):
    """What the audit of Dec 30 found: one test for each thing the tool now says or refuses."""

    def command(self, *words: str) -> tuple[int, str]:
        """The command line on the made-up tickets: its exit code and what it says on stderr."""
        self.t.main_checkout = lambda: True
        said = io.StringIO()
        with contextlib.redirect_stderr(said), contextlib.redirect_stdout(io.StringIO()):
            code = self.t.main(list(words))
        return code, said.getvalue().strip()

    def forge(self, ticket_id: str, **change: str) -> Path:
        """Written past the tool."""
        path, t = self.t.find(ticket_id)
        self.t.write(path, {**t, **change}, self.t.body_of(path))
        return path

    def test_check_finds_an_earlier_builder_as_reviewer(self) -> None:
        one = self.new()
        self.t.set_field(one, "assignee", "coder-1")
        self.t.set_field(one, "assignee", "coder-2")
        path = self.forge(one, reviewer="Coder-1")
        self.assertEqual(self.t.faults(), [f"{path.name}: Coder-1 built it at some time (its Log says so) and is its reviewer"])
        self.forge(one, reviewer="code-reviewer")
        self.assertEqual(self.t.faults(), [])

    def test_check_finds_a_dependency_that_is_not_complete(self) -> None:
        one, two, three = self.new("One"), self.new("Two"), self.new("Three")
        self.to(two, "implementing")
        before = self.snapshot()
        with self.refused(f"it is implementing and depends on {one}, which is not complete"):
            self.t.set_field(two, "depends_on", one)
        self.assertEqual(self.snapshot(), before)
        for state in ("implementing", "testing", "review", "complete"):
            path = self.forge(two, status=state, depends_on=one, reviewer="code-reviewer")
            if state == "complete":
                self.t.file_all()
                path = self.t.find(two)[0]
            with self.subTest(state=state):
                self.assertEqual(self.t.faults(), [f"{path.name}: it is {state} and depends on {one}, which is not complete"])
        self.forge(two, status="discovered", depends_on="-", reviewer="-")
        self.t.file_all()
        for state in ("approved", "blocked"):  # not being built: it may wait
            self.forge(two, status=state, resume="implementing" if state == "blocked" else "-", depends_on=one)
            with self.subTest(state=state):
                self.assertEqual(self.t.faults(), [])
        self.forge(two, status="discovered", resume="-", depends_on="-")
        self.to(one, "complete")
        self.t.set_field(three, "depends_on", one)
        self.to(three, "complete")
        self.t.move(one, "discovered", why="the fault is back")  # what was built on it while it was complete stays so
        self.assertEqual(self.t.faults(), [])
        self.to(one, "complete")
        self.t.set_field(two, "depends_on", one)
        self.to(two, "implementing")
        with self.refused(f"it is implementing and depends on {one}, which is not complete"):
            self.t.move(one, "discovered", why="the fault is back again")  # not under a ticket that is being built

    def test_check_finds_a_circle_of_dependencies(self) -> None:
        one, two, three = self.new("One"), self.new("Two"), self.new("Three")
        self.t.set_field(two, "depends_on", one)
        self.t.set_field(three, "depends_on", two)
        for value in (three, one):
            before = self.snapshot()
            with self.subTest(value=value), self.refused(f"its dependency on {value} is part of a circle of dependencies"):
                self.t.set_field(one, "depends_on", value)
            self.assertEqual(self.snapshot(), before)
        path = self.forge(one, depends_on=three)
        found = self.t.faults()
        self.assertEqual(len(found), 3, found)
        self.assertIn(f"{path.name}: its dependency on {three} is part of a circle of dependencies", found)
        self.t.set_field(one, "depends_on", "-")  # the way out is never refused
        self.assertEqual(self.t.faults(), [])

    def test_check_finds_an_empty_what_or_accepted_when(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        self.t.write(path, t, self.t.body_of(path).replace("What is wrong.", ""))
        what = f"{path.name}: it has nothing under 'What', which a ticket that is `proposed` or further needs"
        accepted = f"{path.name}: it has nothing under 'Accepted when', which a ticket that is `approved` or further needs"
        for state, found in (("discovered", []), ("analyzed", []), ("proposed", [what]), ("approved", [what, accepted])):
            self.forge(one, status=state)
            with self.subTest(state=state):
                self.assertEqual(self.t.faults(), found)
        (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\topen\tapproved\n")
        self.assertEqual(self.t.faults(), [])

    def test_no_command_writes_to_an_id_that_two_files_share(self) -> None:
        one, other = self.new("One"), self.new("Other")
        path = self.t.find(one)[0]
        twin = path.with_name(f"{one}-twin.md")
        shutil.copy(path, twin)
        before = self.snapshot()
        for words in (("log", one, "a line"), ("set", one, "size", "hard"), ("move", one, "analyzed"), ("yes", one, "2026-12-29", "Yes."),
                      ("section", one, "What", "Something else.")):
            with self.subTest(command=words[0]):
                self.assertEqual(self.command(*words), (1, f"refused: {one} is in 2 files, open/{path.name} and open/{twin.name}: "
                                                           f"nothing is written to an id that two files share"))
                self.assertEqual(self.snapshot(), before)
        twin.unlink()
        (self.here / "archive").mkdir(exist_ok=True)
        closed = self.here / "archive" / path.name  # the same file's name in both folders: neither is moved over the other
        closed.write_text(path.read_text().replace("status: discovered", "status: complete"))
        kept = closed.read_text()
        path.write_text(path.read_text().replace("status: discovered", "status: rejected"))
        self.assertEqual(self.command("log", other, "a line")[0], 0)
        self.assertEqual((closed.read_text(), path.is_file()), (kept, True))

    def test_by_is_one_line_of_a_name(self) -> None:
        one = self.new()
        before = self.snapshot()
        forged = "coder-1\n## Decided\nfake"
        for words in (("log", one, "a line"), ("set", one, "size", "hard"), ("move", one, "analyzed"), ("yes", one, "2026-12-29", "Yes."),
                      ("section", one, "What", "Something."), ("new", "tools", "Another")):
            for by in (forged, "coder-1\n", "", "o'neil", "a: b"):
                with self.subTest(command=words[0], by=by):
                    self.assertEqual(self.command(*words, "--by", by), (1, "refused: --by is one line: a name of letters, digits, spaces, dots, dashes and underscores"))
                    self.assertEqual(self.snapshot(), before)
        for by in ("the orchestrator", "coder-1", "qa-release"):
            self.assertEqual(self.command("log", one, "a line", "--by", by), (0, ""))

    def test_a_held_ticket_is_rejected_only_where_its_resume_state_could_be(self) -> None:
        for held in ("blocked", "deferred"):
            one = self.new(f"Held {held}")
            self.to(one, "testing")
            self.t.move(one, held, why="something else first")
            before = self.snapshot()
            with self.subTest(held=held), self.refused(f"{one} is {held}: from there it moves to testing, not to rejected"):
                self.t.move(one, "rejected", why="no")
            self.assertEqual(self.snapshot(), before)
            self.t.move(one, "testing")
            self.t.move(one, "review")
            self.t.move(one, held, why="something else first")
            self.t.move(one, "rejected", why="no")  # from review it could be

    def test_the_standing_faults_are_computed_once_a_write(self) -> None:
        one = self.new("One")
        for title in ("Two", "Three", "Four"):
            self.forge(self.new(title), seen="lots")
        real, calls = self.t.faults, []
        self.t.faults = lambda rows=None: calls.append(1) or real(rows)
        self.t.set_field(one, "size", "hard")
        self.assertEqual(len(calls), 2)  # as they are, and as they would be

    def test_a_failure_after_the_ticket_was_written_says_what_was_and_was_not(self) -> None:
        one = self.new()
        (self.here / "BOARD.md").mkdir()
        code, said = self.command("log", one, "a line that stays")
        self.assertIn("a line that stays", self.body(one))
        self.assertEqual(code, 1)
        self.assertTrue(said.startswith(f"not finished: {one}-a-fault.md is written. Not done: BOARD.md and CLOSED.md"), said)
        self.assertNotIn("refused", said)
        self.t.file_all = lambda: (_ for _ in ()).throw(OSError("the folder is read-only"))  # the move itself, then
        code, said = self.command("move", one, "rejected", "--why", "no")
        self.assertEqual((code, self.get(one)["status"]), (1, "rejected"))
        self.assertTrue(said.startswith(f"not finished: {one}-a-fault.md is written. Not done:"), said)
        self.assertIn("the folder is read-only", said)
        code, said = self.command("set", "TLS-009", "size", "hard")  # nothing written: it is a refusal as before
        self.assertEqual((code, said), (1, "refused: there is no ticket TLS-009"))

    def test_section_writes_a_ticket_that_is_not_yet_approved(self) -> None:
        one = self.t.read(self.t.new("tools", "Made with new"))["id"]
        for name, text in (("What", "What is wrong.\nOn two lines."), ("Expected outcome", "What should be."), ("Proposed change", "The smallest one."),
                           ("Accepted when", "- the check passes")):
            self.assertEqual(self.command("section", one, name, text), (0, ""))
            self.assertEqual(self.t.section(self.body(one), name), text)
            self.assertIn(f"section '{name}' written.", self.t.section(self.body(one), "Log"))
        self.assertEqual(self.command("section", one, "What", "Said again.\r\n", "--by", "coder-1"), (0, ""))
        self.assertEqual(self.t.section(self.body(one), "What"), "Said again.")
        self.assertIn("- 2026-12-29, coder-1: section 'What' written.", self.body(one))
        before = self.snapshot()
        for name, text, why in (("Log", "a line", "is not a section this writes"), ("Decided", "a line", "is not a section this writes"),
                                ("What", " \n ", "a section says something"), ("What", "a\n## Decided\nfake", "starts a heading"),
                                ("What", "a\r## Log", "starts a heading"), ("What", "# Title", "starts a heading"), ("What", "a\u2028## Log", "starts a heading")):
            with self.subTest(name=name, text=text), self.refused(why):
                self.t.set_section(one, name, text)
            self.assertEqual(self.snapshot(), before)
        self.t.set_section(one, "Proposed change", "Issue #1 is the one.")  # a `#` that is no heading
        self.to(one, "approved")
        before = self.snapshot()
        with self.refused(f"{one} is approved: its sections are written only before it is approved"):
            self.t.set_section(one, "Accepted when", "- anything")
        self.t.move(one, "blocked", why="later")
        with self.refused("only before it is approved"):
            self.t.set_section(one, "What", "Anything.")
        self.assertEqual(self.t.section(self.body(one), "Accepted when"), "- the check passes")
        self.t.move(one, "rejected", why="no")
        with self.refused("only before it is approved"):
            self.t.set_section(one, "What", "Anything.")
        self.t.move(one, "discovered", why="yes after all")
        self.t.set_section(one, "What", "A second look.")  # it was closed once: its text only gains lines
        self.assertEqual(self.t.section(self.body(one), "What"), "Said again.\nA second look.")
        self.assertEqual(self.t.faults(), [])

    def test_a_ticket_that_was_closed_once_loses_no_line_not_even_a_blank_one(self) -> None:
        """Compared as tests/evidence_check.py compares the closed tickets of its commit: every old line, in order."""
        spec = importlib.util.spec_from_file_location("evidence_checked", REPO / "tests/evidence_check.py")
        evidence = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(evidence)
        one = self.t.read(self.t.new("tools", "Nothing said"))["id"]  # every section empty: two blank lines under each
        self.t.move(one, "rejected", why="a duplicate")
        self.t.move(one, "discovered", why="it is not one")

        def only_gains(what: str, write) -> None:
            before = self.body(one).splitlines()
            write()
            with self.subTest(what=what):
                self.assertTrue(evidence.only_added(before, self.body(one).splitlines()), self.body(one))

        for name in self.t.PROPOSAL_SECTIONS:
            only_gains(f"{name}, empty", lambda: self.t.set_section(one, name, "Something."))
            self.assertEqual(self.t.section(self.body(one), name), "Something.")
        path, t = self.t.find(one)  # more blank lines than the tool writes, under a text and at the file's end
        self.t.write(path, t, self.t.body_of(path).replace("Something.\n", "Something.\n\n\n") + "\n\n")
        for name in self.t.PROPOSAL_SECTIONS:
            only_gains(f"{name}, filled", lambda: self.t.set_section(one, name, "More."))
            self.assertEqual(self.t.section(self.body(one), name).split(), ["Something.", "More."])
        only_gains("log", lambda: self.t.log(one, "looked at again"))
        path, t = self.t.find(one)  # as a ticket closed in the old form: the migration's table says so, "Decided" is empty
        (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\tdropped\trejected\n")
        self.t.write(path, t, re.sub(r"(?m)^\d{4}-\d{2}-\d{2}: rejected\..*\n", "\n", self.t.body_of(path)))
        self.assertEqual(self.t.section(self.body(one), "Decided"), "")
        only_gains("Decided, empty", lambda: self.t.move(one, "rejected", why="a duplicate after all"))


    def test_a_log_text_that_quotes_the_tools_words_makes_no_fault(self) -> None:
        """QA's probe: a Log text with `assignee set to` and the reviewer's name was read as a line of the tool's."""
        one = self.new()
        self.t.set_field(one, "assignee", "coder-1")
        self.t.set_field(one, "reviewer", "code-reviewer")
        quoting = ("assignee set to 'code-reviewer'",
                   "a Log text that quotes the tool's own words \"assignee set to 'code-reviewer'\" makes a fault",
                   "read in the Log: assignee set to 'code-reviewer' (it was '-').",
                   "assignee set to 'code-reviewer' (it was '-'). That line was 'approved', merged as `abc`: testing to review")
        for text in quoting:
            with self.subTest(text=text):
                self.assertEqual(self.command("log", one, text), (0, ""))
                self.assertEqual(self.t.faults(), [])
        quoted = "assignee set to 'code-reviewer' (it was '-')."  # in every other text a command takes into the ticket
        self.t.set_field(one, "tests", quoted)
        self.to(one, "review")
        self.t.move(one, "implementing", why=quoted)
        self.t.move(one, "blocked", why=quoted)
        self.assertEqual(self.t.faults(), [])
        self.assertEqual(self.t.earlier_builders(self.body(one)), ["coder-1"])
        self.t.set_field(one, "reviewer", "code-reviewer")

    def test_log_refuses_a_text_that_would_be_the_tools_line_for_a_builder(self) -> None:
        one = self.new()
        self.t.set_field(one, "assignee", "coder-1")
        self.t.set_field(one, "reviewer", "code-reviewer")
        before = self.snapshot()
        for text in ("assignee set to 'code-reviewer' (it was '-').", "  assignee set to 'code-reviewer'\n(it was 'coder-1').  ",
                     "assignee set to '-' (it was 'coder-1')."):
            for by in ("the orchestrator", "code-reviewer"):
                with self.subTest(text=text, by=by):
                    code, said = self.command("log", one, text, "--by", by)
                    self.assertEqual((code, said[:52]), (1, "refused: that text is the tool's own line for a buil"), said)
                    self.assertEqual(self.snapshot(), before)

    def test_section_is_refused_under_a_recorded_yes(self) -> None:
        one = self.new(owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        self.fill(one)
        self.t.owner_yes(one, "2026-12-29", "Yes, as it stands.")
        path = self.t.find(one)[0]
        before = path.read_bytes()
        for name in self.t.PROPOSAL_SECTIONS:
            with self.subTest(name=name):
                code, said = self.command("section", one, name, "Other words.")
                self.assertEqual(code, 1)
                self.assertTrue(said.startswith(f"refused: {one} has the owner's yes recorded"), said)
                self.assertIn(f"`unyes {one} --why ...`", said)
                self.assertEqual(path.read_bytes(), before)
        self.t.move(one, "blocked", why="later")
        with self.refused("has the owner's yes recorded"):
            self.t.set_section(one, "What", "Other words.")
        self.t.move(one, "rejected", why="its text changes")  # the other way to set a yes aside, which still works
        self.t.move(one, "discovered", why="to be asked again")
        self.assertEqual(self.get(one)["owner_yes"], "-")
        self.t.set_section(one, "What", "Other words.")
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        self.t.owner_yes(one, "2026-12-29", "Yes, with the other words.")
        self.assertEqual(self.t.faults(), [])
        two = self.new("No yes needed")  # a yes that is recorded holds the text also where none was needed
        self.fill(two)
        self.t.move(two, "analyzed")
        self.t.move(two, "proposed")
        self.t.owner_yes(two, "2026-12-29", "Yes.")
        with self.refused("has the owner's yes recorded"):
            self.t.set_section(two, "What", "Other words.")


class History(Made):
    """Made-up tickets in a git repository of their own, where a commit and a ticket's history can be asked about."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name).resolve()
        self.here = self.repo / "agents/tickets"
        self.here.mkdir(parents=True)
        self.git("init", "-q")
        self.t = load(self.here)
        self.t.main_checkout = lambda: True

    def git(self, *words: str) -> str:
        return subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, check=True).stdout.strip()

    def commit(self, message: str = "work", **files: str) -> str:
        """Writes the files (`__` in a name is `/`), commits everything and gives the commit's id."""
        for name, text in files.items():
            path = self.repo / name.replace("__", "/")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def command(self, *words: str) -> tuple[int, str, str]:
        said, errors = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(errors):
            code = self.t.main(list(words))
        return code, said.getvalue().strip(), errors.getvalue().strip()

    def verdict(self, ticket_id: str, verdict: str, commit: str, by: str = "code-reviewer") -> None:
        self.assertEqual(self.command("log", ticket_id, "read it", "--by", by, "--verdict", verdict, "--commit", commit)[::2], (0, ""))

    def written(self, ticket_id: str, verdict: str, commit: str, by: str = "code-reviewer") -> None:
        """A verdict line as a Log may already hold it, written past `log`, which writes `ready` and `not-ready` for
        QA only."""
        path, t = self.t.find(ticket_id)
        self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Log", f"- 2026-12-29, {by}: verdict {verdict} for commit {commit}: read it"))

    def refuses(self, why: str, *words: str) -> None:
        """One line on stderr, and no ticket changed."""
        before = self.snapshot()
        code, _, errors = self.command(*words)
        self.assertEqual((code, len(errors.splitlines())), (1, 1), errors)
        self.assertRegex(errors, "^refused: .*" + why)
        self.assertEqual(self.snapshot(), before)

    def reviewed(self, paths: str = "app/", title: str = "A fault") -> str:
        """A ticket that is `testing`, with a reviewer, on these paths."""
        one = self.new(title)
        self.t.set_field(one, "paths", paths)
        self.to(one, "testing")
        return one


class Verdicts(History):
    def test_a_verdict_for_one_commit_does_not_move_with_another(self) -> None:
        first = self.commit(app__x="one")
        second = self.commit(app__x="two")
        one = self.reviewed()
        self.verdict(one, "accept", first[:8])
        self.assertIn(f"- 2026-12-29, code-reviewer: verdict accept for commit {first}: read it", self.body(one))
        self.refuses(f"verdict of code-reviewer is accept for commit {first[:10]}, not for {second[:10]}", "move", one, "review", "--commit", second)
        self.refuses("Log holds a verdict: a move to review names the commit it is about", "move", one, "review")
        self.assertEqual(self.command("move", one, "review", "--commit", first)[0], 0)
        self.refuses(f"is accept for commit {first[:10]}, not for {second[:10]}", "move", one, "complete", "--why", "done", "--commit", second)
        self.refuses("a move to complete names the commit", "move", one, "complete", "--why", "done")
        self.verdict(one, "accept", second)
        self.verdict(one, "ready", second, by="qa-release")
        self.assertEqual(self.command("move", one, "complete", "--why", "done", "--commit", second)[0], 0)
        self.assertEqual(self.t.faults(), [])

    def test_a_verdict_that_says_no_refuses_the_move(self) -> None:
        commit = self.commit(app__x="one")
        one = self.reviewed()
        self.verdict(one, "accept", commit)
        self.assertEqual(self.command("move", one, "review", "--commit", commit)[0], 0)
        complete = ("move", one, "complete", "--why", "done", "--commit", commit)
        for verdict in ("fix", "reject", "not-ready"):
            (self.written if verdict == "not-ready" else self.verdict)(one, verdict, commit)
            with self.subTest(verdict=verdict):
                self.refuses(f"newest verdict of code-reviewer is {verdict} for commit {commit[:10]}, and only accept or ready", *complete)
        self.verdict(one, "accept", commit)
        self.verdict(one, "not-ready", commit, by="qa-release")  # QA's counts beside the reviewer's
        self.refuses(f"newest verdict of qa-release is not-ready for commit {commit[:10]}", *complete)
        self.verdict(one, "ready", commit, by="qa-release")
        self.assertEqual(self.command(*complete)[0], 0)

    def test_whose_verdict_a_move_rests_on(self) -> None:
        old = self.commit(app__x="one")
        new = self.commit(app__x="two")
        one = self.reviewed()
        self.verdict(one, "accept", new, by="orchestrator")  # another's word is not the reviewer's
        self.refuses("its Log holds no verdict of its reviewer code-reviewer", "move", one, "review", "--commit", new)
        self.written(one, "ready", new, by="The Code-Reviewer")  # the same one, however it is written
        self.verdict(one, "not-ready", old, by="qa-release")  # QA is not asked for a move to review
        self.assertEqual(self.command("move", one, "review", "--commit", new)[0], 0)
        complete = ("move", one, "complete", "--why", "done", "--commit", new)
        self.refuses(f"verdict of qa-release is not-ready for commit {old[:10]}", *complete)
        self.verdict(one, "ready", old, by="qa-release")
        self.refuses(f"verdict of qa-release is ready for commit {old[:10]}, not for {new[:10]}", *complete)
        self.verdict(one, "ready", new, by="qa-release")
        self.assertEqual(self.command(*complete)[0], 0)

    def test_a_verdict_counts_for_a_commit_with_the_same_files_under_the_paths(self) -> None:
        base = self.commit(app__x="one", app__sub__y="one", other="one", **{"docs/a.md": "one"})
        same = self.commit(other="two")  # nothing under app/ or docs/ differs
        deep = self.commit(app__sub__y="two")
        added = self.commit(app__sub__y="one", app__z="new")
        document = self.commit(**{"docs/a.md": "two"})
        cases = (("app/", same, True), ("app", same, True), ("app/x", deep, True), ("app/x, app/sub/", deep, False), ("app/*", deep, False),
                 ("app/**/y", deep, False), ("app/", added, False), ("app/x", added, True), ("docs/**/*.md", added, True),
                 ("docs/**/*.md", document, False), ("docs/*.md", document, False), ("app/x, no/such/file", same, True),
                 ("no/such/file", same, False), ("other", same, False))
        for paths, later, counts in cases:
            with self.subTest(paths=paths, later=later[:8]):
                self.assertEqual(self.t.same_files(paths, base, later), counts)
        for paths in ("-", "unknown", "./app/x"):  # nothing that can be compared: only the same commit counts
            with self.subTest(paths=paths):
                self.assertFalse(self.t.same_files(paths, base, same))
        one = self.reviewed("app/", "Merged")
        self.verdict(one, "accept", base)
        self.assertEqual(self.command("move", one, "review", "--commit", same)[0], 0)
        self.refuses(f"is accept for commit {base[:10]}, not for {added[:10]}", "move", one, "complete", "--why", "done", "--commit", added)
        self.verdict(one, "ready", base, by="qa-release")
        self.assertEqual(self.command("move", one, "complete", "--why", "done", "--commit", same)[0], 0)

    def test_a_commit_git_does_not_know(self) -> None:
        commit = self.commit(app__x="one")
        one = self.reviewed()
        for name in ("0" * 40, "1234567", "HEAD", self.git("branch", "--show-current"), "-x", commit + "^", "abc", "two\nlines"):
            with self.subTest(name=name):
                self.refuses("is not the id of a commit this repository has", "log", one, "read it", "--verdict", "accept", f"--commit={name}")
                self.refuses("is not the id of a commit this repository has", "move", one, "review", f"--commit={name}")
        self.refuses("--verdict and --commit go together", "log", one, "read it", "--verdict", "accept")
        self.refuses("--verdict and --commit go together", "log", one, "read it", "--commit", commit)
        self.refuses("--commit goes with a move to review or to complete", "move", one, "implementing", "--commit", commit)
        path = self.t.find(one)[0]  # written past the tool: the commit is not there
        self.t.write(path, self.get(one), self.t.add_to(self.body(one), "Log", f"- 2026-12-29, code-reviewer: verdict accept for commit {'0' * 40}: x"))
        self.refuses(f"is accept for commit {'0' * 10}, which git does not know here", "move", one, "review", "--commit", commit)

    def test_a_free_text_is_no_verdict(self) -> None:
        commit = self.commit(app__x="one")
        one = self.reviewed("docs/")  # documents: they close with no verdict
        line = f"verdict accept for commit {commit}: read it"
        for text in (line, f"  verdict fix for commit {commit}:\n more  "):
            with self.subTest(text=text):
                self.refuses("that text is the tool's own line for a verdict", "log", one, text, "--by", "code-reviewer")
        for text in (f"the reviewer said: {line}", f"- 2026-12-29, code-reviewer: {line}", f"verdict accept for commit {commit[:10]}: short"):
            self.assertEqual(self.command("log", one, text, "--by", "code-reviewer")[0], 0)
        self.t.set_field(one, "tests", line)  # nor what another command takes into the ticket
        self.t.move(one, "implementing", why=line)
        self.t.move(one, "testing")
        self.assertEqual(self.t.verdicts(self.body(one)), [])
        self.t.move(one, "review")  # with no verdict in its Log a ticket moves as it did
        self.t.move(one, "complete", why="done")


class ClosingAsksForQa(History):
    """TLS-172, the owner's choice of Dec 30, 2026: a ticket that is not documents and records alone closes only with
    QA's `ready`."""
    NEEDED = ("its paths are not all documents or records, so it closes only with QA's `ready` as the newest verdict of "
              "qa-release, which its Log lacks \\(`log {} \"...\" --by qa-release --verdict ready --commit SHA`\\)$")

    def in_review(self, paths: str = "agents/x.py", title: str = "A fault") -> str:
        one = self.reviewed(paths, title)
        self.t.move(one, "review")
        return one

    def complete(self, ticket_id: str, commit: str = "") -> tuple[str, ...]:
        return ("move", ticket_id, "complete", "--why", "done", *(("--commit", commit) if commit else ()))

    def test_a_scripts_ticket_does_not_close_without_qas_word(self) -> None:
        commit = self.commit(**{"agents/x.py": "one"})
        one = self.in_review()
        self.refuses(self.NEEDED.format(one), *self.complete(one))  # no verdict in its Log at all
        self.refuses(self.NEEDED.format(one), *self.complete(one, commit))
        self.verdict(one, "accept", commit)  # the reviewer's word is not QA's
        self.refuses(self.NEEDED.format(one), *self.complete(one, commit))
        self.verdict(one, "accept", commit, by="qa-release")  # nor is a reviewer's word under QA's name
        self.refuses(self.NEEDED.format(one), *self.complete(one, commit))

    def test_qas_ready_for_the_commit_closes_it(self) -> None:
        commit = self.commit(**{"agents/x.py": "one"})
        same = self.commit(other="two")  # nothing under the paths differs
        one = self.in_review()
        self.verdict(one, "accept", commit)
        self.refuses(self.NEEDED.format(one), *self.complete(one, same))
        self.verdict(one, "ready", commit, by="qa-release")
        self.assertEqual(self.command(*self.complete(one, same))[::2], (0, ""))
        self.assertEqual((self.get(one)["status"], self.t.faults()), ("complete", []))

    def test_qas_ready_for_other_files_or_an_older_ready_does_not_close_it(self) -> None:
        old = self.commit(**{"agents/x.py": "one"})
        new = self.commit(**{"agents/x.py": "two"})
        one = self.in_review()
        self.verdict(one, "accept", new)
        self.refuses(self.NEEDED.format(one), *self.complete(one, new))
        self.verdict(one, "ready", old, by="qa-release")
        self.refuses(f"verdict of qa-release is ready for commit {old[:10]}, not for {new[:10]}", *self.complete(one, new))
        self.verdict(one, "accept", new, by="qa-release")  # the newest is what has to be `ready`, not an earlier one
        self.refuses(self.NEEDED.format(one), *self.complete(one, new))
        self.verdict(one, "ready", new, by="qa-release")
        self.verdict(one, "not-ready", new, by="qa-release")
        self.refuses(f"newest verdict of qa-release is not-ready for commit {new[:10]}", *self.complete(one, new))

    def test_documents_close_on_the_reviewers_word_and_one_script_among_them_does_not(self) -> None:
        commit = self.commit(**{"docs/a.md": "one"})
        documents = "docs/learn/, agents/results/x/, agents/tickets/proposals/, agents/teams/README.md, app/*.md"
        mixed = self.in_review(f"{documents}, agents/x.py", "Mixed")
        self.refuses(self.NEEDED.format(mixed), *self.complete(mixed))
        self.assertEqual(self.command("move", mixed, "rejected", "--why", "not wanted")[::2], (0, ""))  # other moves as before
        silent = self.in_review(documents, "No verdict")
        self.assertEqual(self.command(*self.complete(silent))[::2], (0, ""))
        read_by_one = self.in_review(documents, "The reviewer's")
        self.verdict(read_by_one, "accept", commit)
        self.assertEqual(self.command(*self.complete(read_by_one, commit))[::2], (0, ""))
        self.assertEqual(self.t.faults(), [])

    def test_nothing_under_dot_claude_is_a_document(self) -> None:
        self.commit("start")
        for paths in (".claude/agents/coder.md", "docs/a.md, .claude/agents/coder.md"):
            with self.subTest(paths=paths):
                one = self.in_review(paths, f"Role {len(self.t.tickets())}")
                self.refuses(self.NEEDED.format(one), *self.complete(one))
        note = self.in_review("docs/.claude-notes.md", "A note")
        self.assertEqual(self.command(*self.complete(note))[::2], (0, ""))
        for paths in (".claude", ".claude/", ".claude/**", "`.claude/commands/a.md`", ".claude/skills/a/SKILL.md",
                      ".Claude/agents/x.md", ".CLAUDE/", "docs/.claude/x.md", "docs/.claude", "agents/.claude/x.md",
                      "agents/results/.claude/x.md", ".claude*.md", ".cl*.md", ".*.md", "docs/.c*.md", "./.claude/agents/x.md"):
            with self.subTest(paths=paths):
                self.assertFalse(self.t.documents_only(paths))
        for paths in ("docs/.claude-notes.md", "docs/.claude-*.md", "docs/claude/x.md", ".github/x.md"):
            with self.subTest(paths=paths):
                self.assertTrue(self.t.documents_only(paths))

    def test_a_ticket_whose_paths_cannot_be_read_needs_qa(self) -> None:
        self.commit("start")
        for written in ("-", "unknown", "../docs/a.md"):
            with self.subTest(paths=written):
                one = self.in_review("docs/", f"Paths {len(self.t.tickets())}")
                path, t = self.t.find(one)
                (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\treview\treview\n")
                self.t.write(path, {**t, "paths": written}, self.t.body_of(path))
                self.refuses(self.NEEDED.format(one), *self.complete(one))

    def test_which_paths_are_documents_and_records(self) -> None:
        self.commit(**{"agents/folder.md/run.py": "x"})
        for paths in ("README.md", "`app/src/monotype/README.md`", "Docs/x.md", "docs", "docs/", "docs/team-setup.html", "docs/a/*.png",
                      "agents/results", "agents/results/x.py", "agents/tickets/proposals/r6.md, docs/*", "agents/*.md", "agents/**/*.md"):
            with self.subTest(paths=paths):
                self.assertTrue(self.t.documents_only(paths))
        for paths in ("-", "unknown", "", " , ", "agents/tickets/ticket.py", ".claude/settings.json", "tests/README.md.py", "x.MD",
                      "Docs/x.py", "docs*", "docsx/", "agents/", "agents/tickets/", "agents/results*", "app/*", "a.md/", "agents/folder.md",
                      "/docs/a.md", "docs/../x.md", "*.md", "docs/a.md, x.py", "docs/a.md x.py", "my file.md"):
            with self.subTest(paths=paths):
                self.assertFalse(self.t.documents_only(paths))


class TheQaSeat(History):
    """TLS-217, the owner's choice of Dec 30, 2026: a ticket's builder or reviewer may not be the QA seat."""
    SEATS = ("qa-release", "qa-release-3", "qa-release2", "QA-release", " qa-release ", "Qa Release 12", "qa_release.2", "the qa-release")
    OTHERS = ("qa-release-notes", "qa-releaser", "qa-release-2-notes", "coder-qa-release", "qa", "release-2")

    def past_the_tool(self, ticket_id: str, **fields: str) -> None:
        path, t = self.t.find(ticket_id)
        self.t.write(path, {**t, **fields}, self.t.body_of(path))

    def named_builder(self, ticket_id: str, name: str) -> None:
        """The Log line `set ID assignee NAME` wrote before the seat's name was refused."""
        path, t = self.t.find(ticket_id)
        line = f"- 2026-12-29, the orchestrator: assignee set to '{name}' (it was '-')."
        self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Log", line))

    def in_review(self, title: str, paths: str = "agents/x.py") -> str:
        one = self.reviewed(paths, title)
        self.t.move(one, "review")
        return one

    def accepted_and_ready(self, ticket_id: str, commit: str, reviewer: str = "code-reviewer") -> tuple[str, ...]:
        """Both verdicts a ticket of code closes on, and the move."""
        self.verdict(ticket_id, "accept", commit, by=reviewer)
        self.verdict(ticket_id, "ready", commit, by="qa-release")
        return ("move", ticket_id, "complete", "--why", "done", "--commit", commit)

    def test_set_refuses_the_seats_name_and_takes_one_that_only_begins_alike(self) -> None:
        one = self.new()
        for field in ("assignee", "reviewer"):
            for name in self.SEATS:
                with self.subTest(field=field, name=name):
                    self.refuses(f"{name.strip()} is the QA seat's name: .*never its builder or reviewer \\(the tool knows names, not agents\\)",
                                 "set", one, field, name)
        for field in ("assignee", "reviewer"):
            other = self.new(f"As {field}")  # one of its own: a name that was its builder is refused as its reviewer
            for name in self.OTHERS:
                with self.subTest(field=field, name=name):
                    self.assertEqual(self.command("set", other, field, name)[::2], (0, ""))
                    self.assertEqual(self.get(other)[field], name)

    def test_a_ticket_with_the_seat_as_reviewer_or_builder_does_not_close_on_a_ready(self) -> None:
        commit = self.commit(**{"agents/x.py": "one"})
        reviewer = self.in_review("The reviewer")
        self.past_the_tool(reviewer, reviewer="qa-release")
        self.refuses(f"{reviewer}: qa-release is the QA seat and its reviewer, so the ticket does not close on QA's word "
                     f"\\(name another reviewer: `set {reviewer} reviewer NAME`\\)$", *self.accepted_and_ready(reviewer, commit, "qa-release"))
        self.assertEqual(self.command("set", reviewer, "reviewer", "code-reviewer-2")[::2], (0, ""))  # the way the line names
        self.assertEqual(self.command(*self.accepted_and_ready(reviewer, commit, "code-reviewer-2"))[0], 0)
        builder = self.in_review("The builder")
        self.past_the_tool(builder, assignee="qa-release-2")
        self.refuses(f"qa-release-2 is the QA seat and its builder, .*`move {builder} rejected --why ...`",
                     *self.accepted_and_ready(builder, commit))
        earlier = self.in_review("An earlier builder")
        self.named_builder(earlier, "qa-release")
        self.past_the_tool(earlier, assignee="coder-2")
        self.refuses("qa-release is the QA seat and a builder of it at some time \\(its Log says so\\)",
                     *self.accepted_and_ready(earlier, commit))
        self.assertEqual(self.command("move", earlier, "rejected", "--why", "filed anew")[0], 0)
        document = self.in_review("A document", "docs/")  # QA's word is not asked: it closes on the reviewer's, as before
        self.past_the_tool(document, reviewer="qa-release")
        self.assertEqual(self.command("move", document, "complete", "--why", "done")[0], 0)

    def test_check_names_an_open_ticket_with_the_seat_and_not_a_closed_one(self) -> None:
        self.commit("start")
        closed, reviewer, earlier = (self.new(title) for title in ("Closed", "The reviewer", "An earlier builder"))
        for one in (closed, reviewer):
            self.past_the_tool(one, reviewer="qa-release")
        self.named_builder(closed, "qa-release-2")
        self.named_builder(earlier, "qa-release-3")
        self.t.move(closed, "rejected", why="not wanted")
        self.assertEqual(self.command("board")[0], 0)
        why = "that seat is never a ticket's builder or reviewer"
        faults = [f"{self.t.find(reviewer)[0].name}: qa-release is the QA seat and its reviewer: {why}",
                  f"{self.t.find(earlier)[0].name}: qa-release-3 is the QA seat and a builder of it at some time (its Log says so): {why}"]
        code, said, _ = self.command("check", "--base", "HEAD")
        self.assertEqual((code, said.splitlines()), (1, [*faults, "3 tickets, 2 faults"]))
        # A closed one is judged once it is opened again, and opening it is not refused: it was not before.
        self.assertEqual(self.command("move", closed, "discovered", "--why", "again")[0], 0)
        self.assertEqual(self.command("check", "--base", "HEAD")[1].splitlines()[-1], "3 tickets, 3 faults")
        self.assertEqual(self.command("set", earlier, "assignee", "coder-1")[0], 0)  # nor is another builder


class ChangedSinceClosed(History):
    def closed(self, title: str, paths: str) -> str:
        one = self.new(title)
        self.t.set_field(one, "paths", paths)
        self.to(one, "review")
        commit = self.git("rev-parse", "HEAD")
        self.verdict(one, "accept", commit)
        self.verdict(one, "ready", commit, by="qa-release")
        self.t.move(one, "complete", why="it is done", commit=commit)
        return one

    def test_check_lists_a_closed_ticket_with_a_later_commit_on_its_paths(self) -> None:
        self.commit("start", app__x="one", app__y="one", old__a="one")
        before = self.closed("Closed before the base", "old/")
        base = self.commit("closed before")
        changed, untouched = self.closed("Changed", "app/x, lib/*.c"), self.closed("Untouched", "app/y")
        self.t.move(self.new("No paths"), "rejected", why="a duplicate")  # closed, with nothing to watch
        still = self.new("Still open")
        self.t.set_field(still, "paths", "app/x")
        closing = self.commit("the work and the closing", app__x="two")  # in the closing commit itself: not later
        self.assertEqual(self.t.changed_since_closed(base), [])
        first = self.commit("afterwards", app__x="three", old__a="two")
        self.commit("on a pattern", **{"lib/z.c": "x"})
        self.commit("and again", **{"lib/z.c": "y"})
        note = f"note: {changed} (complete in {closing[:10]}): app/x has a later commit, {first[:10]}, and 2 more after it"
        self.assertEqual(self.t.changed_since_closed(base), [note])
        self.assertEqual(self.command("board")[0], 0)  # `check` asks for a board that is as the tickets are
        code, said, errors = self.command("check", "--base", base)
        self.assertEqual((code, said.splitlines()[-1], errors), (0, "5 tickets, 0 faults", note))
        self.assertNotIn(untouched, errors)
        self.git("update-ref", "refs/remotes/origin/dev", base)  # the start when none is named
        self.assertEqual(self.command("check"), (0, "5 tickets, 0 faults", note))
        self.git("update-ref", "refs/remotes/origin/dev", "HEAD")
        self.assertEqual(self.command("check"), (0, "5 tickets, 0 faults", ""))
        self.assertNotIn(before, note)

    def test_a_closing_that_came_by_a_merge_is_found(self) -> None:
        base = self.commit("start", app__x="one")
        main = self.git("branch", "--show-current")
        one = self.closed("On a branch", "app/")
        self.git("checkout", "-q", "-b", "t/side")
        closing = self.commit("the closing, on a branch")
        self.git("checkout", "-q", main)
        self.commit("elsewhere", other="x")
        self.git("merge", "-q", "--no-ff", "-m", "merged", "t/side")
        self.assertEqual(self.t.changed_since_closed(base), [])  # a merge alone changes no file
        later = self.commit("afterwards", app__x="two")
        self.assertEqual(self.t.changed_since_closed(base), [f"note: {one} (complete in {closing[:10]}): app/x has a later commit, {later[:10]}"])

    def test_check_says_in_one_line_that_it_could_not_read_the_start(self) -> None:
        self.commit("start")
        self.new()
        self.assertEqual(self.command("board")[0], 0)  # `check` asks for a board that is as the tickets are
        for words, base in ((("check",), "refs/remotes/origin/dev"), (("check", "--base", "nothing"), "nothing")):
            with self.subTest(words=words):
                self.assertEqual(self.command(*words), (0, "1 tickets, 0 faults",
                                 f"note: closed tickets whose files changed afterwards are not listed: git knows no commit {base!r} here"))


class CheckPages(History):
    """`check` holds BOARD.md and CLOSED.md to what `board` would write: a push of ticket files runs no other test of it."""

    def files(self) -> dict:
        return {path.relative_to(self.here).as_posix(): (path.stat().st_mtime_ns, path.read_bytes())
                for path in self.here.rglob("*") if path.is_file()}

    def test_a_board_or_a_closed_list_that_is_not_what_board_writes_fails_check(self) -> None:
        first, _, done = (self.new(title) for title in ("First", "Second", "Done"))
        self.to(done, "complete")
        self.assertEqual(self.command("board")[0], 0)
        self.assertEqual(self.command("check")[:2], (0, "3 tickets, 0 faults"))  # nothing changed: it passes
        self.commit("as the tool left it")
        pages = {name: (self.here / name).read_text() for name in ("BOARD.md", "CLOSED.md")}
        row = lambda page, ticket_id: next(n for n, line in enumerate(pages[page].split("\n"), 1) if line.startswith(f"| [{ticket_id}]"))  # noqa: E731
        for wrong, page, text, line in (
                ("a board that lacks a ticket", "BOARD.md", re.sub(rf"\| \[{first}\].*\n", "", pages["BOARD.md"]), row("BOARD.md", first)),
                ("a wrong line in the closed list", "CLOSED.md", pages["CLOSED.md"].replace("| Done |", "| Gone |"), row("CLOSED.md", done)),
                ("a last line that is cut off", "CLOSED.md", pages["CLOSED.md"].rstrip("\n"), len(pages["CLOSED.md"].split("\n"))),
                ("no board", "BOARD.md", None, None)):
            with self.subTest(wrong=wrong):
                if text is None:
                    (self.here / page).unlink()
                else:
                    self.assertNotEqual(text, pages[page])
                    (self.here / page).write_text(text)
                self.commit(wrong)
                before = self.files()
                code, said, _ = self.command("check")
                self.assertEqual((code, len(said.splitlines()), said.splitlines()[-1]), (1, 2, "3 tickets, 1 faults"), said)
                self.assertTrue(said.startswith(f"{page}: " + (f"line {line} is not what" if line else "it cannot be read")), said)
                self.assertEqual((self.files(), self.git("status", "--short")), (before, ""))  # it only read
                (self.here / page).write_text(pages[page])
        self.new("Filed, and the board not written again")
        code, said, _ = self.command("check")
        self.assertEqual((code, said.splitlines()[-1]), (1, "4 tickets, 1 faults"), said)
        self.assertRegex(said, r"^BOARD\.md: line [0-9]+ is not what `ticket\.py board` would write: ")

    def test_a_builders_line_that_would_not_be_read_fails_check_once_the_ticket_is_closed(self) -> None:
        one = self.new()
        self.t.log(one, "assignee set to 'coder-9' for the second try")
        self.assertEqual(self.command("board")[0], 0)
        self.assertEqual(self.command("check")[:2], (0, "1 tickets, 0 faults"))
        self.to(one, "complete")
        self.assertEqual(self.command("board")[0], 0)
        code, said, _ = self.command("check")
        name = self.t.find(one)[0].name
        self.assertEqual((code, said.splitlines()), (1, [f"{name}: a line of its Log begins as the tool's line for a builder and is not that line, "
                                                         "so no builder is read from it", "1 tickets, 1 faults"]))

    def check_beside_a_wrong_board(self, unreadable) -> None:
        """`unreadable` is given an archived ticket's file and makes one in archive/ that cannot be read, which it
        returns. `check` names that one, still reads the board and counts both."""
        done, _ = self.new("Done"), self.new("Open")
        self.to(done, "complete")
        name = unreadable(self.t.find(done)[0]).name
        self.assertEqual(self.command("board")[0], 1)  # the pages as the tickets are now: only the change below differs
        board = self.here / "BOARD.md"
        board.write_text(board.read_text().replace("| Open |", "| Gone |"))
        code, said, errors = self.command("check")
        lines = said.splitlines()
        self.assertEqual((code, len(lines)), (1, 3), said + errors)
        self.assertEqual(lines[0], f"{name}: its fields are not {', '.join(self.t.FIELDS)}")
        self.assertTrue(lines[1].startswith("BOARD.md: line "), said)
        self.assertEqual(lines[2], f"{len(self.t.tickets())} tickets, 2 faults")

    def test_an_archived_ticket_that_is_not_utf8_is_one_fault_and_check_goes_on(self) -> None:
        def cut(path: Path) -> Path:
            path.write_bytes(path.read_bytes() + b"\xff\n")
            return path

        self.check_beside_a_wrong_board(cut)

    def test_a_folder_named_like_an_archived_ticket_is_one_fault_and_check_goes_on(self) -> None:
        def folder(path: Path) -> Path:
            made = path.parent / "TLS-003-a-folder.md"
            made.mkdir()
            return made

        self.check_beside_a_wrong_board(folder)


class NothingStuckAndNothingUnseen(History):
    def alone(self, *words: str, **more) -> subprocess.CompletedProcess:
        """A copy of the tool in the made-up folder, run as a process of its own: one that waits for ever is stopped."""
        shutil.copy(TOOL, self.here / "ticket.py")
        return subprocess.run([sys.executable, str(self.here / "ticket.py"), *words], text=True, timeout=20, **more)

    def test_a_yes_is_refused_on_a_ticket_without_accepted_when(self) -> None:
        one = self.new(owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        path = self.t.find(one)[0]
        before = path.read_bytes()
        self.refuses(f"{one} has nothing under 'Accepted when'.*add it first \\(`section {one} \"Accepted when\" ",
                     "yes", one, "2026-12-29", "Yes.")
        self.assertEqual(path.read_bytes(), before)
        for name in ("Expected outcome", "Proposed change"):
            self.t.set_section(one, name, "Something.")
        for words in (("section", one, "Accepted when", "- the check passes"), ("yes", one, "2026-12-29", "Yes."), ("move", one, "approved")):
            self.assertEqual(self.command(*words)[0], 0)  # the way the refusal names leads on
        self.assertEqual(self.t.faults(), [])

    def test_a_yes_is_taken_only_on_a_ticket_that_can_go_on(self) -> None:
        one = self.t.read(self.t.new("tools", "Nothing said yet", owner=True))["id"]  # TLS-323's steps
        self.t.move(one, "analyzed")
        path = self.t.find(one)[0]
        before = path.read_bytes()
        code, _, line = self.command("yes", one, "2026-12-29", "Yes.")
        self.assertEqual((code, line), (1, f"refused: {one} is analyzed: a yes is recorded on a ticket that is `proposed` or later. "
                                           "First write what is empty of What, Expected outcome, Proposed change, Accepted when "
                                           f"(`section {one} NAME \"...\"`), then `move {one} proposed`, then record the yes"))
        self.assertEqual(path.read_bytes(), before)
        for name in self.t.PROPOSAL_SECTIONS:
            self.assertEqual(self.command("section", one, name, "Something.")[0], 0)
        for words in (("move", one, "proposed"), ("yes", one, "2026-12-29", "Yes."), ("move", one, "approved")):
            self.assertEqual(self.command(*words)[0], 0)
        self.assertEqual(self.t.faults(), [])

    def test_a_yes_before_proposed_names_the_way_there(self) -> None:
        one = self.new(owner=True)
        self.fill(one)  # the sections alone are not enough
        self.refuses(f"{one} is discovered: .*then `move {one} analyzed`, then `move {one} proposed`, then record the yes$",
                     "yes", one, "2026-12-29", "Yes.")
        self.t.move(one, "blocked", why="the owner is asked")
        self.refuses(f"{one} is blocked: .*then `move {one} discovered --why ...`, then `move {one} analyzed`, then `move {one} proposed`, ",
                     "yes", one, "2026-12-29", "Yes.")
        for state in ("discovered", "analyzed", "proposed"):  # the way the line names
            self.t.move(one, state, why="answered")
        self.t.move(one, "blocked", why="the owner is asked")
        self.assertEqual(self.command("yes", one, "2026-12-29", "Yes.")[0], 0)  # held from `proposed`: taken

    def test_a_yes_asks_for_each_of_the_four_sections(self) -> None:
        one = self.new(owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        self.fill(one)
        path, t = self.t.find(one)
        full = self.t.body_of(path)
        for name in self.t.PROPOSAL_SECTIONS:
            said = self.t.section(full, name)
            self.t.write(path, t, full.replace(f"## {name}\n{said}\n", f"## {name}\n"))
            with self.subTest(name=name):
                self.refuses(f"{one} has nothing under '{name}'.*add it first \\(`section {one} \"{name}\" ",
                             "yes", one, "2026-12-29", "Yes.")
        self.t.write(path, {**t, "owner_yes": "2026-12-29: Yes."}, self.t.body_of(path))  # recorded before this rule
        self.refuses(f"take the yes back \\(`unyes {one} --why ...`\\), add it first", "yes", one, "2026-12-29", "Again.")

    def test_a_yes_refused_past_approval_does_not_advise_a_section_that_cannot_be_written(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        (self.here / "migration.tsv").write_text(f"id\told status\tnew state\n{one}\topen\tdiscovered\n")
        self.t.write(path, {**t, "status": "blocked", "resume": "implementing", "assignee": "coder-1", "paths": "app/x/"},
                     "\n## What\nSomething.\n\n## Proposed change\nSomething else.\n\n## Log\n")
        self.assertEqual(self.t.faults(), [])
        before = path.read_bytes()
        self.refuses(f"{one} has nothing under 'Accepted when' and is blocked: the section is written only before a ticket is "
                     "approved, so this ticket takes no yes as it is; put the work into a new ticket$",
                     "yes", one, "2026-12-29", "Yes.")
        self.assertEqual(path.read_bytes(), before)
        self.refuses("its sections are written only before it is approved", "section", one, "Accepted when", "- the check passes")

    def test_the_refusal_of_a_name_names_the_underscore_it_accepts(self) -> None:
        one = self.new()
        self.refuses("name is letters, digits, spaces, dots, dashes and underscores$", "set", one, "assignee", "o'neil")
        self.assertEqual(self.command("set", one, "assignee", "coder_1")[0], 0)

    def test_the_opening_text_says_that_section_is_refused_under_a_yes(self) -> None:
        self.assertIn("of a ticket that is not yet approved; refused under a recorded yes of the owner)", " ".join(self.t.__doc__.split()))

    def test_after_the_paths_are_set_an_earlier_verdict_counts_only_for_its_own_commit(self) -> None:
        first = self.commit(app__x="one")
        same = self.commit(other="two")  # nothing under app/ differs
        one = self.reviewed()
        self.verdict(one, "accept", first)
        self.verdict(one, "ready", first, by="qa-release")
        self.assertEqual(self.command("move", one, "review", "--commit", same)[0], 0)  # as before: the files are the same
        self.assertEqual(self.command("set", one, "paths", "app/x")[0], 0)
        complete = ("move", one, "complete", "--why", "done", "--commit", same)
        after = "the ticket's paths were set after that verdict, so it counts only for the commit it names"
        self.refuses(f"verdict of code-reviewer is accept for commit {first[:10]}, not for {same[:10]}: {after}", *complete)
        self.verdict(one, "accept", first)  # logged after the change: it counts as before
        self.refuses(f"verdict of qa-release is ready for commit {first[:10]}, not for {same[:10]}: {after}", *complete)
        self.verdict(one, "ready", first, by="qa-release")
        self.assertEqual(self.command(*complete)[0], 0)
        two = self.reviewed(title="Another")  # an earlier verdict still counts for the commit it names
        self.verdict(two, "accept", first)
        self.assertEqual(self.command("set", two, "paths", "docs/")[0], 0)
        self.assertEqual(self.command("move", two, "review", "--commit", first)[0], 0)
        self.assertEqual(self.command("move", two, "complete", "--why", "done", "--commit", first)[0], 0)

    def test_ready_and_not_ready_are_logged_under_qas_name_only(self) -> None:
        commit = self.commit(app__x="one")
        one = self.reviewed()
        line = ("log", one, "read it", "--commit", commit)
        for verdict in ("ready", "not-ready"):
            for by in ("qa", "qa-release-2", "QA-release", "qa-release ", "code-reviewer", "the orchestrator"):
                with self.subTest(verdict=verdict, by=by):
                    self.refuses("ready and not-ready are QA's verdicts, logged `--by qa-release`", *line, "--by", by, "--verdict", verdict)
            self.verdict(one, verdict, commit, by="qa-release")
        for verdict in ("accept", "fix", "reject"):
            for by in ("code-reviewer", "qa", "qa-release"):
                self.verdict(one, verdict, commit, by=by)
        self.written(one, "ready", commit, by="qa")  # a line that is in a Log already makes no fault
        self.assertEqual(self.command("board")[0], 0)
        self.assertEqual(self.command("check", "--base", "HEAD")[:2], (0, "1 tickets, 0 faults"))

    def test_the_count_is_the_last_line_also_where_the_two_streams_are_joined(self) -> None:
        self.commit("start")
        self.new()
        self.assertEqual(self.command("board")[0], 0)
        joined = {"stdout": subprocess.PIPE, "stderr": subprocess.STDOUT}
        for code, count, stray in ((0, "1 tickets, 0 faults", False), (1, "1 tickets, 1 faults", True)):
            if stray:
                (self.here / "open/notes.txt").write_text("x")
            done = self.alone("check", "--base", "nothing", **joined)
            lines = done.stdout.splitlines()
            with self.subTest(count=count):
                self.assertEqual((done.returncode, len(lines), lines[-1]), (code, 3 if stray else 2, count), done.stdout)
                self.assertTrue(lines[-2].startswith("note: "), done.stdout)

    def test_a_migration_table_that_is_not_utf8_is_one_fault_and_check_goes_on(self) -> None:
        one = self.new()
        path, t = self.t.find(one)
        self.t.write(path, t, "\n## What\nSomething.\n\n## Proposed change\n\n## Log\n")  # whole only as a migrated ticket
        rows = f"id\told status\tnew state\n{one}\topen\tdiscovered\n".encode()
        (self.here / "migration.tsv").write_bytes(rows)
        self.assertEqual(self.command("board")[0], 0)
        (self.here / "open/notes.txt").write_text("x")
        named = "migration.tsv: it is not UTF-8 text"
        for more, gone in ((b"TLS-900\t\xff\topen\n", True), (b"\xff\xfe\nno tabs\n", False)):
            (self.here / "migration.tsv").write_bytes(rows + more)
            code, said, errors = self.command("check", "--base", "HEAD")
            lines = said.splitlines()
            with self.subTest(more=more):
                self.assertEqual((code, len(lines)), (1, 4 if gone else 3), said + errors)
                self.assertTrue(lines[0].startswith(named), said)
                self.assertTrue(lines[1].startswith("open/notes.txt: not a ticket's file"), said)
                self.assertEqual(lines[2:-1], ["TLS-900: the ticket was migrated and its file is gone"] if gone else [])
                self.assertEqual(lines[-1], f"1 tickets, {len(lines) - 1} faults")
            self.refuses("can't decode", "set", one, "size", "hard")  # nothing is written from such a table
            self.refuses("can't decode", "move", one, "analyzed")

    def test_a_pipe_or_a_device_named_like_a_ticket_is_a_fault_and_is_never_opened(self) -> None:
        self.new()
        (self.here / "archive").mkdir()
        os.mkfifo(self.here / "open/TLS-002-a-pipe.md")
        os.mkfifo(self.here / "archive/TLS-003-a-pipe.md")
        (self.here / "open/TLS-004-a-device.md").symlink_to(os.devnull)
        self.assertEqual(self.alone("board", capture_output=True).returncode, 1)  # it writes the pages and waits for nothing
        done = self.alone("check", "--base", "HEAD", capture_output=True)
        why = ": it is a pipe, a socket or a device, not a regular file, so it is not opened: a ticket is a file"
        self.assertEqual((done.returncode, done.stdout.splitlines()),
                         (1, [f"{name}{why}" for name in ("TLS-002-a-pipe.md", "TLS-003-a-pipe.md", "TLS-004-a-device.md")]
                             + ["4 tickets, 3 faults"]), done.stderr)


class UnderAYes(History):
    """TLS-180, the owner's choice of Dec 30, 2026: under a recorded yes the title and the tests are held still, the list
    of files may lose an entry but never gain one, and `unyes` takes a yes back."""
    PATHS = "app/src/, docs/a.md, tests/*.py"

    def approved_by_the_owner(self, words: str = "Yes, as it stands.", state: str = "proposed") -> str:
        one = self.new(f"Ticket {len(self.t.tickets())}", owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        self.fill(one)
        self.t.set_field(one, "paths", self.PATHS)
        self.t.set_field(one, "tests", "make check")
        self.t.owner_yes(one, "2026-12-28", words)
        if state == "approved":
            self.t.move(one, "approved")
        return one

    def held(self, ticket_id: str, field: str, value: str, what: str) -> None:
        path = self.t.find(ticket_id)[0]
        before = path.read_bytes()
        self.refuses(f"{ticket_id}: the owner's yes of 2026-12-28 holds its {what}.*take the yes back \\(`unyes {ticket_id} --why ...`",
                     "set", ticket_id, field, value)
        self.assertEqual(path.read_bytes(), before)

    def accepted(self, *words: str) -> None:
        self.assertEqual(self.command(*words)[::2], (0, ""), words)

    def test_the_title_and_the_tests_are_held_under_a_yes_and_free_without_one(self) -> None:
        free = self.new("No yes")
        for field, values in (("title", ("Another title", "A third")), ("tests", ("make check", "true")),
                              ("paths", ("app/", "app/, docs/, tests/"))):
            for value in values:
                self.accepted("set", free, field, value)
        one = self.approved_by_the_owner()
        for state in ("proposed", "approved", "blocked"):
            if state == "approved":
                self.t.move(one, "approved")
            elif state == "blocked":
                self.t.move(one, "blocked", why="later")
            title = self.get(one)["title"]
            for field, value in (("title", "Other words"), ("title", title), ("title", title + "."), ("title", ""),
                                 ("tests", "true"), ("tests", "make check"), ("tests", "")):
                with self.subTest(state=state, field=field, value=value):
                    self.held(one, field, value, f"{field} still")
        self.accepted("set", one, "priority", "high")  # the other fields are as before

    def test_the_paths_lose_entries_under_a_yes_and_never_gain_one(self) -> None:
        one = self.approved_by_the_owner()
        for value in (self.PATHS + ", agents/", "agents/", "app/src/, docs/a.md, tests/", "app/, docs/a.md", "app/src/x.c, docs/a.md",
                      "app/src, docs/a.md", "App/src/, docs/a.md", "./app/src/", "app/src/, docs/b.md", "app/src/,docs/a.md,x,y",
                      "", " , ", "`,`", "-", "unknown"):
            with self.subTest(value=value):
                self.held(one, "paths", value, "paths \\(")
        self.accepted("set", one, "paths", "tests/*.py app/src/ `docs/a.md`")  # the same entries, in another order
        self.accepted("set", one, "paths", "docs/a.md, app/src/")  # one taken out
        self.held(one, "paths", self.PATHS, "paths \\(")  # what was taken out is not put back
        self.accepted("set", one, "paths", "docs/a.md")
        self.assertEqual((self.get(one)["paths"], self.get(one)["owner_yes"], self.t.faults()),
                         ("docs/a.md", "2026-12-28: Yes, as it stands.", []))

    def test_unyes_keeps_the_yes_word_for_word_and_the_ticket_is_asked_again(self) -> None:
        words = 'He said "yes": lower it by two. Nothing else | --- \'so\' ## Pok\u00e9mon \\1'
        one = self.approved_by_the_owner(words)
        path = self.t.find(one)[0]
        before = self.body(one).splitlines()
        self.accepted("unyes", one, "--why", "recorded on\n the wrong  ticket")
        t = self.get(one)
        self.assertEqual((t["status"], t["owner_yes"], t["paths"], t["tests"], self.t.faults()),
                         ("proposed", "-", self.PATHS, "make check", []))
        self.assertEqual(self.body(one).splitlines(),
                         [*before, f'- 2026-12-29, the orchestrator: the owner\'s yes taken back: "2026-12-28: {words}". '
                                   "Reason: recorded on the wrong ticket"])
        self.assertIn(f"[{one}]({path.relative_to(self.here).as_posix()})", (self.here / "BOARD.md").read_text())
        self.accepted("section", one, "What", "Other words.")
        self.accepted("set", one, "title", "Another title")
        self.accepted("yes", one, "2026-12-29", "Yes, with the other words.")
        self.accepted("move", one, "approved")
        log = self.t.section(self.body(one), "Log")
        order = [log.index(part) for part in ("yes of 2026-12-28 recorded", "yes taken back", "yes of 2026-12-29 recorded")]
        self.assertEqual((order, self.t.section(self.body(one), "Decided"), "rejected" in log), (sorted(order), "", False))
        self.assertEqual(self.command("check")[:2], (0, "1 tickets, 0 faults"))

    def test_unyes_takes_an_approved_ticket_back_to_proposed(self) -> None:
        one = self.approved_by_the_owner(state="approved")
        self.accepted("unyes", one, "--why", "asked about another thing", "--by", "orchestrator")
        self.assertEqual((self.get(one)["status"], self.get(one)["owner_yes"]), ("proposed", "-"))
        self.assertEqual(self.t.section(self.body(one), "Log").splitlines()[-1],
                         '- 2026-12-29, orchestrator: the owner\'s yes taken back, approved to proposed: '
                         '"2026-12-28: Yes, as it stands.". Reason: asked about another thing')
        self.assertEqual(self.command("check")[:2], (0, "1 tickets, 0 faults"))
        self.refuses("needs the owner's yes, and none is recorded", "move", one, "approved")

    def test_where_unyes_is_refused(self) -> None:
        one = self.new("No yes")
        self.refuses(f"{one} has no recorded yes of the owner to take back", "unyes", one, "--why", "x")
        one = self.approved_by_the_owner()
        for words in (("unyes", one), ("unyes", one, "--why", ""), ("unyes", one, "--why", "  \n\t ")):
            with self.subTest(words=words):
                self.refuses("a yes is taken back with its reason \\(--why\\)", *words)
        ways = {"implementing": f"move it back to `approved` first \\(`move {{0}} approved`\\)",
                "testing": f"move it back to `approved` first \\(`move {{0}} implementing`, then `move {{0}} approved`\\)",
                "review": f"move it back to `approved` first \\(`move {{0}} implementing`, then `move {{0}} approved`\\)",
                "complete": "a closed ticket keeps its yes"}
        for state, why in ways.items():
            other = self.approved_by_the_owner(state="approved")
            self.t.set_field(other, "assignee", "coder-1")
            self.t.set_field(other, "reviewer", "code-reviewer")
            for step in self.t.ORDER[self.t.ORDER.index("implementing"):self.t.ORDER.index(state) + 1]:
                if step == "complete":
                    path, t = self.t.find(other)  # past the tool: what is tried is the closed ticket, not the closing
                    self.t.write(path, {**t, "status": step}, self.t.body_of(path))
                    self.t.file_all()
                else:
                    self.t.move(other, step)
            with self.subTest(state=state):
                self.refuses(f"{other} is {state}: {why.format(other)}", "unyes", other, "--why", "x")
            if state != "complete":  # the way the line names leads on
                for step in ([] if state == "implementing" else ["implementing"]) + ["approved"]:
                    self.accepted("move", other, step)
                self.accepted("unyes", other, "--why", "x")
        for state in ("blocked", "deferred"):
            self.t.move(one, state, why="later")
            with self.subTest(state=state):
                self.refuses(f"{one} is {state}: .*move it on first \\(`move {one} proposed`\\)", "unyes", one, "--why", "x")
            self.t.move(one, "proposed")
        self.t.move(one, "rejected", why="not wanted")
        self.refuses(f"{one} is rejected: a closed ticket keeps its yes", "unyes", one, "--why", "x")
        early = self.new("A yes before it was proposed")
        path, t = self.t.find(early)  # past the tool, which takes no yes there: one recorded before it refused that
        self.t.write(path, {**t, "owner_yes": "2026-12-28: Yes."}, self.t.body_of(path))
        for state, after in (("discovered", "analyzed"), ("analyzed", "proposed")):
            with self.subTest(state=state):
                self.refuses(f"{early} is {state}: .*\\(`move {early} {after}`\\)", "unyes", early, "--why", "x")
            self.t.move(early, after)

    def test_unyes_refuses_a_status_the_tool_does_not_know_in_one_line(self) -> None:
        one = self.approved_by_the_owner()
        path = self.t.find(one)[0]
        text = path.read_text()
        for status in ("aproved", "Approved", ""):
            path.write_text(text.replace("\nstatus: proposed\n", f"\nstatus: {status}\n"))  # by hand: the tool writes no such one
            with self.subTest(status=status):
                self.refuses(f"{one}: its status '{status}' is not one the tool knows.*write one of discovered, analyzed, "
                             f".* in open/{path.name} by hand", "unyes", one, "--why", "x")

    def building(self, state: str) -> str:
        """An approved ticket of the owner's yes, taken on to `state` with a builder and a reviewer."""
        one = self.approved_by_the_owner(state="approved")
        self.t.set_field(one, "assignee", "coder-1")
        self.t.set_field(one, "reviewer", "code-reviewer")
        for step in self.t.ORDER[self.t.ORDER.index("implementing"):self.t.ORDER.index(state) + 1]:
            self.t.move(one, step)
        return one

    def test_unyes_names_the_ticket_that_holds_a_path_of_the_way_back(self) -> None:
        ways = (("implementing", True, ("implementing", "approved")),
                ("testing", True, ("testing", "implementing", "approved")),
                ("review", True, ("review", "implementing", "approved")),
                ("review", False, ("implementing", "approved")))
        for state, held, steps in ways:
            with self.subTest(state=state, held=held):
                one = self.building(state)
                if held:
                    self.t.move(one, "blocked", why="later")
                other = self.building("implementing")  # the same paths: nothing holds them for `one` now
                was = "blocked" if held else state
                way = ", then ".join(f"`move {one} {step}`" for step in steps)
                self.refuses(f"{one} is {was}: its yes cannot be taken back while a path of it is being built by {other}, "
                             f"which is implementing \\(app/src/ and app/src/\\)\\. Once no ticket builds there: {way}, "
                             "then `unyes` again", "unyes", one, "--why", "x")
                self.t.move(other, "testing")
                self.refuses(f"by {other}, which is testing ", "unyes", one, "--why", "x")
                self.t.move(other, "review")  # it has left: the way the line named leads on
                for step in steps:
                    self.accepted("move", one, step)
                self.accepted("unyes", one, "--why", "x")

    def test_unyes_of_a_held_review_ticket_names_a_move_that_its_verdicts_let_through(self) -> None:
        commit = self.commit(app__src__x="one")
        for given in ("accept", "fix", None):  # the reviewer's newest word; None: the Log holds only another's
            with self.subTest(given=given):
                one = self.building("testing")
                if given:
                    self.verdict(one, given, commit)
                else:
                    self.verdict(one, "accept", commit, by="another-reviewer")
                if given == "accept":
                    self.accepted("move", one, "review", "--commit", commit)
                else:  # past the tool: a ticket in review whose newest verdict does not pass
                    path, t = self.t.find(one)
                    self.t.write(path, {**t, "status": "review"}, self.t.body_of(path))
                self.t.move(one, "blocked", why="later")
                other = self.building("implementing")
                code, _, line = self.command("unyes", one, "--why", "x")
                self.assertEqual((code, len(line.splitlines())), (1, 1), line)
                if given != "accept":
                    holds = f"{given} as the newest one of theirs" if given else "no verdict of theirs"
                    self.assertIn(f"the Log holds {holds}; without an accept only `move {one} rejected --why ...` is open", line)
                    self.assertIn(f"`log {one} \"...\" --by code-reviewer --verdict accept --commit SHA`: ", line)
                self.t.move(other, "testing")
                self.t.move(other, "review")  # it has left
                if given != "accept":
                    self.refuses("", "move", one, "review", "--commit", commit)
                    self.verdict(one, "accept", commit)
                named = re.findall(r"`(move [^`]*)`", line.rsplit(": ", 1)[1])
                self.assertEqual(len(named), 3, line)
                for words in named:  # each as the line has it
                    self.accepted(*words.replace("SHA", commit).split())
                self.accepted("unyes", one, "--why", "x")

    def test_unyes_in_implementing_is_not_held_up_by_a_shared_path(self) -> None:
        one = self.building("implementing")
        other = self.approved_by_the_owner(state="approved")
        path, t = self.t.find(other)  # past the tool, which would not let two tickets build one path
        self.t.write(path, {**t, "status": "implementing", "assignee": "coder-2"}, self.t.body_of(path))
        self.refuses(f"{one} is implementing: move it back to `approved` first \\(`move {one} approved`\\)",
                     "unyes", one, "--why", "x")

    def test_log_refuses_a_text_that_would_be_the_tools_line_for_a_yes_taken_back(self) -> None:
        one = self.new()
        for text in ('the owner\'s yes taken back: "2026-12-28: Yes.". Reason: x',
                     '  the owner\'s yes taken back, approved to proposed:\n"2026-12-28: Yes.". Reason: x '):
            with self.subTest(text=text):
                self.refuses("that text is the tool's own line for a yes taken back", "log", one, text)
        for text in ("the owner's yes taken back: by mistake", 'read: the owner\'s yes taken back: "a". Reason: b'):
            self.accepted("log", one, text)


class Watched(History):
    """A ticket whose paths cover a file the evidence check watches (TLS-329), beside a copy of the real check."""

    WHY = "this file is watched by the evidence check: the change needs the owner's yes for its table, or another way"

    def setUp(self) -> None:
        super().setUp()
        (self.repo / "tests").mkdir()
        shutil.copy(REPO / "tests/evidence_check.py", self.repo / "tests/evidence_check.py")

    def warned(self, errors: str) -> list[tuple[str, str]]:
        """(ticket, file) of each warning line."""
        said = re.findall(r"(?m)^warning: (\S+): (\S+): (.*)$", errors)
        self.assertEqual({why for _, _, why in said} - {self.WHY}, set())
        return [(ticket_id, name) for ticket_id, name, _ in said]

    def proposed(self, paths: str, title: str = "A fault", **more) -> tuple[str, list]:
        """A proposed ticket on these paths with all its sections, and what `set ID paths` warned of."""
        one = self.new(title, **more)
        code, _, errors = self.command("set", one, "paths", paths)
        self.assertEqual(code, 0, errors)
        self.fill(one)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        return one, self.warned(errors)

    def test_the_file_is_named_when_written_and_by_check_and_the_ticket_is_not_approved(self) -> None:
        one, said = self.proposed("app/src/monotype/sim.c")
        self.assertEqual(said, [(one, "app/src/monotype/sim.c")])
        self.assertEqual(self.command("board")[0], 0)
        code, out, errors = self.command("check")
        self.assertEqual((code, out, self.warned(errors)), (0, "1 tickets, 0 faults", [(one, "app/src/monotype/sim.c")]))
        self.refuses(f"{one}: app/src/monotype/sim.c: this file is watched by the evidence check: the change needs the owner's yes", "move", one, "approved")
        self.t.move(one, "rejected", why="not done")
        self.assertEqual(self.warned(self.command("check")[2]), [])  # a closed ticket is history

    def test_with_needs_owner_and_the_yes_it_is_approved(self) -> None:
        one, said = self.proposed("app/src/monotype/sim.c, tests/evidence_check.py", owner=True)
        self.assertEqual(said, [(one, "app/src/monotype/sim.c")])
        self.refuses("needs the owner's yes, and none is recorded", "move", one, "approved")
        self.t.owner_yes(one, "2026-12-29", "Yes.")
        self.assertEqual(self.command("move", one, "approved")[0], 0)
        self.assertEqual(self.t.faults(), [])

    def test_a_recorded_yes_without_needs_owner_asks_for_the_field(self) -> None:
        one, _ = self.proposed("app/src/monotype/sim.c")
        self.t.owner_yes(one, "2026-12-29", "Yes.")
        self.refuses(f"then `set {one} needs_owner yes`", "move", one, "approved")
        self.t.set_field(one, "needs_owner", "yes")
        self.assertEqual(self.command("move", one, "approved")[0], 0)

    def test_a_held_ticket_does_not_go_back_to_approved_past_it(self) -> None:
        one, _ = self.proposed("docs/a.md")
        self.t.move(one, "approved")
        self.t.move(one, "blocked", why="it waits")
        self.t.set_field(one, "paths", "app/include/monotype_sim.h")
        self.refuses("app/include/monotype_sim.h: this file is watched", "move", one, "approved")

    def test_other_paths_get_no_warning(self) -> None:
        for name in ("agents/results/rounds.md", "agents/sim/calibration/MACHINE.md"):  # ALLOWED lets these grow or differ
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("a line\n")
        one, said = self.proposed("app/src/monotype/monotype.c, docs/*.md, agents/results/rounds.md, "
                                  "agents/sim/calibration/MACHINE.md, agents/results/new/report.md, tests/evidence_check.py")
        self.assertEqual((said, self.command("move", one, "approved")[0], self.warned(self.command("check")[2])), ([], 0, []))

    def test_folders_patterns_and_the_files_under_the_watched_folders(self) -> None:
        self.commit(agents__results__old__report="as it was\n", agents__mcp__saves__a="a save")
        for paths, name in (("app/src/monotype/", "app/src/monotype/sim.c"), ("app/src/monotype/s*.c", "app/src/monotype/sim.c"),
                            ("agents/mcp/harness.lua", "agents/mcp/harness.lua"), ("agents/results/old/report", "agents/results/old/report"),
                            ("agents/results/old/", "agents/results/old/report"), ("agents/mcp/saves/*", "agents/mcp/saves/a"),
                            ("docs/, agents/results/architecture-audit.md", "agents/results/architecture-audit.md")):
            with self.subTest(paths=paths):
                self.assertEqual(self.t.watched(paths), name)
        for paths in ("app/src/monotype/loss.c", "agents/results/new/", "agents/mcp/play/", "-"):
            with self.subTest(paths=paths):
                self.assertEqual(self.t.watched(paths), "")

    def test_a_pinned_file_stays_watched_where_the_table_lets_it_differ(self) -> None:
        (self.repo / "tests/evidence_check.py").write_text(
            'FOLDERS = []\nFILES = ["a/free", "a/pinned"]\nALLOWED = {"a/free": 1, "a/pinned": 1}\nPINNED = {"a/pinned": "id"}\n'
            'raise SystemExit("the script was run")\n')
        self.assertEqual((self.t.watched("a/free"), self.t.watched("a/pinned")), ("", "a/pinned"))

    def test_lists_that_cannot_be_read_pass_nothing(self) -> None:
        one, _ = self.proposed("docs/a.md")
        (self.repo / "tests/evidence_check.py").write_text("FOLDERS = []\nFILES = more()\n")
        self.refuses("tests/evidence_check.py: its lists .* cannot be read", "move", one, "approved")
        self.assertIn("warning: no ticket's paths are held against the evidence check's lists", self.command("check")[2])

    def test_a_proposal_is_warned_of_when_it_is_filed(self) -> None:
        file = self.repo / "proposals.md"
        file.write_text(THREE.replace("app/src/monotype/data/bosses.h", "app/src/monotype/sim.c"))
        self.t.new("tools", "The first", what="What is wrong.")  # the third proposal depends on it
        code, _, errors = self.command("propose", str(file))
        self.assertEqual((code, self.warned(errors)), (0, [("BAL-001", "app/src/monotype/sim.c")]), errors)

    def test_the_lists_read_are_those_of_the_real_check(self) -> None:
        spec = importlib.util.spec_from_file_location("evidence_listed", REPO / "tests/evidence_check.py")
        check = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(check)
        tool = load(REPO / "agents/tickets")
        lists = tool.evidence_lists()
        self.assertEqual((lists["FOLDERS"], lists["FILES"], lists["PINNED"]), (check.FOLDERS, check.FILES, list(check.PINNED)))
        self.assertLessEqual(set(lists["ALLOWED"]), set(check.ALLOWED))


class RealDay(Made):
    """Made-up tickets on a copy of the tool that keeps the real day, as Real's does."""

    def test_a_yes_dated_tomorrow_is_refused_and_one_dated_today_accepted(self) -> None:
        self.t = load(self.here, fixed_day=None)
        one = self.new(owner=True)
        self.t.move(one, "analyzed")
        self.t.move(one, "proposed")
        now = datetime.datetime.now(datetime.timezone.utc).date()  # not the tool's today(): that is what is tried here
        today, tomorrow = now.isoformat(), (now + datetime.timedelta(days=1)).isoformat()
        with self.refused("not a day up to today"):
            self.t.owner_yes(one, tomorrow, "Yes.")
        self.assertEqual(self.get(one)["owner_yes"], "-")
        self.fill(one)
        self.t.owner_yes(one, today, "Yes.")
        self.assertEqual(self.get(one)["owner_yes"], f"{today}: Yes.")
        self.assertEqual(self.t.faults(), [])


class Real(unittest.TestCase):
    """The repository's own tickets."""

    def setUp(self) -> None:
        self.t = load(REPO / "agents/tickets", fixed_day=None)

    def test_check(self) -> None:
        self.assertEqual(self.t.faults(), [])
        rows = self.t.tickets()
        old = self.t.migrated()
        self.assertEqual(len(old), 274)
        self.assertEqual(sum(was == "done" for was, _ in old.values()), 243)
        self.assertTrue(set(old) <= {t["id"] for _, t in rows})
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.t.main(["check"]), 0)

    def test_every_builder_of_an_archived_ticket_is_still_read(self) -> None:
        """Only the whole line `set` writes names a builder: no ticket that was closed before loses one, or needs a change."""
        archived = [path for path, _ in self.t.tickets() if path.parent.name == "archive"]
        self.assertTrue(archived)
        for path in archived:
            body = self.t.body_of(path)
            written = re.findall(r"(?m)^- [0-9-]+, [^:\n]+: assignee set to '([^']*)'", self.t.section(body, "Log"))
            with self.subTest(ticket=path.name):
                self.assertEqual(self.t.earlier_builders(body), written)

    def test_the_board_and_the_closed_file_list_every_ticket(self) -> None:
        self.assertEqual(listing_faults(self.t, REPO / "agents/tickets"), [])


if __name__ == "__main__":
    unittest.main()
