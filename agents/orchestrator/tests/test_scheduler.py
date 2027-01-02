"""agents/orchestrator/scheduler.py and run_job.py: made-up jobs, a made-up clock, a made-up checkout. Nothing is started.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import copy
import datetime
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import job_auth  # noqa: E402
import locks  # noqa: E402
import run_job  # noqa: E402
import scheduler  # noqa: E402
from test_locks import of_a_made_up_machine  # noqa: E402

REAL = conf.load(REPO / "agents/config/resources.yaml")
COMMIT, ROM = "1" * 40, "2" * 40
YES = {"date": "2027-01-05", "words": "yes, run it"}
NOW = "2027-01-05T10:00:00Z"
PAST_YES = {"date": "2026-12-01", "words": "yes, run it"}  # for run_job.py, which reads the machine's own clock
SPENDING = {"approved": True, "approved_on": "2027-01-05", "owner_words": "yes, up to the first mark", "allowance_checked": "read from the account's page",
            "marks": [1000000], "covers": {"kinds": list(REAL["job_kinds"]), "machines": 18, "until": "2027-02-01T00:00:00Z"}}
COMMANDS = {"unit-tests": ["make", "check", "-j4"], "story-check": ["uv", "run", "tests/play/story_check.py", "-j", "4"],
            "smoke": ["uv", "run", "tests/play/smoke.py", "-j", "4"], "targeted-play": ["agents/players/fleet.sh", "play", "JOB=one-fire"],
            "sim-share": ["uv", "run", "agents/sim/sim.py", "-j", "4"], "fleet-share": ["agents/players/fleet.sh", "play", "JOB=r6-fire"],
            "picture-sheets": ["uv", "run", "tests/play/screens.py", "tests/play/results/sheets"], "research": [], "idle-sim": ["uv", "run", "agents/sim/sim.py", "-j", "4"],
            "script-check": ["python3", "tests/tools_check.py"], "build": ["make", "-j4"],
            "play-checks": ["uv", "run", "tests/play/check_play.py"], "fleet-check": ["agents/players/fleet.sh", "check"],
            "gate-part": ["python3", "agents/orchestrator/pre_push.py", "--base", COMMIT, "--only", "story", "--part", "1/5"]}


def results(name: str, round_id: str = "r6") -> list[str]:
    """Where a made-up simulator job writes: its own folder of its round."""
    return ["--out", f"agents/results/rounds/{round_id}/jobs/{name}/sim.csv", "--summary", f"agents/results/rounds/{round_id}/jobs/{name}/summary.csv"]


def own(kind: str, name: str) -> list[str]:
    """The kind's command with a word of the job's own, so that two made-up jobs are not the same work."""
    letters, number = re.sub("[^a-z]", "", name.lower()) or "m", str(int(hashlib.sha1(name.encode()).hexdigest(), 16) % 100000)
    more = {"sim-share": [*results(name), "--seed", number], "idle-sim": [*results(name), "--seed", number], "story-check": ["--scenes", letters], "smoke": [letters.upper()],
            "unit-tests": [f"TESTS={name}"], "targeted-play": [], "fleet-share": [], "picture-sheets": ["--run", name.lower()]}
    command = list(COMMANDS[kind]) + more.get(kind, [])
    return [f"JOB={name}" if word.startswith("JOB=") else word for word in command]


OWN_YES = ("sim-share", "idle-sim", "targeted-play", "fleet-share", "research")  # every job of these needs the owner's own yes, with its last day


def job(name: str, kind: str, where: str = "pool", yes: bool = True, **more) -> dict:
    made = {"id": name, "kind": kind, "where": where, "commit": COMMIT, "rom_sha1": ROM, "command": own(kind, name), "key": name, **more}
    if kind in ("sim-share", "idle-sim"):
        made.setdefault("round", "r6")
    if yes:
        made.setdefault("owner_yes", dict(YES))
    said = job_auth.day(made["owner_yes"].get("date")) if kind in OWN_YES and isinstance(made.get("owner_yes"), dict) else None
    if said:  # good for as long as a yes may be, unless the test says otherwise
        made["owner_yes"] = {"until": (said + datetime.timedelta(days=job_auth.MOST_DAYS)).isoformat(), **made["owner_yes"]}
    return made


def approved(**pool) -> dict:
    """The real settings with a made-up spending approval, a players' run on a pool machine taken as measured, and
    the pool changed as asked. In memory only."""
    settings = copy.deepcopy(REAL)
    settings["spending"] = dict(SPENDING)
    settings["pool"].update({"players_run_measured": True, **pool})
    return settings


def unapproved() -> dict:
    """The real settings with no spending approval. In memory only."""
    settings = copy.deepcopy(REAL)
    settings["spending"] = {"approved": False, "marks": []}
    return settings


def as_added(made: dict) -> dict:
    """The entry as `add` writes it, its yes naming the job: for a queue file that a test writes by hand."""
    queue = scheduler.Queue({"jobs": []}, approved())
    queue.add([made], NOW)
    return queue.data["jobs"][0]


def fresh_yes() -> dict:
    """A yes of the machine's own today, for run_job.py, which reads that clock."""
    today = datetime.datetime.now(datetime.timezone.utc).date()
    return {"date": today.isoformat(), "words": "yes, run it", "until": (today + datetime.timedelta(days=2)).isoformat()}


AGAIN = "a new entry with a new id, its own result folder if it writes results, `repeat_on_purpose`"  # the lines of the queue say it
CHECKS = ("script-check", "build", "unit-tests", "smoke", "play-checks", "story-check", "gate-part")  # what the owner's approval of Dec 30 covers


def lost_slot() -> dict:
    """lost-slot.json as it is stored."""
    return json.loads((HERE / "lost-slot.json").read_text())


def two_parts(*rounds: dict, **covers) -> dict:
    """The real settings with a made-up approval in two parts: the script-only checks on five slots with no end day, and
    these entries for paid rounds. In memory only."""
    settings = approved()
    settings["spending"] = {**SPENDING, "covers": {"kinds": list(CHECKS), "machines": 5, "until": "no end day", **covers}, "rounds": list(rounds)}
    return settings


def paid_round(**changed) -> dict:
    """A made-up entry for the round r6: three machines for the simulator's kind. None takes a field away."""
    entry = {"round": "r6", "kinds": ["sim-share"], "machines": 3, "until": "2027-01-08T19:00:00Z", "approved_on": "2027-01-05", "owner_words": "yes, this round", **changed}
    return {name: value for name, value in entry.items() if value is not None}


def queue_of(settings: dict, *jobs: dict) -> scheduler.Queue:
    queue = scheduler.Queue({"jobs": []}, settings)
    queue.add(list(jobs), "2027-01-05T09:00:00Z")
    return queue


def own_locks(test: unittest.TestCase, root: Path) -> None:
    """Until the test ends, it and everything it starts take their locks below `root`, not in the machine's folder."""
    patched = mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(root / "locks")})
    patched.start()
    test.addCleanup(patched.stop)


def short(orders: list[str]) -> list[str]:
    """START slot N job | HELD job | WAITS job | RUN HERE job | LOOK job | STOP job | TICKET job."""
    out = []
    for order in orders:
        word, rest = order.split(": ", 1)
        out.append(f"START {rest.split()[1]} {rest.split()[3]}" if word == "START" else f"{word} {rest.split()[0].rstrip(':')}")
    return out


class Unapproved(unittest.TestCase):
    """With no spending approval recorded: nothing that costs tokens is ever planned."""

    def test_only_free_work_on_this_machine_is_planned(self) -> None:
        queue = queue_of(unapproved(), job("fleet", "fleet-share"), job("sim-pool", "sim-share"), job("story-pool", "story-check"), job("idle", "idle-sim"),
                         job("one-game", "targeted-play", "here"), job("sim-here", "sim-share", "here"), job("sim-no-yes", "sim-share", "here", yes=False),
                         job("tests", "unit-tests", "here", yes=False), job("thinking", "research"))
        orders = queue.plan(NOW, record=True)
        self.assertEqual(sorted(short(orders)), sorted(["RUN HERE tests", "HELD story-pool", "HELD one-game", "HELD sim-pool", "WAITS sim-here",
                                                        "HELD sim-no-yes", "HELD fleet", "HELD thinking", "HELD idle"]))
        self.assertIn("one queued job runs here at a time, and tests goes first", next(order for order in orders if order.startswith("WAITS")))
        why = {order.split()[1]: order for order in orders if order.startswith("HELD")}
        for name in ("fleet", "sim-pool", "story-pool", "one-game", "thinking"):
            self.assertIn("no spending approval is recorded in agents/config/resources.yaml", why[name])
        self.assertIn("idle simulator work is not allowed yet", why["idle"])
        self.assertIn("no simulator work without the owner's approval", why["sim-no-yes"])
        self.assertEqual({j["state"] for j in queue.data["jobs"]}, {"waiting"})  # no slot was given to anything
        self.assertFalse(any(order.startswith("START") for order in orders))

    def test_a_spending_approval_must_be_whole(self) -> None:
        self.assertIn("spending.approved is not true", scheduler.spending_ok(unapproved(), "fleet-share", NOW))
        for left_out, said in (("approved_on", "no day and no words"), ("owner_words", "no day and no words"), ("allowance_checked", "how the allowance was checked"),
                               ("marks", "no marks"), ("covers", "does not say what it covers (spending.covers), so it covers nothing")):
            settings = approved()
            del settings["spending"][left_out]
            with self.subTest(left_out=left_out):
                self.assertIn(said, scheduler.spending_ok(settings, "fleet-share", NOW))
                self.assertEqual(short(queue_of(settings, job("fleet", "fleet-share")).plan(NOW)), ["HELD fleet"])
        late = approved()
        late["spending"]["approved_on"] = "2027-01-06"  # dated tomorrow
        self.assertIn("no day and no words", scheduler.spending_ok(late, "fleet-share", NOW))
        self.assertEqual(scheduler.spending_ok(approved(), "fleet-share", NOW), "")

    def test_a_yes_must_be_dated_and_not_after_today(self) -> None:
        queue = queue_of(approved(), job("a", "sim-share", owner_yes={"date": "2027-01-06", "words": "yes"}), job("b", "sim-share", yes=False), job("c", "sim-share"))
        self.assertEqual(short(queue.plan(NOW)), ["HELD a", "HELD b", "START 3 c"])
        with self.assertRaisesRegex(scheduler.No, "its owner_yes is not a day and the owner's words"):
            queue.add([job("d", "sim-share", owner_yes={"date": "soon", "words": "yes"})], NOW)


class AsRecorded(unittest.TestCase):
    """The owner's approval as agents/config/resources.yaml has it: script-only checks, ten machines (five until the
    owner allowed more on Jan 1, 2027), no end day (the owner, Dec 30, 20:14 UTC), and one paid round, the play test of Jan 2,
    2027 (play20, TLS-331). A new approval changes these. FIRST is the approval in the form it had before "no end day", with
    one last moment for everything and the kind sim-share in the list: it reads as it did. AT, LAST and AFTER are on the day of
    the round's yes, because an entry with a later yes is a fault of the whole approval; LAST is a made-up last moment."""
    AT, LAST, AFTER = "2027-01-02T12:00:00Z", "2027-01-02T19:00:00Z", "2027-01-02T19:00:01Z"
    COVERED = CHECKS
    FIRST = {**REAL, "spending": {**REAL["spending"], "covers": {"kinds": [*CHECKS, "sim-share"], "machines": 5, "until": LAST}}}

    def job(self, name: str, kind: str, where: str = "pool") -> dict:
        return job(name, kind, where, owner_yes={"date": "2026-12-30", "words": "yes, run it"})

    def test_a_covered_kind_runs_on_a_pool_slot_until_the_last_moment(self) -> None:
        for kind in (*CHECKS, "sim-share"):
            with self.subTest(kind=kind):
                queue = queue_of(self.FIRST, self.job("one", kind))
                slot = 3 if kind in ("build", "sim-share") else 1  # neither takes a test slot: simulation never does, and a build shares its run folders
                for now in (self.AT, self.LAST):
                    self.assertEqual(short(queue.plan(now)), [f"START {slot} one"])
                (held,) = queue.plan(self.AFTER)
                self.assertEqual(held, f"HELD: one ({kind}): the spending approval covers jobs until {self.LAST}, and it is {self.AFTER} (spending.covers.until).")
                queue.plan(self.AT, record=True)
                with self.assertRaisesRegex(scheduler.No, "one may not start: the spending approval covers jobs until"):
                    queue.event("started", "one", self.AFTER)  # planned in time, started too late
                self.assertEqual(queue.event("started", "one", self.LAST), f"started on slot {slot}")

    def test_a_check_is_planned_and_started_after_the_old_end_day(self) -> None:
        self.assertEqual(REAL["spending"]["covers"], {"kinds": list(CHECKS), "machines": 10, "until": "no end day"})
        self.assertEqual([entry["round"] for entry in REAL["spending"]["rounds"]], ["play20"])
        for kind in CHECKS:
            for now in (self.AFTER, "2028-03-01T00:00:00Z"):
                with self.subTest(kind=kind, now=now):
                    queue = queue_of(REAL, self.job("one", kind))
                    self.assertEqual(short(queue.plan(now, record=True)), [f"START {3 if kind == 'build' else 1} one"])
                    self.assertTrue(queue.event("started", "one", now).startswith("started"))

    def test_an_eleventh_machine(self) -> None:
        jobs = [self.job(f"story-{letter}", "story-check") for letter in "abcdefghijk"]
        most = "HELD: story-k (story-check): the spending approval covers 10 machines at once, and 10 pool slots are in use (spending.covers.machines)."
        queue = queue_of(REAL, *jobs)
        for record in (False, True):  # a dry run counts what it would give, too
            with self.subTest(record=record):
                orders = queue.plan(self.AT, record=record)
                self.assertEqual(short(orders), [f"START {n} story-{letter}" for n, letter in enumerate("abcdefghij", 1)] + ["HELD story-k"])
                self.assertEqual(orders[-1], most)
        self.assertEqual(queue.plan(self.AT, record=True), [most])
        queue.event("started", "story-a", self.AT)  # the ten that have their slots start
        queue.event("done", "story-a", self.AT, session_ended=True)
        self.assertEqual(short(queue.plan(self.AT, record=True)), ["START 1 story-k"])
        queue = queue_of(REAL, *jobs)
        queue.plan(self.AT, record=True)
        queue.job("story-k").update(state="assigned", slot=11)  # an eleventh slot written in by hand starts nothing either
        with self.assertRaisesRegex(scheduler.No, "story-k may not start: the spending approval covers 10 machines at once"):
            queue.event("started", "story-k", self.AT)

    def test_a_kind_it_does_not_name(self) -> None:
        for kind in ("sim-share", "idle-sim", "fleet-share", "targeted-play", "fleet-check", "picture-sheets", "research"):
            settings = copy.deepcopy(REAL)
            settings["pool"]["idle_simulator_allowed"] = True  # so that only the approval holds the idle work
            with self.subTest(kind=kind):
                queue = queue_of(settings, self.job("one", kind))
                (held,) = queue.plan(self.AT, record=True)
                self.assertEqual(held, f"HELD: one ({kind}): the spending approval does not cover {kind} jobs: it covers {', '.join(self.COVERED)} (spending.covers.kinds); any other job "
                                       "needs an entry for its round, and " + (f"no entry covers {kind} jobs of the round r6" if kind in ("sim-share", "idle-sim") else "this one names no round")
                                       + " (spending.rounds).")
                self.assertEqual(queue.busy_slots(), {})
        (held,) = queue_of(REAL, self.job("one", "idle-sim")).plan(self.AT)
        self.assertIn("idle simulator work is not allowed yet (pool.idle_simulator_allowed)", held)  # and as the settings are, this first

    def test_the_play_tests_round_covers_its_players_to_its_last_moment_and_nothing_else(self) -> None:
        (entry,) = REAL["spending"]["rounds"]
        until = job_auth.moment_of(entry["until"])
        self.assertEqual(job_auth.play_fault(REAL, until, "play20"), "")
        self.assertIn(f"covers the round play20 until {entry['until']}", job_auth.play_fault(REAL, until + datetime.timedelta(seconds=1), "play20"))
        self.assertIn("this one names no round", job_auth.play_fault(REAL, until))
        self.assertIn("no entry covers targeted-play jobs of the round play21", job_auth.play_fault(REAL, until, "play21"))
        self.assertIn("no entry covers sim-share jobs of the round play20", job_auth.spending_fault(REAL, "sim-share", until, "play20"))
        before = job_auth.moment_of("2027-01-01T23:59:59Z")  # the day before the owner's yes
        self.assertIn("has no day and no words of the owner", job_auth.play_fault(REAL, before, "play20"))

    def test_every_job_still_needs_its_own_dated_yes(self) -> None:
        queue = queue_of(REAL, job("one", "story-check", yes=False))
        self.assertEqual(queue.plan(self.AT), ["HELD: one (story-check): it costs tokens (a cloud slot or model sessions) and has no dated yes of the owner."])
        queue = queue_of(two_parts(paid_round()), job("sim", "sim-share", yes=False))  # nor does an entry for its round stand in for it
        for record in (False, True):
            self.assertEqual(queue.plan(self.AT, record=record), ["HELD: sim (sim-share): no simulator work without the owner's approval: the job has no dated yes of the owner."])
        self.assertEqual(queue.busy_slots(), {})

    def test_an_approval_without_covers_holds_everything(self) -> None:
        settings = copy.deepcopy(REAL)
        del settings["spending"]["covers"]
        self.assertEqual(scheduler.settings_fault(settings), "")
        queue = queue_of(settings, *(self.job(f"one-{n}", kind) for n, kind in enumerate(self.COVERED)))
        orders = queue.plan(self.AT, record=True)
        self.assertEqual(sorted(short(orders)), [f"HELD one-{n}" for n in range(len(self.COVERED))])
        for order in orders:
            self.assertIn("the spending approval does not say what it covers (spending.covers), so it covers nothing", order)

    def test_a_covers_that_is_not_whole_is_a_settings_fault(self) -> None:
        for change, why in (({"kinds": ["story-check", "mining"]}, "covers a kind of job that job_kinds does not have: mining (spending.covers.kinds)"),
                            ({"kinds": []}, "names no kinds of job"), ({"kinds": "story-check"}, "names no kinds of job"), ({"kinds": None}, "names no kinds of job"),
                            ({"machines": None}, "no number of machines at once"), ({"machines": "5"}, "no number of machines at once"),
                            ({"machines": True}, "no number of machines at once"), ({"machines": 0}, "no number of machines at once"),
                            ({"until": None}, "no last moment"), ({"until": "2026-12-31"}, "no last moment"), ({"until": "2026-12-31T19:00:00"}, "no last moment"),
                            ({"until": "2026-13-31T19:00:00Z"}, "no last moment"), ({"until": "soon"}, "no last moment")):
            settings = copy.deepcopy(REAL)
            settings["spending"]["covers"].update(change)
            with self.subTest(change=change):
                self.assertIn(why, scheduler.settings_fault(settings))
                if "mining" not in str(change):  # job_auth.py reads dev's copy without settings_fault: it must refuse it too
                    self.assertIn(why, scheduler.spending_ok(settings, "story-check", self.AT))
                with self.assertRaisesRegex(scheduler.No, re.escape(why)):
                    scheduler.Queue({"jobs": []}, settings)
        settings = copy.deepcopy(REAL)
        settings["spending"]["covers"] = "everything"
        self.assertIn("does not say what it covers", scheduler.settings_fault(settings))


