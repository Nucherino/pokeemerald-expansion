"""Builders on machines of their own (TLS-307): the queue's one pool of ten, the hook on a builder's machine, and
agents/orchestrator/build_parts.py with a made-up repository, a bare repository as its origin and clones of it as the
machines. No real machine, session, check or queue is touched, and nothing is pushed anywhere real.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(HERE)]
import build_parts  # noqa: E402
import conf  # noqa: E402
import job_auth  # noqa: E402
import scheduler  # noqa: E402
from test_scheduler import job, queue_of, short  # noqa: E402

REAL = conf.load(REPO / "agents/config/resources.yaml")
NOW, BEFORE = "2027-01-05T10:00:00Z", "2026-12-31T23:00:00Z"
# the approval without its paid rounds, for BEFORE: on that day the play test's entry, whose yes is later, is a fault of the whole approval
NO_ROUNDS = {**REAL, "spending": {name: value for name, value in REAL["spending"].items() if name != "rounds"}}
COMMIT = "1" * 40


def builder(name: str, **more) -> dict:
    """An entry of a builder's machine as docs/WORKFLOWS.md, "Builders on machines of their own", writes it."""
    return {"id": name, "kind": "ticket-build", "where": "pool", "commit": COMMIT, "rom_sha1": "2" * 40, "command": [], "key": f"ticket-build {name}",
            "owner_yes": {"date": "2027-01-01", "words": "the standing yes, made up"}, **more}


