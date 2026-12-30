"""agents/orchestrator/locks.py and the build's guard, with stand-in programs in place of emulators and jobs.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import json
import os
import shutil
import signal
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

    def process(self, *words: str, name: str = "job.py", session: bool = False, cwd: Path | None = None, script: str = "") -> subprocess.Popen:
        """A live process that sleeps: a job's holder, or (named mgba-qt) an emulator. `script`: how its command line
        names the file it runs, when that is not the full path of the stand-in `name`."""
        (self.root / name).parent.mkdir(parents=True, exist_ok=True)
        (self.root / name).write_text(SLEEPER)
        process = subprocess.Popen([sys.executable, script or str(self.root / name), *words, "60"], start_new_session=session, cwd=cwd)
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
        wrapper, command = self.process(), self.process(session=True)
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
            for name in ("locks.py", "conf.py"):
                shutil.copy(HERE.parent / name, tool.parent / name)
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

    def test_no_command_and_an_unknown_kind(self) -> None:
        self.assertEqual(self.run_job("--job", "x", "--kind", "mining", "--", "true").returncode, 2)
        self.assertEqual(self.run_job("--job", "x", "--kind", "smoke").returncode, 2)
        self.assertEqual(self.locks().read(), [])


class Settings(unittest.TestCase):
    """agents/config/resources.yaml as it is in the repository."""

    def test_what_the_owner_set_and_what_must_agree(self) -> None:
        s = conf.load(REPO / "agents/config/resources.yaml")
        self.assertEqual((s["pool"]["slots"], s["pool"]["idle_simulator_slots"], s["pool"]["idle_simulator_allowed"]), (18, 2, False))
        # the owner's approval of Dec 30: script-only checks; and, by the owner's words of Dec 30, 16:25 UTC ("it needs
        # the simulator job type added to your spending approval ... until Dec 31 19:00 UTC"), the kind sim-share
        covers = s["spending"]["covers"]
        self.assertEqual((s["spending"]["approved"], s["spending"]["marks"]), (True, [150000000, 300000000, 450000000]))
        self.assertEqual(sorted(covers["kinds"]), ["build", "gate-part", "play-checks", "script-check", "sim-share", "smoke", "story-check", "unit-tests"])
        self.assertEqual(set(covers["kinds"]) & {"targeted-play", "fleet-share", "fleet-check", "idle-sim"}, set())  # no players kind and no idle-sim
        self.assertEqual((covers["machines"], covers["until"]), (5, "2026-12-31T19:00:00Z"))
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