class TwoParts(unittest.TestCase):
    """TLS-216, the owner's decisions of Dec 30: checks in parts with no end day; a paid round by its own entry."""

    def orders(self, settings: dict, *jobs: dict, now: str = NOW) -> list[str]:
        return queue_of(settings, *jobs).plan(now, record=True)

    def faulty(self, settings: dict, why: str) -> None:
        """A fault of the settings: no queue is read with them, and the play line's own reading covers nothing."""
        self.assertIn(why, scheduler.settings_fault(settings))
        with self.assertRaisesRegex(scheduler.No, re.escape(why)):
            scheduler.Queue({"jobs": []}, settings)
        for kind in ("story-check", "sim-share", "fleet-share"):
            self.assertIn(why, scheduler.spending_ok(settings, kind, NOW, "r6"))

    def test_no_end_day_stands_beside_script_only_checks_alone(self) -> None:
        why = "which is not a script-only check (spending.covers.until)"
        checks = {*CHECKS, "fleet-check", "picture-sheets"}  # fleet-check and build hold the group sim beside others and are checks
        for kind in REAL["job_kinds"]:
            settings = two_parts(kinds=["story-check", kind])
            with self.subTest(kind=kind):
                if kind in checks:
                    self.assertEqual(scheduler.settings_fault(settings), "")
                else:
                    self.faulty(settings, f"no end day and covers {kind}, {why}")
                    settings["spending"]["covers"]["until"] = "2027-02-01T00:00:00Z"  # beside a moment: as it was
                    self.assertEqual((scheduler.settings_fault(settings), scheduler.spending_ok(settings, kind, NOW)), ("", ""))
        story, sim = REAL["job_kinds"]["story-check"], REAL["job_kinds"]["sim-share"]
        runs = lambda *start: {"commands": [{"start": list(start), "rest": ""}]}  # noqa: E731
        for label, made in (("model sessions", {**story, "needs_model": True, "retries": 0}), ("the simulator's folders", {**story, "groups": ["sim"], "retries": 0}),
                            ("the simulator without emulators", {**sim, "emulators": 0}), ("the simulator by another path", {**story, **runs("uv", "run", "./agents/sim/sim.py"), "retries": 0}),
                            ("idle work", {**story, "priority": "idle-simulator"}), ("a play line", {**story, **runs("agents/players/fleet.sh", "play")}),
                            ("a launcher", {**story, **runs("python3", "./agents/players/playthrough.py")}), ("what it leaves running", {**story, "detached": ["agents/players/batch.sh"]}),
                            ("the players' folders", {**story, "groups": ["players"]}), ("a session's own work", {**story, "commands": []})):
            settings = two_parts(kinds=["story-check", "made-up"])
            settings["job_kinds"]["made-up"] = made
            with self.subTest(label):
                self.faulty(settings, f"no end day and covers made-up, {why}")
        for words in ("No end day", "no end", "never", "", None):
            with self.subTest(words=words):
                self.faulty(two_parts(until=words), "no last moment")
        unknown = two_parts(kinds=["story-check", "mining"])
        self.faulty(unknown, "a kind of job that job_kinds does not have: mining")
        del unknown["job_kinds"]  # nothing says what the kinds are
        self.assertIn("job_kinds does not have: story-check", scheduler.spending_ok(unknown, "story-check", NOW))

    def test_an_entry_that_is_not_whole_is_a_settings_fault(self) -> None:
        for change, why in (({"round": None}, "names no round"), ({"round": 6}, "names no round"), ({"round": "R 6"}, "names no round"),
                            ({"kinds": None}, "names no kinds of job"), ({"kinds": []}, "names no kinds of job"), ({"kinds": "sim-share"}, "names no kinds of job"),
                            ({"kinds": ["mining"]}, "a kind of job that job_kinds does not have: mining"), ({"kinds": ["sim-share", "smoke"]}, "names smoke, which spending.covers names too"),
                            *(({"machines": number}, "no number of machines at once from 1 to the pool's 18") for number in (None, 0, -1, 19, True, "3", 2.0)),
                            *(({"until": until}, "has no last moment") for until in (None, "no end day", "2027-01-08", "soon")),
                            *(({"approved_on": day}, "no day and no words of the owner") for day in (None, "soon", "2027-13-01")),
                            *(({"owner_words": words}, "no day and no words of the owner") for words in (None, " ", True))):
            with self.subTest(change=change):
                self.faulty(two_parts(paid_round(**change)), why)
        self.faulty(two_parts(paid_round(), paid_round(kinds=["fleet-share"])), "two entries for the round r6")
        self.faulty(two_parts(paid_round(), "r7"), "entry 2 of the spending approval's paid rounds names no round")
        for rounds in ("r6", {"r6": paid_round()}, 1, False):
            settings = two_parts()
            settings["spending"]["rounds"] = rounds
            with self.subTest(rounds=rounds):
                self.faulty(settings, "are not a list (spending.rounds)")
        settings = two_parts(paid_round(approved_on="2027-01-06"))  # a yes dated tomorrow: nothing that costs tokens is planned
        self.assertEqual(short(self.orders(settings, job("sim", "sim-share"), job("story", "story-check"))), ["HELD story", "HELD sim"])
        self.assertEqual(short(self.orders(settings, job("sim", "sim-share"), job("story", "story-check"), now="2027-01-06T00:00:00Z")), ["START 1 story", "START 3 sim"])
        self.assertEqual(scheduler.settings_fault(two_parts(paid_round(machines=1), paid_round(round="r7", machines=18))), "")
        settings = two_parts()
        settings["spending"]["rounds"] = None  # `rounds:` with nothing under it
        self.assertEqual(scheduler.settings_fault(settings), "")

    def test_a_paid_job_needs_the_entry_of_its_round(self) -> None:
        sim = job("sim", "sim-share")
        self.assertEqual(short(self.orders(two_parts(paid_round()), sim)), ["START 3 sim"])
        none = "HELD: sim (sim-share): the spending approval does not cover sim-share jobs: it covers"
        for label, settings, made, now, start, why in (
                ("no entry", two_parts(), sim, NOW, none, "no entry covers sim-share jobs of the round r6"),
                ("another round's", two_parts(paid_round(round="r7")), sim, NOW, none, "no entry covers sim-share jobs of the round r6"),
                ("another kind's", two_parts(paid_round(kinds=["fleet-share"])), sim, NOW, none, "no entry covers sim-share jobs of the round r6"),
                ("past its moment", two_parts(paid_round()), sim, "2027-01-08T19:00:01Z", "HELD: sim (sim-share)", "covers the round r6 until 2027-01-08T19:00:00Z, and it is 2027-01-08T19:00:01Z (spending.rounds)")):
            with self.subTest(label):
                (order,) = self.orders(settings, made, now=now)
                self.assertTrue(order.startswith(start), order)
                self.assertIn(why, order)
        self.assertEqual(short(self.orders(two_parts(paid_round()), sim, now="2027-01-08T19:00:00Z")), ["START 3 sim"])
        players = {"kinds": ["fleet-share", "research"]}
        (order,) = self.orders(two_parts(paid_round(**players)), job("fleet", "fleet-share"))
        self.assertIn("this one names no round (spending.rounds)", order)
        self.assertEqual(short(self.orders(two_parts(paid_round(**players)), job("fleet", "fleet-share", round="r6"))), ["START 1 fleet"])
        # on this machine too, where the job has model sessions; and it is asked again at the start
        self.assertEqual(short(self.orders(two_parts(paid_round()), job("think", "research", "here", round="r6"))), ["HELD think"])
        self.assertEqual(short(self.orders(two_parts(paid_round(**players)), job("think", "research", "here", round="r6"))), ["RUN HERE think"])
        queue = queue_of(two_parts(paid_round()), sim)
        queue.plan(NOW, record=True)
        with self.assertRaisesRegex(scheduler.No, "sim may not start: the spending approval covers the round r6 until"):
            queue.event("started", "sim", "2027-01-08T19:00:01Z")
        # a check's round is not looked at
        self.assertEqual(short(self.orders(two_parts(), job("story", "story-check", round="r9"))), ["START 1 story"])

    def test_each_part_counts_its_own_slots(self) -> None:
        stories, sims = [job(f"story-{letter}", "story-check") for letter in "abcdef"], [job(f"sim-{n}", "sim-share") for n in range(4)]
        for record in (False, True):  # a dry run counts what it would give, too
            with self.subTest(record=record):
                orders = queue_of(two_parts(paid_round()), *stories, *sims).plan(NOW, record=record)
                self.assertEqual(short(orders), [f"START {n} story-{letter}" for n, letter in enumerate("abcde", 1)] + ["HELD story-f"] + [f"START {n + 6} sim-{n}" for n in range(3)] + ["HELD sim-3"])
        (order,) = [order for order in orders if order.startswith("HELD: sim-3")]
        self.assertEqual(order, "HELD: sim-3 (sim-share): the spending approval covers 3 machines at once for the round r6, and 3 pool slots are in use that count for it (spending.rounds).")
        queue = queue_of(two_parts(paid_round()), *stories[:2], *sims)  # two checks and three of the round's: its fourth is held
        self.assertEqual(short(queue.plan(NOW, record=True))[-2:], ["START 5 sim-2", "HELD sim-3"])
        queue.add(stories[2:], NOW)  # the round's three take none of the checks' five
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 6 story-c", "START 7 story-d", "START 8 story-e", "HELD story-f", "HELD sim-3"])
        self.assertIn("covers 5 machines at once, and 5 pool slots are in use that count for it (spending.covers.machines)", queue.plan(NOW)[0])
        queue.job("sim-3").update(state="assigned", slot=9)  # a fourth slot written in by hand starts nothing either
        with self.assertRaisesRegex(scheduler.No, "sim-3 may not start: the spending approval covers 3 machines at once for the round r6"):
            queue.event("started", "sim-3", NOW)
        two = two_parts(paid_round(machines=1), paid_round(round="r7", machines=1))  # two rounds, each with a number of its own
        other = lambda n: job(f"other-{n}", "sim-share", round="r7", command=[*COMMANDS["sim-share"], *results(f"other-{n}", "r7"), "--seed", str(n)])  # noqa: E731
        self.assertEqual(short(self.orders(two, *sims[:2], other(1), other(2))), ["START 3 sim-0", "HELD sim-1", "START 4 other-1", "HELD other-2"])
        few = two_parts(paid_round(machines=5))  # the pool's own number holds for all of it together
        few["pool"]["slots"] = 6
        self.assertEqual(short(self.orders(few, *stories[:5], *sims)), [f"START {n} story-{letter}" for n, letter in enumerate("abcde", 1)] + ["START 6 sim-0"] + [f"WAITS sim-{n}" for n in (1, 2, 3)])

    def test_a_slot_that_falls_under_no_part_counts_for_every_part(self) -> None:
        settings = two_parts(paid_round(machines=1), machines=1)
        queue = queue_of(settings, job("story", "story-check"), job("sim", "sim-share"), job("gone", "fleet-share", round="r5"))
        self.assertEqual(short(queue.plan(NOW)), ["START 1 story", "START 3 sim", "HELD gone"])
        queue.job("gone").update(state="running", slot=9, started=NOW, heartbeat=NOW)  # its round's entry was taken away while it ran
        self.assertEqual(short(queue.plan(NOW)), ["HELD story", "HELD sim"])
        queue.job("gone").update(state="done", slot=None)
        for name in ("story", "sim"):  # an entry that is not whole: its word on what it runs is not taken
            queue = queue_of(settings, job("story", "story-check"), job("sim", "sim-share"), job("broken", "story-check" if name == "sim" else "sim-share"))
            queue.job("broken").update(state="running", slot=9, tries="none")
            queue.job(name).update(state="assigned", slot=4)
            with self.subTest(name), self.assertRaisesRegex(scheduler.No, f"{name} may not start: the spending approval covers 1 machines at once"):
                queue.event("started", name, NOW)

    def test_an_entry_does_not_lift_the_hold_on_players_and_idle_work(self) -> None:
        settings = two_parts(paid_round(kinds=["targeted-play", "fleet-share", "idle-sim"], machines=18))
        settings["pool"]["players_run_measured"] = False
        for kind, why in (("targeted-play", "pool.players_run_measured"), ("fleet-share", "pool.players_run_measured"), ("idle-sim", "pool.idle_simulator_allowed")):
            with self.subTest(kind=kind):
                (order,) = self.orders(settings, job("one", kind, round="r6"))
                self.assertTrue(order.startswith("HELD: one ("), order)
                self.assertIn(why, order)

    def test_a_replay_with_an_approval_of_its_own_takes_no_real_round(self) -> None:
        recorded = {**REAL, "spending": {**REAL["spending"], "rounds": [paid_round(approved_on="2026-12-30")]}}  # a round recorded some day
        self.assertEqual(scheduler.settings_fault(recorded), "")
        self.assertEqual(scheduler.replay(lost_slot(), recorded), scheduler.replay(lost_slot(), REAL))

    def test_what_the_lines_say_to_run_the_work_again_works(self) -> None:
        queue = queue_of(approved(), job("sim", "sim-share"))
        queue.plan(NOW, record=True)
        queue.event("started", "sim", NOW)
        queue.event("failed", "sim", NOW, reason="exit code 1", session_ended=True)
        (order,) = queue.plan(NOW)
        self.assertIn("a new entry with a new id, its own result folder if it writes results, `repeat_on_purpose` and, where the job needs one, the owner's yes for it", order)
        again = {**job("sim", "sim-share"), "id": "sim-2", "command": [word.replace("/jobs/sim/", "/jobs/sim-2/") for word in own("sim-share", "sim")]}
        for made, why in ((job("sim", "sim-share", repeat_on_purpose=True), "the queue already has a job"), (again, "unless the job says repeat_on_purpose")):
            with self.subTest(why), self.assertRaisesRegex(scheduler.No, why):
                queue.add([made], NOW)
        queue.add([{**again, "repeat_on_purpose": True}], NOW)
        self.assertEqual(short(queue.plan(NOW))[-1], "START 3 sim-2")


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
        queue.event("done", "idle-0", NOW, session_ended=True)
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
        self.queue.event("done", "sim-fire", NOW, session_ended=True)
        self.refused("the same work is not queued twice", job("again", "sim-share", key="hash-aaaa:FIRE"))  # also once it is done
        for key in ("HASH-AAAA:fire", " hash-aaaa:FIRE ", "hash-aaaa: FIRE"):  # the same key written another way
            self.refused(r"the job sim-fire already has its key", job("again", "sim-share", key=key))
        self.refused("the job sim-fire already has its kind, command, commit and ROM: the same work is not queued twice",
                     job("again", "sim-share", key="another name for it", command=[word.replace("/sim-fire/", "/again/") for word in self.queue.job("sim-fire")["command"]]))  # the same command on the same game under another key
        self.queue.add([job("again", "sim-share", key="hash-aaaa:FIRE", repeat_on_purpose=True)], NOW)
        self.refused("the queue already has a job again", job("again", "smoke"))
        self.refused("a job has a key", job("no-key", "smoke", key=" "))
        self.refused("repeat_on_purpose is true or false", job("x", "smoke", repeat_on_purpose="yes"))

    def test_a_retired_profile(self) -> None:
        self.refused("it uses the tuning profile combined_1, which was made for an earlier game and is retired",
                     job("old", "sim-share", command=COMMANDS["sim-share"] + results("old") + ["--levels", "agents/results/combined_1.csv"]))
        self.refused("it uses the tuning profile combined_2", job("old", "sim-share", profile="combined_2"))
        self.refused("it uses the tuning profile combined_1", job("old", "sim-share", profile="COMBINED_1"))
        self.refused("it uses the tuning profile combined_1", job("old", "sim-share", profile=" Combined_1 "))
        self.refused("it uses the tuning profile combined_2", job("old", "sim-share", command=COMMANDS["sim-share"] + results("old") + ["--profile", "combined_2"]))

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

    def test_no_word_rides_along_after_an_allowed_start(self) -> None:
        sim, story, tests = COMMANDS["sim-share"][:3], COMMANDS["story-check"][:3], ["python3", "-m", "unittest", "discover", "-s"]
        for kind, command in (("unit-tests", ["make", "check", "SHELL=agents/players/batch.sh"]), ("unit-tests", ["make", "check", "all"]),
                              ("unit-tests", ["make", "check", "-f", "/tmp/x.mk"]), ("unit-tests", ["make", "check", "-C", "/tmp"]),
                              ("unit-tests", ["make", "check", "-j18"]), ("unit-tests", ["make", "check", "-j4", "rom"]),
                              ("script-check", [*tests, "agents/sim/tests", "/any/dir"]), ("script-check", [*tests, "agents/sim/tests", "-s", "/any/dir"]),
                              ("script-check", [*tests, "/any/dir"]), ("script-check", ["python3", "tests/tools_check.py", "-v"]),
                              ("script-check", ["python3", "agents/tickets/ticket.py", "check", "extra"]),
                              ("story-check", [*story, "-j", "18"]), ("story-check", story), ("story-check", [*story, "-j", "4", "--out", "/tmp/x"]),
                              ("smoke", COMMANDS["smoke"][:3]), ("smoke", [*COMMANDS["smoke"][:3], "-j", "6"]),
                              ("sim-share", sim), ("sim-share", [*sim, "-j", "6", *results("x")]), ("sim-share", [*sim, "-j", "4", "--out", "/tmp/x.csv"]),
                              ("sim-share", [*sim, "-j", "4"]), ("sim-share", [*sim, "-j", "4", *results("x")[:2]]),  # no results named, or one of the two
                              ("sim-share", [*sim, "-j", "4", *results("x"), "--shapes", "../../elsewhere.json"]), ("sim-share", [*sim, "-j", "4", *results("x"), "--unknown"]),
                              ("sim-share", [*sim, "-j", "4", "--out", "agents/sim/sim.py", "--summary", "agents/sim/real_teams.py"]),  # a result over a source
                              ("sim-share", [*sim, "-j", "4", "--out", "agents/results/rounds.md", "--summary", "agents/results/sim_bal034.json"]),
                              ("sim-share", [*sim, "-j", "4", *results("x"), "--out", "agents/sim/sim.py"]), ("sim-share", [*sim, "-j", "4", *results("x"), "--summary", "agents/x.csv"]),
                              ("sim-share", [*sim, "-j", "4", *results("x"), "--config", "agents/runs/x.json"]),  # options from a file git does not hold
                              ("sim-share", [*sim, "-j", "4", *results("x"), "--levels", "agents/runs/levels.csv"]),
                              ("sim-share", [*sim, "-j", "4", *results("x"), "--levels", "agents/sim/sim.py"]),
                              ("fleet-share", ["agents/players/fleet.sh", "play", "JOB=r6", "MODEL=opus"]), ("fleet-share", ["agents/players/fleet.sh", "play"]),
                              ("fleet-share", ["agents/players/fleet.sh", "play", "TYPES=FIRE"]), ("build", ["make", "-j4", "release"]),
                              ("picture-sheets", ["uv", "run", "tests/play/screens.py", "/tmp/out"])):
            with self.subTest(command=command):
                self.refused("its command (may only go on as|does not start as)", job("x", kind, command=command))
        for kind, command in (("unit-tests", ["make", "check"]), ("unit-tests", ["make", "check", "-j4", "TESTS=monotype"]),
                              ("story-check", [*story, "-j", "3", "--bosses", "FLANNERY_1", "FIRE", "WATER"]),
                              ("sim-share", [*sim, "-j", "4", *results("ok-20-sim-share"), "-n", "20", "--offsets", "0", "-1", "--types", "FIRE", "--levels", "agents/results/levels.csv",
                                             "--config", "agents/results/sim_bal034.json"]),
                              ("script-check", [*tests, "agents/sim/tests"]), ("fleet-share", ["agents/players/fleet.sh", "play", "JOB=ok-3-fleet-share"])):
            with self.subTest(allowed=command):
                self.assertEqual(self.queue.refusal(job(f"ok-{len(command)}-{kind}", kind, command=command)), "")
        self.refused("its command does not start as a fleet-share may: agents/players/fleet.sh play", job("x", "fleet-share", command=["agents/players/batch.sh"]))

    def test_a_players_entry_starts_only_the_job_of_its_own_name(self) -> None:
        line = ["agents/players/fleet.sh", "play"]
        for kind in job_auth.PLAY_KINDS:
            with self.subTest(kind=kind):
                self.refused("JOB=other: a queue entry starts only the job of its own name", job("p2", kind, command=[*line, "JOB=other"]))
                self.assertEqual(self.queue.refusal(job("p2", kind, command=[*line, "JOB=p2"])), "")

    def test_a_yes_copied_to_another_players_entry_is_held(self) -> None:
        """Two entries can no longer share a play line, so the digest of a yes, which names the line, tells them apart."""
        first = as_added(job("p1", "targeted-play", "here"))
        shared = {**first, "id": "p2", "key": "p2"}  # p1's line, yes and digest under another id: once handed out
        (order,) = scheduler.Queue({"jobs": [shared]}, approved()).plan(NOW)
        self.assertIn("JOB=p1: a queue entry starts only the job of its own name", order)
        second = job("p2", "targeted-play", "here", repeat_on_purpose=True, owner_yes=dict(first["owner_yes"]))
        self.refused("its owner_yes holds a digest that is not this job's", second)
        written = {**as_added(job("p2", "targeted-play", "here")), "owner_yes": first["owner_yes"]}
        (order,) = scheduler.Queue({"jobs": [written]}, approved()).plan(NOW)
        self.assertIn("the owner's yes was given for another job than this entry now is", order)

    def test_a_simulator_job_writes_into_its_own_folder_and_nowhere_else(self) -> None:
        """What got past the second version: --summary agents/sim/real_teams.py, and a result written over another job's or another round's."""
        sim = COMMANDS["sim-share"]
        for name, command, round_id, why in (
                ("mine", [*sim, *results("other")], "r6", "--out agents/results/rounds/r6/jobs/other/sim.csv: a job writes its results into its own folder of its round and nowhere else (agents/results/rounds/r6/jobs/mine/)"),
                ("mine", [*sim, *results("mine", "r4")], "r6", "--out agents/results/rounds/r4/jobs/mine/sim.csv: a job writes its results into its own folder"),
                ("mine", [*sim, *results("mine")[:2], "--summary", "agents/results/rounds/r6/jobs/other/summary.csv"], "r6", "--summary agents/results/rounds/r6/jobs/other/summary.csv: a job writes"),
                ("mine", [*sim, *results("mine")], None, "a job writes its results into its own folder of its round and nowhere else, and this job names no round")):
            with self.subTest(why=why):
                self.refused(re.escape(why), {key: value for key, value in job(name, "sim-share", command=command, round=round_id).items() if value is not None})
        self.assertEqual(self.queue.refusal(job("mine", "sim-share", command=[*sim, *results("mine")])), "")
        self.queue.add([job("first", "sim-share", command=[*sim, *results("first"), "--types", "FIRE"])], NOW)
        self.refused("the job first already has its kind, command, commit and ROM",  # where the results go is not what the work is
                     job("second", "sim-share", command=[*sim, *results("second"), "--types", "FIRE"]))

    def test_what_every_job_names(self) -> None:
        self.refused("'mining' is not a kind of job", {**job("x", "smoke"), "kind": "mining"})
        self.refused("a job names its commit and its ROM by their full sha1", job("x", "smoke", commit="1111111"))
        self.refused("a job names its commit and its ROM by their full sha1", job("x", "smoke", rom_sha1=None))
        self.refused("a job says where it runs", job("x", "smoke", where="anywhere"))
        self.refused("a job has an id of small letters", job("X y", "smoke"))
        self.refused("its round is not a round's name", job("x", "smoke", round="../../.."))
        with self.assertRaisesRegex(scheduler.No, "a plan is a list of jobs"):
            self.queue.add({"id": "x"}, NOW)
        with self.assertRaisesRegex(scheduler.No, "a job has an id"):
            self.queue.add(["x"], NOW)


