"""agents/orchestrator/scheduler.py and run_job.py: made-up jobs, a made-up clock, a made-up checkout. Nothing is started.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import copy
import hashlib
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
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import job_auth  # noqa: E402
import scheduler  # noqa: E402

REAL = conf.load(REPO / "agents/config/resources.yaml")
COMMIT, ROM = "1" * 40, "2" * 40
YES = {"date": "2027-01-05", "words": "yes, run it"}
NOW = "2027-01-05T10:00:00Z"
PAST_YES = {"date": "2026-12-01", "words": "yes, run it"}  # for run_job.py, which reads the machine's own clock
SPENDING = {"approved": True, "approved_on": "2027-01-05", "owner_words": "yes, up to the first mark", "allowance_checked": "read from the account's page",
            "marks": [1000000]}
COMMANDS = {"unit-tests": ["make", "check", "-j4"], "story-check": ["uv", "run", "tests/play/story_check.py", "-j", "4"],
            "smoke": ["uv", "run", "tests/play/smoke.py"], "targeted-play": ["agents/players/fleet.sh", "play", "JOB=one-fire"],
            "sim-share": ["uv", "run", "agents/sim/sim.py", "-j", "4"], "fleet-share": ["agents/players/fleet.sh", "play", "JOB=r6-fire"],
            "picture-sheets": ["uv", "run", "tests/play/screens.py"], "research": [], "idle-sim": ["uv", "run", "agents/sim/sim.py", "-j", "4"],
            "script-check": ["python3", "tests/tools_check.py"]}


def job(name: str, kind: str, where: str = "pool", yes: bool = True, **more) -> dict:
    made = {"id": name, "kind": kind, "where": where, "commit": COMMIT, "rom_sha1": ROM, "command": list(COMMANDS[kind]), "key": name, **more}
    if yes:
        made.setdefault("owner_yes", dict(YES))
    return made


def approved(**pool) -> dict:
    """The real settings with a made-up spending approval, and the pool changed as asked. In memory only."""
    settings = copy.deepcopy(REAL)
    settings["spending"] = dict(SPENDING)
    settings["pool"].update(pool)
    return settings


def queue_of(settings: dict, *jobs: dict) -> scheduler.Queue:
    queue = scheduler.Queue({"jobs": []}, settings)
    queue.add(list(jobs), "2027-01-05T09:00:00Z")
    return queue


def short(orders: list[str]) -> list[str]:
    """START slot N job | HELD job | WAITS job | RUN HERE job | LOOK job | STOP job | TICKET job."""
    out = []
    for order in orders:
        word, rest = order.split(": ", 1)
        out.append(f"START {rest.split()[1]} {rest.split()[3]}" if word == "START" else f"{word} {rest.split()[0].rstrip(':')}")
    return out


class AsThingsAre(unittest.TestCase):
    """With agents/config/resources.yaml as it is in the repository: nothing that costs tokens is ever planned."""

    def test_only_free_work_on_this_machine_is_planned(self) -> None:
        queue = queue_of(REAL, job("fleet", "fleet-share"), job("sim-pool", "sim-share"), job("story-pool", "story-check"), job("idle", "idle-sim"),
                         job("one-game", "targeted-play", "here"), job("sim-here", "sim-share", "here"), job("sim-no-yes", "sim-share", "here", yes=False),
                         job("tests", "unit-tests", "here", yes=False), job("thinking", "research"))
        orders = queue.plan(NOW, record=True)
        self.assertEqual(sorted(short(orders)), sorted(["RUN HERE tests", "HELD story-pool", "HELD one-game", "HELD sim-pool", "RUN HERE sim-here",
                                                        "HELD sim-no-yes", "HELD fleet", "HELD thinking", "HELD idle"]))
        why = {order.split()[1]: order for order in orders if order.startswith("HELD")}
        for name in ("fleet", "sim-pool", "story-pool", "one-game", "thinking"):
            self.assertIn("no spending approval is recorded in agents/config/resources.yaml", why[name])
        self.assertIn("idle simulator work is not allowed yet", why["idle"])
        self.assertIn("no simulator work without the owner's approval", why["sim-no-yes"])
        self.assertEqual({j["state"] for j in queue.data["jobs"]}, {"waiting"})  # no slot was given to anything
        self.assertFalse(any(order.startswith("START") for order in orders))

    def test_a_spending_approval_must_be_whole(self) -> None:
        self.assertIn("spending.approved is not true", scheduler.spending_ok(REAL, NOW))
        for left_out, said in (("approved_on", "no day and no words"), ("owner_words", "no day and no words"), ("allowance_checked", "how the allowance was checked"),
                               ("marks", "no marks")):
            settings = approved()
            del settings["spending"][left_out]
            with self.subTest(left_out=left_out):
                self.assertIn(said, scheduler.spending_ok(settings, NOW))
                self.assertEqual(short(queue_of(settings, job("fleet", "fleet-share")).plan(NOW)), ["HELD fleet"])
        late = approved()
        late["spending"]["approved_on"] = "2027-01-06"  # dated tomorrow
        self.assertIn("no day and no words", scheduler.spending_ok(late, NOW))
        self.assertEqual(scheduler.spending_ok(approved(), NOW), "")

    def test_a_yes_must_be_dated_and_not_after_today(self) -> None:
        queue = queue_of(approved(), job("a", "sim-share", owner_yes={"date": "2027-01-06", "words": "yes"}), job("b", "sim-share", yes=False), job("c", "sim-share"))
        self.assertEqual(short(queue.plan(NOW)), ["HELD a", "HELD b", "START 3 c"])
        with self.assertRaisesRegex(scheduler.No, "its owner_yes is not a day and the owner's words"):
            queue.add([job("d", "sim-share", owner_yes={"date": "soon", "words": "yes"})], NOW)


class Order(unittest.TestCase):
    def test_the_owners_order_whatever_order_they_were_queued_in(self) -> None:
        queue = queue_of(approved(slots=5, idle_simulator_allowed=True), job("idle", "idle-sim"), job("thinking", "research"), job("sheets", "picture-sheets"),
                         job("fleet", "fleet-share"), job("sim", "sim-share"), job("one-game", "targeted-play"), job("smoke", "smoke"), job("story", "story-check"))
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 story", "START 2 smoke", "START 3 one-game", "START 4 sim", "START 5 fleet",
                                                               "WAITS sheets", "WAITS thinking", "WAITS idle"])
        self.assertEqual(queue.busy_slots(), {1: "story", 2: "smoke", 3: "one-game", 4: "sim", 5: "fleet"})
        self.assertEqual(short(queue.plan(NOW, record=True)), ["WAITS sheets", "WAITS thinking", "WAITS idle"])  # asked again: nothing is given twice

    def test_first_come_inside_one_priority_and_a_job_keeps_its_slot(self) -> None:
        queue = queue_of(approved(slots=3), job("b", "story-check"), job("a", "story-check"), job("c", "story-check"), job("d", "story-check"))
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 b", "START 2 a", "START 3 c", "WAITS d"])
        queue.add([job("urgent", "unit-tests")], NOW)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["WAITS d", "WAITS urgent"])  # nothing is taken from a slot

    def test_tests_never_wait_for_simulation(self) -> None:
        queue = queue_of(approved(slots=4), *(job(f"sim-{n}", "sim-share") for n in range(5)))
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 3 sim-0", "START 4 sim-1", "WAITS sim-2", "WAITS sim-3", "WAITS sim-4"])
        queue.add([job("story", "story-check"), job("smoke", "smoke"), job("late", "smoke")], NOW)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 story", "START 2 smoke", "WAITS late", "WAITS sim-2", "WAITS sim-3", "WAITS sim-4"])

    def test_idle_simulator_work_fills_at_most_two_slots_and_comes_last(self) -> None:
        jobs = [job(f"idle-{n}", "idle-sim") for n in range(3)] + [job("sim", "sim-share"), job("sheets", "picture-sheets")]
        queue = queue_of(approved(idle_simulator_allowed=True), *jobs)
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), ["START 3 sim", "START 1 sheets", "START 4 idle-0", "START 5 idle-1", "WAITS idle-2"])
        self.assertIn("idle simulator work has its 2 slots in use", orders[-1])
        queue.event("started", "idle-0", NOW)
        queue.event("done", "idle-0", NOW)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 4 idle-2"])
        self.assertEqual(short(queue_of(approved(), *jobs[:1]).plan(NOW)), ["HELD idle-0"])  # allowed only by the setting
        tight = queue_of(approved(slots=3, idle_simulator_allowed=True), job("idle", "idle-sim"), job("sim", "sim-share"))
        self.assertEqual(short(tight.plan(NOW)), ["START 3 sim", "WAITS idle"])  # the one slot goes to the work that was asked for

    def test_a_job_for_one_slot(self) -> None:
        queue = queue_of(approved(), job("a", "fleet-share", pin_slot=7), job("b", "fleet-share", pin_slot=7))
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), ["START 7 a", "WAITS b"])
        self.assertIn("slot 7 is in use", orders[1])
        with self.assertRaisesRegex(scheduler.No, "pin_slot is the number of one of the pool's slots"):
            queue.add([job("c", "fleet-share", pin_slot=19)], NOW)


class Refused(unittest.TestCase):
    def setUp(self) -> None:
        self.queue = queue_of(approved(), job("sim-fire", "sim-share", key="hash-aaaa:FIRE"))

    def refused(self, why: str, made: dict) -> None:
        before = copy.deepcopy(self.queue.data)
        with self.assertRaisesRegex(scheduler.No, why):
            self.queue.add([job("fine", "smoke"), made], NOW)
        self.assertEqual(self.queue.data, before)  # all of a plan or none of it

    def test_no_fight_twice(self) -> None:
        self.refused(r"the job sim-fire already has its key \(hash-aaaa:FIRE\): the same work is not queued twice", job("again", "sim-share", key="hash-aaaa:FIRE"))
        self.queue.event("started", self.queue.plan(NOW, record=True) and "sim-fire", NOW)
        self.queue.event("done", "sim-fire", NOW)
        self.refused("the same work is not queued twice", job("again", "sim-share", key="hash-aaaa:FIRE"))  # also once it is done
        self.queue.add([job("again", "sim-share", key="hash-aaaa:FIRE", repeat_on_purpose=True)], NOW)
        self.refused("the queue already has a job again", job("again", "smoke"))
        self.refused("a job has a key", job("no-key", "smoke", key=" "))

    def test_a_retired_profile(self) -> None:
        self.refused("it uses the tuning profile combined_1, which was made for an earlier game and is retired",
                     job("old", "sim-share", command=COMMANDS["sim-share"] + ["--levels", "agents/results/combined_1.csv"]))
        self.refused("it uses the tuning profile combined_2", job("old", "sim-share", profile="combined_2"))

    def test_a_command_its_kind_may_not_run(self) -> None:
        for command, why in ((["uv", "run", "agents/sim/other.py"], r"its command does not start as a sim-share may: uv run agents/sim/sim.py"),
                             (["sh", "-c", "uv run agents/sim/sim.py"], "its command is not a list of plain words"),
                             (["sh", "run_sim.sh"], "does not start as a sim-share may"), (["uv", "run"], "does not start as a sim-share may"),
                             (["uv", "run", "agents/sim/sim.py", "--out", "a b"], "its command is not a list of plain words"),
                             (["uv", "run", "agents/sim/sim.py", ";", "rm"], "not a list of plain words"),
                             (["uv", "run", "agents/sim/sim.py", "$(x)"], "not a list of plain words"),
                             ("uv run agents/sim/sim.py", "not a list of plain words"), ([], "does not start as a sim-share may")):
            with self.subTest(command=command):
                self.refused(why, job("x", "sim-share", command=command))
        self.refused("a research job is a session's own work and has no command", job("x", "research", command=["python3", "x.py"]))
        self.refused("its command does not start as a fleet-share may: agents/players/fleet.sh play", job("x", "fleet-share", command=["agents/players/batch.sh"]))

    def test_what_every_job_names(self) -> None:
        self.refused("'mining' is not a kind of job", {**job("x", "smoke"), "kind": "mining"})
        self.refused("a job names its commit and its ROM by their full sha1", job("x", "smoke", commit="1111111"))
        self.refused("a job names its commit and its ROM by their full sha1", job("x", "smoke", rom_sha1=None))
        self.refused("a job says where it runs", job("x", "smoke", where="anywhere"))
        self.refused("a job has an id of small letters", job("X y", "smoke"))


class WhatHappened(unittest.TestCase):
    def test_a_lost_slot_a_long_run_and_the_second_failure(self) -> None:
        lines = scheduler.replay(json.loads((HERE / "lost-slot.json").read_text()), REAL)
        said = "\n".join(lines)
        for expected in ("09:40:00Z nothing to do",  # one 'still running' file missed: not yet
                         "09:55:00Z LOOK: sim-fire on slot 3 has sent no 'still running' file for 35 minutes",
                         "09:56:00Z REFUSED: sim-fire: end the old session of slot 3 first",
                         "09:58:00Z sim-fire: slot-lost (the slot was lost), try 1: back in the queue",
                         "09:59:00Z REFUSED: sim-fire-again: the job sim-fire already has its key",
                         "10:00:00Z START: slot 3 takes sim-fire",
                         "10:40:00Z sim-fire: slot-lost (the slot was lost), try 2: stopped, a ticket is asked for",
                         "10:41:00Z TICKET: sim-fire failed 2 times (the slot was lost) and is stopped: open a ticket for it.",
                         "11:40:00Z STOP: story on slot 1 has run 155 minutes, and a story-check may take 150",
                         "11:41:00Z story: failed (timed-out), try 1: back in the queue",
                         "11:42:00Z START: slot 1 takes story",
                         "end: sim-fire: stopped, sim-share, pool, try 2, the slot was lost",
                         "end: 3 jobs: 0 waiting, 1 assigned, 0 running, 1 done, 1 stopped"):
            with self.subTest(expected=expected):
                self.assertIn(expected, said)
        self.assertEqual(said.count("TICKET:"), 1)  # asked for once
        self.assertEqual(lines, scheduler.replay(json.loads((HERE / "lost-slot.json").read_text()), REAL))  # the same every time
        self.assertEqual(conf.load(REPO / "agents/config/resources.yaml"), REAL)  # the replay's settings stayed in the replay

    def test_what_may_follow_what(self) -> None:
        queue = queue_of(approved(), job("a", "sim-share"), job("here", "unit-tests", "here", yes=False), job("held", "sim-share", "here", yes=False))
        for what, name, why in (("started", "a", "a is waiting: only a job that has a slot, or one that runs here, is started"),
                                ("done", "a", "a is waiting, not running"), ("heartbeat", "a", "a is waiting, not running"),
                                ("failed", "a", "only a job with a slot, or one that runs, fails"), ("started", "held", "held may not start: no simulator work"),
                                ("started", "nobody", "the queue has no job nobody"), ("exploded", "a", "is not something that happens to a job")):
            with self.subTest(what=what, name=name), self.assertRaisesRegex(scheduler.No, why):
                queue.event(what, name, NOW)
        queue.plan(NOW, record=True)
        with self.assertRaisesRegex(scheduler.No, "a was given slot 3, not slot 4"):
            queue.event("started", "a", NOW, slot=4)
        self.assertEqual(queue.event("started", "a", NOW, slot=3), "started on slot 3")
        self.assertEqual(queue.event("started", "here", NOW), "started")
        with self.assertRaisesRegex(scheduler.No, "a is running: only a job that has a slot"):
            queue.event("started", "a", NOW)
        self.assertEqual(queue.event("done", "a", "2027-01-05T10:30:00Z"), "done")
        self.assertEqual(queue.busy_slots(), {})
        with self.assertRaisesRegex(scheduler.No, "is not a time"):
            queue.event("done", "here", "after lunch")
        self.assertEqual(queue.job("a")["history"], ["2027-01-05T09:00:00Z queued", f"{NOW} assigned to slot 3", f"{NOW} started on slot 3", "2027-01-05T10:30:00Z done"])

    def test_a_kind_without_a_retry_stops_at_its_first_failure(self) -> None:
        queue = queue_of(approved(idle_simulator_allowed=True), job("idle", "idle-sim"))
        queue.plan(NOW, record=True)
        queue.event("started", "idle", NOW)
        self.assertEqual(queue.event("failed", "idle", NOW, reason="exit code 1"), "failed (exit code 1), try 1: stopped, a ticket is asked for")
        self.assertEqual(short(queue.plan(NOW, record=True)), ["TICKET idle"])
        self.assertEqual(queue.plan(NOW, record=True), [])


class CommandLine(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.queue = self.root / "queue.json"

    def tool(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(self.queue), *words], capture_output=True, text=True)

    def test_add_a_dry_run_a_plan_and_what_happened(self) -> None:
        plan = self.root / "plan.json"
        plan.write_text(json.dumps({"jobs": [job("tests", "unit-tests", "here", yes=False), job("fleet", "fleet-share"), job("sim", "sim-share")]}))
        self.assertEqual(self.tool("add", str(plan), "--now", NOW).stdout, "3 jobs: 3 waiting, 0 assigned, 0 running, 0 done, 0 stopped\n")
        before = self.queue.read_bytes()
        dry = self.tool("plan", "--dry-run", "--now", NOW)
        self.assertIn("HELD: fleet (fleet-share): no spending approval is recorded in agents/config/resources.yaml (spending.approved is not true).", dry.stdout.splitlines())
        self.assertEqual(len(dry.stdout.splitlines()), 4)
        self.assertEqual(dry.stdout.splitlines()[-1], "dry run: nothing was recorded, and nothing was started")
        self.assertIn("RUN HERE: tests (unit-tests): `python3 agents/orchestrator/run_job.py tests --here`.", dry.stdout)
        self.assertEqual(self.queue.read_bytes(), before)
        again = self.tool("add", str(plan), "--now", NOW)
        self.assertEqual((again.returncode, again.stderr), (1, "refused: tests: the queue already has a job tests\n"))
        self.assertEqual(self.queue.read_bytes(), before)
        self.assertEqual(self.tool("event", "started", "--job", "tests", "--at", NOW).stdout, "tests: started\n")
        self.assertEqual(self.tool("event", "done", "--job", "tests", "--at", "2027-01-05T10:20:00Z").stdout, "tests: done\n")
        self.assertEqual(self.tool("event", "started", "--job", "fleet", "--at", NOW).returncode, 1)
        self.assertEqual(self.tool("status").stdout.splitlines()[-1], "3 jobs: 2 waiting, 0 assigned, 0 running, 1 done, 0 stopped")

    def test_the_real_queue_and_the_replay_write_nothing(self) -> None:
        listed = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", "agents/orchestrator/queue.json", "agents/config"], capture_output=True, text=True).stdout
        replayed = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "replay", str(HERE / "lost-slot.json")], capture_output=True, text=True)
        self.assertEqual((replayed.returncode, len(replayed.stdout.splitlines())), (0, 32))
        dry = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "plan", "--dry-run"], capture_output=True, text=True)
        self.assertEqual((dry.returncode, dry.stdout.splitlines()[-1]), (0, "dry run: nothing was recorded, and nothing was started"))
        self.assertEqual(subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", "agents/orchestrator/queue.json", "agents/config"],
                                        capture_output=True, text=True).stdout, listed)


class Authorize(unittest.TestCase):
    """The word that writes a play job for `fleet.sh play JOB=ID`."""
    SETTINGS = ["TYPES=FIRE WATER", "TAG=r6", "MODEL=sonnet", "EFFORT=medium", "LEVELS=average", "STARTERS=0 1 2", "J=3", "HOLD_FIVE=0.9", "HOLD_WEEK=0.8",
                "TRAVEL=mixed", "INTERVIEW=1"]

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "app").mkdir()
        (self.root / "app/pokeemerald.gba").write_bytes(b"a made-up ROM")
        self.file = self.root / job_auth.FILE
        self.file.parent.mkdir(parents=True)
        self.file.write_text('{"jobs": []}\n')

    def authorize(self, settings: dict, pairs: list[str] | None = None, **changed) -> dict:
        words = {"job_id": "r6-fire-water", "branch": "claude/slot-3", "date": "2027-01-05", "words": "yes, the two types", "expires": "2027-01-08", **changed}
        return scheduler.authorize(pairs=self.SETTINGS if pairs is None else pairs, settings=settings, today="2027-01-05", root=self.root, **words)

    def test_not_without_the_spending_approval(self) -> None:
        with self.assertRaisesRegex(scheduler.No, "no spending approval is recorded"):
            self.authorize(REAL)
        self.assertEqual(self.file.read_text(), '{"jobs": []}\n')
        refused = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "authorize", "r6", "--branch", "b", "--date", "2026-12-29", "--words", "yes",
                                  "--expires", "2026-12-30", *self.SETTINGS], capture_output=True, text=True)
        self.assertEqual((refused.returncode, refused.stderr[:38]), (1, "refused: no spending approval is recorded"[:38]))

    def test_a_job_the_play_line_accepts(self) -> None:
        made = self.authorize(approved())
        self.assertEqual((made["games"], made["rom_sha1"], made["state"]), (6, hashlib.sha1(b"a made-up ROM").hexdigest(), "authorized"))
        (written,) = json.loads(self.file.read_text())["jobs"]
        self.assertEqual(job_auth.settings_of(written, "2027-01-06")["TYPES"], "FIRE WATER")  # the check fleet.sh asks reads it as a job that may start
        with self.assertRaisesRegex(scheduler.No, "already has a job r6-fire-water"):
            self.authorize(approved())

    def test_what_the_play_line_would_refuse_is_not_written(self) -> None:
        for why, changed, pairs in (("a yes is good for 7", {"expires": "2027-02-01"}, None), ("its MODEL is not a value", {}, self.SETTINGS[:2] + ["MODEL=--x"] + self.SETTINGS[3:]),
                                    ("leaves open what decides the cost of its games: STARTERS", {}, [s for s in self.SETTINGS if not s.startswith("STARTERS")]),
                                    ("a setting is given as NAME=value", {}, self.SETTINGS + ["J"]), ("its yes is dated 2027-01-06", {"date": "2027-01-06"}, None),
                                    ("the words of that yes", {"words": " "}, None), ("a job has an id", {"job_id": "R6 fire"}, None)):
            with self.subTest(why=why), self.assertRaisesRegex(scheduler.No, why):
                self.authorize(approved(), pairs, **changed)
        self.assertEqual(self.file.read_text(), '{"jobs": []}\n')


@unittest.skipUnless(shutil.which("git") and Path("/proc/self/stat").exists(), "needs git and /proc")
class RunJob(unittest.TestCase):
    """run_job.py in a made-up checkout with a made-up `dev` on a made-up origin. Its tools are stand-ins."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.work, origin = self.root / "work", self.root / "origin.git"
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "MONOTYPE_LOCKS": str(self.root / "locks"), "GIT_CONFIG_GLOBAL": "/dev/null",
                    "GIT_CONFIG_SYSTEM": "/dev/null"}
        subprocess.run(["git", "init", "-q", "--bare", "-b", "dev", str(origin)], check=True, env=self.env)
        subprocess.run(["git", "init", "-q", "-b", "dev", str(self.work)], check=True, env=self.env)
        for name in ("run_job.py", "scheduler.py", "locks.py", "conf.py", "job_auth.py"):
            self.write(f"agents/orchestrator/{name}", (HERE.parent / name).read_text())
        settings = (REPO / "agents/config/resources.yaml").read_text()
        self.assertEqual(settings.count("  approved: false"), 1)
        self.write("agents/config/resources.yaml", settings)
        self.write("tests/tools_check.py", "import pathlib, sys\npathlib.Path('agents/runs').mkdir(exist_ok=True)\npathlib.Path('agents/runs/ran.txt').write_text(' '.join(sys.argv[1:]))\n")
        self.write("tests/docs_check.py", "import sys\nsys.exit(5)\n")
        self.write("app/main.c", "int main(void) { return 0; }\n")
        self.write(".gitignore", "app/pokeemerald.gba\nagents/runs/\n__pycache__/\n")
        self.write("app/pokeemerald.gba", "a made-up ROM")
        self.git("remote", "add", "origin", str(origin))
        self.commit = self.save("the made-up game")
        self.rom = hashlib.sha1(b"a made-up ROM").hexdigest()

    def write(self, path: str, text: str) -> None:
        (self.work / path).parent.mkdir(parents=True, exist_ok=True)
        (self.work / path).write_text(text)

    def git(self, *words: str) -> str:
        done = subprocess.run(["git", "-C", str(self.work), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, env=self.env)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def save(self, message: str) -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        self.git("push", "-q", "origin", "HEAD:dev")
        return self.git("rev-parse", "HEAD")

    def job(self, name: str = "tools", **more) -> dict:
        made = {"id": name, "kind": "script-check", "where": "here", "commit": self.commit, "rom_sha1": self.rom, "command": ["python3", "tests/tools_check.py", "-v"],
                "key": name, "state": "waiting", "tries": 0, "slot": None, "history": []}
        return {**made, **more}

    def queue(self, *jobs: dict) -> None:
        self.write("agents/orchestrator/queue.json", json.dumps({"jobs": list(jobs)}, indent=1) + "\n")

    def run_job(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(self.work / "agents/orchestrator/run_job.py"), *words], capture_output=True, text=True, env=self.env, timeout=120)

    def in_queue(self, name: str) -> dict:
        return next(j for j in json.loads((self.work / "agents/orchestrator/queue.json").read_text())["jobs"] if j["id"] == name)

    def test_a_made_up_job_runs_here_to_its_record(self) -> None:
        self.queue(self.job())
        done = self.run_job("tools", "--here")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertRegex(done.stdout, r"tools: done after 0\.\d minutes, exit code 0; the record is agents/runs/jobs/tools/record-try1\.json")
        record = json.loads((self.work / "agents/runs/jobs/tools/record-try1.json").read_text())
        self.assertEqual({k: record[k] for k in ("job", "kind", "try", "slot", "commit", "rom_sha1", "command", "exit_code", "state")},
                         {"job": "tools", "kind": "script-check", "try": 1, "slot": "here", "commit": self.commit, "rom_sha1": self.rom,
                          "command": ["python3", "tests/tools_check.py", "-v"], "exit_code": 0, "state": "done"})
        self.assertEqual((self.work / "agents/runs/ran.txt").read_text(), "-v")  # the tool itself ran, with its words
        self.assertFalse((self.work / "agents/runs/jobs/tools/still-running.json").exists())
        self.assertEqual((self.in_queue("tools")["state"], len(self.in_queue("tools")["history"])), ("done", 2))
        again = self.run_job("tools", "--here")
        self.assertEqual((again.returncode, again.stderr), (3, "job 'tools' does not run: it is not a job that waits to run here (it is done, for here)\n"))

    def test_a_failure_goes_back_once_and_then_stops(self) -> None:
        self.queue(self.job("docs", command=["python3", "tests/docs_check.py"]))
        first = self.run_job("docs", "--here")
        self.assertEqual(first.returncode, 1)
        self.assertIn("docs: failed after", first.stdout)
        self.assertEqual((self.in_queue("docs")["state"], self.in_queue("docs")["tries"], self.in_queue("docs")["reason"]), ("waiting", 1, "failed, exit code 5"))
        self.assertEqual(self.run_job("docs", "--here").returncode, 1)
        self.assertEqual((self.in_queue("docs")["state"], self.in_queue("docs")["tries"]), ("stopped", 2))
        self.assertEqual(sorted(p.name for p in (self.work / "agents/runs/jobs/docs").iterdir()), ["record-try1.json", "record-try2.json"])
        self.assertEqual(self.run_job("docs", "--here").returncode, 3)

    def refused(self, why: str, *words: str) -> None:
        done = self.run_job(*words)
        self.assertEqual((done.returncode, done.stdout), (3, ""))
        self.assertIn(why, done.stderr)
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())
        self.assertFalse((self.work / "agents/runs/jobs").exists())

    def test_what_does_not_run_here(self) -> None:
        self.queue(self.job(), self.job("pool-job", where="pool"), self.job("other-commit", commit="3" * 40), self.job("other-rom", rom_sha1="4" * 40),
                   self.job("by-hand", command=["python3", "evil.py"]), self.job("shell", command=["python3", "tests/tools_check.py", "; rm -rf x"]),
                   self.job("sim", kind="sim-share", command=["uv", "run", "agents/sim/sim.py"]), self.job("unknown", kind="mining"),
                   self.job("thinking", kind="research", command=[], owner_yes=dict(PAST_YES)))
        self.refused("the queue has no job nobody", "nobody", "--here")
        self.refused("it is not a job that waits to run here (it is waiting, for pool)", "pool-job", "--here")
        self.refused("this checkout does not have the job's commit 3333333333", "other-commit", "--here")
        self.refused("the ROM built here is not the job's ROM", "other-rom", "--here")
        self.refused("its command does not start as a script-check may", "by-hand", "--here")
        self.refused("its command is not a list of plain words", "shell", "--here")
        self.refused("no simulator work without the owner's approval", "sim", "--here")
        self.refused("its kind 'mining' is not one of", "unknown", "--here")
        self.refused("no spending approval is recorded", "thinking", "--here")
        self.write("app/main.c", "int main(void) { return 1; }\n")
        self.refused("the sources here have changes that are not committed (app/main.c)", "tools", "--here")
        self.git("checkout", "-q", "--", "app/main.c")
        self.write("tests/new_tool.py", "")
        self.refused("the sources here have changes that are not committed (tests/new_tool.py)", "tools", "--here")
        (self.work / "tests/new_tool.py").unlink()
        (self.work / "app/pokeemerald.gba").unlink()
        self.refused("there is no built ROM here", "tools", "--here")
        self.write("app/pokeemerald.gba", "a made-up ROM")
        self.write("app/main.c", "int main(void) { return 2; }\n")
        self.git("commit", "-q", "-am", "the game moved on")
        self.refused(f"the sources here are not those of the job's commit {self.commit[:10]}", "tools", "--here")

    def test_a_pool_machine_runs_only_what_dev_assigns_to_its_slot(self) -> None:
        assigned = self.job(where="pool", state="assigned", slot=3, owner_yes=dict(PAST_YES))
        self.queue(assigned)
        self.refused("`dev` could not be fetched or has no agents/orchestrator/queue.json", "tools", "--slot", "3")  # this checkout's own queue is not read
        self.save("the queue")
        self.refused("no spending approval is recorded in agents/config/resources.yaml", "tools", "--slot", "3")  # as the settings are
        settings = (self.work / "agents/config/resources.yaml").read_text().replace(
            "  approved: false", '  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "made up"\n  allowance_checked: "made up"').replace("  marks: []", "  marks: [1000000]")
        self.write("agents/config/resources.yaml", settings)
        self.commit = self.save("a made-up spending approval")
        self.queue(dict(assigned, commit=self.commit), self.job("unassigned", where="pool", owner_yes=dict(PAST_YES), commit=self.commit))
        self.save("the queue again")
        self.refused("it is not assigned to slot 4 (it is assigned, slot 3)", "tools", "--slot", "4")
        self.refused("it is not assigned to slot 3 (it is waiting)", "unassigned", "--slot", "3")
        before = (self.work / "agents/orchestrator/queue.json").read_bytes()
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads((self.work / "agents/runs/jobs/tools/record-try1.json").read_text())["slot"], 3)
        self.assertEqual((self.work / "agents/orchestrator/queue.json").read_bytes(), before)  # a machine does not write the queue
        again = self.run_job("tools", "--slot", "3")
        self.assertEqual((again.returncode, again.stderr), (3, "job 'tools' does not run: try 1 of it already has a record here\n"))

    def test_a_round_job_keeps_its_record_with_the_round(self) -> None:
        self.queue(self.job(round="r9"))
        self.assertEqual(self.run_job("tools", "--here").returncode, 0)
        self.assertEqual(json.loads((self.work / "agents/results/rounds/r9/jobs/tools/record-try1.json").read_text())["state"], "done")


if __name__ == "__main__":
    unittest.main()
