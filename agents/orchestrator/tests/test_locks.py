"""agents/orchestrator/locks.py and the build's guard, with stand-in programs in place of emulators and jobs.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import errno
import io
import json
import os
import re
import shutil
import signal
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
import locks  # noqa: E402

SLEEPER = "import sys, time\ntime.sleep(float(sys.argv[-1]))\n"
# a kind like the players': its command returns at once and leaves a program running
MADE_UP_KIND = """  left-behind:
    priority: research
    emulators: 0
    cores: 1
    groups: [players]
    minutes: MINUTES
    retries: 0
    needs_model: false
    detached: [agents/players/playthrough.py]
    commands: []
"""

# The end of a made-up checkout's copy of locks.py: what really runs on this machine is not part of a made-up one, only what
# names the folder of the test or works in it. The same rule as Machine.setUp has for the tests' own process. It is in the
# copy and nowhere else: locks.py has no such word, and no setting or variable that could make it blind.
ONLY_THE_TESTS_PROGRAMS = '''

def made_up(pid, words, root=ROOT, look=os.readlink):
    try:
        return any(root in word for word in words) or look(f"/proc/{pid}/cwd").startswith(root)
    except OSError:
        return False


real_programs = programs
programs = lambda: [found for found in real_programs() if made_up(found[0], found[2])]
'''


def of_a_made_up_machine(root: Path) -> str:
    """The text of locks.py for a made-up checkout below `root`, blind to the programs that are not of it."""
    text, last = (HERE.parent / "locks.py").read_text(), '\n\nif __name__ == "__main__":\n'
    if text.count(last) != 1:
        raise AssertionError("locks.py does not end as this stand-in expects")
    return text.replace(last, ONLY_THE_TESTS_PROGRAMS.replace("ROOT", repr(str(root))) + last)


def gone(pid: int) -> bool:
    return locks.started(pid) is None or (Path("/proc") / str(pid) / "stat").read_text().rsplit(") ", 1)[1].split()[0] == "Z"


def wait_until(test: unittest.TestCase, what, seconds: float = 10) -> None:
    deadline = time.monotonic() + seconds
    while not what():
        test.assertLess(time.monotonic(), deadline, "it did not happen in time")
        time.sleep(0.02)


class Clock:
    """A clock that only moves when something sleeps on it, and counts the sleeps."""

    def __init__(self) -> None:
        self.now, self.sleeps = 1_800_000_000.0, 0

    def time(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.now += seconds
        self.sleeps += 1


class Machine(unittest.TestCase):
    """A made-up machine: its own folder of locks, two checkouts with the real settings, stand-in processes."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.one, self.two = self.root / "one", self.root / "two"
        for checkout in (self.one, self.two):
            (checkout / "agents/config").mkdir(parents=True)
            (checkout / "agents/runs").mkdir()
            shutil.copy(REPO / "agents/config/resources.yaml", checkout / "agents/config/resources.yaml")
        self.before = os.environ.get("MONOTYPE_LOCKS")
        os.environ["MONOTYPE_LOCKS"] = str(self.root / "locks")
        self.addCleanup(lambda: os.environ.pop("MONOTYPE_LOCKS") if self.before is None else os.environ.update(MONOTYPE_LOCKS=self.before))
        real = locks.programs  # what really runs on this machine (a check that plays the ROM, a session's tools) is not part of the made-up one
        locks.programs = lambda: [found for found in real() if any(str(self.root) in word for word in found[2]) or self.inside(found[0])]
        self.addCleanup(setattr, locks, "programs", real)
        self.clock = Clock()
        self.said: list[str] = []
        self.started: list[subprocess.Popen] = []
        self.addCleanup(self.end_all)

    def inside(self, pid: int) -> bool:
        try:
            return os.readlink(f"/proc/{pid}/cwd").startswith(str(self.root))
        except OSError:
            return False

    def end_all(self) -> None:
        for process in self.started:
            if process.poll() is None:
                process.kill()
            process.wait()

    def locks(self, checkout: Path | None = None) -> locks.Locks:
        return locks.Locks(checkout or self.one, clock=self.clock.time, sleep=self.clock.sleep)

    def process(self, *words: str, name: str = "job.py", session: bool = False, cwd: Path | None = None, script: str = "", mark: str = "") -> subprocess.Popen:
        """A live process that sleeps: a job's holder, or (named mgba-qt) an emulator. `script`: how its command line
        names the file it runs, when that is not the full path of the stand-in `name`. `mark`: the job it is of."""
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        if not file.exists():  # once: written again, the file is empty for a moment, and a stand-in that reads it then ends at once
            file.write_text(SLEEPER)
        process = subprocess.Popen([sys.executable, script or str(file), *words, "60"], start_new_session=session, cwd=cwd, env=self.marked(mark))
        self.started.append(process)
        deadline = time.monotonic() + 5
        while locks.started(process.pid) is None or not (Path("/proc") / str(process.pid) / "cmdline").read_bytes():
            self.assertLess(time.monotonic(), deadline)
        return process

    @staticmethod
    def marked(job: str = "") -> dict:
        """This process's environment with this job's mark, or with none (these tests are themselves run as a job by the push gate)."""
        plain = {name: value for name, value in os.environ.items() if name not in ("MONOTYPE_JOB", "MONOTYPE_JOB_LOCKS")}
        return {**plain, "MONOTYPE_JOB": job} if job else plain

    def edited(self, **fields) -> None:
        """The one holder's record with these fields; None as a value takes the field away, as a record of before has it."""
        file = self.root / "locks/holders.json"
        (holder,) = json.loads(file.read_text())
        file.write_text(json.dumps([{name: value for name, value in {**holder, **fields}.items() if name not in fields or value is not None}]))

    def left_behind(self, mark: str = "sim-a", limit: float = 600) -> subprocess.Popen:
        """What the job sim-a left when its `run` was killed: the live first program of its command's session."""
        wrapper, command = self.process(), self.process(session=True, mark=mark)
        self.take("sim-a", "sim-share", holder=wrapper)
        self.locks().bind("sim-a", command.pid, self.clock.time() + limit)
        wrapper.kill()
        wrapper.wait()
        return command

    def take(self, job: str, kind: str, checkout: Path | None = None, wait: float = 0, **more) -> dict:
        holder = more.pop("holder", None) or self.process()
        return self.locks(checkout).acquire(job, kind, checkout or self.one, wait, pid=holder.pid, say=self.said.append, **more)

    def failures(self) -> list[dict]:
        log = self.root / "locks/failures.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Taking(Machine):
    def test_two_jobs_of_one_group_the_second_waits_and_fails_at_its_limit(self) -> None:
        self.take("r6-story-fire", "story-check")
        with self.assertRaisesRegex(locks.LockTimeout, r"the job r6-harness waited 600 s for its locks \(the limit is 600 s\) and gives up: "
                                                       r"the job r6-story-fire \(story-check, process \d+, since 2027-01-15T08:00:00Z\) holds the run folders of story in this checkout") as gave_up:
            self.locks().acquire("r6-harness", "story-check", self.one, pid=self.process().pid, say=self.said.append)  # the settings' own limit: 10 minutes
        self.assertEqual(self.clock.sleeps, 600 / 5)  # it asked every five seconds for ten minutes, and then no more
        self.assertEqual(len(gave_up.exception.held_by), 2)  # the group, and the machine's emulators
        (failure,) = self.failures()
        self.assertEqual((failure["job"], failure["kind"], failure["state"], failure["seconds"]), ("r6-harness", "story-check", "lock-timeout", 600))
        self.assertIn("r6-story-fire", failure["held_by"][0])
        self.assertEqual([h["job"] for h in self.locks().read()], ["r6-story-fire"])  # the holder was not touched

    def test_the_same_group_in_another_checkout_is_another_lock(self) -> None:
        self.take("play-a", "play-checks", self.one)
        self.take("play-b", "play-checks", self.two)  # a worktree has run folders of its own; 2 + 2 emulators fit
        with self.assertRaisesRegex(locks.LockTimeout, "the job play-b .* holds the run folders of play-checks in this checkout"):
            self.take("play-c", "play-checks", self.two)

    def test_a_job_that_would_be_one_emulator_too_many_waits(self) -> None:
        self.take("play-a", "play-checks", self.one)
        self.take("play-b", "play-checks", self.two)
        with self.assertRaisesRegex(locks.LockTimeout, r"4 of this machine's 4 emulators are in use \(play-a 2, play-b 2\), and this job needs 1"):
            self.take("sheets", "picture-sheets", self.two, wait=30)  # counted for the machine: another checkout does not help
        self.assertEqual(self.clock.sleeps, 6)
        self.locks().release("play-b")
        self.take("sheets", "picture-sheets", self.two)
        self.assertEqual(sorted(h["job"] for h in self.locks().read()), ["play-a", "sheets"])

    def test_it_gets_the_lock_when_the_holder_ends_while_it_waits(self) -> None:
        self.take("first", "sim-share")
        ticks = []

        def sleep(seconds: float) -> None:
            self.clock.sleep(seconds)
            ticks.append(seconds)
            if len(ticks) == 3:
                self.locks().release("first")

        waiting = locks.Locks(self.one, clock=self.clock.time, sleep=sleep)
        holder = waiting.acquire("second", "sim-share", self.one, 600, pid=self.process().pid, say=self.said.append)
        self.assertEqual((holder["job"], len(ticks), self.failures()), ("second", 3, []))

    def test_a_lock_whose_holder_died_is_taken_over_and_said_so(self) -> None:
        dead = self.process()
        self.take("lost", "sim-share", holder=dead)
        dead.kill()
        dead.wait()
        self.assertIn("gone (the next job takes over)", self.locks().status()[0])
        self.take("next", "sim-share")
        self.assertEqual(len(self.said), 1)
        self.assertRegex(self.said[0], rf"took over from the job lost \(sim-share\), whose holder \(process {dead.pid}, since .*\) is gone")
        self.assertEqual([h["job"] for h in self.locks().read()], ["next"])

    def test_a_job_whose_run_was_killed_holds_on_while_its_command_runs(self) -> None:
        wrapper, command = self.process(), self.process(session=True)
        self.take("sim-a", "sim-share", holder=wrapper)
        self.locks().bind("sim-a", command.pid)
        wrapper.kill()
        wrapper.wait()
        with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a .* holds the run folders of sim"):
            self.take("sim-b", "sim-share")
        self.assertIn(f"its `run` is gone and its command still runs (process {command.pid})", self.locks().status()[0])
        command.kill()
        command.wait()
        self.take("sim-b", "sim-share")
        self.assertIn("took over from the job sim-a", self.said[0])

    def test_an_emulator_started_outside_the_locks_is_counted(self) -> None:
        emulator = self.process(str(self.two / "agents/runs/by-hand/game.gba"), name="mgba-qt", session=True)
        with self.assertRaisesRegex(locks.LockTimeout, rf"1 of this machine's 4 emulators are in use \(no job; 1 started outside the locks: process {emulator.pid}\), and this job needs 4"):
            self.take("sim-a", "sim-share")
        self.take("sheets", "picture-sheets")  # one more still fits
        self.assertTrue(any(line.startswith(f"an emulator outside the locks: process {emulator.pid}") for line in self.locks().status()))
        hands_out = self.process(name="mgba-rom-test-hydra", session=True)  # hands tests out; not an emulator itself
        self.assertNotIn(hands_out.pid, [pid for pid, _, _ in locks.emulators()])

    def test_a_job_runs_once_and_an_unknown_kind_is_an_error(self) -> None:
        self.take("sim-a", "sim-share")
        with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a already holds locks on this machine"):
            self.take("sim-a", "research")
        with self.assertRaisesRegex(KeyError, "'mining' is not a kind of job"):
            self.take("x", "mining")

    def test_a_holders_file_that_cannot_be_read_stops_every_job_and_is_not_overwritten(self) -> None:
        (self.root / "locks").mkdir()
        for damaged in ('[{"job": "half"', '{"job": "a"}', '[{"job": "a", "kind": "smoke", "pid": "1"}]', "[7]"):
            with self.subTest(damaged=damaged):
                (self.root / "locks/holders.json").write_text(damaged)
                with self.assertRaisesRegex(locks.LocksDamaged, "holders.json cannot be read as the list of what holds the locks"):
                    self.take("a", "smoke")
                with self.assertRaises(locks.LocksDamaged):
                    self.locks().release("a")
                self.assertEqual((self.root / "locks/holders.json").read_text(), damaged)  # what was there is still there to look at
        (self.root / "locks/holders.json").unlink()  # no file: nothing is held
        self.take("a", "smoke")
        self.assertEqual([h["job"] for h in json.loads((self.root / "locks/holders.json").read_text())], ["a"])
        self.assertEqual(list((self.root / "locks").glob("*.tmp")), [])

    def test_a_process_number_that_was_given_out_again_is_not_the_holder(self) -> None:
        holder = self.process()
        self.take("old", "sim-share", holder=holder)
        held = json.loads((self.root / "locks/holders.json").read_text())
        held[0]["started"] = str(int(held[0]["started"]) - 1)  # the same number, a process that started at another time
        (self.root / "locks/holders.json").write_text(json.dumps(held))
        self.take("new", "sim-share")
        self.assertIn("took over from the job old", self.said[0])

    def test_many_processes_taking_locks_at_once_lose_none(self) -> None:
        """Six processes add fifteen holders each at the same time. Without the guard around read-and-write, some are lost."""
        worker = (f"import sys; sys.path.insert(0, {str(HERE.parent)!r}); import locks; from pathlib import Path\n"
                  f"for k in range(15): locks.Locks(Path({str(self.one)!r})).acquire(f'job-{{sys.argv[1]}}-{{k}}', 'research', Path({str(self.one)!r}), 0, pid={os.getpid()}, say=lambda line: None)\n")
        workers = [subprocess.Popen([sys.executable, "-c", worker, str(n)]) for n in range(6)]
        self.assertEqual([w.wait(timeout=120) for w in workers], [0] * 6)
        self.assertEqual(len(self.locks().read()), 90)

    def test_the_guard_is_not_waited_for_without_end(self) -> None:
        (self.root / "locks").mkdir()
        holds = subprocess.Popen([sys.executable, "-c", f"import fcntl, time; f = open({str(self.root / 'locks/guard.lock')!r}, 'a'); fcntl.flock(f, fcntl.LOCK_EX); print('held', flush=True); time.sleep(60)"],
                                 stdout=subprocess.PIPE, text=True)
        self.started.append(holds)
        self.assertEqual(holds.stdout.readline(), "held\n")
        before, locks.GUARD_SECONDS = locks.GUARD_SECONDS, 0.3
        self.addCleanup(setattr, locks, "GUARD_SECONDS", before)
        began = time.monotonic()
        with self.assertRaisesRegex(locks.LocksDamaged, r"the guard of the locks \(.*guard.lock\) was not free for 0.3 s"):
            self.take("a", "research")
        self.assertLess(time.monotonic() - began, 5)
        holds.stdout.close()

    def test_what_a_killed_run_left_behind_is_stopped_after_its_limit_by_the_next_job(self) -> None:
        wrapper, command = self.process(), self.process(session=True, mark="sim-a")
        self.take("sim-a", "sim-share", holder=wrapper)
        self.locks().bind("sim-a", command.pid, self.clock.time() + 600)  # it may run ten more minutes
        wrapper.kill()
        wrapper.wait()
        with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a .* holds the run folders of sim"):
            self.take("sim-b", "sim-share", wait=300)  # five minutes later: still inside its limit, not touched
        self.assertIsNone(command.poll())
        self.clock.now += 301
        self.take("sim-b", "sim-share")
        self.assertRegex(self.said[0], rf"stopped what was left of the job sim-a \(sim-share\): its `run` is gone and its command still runs \(process {command.pid}\), and its limit was ")
        self.assertIn("took over from the job sim-a", self.said[1])
        self.assertIsNotNone(command.wait(timeout=10))
        self.assertEqual([f["state"] for f in self.failures()], ["lock-timeout", "timed-out"])


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Waiting(Machine):
    """TLS-128: an emulator is counted once, a job waits where waiting helps and fails at once where it cannot."""

    def within(self, job: str, folder: str = "locks"):
        """The environment of a program that the job's `run` started: its mark and its lock folder."""
        return mock.patch.dict(os.environ, {"MONOTYPE_JOB": job, "MONOTYPE_JOB_LOCKS": str(self.root / folder)})

    def emulator(self, mark: str = "") -> int:
        """A stand-in emulator in a session of its own, as a player's is."""
        return self.process(str(self.one / "agents/runs/x/game.gba"), name="mgba-qt", session=True, mark=mark).pid

    def players_count_three(self) -> None:
        """A players' job counted with three, whatever the real settings say, so that a fourth emulator has room beside it."""
        file = self.one / "agents/config/resources.yaml"
        text, found = re.subn(r"(    priority: targeted-play\n    emulators: )[0-9]+\n", r"\g<1>3\n", file.read_text())
        self.assertEqual(found, 1)
        file.write_text(text)

    def test_an_emulator_that_carries_the_mark_of_a_holder_is_counted_once(self) -> None:
        self.players_count_three()
        self.take("play-x", "targeted-play", self.one)  # counted with three emulators
        own = [self.emulator("play-x") for _ in range(3)]
        self.take("sheets", "picture-sheets", self.two)  # the fourth fits
        said = self.locks().status()
        self.assertFalse([line for line in said if line.startswith("an emulator outside the locks")], said)
        self.assertIn("2 jobs hold locks; 4 of 4 emulators in use", said[-1])
        self.locks().release("sheets")
        others = [self.emulator("a-job-that-has-ended"), self.emulator()]
        with self.assertRaisesRegex(locks.LockTimeout, rf"5 of this machine's 4 emulators are in use \(play-x 3; 2 started outside the locks: process "):
            self.take("sheets", "picture-sheets", self.two)
        self.assertEqual({int(line.split()[6].rstrip(",")) for line in self.locks().status() if line.startswith("an emulator outside")}, set(others))
        self.locks().release("play-x")  # the job is over: what still carries its mark is outside again
        with self.assertRaisesRegex(locks.LockTimeout, r"5 of this machine's 4 emulators are in use \(no job; 5 started outside the locks"):
            self.take("sheets", "picture-sheets", self.two)
        self.assertEqual(len(own), 3)

    def test_a_job_accounts_for_no_more_emulators_than_its_number(self) -> None:
        self.players_count_three()
        inside = self.emulator()  # it stands for one in the session of the job's command
        self.take("play-x", "targeted-play", self.one, session=inside)  # counted with three emulators
        for _ in range(2):
            self.emulator("play-x")
        self.take("sheets", "picture-sheets", self.two)  # one in its session and two with its mark: its three
        self.locks().release("sheets")
        self.emulator("play-x")  # one more than the job says, as after -j 4 or an earlier try of the same id
        with self.assertRaisesRegex(locks.LockTimeout, r"4 of this machine's 4 emulators are in use \(play-x 3; 1 started outside the locks: process "):
            self.take("sheets", "picture-sheets", self.two)
        said = self.locks().status()
        self.assertEqual(len([line for line in said if line.startswith("an emulator outside the locks")]), 1, said)
        self.assertIn("1 jobs hold locks; 4 of 4 emulators in use", said[-1])

    def test_an_emulator_older_than_the_holder_is_not_one_of_its_number(self) -> None:
        self.players_count_three()
        self.emulator("play-x")  # left by an earlier try of the same id
        time.sleep(0.05)  # /proc counts starts in ticks: the holder starts in a later one
        self.take("play-x", "targeted-play", self.one)
        with self.assertRaisesRegex(locks.LockTimeout, r"4 of this machine's 4 emulators are in use \(play-x 3; 1 started outside the locks: process "):
            self.take("sheets", "picture-sheets", self.two)
        # a holder that `leave` wrote has no start to compare with: what carries its mark stays its own
        self.edited(started="ended", session=self.process(session=True).pid, session_started=None)
        self.take("sheets", "picture-sheets", self.two)

    def test_an_emulator_of_a_job_that_is_counted_with_none_stays_counted(self) -> None:
        self.take("thinking", "research", self.one)
        self.emulator("thinking")
        with self.assertRaisesRegex(locks.LockTimeout, r"1 started outside the locks"):
            self.take("tests", "unit-tests", self.one)

    def test_a_build_and_the_unit_tests_wait_for_each_other(self) -> None:
        self.take("tests", "unit-tests", self.one)
        with self.assertRaisesRegex(locks.LockTimeout, "the job tests .* holds the run folders of unit-tests in this checkout"):
            self.take("build", "build", self.one, wait=30)
        self.assertEqual(self.clock.sleeps, 6)  # it waited, where the build's own guard would have failed it
        self.take("build-there", "build", self.two)  # another checkout builds another ROM
        self.locks().release("tests")
        self.take("build", "build", self.one)
        with self.assertRaisesRegex(locks.LockTimeout, "the job build .* holds the run folders of unit-tests in this checkout"):
            self.take("tests", "unit-tests", self.one)

    def test_a_clock_that_is_set_back_does_not_stretch_a_wait(self) -> None:
        self.take("held", "sim-share", self.one)
        forward = Clock()

        def sleep(seconds: float) -> None:
            forward.sleep(seconds)
            self.clock.now -= 100  # the wall clock is set back again and again
            self.assertLess(forward.sleeps, 100, "the wait is measured on the wall clock")

        waiting = locks.Locks(self.one, clock=self.clock.time, sleep=sleep)
        waiting.timer = forward.time
        with self.assertRaisesRegex(locks.LockTimeout, r"waited 30 s for its locks \(the limit is 30 s\)"):
            waiting.acquire("late", "sim-share", self.one, 30, pid=self.process().pid, say=self.said.append)
        self.assertEqual(forward.sleeps, 6)
        self.assertIs(locks.Locks(self.one).timer, time.monotonic)  # what a `run` measures a wait on

    def test_a_job_that_would_wait_for_the_job_it_runs_in_is_refused_at_once(self) -> None:
        self.take("outer", "story-check", self.one)
        with self.within("outer"):
            for kind, checkout in (("story-check", self.one), ("play-checks", self.two)):  # its group; its emulators
                with self.subTest(kind=kind), self.assertRaisesRegex(locks.LockTimeout, "the job inner is run from inside the job outer, which holds what it needs and ends only after it: waiting cannot help"):
                    self.take("inner", kind, checkout, wait=600)
                self.assertEqual(self.clock.sleeps, 0)
            self.take("beside", "script-check", self.one, wait=600)  # it needs nothing of the outer job's
        self.assertEqual([(f["job"], f["state"], f["seconds"]) for f in self.failures()], [("inner", "lock-timeout", 0)] * 2)

    def test_a_job_inside_a_job_waits_where_waiting_helps(self) -> None:
        self.take("outer", "play-checks", self.one)  # two emulators
        self.take("other", "play-checks", self.two)  # the other two
        with self.within("outer"), self.assertRaisesRegex(locks.LockTimeout, "waited 30 s"):
            self.take("inner", "picture-sheets", self.two, wait=30)  # the other job's emulators may be freed
        self.take("story", "research", self.two)
        with self.within("outer", "another-folder"), self.assertRaisesRegex(locks.LockTimeout, "waited 30 s"):
            self.take("inner", "play-checks", self.one, wait=30)  # the mark of another lock folder names no job here
        self.assertEqual(self.clock.sleeps, 12)


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Whose(Machine):
    """Which programs hold a job's lock, and which are stopped for it."""

    def refused(self) -> None:
        with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a .* holds the run folders of sim"):
            self.take("sim-b", "sim-share")

    def test_a_holder_of_another_boot_is_gone_and_what_has_its_numbers_now_is_left_alone(self) -> None:
        stranger = self.left_behind(mark="")
        self.refused()  # this boot
        self.edited(boot="the boot before")
        self.clock.now += 601  # its limit is past, too
        self.assertIn("gone (the next job takes over)", self.locks().status()[0])
        self.take("sim-b", "sim-share")
        self.assertRegex(self.said[0], r"took over from the job sim-a \(sim-share\), whose holder \(process \d+, since .*\) is gone")
        self.assertEqual((len(self.said), stranger.poll()), (1, None))

    def test_a_session_number_that_was_given_out_again_is_not_the_holders(self) -> None:
        stranger = self.left_behind(mark="")
        since = locks.started(stranger.pid)
        self.assertEqual(self.locks().read()[0]["session_started"], since)
        self.edited(session_started=str(int(since) - 1))  # the record's program started before the one that has the number now
        self.clock.now += 601
        self.take("sim-b", "sim-share")
        self.assertRegex(self.said[0], "took over from the job sim-a")
        self.assertEqual((len(self.said), stranger.poll()), (1, None))

    def test_a_record_of_the_script_of_before_holds_as_it_did(self) -> None:
        command = self.left_behind()
        self.edited(boot=None, session_started=None)
        self.assertEqual({"boot", "session_started"} & set(self.locks().read()[0]), set())
        self.refused()
        self.assertIn(f"its `run` is gone and its command still runs (process {command.pid})", self.locks().status()[0])
        self.clock.now += 601
        self.take("sim-b", "sim-share")  # and past its limit it is stopped as before
        self.assertRegex(self.said[0], "stopped what was left of the job sim-a")
        self.assertIsNotNone(command.wait(timeout=10))

    def test_a_boot_or_a_start_that_cannot_be_read_makes_no_holder_gone(self) -> None:
        self.left_behind()
        with mock.patch.object(locks, "boot_id", lambda: None):
            self.refused()
        self.edited(boot=None)
        self.refused()
        self.edited(session_started=None)
        self.refused()
        real = locks.started
        (holder,) = self.locks().read()
        self.edited(session_started="1")
        with mock.patch.object(locks, "started", lambda pid: None if pid == holder["session"] else real(pid)):
            self.refused()
        nowhere = self.root / "no-proc"
        with mock.patch.object(locks, "PROC", nowhere):
            self.assertIsNone(locks.boot_id())
        self.assertRegex(locks.boot_id(), r"^[0-9a-f-]{36}$")

    def test_a_program_without_the_jobs_mark_is_not_stopped_and_the_lock_stays_held(self) -> None:
        for mark in ("", "another-job"):
            with self.subTest(mark=mark):
                stranger = self.left_behind(mark=mark)
                self.clock.now += 601
                self.said.clear()
                with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a .* holds the run folders of sim"):
                    self.take("sim-b", "sim-share", wait=20)
                self.assertIsNone(stranger.poll())
                self.assertEqual(len(self.said), 1)  # once, not at each of its looks
                self.assertRegex(self.said[0], rf"could not stop all that was left of the job sim-a \(sim-share\): its `run` is gone and its command still runs \(process {stranger.pid}\), "
                                               rf"and its limit was .*; 1 still alive \(process {stranger.pid}\)\. A session without a program that carries the job's mark is not touched")
                self.locks().release("sim-a")

    def test_the_record_keeps_new_fields_only_as_words(self) -> None:
        self.left_behind()
        for odd in ({"boot": 1}, {"session_started": 7}):
            with self.subTest(odd=odd):
                before = (self.root / "locks/holders.json").read_text()
                self.edited(**odd)
                with self.assertRaises(locks.LocksDamaged):
                    self.locks().read()
                (self.root / "locks/holders.json").write_text(before)


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Stopping(Machine):
    def family(self, mark: str = "sim-a") -> tuple[int, dict[str, int]]:
        """A session with three more programs: one in a process group of its own (as `timeout` makes one), one with an
        environment of its own, one that does not end when it is asked to."""
        (self.root / "family.py").write_text(
            "import json, os, signal, subprocess, sys, time\n"
            "sleeper = [sys.executable, '-c', 'import time; time.sleep(60)']\n"
            "deaf = [sys.executable, '-c', 'import signal, time; signal.signal(signal.SIGTERM, signal.SIG_IGN); print(1, flush=True); time.sleep(60)']\n"
            "last = subprocess.Popen(deaf, stdout=subprocess.PIPE)\n"
            "last.stdout.readline()\n"
            "found = {'group': subprocess.Popen(sleeper, process_group=0).pid, 'bare': subprocess.Popen(sleeper, env={}).pid, 'deaf': last.pid}\n"
            "open('family.tmp', 'w').write(json.dumps(found))\n"
            "os.replace('family.tmp', 'family.json')\n"
            "time.sleep(60)\n")
        first = subprocess.Popen([sys.executable, str(self.root / "family.py")], cwd=self.root, start_new_session=True, env=self.marked(mark))
        self.started.append(first)
        wait_until(self, (self.root / "family.json").exists)
        others = json.loads((self.root / "family.json").read_text())
        self.addCleanup(lambda: [os.kill(pid, signal.SIGKILL) for pid in others.values() if not gone(pid) and os.getsid(pid) == first.pid])
        return first.pid, others

    def test_every_program_of_the_session_is_reached_whatever_its_group(self) -> None:
        session, others = self.family()
        self.assertEqual({os.getsid(pid) for pid in others.values()}, {session})
        self.assertEqual(os.getpgid(others["group"]), others["group"])
        self.assertEqual(locks.job_of(others["bare"]), None)  # it is in a session with the job's programs, and so the job's
        locks.stop(session, "sim-a")
        self.assertEqual([name for name, pid in {**others, "first": session}.items() if not gone(pid)], [])

    def test_what_is_still_alive_afterwards_is_returned(self) -> None:
        session, others = self.family(mark="")
        self.assertEqual(sorted(locks.stop(session, "sim-a")), sorted([session, *others.values()]))  # nothing says it is the job's
        self.assertEqual([gone(pid) for pid in (session, *others.values())], [False] * 4)
        self.assertEqual(locks.stop(session, "sim-a", ours=True), [])

    def test_no_signal_to_what_is_not_a_jobs_session(self) -> None:
        """Every program passes for the job's here, and signals are written down in place of being sent."""
        sent = []
        note = lambda *words: sent.append(words)  # noqa: E731
        with (mock.patch.object(locks, "job_of", lambda pid: "sim-a"), mock.patch.object(locks.os, "kill", note), mock.patch.object(locks.os, "killpg", note),
              mock.patch.object(locks.signal, "pidfd_send_signal", note), mock.patch.object(locks.time, "sleep", lambda seconds: None)):
            for session in (0, 1, -1, -7, None, True, "12", 12.0):
                with self.subTest(session=session):
                    self.assertEqual((locks.stop(session, "sim-a", ours=True), sent), ([], []))
            own = locks.stop(os.getsid(0), "sim-a", ours=True)  # its own session: refused, and said to be alive
            self.assertTrue(os.getpid() in own or os.getsid(0) == 0)  # 0: it began outside this process namespace
            with mock.patch.object(locks.os, "getsid", lambda pid: 2 ** 22 + 9):  # its own group, when its session is another
                locks.stop(os.getpgrp(), "sim-a", ours=True)
            for pid in (1, os.getpid()):  # neither process 1 nor this one, whatever session it is said to be in
                locks.signalled(pid, locks.started(pid), os.getsid(pid), signal.SIGTERM)
        self.assertEqual(sent, [])

    def test_a_number_that_was_given_out_again_since_the_look_is_not_signalled(self) -> None:
        stranger, other = self.process(session=True), self.process(session=True)
        since = locks.started(stranger.pid)
        locks.signalled(stranger.pid, str(int(since) - 1), stranger.pid, signal.SIGKILL)  # looked at: a process that started before this one
        locks.signalled(stranger.pid, since, other.pid, signal.SIGKILL)  # and one of another session
        locks.signalled(stranger.pid, None, stranger.pid, signal.SIGKILL)  # and one that had ended by then
        time.sleep(0.3)
        self.assertEqual((stranger.poll(), other.poll()), (None, None))

        def ends_and_is_followed(pid: int) -> int:  # the number's process ends after the look: the handle stays with the one that ended
            stranger.kill()
            stranger.wait()
            return session
        session, real, reached = stranger.pid, signal.pidfd_send_signal, []

        def send(handle: int, sign: int) -> None:
            try:
                real(handle, sign)
                reached.append(sign)
            except ProcessLookupError:
                reached.append("nobody")
                raise
        with mock.patch.object(locks, "session_of", ends_and_is_followed), mock.patch.object(locks.signal, "pidfd_send_signal", send):
            locks.signalled(stranger.pid, since, session, signal.SIGKILL)
        self.assertEqual(reached, ["nobody"])


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Busy(Machine):
    def test_an_emulator_on_this_checkouts_rom(self) -> None:
        self.assertEqual(locks.busy(self.one), "")
        emulator = self.process("-l", "0", str(self.one / "agents/runs/sim-0/game.gba"), name="mgba-qt")
        self.assertEqual(locks.busy(self.one), f"no build now: an emulator (process {emulator.pid}) plays {self.one}/agents/runs/sim-0/game.gba. "
                                               f"A rebuild would change the game under it. Wait for its job, or stop that job.")
        self.assertEqual(locks.busy(self.two), "")  # another checkout's build is its own

    def test_however_the_emulator_names_the_game(self) -> None:
        (self.one / "app").mkdir()
        (self.one / "agents/runs/sim-0").mkdir()
        link = self.root / "link-to-one"
        link.symlink_to(self.one)
        cases = {"the built ROM itself": dict(words=[str(self.one / "app/pokeemerald.gba")]),
                 "a path from the checkout": dict(words=["agents/runs/sim-0/game.gba"], cwd=self.one),
                 "a path from the run folder": dict(words=["-l", "0", "game.gba"], cwd=self.one / "agents/runs/sim-0"),
                 "through a link to the checkout": dict(words=[str(link / "agents/runs/sim-0/game.gba")])}
        for case, how in cases.items():
            with self.subTest(case=case):
                emulator = self.process(*how["words"], name="mgba-qt", cwd=how.get("cwd"))
                self.assertIn(f"no build now: an emulator (process {emulator.pid}) plays {self.one}/", locks.busy(self.one))
                self.assertIn(f"(process {emulator.pid})", locks.busy(link))  # asked through the link, too
                self.assertEqual(locks.busy(self.two), "")
                emulator.kill()
                emulator.wait()
        self.assertEqual(locks.busy(self.one), "")
        elsewhere = self.process(str(self.root / "elsewhere/app/pokeemerald.gba"), "game.gba", name="mgba-qt", cwd=self.root)
        self.assertEqual(locks.busy(self.one), "")  # another folder's ROM
        elsewhere.kill()

    def test_a_tool_run_by_hand_between_two_of_its_emulators(self) -> None:
        for tool in ("agents/sim/sim.py", "tests/play/story_check.py", "agents/players/playthrough.py"):
            with self.subTest(tool=tool):
                running = self.process("-j", "4", name=f"one/{tool}", cwd=self.one, script=tool)
                self.assertEqual(locks.busy(self.one), f"no build now: {tool} runs in this checkout (process {running.pid}) and plays its ROM, also between two of its "
                                                       f"emulators. Wait for it, or stop it.")
                self.assertEqual(locks.busy(self.two), "")
                running.kill()
                running.wait()
        other = self.process(name="one/agents/orchestrator/aggregate.py", cwd=self.one, script="agents/orchestrator/aggregate.py")  # not a tool that plays
        self.assertEqual(locks.busy(self.one), "")
        other.kill()

    def test_a_job_between_two_of_its_emulators(self) -> None:
        self.take("sim-a", "sim-share", self.one)
        self.assertRegex(locks.busy(self.one), r"no build now: the job sim-a \(sim-share, process \d+, since .*\) plays this checkout's ROM, also between two of its emulators")
        self.assertEqual(locks.busy(self.two), "")
        self.locks().release("sim-a")
        self.take("thinking", "research", self.one)  # a job without emulators does not stop a build
        self.assertEqual(locks.busy(self.one), "")

    def test_the_command_and_its_own_faults(self) -> None:
        tool = [sys.executable, str(HERE.parent / "locks.py"), "busy", "--checkout"]
        quiet = subprocess.run([*tool, str(self.one)], capture_output=True, text=True)
        self.assertEqual((quiet.returncode, quiet.stdout, quiet.stderr), (0, "", ""))
        self.process(str(self.one / "agents/runs/story-fire/game.gba"), name="mgba-qt")
        found = subprocess.run([*tool, str(self.one)], capture_output=True, text=True)
        self.assertEqual((found.returncode, found.stdout.count("\n"), found.stdout[:13]), (1, 1, "no build now:"))
        (self.root / "locks/holders.json").write_text("[half")  # the locks cannot be read: the programs are still looked at, the build is
        unread = subprocess.run([*tool, str(self.two)], capture_output=True, text=True)  # not stopped, and it is said
        self.assertEqual((unread.returncode, unread.stdout), (0, ""))
        self.assertIn("locks.py busy: the locks could not be read (", unread.stderr)
        self.assertEqual(subprocess.run([*tool, str(self.one)], capture_output=True, text=True).returncode, 1)


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Run(Machine):
    def tool(self, checkout: Path | None = None) -> Path:
        tool = (checkout or self.one) / "agents/orchestrator/locks.py"
        if not tool.exists():
            tool.parent.mkdir(parents=True, exist_ok=True)
            tool.write_text(of_a_made_up_machine(self.root))
            shutil.copy(HERE.parent / "conf.py", tool.parent / "conf.py")
        return tool

    def run_job(self, *words: str, checkout: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(self.tool(checkout)), "run", *words], capture_output=True, text=True, timeout=60)

    def start_job(self, *words: str) -> subprocess.Popen:
        job = subprocess.Popen([sys.executable, str(self.tool()), "run", *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.started.append(job)
        self.addCleanup(lambda: (job.stdout.close(), job.stderr.close()))
        return job

    def pid_in(self, file: Path) -> int:
        wait_until(self, lambda: file.exists() and file.read_text().strip().isdigit())
        return int(file.read_text())

    def settings(self, old: str, new: str) -> None:
        file = self.one / "agents/config/resources.yaml"
        self.assertEqual(file.read_text().count(old), 1)
        file.write_text(file.read_text().replace(old, new))

    def launcher(self, seconds: float) -> list[str]:
        """Like the players' launcher: starts a program of this checkout in a session of its own and returns at once."""
        player = self.one / "agents/players/playthrough.py"
        player.parent.mkdir(parents=True, exist_ok=True)
        player.write_text("import os, sys, time\nopen('player.pid', 'w').write(str(os.getpid()))\ntime.sleep(float(sys.argv[-1]))\n")
        return [sys.executable, "-c", f"import subprocess, sys; subprocess.Popen([sys.executable, 'agents/players/playthrough.py', '--tag', 'r6', '{seconds}'], start_new_session=True)"]

    def test_the_commands_exit_code_and_the_lock_while_it_runs(self) -> None:
        seen = self.one / "seen.txt"
        look = f"import subprocess, sys; open({str(seen)!r}, 'w').write(subprocess.run([sys.executable, 'agents/orchestrator/locks.py', 'status'], capture_output=True, text=True).stdout); sys.exit(7)"
        done = self.run_job("--job", "r6-tools", "--kind", "script-check", "--", sys.executable, "-c", look)  # a kind without emulators: real ones do not matter
        self.assertEqual((done.returncode, done.stderr), (7, ""))
        self.assertRegex(seen.read_text(), r"r6-tools \(script-check\): .*, in .*/one, since .*: running\n1 jobs hold locks; ")
        self.assertEqual(self.locks().read(), [])  # freed when the command ended

    def test_a_job_that_cannot_have_its_locks_ends_with_the_named_state(self) -> None:
        self.take("held", "sim-share", self.one)
        done = self.run_job("--job", "late", "--kind", "sim-share", "--wait", "0.02", "--", sys.executable, "-c", "open('ran.txt', 'w')")
        self.assertEqual(done.returncode, locks.LOCK_TIMEOUT)
        self.assertRegex(done.stderr, r"^lock-timeout: the job late waited \d+ s for its locks \(the limit is 1 s\) and gives up: the job held ")
        self.assertFalse((self.one / "ran.txt").exists())
        self.assertEqual([f["state"] for f in self.failures()], ["lock-timeout"])

    def test_a_run_inside_a_run_of_the_same_group_is_refused_and_not_waited_out(self) -> None:
        inner = [sys.executable, "agents/orchestrator/locks.py", "run", "--job", "inner", "--kind", "play-checks", "--wait", "0.1",
                 "--", sys.executable, "-c", "open('ran.txt', 'w')"]
        done = self.run_job("--job", "outer", "--kind", "play-checks", "--", *inner)
        self.assertEqual(done.returncode, locks.LOCK_TIMEOUT)
        self.assertRegex(done.stderr, r"^lock-timeout: the job inner is run from inside the job outer, .*waiting cannot help")
        self.assertFalse((self.one / "ran.txt").exists())
        self.assertEqual(self.locks().read(), [])

    def test_a_command_that_runs_too_long_is_stopped_with_what_it_started(self) -> None:
        settings = self.one / "agents/config/resources.yaml"
        text = settings.read_text()
        self.assertEqual(text.count("    groups: []\n    minutes: 60\n"), 1)  # the kind research, which takes no emulator
        settings.write_text(text.replace("    groups: []\n    minutes: 60\n", "    groups: []\n    minutes: 0.03\n"))
        child = self.one / "child.pid"
        spawn = (f"import subprocess, sys, time; p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); "
                 f"open({str(child)!r}, 'w').write(str(p.pid)); time.sleep(60)")
        script = self.one / "long.py"
        script.write_text(f"import time\nexec({spawn!r})\n")
        done = self.run_job("--job", "sheets", "--kind", "research", "--", sys.executable, "-c",
                            f"import os, subprocess, sys, time\nsubprocess.Popen([sys.executable, {str(script)!r}])\nopen('command.pid', 'w').write(str(os.getpid()))\ntime.sleep(60)")
        self.assertEqual(done.returncode, locks.TIMED_OUT)
        self.assertIn("timed-out: the job sheets ran longer than the 0.03 minutes a research may take; it is stopped", done.stderr)
        self.assertEqual(self.locks().read(), [])
        self.assertEqual([f["state"] for f in self.failures()], ["timed-out"])
        self.assertTrue(gone(self.pid_in(self.one / "command.pid")))  # the command, and
        if child.exists():                                            # what it had started by then
            wait_until(self, lambda: gone(int(child.read_text())))

    def test_a_run_that_is_asked_to_stop_stops_its_command_and_frees_its_locks(self) -> None:
        for sign in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
            with self.subTest(signal=sign.name):
                (self.one / "command.pid").unlink(missing_ok=True)
                job = self.start_job("--job", "long", "--kind", "script-check", "--", sys.executable, "-c",
                                     "import os, time\nopen('command.pid', 'w').write(str(os.getpid()))\ntime.sleep(60)")
                command = self.pid_in(self.one / "command.pid")
                self.assertEqual([h["job"] for h in self.locks().read()], ["long"])
                job.send_signal(sign)
                self.assertEqual(job.wait(timeout=20), 128 + sign)
                self.assertIn(f"stopped: the job long was asked to stop ({sign.name}); its command is stopped with it", job.stderr.read())
                self.assertTrue(gone(command))
                self.assertEqual(self.locks().read(), [])

    def test_a_run_that_is_killed_leaves_its_lock_held_while_its_command_runs(self) -> None:
        """SIGKILL cannot be answered. The command goes on; its lock is held, with the time by which it must end."""
        job = self.start_job("--job", "long", "--kind", "build", "--", sys.executable, "-c",
                             "import os, time\nopen('command.pid', 'w').write(str(os.getpid()))\ntime.sleep(60)")
        command = self.pid_in(self.one / "command.pid")
        job.kill()
        job.wait()
        (holder,) = self.locks().read()
        self.assertEqual(holder["session"], command)  # `run` wrote down what it started: without that the lock would look free now
        self.assertAlmostEqual(holder["until"], time.time() + 30 * 60, delta=60)  # a build may take thirty minutes; it takes no emulator, so real ones do not matter here
        self.assertIn(f"its `run` is gone and its command still runs (process {command})", self.locks().status()[0])
        late = self.run_job("--job", "next", "--kind", "build", "--wait", "0.01", "--", "true")
        self.assertEqual(late.returncode, locks.LOCK_TIMEOUT)
        os.kill(command, signal.SIGKILL)
        wait_until(self, lambda: gone(command))
        self.assertEqual(self.run_job("--job", "next", "--kind", "build", "--", "true").returncode, 0)

    def test_a_job_whose_command_leaves_a_program_running_lasts_until_that_program_ends(self) -> None:
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "1") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")
        job = self.start_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.launcher(2.5))
        player = self.pid_in(self.one / "player.pid")
        time.sleep(1.0)  # the launcher returned long ago; the game goes on
        self.assertIsNone(job.poll())
        self.assertEqual([h["job"] for h in self.locks().read()], ["r6-fire"])
        late = self.run_job("--job", "second", "--kind", "left-behind", "--wait", "0.005", "--", "true")
        self.assertEqual(late.returncode, locks.LOCK_TIMEOUT)
        self.assertEqual(job.wait(timeout=20), 0)
        self.assertTrue(gone(player))  # it ended by itself, and only then was the job over
        self.assertEqual(self.locks().read(), [])

    def test_a_program_is_not_missed_however_fast_its_launcher_returns(self) -> None:
        """The players' own way: a shell puts `setsid nohup PROGRAM` in the background and is gone while that is still a
        shell. Twenty starts, every other one with a shell that takes longer than the looks that find nothing (QUIET_LOOKS)
        do together, and in each the program ends by itself."""
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "1") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.05\n")
        (self.one / "agents/players").mkdir(parents=True)
        (self.one / "agents/players/playthrough.py").write_text("import sys, time\ntime.sleep(0.2)\nopen(sys.argv[1], 'w').write('to its end')\n")
        launch = "setsid nohup \"$0\" agents/players/playthrough.py \"$1\" > /dev/null 2>&1 < /dev/null &"
        slowly = "{ sleep 0.6; exec " + launch.removesuffix(" &") + "; } > /dev/null 2>&1 &"
        lost = []
        for start in range(20):
            done = self.run_job("--job", "r6-fire", "--kind", "left-behind", "--", "sh", "-c", slowly if start % 2 else launch, sys.executable, f"ended-{start}")
            self.assertEqual((done.returncode, done.stderr), (0, ""))
            lost += [] if (self.one / f"ended-{start}").exists() else [start]
        self.assertEqual(lost, [])

    def test_a_shell_that_a_job_leaves_does_not_hold_it_for_long(self) -> None:
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "1") + "retired_profiles:")
        with mock.patch.object(locks, "STARTING_SECONDS", 1):
            began = time.monotonic()
            code = locks.run("r6-fire", "left-behind", ["sh", "-c", "setsid sh -c 'echo $$ > shell.pid; sleep 60; true' > /dev/null 2>&1 &"], root=self.one)
            took = time.monotonic() - began
        self.assertEqual(code, 0)
        self.assertGreater(took, 1)
        self.assertLess(took, 10)
        self.assertTrue(gone(self.pid_in(self.one / "shell.pid")))  # and it does not outlive the job

    def test_what_a_command_leaves_in_its_session_ends_with_the_job(self) -> None:
        """Also a program in a process group of its own with no environment: `run` knows the session is its command's."""
        left = ("import subprocess, sys; p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'], process_group=0, env={}); "
                "open('left.pid', 'w').write(str(p.pid)); sys.exit(4)")
        done = self.run_job("--job", "r6-tools", "--kind", "script-check", "--", sys.executable, "-c", left)
        self.assertEqual((done.returncode, done.stderr), (4, ""))
        self.assertTrue(gone(self.pid_in(self.one / "left.pid")))
        self.assertEqual(self.locks().read(), [])

    def quietly(self, *command: str, kind: str = "script-check") -> tuple[int, list[str]]:
        """locks.run in this process: its exit code and the lines it prints."""
        said, real = io.StringIO(), subprocess.Popen

        def kept(*words, **more) -> subprocess.Popen:  # a command `run` could not stop is waited for by end_all, not dropped while it runs
            self.started.append(real(*words, **more))
            return self.started[-1]
        with contextlib.redirect_stderr(said), mock.patch.object(locks.subprocess, "Popen", kept):
            code = locks.run("r6-tools", kind, list(command), root=self.one)
        return code, said.getvalue().splitlines()

    def test_the_lock_stays_held_while_something_could_not_be_stopped(self) -> None:
        """Shown with a kernel that has no handles for processes: nothing is signalled by its bare number."""
        self.settings("    cores: 1\n    groups: []\n    minutes: 60\n", "    cores: 1\n    groups: [pictures]\n    minutes: 0.01\n")
        sleeper = "import os, time; open('command.pid', 'w').write(str(os.getpid())); time.sleep(60)"
        with mock.patch.object(locks.os, "pidfd_open", side_effect=OSError(errno.ENOSYS, "Function not implemented")):
            code, said = self.quietly(sys.executable, "-c", sleeper, kind="research")
        command = self.pid_in(self.one / "command.pid")
        self.addCleanup(lambda: gone(command) or os.kill(command, signal.SIGKILL))
        self.assertEqual((code, len(said)), (locks.TIMED_OUT, 2))
        self.assertEqual(said[1], f"the job r6-tools is over, and of its programs 1 still alive (process {command})")
        self.assertIn(f"its `run` is gone and its command still runs (process {command})", self.locks().status()[0])  # also while this process goes on
        os.kill(command, signal.SIGKILL)
        wait_until(self, lambda: gone(command))
        self.assertIn("gone (the next job takes over)", self.locks().status()[0])

    def test_a_holders_file_damaged_after_the_command_was_started(self) -> None:
        real = locks.Locks.bind
        for command, code, fate in (("import time; time.sleep(60)", 2, "was stopped"), ("raise SystemExit(5)", 5, "ran and ended with exit code 5")):
            with self.subTest(fate=fate):
                children = []

                def bind(self_, job: str, session: int, until: float | None = None) -> None:
                    children.append(session)
                    if code == 5:
                        wait_until(self, lambda: gone(session))
                    (self_.where / "holders.json").write_text("[half")
                    real(self_, job, session, until)
                with mock.patch.object(locks.Locks, "bind", bind):
                    got, said = self.quietly(sys.executable, "-c", command)
                self.assertEqual((got, len(said)), (code, 1), said)
                self.assertRegex(said[0], r"^no locks: the command of the job r6-tools was started, then the locks could not be written: .*holders\.json cannot be read as the list .*"
                                          rf"\. The command {fate}$")
                self.assertTrue(gone(children[0]))
                self.assertEqual((self.root / "locks/holders.json").read_text(), "[half")
                (self.root / "locks/holders.json").unlink()

    def full_disk(self, *writes: int):
        """The holders file cannot be written at these of `run`'s writes (0: it takes the locks, 1: it records the session, 2: it frees them)."""
        real, count = locks.Locks.write, iter(range(9))

        def write(self_, holders: list[dict]) -> None:
            if next(count) in writes:
                raise OSError(errno.ENOSPC, "No space left on device")
            real(self_, holders)
        return mock.patch.object(locks.Locks, "write", write)

    def test_a_full_disk_when_the_locks_are_freed_does_not_hide_that_the_command_ran(self) -> None:
        with self.full_disk(2):
            code, said = self.quietly(sys.executable, "-c", "open('ran.txt', 'w'); raise SystemExit(7)")
        self.assertEqual((code, said), (7, ["the locks of the job r6-tools could not be freed: [Errno 28] No space left on device. Its command ran and ended with exit code 7"]))
        self.assertTrue((self.one / "ran.txt").exists())

    def test_a_full_disk_right_after_the_start_is_not_a_command_that_could_not_start(self) -> None:
        with self.full_disk(1):
            code, said = self.quietly(sys.executable, "-c", "import time; time.sleep(60)")
        self.assertEqual((code, said), (2, ["no locks: the command of the job r6-tools was started, then the locks could not be written: [Errno 28] No space left on device. The command was stopped"]))
        self.assertEqual(self.locks().read(), [])
        with mock.patch.object(locks.Locks, "failure", side_effect=OSError(errno.ENOSPC, "No space left on device")):
            self.settings("    minutes: 60\n    retries: 0\n    needs_model: true\n", "    minutes: 0.01\n    retries: 0\n    needs_model: true\n")
            code, said = self.quietly(sys.executable, "-c", "import time; time.sleep(60)", kind="research")
        self.assertEqual((code, said[1:]), (locks.TIMED_OUT, ["failures.jsonl does not have that: [Errno 28] No space left on device"]))
        self.assertEqual(self.locks().read(), [])
        code, said = self.quietly("no-such-program")
        self.assertEqual((code, len(said)), (127, 1))
        self.assertRegex(said[0], "^the command could not be started: ")

    def test_a_program_left_running_past_the_limit_is_stopped(self) -> None:
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "0.03") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")
        job = self.start_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.launcher(60))
        self.assertEqual(job.wait(timeout=30), locks.TIMED_OUT)
        self.assertTrue(gone(self.pid_in(self.one / "player.pid")))
        self.assertEqual(self.locks().read(), [])

    def test_a_killed_run_of_such_a_job_holds_its_lock_while_the_program_runs(self) -> None:
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "1") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")
        job = self.start_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.launcher(60))
        player = self.pid_in(self.one / "player.pid")
        time.sleep(0.5)
        job.kill()
        job.wait()
        self.assertIn(f"its `run` is gone and what its command left behind still runs (process {player})", self.locks().status()[0])
        self.assertEqual(self.run_job("--job", "second", "--kind", "left-behind", "--wait", "0.005", "--", "true").returncode, locks.LOCK_TIMEOUT)
        os.kill(player, signal.SIGKILL)

    def test_what_the_job_did_not_start_is_neither_waited_for_nor_stopped(self) -> None:
        """What got past the second version: a `tail` on the players' file, or a players line started by hand, held the job to its limit and was then killed."""
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "0.03") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")
        self.launcher(0)  # writes the stand-in players' program
        plain = {name: value for name, value in os.environ.items() if name != "MONOTYPE_JOB"}  # these tests are themselves run as a job by the push gate
        by_hand = [subprocess.Popen(words, cwd=self.one, start_new_session=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for words, env in (
            (["tail", "-f", "agents/players/playthrough.py"], plain),                                          # names the file, runs nothing of it
            ([sys.executable, "agents/players/playthrough.py", "60"], plain),                                   # the program itself, started by a person
            ([sys.executable, "agents/players/playthrough.py", "60"], {**plain, "MONOTYPE_JOB": "another"}),  # another job's
            (["tail", "-f", "agents/players/playthrough.py"], {**plain, "MONOTYPE_JOB": "r6-fire"}))]         # this job's mark, and no interpreter of it
        self.started += by_hand
        wait_until(self, lambda: len(locks.detached(self.one, ["agents/players/playthrough.py"], "another")) == 1)
        began = time.monotonic()
        done = self.run_job("--job", "r6-fire", "--kind", "left-behind", "--", "sh", "-c", "exit 3")
        self.assertEqual((done.returncode, done.stderr), (3, ""))  # its own exit code, and at once: not the limit's
        self.assertLess(time.monotonic() - began, 1.5)
        self.assertEqual([process.poll() for process in by_hand], [None] * 4)  # all four still run
        self.assertEqual(self.locks().read(), [])
        self.assertEqual((locks.job_of(by_hand[2].pid), locks.job_of(by_hand[0].pid), locks.job_of(2 ** 22 + 7)), ("another", None, None))

    def test_a_holder_with_odd_entries_is_a_damaged_file(self) -> None:
        self.take("sim-a", "sim-share", holder=self.process())
        file = self.locks().where / "holders.json"
        good = json.loads(file.read_text())
        for odd in ({"detached": [1]}, {"detached": "x"}, {"until": True}, {"emulators": "1"}):
            with self.subTest(odd=odd):
                file.write_text(json.dumps([{**good[0], **odd}]))
                with self.assertRaises(locks.LocksDamaged):
                    self.locks().read()
                self.assertEqual(self.run_job("--job", "x", "--kind", "sim-share", "--", "true").returncode, 2)

    def test_the_message_for_a_damaged_holders_file_names_a_command_that_lists_who_is_there(self) -> None:
        """`status` shows no holder then, so the message itself says how to look. What it names is run here as it stands."""
        job = self.start_job("--job", "long", "--kind", "script-check", "--", sys.executable, "-c",
                             "import os, time\nopen('command.pid', 'w').write(str(os.getpid()))\ntime.sleep(60)")
        command = self.pid_in(self.one / "command.pid")
        self.addCleanup(lambda: gone(command) or os.kill(command, signal.SIGKILL))
        # the command can run before `run` has recorded it (bind); damaged before that, the file makes `run` stop the command
        wait_until(self, lambda: any(h["job"] == "long" and h["until"] is not None for h in self.locks().read()), 5)
        (self.locks().where / "holders.json").write_text("[half")

        def listed(message: str) -> set[int]:
            (line,) = [part for part in message.split("`")[1::2] if part.startswith("grep ")]
            found = subprocess.run(["sh", "-c", line], capture_output=True, text=True, timeout=60).stdout
            return {int(entry.split("/")[2]) for entry in found.splitlines()}

        said = subprocess.run([sys.executable, str(self.tool()), "status"], capture_output=True, text=True, timeout=60)
        self.assertEqual(said.returncode, 2)
        self.assertIn("delete it only when nothing that `locks.py status` could not show you is running, and never while", said.stderr)
        self.assertLessEqual({job.pid, command}, listed(said.stderr))
        job.kill()  # a `run` that was killed: what its command left running is still listed
        job.wait()
        self.assertIn(command, listed(said.stderr))

    def end_later(self, pid: int) -> None:
        """A program the test started through another one, whose number it read from it: ended after the test, if it is still the same."""
        since = locks.started(pid)
        self.addCleanup(lambda: since and locks.started(pid) == since and not gone(pid) and os.kill(pid, signal.SIGKILL))

    def players(self) -> None:
        """The kind like the players', looked at often."""
        self.settings("retired_profiles:", MADE_UP_KIND.replace("MINUTES", "1") + "retired_profiles:")
        self.settings("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")

    def leaving(self, stays: float = 0, env: str = "None", words: str = "[sys.executable, '-c', 'import time; time.sleep(60)']") -> list[str]:
        """The players' launcher, whose program starts one of its own that is in no list (`left.pid`), in its own session, and
        ends after `stays` seconds. `env`: that one's environment, and `words`: its command line, both as Python."""
        command = self.launcher(stays)
        (self.one / "agents/players/playthrough.py").write_text(
            "import os, subprocess, sys, time\n"
            f"left = subprocess.Popen({words}, env={env}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n"
            "open('left.pid', 'w').write(str(left.pid))\n"
            "open('player.pid', 'w').write(str(os.getpid()))\n"
            "time.sleep(float(sys.argv[-1]))\n")
        return command

    def test_a_full_disk_at_the_first_write_is_one_line_and_nothing_is_started(self) -> None:
        line = "no locks: the locks of the job r6-tools could not be taken: [Errno 28] No space left on device. Its command was not started"
        full = OSError(errno.ENOSPC, "No space left on device")
        for case, disk in (("no write", self.full_disk(0)), ("half a write", mock.patch.object(locks.os, "replace", side_effect=full))):
            with self.subTest(case=case):
                with disk:
                    code, said = self.quietly(sys.executable, "-c", "open('ran.txt', 'w')")
                self.assertEqual((code, said), (2, [line]))
                self.assertFalse((self.one / "ran.txt").exists())
                self.assertEqual(self.locks().read(), [])
                self.assertEqual(list((self.root / "locks").glob("*.tmp")), [])
        (self.root / "not-a-folder").write_text("")
        with mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(self.root / "not-a-folder")}):
            done = self.run_job("--job", "r6-tools", "--kind", "script-check", "--", sys.executable, "-c", "open('ran.txt', 'w')")
        self.assertEqual((done.returncode, done.stderr.count("\n")), (2, 1), done.stderr)
        self.assertRegex(done.stderr, "^no locks: the locks of the job r6-tools could not be taken: .* Its command was not started$")
        self.assertFalse((self.one / "ran.txt").exists())

    def test_a_log_of_failures_that_cannot_be_written_changes_no_state(self) -> None:
        command = self.left_behind()
        full = mock.patch.object(locks.Locks, "failure", side_effect=OSError(errno.ENOSPC, "No space left on device"))
        line = "failures.jsonl does not have that: [Errno 28] No space left on device"
        said = io.StringIO()
        with full, contextlib.redirect_stderr(said):  # within the limit of what was left
            code = locks.run("late", "sim-share", [sys.executable, "-c", "open('ran.txt', 'w')"], wait_minutes=0, root=self.one)
        self.assertEqual((code, said.getvalue().splitlines()[0]), (locks.LOCK_TIMEOUT, line))
        self.assertRegex(said.getvalue().splitlines()[1], "^lock-timeout: the job late waited ")
        self.assertFalse((self.one / "ran.txt").exists())
        self.clock.now += 601
        with full:
            self.take("sim-b", "sim-share")  # past the limit: what was left is stopped, and the lock taken over, as with a log
        self.assertEqual(self.said[0], line)
        self.assertRegex(self.said[1], "^stopped what was left of the job sim-a")
        self.assertIsNotNone(command.wait(timeout=10))

    def test_a_command_that_could_not_be_recorded_or_stopped_holds_its_lock(self) -> None:
        """Two faults at once: the write of the session fails, and nothing can be signalled. With a third, the write of the
        holder that is left fails too, and that is said."""
        self.settings("    cores: 1\n    groups: []\n    minutes: 60\n", "    cores: 1\n    groups: [pictures]\n    minutes: 0.01\n")
        sleeper = "import os, sys, time; open(sys.argv[1], 'w').write(str(os.getpid())); time.sleep(60)"
        unsignalled = mock.patch.object(locks.os, "pidfd_open", side_effect=OSError(errno.ENOSYS, "Function not implemented"))
        for writes, held in (((1,), True), ((1, 2), False)):
            with self.subTest(writes=writes):
                name = f"command-{len(writes)}.pid"
                with unsignalled, self.full_disk(*writes):
                    code, said = self.quietly(sys.executable, "-c", sleeper, name, kind="research")
                command = self.pid_in(self.one / name)
                self.end_later(command)
                self.assertEqual(code, 2)
                self.assertEqual(said[:2], [f"the job r6-tools is over, and of its programs 1 still alive (process {command})",
                                            "no locks: the command of the job r6-tools was started, then the locks could not be written: [Errno 28] No space left on device. "
                                            f"The command could not be stopped, and of the job's programs 1 still alive (process {command})"])
                if held:
                    self.assertEqual(len(said), 2)
                    (holder,) = self.locks().read()
                    self.assertEqual((holder["session"], holder["session_started"]), (command, locks.started(command)))
                    self.assertIn(f"its `run` is gone and its command still runs (process {command})", self.locks().status()[0])
                    with self.assertRaisesRegex(locks.LockTimeout, "the job r6-tools .* holds the run folders of pictures"):
                        self.take("next", "research")  # no limit was written down: nothing is stopped by this one either
                    self.assertFalse(gone(command))
                else:
                    self.assertEqual(said[2:], ["the record of the job r6-tools could not be written either ([Errno 28] No space left on device): it does not name the command's session, "
                                                f"so the locks may read as free once this `run` has ended, while 1 still alive (process {command})"])
                os.kill(command, signal.SIGKILL)
                wait_until(self, lambda: gone(command))
                self.locks().release("r6-tools")

    def test_a_shell_that_names_another_lock_folder_is_not_the_jobs(self) -> None:
        here, other = str(self.root / "locks"), str(self.root / "other-locks")

        def shell(**names: str) -> int:
            env = {name: value for name, value in self.marked("r6-fire").items() if name != "MONOTYPE_LOCKS"}
            process = subprocess.Popen(["sh", "-c", "sleep 60; true"], cwd=self.one, start_new_session=True, env={**env, **names})
            self.started.append(process)
            self.addCleanup(lambda: process.poll() is None and os.killpg(process.pid, signal.SIGKILL))  # a session and group of its own
            wait_until(self, lambda: (Path("/proc") / str(process.pid) / "cmdline").read_bytes().startswith(b"sh\0"))
            return process
        foreign = {"another folder, as an older `run` passed it on": shell(MONOTYPE_LOCKS=other),
                   "another folder by the mark of its `run`": shell(MONOTYPE_JOB_LOCKS=other),
                   "no folder named: the default one, which this is not": shell()}
        own = {"the mark of its `run`, its own locks moved": shell(MONOTYPE_JOB_LOCKS=here, MONOTYPE_LOCKS=other),
               "an older `run`, which passed the folder on": shell(MONOTYPE_LOCKS=here),
               "a folder named from the program's own": shell(MONOTYPE_LOCKS="../locks")}
        self.assertEqual(sorted(locks.starting("r6-fire")), sorted(process.pid for process in own.values()))
        with mock.patch.dict(os.environ, {"HOME": str(self.root / "home")}):  # this script uses the default folder now
            del os.environ["MONOTYPE_LOCKS"]
            self.assertEqual(locks.starting("r6-fire"), [foreign["no folder named: the default one, which this is not"].pid])
        for process in own.values():
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
        self.players()
        done = self.run_job("--job", "r6-fire", "--kind", "left-behind", "--", "sh", "-c", "echo \"$MONOTYPE_JOB_LOCKS\" > named.txt; exit 3")
        self.assertEqual((done.returncode, done.stderr), (3, ""))
        self.assertEqual((self.one / "named.txt").read_text(), here + "\n")
        self.assertEqual({case: process.poll() for case, process in foreign.items()}, dict.fromkeys(foreign))  # not waited for, not stopped

    def test_a_jobs_own_folder_decides_also_inside_another_job(self) -> None:
        """A `run` of an older version passes only MONOTYPE_LOCKS on: inside a newer job, that job's mark stays beside it."""
        env = {**self.marked("r6-fire"), "MONOTYPE_LOCKS": str(self.root / "locks"), "MONOTYPE_JOB_LOCKS": str(self.root / "outer-locks")}
        shell = subprocess.Popen(["sh", "-c", "sleep 60; true"], cwd=self.one, start_new_session=True, env=env)
        self.started.append(shell)
        self.addCleanup(lambda: shell.poll() is None and os.killpg(shell.pid, signal.SIGKILL))
        wait_until(self, lambda: (Path("/proc") / str(shell.pid) / "cmdline").read_bytes().startswith(b"sh\0"))
        self.assertEqual(locks.starting("r6-fire"), [shell.pid])

    def test_the_line_for_locks_that_cannot_be_written_names_what_is_still_alive(self) -> None:
        """A players job whose program cannot be stopped: the launcher ended by itself, or was stopped."""
        self.players()
        real_signal = locks.signalled
        for stays, fate in ((False, "ran and ended with exit code 0"), (True, "has ended")):
            with self.subTest(fate=fate):
                (self.one / "player.pid").unlink(missing_ok=True)
                player: list[int] = []
                command = self.launcher(60)
                if stays:
                    command[-1] += "; import time; time.sleep(60)"

                def bind(self_, job: str, session: int, until: float | None = None) -> None:
                    player.append(self.pid_in(self.one / "player.pid"))
                    self.end_later(player[0])
                    if not stays:
                        wait_until(self, lambda: gone(session))
                    raise OSError(errno.ENOSPC, "No space left on device")

                def signalled(pid: int, since: str | None, session: int, sign: int) -> None:
                    if pid not in player:
                        real_signal(pid, since, session, sign)
                with mock.patch.object(locks.Locks, "bind", bind), mock.patch.object(locks, "signalled", signalled):
                    code, said = self.quietly(*command, kind="left-behind")
                self.assertEqual((code, said), (2, [f"the job r6-tools is over, and of its programs 1 still alive (process {player[0]})",
                                                    "no locks: the command of the job r6-tools was started, then the locks could not be written: [Errno 28] No space left on device. "
                                                    f"The command {fate}, and of the job's programs 1 still alive (process {player[0]})"]))
                self.assertIn(f"its `run` is gone and what its command left behind still runs (process {player[0]})", self.locks().status()[0])
                os.kill(player[0], signal.SIGKILL)
                wait_until(self, lambda: gone(player[0]))
                self.locks().release("r6-tools")

    def test_what_a_player_leaves_in_its_session_holds_the_lock_and_is_not_stopped(self) -> None:
        self.players()
        done = self.run_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.leaving())
        left = self.pid_in(self.one / "left.pid")
        self.end_later(left)
        self.assertEqual((done.returncode, done.stderr), (0, f"the job r6-fire is over, and of its programs 1 still alive (process {left})\n"))
        self.assertFalse(gone(left))
        self.assertIn(f"its `run` is gone and what its command left behind still runs (process {left})", self.locks().status()[0])
        self.assertEqual(self.run_job("--job", "second", "--kind", "left-behind", "--wait", "0.005", "--", "true").returncode, locks.LOCK_TIMEOUT)
        os.kill(left, signal.SIGKILL)
        wait_until(self, lambda: gone(left))
        after = self.run_job("--job", "second", "--kind", "left-behind", "--", "true")
        self.assertEqual(after.returncode, 0)
        self.assertRegex(after.stderr, "^took over from the job r6-fire ")

    def test_a_holder_kept_for_what_outlived_a_session_keeps_the_commands_session(self) -> None:
        """`run` gives no session then, since none of its command's programs is left: the one it recorded stays."""
        self.players()
        code, said = self.quietly(*self.leaving(), kind="left-behind")
        command, left = self.started[-1].pid, self.pid_in(self.one / "left.pid")
        self.end_later(left)
        self.assertEqual((code, said), (0, [f"the job r6-tools is over, and of its programs 1 still alive (process {left})"]))
        (holder,) = self.locks().read()
        self.assertEqual((holder["started"], holder["session"], bool(holder["session_started"])), ("ended", command, True))

    def test_after_a_killed_run_what_a_player_left_holds_the_lock_past_the_limit(self) -> None:
        self.players()
        job = self.start_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.leaving(stays=60))
        player, left = self.pid_in(self.one / "player.pid"), self.pid_in(self.one / "left.pid")
        self.end_later(player)
        self.end_later(left)
        wait_until(self, lambda: self.locks().read()[0]["until"] is not None)
        job.kill()
        job.wait()
        os.kill(player, signal.SIGKILL)  # the listed program ends; what it started goes on in its session
        wait_until(self, lambda: gone(player))
        self.assertIn(f"its `run` is gone and what its command left behind still runs (process {left})", self.locks().status()[0])
        self.clock.now = self.locks().read()[0]["until"] + 1
        with self.assertRaisesRegex(locks.LockTimeout, "the job r6-fire .* holds the run folders of players"):
            self.take("second", "left-behind")
        self.assertEqual(len(self.said), 1)
        self.assertRegex(self.said[0], rf"^nothing was tried to stop what is left of the job r6-fire \(left-behind\): .*; 1 still alive \(process {left}\)\. "
                                       r"What outlived the first program of its session is not stopped for that alone, and holds the locks until it ends$")
        self.assertFalse(gone(left))

    def test_after_a_killed_run_a_shell_a_player_left_is_not_stopped_at_the_limit(self) -> None:
        """A shell is what `starting` finds: where nothing but what outlived the player holds, it is not stopped either."""
        self.players()
        job = self.start_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.leaving(stays=60, words="['sh', '-c', 'sleep 60 & echo $! > under.pid; wait']"))
        player, shell, under = (self.pid_in(self.one / name) for name in ("player.pid", "left.pid", "under.pid"))
        for pid in (player, shell, under):
            self.end_later(pid)
        wait_until(self, lambda: self.locks().read()[0]["until"] is not None)
        job.kill()
        job.wait()
        os.kill(player, signal.SIGKILL)
        wait_until(self, lambda: gone(player))
        self.assertEqual(locks.starting("r6-fire"), [shell])
        self.clock.now = self.locks().read()[0]["until"] + 1
        with self.assertRaisesRegex(locks.LockTimeout, "the job r6-fire .* holds the run folders of players"):
            self.take("second", "left-behind")
        self.assertEqual((gone(shell), gone(under)), (False, False))
        self.assertEqual(len(self.said), 1)
        self.assertRegex(self.said[0], r"^nothing was tried to stop what is left of the job r6-fire \(left-behind\): .*; 2 still alive ")

    def test_what_a_player_leaves_without_the_mark_of_this_folder_is_not_counted(self) -> None:
        """As before: without the proof a session is not the job's."""
        self.players()
        elsewhere = "{**{k: v for k, v in os.environ.items() if k != 'MONOTYPE_JOB_LOCKS'}, 'MONOTYPE_LOCKS': 'elsewhere'}"
        for env in ("{}", elsewhere):
            with self.subTest(env=env):
                (self.one / "left.pid").unlink(missing_ok=True)
                done = self.run_job("--job", "r6-fire", "--kind", "left-behind", "--", *self.leaving(env=env))
                left = self.pid_in(self.one / "left.pid")
                self.end_later(left)
                self.assertEqual((done.returncode, done.stderr), (0, ""))
                self.assertFalse(gone(left))
                self.assertEqual(self.locks().read(), [])

    def test_a_session_number_whose_new_first_program_has_ended_holds_and_is_not_stopped(self) -> None:
        """The limit that the opening text names: such a session cannot be told from what the command left."""
        stranger = subprocess.Popen(["sh", "-c", "sleep 60 > /dev/null & echo $!"], start_new_session=True, stdout=subprocess.PIPE, text=True, env=self.marked())
        self.started.append(stranger)
        sleeper = int(stranger.stdout.readline())
        self.end_later(sleeper)
        stranger.stdout.close()
        stranger.wait()
        self.assertEqual(os.getsid(sleeper), stranger.pid)
        self.take("sim-a", "sim-share")
        self.edited(started="ended", session=stranger.pid, session_started="1", until=self.clock.time() - 1)
        with self.assertRaisesRegex(locks.LockTimeout, "the job sim-a .* holds the run folders of sim"):
            self.take("sim-b", "sim-share")
        self.assertFalse(gone(sleeper))

    def test_no_command_and_an_unknown_kind(self) -> None:
        self.assertEqual(self.run_job("--job", "x", "--kind", "mining", "--", "true").returncode, 2)
        self.assertEqual(self.run_job("--job", "x", "--kind", "smoke").returncode, 2)
        self.assertEqual(self.locks().read(), [])