class TopUps(unittest.TestCase):
    """builds_on: a simulator job names earlier result files of its own round, each with its sha1."""

    FILE, ONE, TWO = "agents/results/rounds/r6/jobs/first/sim.csv", "a" * 40, "b" * 40

    def top_up(self, name: str, builds_on, **more) -> dict:
        command = [*COMMANDS["sim-share"], *results(name), "--seed", "1"]
        made = job(name, "sim-share", command=command, **more)
        return made if builds_on is None else {**made, "builds_on": builds_on}

    def test_the_field_is_kept_and_checked(self) -> None:
        named = [[self.FILE, self.ONE], [f"{self.FILE}.gz", self.TWO]]
        queue = queue_of(approved(), self.top_up("second", named))
        self.assertEqual(queue.job("second")["builds_on"], named)
        self.assertEqual(short(queue.plan(NOW)), ["START 3 second"])
        not_a_list = "its builds_on is not a list of pairs, each a file and its sha1"
        no_file = r"a \.csv or \.csv\.gz file under agents/results/rounds/r6/, not one of the job's own folder"
        no_sha1 = "a sha1 of 40 hex digits"
        for builds_on, why in ((None, not_a_list), ([], not_a_list), ("a.csv", not_a_list), ({self.FILE: self.ONE}, not_a_list),
                               ([self.FILE, self.ONE], not_a_list), ([[self.FILE]], not_a_list), ([[self.FILE, self.ONE, "x"]], not_a_list),
                               ([[self.FILE, 7]], not_a_list), ([[self.FILE, "A" * 40]], no_sha1), ([[self.FILE, "a" * 39]], no_sha1),
                               ([[self.FILE, "g" * 40]], no_sha1), ([[f"/{self.FILE}", self.ONE]], no_file),
                               ([["agents/results/rounds/r6/../r5/x.csv", self.ONE]], no_file), ([["agents/results/rounds/r6//x.csv", self.ONE]], no_file),
                               ([["agents/results/rounds/r6/./x.csv", self.ONE]], no_file), ([["agents/results/rounds/r5/jobs/first/sim.csv", self.ONE]], no_file),
                               ([["agents/results/sim.csv", self.ONE]], no_file), ([["agents/results/rounds/r6/a b.csv", self.ONE]], no_file),
                               ([["agents/results/rounds/r6/a\nb.csv", self.ONE]], no_file), ([["agents/results/rounds/r6/x.json", self.ONE]], no_file),
                               ([["agents/results/rounds/r6/jobs/bad/sim.csv", self.ONE]], no_file),
                               ([[self.FILE, self.ONE], [self.FILE, self.TWO]], "its builds_on names a file twice")):
            with self.subTest(builds_on=builds_on):
                made = self.top_up("bad", None)
                made["builds_on"] = builds_on
                queue = queue_of(approved())
                with self.assertRaisesRegex(scheduler.No, why):
                    queue.add([made], NOW)
                queue.data["jobs"].append({**made, "state": "waiting", "tries": 0, "slot": None, "history": []})  # written by hand
                orders = queue.plan(NOW, record=True)
                self.assertEqual((short(orders), len(orders[0].splitlines())), (["INVALID bad"], 1), orders)
        smoke = queue_of(approved())
        with self.assertRaisesRegex(scheduler.No, "a smoke job has no builds_on"):
            smoke.add([job("smoke", "smoke", builds_on=named)], NOW)
        no_round = self.top_up("loose", named)
        del no_round["round"]
        with self.assertRaisesRegex(scheduler.No, "writes its results into its own folder"):
            queue_of(approved(), no_round)

    def test_the_earlier_files_are_part_of_what_the_work_is(self) -> None:
        queue = queue_of(approved(), self.top_up("first", None))
        queue.add([self.top_up("second", [[self.FILE, self.ONE]])], NOW)  # the same line, on the first one's file
        queue.add([self.top_up("third", [[self.FILE, self.TWO]])], NOW)  # and on another file
        for name, builds_on, same in (("again", None, "first"), ("moved", [[f"{self.FILE}.gz", self.ONE]], "second"),
                                      ("twice", [[self.FILE, self.ONE], [f"{self.FILE}.gz", self.ONE]], "second")):
            with self.subTest(name), self.assertRaisesRegex(scheduler.No, f"the job {same} already has its kind, command, commit and ROM"):
                queue.add([self.top_up(name, builds_on)], NOW)

    def test_the_same_rows_packed_and_plain_are_the_same_work(self) -> None:
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(scheduler, "REPO", Path(folder)):
            env = {**{name: value for name, value in os.environ.items() if not name.startswith("GIT_")},
                   "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
            git = lambda *words: subprocess.run(["git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@example.invalid", *words],  # noqa: E731
                                                capture_output=True, text=True, check=True, env=env).stdout.strip()
            rows, other = b"pair,outcome\r\n0,won\r\n", b"pair,outcome\r\n1,won\r\n"
            packed, another = f"{self.FILE}.gz", "agents/results/rounds/r6/jobs/other/sim.csv.gz"
            files = {self.FILE: rows, packed: gzip.compress(rows, mtime=0), another: gzip.compress(other, mtime=0)}
            git("init", "-q")
            for name, data in files.items():
                (Path(folder) / name).parent.mkdir(parents=True, exist_ok=True)
                (Path(folder) / name).write_bytes(data)
            git("add", "-A")
            git("commit", "-q", "-m", "stored results")
            commit = git("rev-parse", "HEAD")
            named = {name: [[name, hashlib.sha1(data).hexdigest()]] for name, data in files.items()}
            for first, again in ((self.FILE, packed), (packed, self.FILE)):
                with self.subTest(first=first):
                    queue = queue_of(approved(), self.top_up("top", named[first], commit=commit))
                    with self.assertRaisesRegex(scheduler.No, "the job top already has its kind, command, commit and ROM"):
                        queue.add([self.top_up("again", named[again], commit=commit)], NOW)
                    queue.add([self.top_up("different", named[another], commit=commit)], NOW)  # packed too, and other rows
                    queue.add([self.top_up("on-purpose", named[again], commit=commit, repeat_on_purpose=True)], NOW)
                    self.assertEqual(queue.job("on-purpose")["builds_on"], named[again])  # the stored file's sha1, as named
            # a packed file that cannot be read as the job names it counts by its stored sha1
            queue = queue_of(approved(), self.top_up("top", named[self.FILE], commit=commit))
            queue.add([self.top_up("named-otherwise", [[packed, "c" * 40]], commit=commit)], NOW)
            queue.add([self.top_up("not-there", [["agents/results/rounds/r6/gone.csv.gz", "d" * 40]], commit=commit)], NOW)


class TopUpFiles(unittest.TestCase):
    """`add` reads the files a job builds on from the job's commit, in a made-up repository."""

    PLAIN, PACKED = "agents/results/rounds/r6/jobs/first/sim.csv", "agents/results/rounds/r6/jobs/other/sim.csv.gz"
    ROWS = b"pair,outcome\r\n0,won\r\n"

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.env = {**{name: value for name, value in os.environ.items() if not name.startswith("GIT_")},
                    "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
        patched = mock.patch.object(scheduler, "REPO", self.root)
        patched.start()
        self.addCleanup(patched.stop)
        self.files = {self.PLAIN: self.ROWS, self.PACKED: gzip.compress(b"pair,outcome\r\n1,won\r\n", mtime=0)}
        self.git("init", "-q")
        for name, data in self.files.items():
            self.write(name, data)
        self.commit = self.commit_all("stored results")

    def git(self, *words: str) -> str:
        return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, check=True, env=self.env).stdout.strip()

    def write(self, name: str, data: bytes) -> None:
        (self.root / name).parent.mkdir(parents=True, exist_ok=True)
        (self.root / name).write_bytes(data)

    def commit_all(self, message: str) -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def top_up(self, name: str, builds_on: list, commit: str = "") -> dict:
        command = [*COMMANDS["sim-share"], *results(name), "--seed", "1"]
        return {**job(name, "sim-share", command=command, commit=commit or self.commit), "builds_on": builds_on}

    def sha(self, name: str) -> str:
        return hashlib.sha1(self.files[name]).hexdigest()

    def queue(self) -> scheduler.Queue:
        return scheduler.Queue({"jobs": []}, approved(), ask_dev=True)

    def refused(self, why: str, builds_on: list, commit: str = "") -> None:
        queue = self.queue()
        with self.assertRaisesRegex(scheduler.No, why) as caught:
            queue.add([self.top_up("second", builds_on, commit)], NOW)
        self.assertEqual((queue.data["jobs"], len(str(caught.exception).splitlines())), ([], 1))

    def test_the_files_as_the_commit_holds_them_are_accepted(self) -> None:
        named = [[self.PLAIN, self.sha(self.PLAIN)], [self.PACKED, self.sha(self.PACKED)]]  # packed: by the sha1 as stored
        queue = self.queue()
        queue.add([self.top_up("second", named)], NOW)
        self.assertEqual(queue.job("second")["builds_on"], named)
        self.write(self.PLAIN, b"changed since, in the checkout only\n")
        (self.root / self.PACKED).unlink()
        self.queue().add([self.top_up("second", named)], NOW)  # the commit's content counts, not the checkout's

    def test_another_content_than_the_commits_is_refused(self) -> None:
        there = self.sha(self.PLAIN)
        self.refused(f"{self.PLAIN} with the sha1 aaaaaaaaaa, and in the job's commit {self.commit[:10]} its sha1 is {there[:10]}", [[self.PLAIN, "a" * 40]])
        self.refused("with the sha1", [[self.PACKED, self.sha(self.PACKED)], [self.PLAIN, "a" * 40]])  # every file is read
        unpacked = hashlib.sha1(gzip.decompress(self.files[self.PACKED])).hexdigest()
        self.refused("with the sha1", [[self.PACKED, unpacked]])  # the sha1 is of the file as stored
        later = b"pair,outcome\r\n0,lost\r\n"
        self.write(self.PLAIN, later)
        self.commit_all("other rows")
        self.refused("with the sha1", [[self.PLAIN, hashlib.sha1(later).hexdigest()]])  # the job's commit, not the latest

    def test_a_file_the_commit_does_not_hold_is_refused(self) -> None:
        gone = "agents/results/rounds/r6/jobs/gone/sim.csv"
        why = f"{gone}, which this repository does not show in the job's commit {self.commit[:10]}"
        self.refused(why, [[gone, "a" * 40]])
        self.write(gone, self.ROWS)  # in the checkout, not in the commit
        self.refused(why, [[gone, hashlib.sha1(self.ROWS).hexdigest()]])
        self.commit_all("stored later")
        self.refused(why, [[gone, hashlib.sha1(self.ROWS).hexdigest()]])
        self.refused("does not show in the job's commit 1111111111", [[self.PLAIN, self.sha(self.PLAIN)]], commit=COMMIT)  # no such commit here

    def test_a_made_up_sha1_does_not_get_a_second_job_past_the_first(self) -> None:
        queue = self.queue()
        queue.add([self.top_up("first-top", [[self.PLAIN, self.sha(self.PLAIN)]])], NOW)
        with self.assertRaisesRegex(scheduler.No, "with the sha1"):
            queue.add([self.top_up("second", [[self.PLAIN, "a" * 40]])], NOW)
        with self.assertRaisesRegex(scheduler.No, "the job first-top already has its kind, command, commit and ROM"):
            queue.add([self.top_up("second", [[self.PLAIN, self.sha(self.PLAIN)]])], NOW)

    def test_add_alone_asks_and_only_a_queue_that_asks_the_repository(self) -> None:
        made = self.top_up("second", [[self.PLAIN, "a" * 40]])
        scheduler.Queue({"jobs": []}, approved()).add([made], NOW)  # as `replay` adds: it has no repository to ask
        queue = self.queue()
        queue.data["jobs"].append(as_added(made))  # an entry that is in the queue already is not read again
        self.assertNotIn("INVALID", " ".join(queue.plan(NOW)))

    def test_the_command_line_asks(self) -> None:
        own_locks(self, self.root)
        queue, plan = self.root / "queue.json", self.root / "plan.json"
        self.write("agents/config/resources.yaml", (REPO / "agents/config/resources.yaml").read_bytes())
        for sha1, code in (("a" * 40, 1), (self.sha(self.PLAIN), 0)):
            plan.write_text(json.dumps({"jobs": [self.top_up("second", [[self.PLAIN, sha1]])]}))
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(scheduler.main(["--queue", str(queue), "add", str(plan), "--now", NOW]), code, err.getvalue())
            self.assertEqual((queue.exists(), "with the sha1" in err.getvalue()), (code == 0, code == 1), err.getvalue())


class ByHand(unittest.TestCase):
    """A queue file is a file: someone can write into it. Every rule is checked again at each plan and each start,
    so an entry that was changed by hand is judged like a new one; and one that may be running holds everything up."""

    def changed(self, **fields) -> tuple[scheduler.Queue, list[str]]:
        queue = queue_of(approved(), job("fleet", "fleet-share", yes=False), job("tests", "unit-tests", "here", yes=False))
        queue.job("fleet").update(fields)
        return queue, queue.plan(NOW, record=True)

    def test_a_job_that_says_it_runs_somewhere_else_is_not_started(self) -> None:
        for where in ("Pool", "cloud", "", None, "POOL", " pool", 3, ["pool"]):
            with self.subTest(where=where):
                queue, orders = self.changed(where=where)
                self.assertEqual(short(orders), ["INVALID fleet", "RUN HERE tests"])
                self.assertIn("a job says where it runs", orders[0])
                self.assertEqual(queue.busy_slots(), {})  # and it was given no slot
                with self.assertRaisesRegex(scheduler.No, "the queue's entry is not whole"):
                    queue.event("started", "fleet", NOW)
        queue, orders = self.changed()  # as it was queued: a pool job without the owner's yes
        self.assertEqual(short(orders), ["RUN HERE tests", "HELD fleet"])

    def test_whatever_else_is_written_into_an_entry(self) -> None:
        for fields, why in (({"command": ["agents/players/batch.sh"]}, "its command does not start as a fleet-share may"),
                            ({"command": ["agents/players/fleet.sh", "play", "JOB=r6", "MODEL=opus"]}, "its command may only go on as"),
                            ({"command": "agents/players/fleet.sh play JOB=r6"}, "not a list of plain words"),
                            ({"profile": "combined_1"}, "it uses the tuning profile combined_1"),
                            ({"kind": "mining"}, "'mining' is not a kind of job"), ({"kind": None}, "is not a kind of job"), ({"kind": ["smoke"]}, "is not a kind of job"),
                            ({"tries": -1000}, "its tries are not a number from 0 to 9"), ({"tries": "1"}, "its tries are not a number"),
                            ({"tries": True}, "its tries are not a number"), ({"tries": 1.5}, "its tries are not a number"),
                            ({"state": "ready"}, "'ready' is not a state of a job"), ({"state": "assigned"}, "it is assigned and has no slot"),
                            ({"state": "running", "slot": 99}, "its slot is not one of the pool's slots"), ({"slot": "3"}, "its slot is not one"),
                            ({"commit": "HEAD"}, "by their full sha1"), ({"round": "../../.."}, "its round is not a round's name"),
                            ({"owner_yes": "yes"}, "its owner_yes is not a day and the owner's words"), ({"key": None}, "a job has a key"),
                            ({"id": "../x"}, "a job has an id")):
            with self.subTest(fields=fields):
                queue, orders = self.changed(**fields)
                may_run = fields.get("state") in ("ready", "assigned", "running")  # by its own word it may hold a slot or this machine
                self.assertEqual([order.split(":")[0] for order in orders], ["INVALID", "WAITS" if may_run else "RUN HERE"])
                self.assertIn(why, orders[0])
                if may_run:
                    self.assertIn("tests (unit-tests): the queue's entry fleet cannot be read and may be running: nothing starts until it is put right", orders[1])
                self.assertIn("INVALID", queue.status()[0])  # and the status says so instead of failing
        queue = scheduler.Queue({"jobs": ["a word", None, 7, {"id": "half"}]}, approved())
        self.assertEqual([order.split(":")[0] for order in queue.plan(NOW, record=True)], ["INVALID"] * 4)
        self.assertEqual(len(queue.status()), 5)
        with self.assertRaisesRegex(scheduler.No, "the queue is not a list of jobs"):
            scheduler.Queue({"jobs": {"a": 1}}, approved())

    def test_a_running_entry_that_was_damaged_still_holds_what_it_held(self) -> None:
        """What got past the second version: a running job with slot "3" stopped counting, and a second job got slot 3."""
        def day(**fields) -> tuple[scheduler.Queue, list[str]]:
            queue = queue_of(approved(), job("first", "story-check"), job("here-1", "unit-tests", "here", yes=False))
            queue.plan(NOW, record=True)
            queue.event("started", "first", NOW, slot=1)
            queue.event("started", "here-1", NOW)
            queue.add([job("second", "story-check"), job("here-2", "unit-tests", "here", yes=False)], NOW)
            queue.job(fields.pop("of", "first")).update(fields)
            return queue, queue.plan(NOW, record=True)

        self.assertEqual(short(day()[1]), ["START 2 second", "WAITS here-2"])  # as it should be: slot 1 and this machine are taken
        for fields in ({"slot": "1"}, {"slot": None}, {"slot": 99}, {"where": "Pool"}, {"state": "Running"}, {"state": None}, {"kind": "mining"}, {"commit": "HEAD"},
                       {"of": "here-1", "where": "Here"}, {"of": "here-1", "tries": "0"}, {"of": "here-1", "state": "RUNNING"}):
            with self.subTest(fields=dict(fields)):
                name = fields.get("of", "first")
                queue, orders = day(**fields)
                self.assertEqual(short(orders), [f"INVALID {name}", "WAITS second", "WAITS here-2"])
                self.assertIn(f"the queue's entry {name} cannot be read and may be running: nothing starts until it is put right", orders[-1])
                self.assertEqual((queue.job("second")["state"], queue.job("here-2")["state"]), ("waiting", "waiting"))
                with self.assertRaisesRegex(scheduler.No, f"here-2 may not start: the queue's entry {name} cannot be read and may be running"):
                    queue.event("started", "here-2", NOW)  # a start typed by hand (run_job.py --here) is held by the same rule
        queue = queue_of(approved(), job("first", "story-check"), job("second", "story-check"), job("here-1", "unit-tests", "here", yes=False))
        queue.plan(NOW, record=True)
        queue.job("here-1").update(state="Running")
        self.assertEqual(queue.event("started", "second", NOW, slot=2), "started on slot 2")  # it had its slot before: what its machine does is still recorded,
        self.assertEqual(queue.event("heartbeat", "second", NOW), "still running")            # so the plan does not take it for a session that never started

    def test_one_id_twice_and_one_slot_twice(self) -> None:
        queue = queue_of(approved(), job("first", "story-check"), job("second", "story-check"), job("third", "story-check"))
        queue.plan(NOW, record=True)
        queue.job("second")["slot"] = 1  # two entries hold slot 1
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), ["INVALID first", "INVALID second"])
        self.assertIn("another entry holds its slot 1 too", orders[0])
        twice = queue_of(approved(), job("first", "story-check"), job("second", "story-check"))
        twice.data["jobs"].append(copy.deepcopy(twice.job("first")))
        orders = twice.plan(NOW, record=True)
        self.assertEqual(short(orders), ["INVALID first", "INVALID first", "START 1 second"])  # neither says it runs: the rest goes on
        self.assertIn("the queue has more than one entry with its id", orders[0])
        twice.data["jobs"][0]["state"] = "running"
        twice.data["jobs"][0]["slot"] = 3
        twice.add([job("fourth", "story-check")], NOW)
        self.assertEqual(short(twice.plan(NOW, record=True))[-1], "WAITS fourth")

    def test_settings_that_cannot_be_read_are_refused_in_one_line(self) -> None:
        for change, why in ((lambda s: s.update(priorities=None), "priorities is not a list of names"), (lambda s: s.update(priorities=[]), "priorities is not a list of names"),
                            (lambda s: s["pool"].update(slots="18"), "pool does not have its slots"), (lambda s: s.update(job_kinds=[]), "job_kinds is not a list of kinds"),
                            (lambda s: s["job_kinds"]["smoke"]["commands"][0].update(rest="("), "the kind smoke has a rest that is not a pattern: ("),
                            (lambda s: s["job_kinds"]["smoke"].update(commands="x"), "the kind smoke has commands that are not each a start"),
                            (lambda s: s["job_kinds"]["smoke"].update(priority="first"), "the kind smoke does not have its priority"),
                            (lambda s: s["job_kinds"]["smoke"].pop("minutes"), "the kind smoke does not have its priority")):
            settings = approved()
            change(settings)
            with self.subTest(why=why), self.assertRaisesRegex(scheduler.No, re.escape(why)):
                scheduler.Queue({"jobs": []}, settings)
        self.assertEqual(scheduler.settings_fault(REAL), "")

    def test_a_yes_written_in_by_hand_still_needs_the_spending_approval(self) -> None:
        queue = queue_of(unapproved(), job("fleet", "fleet-share", yes=False))
        queue.job("fleet")["owner_yes"] = dict(YES)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["HELD fleet"])
        queue.job("fleet").update(state="assigned", slot=5)  # and a slot written in by hand starts nothing either
        with self.assertRaisesRegex(scheduler.No, "fleet may not start: no spending approval is recorded"):
            queue.event("started", "fleet", NOW, slot=5)


