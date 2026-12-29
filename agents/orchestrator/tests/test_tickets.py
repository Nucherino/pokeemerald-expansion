"""agents/tickets/ticket.py on made-up tickets in a folder of their own, and its check on the real ones.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import importlib.util
import io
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


def load(folder: Path):
    """The tool as a module of its own, looking at `folder` instead of the real tickets."""
    spec = importlib.util.spec_from_file_location("ticket_checked", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.HERE = folder
    module.today = lambda: "2026-12-29"
    return module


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

    def to(self, ticket_id: str, state: str) -> None:
        """Along the legal way to `state`, giving each step what it needs."""
        path, t = self.t.find(ticket_id)
        if not self.t.section(self.t.body_of(path), "Accepted when"):
            self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Accepted when", "- the check passes"))
        for name, value in (("assignee", "coder-1"), ("paths", f"app/{ticket_id}/"), ("tests", "make check"), ("reviewer", "code-reviewer")):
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
        path, t = self.t.find(one)
        self.t.write(path, t, self.t.add_to(self.t.body_of(path), "Accepted when", "- the check passes"))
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
        with self.refused("coder-1 is both its builder and its reviewer"):
            self.t.set_field(one, "reviewer", "coder-1")
        self.assertEqual(self.get(one)["reviewer"], "-")
        self.t.set_field(one, "reviewer", "code-reviewer")
        with self.refused("code-reviewer is both its builder and its reviewer"):
            self.t.set_field(one, "assignee", "code-reviewer")
        self.to(one, "review")
        path, t = self.t.find(one)
        self.t.write(path, {**t, "reviewer": "coder-1"}, self.t.body_of(path))  # written past the tool
        self.assertEqual(self.t.faults(), [f"{path.name}: coder-1 is both its builder and its reviewer"])
        with self.refused("coder-1 built TLS-001 and cannot be its reviewer"):
            self.t.move(one, "complete", why="done")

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

    def test_a_file_with_a_fault_files_nothing(self) -> None:
        self.new("Earlier")
        for change, why in ((lambda text: text.replace("team: text\n", "team: text\nid: TXT-044\n"), "does not name its number or its state"),
                            (lambda text: text.replace("## A third proposal", "## TLS-044 A third proposal"), "a title and no number"),
                            (lambda text: text.replace("team: text\n", "team: text\nstatus: approved\n"), "does not name its number or its state"),
                            (lambda text: text.replace("team: text\n", "team: story\n"), "its team is one of"),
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


class Real(unittest.TestCase):
    """The repository's own tickets."""

    def setUp(self) -> None:
        self.t = load(REPO / "agents/tickets")

    def test_check(self) -> None:
        self.assertEqual(self.t.faults(), [])
        rows = self.t.tickets()
        old = self.t.migrated()
        self.assertEqual(len(old), 274)
        self.assertEqual(sum(was == "done" for was, _ in old.values()), 243)
        self.assertTrue(set(old) <= {t["id"] for _, t in rows})
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.t.main(["check"]), 0)

    def test_the_board_lists_every_ticket(self) -> None:
        board = (REPO / "agents/tickets/BOARD.md").read_text()
        for path, t in self.t.tickets():
            self.assertIn(f"| [{t['id']}]({path.relative_to(REPO / 'agents/tickets').as_posix()}) |", board)


if __name__ == "__main__":
    unittest.main()
