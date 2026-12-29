"""agents/orchestrator/locks.py and the build's guard, with stand-in programs in place of emulators and jobs.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import locks  # noqa: E402

SLEEPER = "import sys, time\ntime.sleep(float(sys.argv[-1]))\n"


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
        real = locks.emulators  # a real emulator on this machine (a check that plays the ROM) is not part of the made-up one
        locks.emulators = lambda: [found for found in real() if any(str(self.root) in word for word in found[2])]
        self.addCleanup(setattr, locks, "emulators", real)
        self.clock = Clock()
        self.said: list[str] = []
        self.started: list[subprocess.Popen] = []
        self.addCleanup(self.end_all)

    def end_all(self) -> None:
        for process in self.started:
            if process.poll() is None:
                process.kill()
            process.wait()

    def locks(self, checkout: Path | None = None) -> locks.Locks:
        return locks.Locks(checkout or self.one, clock=self.clock.time, sleep=self.clock.sleep)

    def process(self, *words: str, name: str = "job.py", session: bool = False) -> subprocess.Popen:
        """A live process that sleeps: a job's holder, or (named mgba-qt) an emulator."""
        script = self.root / name
        script.write_text(SLEEPER)
        process = subprocess.Popen([sys.executable, str(script), *words, "60"], start_new_session=session)
        self.started.append(process)
        deadline = time.monotonic() + 5
        while locks.started(process.pid) is None or not (Path("/proc") / str(process.pid) / "cmdline").read_bytes():
            self.assertLess(time.monotonic(), deadline)
        return process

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
        self.take("smoke-a", "smoke", self.one)
        self.take("smoke-b", "smoke", self.two)  # a worktree has run folders of its own; 2 + 2 emulators fit
        with self.assertRaisesRegex(locks.LockTimeout, "holds the run folders of smoke in this checkout"):
            self.take("smoke-c", "smoke", self.two)

    def test_a_job_that_would_be_one_emulator_too_many_waits(self) -> None:
        self.take("smoke-a", "smoke", self.one)
        self.take("play-a", "play-checks", self.one)
        with self.assertRaisesRegex(locks.LockTimeout, r"4 of this machine's 4 emulators are in use \(smoke-a 2, play-a 2\), and this job needs 1"):
            self.take("sheets", "picture-sheets", self.two, wait=30)  # counted for the machine: another checkout does not help
        self.assertEqual(self.clock.sleeps, 6)
        self.locks().release("play-a")
        self.take("sheets", "picture-sheets", self.two)
        self.assertEqual(sorted(h["job"] for h in self.locks().read()), ["sheets", "smoke-a"])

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

    def test_a_damaged_holders_file_is_read_as_empty_and_written_whole(self) -> None:
        (self.root / "locks").mkdir()
        (self.root / "locks/holders.json").write_text('[{"job": "half"')
        self.take("a", "smoke")
        self.assertEqual([h["job"] for h in json.loads((self.root / "locks/holders.json").read_text())], ["a"])
        self.assertEqual(list((self.root / "locks").glob("*.tmp")), [])


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Busy(Machine):
    def test_an_emulator_on_this_checkouts_rom(self) -> None:
        self.assertEqual(locks.busy(self.one), "")
        emulator = self.process("-l", "0", str(self.one / "agents/runs/sim-0/game.gba"), name="mgba-qt")
        self.assertEqual(locks.busy(self.one), f"no build now: an emulator (process {emulator.pid}) plays {self.one}/agents/runs/sim-0/game.gba. "
                                               f"A rebuild would change the game under it. Wait for its job, or stop that job.")
        self.assertEqual(locks.busy(self.two), "")  # another checkout's build is its own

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
        (self.root / "locks/guard.lock").unlink()
        (self.root / "locks/guard.lock").mkdir()  # the locks cannot be read: /proc is still looked at, and nothing else stops a build
        self.assertEqual(subprocess.run([*tool, str(self.two)], capture_output=True, text=True).stdout, "")