class WhatHappened(unittest.TestCase):
    def test_a_lost_slot_a_long_run_and_the_second_failure(self) -> None:
        lines = scheduler.replay(lost_slot(), REAL)
        said = "\n".join(lines)
        for expected in ("09:40:00Z nothing to do",  # one 'still running' file missed: not yet
                         "09:55:00Z LOOK: sim-fire on slot 3 has sent no 'still running' file for 35 minutes",
                         "09:56:00Z REFUSED: sim-fire: end the session of slot 3 first",
                         "10:09:00Z REFUSED: sim-water: end the session of slot 4 first",  # done, too, when no record is given
                         "10:10:00Z sim-water: done",
                         "09:58:00Z sim-fire: slot-lost (the slot was lost), try 1: stopped, a ticket is asked for",
                         "09:59:00Z REFUSED: sim-fire-again: the job sim-fire already has its key",
                         "10:00:00Z TICKET: sim-fire failed 1 times (the slot was lost) and is stopped: open a ticket for it. "
                         f"To run the work again: {AGAIN} and, where the job needs one, the owner's yes for it.",
                         "10:02:00Z REFUSED: sim-fire is stopped: only a job that has a slot",
                         "10:40:00Z REFUSED: sim-fire is stopped: only a job with a slot",
                         "11:40:00Z STOP: story on slot 1 has run 155 minutes, and a story-check may take 150",
                         "11:41:00Z story: failed (timed-out), try 1: back in the queue",
                         "11:42:00Z START: slot 1 takes story",
                         "end: sim-fire: stopped, sim-share, pool, try 1, the slot was lost",
                         "end: 3 jobs: 0 waiting, 1 assigned, 0 running, 1 done, 1 stopped"):
            with self.subTest(expected=expected):
                self.assertIn(expected, said)
        self.assertEqual(said.count("TICKET:"), 1)  # asked for once
        self.assertEqual(lines, scheduler.replay(lost_slot(), REAL))  # the same every time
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
        with self.assertRaisesRegex(scheduler.No, "here is running: only a job that has a slot, or one that runs here, is started"):
            queue.event("started", "here", NOW)  # it runs already
        for what, reason in (("done", ""), ("failed", "slot lost"), ("failed", "exit code 1"), ("slot-lost", "")):
            with self.subTest(what=what), self.assertRaisesRegex(scheduler.No, "a: end the session of slot 3 first"):
                queue.event(what, "a", "2027-01-05T10:30:00Z", reason=reason)  # however it ended: its machine may still be working
        self.assertEqual(queue.busy_slots(), {3: "a"})
        self.assertEqual(queue.event("done", "a", "2027-01-05T10:30:00Z", session_ended=True), "done")
        self.assertEqual(queue.busy_slots(), {})
        with self.assertRaisesRegex(scheduler.No, "here runs here and has no slot to lose"):
            queue.event("slot-lost", "here", NOW, session_ended=True)
        with self.assertRaisesRegex(scheduler.No, "is not a time"):
            queue.event("done", "here", "after lunch")
        self.assertEqual(queue.job("a")["history"], ["2027-01-05T09:00:00Z queued", f"{NOW} assigned to slot 3", f"{NOW} started on slot 3", "2027-01-05T10:30:00Z done"])

    def test_a_kind_without_a_retry_stops_at_its_first_failure(self) -> None:
        queue = queue_of(approved(idle_simulator_allowed=True), job("idle", "idle-sim"))
        queue.plan(NOW, record=True)
        queue.event("started", "idle", NOW)
        self.assertEqual(queue.event("failed", "idle", NOW, reason="exit code 1", session_ended=True), "failed (exit code 1), try 1: stopped, a ticket is asked for")
        self.assertEqual(short(queue.plan(NOW, record=True)), ["TICKET idle"])
        self.assertEqual(queue.plan(NOW, record=True), [])

    def test_a_failed_players_job_is_not_tried_again(self) -> None:
        """The owner, Dec 30: "no automatic second try for paid jobs; a failed start comes back to me" (TLS-198), and
        none for the simulator's kind either (TLS-131). The retries are the real settings'; a check job goes back in the
        queue as before."""
        queue = queue_of(approved(), job("one-game", "targeted-play"), job("fleet", "fleet-share"), job("sim", "sim-share"), job("story", "story-check"))
        queue.plan(NOW, record=True)
        said = {}
        for name in ("one-game", "fleet", "sim", "story"):
            queue.event("started", name, NOW)
            said[name] = queue.event("failed", name, NOW, reason="exit code 1", session_ended=True)
        stopped, again = "failed (exit code 1), try 1: stopped, a ticket is asked for", "failed (exit code 1), try 1: back in the queue"
        self.assertEqual(said, {"one-game": stopped, "fleet": stopped, "sim": stopped, "story": again})
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), ["TICKET one-game", "TICKET fleet", "TICKET sim", "START 1 story"])
        self.assertEqual(orders[0], "TICKET: one-game failed 1 times (exit code 1) and is stopped: open a ticket for it. To run the work again: "
                                    f"{AGAIN} and, where the job needs one, the owner's yes for it.")

    def test_a_job_that_got_a_slot_and_never_started_is_reported(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"))
        queue.plan(NOW, record=True)
        self.assertEqual(queue.plan("2027-01-05T10:29:00Z"), [])
        (order,) = queue.plan("2027-01-05T10:31:00Z")
        self.assertIn("LOOK: a got slot 1 31 minutes ago and has not started: look at that session", order)
        self.assertEqual(queue.event("slot-lost", "a", "2027-01-05T10:35:00Z", session_ended=True), "slot-lost (the slot was lost), try 1: back in the queue")

    def test_on_this_machine_one_queued_job_at_a_time_and_tests_first(self) -> None:
        queue = queue_of(approved(), job("sim", "sim-share", "here"), job("idle", "idle-sim", "here"), job("tests", "unit-tests", "here", yes=False),
                         job("story", "story-check", "here", yes=False))
        self.assertEqual(short(queue.plan(NOW, record=True)), ["RUN HERE tests", "WAITS story", "WAITS sim", "HELD idle"])
        with self.assertRaisesRegex(scheduler.No, "idle may not start: idle simulator work is not allowed yet"):
            queue.event("started", "idle", NOW)
        queue.event("started", "sim", NOW)  # the simulation was started all the same
        orders = queue.plan(NOW, record=True)
        self.assertEqual(short(orders), ["WAITS tests", "WAITS story", "HELD idle"])
        self.assertIn("sim runs on this machine, and one queued job runs here at a time", orders[0])
        with self.assertRaisesRegex(scheduler.No, "tests may not start: another queued job runs on this machine"):
            queue.event("started", "tests", NOW)
        queue.event("done", "sim", NOW)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["RUN HERE tests", "WAITS story", "HELD idle"])


def run_job_record(entry: dict, slot: int | None, ended: str, code: int = 0) -> dict:
    with tempfile.TemporaryDirectory() as folder, mock.patch.object(run_job, "REPO", Path(folder)), mock.patch.object(run_job.locks, "run", return_value=code):
        return run_job.run(entry, slot, clock=lambda: ended)


class TheRecordFreesTheSlot(unittest.TestCase):
    """A pool job's own record shows that it has ended: its slot is free and its session is kept."""
    ENDED = "2027-01-05T10:30:00Z"

    def running(self, *names: str) -> scheduler.Queue:
        """A pool of one slot: the first job runs on it, the others wait."""
        queue = queue_of(approved(slots=1, test_slots=0), *(job(name, "story-check") for name in names or ("a",)))
        queue.plan(NOW, record=True)
        queue.event("started", (names or ("a",))[0], NOW)
        return queue

    def record(self, queue: scheduler.Queue, name: str = "a", code: int = 0) -> dict:
        """The record run_job.py itself writes for the queue's entry, its tool a stand-in that ends with `code`."""
        entry = queue.job(name)
        return run_job_record(entry, entry["slot"], self.ENDED, code)

    def refused(self, queue: scheduler.Queue, what: str, why: str, record: dict, **more) -> None:
        before = copy.deepcopy(queue.data)
        with self.assertRaisesRegex(scheduler.No, why):
            queue.event(what, "a", self.ENDED, record=record, **more)
        self.assertEqual((queue.data, queue.busy_slots()), (before, {1: "a"}))

    def test_done_frees_the_slot_and_the_next_plan_gives_it_again(self) -> None:
        queue = self.running("a", "b")
        self.assertEqual(short(queue.plan(NOW)), ["WAITS b"])
        said = "done; its record frees slot 1, and the session was kept"
        self.assertEqual(queue.event("done", "a", self.ENDED, record=self.record(queue)), said)
        self.assertEqual((queue.job("a")["state"], queue.job("a")["slot"], queue.job("a")["history"][-1]), ("done", None, f"{self.ENDED} {said}"))
        self.assertEqual(short(queue.plan(self.ENDED, record=True)), ["START 1 b"])

    def test_a_record_that_is_not_this_jobs_this_try_is_refused(self) -> None:
        queue = self.running()
        fits = self.record(queue)
        for name, value in (("job", "b"), ("job", None), ("try", 2), ("try", 0), ("try", True), ("try", 1.0), ("try", "1"), ("commit", "3" * 40), ("rom_sha1", "4" * 40),
                            ("command", fits["command"] + ["--more"]), ("command", " ".join(fits["command"])), ("command", None)):
            for what, session_ended in (("done", False), ("done", True), ("failed", False)):
                with self.subTest(name=name, value=value, what=what, session_ended=session_ended):
                    self.refused(queue, what, f"a: the record does not count: its {name} is not that of the queue's entry", {**fits, name: value}, session_ended=session_ended)
        for name in ("job", "try", "commit", "rom_sha1", "command"):
            with self.subTest(left_out=name):
                self.refused(queue, "done", f"its {name} is not", {key: value for key, value in fits.items() if key != name})

    def test_a_record_without_an_end_is_refused(self) -> None:
        queue = self.running()
        fits = self.record(queue)
        self.refused(queue, "done", "it has no end", {key: value for key, value in fits.items() if key != "ended"})
        for ended in (None, "", "soon", 7, ["x"], "9999-12-31T23:59:59-14:00"):
            for what in ("done", "failed"):
                with self.subTest(ended=ended, what=what):
                    self.refused(queue, what, "a: the record does not count: it has no end", {**fits, "ended": ended})

    def test_the_records_state_is_the_events(self) -> None:
        queue = self.running()
        fits = self.record(queue)
        for changed in ({"state": "failed"}, {"state": None}, {"exit_code": 1}, {"exit_code": False}, {"exit_code": "0"}, {"exit_code": None}):
            with self.subTest(done=changed):
                self.refused(queue, "done", "its state is not done with exit code 0", {**fits, **changed})
        for state in ("done", "running", None, ["failed"]):
            with self.subTest(failed=state):
                self.refused(queue, "failed", "its state is not one of failed, lock-timeout, timed-out", {**fits, "state": state})

    def test_failed_puts_the_job_back_and_then_stops_it(self) -> None:
        for code, state in ((1, "failed"), (locks.LOCK_TIMEOUT, "lock-timeout"), (locks.TIMED_OUT, "timed-out")):
            with self.subTest(state=state):
                queue = self.running()
                first = self.record(queue, code=code)
                self.assertEqual(first["state"], state)
                self.assertEqual(queue.event("failed", "a", self.ENDED, reason=state, record=first),
                                 f"failed ({state}), try 1: back in the queue; its record frees slot 1, and the session was kept")
                self.assertEqual((queue.busy_slots(), short(queue.plan(self.ENDED, record=True))), ({}, ["START 1 a"]))
                self.refused(queue, "failed", "its try is not that of the queue's entry \\(try 2\\)", first)  # the try before frees nothing
                self.assertIn("stopped, a ticket is asked for; its record frees slot 1", queue.event("failed", "a", self.ENDED, record=self.record(queue, code=code)))
                self.assertEqual((queue.job("a")["state"], queue.job("a")["tries"], queue.busy_slots()), ("stopped", 2, {}))

    def test_a_lost_slot_still_needs_its_session_ended(self) -> None:
        queue = self.running()
        fits = self.record(queue)
        for record in (None, fits):
            with self.subTest(record=record is not None):
                self.refused(queue, "slot-lost", "a: end the session of slot 1 first", record)
        self.refused(queue, "slot-lost", "a: a record goes with done or failed, not with slot-lost", fits, session_ended=True)
        self.refused(queue, "done", "a: end the session of slot 1 first", None)

    def test_a_record_made_on_another_slot_is_refused(self) -> None:
        queue = self.running()
        fits = self.record(queue)
        self.assertEqual(fits["slot"], 1)
        others = (run_job_record(queue.job("a"), 2, self.ENDED), *({**fits, "slot": slot} for slot in (2, 0, "here", "1", 1.0, True, None)),
                  {key: value for key, value in fits.items() if key != "slot"})
        for record in others:
            for what, session_ended in (("done", False), ("done", True), ("failed", False), ("failed", True)):
                with self.subTest(slot=record.get("slot", "left out"), what=what, session_ended=session_ended):
                    record = {**record, "state": "done" if what == "done" else "failed", "exit_code": int(what != "done")}
                    self.refused(queue, what, r"a: the record does not count: its slot is not that of the queue's entry \(slot 1\)$", record, session_ended=session_ended)
        self.assertEqual(queue.event("done", "a", self.ENDED, record=fits), "done; its record frees slot 1, and the session was kept")

    def test_a_job_of_this_machine_takes_only_a_record_made_here(self) -> None:
        queue = queue_of(approved(), job("a", "unit-tests", "here", yes=False))
        queue.event("started", "a", NOW)
        made = run_job_record(queue.job("a"), None, self.ENDED)
        before = copy.deepcopy(queue.data)
        with self.assertRaisesRegex(scheduler.No, r"its slot is not that of the queue's entry \(slot here\)$"):
            queue.event("done", "a", self.ENDED, record={**made, "slot": 1})
        self.assertEqual(queue.data, before)
        self.assertEqual(queue.event("done", "a", self.ENDED, record=made), "done")

    def test_the_refusal_without_a_record_names_both_ways(self) -> None:
        queue = self.running()
        both = ("a: end the session of slot 1 first, then say --session-ended (a failed push looks the same as a dead machine), or give the job's own record, "
                "as run_job.py wrote it, with --record FILE: the session is then kept")
        lost = ("a: end the session of slot 1 first (a slot is free only when its session has been ended; a failed push looks the same as a dead machine), "
                "then say --session-ended")  # a lost slot has no record, so it has one way
        for what, said in (("done", both), ("failed", both), ("slot-lost", lost)):
            with self.subTest(what=what), self.assertRaises(scheduler.No) as refused:
                queue.event(what, "a", self.ENDED)
            self.assertEqual(str(refused.exception), said)
        self.assertEqual(queue.busy_slots(), {1: "a"})

    def test_the_stop_order_names_both_ways_for_a_slot_and_neither_for_this_machine(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"), job("here", "unit-tests", "here", yes=False))
        queue.plan(NOW, record=True)
        for name in ("a", "here"):
            queue.event("started", name, NOW)
        stop = {line.split()[1]: line for line in queue.plan("2027-01-06T10:00:00Z") if line.startswith("STOP:")}
        self.assertTrue(stop["a"].endswith("stop it, then `event failed --job a --reason timed-out` with --session-ended once its session is ended, or with "
                                           "--record FILE, the job's own record, if its machine pushed one: the session is then kept."), stop["a"])
        self.assertTrue(stop["here"].endswith("stop it, then `event failed --job here --reason timed-out`."), stop["here"])

    def test_the_command_line_reads_the_record_from_its_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            own_locks(self, root)
            queue, made = root / "queue.json", self.running()
            queue.write_text(json.dumps(made.data))
            before, fits = queue.read_bytes(), self.record(made)
            tool = lambda name: subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(queue), "event", "done", "--job", "a",  # noqa: E731
                                                "--at", self.ENDED, "--record", str(root / name)], capture_output=True, text=True)
            for name, text, why in (("none.json", None, "the record none.json cannot be read as JSON"), ("cut.json", '{"job": "a"', "the record cut.json cannot be read as JSON"),
                                    ("bytes.json", b"\xff\xfe\x00", "the record bytes.json cannot be read as JSON"), ("deep.json", "[" * 100000, "the record deep.json cannot be read as JSON"),
                                    ("null.json", "null", "the record null.json is not a JSON object"), ("list.json", "[]", "the record list.json is not a JSON object"),
                                    ("other.json", json.dumps({**fits, "job": "b"}), "a: the record does not count: its job is not that of the queue's entry")):
                if text is not None:
                    (root / name).write_bytes(text if isinstance(text, bytes) else text.encode())
                with self.subTest(name=name):
                    done = tool(name)
                    self.assertEqual((done.returncode, done.stdout, done.stderr), (1, "", f"refused: {why}\n"))
                    self.assertEqual(queue.read_bytes(), before)
            (root / "fits.json").write_text(json.dumps(fits))
            done = tool("fits.json")
            self.assertEqual((done.returncode, done.stdout), (0, "a: done; its record frees slot 1, and the session was kept\n"), done.stderr)
            self.assertIsNone(json.loads(queue.read_text())["jobs"][0]["slot"])