class Settings(unittest.TestCase):
    """agents/config/resources.yaml as it is in the repository."""

    def test_what_the_owner_set_and_what_must_agree(self) -> None:
        s = conf.load(REPO / "agents/config/resources.yaml")
        self.assertEqual((s["pool"]["slots"], s["pool"]["idle_simulator_slots"], s["pool"]["idle_simulator_allowed"]), (18, 2, False))
        # the owner's approval of Dec 30: script-only checks, with no end day (20:14 UTC; ten slots since the owner allowed more on Jan 1, 2027)
        covers = s["spending"]["covers"]
        self.assertEqual((s["spending"]["approved"], s["spending"]["marks"]), (True, [150000000, 300000000, 450000000]))
        self.assertEqual(sorted(covers["kinds"]), ["build", "gate-part", "play-checks", "script-check", "smoke", "story-check", "unit-tests"])
        self.assertEqual(set(covers["kinds"]) & {"targeted-play", "fleet-share", "fleet-check", "sim-share", "idle-sim"}, set())  # no players kind and no simulator kind
        self.assertEqual((covers["machines"], covers["until"]), (10, "no end day"))
        # and of Jan 2, 2027: one paid round, the play test of twenty games on three machines (TLS-331). It leaves with the play test
        (play,) = s["spending"]["rounds"]
        self.assertTrue(play.pop("owner_words").strip())
        self.assertEqual(play, {"round": "play20", "kinds": ["targeted-play", "fleet-share"], "machines": 3, "until": "2027-01-03T12:00:00Z", "approved_on": "2027-01-02"})
        # the owner's standing yes of Jan 1, 2027 (TLS-307), raised that day to ten (TLS-310): ten builders at once, in the ten machines of the checks
        builders = s["spending"]["builders"]
        self.assertEqual((builders["kinds"], builders["machines"], builders["until"], builders["approved_on"]), (["ticket-build"], covers["machines"], "no end day", "2027-01-01"))
        # the owner, Dec 30: "no automatic second try for paid jobs; a failed start comes back to me" (TLS-198): the two players kinds
        self.assertEqual((s["job_kinds"]["targeted-play"]["retries"], s["job_kinds"]["fleet-share"]["retries"]), (0, 0))
        self.assertEqual(s["priorities"], ["blocking-test", "ticket-test", "targeted-play", "balance-experiment", "full-fleet", "picture-inspection",
                                           "research", "idle-simulator"])
        self.assertEqual(s["retired_profiles"], ["combined_1", "combined_2"])
        self.assertGreater(s["locks"]["wait_minutes"], 0)
        for name, kind in s["job_kinds"].items():
            with self.subTest(kind=name):
                self.assertEqual(sorted(set(kind) - {"detached", "reads"}), ["commands", "commit", "cores", "emulators", "groups", "minutes", "needs_model", "priority", "retries"])
                self.assertIn(kind["commit"], ("any", "on dev"))
                if "reads" in kind:  # TLS-186: run_job.py takes no other word
                    self.assertEqual(kind["reads"], "everything")
                for entry in kind["commands"]:
                    self.assertEqual(sorted(entry), ["rest", "start"])
                for program in kind.get("detached", []):
                    self.assertTrue((REPO / program).is_file(), program)
                self.assertIn(kind["priority"], s["priorities"])
                self.assertTrue(set(kind["groups"]) <= set(s["groups"]))
                self.assertLessEqual(kind["emulators"], s["machine"]["emulators"])
                self.assertLessEqual(kind["cores"], s["machine"]["cores"])
                self.assertIs(type(kind["needs_model"]), bool)
                self.assertIn(kind["retries"], (0, 1))  # a second failure stops a job
        self.assertEqual([name for name, kind in s["job_kinds"].items() if kind["priority"] == "idle-simulator"], ["idle-sim"])
        self.assertEqual([name for name, kind in s["job_kinds"].items() if "reads" in kind], ["script-check"])  # TLS-186
        players = ["agents/players/batch.sh", "agents/players/interview.py", "agents/players/keep.sh", "agents/players/playthrough.py"]
        for name, kind in s["job_kinds"].items():  # every kind that starts players lasts until all that a play line starts has ended
            if any(entry["start"][:1] == ["agents/players/fleet.sh"] and entry["start"][1:] == ["play"] for entry in kind["commands"]):
                self.assertEqual(sorted(kind.get("detached", [])), players, name)