class OnePool(unittest.TestCase):
    """The settings as they are: ten machines for builders and checks together."""

    def test_an_eleventh_machine_is_held_whatever_the_ten_are(self) -> None:
        for builders in range(11):
            first = [builder(f"tls-{n}") for n in range(builders)] + [job(f"story-{letter}", "story-check") for letter in "abcdefghij"[builders:]]
            for eleventh, held in ((builder("eleventh"), "10 machines at once for builders and checks together, and 10 pool slots are in use (spending.builders.machines)"),
                                   (job("eleventh", "gate-part"), "10 machines at once, and 10 pool slots are in use (spending.covers.machines)")):
                with self.subTest(builders=builders, eleventh=eleventh["kind"]):
                    queue = queue_of(REAL, *first)
                    self.assertEqual(sum(order.startswith("START") for order in queue.plan(NOW, record=True)), 10)
                    queue.add([eleventh], NOW)
                    for record in (False, True):
                        self.assertEqual(queue.plan(NOW, record=record), [f"HELD: eleventh ({eleventh['kind']}): the spending approval covers {held}."])
                    queue.job("eleventh").update(state="assigned", slot=11)  # a slot written in by hand starts nothing either
                    with self.assertRaisesRegex(scheduler.No, "eleventh may not start: the spending approval covers 10 machines at once"):
                        queue.event("started", "eleventh", NOW)

    def test_eleven_at_one_plan_and_a_slot_that_is_free_again(self) -> None:
        queue = queue_of(REAL, *(builder(f"tls-{n}") for n in range(11)))
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), [f"START {n + 1} tls-{n}" for n in range(10)] + ["HELD tls-10"])
        self.assertEqual(orders[0], f"START: slot 1 takes tls-0 (ticket-build) at commit 1111111111: a session with the brief agents/orchestrator/BUILDER.md and its words "
                                    f"(TICKET, FROM, COMMIT {COMMIT}, SLOT 1, BRANCH claude/build-slot-1).")
        queue.event("started", "tls-0", NOW)
        with self.assertRaisesRegex(scheduler.No, "end the session of slot 1 first"):
            queue.event("done", "tls-0", NOW)
        queue.event("done", "tls-0", NOW, session_ended=True)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 tls-10"])

    def test_a_round_is_counted_apart_and_the_smaller_number_holds(self) -> None:
        settings = copy.deepcopy(REAL)
        settings["spending"]["rounds"] = [{"round": "r6", "kinds": ["sim-share"], "machines": 3, "until": "2027-01-08T19:00:00Z", "approved_on": "2027-01-05", "owner_words": "yes"}]
        queue = queue_of(settings, job("sim", "sim-share"), *(builder(f"tls-{n}") for n in range(11)))
        self.assertEqual(sorted(short(queue.plan(NOW, record=True))), sorted(["HELD tls-10", *(f"START {n + 1} tls-{n}" for n in range(10)), "START 11 sim"]))
        for part in ("covers", "builders"):
            settings = copy.deepcopy(REAL)
            settings["spending"][part]["machines"] = 1
            with self.subTest(part=part):
                self.assertEqual(short(queue_of(settings, job("story", "story-check"), builder("one")).plan(NOW)), ["START 1 story", "HELD one"])

    def test_the_standing_yes_and_what_it_does_not_open(self) -> None:
        self.assertEqual(short(queue_of(REAL, builder("one")).plan("2028-03-01T00:00:00Z")), ["START 1 one"])  # no end day
        for made, now, why in ((builder("one", owner_yes=None), NOW, "has no dated yes of the owner"),
                               (builder("one", owner_yes={"date": "2026-12-31", "words": "made up"}), BEFORE, "the owner's yes for builders' machines is of 2027-01-01")):
            with self.subTest(why=why):
                self.assertIn(why, queue_of(NO_ROUNDS if now == BEFORE else REAL, made).plan(now)[0])
        self.assertEqual(short(queue_of(NO_ROUNDS, job("story", "story-check", owner_yes={"date": "2026-12-31", "words": "made up"})).plan(BEFORE)), ["START 1 story"])
        without = copy.deepcopy(REAL)
        del without["spending"]["builders"]
        self.assertIn("it has no entry for builders' machines that names them (spending.builders)", queue_of(without, builder("one")).plan(NOW)[0])
        for kind in (*job_auth.PLAY_KINDS, "sim-share", "idle-sim", "research"):  # each still needs the owner's own yes
            self.assertTrue(job_auth.needs_own_yes(kind, REAL["job_kinds"][kind]), kind)
        with self.assertRaisesRegex(scheduler.No, "a machine of its own"):
            queue_of(REAL, builder("one", where="here"))
        with self.assertRaisesRegex(scheduler.No, "has no command"):
            queue_of(REAL, builder("one", command=["make"]))

    def test_an_entry_that_is_not_whole_is_a_settings_fault(self) -> None:
        round_ = {"round": "r6", "kinds": ["ticket-build"], "machines": 9, "until": "2027-01-08T19:00:00Z", "approved_on": "2027-01-05", "owner_words": "yes"}
        cases = [({"kinds": kinds}, why) for kinds, why in ((["sim-share"], "sim-share, which is not a builder's machine"), (["ticket-build", "fleet-share"], "fleet-share, which is not"),
                                                            (["story-check"], "story-check, which is not"), ([], "names no kinds"), (["mining"], "mining, which is not"))]
        cases += [({"machines": number}, "no number of machines at once") for number in (None, 0, "5", True)]
        cases += [({"until": value}, "no last moment") for value in (None, "never", "2027-02-01")] + [({"owner_words": " "}, "no words of the owner"), ({"approved_on": None}, "no day")]
        for change, why in cases:
            settings = copy.deepcopy(REAL)
            settings["spending"]["builders"].update(change)
            with self.subTest(change=change):
                self.assertIn(why, scheduler.settings_fault(settings))
                self.assertIn(why, scheduler.spending_ok(settings, "ticket-build", NOW))
        settings = copy.deepcopy(REAL)
        settings["spending"]["rounds"] = [round_]
        self.assertIn("a builder's machine is counted with the checks' alone", scheduler.settings_fault(settings))
        for value in (1, 3, False, None, "0"):  # a failed builder is not started again with no word from anyone
            settings = copy.deepcopy(REAL)
            settings["job_kinds"]["ticket-build"]["retries"] = value
            with self.subTest(retries=value):
                self.assertIn(f"the kind ticket-build has retries {value!r}, and a builder's machine has 0", scheduler.settings_fault(settings))
        for change in ({"commands": [{"start": ["uv", "run", "agents/sim/sim.py"], "rest": ""}]}, {"detached": ["agents/players/batch.sh"]}, {"groups": ["players"]}, {"emulators": 4}):
            settings = copy.deepcopy(REAL)  # the kind's name alone opens nothing: what it may run is read
            settings["job_kinds"]["ticket-build"].update(change)
            with self.subTest(kind=change):
                self.assertIn("ticket-build, which is not a builder's machine", scheduler.settings_fault(settings))
                self.assertTrue(job_auth.needs_own_yes("ticket-build", settings["job_kinds"]["ticket-build"]))