class Withdrawn(unittest.TestCase):
    """`event withdrawn`: the entry stays, with who and why, and is never planned again."""
    LATER = "2027-01-05T10:30:00Z"

    def refused(self, queue: scheduler.Queue, name: str, why: str, reason: str = "replaced", **more) -> None:
        before = copy.deepcopy(queue.data)
        with self.assertRaisesRegex(scheduler.No, why):
            queue.event("withdrawn", name, self.LATER, reason=reason, **more)
        self.assertEqual(queue.data, before)

    def gone(self, queue: scheduler.Queue, name: str, said: str, **more) -> None:
        self.assertEqual(queue.event("withdrawn", name, self.LATER, reason="replaced", **more), said)
        entry = queue.job(name)
        self.assertEqual((entry["state"], entry["slot"], entry["reason"], entry["history"][-1]), ("withdrawn", None, "replaced", f"{self.LATER} {said}"))
        for what in ("started", "heartbeat", "done", "failed", "slot-lost"):
            with self.subTest(after=what), self.assertRaisesRegex(scheduler.No, f"{name} is withdrawn: nothing more is recorded on it"):
                queue.event(what, name, self.LATER, session_ended=True)
        self.refused(queue, name, f"{name} is withdrawn: there is nothing to withdraw")

    def test_a_job_that_waits_on_a_slot_or_here(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"), job("here", "unit-tests", "here", yes=False), job("held", "fleet-share", yes=False), job("b", "story-check"))
        for name in ("a", "here", "held"):
            with self.subTest(name=name):
                self.gone(queue, name, "withdrawn by the orchestrator (replaced)")
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 b"])  # not planned, not run here, not held
        self.assertEqual([queue.job(name)["state"] for name in ("a", "here", "held")], ["withdrawn"] * 3)

    def test_an_assigned_pool_job_frees_its_slot_only_when_its_session_was_ended(self) -> None:
        queue = queue_of(approved(slots=1, test_slots=0), job("a", "story-check"), job("b", "story-check"))
        queue.plan(NOW, record=True)
        self.refused(queue, "a", r"a: end the session of slot 1 first \(a slot is free only when its session has been ended\), then say --session-ended")
        self.assertEqual((queue.busy_slots(), short(queue.plan(NOW))), ({1: "a"}, ["WAITS b"]))
        self.gone(queue, "a", "withdrawn by the orchestrator (replaced); it had slot 1, and its session was ended", session_ended=True)
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 b"])

    def test_a_job_that_failed_or_is_stopped(self) -> None:
        queue = queue_of(approved(idle_simulator_allowed=True), job("back", "story-check"), job("stopped", "idle-sim"))
        queue.plan(NOW, record=True)
        for name in ("back", "stopped"):
            queue.event("failed", name, NOW, reason="exit code 1", session_ended=True)
        self.assertEqual((queue.job("back")["state"], queue.job("stopped")["state"]), ("waiting", "stopped"))
        for name in ("back", "stopped"):
            with self.subTest(name=name):
                self.gone(queue, name, "withdrawn by the orchestrator (replaced)")
                self.assertEqual(queue.job(name)["tries"], 1)
        self.assertEqual(queue.plan(NOW, record=True), [])  # and no ticket is asked for a job that is not wanted

    def test_not_a_running_or_a_done_job_and_not_without_a_reason(self) -> None:
        queue = queue_of(approved(), job("pool", "story-check"), job("here", "unit-tests", "here", yes=False), job("waits", "story-check"))
        for reason in ("", "   "):
            self.refused(queue, "waits", "waits: say why with --reason", reason=reason)
        self.refused(queue, "waits", "waits: a record goes with done or failed, not with withdrawn", record={"job": "waits"})
        self.refused(queue, "nobody", "the queue has no job nobody")
        queue.plan(NOW, record=True)
        queue.event("started", "pool", NOW)
        queue.event("started", "here", NOW)
        for name in ("pool", "here"):
            for session_ended in (False, True):
                with self.subTest(running=name, session_ended=session_ended):
                    self.refused(queue, name, f"{name} is running and is not withdrawn: a running job ends as `failed` or `slot-lost`$", session_ended=session_ended)
        queue.job("pool")["command"] = ["rm"]  # running and not whole: still not withdrawn
        self.refused(queue, "pool", r"pool is running and is not withdrawn.*its entry is not whole either .*put it right by hand first", session_ended=True)
        queue.event("done", "here", NOW)
        self.refused(queue, "here", "here is done: there is nothing to withdraw", session_ended=True)

    def test_an_entry_that_is_not_whole_blocks_nothing_once_withdrawn(self) -> None:
        def day(settings: dict | None = None, **fields) -> scheduler.Queue:
            queue = queue_of(approved(), job("old", "story-check"))
            queue.plan(NOW, record=True)  # assigned to slot 1
            queue.add([job("next", "smoke"), job("here", "unit-tests", "here", yes=False)], NOW)
            queue.job("old").update(fields)
            return scheduler.Queue(queue.data, settings or queue.settings)

        narrowed = approved()
        narrowed["job_kinds"]["story-check"]["commands"] = [{"start": ["uv", "run", "tests/play/other.py"], "rest": ""}]
        dropped = approved()
        del dropped["job_kinds"]["story-check"]  # and a kind that the spending approval still names
        dropped["spending"]["covers"] = {**SPENDING["covers"], "kinds": [name for name in REAL["job_kinds"] if name != "story-check"]}
        for label, queue in (("a narrowed command", day(narrowed)), ("a kind that is gone", day(dropped)), ("a damaged commit", day(commit="HEAD")),
                             ("an unreadable state", day(state="Running")), ("a damaged slot", day(slot="1")), ("no slot", day(slot=None)),
                             ("a damaged place", day(where="Pool")), ("no place", day(where=None))):
            with self.subTest(label):
                self.assertEqual(short(queue.plan(NOW)), ["INVALID old", "WAITS here", "WAITS next"])
                self.refused(queue, "old", "old: end .* first .*--session-ended")  # its session may be alive
                queue.event("withdrawn", "old", self.LATER, reason="replaced", session_ended=True)
                self.assertEqual(short(queue.plan(self.LATER, record=True)), ["RUN HERE here", "START 1 next"])
                self.assertFalse(any("INVALID" in line for line in queue.status()))

    def test_two_entries_of_one_slot_and_of_one_id(self) -> None:
        queue = queue_of(approved(), job("first", "story-check"), job("second", "story-check"), job("third", "story-check"))
        queue.plan(NOW, record=True)
        queue.job("second")["slot"] = 1
        queue.event("withdrawn", "second", self.LATER, reason="replaced", session_ended=True)
        self.assertEqual((queue.busy_slots(), queue.plan(NOW)), ({1: "first", 3: "third"}, []))  # first is whole again and keeps slot 1
        queue.data["jobs"].append(copy.deepcopy(queue.job("third")))
        self.refused(queue, "third", "third: the queue has more than one entry with its id", session_ended=True)
        queue.data["jobs"][-1].update(id="second", state="waiting", slot=None)  # a withdrawn job's id, written in again by hand
        self.assertEqual(short(queue.plan(NOW))[0], "INVALID second")

    def test_no_try_of_a_withdrawn_job_is_used_again(self) -> None:
        """From the review of TLS-113: a try must not come back, or a record of it could count again."""
        queue = queue_of(approved(slots=2, test_slots=0), job("a", "story-check"))
        queue.plan(NOW, record=True)
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(run_job, "REPO", Path(folder)), mock.patch.object(run_job.locks, "run", return_value=0):
            record = run_job.run(queue.job("a"), 1, clock=lambda: self.LATER)  # try 1, on slot 1
        queue.event("withdrawn", "a", self.LATER, reason="replaced", session_ended=True)
        for more in ({}, {"repeat_on_purpose": True}):
            with self.subTest(again=more), self.assertRaisesRegex(scheduler.No, "the queue already has a job a"):
                queue.add([job("a", "story-check", **more)], self.LATER)
        self.assertEqual(queue.plan(self.LATER, record=True), [])
        for what in ("done", "failed"):
            with self.subTest(what=what), self.assertRaisesRegex(scheduler.No, "a is withdrawn"):
                queue.event(what, "a", self.LATER, record=record)
        queue.add([job("b", "story-check")], self.LATER)
        self.assertEqual(short(queue.plan(self.LATER, record=True)), ["START 1 b"])  # the slot it had goes to another job
        queue.event("started", "b", self.LATER)
        with self.assertRaisesRegex(scheduler.No, "b: the record does not count: its job is not"):
            queue.event("done", "b", self.LATER, record=record)
        self.assertEqual((queue.job("a")["tries"], queue.job("a")["state"]), (0, "withdrawn"))

    def test_status_shows_withdrawn_jobs_apart(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"), job("b", "smoke"))
        self.assertEqual(queue.status()[-1], "2 jobs: 2 waiting, 0 assigned, 0 running, 0 done, 0 stopped")
        queue.event("withdrawn", "a", self.LATER, reason="replaced")
        self.assertEqual(queue.status(), ["b: waiting, smoke, pool, try 0", "withdrawn, never planned again:", "  a: story-check, pool, try 0, replaced",
                                          "2 jobs: 1 waiting, 0 assigned, 0 running, 0 done, 0 stopped, 1 withdrawn"])

    def test_the_command_line_and_a_replay_give_the_same_queue(self) -> None:
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(Path(folder) / "locks")}):
            queue, plan, made = Path(folder) / "queue.json", Path(folder) / "plan.json", Path(folder) / "day.json"
            jobs = [job("tests", "unit-tests", "here", yes=False), job("other", "unit-tests", "here", yes=False)]
            plan.write_text(json.dumps({"jobs": jobs}))
            tool = lambda *words: subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(queue), *words], capture_output=True, text=True)  # noqa: E731
            self.assertEqual(tool("add", str(plan), "--now", NOW).returncode, 0)
            no_reason = tool("event", "withdrawn", "--job", "tests", "--at", NOW)
            self.assertEqual((no_reason.returncode, no_reason.stderr), (1, "refused: tests: say why with --reason: the queue's history keeps it\n"))
            done = tool("event", "withdrawn", "--job", "tests", "--reason", "replaced", "--at", self.LATER)
            self.assertEqual((done.returncode, done.stdout), (0, "tests: withdrawn by the orchestrator (replaced)\n"), done.stderr)
            self.assertEqual(tool("plan", "--now", self.LATER).stdout, "RUN HERE: other (unit-tests): `python3 agents/orchestrator/run_job.py other --here`.\n")
            made.write_text(json.dumps({"steps": [{"at": NOW, "add": jobs}, {"at": self.LATER, "event": {"what": "withdrawn", "job": "tests", "reason": "replaced"}},
                                                  {"at": self.LATER, "plan": True}]}))
            replayed = tool("replay", str(made)).stdout.splitlines()
            self.assertIn(f"{self.LATER} tests: withdrawn by the orchestrator (replaced)", replayed)
            self.assertEqual([line[len("end: "):] for line in replayed if line.startswith("end: ")], tool("status").stdout.splitlines())
            again = scheduler.Queue({"jobs": []}, REAL)
            again.add(jobs, NOW)
            again.event("withdrawn", "tests", self.LATER, reason="replaced")
            self.assertEqual(json.loads(queue.read_text())["jobs"], again.data["jobs"])


    @contextlib.contextmanager
    def filed(self, queue: scheduler.Queue):
        """The made-up queue in a file of its own, and the command line on it."""
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(Path(folder) / "locks")}):
            path = Path(folder) / "queue.json"
            path.write_text(json.dumps(queue.data))
            yield path, lambda *words: subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(path), *words], capture_output=True, text=True)

    def refused_in_one_line(self, path: Path, done: subprocess.CompletedProcess, why: str, before: bytes) -> None:
        self.assertEqual((done.returncode, done.stdout), (1, ""), done.stderr)
        self.assertEqual(len(done.stderr.splitlines()), 1, done.stderr)
        self.assertRegex(done.stderr, f"^refused: {why}")
        self.assertEqual(path.read_bytes(), before)

    def test_a_command_that_is_not_a_list_is_the_same_work_as_nothing(self) -> None:
        old = job("old", "story-check")
        same = lambda name, **more: job(name, "story-check", command=list(old["command"]), **more)  # noqa: E731
        for command in (5, " ".join(old["command"]), dict.fromkeys(old["command"], 1), None):
            with self.subTest(command=command):
                queue = queue_of(approved(), old)
                queue.job("old")["command"] = command
                queue.add([same("before")], self.LATER)  # before it is withdrawn
                self.gone(queue, "old", "withdrawn by the orchestrator (replaced)")
                queue.data["jobs"] = [queue.job("old")]
                queue.add([same("after")], self.LATER)
                self.assertEqual([entry["id"] for entry in queue.data["jobs"]], ["old", "after"])
                with self.assertRaisesRegex(scheduler.No, "twice: its command is not a list of plain words"):
                    queue.add([job("twice", "story-check", command=command)], self.LATER)  # a new job given so is still refused
                with self.assertRaisesRegex(scheduler.No, "the job after already has its kind, command, commit and ROM"):
                    queue.add([same("third")], self.LATER)  # and a command that is a list still counts

    def test_a_history_that_is_not_a_list_is_refused_in_one_line(self) -> None:
        for history in ("queued", None, 5, {"at": NOW}):
            with self.subTest(history=history):
                queue = queue_of(approved(), job("a", "story-check"))
                queue.job("a")["history"] = history
                self.refused(queue, "a", "a: its history is not a list")
                with self.filed(queue) as (path, tool):
                    before = path.read_bytes()
                    done = tool("event", "withdrawn", "--job", "a", "--reason", "replaced", "--at", self.LATER)
                    self.refused_in_one_line(path, done, "a: its history is not a list, .* put the queue's file right by hand", before)
        queue = queue_of(approved(), job("a", "story-check"))
        del queue.job("a")["history"]  # none at all is begun
        self.gone(queue, "a", "withdrawn by the orchestrator (replaced)")

    def test_a_reason_is_one_line_and_no_slot_is_named(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"))
        for end in ("\n", "\r", "\r\n", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
            for reason in (f"replaced{end}a: running", f"replaced{end}", f"{end}replaced"):
                with self.subTest(reason=reason):
                    self.refused(queue, "a", "a: the reason holds a line break: give it as one line$", reason=reason)
        for slot in (0, 1):
            with self.subTest(slot=slot):
                self.refused(queue, "a", "a: --slot does not go with withdrawn", slot=slot)
        with self.filed(queue) as (path, tool):
            before = path.read_bytes()
            for more, why in ((["--reason", "replaced\nby b"], "a: the reason holds a line break"), (["--reason", "replaced", "--slot", "1"], "a: --slot does not go with withdrawn"),
                              (["--reason", "   "], "a: say why with --reason")):
                with self.subTest(more=more):
                    self.refused_in_one_line(path, tool("event", "withdrawn", "--job", "a", "--at", self.LATER, *more), why, before)

    def test_an_entry_that_is_not_whole_and_may_run_here_needs_the_word(self) -> None:
        def day(**fields) -> scheduler.Queue:
            queue = queue_of(approved(), job("old", "unit-tests", "here", yes=False), job("next", "unit-tests", "here", yes=False))
            queue.event("started", "old", NOW)
            queue.job("old").update(fields)
            if fields.get("state", "") == "missing":
                del queue.job("old")["state"]
            return queue

        word = ("see that it no longer runs on this machine \\(its entry is not whole, so it may be running here; "
                "the machine's locks still count its programs until they end\\), then say --session-ended$")
        for fields in ({"state": "Running"}, {"state": 5}, {"state": None}, {"state": "missing"}, {"state": "ready"}, {"state": "assigned", "commit": "HEAD"},
                       {"state": "Running", "where": "Here"}, {"state": "Running", "where": None}):
            with self.subTest(fields=fields):
                queue = day(**fields)
                self.assertEqual(short(queue.plan(NOW)), ["INVALID old", "WAITS next"])
                self.refused(queue, "old", "old: .*" + word)
                queue.event("withdrawn", "old", self.LATER, reason="replaced", session_ended=True)
                self.assertEqual(short(queue.plan(self.LATER)), ["RUN HERE next"])
        for fields in ({"state": "waiting", "commit": "HEAD"}, {"state": "stopped", "commit": "HEAD"},  # these do not run
                       {"state": "waiting"}, {"state": "stopped"}, {"state": "assigned"}):                # whole: as before
            with self.subTest(without=fields):
                self.gone(day(**fields), "old", "withdrawn by the orchestrator (replaced)")


class ShapesAndLines(unittest.TestCase):
    """What is refused because of its shape: retired_profiles, a history that nothing can be added to, and a reason of
    two lines."""

    def test_retired_profiles_that_are_not_a_list_of_names_are_a_fault_of_the_settings(self) -> None:
        for shape in ("combined_1", "", {"name": "combined_1"}, None, 5, ["combined_1", 7], [["combined_1"]]):
            settings = approved()
            settings["retired_profiles"] = shape
            with self.subTest(shape=shape):
                self.assertEqual(scheduler.settings_fault(settings), "agents/config/resources.yaml: retired_profiles is not a list of names")
                with self.assertRaisesRegex(scheduler.No, "retired_profiles is not a list of names"):
                    scheduler.Queue({"jobs": []}, settings)
        settings = approved()
        del settings["retired_profiles"]
        self.assertEqual(scheduler.settings_fault(settings), "")

    def test_a_history_that_is_not_a_list_holds_the_job_and_takes_no_event(self) -> None:
        for history in ("queued", None, 5, {"at": NOW}):
            with self.subTest(history=history):
                queue = queue_of(approved(), job("a", "sim-share"), job("here", "unit-tests", "here"))
                for name in ("a", "here"):
                    queue.job(name)["history"] = history
                before = copy.deepcopy(queue.data)
                said = "its history is not a list, so what happens to it cannot be written into it"
                self.assertEqual(sorted(queue.plan(NOW, record=True)), [f"HELD: a (sim-share): {said}.", f"HELD: here (unit-tests): {said}."])
                for what, name in (("started", "here"), ("done", "a"), ("failed", "a"), ("slot-lost", "a")):
                    with self.assertRaisesRegex(scheduler.No, f"^{name}: {said}: put the queue's file right by hand$"):
                        queue.event(what, name, NOW, session_ended=True)
                self.assertEqual(queue.data, before)

    def test_the_reason_of_a_failed_or_a_lost_job_is_one_line(self) -> None:
        queue = queue_of(approved(), job("a", "sim-share"))
        queue.plan(NOW, record=True)
        queue.event("started", "a", NOW)
        before = copy.deepcopy(queue.data)
        for what in ("failed", "slot-lost"):
            for reason in ("timed-out\na: done", "timed-out\r", "timed\u2028out"):
                with self.subTest(what=what, reason=reason):
                    with self.assertRaisesRegex(scheduler.No, "^a: the reason holds a line break: give it as one line$"):
                        queue.event(what, "a", NOW, reason=reason, session_ended=True)
                    self.assertEqual(queue.data, before)
        self.assertIn("stopped, a ticket is asked for", queue.event("failed", "a", NOW, reason="timed-out", session_ended=True))

    def test_a_running_job_whose_history_is_not_a_list_takes_no_heartbeat(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"))
        queue.plan(NOW, record=True)
        queue.event("started", "a", NOW)
        queue.job("a")["history"] = "queued"
        before = copy.deepcopy(queue.data)
        with self.assertRaisesRegex(scheduler.No, "^a: its history is not a list, .*: put the queue's file right by hand$"):
            queue.event("heartbeat", "a", "2027-01-05T10:15:00Z")
        self.assertEqual(queue.data, before)

    def test_a_reason_with_a_character_that_does_not_print_is_refused(self) -> None:
        said = "^a: the reason holds a character that does not print, such as a tab or a terminal's escape: give it as plain text$"
        for what in ("failed", "slot-lost", "withdrawn"):
            queue = queue_of(approved(), job("a", "story-check"))
            queue.plan(NOW, record=True)
            before = copy.deepcopy(queue.data)
            for reason in ("timed\x1b[2Jout", "\x1b]0;a title\x07", "timed\tout", "bell\x07", "back\x08", "nul\x00", "csi\x9b2J", "turned\u202eround", "half\udcff"):
                with self.subTest(what=what, reason=reason):
                    with self.assertRaisesRegex(scheduler.No, said):
                        queue.event(what, "a", NOW, reason=reason, session_ended=True)
                    self.assertEqual(queue.data, before)
            queue.event(what, "a", NOW, reason="the owner's words: \u00ab stop \u00bb, 10 \u00b0C", session_ended=True)  # any text that prints
            self.assertEqual(queue.job("a")["reason"], "the owner's words: \u00ab stop \u00bb, 10 \u00b0C")

    def test_a_reason_written_in_by_hand_is_printed_as_one_line_of_text(self) -> None:
        queue = queue_of(approved(), job("waits", "story-check"), job("stopped", "story-check"), job("gone", "story-check"))
        for name, state in (("waits", "waiting"), ("stopped", "stopped"), ("gone", "withdrawn")):
            queue.job(name).update(state=state, reason="x\x1b[2J\nwaits: done")
        written = "x\\x1b[2J\\nwaits: done"
        status = queue.status()
        self.assertEqual([line for line in status if written in line],
                         [f"waits: waiting, story-check, pool, try 0, {written}", f"stopped: stopped, story-check, pool, try 0, {written}",
                          f"  gone: story-check, pool, try 0, {written}"])
        ticket = [line for line in queue.plan(NOW) if line.startswith("TICKET")]
        self.assertEqual(len(ticket), 1)
        self.assertIn(f"({written}) and is stopped", ticket[0])
        self.assertTrue(all(line.isprintable() for line in status + ticket), status + ticket)

    def test_a_kind_with_a_key_or_a_word_that_no_script_knows_is_a_fault_of_the_settings(self) -> None:
        where = "agents/config/resources.yaml: the kind smoke has"
        for change, why in (({"Reads": "everything"}, "a key that no script reads: 'Reads'"), ({"commits": "any"}, "a key that no script reads: 'commits'"),
                            ({"commit": "Any"}, "`commit` 'Any', and the scripts know only `any` and `on dev`"),
                            ({"commit": None}, "`commit` None, and the scripts know only `any` and `on dev`"),
                            ({"reads": "sources"}, "`reads` 'sources', and the scripts know only `everything`"),
                            ({"reads": ["everything"]}, "`reads` ['everything'], and the scripts know only `everything`")):
            settings = approved()
            settings["job_kinds"]["smoke"].update(change)
            with self.subTest(change=change):
                self.assertEqual(scheduler.settings_fault(settings), f"{where} {why}")
                scheduler.Queue({"jobs": []}, settings)  # run_job.py's queue: a machine goes by what it reads itself
                with tempfile.TemporaryDirectory() as folder, mock.patch.object(scheduler.conf, "load", return_value=settings), \
                        mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(Path(folder) / "locks")}):
                    queue = Path(folder) / "queue.json"
                    for words in (["status"], ["plan", "--dry-run"], ["plan"]):
                        with contextlib.redirect_stderr(io.StringIO()) as said:
                            self.assertEqual(scheduler.main(["--queue", str(queue), *words]), 1)
                        self.assertEqual(said.getvalue(), f"refused: {where} {why}\n")
                    self.assertFalse(queue.exists())
        settings = approved()
        del settings["job_kinds"]["smoke"]["commit"]  # left out: read as `on dev`
        settings["job_kinds"]["smoke"].update(reads="everything", detached=[])
        self.assertEqual(scheduler.settings_fault(settings), "")


class PaidWork(unittest.TestCase):
    """TLS-131, the owner's words of Dec 30: a yes names its end day and the exact job; a failed paid job waits; no
    players job on a cloud machine before one such run was measured."""
    ANOTHER = "the owner's yes was given for another job than this entry now is: withdraw it if it is in the queue, and add " \
              f"{AGAIN} and the owner's new yes; a plan that was never added is made again with a yes that is good"

    def held(self, queue: scheduler.Queue, name: str, why: str, now: str = NOW) -> None:
        """Held with that one line, by the plan and by a start on a slot written in by hand."""
        orders = queue.plan(now)
        self.assertIn(f"HELD {name}", short(orders), orders)
        (order,) = [order for order in orders if order.startswith(f"HELD: {name} (")]
        self.assertIn(why, order)
        self.assertEqual(len(order.splitlines()), 1)
        entry = queue.job(name)
        before = dict(entry)
        entry.update(state="assigned", slot=3) if entry["where"] == "pool" else None
        with self.assertRaisesRegex(scheduler.No, f"{name} may not start: .*{re.escape(why)}"):
            queue.event("started", name, now)
        entry.update(before)

    def test_add_writes_what_the_yes_was_given_for(self) -> None:
        given = dict(YES, until="2027-01-08")
        queue = queue_of(approved(), job("sim", "sim-share", owner_yes=given), job("story", "story-check", round="r6"), job("free", "unit-tests", "here", yes=False))
        for name in ("sim", "story"):
            entry = queue.job(name)
            named = {key: entry.get(key) for key in ("kind", "where", "command", "commit", "rom_sha1", "round", "builds_on")}
            named["until"] = entry["owner_yes"].get("until")
            text = json.dumps(named, sort_keys=True, separators=(",", ":"))
            self.assertEqual(entry["owner_yes"]["digest"], hashlib.sha256(text.encode()).hexdigest(), name)
        self.assertEqual(given, dict(YES, until="2027-01-08"))  # the caller's yes stays its own
        self.assertNotIn("owner_yes", queue.job("free"))
        queue.data["jobs"][0] = dict(reversed(list(queue.job("sim").items())))  # the order of an entry's keys says nothing
        self.assertEqual(short(queue.plan(NOW)), ["START 1 story", "RUN HERE free", "START 3 sim"])

    def test_the_audits_probe_and_every_other_change_under_an_old_yes(self) -> None:
        sim, story = job("a", "sim-share"), job("a", "story-check")
        built = {**job("a", "sim-share", command=[*COMMANDS["sim-share"], *results("a"), "--seed", "1"]), "builds_on": [["agents/results/rounds/r6/jobs/first/sim.csv", "a" * 40]]}
        for label, made, change in (("command and commit", sim, {"command": [*sim["command"], "--types", "FIRE"], "commit": "3" * 40}), ("command", sim, {"command": [*sim["command"], "--healed"]}),
                                    ("commit", sim, {"commit": "3" * 40}), ("ROM", sim, {"rom_sha1": "4" * 40}), ("where", sim, {"where": "here"}),
                                    ("builds_on", built, {"builds_on": [["agents/results/rounds/r6/jobs/first/sim.csv", "b" * 40]]}),
                                    ("kind", story, {"kind": "smoke", "command": COMMANDS["smoke"]}), ("a check's command", story, {"command": [*story["command"], "FIRE"]}),
                                    ("round", story, {"round": "r7"}), ("a check's commit", story, {"commit": "3" * 40})):
            with self.subTest(label):
                queue = queue_of(approved(), made)
                queue.job("a").update(change)
                self.held(queue, "a", self.ANOTHER)

    def test_a_digest_is_not_believed_when_it_is_added(self) -> None:
        other = queue_of(approved(), job("other", "sim-share")).job("other")["owner_yes"]["digest"]
        for digest in ("0" * 64, other, None, 5):
            with self.subTest(digest=digest), self.assertRaisesRegex(scheduler.No, "a: its owner_yes holds a digest that is not this job's"):
                queue_of(approved(), job("a", "sim-share", owner_yes=dict(YES, until="2027-01-08", digest=digest)))
        mine = queue_of(approved(), job("a", "sim-share")).job("a")["owner_yes"]
        self.assertEqual(queue_of(approved(), job("a", "sim-share", owner_yes=mine)).job("a")["owner_yes"], mine)

    def test_a_yes_that_names_no_job(self) -> None:
        for kind in ("sim-share", "idle-sim", "targeted-play", "fleet-share", "research"):
            for where in ("pool", "here"):
                with self.subTest(kind=kind, where=where):
                    queue = queue_of(approved(idle_simulator_allowed=True), job("a", kind, where))
                    queue.job("a")["owner_yes"].pop("digest", None)
                    self.held(queue, "a", "its yes names no job (it has no digest)")
        for kind in ("story-check", "gate-part", "build", "script-check", "fleet-check", "picture-sheets"):  # a script-only check: as before
            with self.subTest(kind=kind):
                queue = queue_of(approved(), job("a", kind))
                queue.job("a")["owner_yes"].pop("digest", None)
                self.assertEqual(short(queue.plan(NOW, record=True))[0].split()[0], "START")
                self.assertTrue(queue.event("started", "a", NOW).startswith("started"))

    def test_the_last_day_of_a_yes_is_asked_of_a_paid_job(self) -> None:
        for kind in ("sim-share", "fleet-share"):
            for until, why in ((None, "has no `until`, the last day it is good for"), ("2027-01-04", "is before the day of the yes"),
                               ("2027-01-13", "runs 8 days, until 2027-01-13, and a yes is good for 7 at most"), ("2027-02-30", "is not a day like"),
                               ("2027-01-08T00:00:00Z", "is not a day like"), (["2027-01-08"], "is not a day like"), (20270108, "is not a day like")):
                yes = dict(YES) if until is None else dict(YES, until=until)
                made = job("a", kind)
                made["owner_yes"] = yes
                with self.subTest(kind=kind, until=until):
                    with self.assertRaisesRegex(scheduler.No, why):
                        queue_of(approved(), made)
                    queue = queue_of(approved(), job("a", kind))  # and the same written in by hand
                    queue.job("a")["owner_yes"] = {**yes, "digest": scheduler.digest_of({**queue.job("a"), "owner_yes": yes})}
                    self.held(queue, "a", why)
            for until in ("2027-01-05", "2027-01-12"):  # the yes's own day, and as far as a yes goes
                with self.subTest(kind=kind, until=until):
                    self.assertEqual(short(queue_of(approved(), job("a", kind, owner_yes=dict(YES, until=until))).plan(NOW))[0].split()[0], "START")

    def test_the_yes_ends_after_its_last_day(self) -> None:
        for kind in ("sim-share", "fleet-share", "story-check"):
            with self.subTest(kind=kind):
                queue = queue_of(approved(), job("a", kind, owner_yes=dict(YES, until="2027-01-08")))
                for now in ("2027-01-08T23:59:59Z", "2027-01-09T00:59:59+01:00"):
                    self.assertEqual(short(queue.plan(now))[0].split()[0], "START", now)
                for now in ("2027-01-09T00:00:00Z", "2027-01-08T23:00:00-05:00", "2027-01-20T10:00:00Z"):
                    self.held(queue, "a", "the owner's yes for it was good until 2027-01-08 (UTC), and that day is over", now)
                queue.job("a")["owner_yes"]["until"] = "2027-01-11"  # moved later by hand
                self.held(queue, "a", self.ANOTHER, "2027-01-09T00:00:00Z")

    def test_a_check_needs_no_last_day_and_one_it_has_is_checked(self) -> None:
        queue = queue_of(approved(), job("a", "story-check"))
        self.assertNotIn("until", queue.job("a")["owner_yes"])
        self.assertEqual(short(queue.plan("2028-01-05T10:00:00Z")), ["HELD a"])  # the made-up spending approval has ended
        self.assertEqual(short(queue.plan("2027-01-31T10:00:00Z")), ["START 1 a"])  # the yes has not
        for until, why in (("2027-01-04", "is before the day of the yes"), ("2027-01-13", "a yes is good for 7 at most"), ("soon", "is not a day like")):
            with self.subTest(until=until), self.assertRaisesRegex(scheduler.No, why):
                queue_of(approved(), job("a", "story-check", owner_yes=dict(YES, until=until)))

    def test_a_failed_simulator_job_is_stopped(self) -> None:
        for what, reason in (("failed", "exit code 1"), ("failed", "timed-out"), ("slot-lost", "")):
            with self.subTest(what=what, reason=reason):
                queue = queue_of(approved(), job("a", "sim-share"))
                queue.plan(NOW, record=True)
                queue.event("started", "a", NOW)
                self.assertIn("try 1: stopped, a ticket is asked for", queue.event(what, "a", NOW, reason=reason, session_ended=True))
                self.assertEqual(short(queue.plan(NOW, record=True)), ["TICKET a"])
                self.assertEqual((queue.plan(NOW, record=True), queue.job("a")["state"], queue.busy_slots()), ([], "stopped", {}))

    def test_settings_that_give_a_paid_kind_a_retry_are_refused(self) -> None:
        def with_retries(name: str, value, **kind) -> dict:
            settings = approved()
            settings["job_kinds"][name] = {**settings["job_kinds"].get(name, settings["job_kinds"]["story-check"]), "retries": value, **kind}
            return settings

        refused = [(name, with_retries(name, value)) for name in OWN_YES for value in (1, False, None, "0")]
        refused += [("thinking-more", with_retries("thinking-more", 1, needs_model=True)),
                    ("sim-renamed", with_retries("sim-renamed", 1, **{key: REAL["job_kinds"]["sim-share"][key] for key in ("groups", "commands")})),
                    ("sim-beside", with_retries("sim-beside", 1, groups=["story", "sim"], commands=REAL["job_kinds"]["sim-share"]["commands"])),
                    ("sim-spelt", with_retries("sim-spelt", 1, groups=["story", "sim"], commands=[{"start": ["uv", "run", "./agents/sim/sim.py"], "rest": ""}]))]
        for name, settings in refused:
            with self.subTest(kind=name, retries=settings["job_kinds"][name]["retries"]):
                why = scheduler.settings_fault(settings)
                self.assertIn(f"the kind {name} has retries", why)
                self.assertIn("a failed job of a kind that needs the owner's own yes waits for the owner", why)
                self.assertEqual(len(why.splitlines()), 1)
                with self.assertRaisesRegex(scheduler.No, "a failed job of a kind that needs the owner's own yes waits for the owner"):
                    scheduler.Queue({"jobs": []}, settings)
        self.assertEqual(scheduler.settings_fault(REAL), "")
        for name in ("unit-tests", "story-check", "play-checks", "smoke", "fleet-check", "picture-sheets", "build", "script-check"):
            with self.subTest(check=name):  # the script-only checks keep their second try (the owner, Dec 30, 19:31 UTC)
                self.assertEqual((REAL["job_kinds"][name]["retries"], scheduler.settings_fault(with_retries(name, 1))), (1, ""))

    def test_no_players_job_on_a_pool_machine_before_one_was_measured(self) -> None:
        why = "(pool.players_run_measured in agents/config/resources.yaml is not true)"
        self.assertIs(REAL["pool"]["players_run_measured"], False)
        for kind in job_auth.PLAY_KINDS:
            for value in (False, "true", 1, None, "missing"):
                settings = approved(players_run_measured=value)
                if value == "missing":
                    del settings["pool"]["players_run_measured"]
                    settings["players_run_measured"] = True  # anywhere else it says nothing
                with self.subTest(kind=kind, value=value):
                    queue = queue_of(settings, job("a", kind))
                    self.held(queue, "a", why)
                    self.assertEqual(queue.busy_slots(), {})
                    self.assertEqual(short(queue_of(settings, job("a", kind, "here")).plan(NOW)), ["RUN HERE a"])
            with self.subTest(kind=kind, value=True):
                self.assertEqual(short(queue_of(approved(players_run_measured=True), job("a", kind)).plan(NOW)), ["START 1 a"])
        self.assertEqual(short(queue_of(approved(players_run_measured=False), job("a", "research")).plan(NOW)), ["START 1 a"])  # it starts no players


class GatePart(unittest.TestCase):
    def test_its_start_names_the_check_machines_brief_and_every_other_kind_the_workers(self) -> None:
        queue = queue_of(approved(), job("part", "gate-part", pin_slot=1), job("story", "story-check", pin_slot=2))
        line = "START: slot {0} takes {1} ({2}) at commit 1111111111: a session with the brief agents/orchestrator/{3} and the line `python3 agents/orchestrator/run_job.py {1} --slot {0}`."
        self.assertEqual(queue.plan(NOW), [line.format(1, "part", "gate-part", "CHECKER.md"), line.format(2, "story", "story-check", "WORKER.md")])

    def test_a_failed_part_is_stopped_and_gets_no_slot_again(self) -> None:
        """A second try could not count: the merge commit that is checked does not hold the event that would allow it."""
        queue = queue_of(approved(), job("part", "gate-part"))
        self.assertEqual(short(queue.plan(NOW, record=True)), ["START 1 part"])
        queue.event("started", "part", NOW)
        self.assertEqual(queue.event("failed", "part", "2027-01-05T10:20:00Z", reason="failed", session_ended=True), "failed (failed), try 1: stopped, a ticket is asked for")
        self.assertEqual(short(queue.plan("2027-01-05T10:21:00Z", record=True)), ["TICKET part"])
        self.assertEqual((queue.job("part")["state"], queue.job("part")["slot"]), ("stopped", None))
        self.assertEqual(queue.plan("2027-01-05T10:22:00Z", record=True), [])


@unittest.skipUnless(shutil.which("git"), "needs git")
class OnlyWhatDevHolds(unittest.TestCase):
    """A slot only for a commit that `dev` holds: scheduler.py's command line in a made-up repository with no remote,
    where refs/remotes/origin/dev is written by hand."""
    DEV = "refs/remotes/origin/dev"

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.work, self.queue = self.root / "work", self.root / "queue.json"
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "MONOTYPE_LOCKS": str(self.root / "locks"), "GIT_CONFIG_GLOBAL": "/dev/null",
                    "GIT_CONFIG_SYSTEM": "/dev/null"}
        subprocess.run(["git", "init", "-q", "-b", "side", str(self.work)], check=True, env=self.env)
        (self.work / "agents/orchestrator").mkdir(parents=True)
        (self.work / "agents/config").mkdir()
        for name in ("scheduler.py", "locks.py", "conf.py", "job_auth.py"):
            shutil.copy(HERE.parent / name, self.work / "agents/orchestrator" / name)
        approval = ('spending:\n  approved: true\n  approved_on: "2027-01-05"\n  owner_words: "made up"\n  allowance_checked: "made up"\n  marks: [1000000]\n'
                    '  covers:\n    kinds: [gate-part, sim-share, targeted-play, fleet-check]\n    machines: 18\n    until: "2027-02-01T00:00:00Z"\n')
        settings, spending = re.subn(r"(?ms)^spending:\n.*?(?=^machine:)", approval, (REPO / "agents/config/resources.yaml").read_text())
        settings, bare = re.subn(r"(?ms)(^  targeted-play:\n.*?)^    commit: on dev\n", r"\1", settings)  # a kind that names no commit
        settings, measured = re.subn(r"(?m)^(  players_run_measured: )false", r"\1true", settings)  # targeted-play is here as a kind that names no commit
        self.assertEqual((spending, bare, measured), (1, 1, 1))
        (self.work / "agents/config/resources.yaml").write_text(settings)
        self.on = self.save("on dev")
        self.git("update-ref", self.DEV, self.on)
        self.off = self.save("off dev")
        self.git("checkout", "-q", "-b", "check", self.on)
        self.git("merge", "-q", "--no-ff", "-m", "a merge to be checked", "side")
        self.merge = self.git("rev-parse", "HEAD")

    def git(self, *words: str, at: Path | None = None) -> str:
        done = subprocess.run(["git", "-C", str(at or self.work), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, env=self.env)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def save(self, message: str) -> str:
        (self.work / "note").write_text(message)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def tool(self, *words: str, at: Path | None = None, **env: str) -> subprocess.CompletedProcess:
        script = (at or self.work) / "agents/orchestrator/scheduler.py"
        return subprocess.run([sys.executable, str(script), "--queue", str(self.queue), *words], capture_output=True, text=True, env={**self.env, **env}, timeout=60)

    def add(self, *jobs: dict) -> None:
        (self.root / "plan.json").write_text(json.dumps({"jobs": list(jobs)}))
        done = self.tool("add", str(self.root / "plan.json"), "--now", NOW)
        self.assertEqual((done.returncode, done.stderr), (0, ""))

    def plan(self, at: Path | None = None, **env: str) -> list[str]:
        done = self.tool("plan", "--now", NOW, at=at, **env)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return done.stdout.splitlines()

    def given(self, orders: list[str]) -> list[str]:
        return sorted(re.sub(r"^START \d+ ", "START ", order) for order in short(orders) if order != "nothing to do")

    @staticmethod
    def held(name: str, kind: str, why: str) -> str:
        return f"HELD: {name} ({kind}): a {kind} job runs on a slot only on a commit that `dev` holds, and {why}."

    def test_no_start_until_dev_holds_the_commit(self) -> None:
        self.add(job("sim-off", "sim-share", commit=self.off), job("sim-on", "sim-share", commit=self.on), job("part", "gate-part", commit=self.merge),
                 job("bare", "targeted-play", commit=self.off), job("here", "sim-share", "here", commit=self.off))
        self.git("branch", "dev", self.merge)  # a local dev that holds it and was never pushed does not count: no machine sees it
        orders = self.plan()
        self.assertEqual(self.given(orders), ["HELD bare", "HELD sim-off", "RUN HERE here", "START part", "START sim-on"])
        why = f"origin/dev does not hold its commit {self.off[:10]}"
        self.assertIn(self.held("sim-off", "sim-share", why), orders)
        self.assertIn(self.held("bare", "targeted-play", why), orders)
        left = {j["id"]: (j["state"], j["slot"]) for j in json.loads(self.queue.read_text())["jobs"]}
        self.assertEqual((left["sim-off"], left["bare"]), (("waiting", None), ("waiting", None)))
        self.git("update-ref", self.DEV, self.merge)  # dev takes the merge, and with it the commit
        self.assertEqual([order for order in self.given(self.plan()) if order.startswith(("START", "HELD"))], ["START bare", "START sim-off"])

    def test_a_job_that_has_its_slot_already(self) -> None:
        taken = {**as_added(job("taken", "sim-share", commit=self.off)), "state": "assigned", "slot": 3, "tries": 0}
        self.queue.write_text(json.dumps({"jobs": [taken]}))
        refused = self.tool("event", "started", "--job", "taken", "--at", NOW)
        self.assertEqual((refused.returncode, refused.stderr),
                         (1, f"refused: taken may not start: a sim-share job runs on a slot only on a commit that `dev` holds, and origin/dev does not hold its commit {self.off[:10]}\n"))
        self.queue.write_text(json.dumps({"jobs": [{**taken, "state": "running", "started": NOW}]}))
        self.assertEqual(self.plan(), ["nothing to do"])  # it runs: nothing is said or done about its commit
        self.assertEqual(self.tool("status").stdout.splitlines()[0], "taken: running, sim-share, slot 3, try 0")
        self.assertEqual(self.tool("event", "failed", "--job", "taken", "--session-ended", "--at", NOW).returncode, 0)
        self.assertEqual(self.given(self.plan()), ["TICKET taken"])  # the simulator's kind has no second try
        self.queue.write_text(json.dumps({"jobs": [{**job("check", "fleet-check", commit=self.off), "state": "running", "slot": 3, "tries": 0, "started": NOW}]}))
        self.assertEqual(self.tool("event", "failed", "--job", "check", "--session-ended", "--at", NOW).returncode, 0)
        self.assertEqual(self.given(self.plan()), ["HELD check"])  # back in the queue, and judged like a new one

    def test_what_cannot_be_asked_holds_the_job(self) -> None:
        self.add(job("gone", "sim-share", commit="3" * 40))
        self.assertEqual(self.plan(), [self.held("gone", "sim-share", "this repository does not have its commit 3333333333")])
        self.queue.unlink()
        self.add(job("one", "sim-share", commit=self.on), job("part", "gate-part", commit=self.merge, pin_slot=7))
        unasked = self.plan(PATH=str(self.root / "nothing"))  # no git to be found
        self.assertIn(self.held("one", "sim-share", f"git could not be asked about its commit {self.on[:10]}"), unasked)
        self.git("update-ref", "-d", self.DEV)
        self.assertEqual(self.plan(), [self.held("one", "sim-share", f"this checkout has no origin/dev to show that it holds its commit {self.on[:10]} "
                                                                     f"(`git fetch origin +refs/heads/dev:{self.DEV}` brings it)")])

    def test_a_shallow_clone_holds_what_it_cannot_show(self) -> None:
        self.git("checkout", "-q", "-b", "dev", self.on)
        tip = self.save("dev goes on")
        self.git("branch", "old", self.on)
        shallow = self.root / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", "dev", self.work.as_uri(), str(shallow)], check=True, env=self.env)
        self.git("fetch", "-q", "--depth", "1", "origin", "old", at=shallow)  # the commit is here, and the history that joins it to dev is not
        self.add(job("old", "sim-share", commit=self.on), job("tip", "sim-share", commit=tip))
        orders = self.plan(at=shallow)
        self.assertEqual(self.given(orders), ["HELD old", "START tip"])
        self.assertIn(self.held("old", "sim-share", f"this checkout is shallow and does not show that origin/dev holds its commit {self.on[:10]} "
                                                    "(`git fetch --unshallow origin` brings the history)"), orders)


    def test_a_tag_s_id_is_not_a_commit(self) -> None:
        self.git("tag", "-a", "-m", "a made-up tag", "v1", self.on)
        tag = self.git("rev-parse", "v1")
        self.add(job("sim", "sim-share", commit=tag), job("part", "gate-part", commit=tag))  # on `dev` or not, whatever the kind says
        why = f"its commit {tag[:10]} is the id of a tag, not of a commit: a job names the commit itself"
        self.assertEqual(sorted(self.plan()), [f"HELD: part (gate-part): {why}.", f"HELD: sim (sim-share): {why}."])
        self.assertEqual([j["state"] for j in json.loads(self.queue.read_text())["jobs"]], ["waiting", "waiting"])

    def test_a_tag_s_id_is_held_for_this_machine_too(self) -> None:
        self.git("tag", "-a", "-m", "a made-up tag", "v1", self.on)
        tag = self.git("rev-parse", "v1")
        self.add(job("here", "unit-tests", "here", commit=tag))
        why = f"its commit {tag[:10]} is the id of a tag, not of a commit: a job names the commit itself"
        self.assertEqual(self.plan(), [f"HELD: here (unit-tests): {why}."])
        refused = self.tool("event", "started", "--job", "here", "--at", NOW)
        self.assertEqual((refused.returncode, refused.stderr), (1, f"refused: here may not start: {why}\n"))

    def test_no_branch_or_tag_stands_in_for_a_missing_origin_dev(self) -> None:
        self.add(job("sim", "sim-share", commit=self.on))
        self.git("update-ref", "-d", self.DEV)
        why = self.held("sim", "sim-share", f"this checkout has no origin/dev to show that it holds its commit {self.on[:10]} "
                                            f"(`git fetch origin +refs/heads/dev:{self.DEV}` brings it)")
        for stand_in in (f"refs/heads/{self.DEV}", f"refs/tags/{self.DEV}"):
            with self.subTest(stand_in):
                self.git("update-ref", stand_in, self.on)
                self.assertEqual(self.plan(), [why])
                self.git("update-ref", "-d", stand_in)


class CommandLine(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.queue = self.root / "queue.json"
        own_locks(self, self.root)

    def tool(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(self.queue), *words], capture_output=True, text=True)

    def test_add_a_dry_run_a_plan_and_what_happened(self) -> None:
        plan = self.root / "plan.json"
        plan.write_text(json.dumps({"jobs": [job("tests", "unit-tests", "here", yes=False), job("fleet", "fleet-share"), job("sim", "sim-share")]}))
        self.assertEqual(self.tool("add", str(plan), "--now", NOW).stdout, "3 jobs: 3 waiting, 0 assigned, 0 running, 0 done, 0 stopped\n")
        before = self.queue.read_bytes()
        dry = self.tool("plan", "--dry-run", "--now", NOW)
        self.assertIn("HELD: fleet (fleet-share): the spending approval does not cover fleet-share jobs: it covers script-check, build, unit-tests, smoke, play-checks, "
                      "story-check, gate-part (spending.covers.kinds); any other job needs an entry for its round, and this one names no round (spending.rounds).", dry.stdout.splitlines())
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

    def test_a_command_that_writes_waits_for_the_one_that_is_writing_and_not_without_end(self) -> None:
        """The lock of the command line itself: without it two plans would each give out the same slot."""
        self.queue.write_text(json.dumps({"jobs": [{**job("tests", "unit-tests", "here", yes=False), "state": "waiting", "tries": 0, "slot": None}]}))
        before = self.queue.read_text()
        holder = ("import sys, time; sys.path.insert(0, sys.argv[1]); import scheduler; from pathlib import Path\n"
                  "with scheduler.locked(Path(sys.argv[2])):\n    print('held', flush=True)\n    time.sleep(60)\n")
        runner = ("import sys; sys.path.insert(0, sys.argv[1]); import scheduler\nscheduler.LOCK_SECONDS = 0.3\nsys.exit(scheduler.main(sys.argv[2:]))\n")
        run = lambda *words: subprocess.run([sys.executable, "-c", runner, str(HERE.parent), "--queue", str(self.queue), *words], capture_output=True, text=True, timeout=60)  # noqa: E731
        holds = subprocess.Popen([sys.executable, "-c", holder, str(HERE.parent), str(self.queue)], stdout=subprocess.PIPE, text=True)
        self.addCleanup(lambda: (holds.kill(), holds.wait(), holds.stdout.close()))
        self.assertEqual(holds.stdout.readline(), "held\n")
        for words in (("plan", "--now", NOW), ("event", "started", "--job", "tests", "--at", NOW)):
            refused = run(*words)
            self.assertEqual((refused.returncode, refused.stderr.strip()), (1, "refused: another process has been writing the queue for 0 seconds"), words)
            self.assertEqual(self.queue.read_text(), before)
        looked = run("plan", "--dry-run", "--now", NOW)  # reading does not wait
        self.assertEqual((looked.returncode, looked.stdout.splitlines()[0][:15]), (0, "RUN HERE: tests"))
        holds.kill()
        holds.wait()
        self.assertEqual(run("plan", "--now", NOW).returncode, 0)
        self.assertNotEqual(self.queue.read_text(), before)  # written again, by the tool

    def test_the_real_queue_and_the_replay_write_nothing(self) -> None:
        listed = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", "agents/orchestrator/queue.json", "agents/config"], capture_output=True, text=True).stdout
        replayed = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "replay", str(HERE / "lost-slot.json")], capture_output=True, text=True)
        self.assertEqual((replayed.returncode, len(replayed.stdout.splitlines())), (0, 35))
        dry = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "plan", "--dry-run"], capture_output=True, text=True)
        self.assertEqual((dry.returncode, dry.stdout.splitlines()[-1]), (0, "dry run: nothing was recorded, and nothing was started"))
        self.assertEqual(subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", "agents/orchestrator/queue.json", "agents/config"],
                                        capture_output=True, text=True).stdout, listed)