@unittest.skipUnless(shutil.which("make") and shutil.which("arm-none-eabi-gcc") and Path("/proc/self/stat").exists(), "needs make, the compiler and /proc")
class BuildGuard(unittest.TestCase):
    """The real app/Makefile, read by make without building the game (-n), beside a stand-in emulator on this
    checkout. In a checkout that has never been built, make first builds its own tools and the generated sources
    (it does that even under -n), which takes some minutes once; no ROM is written."""

    def make(self, *goals: str) -> subprocess.CompletedProcess:
        return subprocess.run(["make", "-n", "-C", str(REPO / "app"), *goals], capture_output=True, text=True, timeout=1800)

    def test_a_build_beside_an_emulator_is_refused_with_one_line(self) -> None:
        if locks.busy(REPO):
            self.skipTest("something really plays this checkout's ROM now")
        self.assertEqual(self.make().returncode, 0)
        with tempfile.TemporaryDirectory() as folder:
            stand_in = Path(folder) / "mgba-qt"
            stand_in.write_text(SLEEPER)
            game = REPO / "agents/runs/build-guard-test/game.gba"  # only named; nothing is written there
            emulator = subprocess.Popen([sys.executable, str(stand_in), str(game), "60"])
            try:
                deadline = time.monotonic() + 5
                while not locks.busy(REPO):
                    self.assertLess(time.monotonic(), deadline)
                for goals in ((), ("rom",), ("release",), ("clean",), ("tidy",), ("check", "rom"), ("generated", "rom"), ("pokeemerald.gba",)):
                    refused = self.make(*goals)
                    with self.subTest(goals=goals):
                        self.assertEqual(refused.returncode, 2)
                        self.assertRegex(refused.stderr, rf"Makefile:\d+: \*\*\* no build now: an emulator \(process {emulator.pid}\) plays {game}\. "
                                                         r"A rebuild would change the game under it\. Wait for its job, or stop that job\.\.  Stop\.")
                        self.assertNotIn("arm-none-eabi", refused.stdout)
                self.assertEqual(self.make("check").returncode, 0)  # the unit tests build the test ROM only
                self.assertEqual(self.make("generated").returncode, 0)  # the sources the build makes by calling itself
            finally:
                emulator.kill()
                emulator.wait()
        self.assertEqual(self.make().returncode, 0)


if __name__ == "__main__":
    unittest.main()