@unittest.skipUnless(Path("/proc/self/stat").exists(), "needs /proc")
class Run(Machine):
    def run_job(self, *words: str, checkout: Path | None = None) -> subprocess.CompletedProcess:
        root = checkout or self.one
        tool = root / "agents/orchestrator/locks.py"
        if not tool.exists():
            tool.parent.mkdir(parents=True, exist_ok=True)
            for name in ("locks.py", "conf.py"):
                shutil.copy(HERE.parent / name, tool.parent / name)
        return subprocess.run([sys.executable, str(tool), "run", *words], capture_output=True, text=True, timeout=60)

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

    def test_a_command_that_runs_too_long_is_stopped_with_what_it_started(self) -> None:
        settings = self.one / "agents/config/resources.yaml"
        text = settings.read_text()
        self.assertEqual(text.count("    groups: []\n    minutes: 60\n"), 1)  # the kind research, which takes no emulator
        settings.write_text(text.replace("    groups: []\n    minutes: 60\n", "    groups: []\n    minutes: 0\n"))
        child = self.one / "child.pid"
        spawn = (f"import subprocess, sys, time; p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); "
                 f"open({str(child)!r}, 'w').write(str(p.pid)); time.sleep(60)")
        script = self.one / "long.py"
        script.write_text(f"import time\nexec({spawn!r})\n")
        done = self.run_job("--job", "sheets", "--kind", "research", "--", sys.executable, "-c",
                            f"import subprocess, sys, time\nsubprocess.Popen([sys.executable, {str(script)!r}])\ntime.sleep(1.5)\ntime.sleep(60)")
        self.assertEqual(done.returncode, locks.TIMED_OUT)
        self.assertIn("timed-out: the job sheets ran longer than the 0 minutes a research may take; it is stopped", done.stderr)
        self.assertEqual(self.locks().read(), [])
        self.assertEqual([f["state"] for f in self.failures()], ["timed-out"])

    def test_no_command_and_an_unknown_kind(self) -> None:
        self.assertEqual(self.run_job("--job", "x", "--kind", "mining", "--", "true").returncode, 2)
        self.assertEqual(self.run_job("--job", "x", "--kind", "smoke").returncode, 2)
        self.assertEqual(self.locks().read(), [])


class Settings(unittest.TestCase):
    """agents/config/resources.yaml as it is in the repository."""

    def test_what_the_owner_set_and_what_must_agree(self) -> None:
        s = conf.load(REPO / "agents/config/resources.yaml")
        self.assertEqual((s["pool"]["slots"], s["pool"]["idle_simulator_slots"], s["pool"]["idle_simulator_allowed"]), (18, 2, False))
        self.assertEqual((s["spending"]["approved"], s["spending"]["marks"]), (False, []))  # nothing may be spent until the owner says so
        self.assertEqual(s["priorities"], ["blocking-test", "ticket-test", "targeted-play", "balance-experiment", "full-fleet", "picture-inspection",
                                           "research", "idle-simulator"])
        self.assertEqual(s["retired_profiles"], ["combined_1", "combined_2"])
        self.assertGreater(s["locks"]["wait_minutes"], 0)
        for name, kind in s["job_kinds"].items():
            with self.subTest(kind=name):
                self.assertEqual(sorted(kind), ["commands", "cores", "emulators", "groups", "minutes", "needs_model", "priority", "retries"])
                self.assertIn(kind["priority"], s["priorities"])
                self.assertTrue(set(kind["groups"]) <= set(s["groups"]))
                self.assertLessEqual(kind["emulators"], s["machine"]["emulators"])
                self.assertLessEqual(kind["cores"], s["machine"]["cores"])
                self.assertIs(type(kind["needs_model"]), bool)
                self.assertIn(kind["retries"], (0, 1))  # a second failure stops a job
        self.assertEqual([name for name, kind in s["job_kinds"].items() if kind["priority"] == "idle-simulator"], ["idle-sim"])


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