class Authorize(unittest.TestCase):
    """The word that writes a play job for `fleet.sh play JOB=ID`."""
    SETTINGS = ["TYPES=FIRE WATER", "TAG=r6", "MODEL=sonnet", "EFFORT=medium", "LEVELS=average", "STARTERS=0 1 2", "J=3", "HOLD_FIVE=0.9", "HOLD_WEEK=0.8",
                "TRAVEL=mixed", "INTERVIEW=1", "STOP_AT=0", "GAME_KTOKENS=9000"]

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "app").mkdir()
        (self.root / "app/pokeemerald.gba").write_bytes(b"a made-up ROM")
        self.file = self.root / job_auth.FILE
        self.file.parent.mkdir(parents=True)
        self.file.write_text('{"jobs": []}\n')

    def authorize(self, settings: dict, pairs: list[str] | None = None, **changed) -> dict:  # at NOW
        words = {"job_id": "r6-fire-water", "branch": "claude/slot-3", "date": "2027-01-05", "words": "yes, the two types", "expires": "2027-01-08", **changed}
        return scheduler.authorize(pairs=self.SETTINGS if pairs is None else pairs, settings=settings, now=NOW, root=self.root, **words)

    def test_not_without_the_spending_approval(self) -> None:
        with self.assertRaisesRegex(scheduler.No, "no spending approval is recorded"):
            self.authorize(unapproved())
        with self.assertRaisesRegex(scheduler.No, "the spending approval does not cover targeted-play jobs"):
            self.authorize(REAL)
        one = approved()
        one["spending"]["covers"] = {**SPENDING["covers"], "kinds": ["targeted-play"]}  # a play job may be either kind: both are asked
        with self.assertRaisesRegex(scheduler.No, "the spending approval does not cover fleet-share jobs"):
            self.authorize(one)
        self.assertEqual(self.file.read_text(), '{"jobs": []}\n')
        refused = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "authorize", "r6", "--branch", "b", "--date", "2026-12-29", "--words", "yes",
                                  "--expires", "2026-12-30", *self.SETTINGS], capture_output=True, text=True)
        self.assertEqual(refused.returncode, 1)
        self.assertIn("refused: the spending approval does not cover targeted-play jobs", refused.stderr)

    def test_a_round_is_covered_by_its_own_entry_alone(self) -> None:
        both = list(job_auth.PLAY_KINDS)
        no_entry = "no entry covers targeted-play jobs of the round r6"
        for label, settings, round_id, why in (
                ("no round, new form", two_parts(paid_round(kinds=both)), None, "this one names no round"), ("no entry", two_parts(), "r6", no_entry),
                ("another round", two_parts(paid_round(round="r7", kinds=both)), "r6", no_entry), ("an empty name", two_parts(paid_round(kinds=both)), "", "no entry covers"),
                ("one kind", two_parts(paid_round(kinds=["targeted-play"])), "r6", "no entry covers fleet-share jobs of the round r6"),
                ("the other kind", two_parts(paid_round(kinds=["fleet-share"])), "r6", no_entry),
                ("past", two_parts(paid_round(kinds=both, until="2027-01-05T09:59:59Z")), "r6", "covers the round r6 until 2027-01-05T09:59:59Z"),
                ("covered, but not as a round", approved(), "r6", no_entry), ("not whole", two_parts(paid_round(kinds=both, machines=0)), "r6", "no number of machines")):
            with self.subTest(label), self.assertRaisesRegex(scheduler.No, why):
                self.authorize(settings, round_id=round_id)
        self.assertEqual(self.file.read_text(), '{"jobs": []}\n')
        self.assertEqual(self.authorize(two_parts(paid_round(kinds=both)), round_id="r6")["round"], "r6")
        self.assertEqual(json.loads(self.file.read_text())["jobs"][0]["round"], "r6")
        self.assertNotIn("round", self.authorize(approved(), job_id="r5"))
        refused = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "authorize", "r6", "--branch", "b", "--date", "2026-12-29", "--words", "yes",
                                  "--expires", "2026-12-30", "--round", "r6", *self.SETTINGS], capture_output=True, text=True)
        self.assertEqual((refused.returncode, no_entry in refused.stderr), (1, True), refused.stderr)  # the real settings hold no entry

    def test_the_command_asks_of_the_settings_only_what_the_play_line_asks(self) -> None:
        """`authorize` reads no queue: settings the queue is not read with are no reason to refuse a play job."""
        misspelt = approved()
        misspelt["job_kinds"]["smoke"]["Reads"] = "everything"
        words = ["authorize", "r6-fire-water", "--branch", "claude/slot-3", "--date", "2027-01-05", "--words", "yes, the two types",
                 "--expires", "2027-01-08", "--now", NOW, *self.SETTINGS]
        real = scheduler.authorize
        for label, settings in (("only the approval", {"spending": approved()["spending"]}), ("a misspelt key of a kind", misspelt)):
            self.file.write_text('{"jobs": []}\n')
            with self.subTest(label), mock.patch.object(scheduler.conf, "load", return_value=settings), \
                    mock.patch.object(scheduler, "authorize", lambda *given, **named: real(*given, **named, root=self.root)), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as said:
                self.assertNotEqual(scheduler.settings_fault(settings), "")
                self.assertEqual((scheduler.main(words), said.getvalue()), (0, ""))
                self.assertEqual([job["id"] for job in json.loads(self.file.read_text())["jobs"]], ["r6-fire-water"])

    def test_a_job_the_play_line_accepts(self) -> None:
        made = self.authorize(approved())
        self.assertEqual((made["games"], made["rom_sha1"], made["state"]), (6, hashlib.sha1(b"a made-up ROM").hexdigest(), "authorized"))
        (written,) = json.loads(self.file.read_text())["jobs"]
        self.assertEqual(job_auth.settings_of(written, "2027-01-06")["TYPES"], "FIRE WATER")  # the check fleet.sh asks reads it as a job that may start
        with self.assertRaisesRegex(scheduler.No, "already has a job r6-fire-water"):
            self.authorize(approved())

    def test_authorize_writes_the_digest_that_the_play_line_asks_for(self) -> None:
        made = self.authorize(approved(), [*self.SETTINGS, "END_BADGE=3"])
        (written,) = json.loads(self.file.read_text())["jobs"]
        self.assertEqual(written, made)
        yes = {"date": "2027-01-05", "words": "yes, the two types"}
        named = {key: written.get(key) for key in ("id", "settings", "games", "commit", "rom_sha1", "branch", "expires", "round")} | {"owner_yes": yes}
        text = json.dumps(named, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        self.assertEqual(written["owner_yes"], {**yes, "digest": hashlib.sha256(text.encode()).hexdigest()})
        self.assertEqual(job_auth.settings_of(dict(reversed(list(written.items()))), "2027-01-06")["END_BADGE"], "3")  # the order of keys says nothing
        fewer = {**written["settings"], "STARTERS": "0"}
        for label, change in (("Badge", {"settings": {**written["settings"], "END_BADGE": "8"}}), ("model", {"settings": {**written["settings"], "MODEL": "opus"}}),
                              ("bound", {"settings": {**written["settings"], "GAME_KTOKENS": "20000"}}), ("games", {"settings": fewer, "games": 2}),
                              ("a Badge left out", {"settings": {key: value for key, value in written["settings"].items() if key != "END_BADGE"}}),
                              ("id", {"id": "r6-other"}), ("commit", {"commit": "3" * 40}), ("ROM", {"rom_sha1": "4" * 40}), ("branch", {"branch": "claude/slot-4"}),
                              ("last day", {"expires": "2027-01-09"}), ("round", {"round": "r7"}), ("the words", {"owner_yes": {**written["owner_yes"], "words": "yes"}}),
                              ("the day", {"owner_yes": {**written["owner_yes"], "date": "2027-01-04"}})):
            with self.subTest(changed=label), self.assertRaisesRegex(job_auth.No, "its settings no longer fit the owner's yes"):
                job_auth.settings_of({**written, **change}, "2027-01-06")
        with self.assertRaisesRegex(job_auth.No, "has no digest of its settings"):
            job_auth.settings_of({**written, "owner_yes": yes}, "2027-01-06")

    def test_the_queues_job_and_the_authorized_job_name_one_round(self) -> None:
        line = ["agents/players/fleet.sh", "play", "JOB=p1"]
        for listed, round_id, why in (("r6", "r7", "names the round r7 and its authorized job names the round r6"),
                                      ("r6", None, "names no round and its authorized job names the round r6"),
                                      (None, "r7", "names the round r7 and its authorized job names no round"), ("r6", "r6", None), (None, None, None)):
            with self.subTest(listed=listed, queued=round_id):
                entry = job("p1", "fleet-share", command=line, **({} if round_id is None else {"round": round_id}))
                named = [{"id": "other", "round": "r9"}, {"id": "p1", **({} if listed is None else {"round": listed})}]
                said = scheduler.Queue({"jobs": []}, approved(), listed=named).command_fault(entry)
                self.assertEqual(said, "") if why is None else self.assertIn(why, said)
                # the play line, with `dev`'s queue stood in for
                shown = subprocess.CompletedProcess([], 0, stdout=json.dumps({"jobs": [entry]}))
                with mock.patch.object(job_auth, "git", return_value=shown):
                    said = job_auth.queued_fault(named[1])
                self.assertEqual(said, "") if why is None else self.assertIn(why, said)
        for label, shown in (("no queue", (1, "")), ("not a queue", (0, "[")), ("another kind", (0, json.dumps({"jobs": [{"id": "p1", "kind": "smoke", "round": "r7"}]}))),
                             ("withdrawn", (0, json.dumps({"jobs": [{"id": "p1", "kind": "fleet-share", "round": "r7", "state": "withdrawn"}]})))):
            with self.subTest(label), mock.patch.object(job_auth, "git", return_value=subprocess.CompletedProcess([], shown[0], stdout=shown[1])):
                self.assertEqual(job_auth.queued_fault({"id": "p1", "round": "r6"}), "")
        with mock.patch.object(job_auth, "git", side_effect=UnicodeDecodeError("utf-8", b"\xff", 0, 1, "made up")):
            self.assertEqual(job_auth.queued_fault({"id": "p1", "round": "r6"}), "")  # a queue that is not UTF-8
        odd = json.dumps({"jobs": [5, {"id": "p1", "kind": "fleet-share", "round": "r7"}]})  # one entry that is no object
        with mock.patch.object(job_auth, "git", return_value=subprocess.CompletedProcess([], 0, stdout=odd)):
            self.assertIn("names the round r7", job_auth.queued_fault({"id": "p1", "round": "r6"}))

    def test_no_more_games_at_once_than_the_players_kinds_count(self) -> None:
        most = [number for number in range(1, 10) if re.fullmatch(job_auth.RULES["J"], str(number))][-1]
        self.assertEqual([REAL["job_kinds"][kind]["emulators"] for kind in job_auth.PLAY_KINDS], [most] * 2)  # one number
        four = [pair if pair != "J=3" else "J=4" for pair in self.SETTINGS]
        for kind in job_auth.PLAY_KINDS:
            with self.subTest(kind=kind):
                fewer = approved()
                fewer["job_kinds"][kind]["emulators"] = 3
                with self.assertRaisesRegex(scheduler.No, f"its J asks for 4 games at once, and a {kind} job counts 3 emulators"):
                    self.authorize(fewer, four)
        self.assertEqual(self.file.read_text(), '{"jobs": []}\n')
        self.assertEqual(self.authorize(approved(), four)["settings"]["J"], "4")
        # the play line itself, with `dev`'s settings, its list and this checkout stood in for
        (written,) = json.loads(self.file.read_text())["jobs"]
        shown = subprocess.CompletedProcess([], 0, stdout="made up")
        with mock.patch.object(job_auth, "jobs_on_dev", return_value=[written]), mock.patch.object(job_auth, "this_checkout"), \
                mock.patch.object(job_auth, "git", return_value=shown), mock.patch.object(job_auth.conf, "loads", return_value=fewer):
            with self.assertRaisesRegex(job_auth.No, "its J asks for 4 games at once"):
                job_auth.authorized("r6-fire-water", job_auth.moment_of(NOW))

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
        own_locks(self, self.root)
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
        subprocess.run(["git", "init", "-q", "--bare", "-b", "dev", str(origin)], check=True, env=self.env)
        subprocess.run(["git", "init", "-q", "-b", "dev", str(self.work)], check=True, env=self.env)
        for name in ("run_job.py", "scheduler.py", "locks.py", "conf.py", "job_auth.py"):
            self.write(f"agents/orchestrator/{name}", (HERE.parent / name).read_text())
        settings = (REPO / "agents/config/resources.yaml").read_text()
        settings, found = re.subn(r"(?ms)^spending:\n.*?(?=^machine:)", "spending:\n  approved: false\n  marks: []\n", settings)  # none yet
        self.assertEqual(found, 1)
        self.write("agents/config/resources.yaml", settings)
        self.write("tests/tools_check.py", "import pathlib, sys\npathlib.Path('agents/runs').mkdir(exist_ok=True)\npathlib.Path('agents/runs/ran.txt').write_text('ran' + ' '.join(sys.argv[1:]))\n")
        self.write("tests/docs_check.py", "import sys\nsys.exit(5)\n")
        self.write("tests/evidence_check.py", "import pathlib, time\npathlib.Path('agents/runs').mkdir(exist_ok=True)\npathlib.Path('agents/runs/slow.txt').write_text('started')\ntime.sleep(2)\n")
        self.write("Makefile", "all:\n")
        self.write("agents/tickets/ticket.py", "")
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
        made = {"id": name, "kind": "script-check", "where": "here", "commit": self.commit, "rom_sha1": self.rom, "command": ["python3", "tests/tools_check.py"],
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
                          "command": ["python3", "tests/tools_check.py"], "exit_code": 0, "state": "done"})
        self.assertEqual((self.work / "agents/runs/ran.txt").read_text(), "ran")  # the tool itself ran, with no word more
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
                   self.job("sim", kind="sim-share", command=["uv", "run", "agents/sim/sim.py", "-j", "4", *results("sim")], round="r6"), self.job("unknown", kind="mining"),
                   self.job("thinking", kind="research", command=[], owner_yes=dict(PAST_YES)), self.job("one-word-more", command=["python3", "tests/tools_check.py", "-v"]),
                   self.job("many", kind="sim-share", command=["uv", "run", "agents/sim/sim.py", "-j", "18"], owner_yes=dict(PAST_YES)),
                   self.job("elsewhere", where="Pool"), self.job("far", round="../../.."), self.job("tried", tries=-1000),
                   {"id": "half"})
        self.refused("the queue has no job nobody", "nobody", "--here")
        self.refused("it is not a job that waits to run here (it is waiting, for pool)", "pool-job", "--here")
        self.refused("this checkout does not have the job's commit 3333333333", "other-commit", "--here")
        self.refused("the ROM built here is not the job's ROM", "other-rom", "--here")
        self.refused("its command does not start as a script-check may", "by-hand", "--here")
        self.refused("its command is not a list of plain words", "shell", "--here")
        self.refused("no simulator work without the owner's approval", "sim", "--here")
        self.refused("the queue's entry is not whole: 'mining' is not a kind of job", "unknown", "--here")
        self.refused("its command may only go on as", "one-word-more", "--here")
        self.refused("its command may only go on as", "many", "--here")
        self.refused("a job says where it runs", "elsewhere", "--here")
        self.refused("its round is not a round's name", "far", "--here")
        self.refused("its tries are not a number", "tried", "--here")
        self.refused("the queue's entry is not whole", "half", "--here")
        for name in ("Makefile", "agents/tickets/ticket.py", "agents/config/resources.yaml"):  # what a job's command can run or read
            before = (self.work / name).read_text()
            self.write(name, before + "\n# changed\n")
            self.refused(f"the sources here have changes that are not committed ({name})", "tools", "--here")
            self.write(name, before)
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
            "  approved: false", '  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "made up"\n  allowance_checked: "made up"\n  covers:\n    kinds: [script-check, targeted-play]\n    machines: 5\n    until: "2099-01-01T00:00:00Z"').replace("  marks: []", "  marks: [1000000]")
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

    def test_two_runs_of_one_job_at_once_and_a_second_job_beside_it(self) -> None:
        self.queue(self.job("slow", command=["python3", "tests/evidence_check.py"]), self.job())
        first = subprocess.Popen([sys.executable, str(self.work / "agents/orchestrator/run_job.py"), "slow", "--here"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=self.env)
        self.addCleanup(lambda: (first.kill(), first.wait(), first.stdout.close(), first.stderr.close()))
        deadline = time.monotonic() + 20
        while not (self.work / "agents/runs/slow.txt").exists():
            self.assertLess(time.monotonic(), deadline)
            time.sleep(0.02)
        second = self.run_job("slow", "--here")
        self.assertEqual((second.returncode, second.stderr), (3, "job 'slow' does not run: it is not a job that waits to run here (it is running, for here)\n"))
        beside = self.run_job("tools", "--here")
        self.assertEqual((beside.returncode, beside.stderr), (3, "job 'tools' does not run: tools may not start: another queued job runs on this machine, and one runs here at a time\n"))
        self.assertEqual(first.wait(timeout=60), 0)
        self.assertEqual((self.in_queue("slow")["state"], self.in_queue("slow")["tries"], self.in_queue("tools")["state"]), ("done", 0, "waiting"))
        self.assertEqual(sorted(p.name for p in (self.work / "agents/runs/jobs/slow").iterdir()), ["record-try1.json"])
        self.assertEqual(self.run_job("tools", "--here").returncode, 0)  # and now the other one

    def test_the_queue_has_one_writer_at_a_time(self) -> None:
        """While another process is between its read and its write of the queue, run_job.py waits and changes nothing."""
        self.queue(self.job())
        queue = self.work / "agents/orchestrator/queue.json"
        holds = subprocess.Popen([sys.executable, "-c", f"import sys, time; sys.path.insert(0, {str(self.work / 'agents/orchestrator')!r}); import scheduler; from pathlib import Path\n"
                                                        f"with scheduler.locked(Path({str(queue)!r})):\n    print('held', flush=True)\n    time.sleep(2.5)\n"],
                                 stdout=subprocess.PIPE, text=True, env=self.env)
        self.addCleanup(lambda: (holds.kill(), holds.wait(), holds.stdout.close()))
        self.assertEqual(holds.stdout.readline(), "held\n")
        began, before = time.monotonic(), queue.read_bytes()
        running = subprocess.Popen([sys.executable, str(self.work / "agents/orchestrator/run_job.py"), "tools", "--here"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=self.env)
        self.addCleanup(lambda: (running.kill(), running.wait(), running.stdout.close(), running.stderr.close()))
        time.sleep(1.2)
        self.assertEqual((running.poll(), queue.read_bytes(), (self.work / "agents/runs/ran.txt").exists()), (None, before, False))
        self.assertEqual(running.wait(timeout=60), 0)
        self.assertGreater(time.monotonic() - began, 2.0)
        self.assertEqual(self.in_queue("tools")["state"], "done")
        with scheduler.locked(queue, seconds=0.2):  # the run's lock folder: free again
            pass

    def test_a_players_job_is_not_over_while_its_players_run(self) -> None:
        """The players' launcher returns at once. The job is done, its record written and its lock free only when the games have ended."""
        settings = (self.work / "agents/config/resources.yaml").read_text().replace(
            "  approved: false", '  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "made up"\n  allowance_checked: "made up"\n  covers:\n    kinds: [script-check, targeted-play]\n    machines: 5\n    until: "2099-01-01T00:00:00Z"').replace(
            "  marks: []", "  marks: [1000000]").replace("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")
        self.write("agents/config/resources.yaml", settings)
        self.write("agents/players/playthrough.py", "import sys, time\nopen('agents/runs/playing.txt', 'w').write('playing')\ntime.sleep(float(sys.argv[-1]))\n")
        self.write("agents/players/fleet.sh", "#!/bin/sh\nmkdir -p agents/runs\nsetsid nohup python3 agents/players/playthrough.py --tag r6 3 > /dev/null 2>&1 < /dev/null &\necho started\n")
        os.chmod(self.work / "agents/players/fleet.sh", 0o755)
        self.write("agents/orchestrator/locks.py", of_a_made_up_machine(self.root))  # the job needs emulators: this machine's real ones do not count
        self.commit = self.save("a made-up spending approval and made-up players")
        self.queue(as_added(self.job("one-game", kind="targeted-play", command=["agents/players/fleet.sh", "play", "JOB=one-game"], owner_yes=fresh_yes())))
        began = time.monotonic()
        running = subprocess.Popen([sys.executable, str(self.work / "agents/orchestrator/run_job.py"), "one-game", "--here"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=self.env)
        self.addCleanup(lambda: (running.kill(), running.wait(), running.stdout.close(), running.stderr.close()))
        while not (self.work / "agents/runs/playing.txt").exists():
            self.assertLess(time.monotonic(), began + 20)
            time.sleep(0.02)
        time.sleep(1.0)  # the launcher has long returned
        self.assertIsNone(running.poll())
        self.assertEqual(self.in_queue("one-game")["state"], "running")
        self.assertFalse((self.work / "agents/runs/jobs/one-game/record-try1.json").exists())
        self.assertTrue((self.work / "agents/runs/jobs/one-game/still-running.json").exists())
        self.assertEqual(running.wait(timeout=60), 0)
        self.assertGreater(time.monotonic() - began, 2.5)
        self.assertEqual(self.in_queue("one-game")["state"], "done")
        self.assertGreater(json.loads((self.work / "agents/runs/jobs/one-game/record-try1.json").read_text())["minutes"], 0)

    def test_what_a_simulator_job_reads_is_its_commits_and_what_it_writes_is_its_own(self) -> None:
        (self.root / "bin").mkdir()
        (self.root / "bin/uv").write_text('#!/bin/sh\nshift\nexec python3 "$@"\n')  # a stand-in for `uv run`
        os.chmod(self.root / "bin/uv", 0o755)
        self.env["PATH"] = f"{self.root / 'bin'}:{self.env['PATH']}"
        self.write("agents/sim/sim.py", "import pathlib, sys\nword = lambda name: sys.argv[sys.argv.index(name) + 1]\npathlib.Path(word('--out')).write_text(pathlib.Path(word('--levels')).read_text())\n")
        self.write("agents/results/levels.csv", "boss,type,level\n")
        self.write("agents/orchestrator/locks.py", of_a_made_up_machine(self.root))  # the job needs emulators: this machine's real ones do not count
        commit = self.save("a stand-in simulator and the levels it reads")
        sim = lambda name, levels: as_added(self.job(name, kind="sim-share", round="r9", commit=commit, owner_yes=fresh_yes(), command=[  # noqa: E731
            "uv", "run", "agents/sim/sim.py", "-j", "4", *results(name, "r9"), "--levels", levels]))
        self.write("agents/results/new.csv", "boss,type,level\nROXANNE_1,FIRE,99\n")  # a file git does not hold
        self.write("agents/results/rounds/r9/jobs/sim-d/in.csv", "boss,type,level\nROXANNE_1,FIRE,99\n")  # not in git either, in the job's own folder
        self.queue(sim("sim-a", "agents/results/levels.csv"), sim("sim-b", "agents/results/new.csv"), sim("sim-c", "agents/results/none.csv"),
                   sim("sim-d", "agents/results/rounds/r9/jobs/sim-d/in.csv"))
        self.refused("its command reads agents/results/rounds/r9/jobs/sim-d/in.csv, which is not here as the job's commit", "sim-d", "--here")
        self.refused(f"its command reads agents/results/new.csv, which is not here as the job's commit {commit[:10]} has it", "sim-b", "--here")
        self.refused("its command reads agents/results/none.csv, which is not here as the job's commit", "sim-c", "--here")
        self.write("agents/results/levels.csv", "boss,type,level\nROXANNE_1,FIRE,99\n")  # changed and not committed
        self.refused("its command reads agents/results/levels.csv, which is not here as the job's commit", "sim-a", "--here")
        self.git("checkout", "-q", "--", "agents/results/levels.csv")
        done = self.run_job("sim-a", "--here")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual((self.work / "agents/results/rounds/r9/jobs/sim-a/sim.csv").read_text(), "boss,type,level\n")  # in its own folder, beside its record
        self.assertEqual(json.loads((self.work / "agents/results/rounds/r9/jobs/sim-a/record-try1.json").read_text())["state"], "done")

    def test_a_round_job_keeps_its_record_with_the_round(self) -> None:
        self.queue(self.job(round="r9"))
        self.assertEqual(self.run_job("tools", "--here").returncode, 0)
        self.assertEqual(json.loads((self.work / "agents/results/rounds/r9/jobs/tools/record-try1.json").read_text())["state"], "done")


class LockFolder(unittest.TestCase):
    """The tests that write a made-up queue leave nothing in the machine's lock folder."""

    def test_a_made_up_queue_leaves_the_machines_lock_folder_as_it_was(self) -> None:
        """The machine's own folder is the one locks.py takes when MONOTYPE_LOCKS names none: here below a made-up home,
        so that nothing else on this machine is counted and a failure leaves nothing behind either."""
        writers = [CommandLine("test_add_a_dry_run_a_plan_and_what_happened"),
                   CommandLine("test_a_command_that_writes_waits_for_the_one_that_is_writing_and_not_without_end"),
                   TheRecordFreesTheSlot("test_the_command_line_reads_the_record_from_its_file"),
                   RunJob("test_the_queue_has_one_writer_at_a_time")]
        with tempfile.TemporaryDirectory() as home, mock.patch.dict(os.environ, {"HOME": home}):
            os.environ.pop("MONOTYPE_LOCKS", None)
            before = sorted(locks.default_folder().glob("*"))
            result = unittest.TestResult()
            unittest.TestSuite(writers).run(result)
            self.assertEqual((result.testsRun, result.errors, result.failures), (len(writers), [], []))
            self.assertEqual(sorted(locks.default_folder().glob("*")), before)


if __name__ == "__main__":
    unittest.main()