TICKET = "---\nid: TLS-{0}\nteam: tools\npaths: {1}\n---\n\n## What\nmade up\n"


class Machines(unittest.TestCase):
    """`here` is the orchestrator's checkout on a landing branch; each machine is a clone, brought to the commit as
    BUILDER.md says. Three open tickets: TLS-1 and TLS-3 may change src/, TLS-2 docs/ and agents/orchestrator/."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.here, self.origin = self.root / "here", self.root / "origin.git"
        self.env = {**{name: value for name, value in os.environ.items() if not name.startswith(("GIT_", "MONOTYPE_"))},
                    "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig"), "GIT_CONFIG_NOSYSTEM": "1", "PYTHONDONTWRITEBYTECODE": "1"}
        (self.root / "gitconfig").write_text("[user]\n\tname = made up\n\temail = made-up@example.invalid\n[init]\n\tdefaultBranch = dev\n[advice]\n\tdetachedHead = false\n")
        for name in ("build_parts.py", "gate_parts.py", "pre_push.py", "conf.py", "locks.py", "scheduler.py", "run_job.py", "job_auth.py"):
            (self.here / "agents/orchestrator").mkdir(parents=True, exist_ok=True)
            shutil.copy(HERE.parent / name, self.here / "agents/orchestrator" / name)
        (self.here / "agents/tickets/open").mkdir(parents=True)
        shutil.copy(REPO / "agents/tickets/ticket.py", self.here / "agents/tickets/ticket.py")
        shutil.copytree(REPO / ".githooks", self.here / ".githooks")
        for number, paths in ((1, "src/"), (2, "docs/, agents/orchestrator/"), (3, "src/")):
            self.write(f"agents/tickets/open/TLS-{number}-made-up.md", TICKET.format(number, paths))
        for path, words in (("src/game.txt", "one\n"), ("docs/a.md", "a\n"), ("agents/orchestrator/queue.json", "{}\n"), (".gitignore", "agents/runs/\n__pycache__/\n")):
            self.write(path, words)
        subprocess.run(["git", "init", "-q", "--bare", str(self.origin)], check=True, env=self.env)
        self.git("init", "-q")
        self.git("remote", "add", "origin", str(self.origin))
        self.start = self.commit("the start")
        self.git("push", "-q", "origin", "dev")
        self.git("checkout", "-q", "-b", "claude/landing")

    def write(self, path: str, words: str, at: Path | None = None) -> None:
        file = (at or self.here) / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(words)

    def run_git(self, *words: str, at: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(at or self.here), *words], capture_output=True, text=True, env=self.env)

    def git(self, *words: str, at: Path | None = None) -> str:
        done = self.run_git(*words, at=at)
        self.assertEqual(done.returncode, 0, f"git {' '.join(words)}: {done.stderr}")
        return done.stdout.strip()

    def commit(self, message: str, at: Path | None = None) -> str:
        self.git("add", "-A", at=at)
        self.git("commit", "-q", "--allow-empty", "-m", message, at=at)
        return self.git("rev-parse", "HEAD", at=at)

    def tool(self, *words: str, at: Path | None = None, code: int = 0) -> str:
        at = at or self.here
        done = subprocess.run([sys.executable, str(at / "agents/orchestrator/build_parts.py"), *words], capture_output=True, text=True, env=self.env, timeout=100, cwd=at)
        self.assertEqual(done.returncode, code, f"{' '.join(words)}\n{done.stdout}{done.stderr}")
        return done.stdout + done.stderr

    def machine(self, slot: int, start: str | None = None) -> Path:
        """A fresh clone after step 1 and 2 of BUILDER.md."""
        at = self.root / f"machine-{slot}"
        subprocess.run(["git", "clone", "-q", str(self.origin), str(at)], check=True, env=self.env)
        self.git("config", "core.hooksPath", ".githooks", at=at)
        self.git("config", "monotype.buildSlot", str(slot), at=at)
        self.git("checkout", "-q", "-B", f"claude/build-slot-{slot}", start or self.start, at=at)
        return at

    def report(self, ticket: int, slot: int, commit: str, **more) -> dict:
        return {"ticket": f"TLS-{ticket}", "slot": slot, "from": self.start, "commit": commit, "summary": "made up", "checks": [{"command": "true", "exit_code": 0, "result": "1 of 1"}],
                "review": {"verdict": "accept", "commit": commit, "fix_rounds": 1, "findings": [{"finding": "made up", "must_fix": True, "fixed": True}]},
                "not_done": "nothing", "minutes": 12, **more}

    def publish(self, at: Path, report: dict, code: int = 0) -> str:
        file = self.root / "report.json"
        file.write_text(json.dumps(report))
        return self.tool("publish", "--branch", f"claude/build-slot-{at.name.rsplit('-', 1)[1]}", "--report", str(file), at=at, code=code)

    def built(self, slot: int, ticket: int, path: str, words: str, **more) -> Path:
        at = self.machine(slot)
        self.write(path, words, at=at)
        self.publish(at, self.report(ticket, slot, self.commit(f"TLS-{ticket}: made up", at=at), **more))
        return at

    def fetch(self) -> None:
        self.git("fetch", "-q", "--prune", "origin", "+refs/heads/claude/build-slot-*:refs/remotes/origin/claude/build-slot-*")

    def on_origin(self) -> str:
        return self.git("ls-remote", "origin")

    # -- the hook --------------------------------------------------------------------------------------------------
    def test_a_builders_machine_pushes_its_own_branch_and_no_other(self) -> None:
        at = self.machine(3)
        self.write("src/game.txt", "two\n", at=at)
        self.commit("the work", at=at)
        before = self.on_origin()
        targets = ("HEAD:dev", "HEAD:master", "HEAD:refs/heads/claude/build-slot-4", "HEAD:refs/heads/claude/build-slot-30", "HEAD:refs/heads/claude/check-slot-3", "HEAD:refs/heads/claude/landing", "HEAD:refs/tags/v1", ":dev")
        for target in targets:
            with self.subTest(target=target):
                done = self.run_git("push", "origin", target, at=at)
                self.assertNotEqual(done.returncode, 0)
                self.assertIn("this is a builder's machine, and it pushes its own branch only (claude/build-slot-3)", done.stderr)
        both = self.run_git("push", "origin", "HEAD:refs/heads/claude/build-slot-3", "HEAD:refs/heads/claude/other", at=at)
        self.assertNotEqual(both.returncode, 0)  # git asks once for a push of two: neither goes
        self.assertEqual(self.on_origin(), before)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-3", at=at)
        self.git("commit", "-q", "--amend", "-m", "another history", at=at)
        for target, why in (("+HEAD:refs/heads/claude/build-slot-3", "not a fast-forward"), (":refs/heads/claude/build-slot-3", "is not deleted from a builder's machine")):
            with self.subTest(target=target):
                self.assertIn(why, self.run_git("push", "origin", target, at=at).stderr)

    def test_what_makes_a_checkout_a_builders_machine(self) -> None:
        at = self.machine(3)
        self.commit("the work", at=at)  # git asks no hook about a push that changes nothing
        push = lambda target: self.run_git("push", "origin", f"HEAD:refs/heads/{target}", at=at)  # noqa: E731
        self.git("checkout", "-q", "--detach", at=at)  # the setting alone
        self.assertIn("its own branch only (claude/build-slot-3)", push("claude/other").stderr)
        self.git("checkout", "-q", "claude/build-slot-3", at=at)
        self.git("config", "--unset", "monotype.buildSlot", at=at)  # the branch alone
        for target in ("dev", "claude/other"):  # the second is asked about because of the branch that is checked out, and only so
            self.assertIn("its own branch only (claude/build-slot-3)", push(target).stderr)
        self.git("tag", "claude/build-slot-3", at=at)  # a tag of the same name changes how git shortens the branch's
        self.assertIn("its own branch only (claude/build-slot-3)", push("claude/other").stderr)
        self.git("tag", "-d", "claude/build-slot-3", at=at)
        for value in ("4", "", "x", "3; true", "03"):  # not the same slot, or none: nothing goes at all
            self.git("config", "monotype.buildSlot", value, at=at)
            for target in ("claude/build-slot-3", "claude/build-slot-4", "dev"):
                with self.subTest(value=value, target=target):
                    self.assertIn("which one cannot be told", push(target).stderr)
        self.git("config", "core.hooksPath", ".githooks")  # the orchestrator's checkout is none: its work branches go as before
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/some-branch")
        self.assertNotIn("builder", self.run_git("push", "origin", "HEAD~0:refs/heads/dev", "--force").stderr)

    # -- the report ------------------------------------------------------------------------------------------------
    def test_a_report_with_a_missing_or_wrong_field_is_refused(self) -> None:
        whole = self.report(1, 1, COMMIT)
        self.assertEqual(build_parts.report_fault(whole), "")
        for name in whole:
            with self.subTest(missing=name):
                self.assertEqual(build_parts.report_fault({key: value for key, value in whole.items() if key != name}), f"the report has no {name}")
        for name in whole["review"]:
            self.assertEqual(build_parts.report_fault({**whole, "review": {key: value for key, value in whole["review"].items() if key != name}}), f"the report's review has no {name}")
        for change, why in (({"note": "x"}, "not defined: note"), ({"summary": " "}, "summary is not of its form"), ({"not_done": ""}, "not_done is not"), ({"minutes": "12"}, "minutes is not"),
                            ({"minutes": float("nan")}, "minutes is not"), ({"minutes": float("inf")}, "minutes is not"),
                            ({"summary": "half \ud800"}, "summary is not"), ({"not_done": "\udfff"}, "not_done is not"), ({"\ud800\x1b": 1}, r"not defined: \ud800\x1b"),
                            ({"checks": [{"command": "x", "exit_code": 0, "result": "\ud800"}]}, "a check of the report: result is not"),
                            ({"review": {**whole["review"], "findings": [{"finding": "\ud800", "must_fix": False, "fixed": False}]}}, "a finding of the report: finding is not"), ({"slot": True}, "slot is not"), ({"from": "1" * 39}, "from is not"), ({"ticket": "../x"}, "ticket is not"),
                            ({"checks": [{"command": "x", "result": "y"}]}, "a check of the report has no exit_code"), ({"checks": []}, "names no check that ran"),
                            ({"review": {**whole["review"], "verdict": "fine"}}, "verdict is not"), ({"review": {**whole["review"], "fix_rounds": 3}}, "fix_rounds is not"),
                            ({"review": {**whole["review"], "commit": "3" * 40}}, "accept of 3333333333, and the work ends at 1111111111"),
                            ({"review": {**whole["review"], "commit": None}}, "names a commit when there was a review"),
                            ({"review": {**whole["review"], "findings": [{"finding": "it breaks", "must_fix": True, "fixed": False}]}}, "beside a must-fix that is not fixed: it breaks"),
                            ({"review": {**whole["review"], "findings": [{"finding": "it breaks"}]}}, "a finding of the report has no must_fix, fixed")):
            with self.subTest(change=change):
                self.assertIn(why, build_parts.report_fault({**whole, **change}))
        for value in (None, [], "x"):
            self.assertEqual(build_parts.report_fault(value), "the report is not a list of fields")

    # -- publish ---------------------------------------------------------------------------------------------------
    def test_publish_adds_the_report_and_refuses_what_is_not_the_tickets(self) -> None:
        at = self.machine(2)
        self.write("docs/a.md", "b\n", at=at)
        work = self.commit("TLS-2: made up", at=at)
        report = self.report(2, 2, work)
        before = self.on_origin()
        self.assertIn("the report has no minutes", self.publish(at, {key: value for key, value in report.items() if key != "minutes"}, code=2))
        self.assertIn("the report is of", self.publish(at, self.report(2, 3, work), code=2))
        self.assertIn("does not hold one open ticket TLS-9", self.publish(at, self.report(9, 2, work), code=2))
        self.assertIn("the work changes what is not the ticket's: docs/a.md", self.publish(at, self.report(1, 2, work), code=2))
        self.write("docs/new.md", "x\n", at=at)
        self.assertIn("not committed: ?? docs/new.md", self.publish(at, report, code=2))
        (at / "docs/new.md").unlink()
        for path in ("agents/orchestrator/queue.json", "agents/tickets/open/TLS-2-made-up.md"):  # the first lies in the ticket's own paths
            self.write(path, "changed\n", at=at)
            odd = self.commit("not the builder's", at=at)
            self.assertIn(f"not the ticket's: {path}", self.publish(at, self.report(2, 2, odd), code=2))
            self.git("reset", "-q", "--hard", work, at=at)
        self.git("config", "--unset", "core.hooksPath", at=at)
        self.assertIn("the hook is not installed here", self.publish(at, report, code=2))
        self.git("config", "core.hooksPath", ".githooks", at=at)
        self.git("config", "--unset", "monotype.buildSlot", at=at)
        self.assertIn("is not the builder's machine of claude/build-slot-2", self.publish(at, report, code=2))
        self.git("config", "monotype.buildSlot", "2", at=at)
        self.assertEqual(self.on_origin(), before)

        said = self.publish(at, report)
        self.assertIn("TLS-2: accept, 12 minutes; published on claude/build-slot-2 as ", said)
        self.assertEqual((self.git("rev-parse", "HEAD", at=at), self.git("status", "--porcelain", at=at)), (work, ""))  # the checkout is as it was
        self.fetch()
        tip = self.git("rev-parse", "origin/claude/build-slot-2")
        self.assertEqual(self.git("diff", "--name-status", work, tip), f"A\tagents/results/builds/TLS-2.from-{self.start[:8]}.json")
        self.assertIn(f"already published: claude/build-slot-2 holds this report as {tip}", self.publish(at, report))
        self.assertIn("which this work does not start from", self.publish(at, {**report, "minutes": 13}, code=2))

    def test_a_file_that_one_commit_adds_and_the_next_removes_is_refused(self) -> None:
        """The two ends of the work are alike, and the file would be in the landing branch's history."""
        at = self.machine(1)
        self.write("src/game.txt", "two\n", at=at)
        self.commit("TLS-1: made up", at=at)
        self.write("docs/big.bin", "a ROM\n", at=at)
        odd = self.commit("TLS-1: too much", at=at)
        (at / "docs/big.bin").unlink()
        work = self.commit("TLS-1: taken out", at=at)
        self.assertEqual(self.git("diff", "--name-only", self.start, work, at=at), "src/game.txt")
        why = f"the work changes what is not the ticket's: docs/big.bin (in {odd[:10]})"
        report = self.report(1, 1, work)
        self.assertIn(why, self.publish(at, report, code=2))
        self.assertNotIn("build-slot", self.on_origin())
        self.write(f"agents/results/builds/TLS-1.from-{self.start[:8]}.json", json.dumps(report), at=at)  # pushed by hand, past the script
        self.commit("a report by hand", at=at)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-1", at=at)

        at = self.machine(2)  # the file comes in by a merge and goes again
        self.git("checkout", "-q", "-b", "aside", at=at)
        self.write("src/other.txt", "x\n", at=at)
        aside = self.commit("TLS-2: aside", at=at)
        self.git("checkout", "-q", "claude/build-slot-2", at=at)
        self.write("docs/a.md", "b\n", at=at)
        self.commit("TLS-2: made up", at=at)
        self.git("merge", "-q", "--no-ff", "-m", "TLS-2: merged", "aside", at=at)
        (at / "src/other.txt").unlink()
        self.assertIn(f"not the ticket's: src/other.txt (in {aside[:10]})", self.publish(at, self.report(2, 2, self.commit("TLS-2: taken out", at=at)), code=2))

        self.fetch()
        first = self.git("rev-parse", "HEAD")
        self.assertIn(f"origin/claude/build-slot-1: NOT PUBLISHED: {why}", self.tool("list", code=1))
        self.assertIn(why, self.tool("merge", "--into", "claude/landing", "origin/claude/build-slot-1", code=2))
        self.assertEqual(self.git("rev-parse", "HEAD"), first)

    def test_a_start_that_only_the_machine_has_is_refused(self) -> None:
        """A `from` after the work's first commit would hide that commit from the question of the paths."""
        at = self.machine(1)
        self.write("docs/big.bin", "a ROM\n", at=at)
        late = self.commit("TLS-1: too much", at=at)
        self.write("src/game.txt", "two\n", at=at)
        report = {**self.report(1, 1, self.commit("TLS-1: made up", at=at)), "from": late}
        why = f"the report's from, {late[:10]}, is on no fetched branch but a builder's own"
        self.assertIn(why, self.publish(at, report, code=2))
        self.assertNotIn("build-slot", self.on_origin())
        self.write(f"agents/results/builds/TLS-1.from-{late[:8]}.json", json.dumps(report), at=at)  # pushed by hand, past the script
        self.commit("a report by hand", at=at)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-1", at=at)
        tip = self.git("rev-parse", "HEAD", at=at)  # the machine's own branch is fetched there now, and is none to start from
        self.assertIn(why, self.publish(at, {**self.report(1, 1, tip), "from": late}, code=2))
        self.fetch()
        self.assertIn(f"origin/claude/build-slot-1: NOT PUBLISHED: {why}", self.tool("list", code=1))

    def test_a_machine_that_stopped_early_still_publishes_and_is_not_merged(self) -> None:
        at = self.machine(1)
        none = {"verdict": "not-reviewed", "commit": None, "fix_rounds": 0, "findings": []}
        self.publish(at, self.report(1, 1, self.start, checks=[], review=none, not_done="all of it: the build failed"))
        self.fetch()
        listed = self.tool("list")
        self.assertIn("origin/claude/build-slot-1: TLS-1: not-reviewed; 0 of 0 checks ended with 0; 0 files changed", listed)
        self.assertIn("  not done: all of it: the build failed", listed)
        self.assertIn("its reviewer's verdict is not-reviewed. Nothing is merged", self.tool("merge", "--into", "claude/landing", "origin/claude/build-slot-1", code=2))

    # -- list and merge --------------------------------------------------------------------------------------------
    def test_list_says_which_have_published(self) -> None:
        self.assertIn("0 builders' branches fetched from origin: 0 published, 0 not", self.tool("list"))
        self.built(1, 1, "src/game.txt", "two\n", checks=[{"command": "made up", "exit_code": 1, "result": "2 of 3"}])
        at = self.machine(2)
        self.write("docs/a.md", "b\n", at=at)
        self.commit("TLS-2: under way", at=at)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-2", at=at)
        at = self.machine(10)  # pushed by hand, past the script: the branch is read as strictly
        work = self.commit("nothing", at=at)
        bad = self.report(3, 10, work)
        del bad["review"]
        self.write(f"agents/results/builds/TLS-3.from-{self.start[:8]}.json", json.dumps(bad), at=at)
        self.commit("a report by hand", at=at)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-10", at=at)
        self.fetch()
        listed = self.tool("list", code=1).splitlines()
        self.assertTrue(listed[0].startswith("origin/claude/build-slot-1: TLS-1: accept after 1 fix round; 0 of 1 checks ended with 0; 1 files changed"), listed[0])
        self.assertIn("  exit code 1: made up: 2 of 3", listed)
        self.assertIn("  must-fix, fixed: made up", listed)
        self.assertTrue(any(line.startswith("origin/claude/build-slot-2: NOT PUBLISHED: no report") for line in listed))
        self.assertEqual(listed[-2:], ["origin/claude/build-slot-10: NOT PUBLISHED: the report has no review", "3 builders' branches fetched from origin: 1 published, 2 not"])

    def test_list_prints_no_raw_control_character_and_goes_on_after_half_a_one(self) -> None:
        at = self.machine(1)
        bad = self.report(1, 1, self.start, summary="half \ud800")
        self.write(f"agents/results/builds/TLS-1.from-{self.start[:8]}.json", json.dumps(bad), at=at)  # pushed by hand, past the script
        self.commit("a report by hand", at=at)
        self.git("push", "-q", "origin", "HEAD:refs/heads/claude/build-slot-1", at=at)
        at = self.machine(2)
        good = self.report(2, 2, self.start, summary="caf\u00e9 \x1b[2J\nnext")
        good["review"]["findings"] = [{"finding": "a bell \x07", "must_fix": False, "fixed": False}]
        self.publish(at, good)
        self.fetch()
        listed = self.tool("list", code=1)
        self.assertIn('origin/claude/build-slot-1: NOT PUBLISHED: the report: summary is not of its form ("half \\ud800")', listed)
        self.assertIn("origin/claude/build-slot-2: TLS-2: accept", listed)
        self.assertIn("  summary: caf\u00e9 \\x1b[2J next\n", listed)
        self.assertIn("  finding, NOT fixed: a bell \\x07\n", listed)

    def test_merge_takes_the_named_ones_in_order_and_stops_at_a_conflict(self) -> None:
        self.built(1, 1, "src/game.txt", "two\n")
        self.built(2, 2, "docs/a.md", "b\n")
        self.built(3, 3, "src/game.txt", "three\n")
        self.fetch()
        before, first = self.on_origin(), self.git("rev-parse", "HEAD")
        refs = [f"origin/claude/build-slot-{slot}" for slot in (2, 1, 3)]
        said = self.tool("merge", "--into", "claude/landing", *refs, code=1)
        self.assertIn("STOPPED at TLS-3 (origin/claude/build-slot-3): a conflict in src/game.txt. Nothing of it is in claude/landing; merged before it: TLS-2, TLS-1; not tried: none", said)
        self.assertEqual(self.git("log", "--first-parent", "--format=%s", f"{first}..HEAD").splitlines(),
                         ["Merge TLS-1 from origin/claude/build-slot-1 into claude/landing", "Merge TLS-2 from origin/claude/build-slot-2 into claude/landing"])
        self.assertEqual((self.git("status", "--porcelain"), (self.here / "src/game.txt").read_text(), (self.here / "docs/a.md").read_text()), ("", "two\n", "b\n"))
        self.assertFalse((self.here / ".git/MERGE_HEAD").exists())
        self.assertEqual(self.on_origin(), before)  # nothing is pushed
        self.assertIn("TLS-2 (origin/claude/build-slot-2): claude/landing holds it already", self.tool("merge", "--into", "claude/landing", refs[0]))
        self.assertIn("merged here already", self.tool("list"))

    def test_merge_refuses_before_it_merges_anything(self) -> None:
        self.built(1, 1, "src/game.txt", "two\n")
        self.built(2, 2, "docs/a.md", "b\n", review={"verdict": "fix", "commit": "4" * 40, "fix_rounds": 2, "findings": []})
        self.git("checkout", "-q", "-b", "claude/foreign")  # a branch that the landing does not hold, and a build that starts from it
        self.write("src/other.txt", "another ticket's\n")
        self.write("docs/foreign.md", "another ticket's\n")
        foreign = self.commit("work nobody accepted")
        self.git("push", "-q", "origin", "claude/foreign")
        self.git("checkout", "-q", "claude/landing")
        at = self.machine(3, foreign)
        self.write("src/game.txt", "three\n", at=at)
        self.publish(at, {**self.report(3, 3, self.commit("TLS-3: made up", at=at)), "from": foreign})
        self.fetch()
        first = self.git("rev-parse", "HEAD")
        one, two, three = (f"origin/claude/build-slot-{slot}" for slot in (1, 2, 3))
        for words, why in (((one, two), "its reviewer's verdict is fix. Nothing is merged"), ((one, one), "is named twice"), ((one, "claude/landing"), "is not a builder's branch"),
                           ((one, "origin/claude/build-slot-7"), "has no commit origin/claude/build-slot-7"), ((one, three), "it brings what is not the ticket's and not in claude/landing")):
            with self.subTest(why=why):
                self.assertIn(why, self.tool("merge", "--into", "claude/landing", *words, code=2))
        for into in ("dev", "master", "refs/heads/dev", "claude/build-slot-1", "claude/check-slot-1"):
            self.assertIn("is no landing branch", self.tool("merge", "--into", into, one, code=2))
        self.assertIn("is not the branch that is checked out", self.tool("merge", "--into", "claude/elsewhere", one, code=2))
        self.git("tag", "dev")  # git then shortens the branch dev to heads/dev
        self.git("checkout", "-q", "-B", "dev", "refs/heads/dev")
        for into in ("dev", "heads/dev", "refs/heads/dev"):
            with self.subTest(into=into):
                self.assertRegex(self.tool("merge", "--into", into, one, code=2), "is no landing branch|is not the branch that is checked out")
        self.assertEqual(self.git("rev-parse", "refs/heads/dev"), self.start)
        self.git("checkout", "-q", "claude/landing")
        self.git("tag", "-d", "dev")
        self.write("src/left.txt", "x\n")
        self.assertIn("not committed: ?? src/left.txt", self.tool("merge", "--into", "claude/landing", one, code=2))
        (self.here / "src/left.txt").unlink()
        self.assertEqual(self.git("rev-parse", "HEAD"), first)
        self.git("config", "monotype.buildSlot", "1")
        self.assertIn("only the orchestrator's merges", self.tool("merge", "--into", "claude/landing", one, code=2))


if __name__ == "__main__":
    unittest.main()
