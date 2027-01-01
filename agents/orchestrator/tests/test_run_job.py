"""agents/orchestrator/run_job.py on a pool machine: what `dev` alone decides, what a kind that reads everything is
compared in, a second run of a job that runs, starts at once, a record that cannot be written, a last event the queue
does not take, a kind's limits, a top-up's earlier result files, and a checkout whose git shows something else than it
holds. A made-up `dev` on a made-up
origin, two made-up checkouts (the orchestrator's `desk`, which pushes `dev`, and the machine's `work`, which stays
on the job's commit), and stand-in tools. Nothing is fetched from GitHub and nothing paid is started.

    python3 -m unittest agents/orchestrator/tests/test_run_job.py
"""
import argparse
import ast
import fcntl
import gzip
import hashlib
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
import run_job  # noqa: E402
RESOURCES, QUEUE = "agents/config/resources.yaml", "agents/orchestrator/queue.json"
PAST_YES = {"date": "2026-12-01", "words": "yes, run it"}  # run_job.py reads the machine's own clock
NOT_APPROVED = "spending:\n  approved: false\n  marks: []\n"
APPROVED = ('spending:\n  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "made up"\n  allowance_checked: "made up"\n'
            '  marks: [1000000]\n  covers:\n    kinds: [script-check]\n    machines: 5\n    until: "2099-01-01T00:00:00Z"\n')
# a made-up kind with a group of run folders, so that a job of it can be made to wait for its locks
MADE_UP = ('  made-up:\n    priority: blocking-test\n    emulators: 0\n    cores: 1\n    groups: [sim]\n    minutes: 20\n    retries: 1\n'
           '    needs_model: false\n    commands:\n      - start: [python3, tests/made_up.py]\n        rest: ""\n')
WAITS = ("import pathlib, time\npathlib.Path('agents/runs').mkdir(exist_ok=True)\npathlib.Path('agents/runs/slow.txt').write_text('started')\n"
         "until = time.monotonic() + 30\nwhile time.monotonic() < until and not pathlib.Path('agents/runs/release').exists():\n    time.sleep(0.05)\n")
SLOW = ["python3", "tests/evidence_check.py"]


def settings(spending: str = APPROVED, more_kinds: str = "") -> str:
    """The real settings with a made-up spending approval, or none, and more made-up kinds."""
    text = (REPO / RESOURCES).read_text()
    text, found = re.subn(r"(?ms)^spending:\n.*?(?=^machine:)", spending, text)
    assert found == 1 and "\njob_kinds:\n" in text
    return text.replace("\njob_kinds:\n", "\njob_kinds:\n" + more_kinds).replace("  poll_seconds: 5\n", "  poll_seconds: 0.1\n")


def retiring(*profiles: str) -> str:
    """The settings with these as the retired tuning profiles; with none, without the key."""
    block = "".join(["retired_profiles:\n", *(f"  - {name}\n" for name in profiles)]) if profiles else ""
    text, found = re.subn(r"(?m)^retired_profiles:\n(?:  - .*\n)+", block, settings())
    assert found == 1
    return text


def retired_written(block: str) -> str:
    """The settings with this text in the place of the list of retired tuning profiles."""
    text, found = re.subn(r"(?m)^retired_profiles:\n(?:  - .*\n)+", lambda _: block, settings())
    assert found == 1
    return text


# what `dev` may not hold as retired_profiles: anything but a list of texts
NOT_NAMES = {"a text": "retired_profiles: qqq\n", "the job's profile as a text": "retired_profiles: zzz_new\n",
             "an empty text": 'retired_profiles: ""\n', "a mapping": "retired_profiles:\n  name: zzz_new\n",
             "a list that holds a mapping": "retired_profiles:\n  - name: zzz_new\n", "a list that holds a number": "retired_profiles:\n  - 7\n",
             "a list that holds a list": "retired_profiles:\n  - [zzz_new]\n", "a name and then a number": "retired_profiles: [zzz_old, 7]\n",
             "nothing": "retired_profiles:\n", "null": "retired_profiles: null\n", "false": "retired_profiles: false\n",
             "a number": "retired_profiles: 5\n"}


class Made(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.desk, self.work, self.origin = self.root / "desk", self.root / "work", self.root / "origin.git"
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "MONOTYPE_LOCKS": str(self.root / "locks"),
                    "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
        subprocess.run(["git", "init", "-q", "--bare", "-b", "dev", str(self.origin)], check=True, env=self.env)
        subprocess.run(["git", "init", "-q", "-b", "dev", str(self.desk)], check=True, env=self.env)
        self.git(self.desk, "remote", "add", "origin", str(self.origin))

    def game(self, resources: str) -> None:
        """The job's commit, pushed to `dev` and checked out on the machine with its built ROM."""
        for name in ("run_job.py", "scheduler.py", "locks.py", "conf.py", "job_auth.py"):
            self.write(self.desk, f"agents/orchestrator/{name}", (HERE.parent / name).read_text())
        self.write(self.desk, RESOURCES, resources)
        self.write(self.desk, "tests/tools_check.py", "import pathlib\npathlib.Path('agents/runs').mkdir(exist_ok=True)\npathlib.Path('agents/runs/ran.txt').write_text('ran')\n")
        self.write(self.desk, "tests/evidence_check.py", WAITS)
        self.write(self.desk, "tests/made_up.py", "")
        self.write(self.desk, "Makefile", "all:\n")
        self.write(self.desk, "agents/tickets/ticket.py", "")
        self.write(self.desk, "app/main.c", "int main(void) { return 0; }\n")
        self.write(self.desk, ".gitignore", "app/pokeemerald.gba\nagents/runs/\n__pycache__/\n")
        self.commit = self.push("the made-up game")
        subprocess.run(["git", "clone", "-q", str(self.origin), str(self.work)], check=True, env=self.env)
        self.write(self.work, "app/pokeemerald.gba", "a made-up ROM")

    def write(self, checkout: Path, path: str, text: str) -> None:
        (checkout / path).parent.mkdir(parents=True, exist_ok=True)
        (checkout / path).write_text(text)

    def git(self, checkout: Path, *words: str) -> str:
        done = subprocess.run(["git", "-C", str(checkout), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, env=self.env)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def push(self, message: str) -> str:
        self.git(self.desk, "add", "-A")
        self.git(self.desk, "commit", "-q", "-m", message)
        self.git(self.desk, "push", "-q", "origin", "HEAD:dev")
        return self.git(self.desk, "rev-parse", "HEAD")

    def job(self, name: str = "tools", **more) -> dict:
        made = {"id": name, "kind": "script-check", "where": "pool", "commit": self.commit, "rom_sha1": hashlib.sha1(b"a made-up ROM").hexdigest(),
                "command": ["python3", "tests/tools_check.py"], "key": name, "state": "assigned", "tries": 0, "slot": 3, "owner_yes": dict(PAST_YES), "history": []}
        return {**made, **more}

    def assign(self, *jobs: dict) -> None:
        """The queue, onto `dev`."""
        self.write(self.desk, QUEUE, json.dumps({"jobs": list(jobs)}, indent=1) + "\n")
        self.push("the queue")

    def line(self, *words: str) -> list[str]:
        return [sys.executable, str(self.work / "agents/orchestrator/run_job.py"), *words]

    def run_job(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run(self.line(*words), capture_output=True, text=True, env=self.env, timeout=60)

    def start(self, command: list[str]) -> subprocess.Popen:
        """A process that runs beside the test; its stand-in tool is let go and it is ended when the test ends."""
        running = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=self.env)
        self.addCleanup(lambda: (self.write(self.work, "agents/runs/release", ""), running.kill(), running.wait()))
        return running

    def until(self, path: Path) -> None:
        deadline = time.monotonic() + 30
        while not path.exists() or not path.stat().st_size:  # a file is there before its text is
            self.assertLess(time.monotonic(), deadline, f"{path} did not appear")
            time.sleep(0.02)

    def files(self, name: str) -> dict[str, bytes]:
        return {path.name: path.read_bytes() for path in (self.work / f"agents/runs/jobs/{name}").glob("*")}


class DevDecides(Made):
    """A pool machine: the approval, the pool's settings and the kinds are `dev`'s, not the checkout's."""

    def refused(self, why: str, *words: str) -> None:
        done = self.run_job(*words or ("tools", "--slot", "3"))
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(why, done.stderr)
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())
        self.assertFalse((self.work / "agents/runs/jobs").exists())

    def test_an_approval_taken_back_on_dev_stops_the_job(self) -> None:
        self.game(settings(APPROVED))
        self.write(self.desk, RESOURCES, settings(NOT_APPROVED))  # the machine stays on the job's commit, which says approved
        self.assign(self.job())
        self.refused("no spending approval is recorded")

    def test_an_approval_only_the_checkout_holds_does_not_start_the_job(self) -> None:
        self.game(settings(NOT_APPROVED))
        self.write(self.work, RESOURCES, settings(APPROVED))
        self.git(self.work, "commit", "-q", "-am", "an approval that `dev` never had")
        self.assign(self.job(commit=self.git(self.work, "rev-parse", "HEAD")))
        self.refused("no spending approval is recorded")

    def test_an_approval_that_dev_holds_starts_the_job(self) -> None:
        self.game(settings(NOT_APPROVED))
        self.write(self.desk, RESOURCES, settings(APPROVED))
        self.assign(self.job())
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")

    def test_a_kind_that_only_the_checkout_defines_is_refused(self) -> None:
        self.game(settings(more_kinds=MADE_UP))
        self.write(self.desk, RESOURCES, settings())
        self.assign(self.job(kind="made-up", command=["python3", "tests/made_up.py"]))
        self.refused("'made-up' is not a kind of job")

    def test_a_pattern_and_the_pool_are_as_dev_has_them(self) -> None:
        self.game(settings())
        narrowed = settings().replace("      - start: [python3, tests/tools_check.py]\n", "      - start: [python3, tests/other_check.py]\n")
        self.write(self.desk, RESOURCES, narrowed)
        self.assign(self.job())
        self.refused("its command does not start as a script-check may")
        smaller, found = re.subn(r"(?m)^  slots: 18 ", "  slots: 2 ", settings())
        self.assertEqual(found, 1)
        self.write(self.desk, RESOURCES, smaller)
        self.push("a smaller pool")
        self.refused("its slot is not one of the pool's slots")

    def test_a_kind_whose_locks_the_checkout_does_not_know_is_refused(self) -> None:
        self.game(settings())
        self.write(self.desk, RESOURCES, settings(APPROVED.replace("[script-check]", "[script-check, made-up]"), MADE_UP))
        self.assign(self.job(kind="made-up", command=["python3", "tests/made_up.py"]))
        self.refused("this checkout's agents/config/resources.yaml has no kind made-up")

    def test_a_profile_retired_only_on_dev_stops_the_job(self) -> None:
        self.game(retiring("zzz_old"))
        self.write(self.desk, RESOURCES, retiring("zzz_old", "zzz_new"))
        self.assign(self.job(profile="zzz_new"))
        self.refused("it uses the tuning profile zzz_new")

    def test_a_profile_retired_only_in_the_checkout_does_not_stop_the_job(self) -> None:
        self.game(retiring("zzz_new"))
        self.write(self.desk, RESOURCES, retiring("zzz_old"))
        self.assign(self.job(profile="zzz_new"))
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")

    def test_a_dev_that_has_no_retired_profiles_retires_nothing(self) -> None:
        self.game(retiring("zzz_new"))
        self.write(self.desk, RESOURCES, retiring())
        self.assign(self.job(profile="zzz_new"))
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")

    def test_retired_profiles_on_dev_that_are_not_a_list_of_names_run_nothing(self) -> None:
        self.game(settings())
        self.assign(self.job(profile="zzz_new"))
        for shape, block in NOT_NAMES.items():
            with self.subTest(shape):
                self.write(self.desk, RESOURCES, retired_written(block))
                self.push(f"retired_profiles is {shape}")
                self.refused("job 'tools' does not run: agents/config/resources.yaml on `dev`: retired_profiles is not a list of names")
                self.assertFalse((self.root / "locks").exists())  # no lock was taken either

    def test_dev_without_settings_that_can_be_read_runs_nothing(self) -> None:
        self.game(settings())
        self.assign(self.job())
        self.write(self.desk, RESOURCES, "spending:\n\tapproved: true\n")
        self.push("settings with a tab")
        self.refused("agents/config/resources.yaml on `dev` cannot be read")
        (self.desk / RESOURCES).unlink()
        self.push("no settings")
        self.refused("`dev` has no agents/config/resources.yaml")


def kinds_of(**commit: str) -> str:
    """Made-up kinds, one for each name given, each with that as its `commit` setting; with "" it has none."""
    return "".join(MADE_UP.replace("  made-up:", f"  {name}:").replace("    needs_model: false\n", "    needs_model: false\n" + (f"    commit: {value}\n" if value else ""))
                   for name, value in commit.items())


KINDS = {"reviewed": "on dev", "any-commit": "any", "unsaid": "", "misspelt": "anny"}


class ReviewedCommit(Made):
    """A pool machine: whether a kind's job may be of a commit that `dev` does not hold."""

    def made(self, **commit: str) -> str:
        return settings(APPROVED.replace("[script-check]", f"[{', '.join(commit)}]"), kinds_of(**commit))

    def of_kind(self, name: str, **more) -> dict:
        return self.job(kind=name, command=["python3", "tests/made_up.py"], **more)

    def side_commit(self) -> str:
        """A commit of the game that the machine has checked out and `dev` never had."""
        self.write(self.work, "app/main.c", "int main(void) { return 1; }\n")
        self.git(self.work, "commit", "-q", "-am", "a commit that nobody reviewed")
        return self.git(self.work, "rev-parse", "HEAD")

    def ran(self, name: str = "tools") -> None:
        done = self.run_job(name, "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files(name)["record-try1.json"])["state"], "done")

    def refused(self, why: str) -> None:
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(f"job 'tools' does not run: {why}", done.stderr)
        self.assertFalse((self.work / "agents/runs/jobs").exists())
        self.assertFalse((self.root / "locks").exists())

    def does_not_hold(self, commit: str, kind: str) -> str:
        return f"`dev` does not hold its commit {commit[:10]}, and a {kind} job runs only on one that it holds"

    def test_on_dev_refuses_a_commit_that_dev_does_not_hold(self) -> None:
        self.game(self.made(**KINDS))
        commit = self.side_commit()
        self.git(self.work, "push", "-q", "origin", "HEAD:candidate")  # on the remote, on another branch: still not `dev`'s
        self.assign(self.of_kind("reviewed", commit=commit))
        self.refused(self.does_not_hold(commit, "reviewed"))

    def test_on_dev_runs_a_commit_that_dev_holds_and_has_moved_on_from(self) -> None:
        self.game(self.made(**KINDS))
        self.assign(self.of_kind("reviewed"))
        self.assertNotEqual(self.git(self.desk, "rev-parse", "HEAD"), self.commit)
        self.ran()

    def test_any_runs_a_commit_that_dev_does_not_hold(self) -> None:
        self.game(self.made(**KINDS))
        self.assign(self.of_kind("any-commit", commit=self.side_commit()))
        self.ran()

    def test_a_kind_that_does_not_say_any_is_read_as_on_dev(self) -> None:
        self.game(self.made(**KINDS))
        commit = self.side_commit()
        for name in ("unsaid", "misspelt"):
            with self.subTest(name):
                self.assign(self.of_kind(name, commit=commit))
                self.refused(self.does_not_hold(commit, name))

    def test_the_setting_is_dev_s_and_not_the_checkout_s(self) -> None:
        self.game(self.made(reviewed="any"))  # what the job's commit says
        commit = self.side_commit()
        self.write(self.desk, RESOURCES, self.made(reviewed="on dev"))
        self.assign(self.of_kind("reviewed", commit=commit))
        self.refused(self.does_not_hold(commit, "reviewed"))

    def test_a_shallow_checkout_that_cannot_show_it_says_so_and_runs_once_it_has_the_history(self) -> None:
        self.game(self.made(**KINDS))
        self.assign(self.of_kind("reviewed"))
        shutil.rmtree(self.work)  # a machine that has `dev`'s tip and the job's commit, and nothing that joins them
        self.git(self.root, "clone", "-q", "--depth", "1", self.origin.as_uri(), str(self.work))
        self.git(self.work, "fetch", "-q", "--depth", "1", "origin", self.commit)
        self.git(self.work, "checkout", "-q", self.commit)
        self.write(self.work, "app/pokeemerald.gba", "a made-up ROM")
        self.refused(f"this checkout is shallow and does not show that `dev` holds its commit {self.commit[:10]}, "
                     "and a reviewed job runs only on one that it holds: run `git fetch --unshallow origin`, then this again")
        self.git(self.work, "fetch", "-q", "--unshallow", "origin")
        self.ran()

    def test_a_dev_that_cannot_be_fetched_runs_not_even_an_any_job(self) -> None:
        self.game(self.made(**KINDS))
        self.assign(self.of_kind("any-commit"))
        self.git(self.work, "fetch", "-q", "origin", "+refs/heads/dev:refs/job-auth/dev")  # an earlier copy holds job and commit
        self.git(self.work, "remote", "set-url", "origin", str(self.root / "gone.git"))
        self.refused("`dev` could not be fetched")

    def test_the_real_kinds_that_make_results_for_a_round_say_on_dev(self) -> None:
        kinds = conf.load(REPO / RESOURCES)["job_kinds"]
        said = {name: kind.get("commit") for name, kind in kinds.items()}
        checks = {"unit-tests", "story-check", "play-checks", "smoke", "build", "script-check", "gate-part"}
        checks.add("ticket-build")  # a builder's machine makes a change on its way to dev, and no result (TLS-307)
        self.assertEqual(said, {name: "any" if name in checks else "on dev" for name in kinds})


# one file in each place that a script-check reads and SOURCES leaves out
READ_PLACES = {"a document": "docs/x.md", "a document at the root": "CLAUDE.md", "the settings for Claude": ".claude/settings.json",
               "a ticket": "agents/tickets/open/X.md", "a stored result": "agents/results/x.md", "a saved run": "agents/saved_runs/run/notes.md",
               "a generated page": "docs/ops/reference/x.md", "a workflow": ".github/workflows/x.yml"}
ROUND_RECORD = "agents/results/rounds/r1/jobs/earlier/record-try1.json"
RUN_RECORD = "agents/runs/jobs/earlier/record-try1.json"


class ReadsEverything(Made):
    """A pool machine: a kind that says `reads: everything` runs only where the whole checkout is the job's commit's."""

    def made(self, resources: str, *held: str) -> None:
        """The job's commit, which also holds the files `held`."""
        self.game(resources)
        if held:
            for path in held:
                self.write(self.desk, path, "of the job's commit\n")
            self.git(self.desk, "add", "-f", *held)  # agents/runs/ is ignored
            self.commit = self.push("files the job's commit holds")
            self.git(self.work, "pull", "-q")

    def ahead(self, *changed: str, gone: str = "") -> None:
        """The machine's branch, one commit ahead of the job's commit: these files written, that one deleted."""
        self.git(self.work, "checkout", "-q", "-f", "-B", "slot", self.commit)
        self.git(self.work, "clean", "-q", "-f", "-d")
        for path in changed:
            self.write(self.work, path, "of the machine's branch\n")
            self.git(self.work, "add", "-f", path)
        if gone:
            self.git(self.work, "rm", "-q", gone)
        self.git(self.work, "commit", "-q", "-m", "ahead of the job's commit")

    def refused(self, why: str, name: str = "tools") -> None:
        done = self.run_job(name, "--slot", "3")
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(f"job '{name}' does not run: {why}", done.stderr)
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())
        self.assertFalse((self.work / f"agents/runs/jobs/{name}").exists())

    def differs(self, path: str) -> str:
        return f"the sources here are not those of the job's commit {self.commit[:10]} ({path})"

    def test_a_branch_ahead_only_where_a_script_check_reads_is_refused(self) -> None:
        self.made(settings())
        self.assign(self.job())
        for place, path in READ_PLACES.items():
            with self.subTest(place):
                self.ahead(path, "zzz.txt")  # the line names the first of the two
                self.refused(self.differs(path))

    def test_a_job_that_runs_here_is_compared_the_same_way(self) -> None:
        self.made(settings())
        self.ahead("docs/x.md")
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None)]}))
        done = self.run_job("tools", "--here")
        self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
        self.assertIn(self.differs("docs/x.md"), done.stderr)

    def test_in_the_record_folders_only_a_file_that_the_job_s_commit_lacks_passes(self) -> None:
        held = ["agents/results/rounds/r0/jobs/old/record-try1.json", "agents/runs/jobs/old/record-try1.json"]
        self.made(settings(), *held)
        self.assign(self.job())
        for path in held:
            with self.subTest(f"changed: {path}"):
                self.ahead(path)
                self.refused(self.differs(path))
            with self.subTest(f"deleted: {path}"):
                self.ahead(gone=path)
                self.refused(self.differs(path))
        for path in ("agents/results/rounds/r1/x.csv", "agents/results/rounds/jobs/x.json", "agents/runs/x.txt"):
            with self.subTest(f"added beside them: {path}"):
                self.ahead(path)
                self.refused(self.differs(path))
        # added records of two rounds and without one, and the two lists that change while jobs run
        self.ahead(ROUND_RECORD, "agents/results/rounds/r2/jobs/other/record-try1.json", RUN_RECORD, QUEUE, "agents/orchestrator/authorized_jobs.json")
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["commit"], self.commit)

    def test_anything_not_committed_is_refused_wherever_it_is(self) -> None:
        self.made(settings(), "docs/held.md")
        self.assign(self.job())
        for path, staged in (("docs/held.md", False), ("notes.txt", False), ("docs/new/page.md", False), (ROUND_RECORD, False), (ROUND_RECORD, True)):
            with self.subTest(path=path, staged=staged):
                self.git(self.work, "reset", "-q", "--hard")
                self.git(self.work, "clean", "-q", "-f", "-d")
                self.write(self.work, path, "not committed\n")
                if staged:
                    self.git(self.work, "add", path)
                self.refused(f"the sources here have changes that are not committed ({path})")

    def test_the_same_branch_runs_a_job_of_a_kind_without_the_setting(self) -> None:
        self.made(settings(APPROVED.replace("[script-check]", "[script-check, made-up]"), MADE_UP))
        self.assign(self.job(), self.job("game", kind="made-up", command=["python3", "tests/made_up.py"]))
        self.ahead("docs/x.md")
        self.write(self.work, "notes.txt", "new and not committed")
        done = self.run_job("game", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        (self.work / "notes.txt").unlink()
        self.refused(self.differs("docs/x.md"))

    def test_a_word_other_than_everything_runs_nothing(self) -> None:
        self.made(settings())
        self.assign(self.job())  # the checkout is the job's commit: only the word on `dev` stands in the way
        for word, said in ((" something-else", "'something-else'"), (" [everything]", "['everything']"), ("", "None"), (" false", "False")):
            with self.subTest(word):
                text, found = re.subn(r"(?m)^    reads: everything$", f"    reads:{word}", settings())
                self.assertEqual(found, 1)
                self.write(self.desk, RESOURCES, text)
                self.push(f"reads is {said}")
                self.refused(f"its kind's setting `reads` is {said}, and only `everything` is defined")

    LEFT = "agents/results/rounds/r1/jobs/tools/record-try1.json.part"  # this try's probe, of a job that names the round r1

    def test_the_jobs_own_leftover_of_a_run_that_was_cut_off_is_taken_away_and_the_job_runs(self) -> None:
        self.made(settings())
        self.assign(self.job(round="r1"))
        self.write(self.work, self.LEFT, "{}\n")
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(sorted(path.name for path in (self.work / self.LEFT).parent.iterdir()), ["record-try1.json"])

    def test_a_job_that_runs_here_has_its_own_leftover_taken_away_too(self) -> None:
        self.made(settings())
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None, round="r1")]}))
        self.write(self.work, self.LEFT, "")
        done = self.run_job("tools", "--here")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertFalse((self.work / self.LEFT).exists())

    def test_a_part_file_that_is_not_this_trys_probe_stays_and_the_job_is_refused(self) -> None:
        self.made(settings())
        self.assign(self.job(round="r1"))
        for path in ("agents/results/rounds/r1/jobs/other/record-try1.json.part", "agents/results/rounds/r2/jobs/tools/record-try1.json.part",
                     "agents/results/rounds/r1/jobs/tools/record-try2.json.part", "agents/results/rounds/r1/jobs/tools/sim.csv.part", "docs/record-try1.json.part"):
            with self.subTest(path):
                self.git(self.work, "clean", "-q", "-f", "-d")
                self.write(self.work, path, "not this try's")
                self.refused(f"the sources here have changes that are not committed ({path})")
                self.assertEqual((self.work / path).read_text(), "not this try's")

    def test_a_link_or_a_folder_under_the_probes_name_is_not_taken_away(self) -> None:
        self.made(settings())
        self.assign(self.job(round="r1"))
        away, left = self.root / "away.txt", self.work / self.LEFT
        away.write_text("outside the checkout")
        left.parent.mkdir(parents=True)
        for shape, make, there in (("a link that points outside", lambda: left.symlink_to(away), left.is_symlink),
                                   ("a link to nothing", lambda: left.symlink_to(self.root / "nowhere"), left.is_symlink),
                                   ("a folder with a file", lambda: self.write(self.work, f"{self.LEFT}/kept", "kept"), lambda: (left / "kept").is_file())):
            with self.subTest(shape):
                make()
                done = self.run_job("tools", "--slot", "3")
                self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
                self.assertIn("the sources here have changes that are not committed", done.stderr)
                self.assertTrue(there())
                self.assertEqual(away.read_text(), "outside the checkout")
                shutil.rmtree(left) if left.is_dir() and not left.is_symlink() else left.unlink()

    def test_a_link_in_the_job_folders_place_is_not_reached_through(self) -> None:
        self.made(settings())
        self.assign(self.job(round="r1"))
        folder, away = (self.work / self.LEFT).parent, self.root / "away"
        self.write(self.root, "away/record-try1.json.part", "outside the checkout")
        folder.parent.mkdir(parents=True)
        folder.symlink_to(away)
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
        self.assertEqual((away / "record-try1.json.part").read_text(), "outside the checkout")

    def test_a_tracked_file_under_the_probes_name_stays_and_the_job_is_refused(self) -> None:
        self.made(settings())
        self.assign(self.job(round="r1"))
        kept = f"its record {self.LEFT.removesuffix('.part')} cannot be kept: git tracks a file at {self.LEFT}"
        with self.subTest("committed on the machine's branch"):  # a new file in a record folder passes the whole-checkout test
            self.ahead(self.LEFT)
            done = self.run_job("tools", "--slot", "3")
            self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
            self.assertIn(kept, done.stderr)
            self.assertEqual((self.work / self.LEFT).read_text(), "of the machine's branch\n")
        for shape, staged in (("changed and not committed", False), ("only staged", True)):
            with self.subTest(shape):
                if staged:
                    self.git(self.work, "reset", "-q", "--hard", self.commit)
                    self.write(self.work, self.LEFT, "staged")
                    self.git(self.work, "add", self.LEFT)
                else:
                    self.write(self.work, self.LEFT, "changed")
                done = self.run_job("tools", "--slot", "3")
                self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
                self.assertIn(f"the sources here have changes that are not committed ({self.LEFT})", done.stderr)
                self.assertEqual((self.work / self.LEFT).read_text(), "staged" if staged else "changed")
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())

    def test_the_job_s_commit_s_own_file_under_that_name_is_not_taken_away_either(self) -> None:
        self.made(settings(), self.LEFT)
        self.assign(self.job(round="r1"))
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
        self.assertIn(f"git tracks a file at {self.LEFT}", done.stderr)
        self.assertEqual((self.work / self.LEFT).read_text(), "of the job's commit\n")


class SecondRun(Made):
    """A job that already runs on this machine: a second run of it writes nothing and takes nothing away."""

    def refused_beside(self, name: str) -> None:
        before = self.files(name)
        self.assertEqual(list(before), ["still-running.json"])
        second = self.run_job(name, "--slot", "3")
        self.assertEqual((second.returncode, second.stdout, len(second.stderr.splitlines())), (3, "", 1), second.stderr)
        self.assertIn(f"job '{name}' does not run: it already runs on this machine", second.stderr)
        self.assertEqual(self.files(name), before)

    def test_beside_a_running_one(self) -> None:
        self.game(settings())
        self.assign(self.job(command=SLOW))
        first = self.start(self.line("tools", "--slot", "3"))
        self.until(self.work / "agents/runs/slow.txt")
        self.refused_beside("tools")
        self.write(self.work, "agents/runs/release", "")
        self.assertEqual(first.wait(timeout=60), 0)
        self.assertEqual(sorted(self.files("tools")), ["record-try1.json"])
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")

    def test_beside_a_running_one_that_names_a_round(self) -> None:
        """Its still-running.json is not ignored by git, and the kind reads the whole checkout."""
        self.game(settings())
        self.assign(self.job(command=SLOW, round="r1"))
        first = self.start(self.line("tools", "--slot", "3"))
        self.until(self.work / "agents/runs/slow.txt")
        second = self.run_job("tools", "--slot", "3")
        self.assertEqual((second.returncode, second.stdout, second.stderr),
                         (3, "", "job 'tools' does not run: a run of it is under way on this machine, or was cut off: "
                                 "agents/results/rounds/r1/jobs/tools/still-running.json is there\n"))
        self.write(self.work, "agents/runs/release", "")
        self.assertEqual(first.wait(timeout=60), 0)

    def test_beside_one_that_still_waits_for_its_locks(self) -> None:
        self.game(settings(APPROVED.replace("[script-check]", "[made-up]"), MADE_UP))
        self.assign(self.job(kind="made-up", command=["python3", "tests/made_up.py"]))
        self.start([sys.executable, str(self.work / "agents/orchestrator/locks.py"), "run", "--job", "holder", "--kind", "made-up", "--", *SLOW])
        self.until(self.work / "agents/runs/slow.txt")
        first = self.start(self.line("tools", "--slot", "3"))
        self.until(self.work / "agents/runs/jobs/tools/still-running.json")
        self.refused_beside("tools")
        self.write(self.work, "agents/runs/release", "")
        self.assertEqual(first.wait(timeout=60), 0)

    def test_beside_the_command_of_a_run_that_was_killed_until_its_limit_is_past(self) -> None:
        self.game(settings())
        self.assign(self.job(command=SLOW))
        first = self.start(self.line("tools", "--slot", "3"))
        self.until(self.work / "agents/runs/slow.txt")
        first.send_signal(signal.SIGKILL)
        first.wait()
        self.refused_beside("tools")
        holders = self.root / "locks/holders.json"
        held = json.loads(holders.read_text())
        holders.write_text(json.dumps([{**h, "until": 1} for h in held]))  # the job's limit is long past: the next run stops what is left
        (self.work / "agents/runs/slow.txt").unlink()
        second = self.start(self.line("tools", "--slot", "3"))
        self.until(self.work / "agents/runs/slow.txt")
        self.write(self.work, "agents/runs/release", "")
        self.assertEqual(second.wait(timeout=60), 0)


def with_kind(key: str, value: str, kind: str = "script-check") -> str:
    """The settings with one line of one kind written anew."""
    text, found = re.subn(rf"(?ms)(^  {kind}:\n.*?^    {key}:)[^\n]*$", rf"\g<1> {value}", settings(), count=1)
    assert found == 1
    return text


class LimitsAreDevs(Made):
    """A pool machine: the job's kind has `dev`'s minutes, emulators, groups, retries and detached, or the job does not run."""

    def refused(self, why: str) -> None:
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout, done.stderr), (3, "", f"job 'tools' does not run: {why}\n"))
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())
        self.assertFalse((self.work / "agents/runs/jobs").exists())
        self.assertFalse((self.root / "locks").exists())

    def differs(self, limit: str, here: str, on_dev: str) -> str:
        return (f"its kind script-check has `{limit}` {here} in this checkout's {RESOURCES} and {on_dev} on `dev`, "
                "and on a slot a kind's limits are `dev`'s")

    def test_a_checkout_that_raised_its_kinds_minutes_is_refused_on_a_slot_and_runs_here(self) -> None:
        self.game(with_kind("minutes", "200"))
        self.write(self.desk, RESOURCES, settings())
        self.assign(self.job())
        self.refused(self.differs("minutes", "200", "20"))
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None)]}))
        done = self.run_job("tools", "--here")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")

    def test_each_limit_that_differs_is_named_with_both_values(self) -> None:
        self.game(settings())
        self.assign(self.job())
        for limit, value, here, on_dev in (("minutes", "10", "20", "10"), ("emulators", "4", "0", "4"), ("groups", "[sim]", "[]", "['sim']"),
                                           ("retries", "2", "1", "2")):
            with self.subTest(limit):
                self.write(self.desk, RESOURCES, with_kind(limit, value))
                self.push(f"dev has other {limit}")
                self.refused(self.differs(limit, here, on_dev))

    def test_a_detached_list_that_differs_is_named_with_both_values(self) -> None:
        def listing(value: str) -> str:
            return settings().replace("  script-check:\n", f"  script-check:\n    detached: {value}\n") if value else settings()

        self.game(listing("[tests/a.sh]"))
        self.assign(self.job())
        for theirs, on_dev in (("", "None"), ("[tests/b.sh]", "['tests/b.sh']"), ("[tests/a.sh, tests/b.sh]", "['tests/a.sh', 'tests/b.sh']")):
            with self.subTest(on_dev=on_dev):
                self.write(self.desk, RESOURCES, listing(theirs))
                self.assertIn("\njob_kinds:\n", listing(theirs))
                self.push(f"dev lists {on_dev}")
                self.refused(self.differs("detached", "['tests/a.sh']", on_dev))

    def test_a_detached_list_that_only_dev_has_refuses_the_job(self) -> None:
        self.game(settings())
        self.write(self.desk, RESOURCES, settings().replace("  script-check:\n", "  script-check:\n    detached: [tests/a.sh]\n"))
        self.assign(self.job())
        self.refused(self.differs("detached", "None", "['tests/a.sh']"))

    def test_another_kinds_limits_do_not_matter(self) -> None:
        self.game(settings())
        self.write(self.desk, RESOURCES, with_kind("minutes", "1", "smoke"))
        self.assign(self.job())
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))


# a made-up simulator kind, and a stand-in that reads its --out as sim.py does: a fight whose row the file has is not
# fought again, and the new rows are appended to it
SIM_KIND = ('  made-sim:\n    priority: blocking-test\n    emulators: 0\n    cores: 1\n    groups: [sim]\n    minutes: 20\n    retries: 1\n'
            '    needs_model: false\n    commands:\n      - start: [python3, tests/made_sim.py]\n'
            '        rest: " -n [0-9]+ --out agents/results/rounds/[a-z0-9/_.-]+[.]csv( [A-Za-z0-9_.=-]+)*"\n')
MADE_SIM = """import csv, os, sys
out, teams = sys.argv[sys.argv.index('--out') + 1], int(sys.argv[sys.argv.index('-n') + 1])
new = not os.path.exists(out)
done = set() if new else {row['pair'] for row in csv.DictReader(open(out, newline=''))}
os.makedirs(os.path.dirname(out), exist_ok=True)
os.makedirs('agents/runs', exist_ok=True)
with open(out, 'a', newline='') as file, open('agents/runs/fought.txt', 'a') as fought:
    writer = csv.DictWriter(file, ['pair', 'outcome'])
    if new:
        writer.writeheader()
    for pair in range(teams):
        if str(pair) not in done:
            if pair >= 4 and os.path.exists('agents/runs/breaks'):
                sys.exit(1)
            writer.writerow({'pair': pair, 'outcome': 'won'})
            fought.write(f'{pair} ')
"""
JOBS = "agents/results/rounds/r1/jobs"
EARLIER = f"{JOBS}/first/sim.csv"


def rows(*pairs: int, header: bool = True) -> bytes:
    return (b"pair,outcome\r\n" if header else b"") + b"".join(b"%d,won\r\n" % pair for pair in pairs)


def sha(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def run_of(n: int = 3, **other) -> dict:
    """One run of a settings file as sim.py writes it, with the made-up ROM: `other` is a setting that is another."""
    made = {"mode": "controlled", "seed": 0, "skill": "average", "healed": False, "levers": {"all": {}}, "rom": sha(b"a made-up ROM"),
            "save": "s", "shapes": "h", "emulator": "e", "scripts": ["a", "b"], **other}
    config = sha(json.dumps(made, sort_keys=True).encode())[:12]
    return {"config": config, "settings": made, "options": {"n": n}, "run": f"{config}-{n}"}


def settings_file(*runs: dict) -> bytes:
    return json.dumps({"runs": list(runs) or [run_of()]}, indent=1).encode()


def beside(result: str) -> str:
    return re.sub(r"[.]csv([.]gz)?$", ".json", result)


class TopUp(Made):
    """A top-up names earlier result files of its round with their sha1; their rows are in its folder before it starts."""

    def setUp(self) -> None:
        super().setUp()
        self.made = settings(APPROVED.replace("[script-check]", "[made-sim]"), SIM_KIND)

    def game(self, resources: str = "") -> None:
        super().game(resources or self.made)
        self.write(self.desk, "tests/made_sim.py", MADE_SIM)
        self.commit = self.push("the stand-in simulator")
        self.git(self.work, "pull", "-q")

    def stored(self, files: dict[str, bytes], links: dict[str, str] | None = None) -> None:
        """These files in a commit that `dev` holds and the machine has checked out: the job's commit from here on.
        Beside each result lies its settings file, as the simulator leaves it, unless `files` names it: None, not at all."""
        files = {**{beside(path): settings_file() for path in files if path.endswith((".csv", ".csv.gz"))}, **files}
        files = {path: data for path, data in files.items() if data is not None}
        for path, data in files.items():
            (self.desk / path).parent.mkdir(parents=True, exist_ok=True)
            (self.desk / path).write_bytes(data)
        for path, target in (links or {}).items():
            (self.desk / path).parent.mkdir(parents=True, exist_ok=True)
            os.symlink(target, self.desk / path)
        self.commit = self.push("stored results")
        self.git(self.work, "pull", "-q")

    def sim(self, name: str, teams: int, mode: str = "--mode controlled", **more) -> dict:
        command = ["python3", "tests/made_sim.py", "-n", str(teams), "--out", f"{JOBS}/{name}/sim.csv", *mode.split()]
        return self.job(name, kind="made-sim", command=command, round="r1", **more)

    def done(self, name: str, *words: str) -> None:
        done = self.run_job(name, *words or ("--slot", "3"))
        self.assertEqual((done.returncode, done.stderr), (0, ""))

    def record(self, name: str, attempt: int = 1) -> dict:
        return json.loads((self.work / JOBS / name / f"record-try{attempt}.json").read_text())

    def fought(self) -> list[int]:
        path = self.work / "agents/runs/fought.txt"
        return [int(word) for word in path.read_text().split()] if path.exists() else []

    def refused(self, why: str, *words: str) -> None:
        done = self.run_job(*words or ("second", "--slot", "3"))
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(why, done.stderr)
        self.assertFalse((self.work / JOBS / "second").exists())  # nothing was written into the job's folder
        self.assertEqual(self.fought(), [])

    def test_the_second_job_holds_the_first_ones_rows_and_is_asked_only_for_the_new_ones(self) -> None:
        self.game()
        self.assign(self.sim("first", 3))
        self.done("first")
        first = (self.work / EARLIER).read_bytes()
        self.assertEqual((first, self.fought()), (rows(0, 1, 2), [0, 1, 2]))
        self.assertNotIn("builds_on", self.record("first"))
        shutil.rmtree(self.work / "agents/results")  # the orchestrator collects it into a commit that `dev` holds
        self.stored({EARLIER: first})
        self.assign(self.sim("second", 5, builds_on=[[EARLIER, sha(first)]]))
        self.done("second")
        self.assertEqual(self.fought(), [0, 1, 2, 3, 4])  # the second job fought 3 and 4 and nothing else
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2, 3, 4))
        self.assertEqual(self.record("second")["builds_on"], [[EARLIER, sha(first)]])
        self.assertEqual((self.work / EARLIER).read_bytes(), first)

    def test_a_packed_file_and_a_second_one_go_into_one_file_with_one_header(self) -> None:
        packed, plain = gzip.compress(rows(0, 1), mtime=0), rows(2)[:-2]  # the last one without its line's end
        self.game()
        self.stored({f"{EARLIER}.gz": packed, f"{JOBS}/more/sim.csv": plain})
        self.assign(self.sim("second", 4, builds_on=[[f"{EARLIER}.gz", sha(packed)], [f"{JOBS}/more/sim.csv", sha(plain)]]))
        self.done("second")
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2, 3))
        self.assertEqual(self.fought(), [3])
        self.assertEqual((self.work / f"{EARLIER}.gz").read_bytes(), packed)

    def test_a_file_that_is_not_as_the_job_names_it_refuses_the_job_before_anything_is_written(self) -> None:
        other, broken, packed = b"team,outcome\r\n7,won\r\n", b"not packed at all\r\n", gzip.compress(rows(0), mtime=0)
        self.game()
        self.stored({EARLIER: rows(0, 1), f"{JOBS}/other/sim.csv": other, f"{JOBS}/broken/sim.csv.gz": broken,
                     f"{JOBS}/cut/sim.csv.gz": packed[:-6], f"{JOBS}/empty/sim.csv": b"", f"{JOBS}/packed/sim.csv.gz": packed,
                     "agents/results/rounds/r2/jobs/first/sim.csv": rows(0, 1)},
                    links={f"{JOBS}/link/sim.csv": "../first/sim.csv", f"{JOBS}/linked": "first"})
        (self.work / JOBS / "local").mkdir()
        (self.work / JOBS / "local/sim.csv").write_bytes(rows(0))  # the right bytes, in no commit
        good = [EARLIER, sha(rows(0, 1))]
        for why, builds_on in (
                ("whose sha1", [[EARLIER, "0" * 40]]),
                ("whose sha1", [[f"{JOBS}/packed/sim.csv.gz", sha(rows(0))]]),  # the unpacked rows' sha1: the stored file's is named
                ("whose sha1", [good, [f"{JOBS}/other/sim.csv", "0" * 40]]),
                ("is not here as a file", [[f"{JOBS}/gone/sim.csv", "0" * 40]]),
                ("is a link or is reached through one", [[f"{JOBS}/link/sim.csv", sha(rows(0, 1))]]),
                ("is a link or is reached through one", [[f"{JOBS}/linked/sim.csv", sha(rows(0, 1))]]),
                ("is not here as the job's commit", [[f"{JOBS}/local/sim.csv", sha(rows(0))]]),
                ("cannot be unpacked", [[f"{JOBS}/broken/sim.csv.gz", sha(broken)]]),
                ("cannot be unpacked", [[f"{JOBS}/cut/sim.csv.gz", sha(packed[:-6])]]),
                ("has no header line", [[f"{JOBS}/empty/sim.csv", sha(b"")]]),
                ("whose columns are not those of the first", [good, [f"{JOBS}/other/sim.csv", sha(other)]]),
                ("the queue's entry is not whole", [["agents/results/rounds/r2/jobs/first/sim.csv", sha(rows(0, 1))]]),
                ("the queue's entry is not whole", [[f"{JOBS}/../../r2/jobs/first/sim.csv", sha(rows(0, 1))]]),
                ("the queue's entry is not whole", [[str(self.work / EARLIER), sha(rows(0, 1))]])):
            with self.subTest(why, builds_on=builds_on):
                self.assign(self.sim("second", 3, builds_on=builds_on))
                self.refused(why)

    def test_a_job_that_runs_here_is_not_said_to_run_when_its_earlier_file_is_refused(self) -> None:
        self.game()
        self.stored({EARLIER: rows(0)})
        queue = json.dumps({"jobs": [self.sim("second", 3, where="here", state="waiting", slot=None, builds_on=[[EARLIER, "0" * 40]])]})
        self.write(self.work, QUEUE, queue)
        self.refused("whose sha1", "second", "--here")
        self.assertEqual((self.work / QUEUE).read_text(), queue)

    def test_a_retry_has_the_earlier_rows_once_and_keeps_what_the_failed_try_fought(self) -> None:
        self.game()
        self.stored({EARLIER: rows(0, 1, 2)})
        self.write(self.work, "agents/runs/breaks", "")
        self.assign(self.sim("second", 6, builds_on=[[EARLIER, sha(rows(0, 1, 2))]]))
        self.assertEqual(self.run_job("second", "--slot", "3").returncode, 1)
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2, 3))
        (self.work / "agents/runs/breaks").unlink()
        self.assign(self.sim("second", 6, builds_on=[[EARLIER, sha(rows(0, 1, 2))]], tries=1))
        self.done("second")
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2, 3, 4, 5))
        self.assertEqual(self.fought(), [3, 4, 5])
        self.assertEqual(self.record("second", 2)["builds_on"], [[EARLIER, sha(rows(0, 1, 2))]])

    def test_an_out_file_that_is_there_and_is_not_the_copy_is_left_as_it_is(self) -> None:
        self.game()
        self.stored({EARLIER: rows(0, 1)})
        self.assign(self.sim("second", 3, builds_on=[[EARLIER, sha(rows(0, 1))]]))
        out = self.work / JOBS / "second/sim.csv"
        out.parent.mkdir(parents=True)
        for why, make in (("does not begin with the rows it builds on", lambda: out.write_bytes(rows(7))),
                          ("is a link or is reached through one", lambda: os.symlink("../first/sim.csv", out))):
            with self.subTest(why):
                out.unlink(missing_ok=True)
                make()
                before = out.read_bytes()
                done = self.run_job("second", "--slot", "3")
                self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
                self.assertIn(why, done.stderr)
                self.assertEqual((out.read_bytes(), (self.work / EARLIER).read_bytes(), self.fought()), (before, rows(0, 1), []))

    def test_earlier_rows_of_another_rom_refuse_the_job_with_nothing_written(self) -> None:
        other, more = run_of(rom="0" * 40), f"{JOBS}/more/sim.csv"
        self.game()
        for name, first, second in (("the first file", [other], [run_of()]), ("the second", [run_of()], [other]),
                                    ("a later run", [run_of(), run_of(4, rom="0" * 40)], [run_of()]),
                                    ("played mode", [run_of(mode="played", rom="0" * 40)], [run_of(mode="played")])):
            with self.subTest(name):
                self.stored({EARLIER: rows(0), more: rows(1), beside(EARLIER): settings_file(*first), beside(more): settings_file(*second)})
                self.assign(self.sim("second", 3, builds_on=[[EARLIER, sha(rows(0))], [more, sha(rows(1))]]))
                self.refused(f"has the `rom` '0000000000' and the job's ROM is {sha(b'a made-up ROM')[:10]}")

    def test_earlier_files_of_other_settings_refuse_the_job_and_the_line_names_the_setting(self) -> None:
        more = f"{JOBS}/more/sim.csv"
        self.game()
        named = [[EARLIER, sha(rows(0))], [more, sha(rows(1))]]
        for why, first, second in (("`skill`", [run_of()], [run_of(skill="weak")]),
                                   ("`levers`", [run_of()], [run_of(levers={"all": {"catch": 1}})]),
                                   ("`healed`", [run_of(mode="played")], [run_of(mode="played", healed=True)]),
                                   ("`seed`, `scripts`", [run_of()], [run_of(seed=1, scripts=["c"])]),
                                   ("`config`", [run_of()], [{**run_of(), "config": "another"}]),
                                   ("`emulator`", [run_of(), run_of(4, emulator="f")], [run_of()])):
            with self.subTest(why):
                self.stored({EARLIER: rows(0), more: rows(1), beside(EARLIER): settings_file(*first), beside(more): settings_file(*second)})
                self.assign(self.sim("second", 3, builds_on=named))
                self.refused(f"has a run with another {why} than the first run of {beside(EARLIER)}")

    def test_earlier_files_that_agree_run_with_the_first_ones_settings_beside_the_rows(self) -> None:
        packed, more = gzip.compress(rows(0, 1), mtime=0), f"{JOBS}/more/sim.csv"
        first, second = settings_file(run_of()), settings_file(run_of(7), run_of(9))  # other options: sim.py compares none
        self.game()
        self.stored({f"{EARLIER}.gz": packed, more: rows(2), beside(EARLIER): first, beside(more): second})
        self.assign(self.sim("second", 4, builds_on=[[f"{EARLIER}.gz", sha(packed)], [more, sha(rows(2))]]))
        self.done("second")
        self.assertEqual((self.work / JOBS / "second/sim.json").read_bytes(), first)
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2, 3))
        self.assertEqual(sorted(path.name for path in (self.work / JOBS / "second").iterdir()), ["record-try1.json", "sim.csv", "sim.json"])

    def test_a_settings_file_that_is_not_as_it_must_be_refuses_the_job_before_anything_is_written(self) -> None:
        self.game()
        named, path = [[EARLIER, sha(rows(0))]], self.work / beside(EARLIER)
        unread = "cannot be read as the simulator's settings file"
        for why, data, make in (
                ("is not here as a file", None, None),
                ("is a link or is reached through one", None, lambda: os.symlink("elsewhere.json", path)),
                ("is not here as the job's commit", None, lambda: path.write_bytes(settings_file())),
                ("is not here as the job's commit", settings_file(), lambda: path.write_bytes(settings_file(run_of(8)))),
                (unread, b"not json", None), (unread, b"\xff\xfe\x00", None), (unread, b"[]", None), (unread, b'{"runs": []}', None),
                (unread, b'{"runs": [7]}', None), (unread, b'{"runs": [{"config": "c", "run": "r"}]}', None), (unread, b"[" * 100_000, None)):
            with self.subTest(why, data=data and data[:40]):
                self.stored({EARLIER: rows(0), beside(EARLIER): data, f"{JOBS}/turn": repr((why, data and data[:40], make is None)).encode()})
                if data is None:
                    path.unlink(missing_ok=True)
                if make:
                    make()
                self.assign(self.sim("second", 3, builds_on=named))
                self.refused(f"whose settings file {beside(EARLIER)} {why}")
                if make:
                    path.unlink()
                    if data is not None:
                        self.git(self.work, "checkout", "-q", "--", beside(EARLIER))

    def test_an_earlier_trys_settings_file_is_kept_when_it_begins_with_the_copied_runs(self) -> None:
        first = settings_file(run_of())
        self.game()
        self.stored({EARLIER: rows(0, 1), beside(EARLIER): first})
        job = self.sim("second", 3, builds_on=[[EARLIER, sha(rows(0, 1))]])
        left, out = self.work / JOBS / "second/sim.json", self.work / JOBS / "second/sim.csv"
        left.parent.mkdir(parents=True)
        self.assign(job)
        for why, make in (("does not begin with the runs of the one it builds on", lambda: left.write_bytes(settings_file(run_of(skill="weak")))),
                          ("has a run with another `skill` than the rows it builds on", lambda: left.write_bytes(settings_file(run_of(), run_of(4, skill="weak")))),
                          ("cannot be read as the simulator's settings file", lambda: left.write_bytes(first[:40])),
                          ("is not a file", lambda: left.mkdir()),
                          ("is a link or is reached through one", lambda: os.symlink("../first/sim.json", left))):
            with self.subTest(why):
                make()
                before = None if left.is_dir() else left.read_bytes()
                done = self.run_job("second", "--slot", "3")
                self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
                self.assertIn(why, done.stderr)
                self.assertEqual((None if left.is_dir() else left.read_bytes(), [path.name for path in left.parent.iterdir()], self.fought()),
                                 (before, ["sim.json"], []))
                left.rmdir() if left.is_dir() else left.unlink()
        for attempt, kept in enumerate((first, settings_file(run_of(), run_of(4)))):  # as copied, and with the run sim.py added
            with self.subTest(attempt=attempt):
                out.unlink(missing_ok=True)
                left.write_bytes(kept)
                if attempt:
                    self.assign({**job, "tries": attempt})
                self.done("second")
                self.assertEqual((left.read_bytes(), out.read_bytes()), (kept, rows(0, 1, 2)))

    def test_a_top_up_that_does_not_ask_for_the_controlled_mode_is_refused_with_nothing_written(self) -> None:
        self.game()
        self.stored({EARLIER: rows(0, 1)})
        named = [[EARLIER, sha(rows(0, 1))]]
        why = "it has `builds_on` and its command does not ask for `--mode controlled`"
        for words in ("", "--mode played", "--mode controlled --mode played", "--mode=controlled", "--mo controlled",
                      "--mode controlled --mo played", "--mode controlled --m=played", "--mode controlled --mode", "--mode Controlled",
                      "--types controlled", "--mode controlled --config made.json", "--mode controlled --conf=made.json"):
            with self.subTest(words=words):
                shutil.rmtree(self.work / JOBS / "second", ignore_errors=True)  # what a case that was let through left
                (self.work / "agents/runs/fought.txt").unlink(missing_ok=True)
                self.assign(self.sim("second", 3, words, builds_on=named))
                self.refused(why)  # exit 3, one line, no job folder (so no --out file and no settings file), nothing fought
                with open(self.root / "locks/job-second.lock") as handle:  # this raises while a run holds the job
                    fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for words in ("", "--mode played"):
            with self.subTest("here", words=words):
                shutil.rmtree(self.work / JOBS / "second", ignore_errors=True)
                queue = json.dumps({"jobs": [self.sim("second", 3, words, where="here", state="waiting", slot=None, builds_on=named)]})
                self.write(self.work, QUEUE, queue)
                self.refused(why, "second", "--here")
                self.assertEqual((self.work / QUEUE).read_text(), queue)  # the queue records no start

    def test_the_last_mode_decides_for_a_top_up_and_a_job_without_builds_on_runs_in_either(self) -> None:
        self.game()
        self.stored({EARLIER: rows(0, 1)})
        named = [[EARLIER, sha(rows(0, 1))]]
        for name, words in (("plain", ""), ("played", "--mode played")):
            with self.subTest(name):
                self.assign(self.sim(name, 1, words))
                self.done(name)
        self.assign(self.sim("second", 3, "--mode controlled --mode played", builds_on=named))
        done = self.run_job("second", "--slot", "3")
        self.assertEqual((done.returncode, (self.work / JOBS / "second").exists()), (3, False), done.stderr)
        self.assertIn("does not ask for `--mode controlled`", done.stderr)
        self.assign(self.sim("second", 3, "--mode played --mode controlled", builds_on=named))
        self.done("second")
        self.assertEqual((self.work / JOBS / "second/sim.csv").read_bytes(), rows(0, 1, 2))

    def test_the_settings_compared_are_the_ones_the_simulator_hashes(self) -> None:
        tree = ast.parse((REPO / "agents/sim/sim.py").read_text())  # read, never imported: the module starts its main()
        made = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "settings_of"]
        scope = {"os": os, "argparse": argparse, "gba": mock.MagicMock(), "sha1": str, "SAVE": "", "HERE": "", "levers_of": lambda *_: {}}
        exec(compile(ast.Module(made, []), "sim.py", "exec"), scope)  # that one function, with stand-ins for what it reads
        names = set()
        for mode in ("played", "controlled"):
            names |= set(scope["settings_of"](argparse.Namespace(mode=mode, seed=0, skill="", healed=False, teams="real", replay=False,
                                                                 after_loss=False, levels="", shapes="", levers={})))
        self.assertEqual(sorted(run_job.SETTINGS), sorted(names))


class OneStateOfDev(Made):
    """A pool machine: the queue and the settings are those of one commit of `dev`, and a queue with an id twice runs
    neither entry."""

    def stand_in(self, script: str) -> None:
        """A `git` that does this and then the real one, for the runs of this test."""
        real = shutil.which("git")
        (self.root / "bin").mkdir()
        (self.root / "bin/git").write_text(f"#!/bin/sh\nreal={real}\nbox={self.root}\n{script}\nexec \"$real\" \"$@\"\n")
        (self.root / "bin/git").chmod(0o755)
        self.env["PATH"] = f"{self.root / 'bin'}{os.pathsep}{os.environ['PATH']}"

    def test_a_ref_moved_between_the_two_reads_does_not_mix_two_states_of_dev(self) -> None:
        self.game(settings(NOT_APPROVED))
        self.assign(self.job())  # the job, with no approval
        self.git(self.desk, "checkout", "-q", "-b", "later")
        self.write(self.desk, RESOURCES, settings(APPROVED))
        self.write(self.desk, QUEUE, json.dumps({"jobs": []}))
        self.git(self.desk, "commit", "-q", "-am", "an approval, and no job")
        self.git(self.desk, "push", "-q", "origin", "later")
        self.git(self.work, "fetch", "-q", "origin", "later")
        later = self.git(self.desk, "rev-parse", "HEAD")
        self.stand_in(f'case "$*" in *" show "*queue.json) "$real" "$@"; code=$?; "$real" -C "$box/work" update-ref refs/job-auth/dev {later}; exit $code;; esac')
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout), (3, ""), done.stderr)
        self.assertIn("no spending approval is recorded", done.stderr)
        self.assertEqual(self.git(self.work, "rev-parse", "refs/job-auth/dev"), later)  # it did move
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())

    def test_a_fetch_that_fails_is_tried_once_more(self) -> None:
        self.game(settings())
        self.assign(self.job())
        self.stand_in('case " $* " in *" fetch "*) echo x >> "$box/fetches"; if [ "$(wc -l < "$box/fetches")" = 1 ]; then echo "error: cannot lock ref" >&2; exit 1; fi;; esac')
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual((self.root / "fetches").read_text(), "x\nx\n")

    def test_a_fetch_that_fails_twice_is_not_tried_a_third_time(self) -> None:
        self.game(settings())
        self.assign(self.job())
        self.stand_in('case " $* " in *" fetch "*) echo x >> "$box/fetches"; exit 1;; esac')
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout, done.stderr),
                         (3, "", "job 'tools' does not run: `dev` could not be fetched (tried twice), so nothing says what this machine is to run\n"))
        self.assertEqual((self.root / "fetches").read_text(), "x\nx\n")
        self.assertFalse((self.work / "agents/runs/jobs").exists())

    def test_four_starts_at_once_give_one_run_and_three_that_say_the_job_is_taken(self) -> None:
        self.game(settings())
        self.assign(self.job(command=SLOW))
        # a fetch that holds the ref for a second and fails one that comes beside it, as git's lock on a ref does
        self.stand_in('case " $* " in *" fetch "*) if mkdir "$box/fetching" 2>/dev/null; then sleep 1; "$real" "$@"; code=$?; rmdir "$box/fetching"; exit $code; fi;\n'
                      'echo x >> "$box/beside"; echo "error: cannot lock ref" >&2; exit 1;; esac')
        starts = [subprocess.Popen(self.line("tools", "--slot", "3"), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=self.env) for _ in range(4)]
        self.addCleanup(lambda: [(start.kill(), start.communicate()) for start in starts if start.returncode is None])
        deadline = time.monotonic() + 60
        while sum(start.poll() is not None for start in starts) < 3:  # the one that runs waits to be let go
            self.assertLess(time.monotonic(), deadline, "three starts did not end")
            time.sleep(0.05)
        self.write(self.work, "agents/runs/release", "")
        ends = sorted((start.returncode if start.wait(timeout=60) is not None else None, *start.communicate()) for start in starts)
        self.assertEqual([code for code, _, _ in ends], [0, 3, 3, 3], ends)
        self.assertEqual([err for code, _, err in ends if code], ["job 'tools' does not run: it already runs on this machine\n"] * 3)
        self.assertEqual(sorted(self.files("tools")), ["record-try1.json"])
        self.assertFalse((self.root / "beside").exists())  # they took turns to fetch

    def test_an_id_that_the_queue_has_twice_runs_neither_entry(self) -> None:
        self.game(settings())
        self.assign(self.job(), self.job(slot=4, key="the other"))
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stdout, done.stderr),
                         (3, "", "job 'tools' does not run: the queue has more than one entry with its id, and which one is meant cannot be told\n"))
        self.assertFalse((self.work / "agents/runs/jobs").exists())


class WhatGitShows(Made):
    """A checkout whose git shows something else than it holds: a replace ref, a file git is told not to look at, and a
    tag's id in the place of a commit's."""

    def refused(self, why: str, *words: str) -> None:
        done = self.run_job(*words or ("tools", "--slot", "3"))
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(f"job 'tools' does not run: {why}", done.stderr)
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())
        self.assertFalse((self.work / "agents/runs/jobs").exists())

    def test_a_replace_ref_does_not_give_dev_an_approval(self) -> None:
        self.game(settings(APPROVED))
        self.write(self.desk, RESOURCES, settings(NOT_APPROVED))
        self.assign(self.job())
        self.git(self.work, "fetch", "-q", "origin")
        self.git(self.work, "replace", self.git(self.work, "rev-parse", f"origin/dev:{RESOURCES}"), self.git(self.work, "rev-parse", f"HEAD:{RESOURCES}"))
        self.refused("no spending approval is recorded")

    def test_a_replace_ref_does_not_make_other_sources_the_job_s_commit(self) -> None:
        self.game(settings())
        self.assign(self.job())
        self.write(self.work, "app/main.c", "int main(void) { return 1; }\n")
        self.git(self.work, "commit", "-q", "-am", "another game")
        self.git(self.work, "replace", self.commit, self.git(self.work, "rev-parse", "HEAD"))
        self.refused(f"the sources here are not those of the job's commit {self.commit[:10]}")

    def test_a_file_that_git_is_told_not_to_look_at_stops_the_job(self) -> None:
        self.game(settings())
        self.assign(self.job())
        for mark in ("assume-unchanged", "skip-worktree"):
            with self.subTest(mark):
                self.git(self.work, "update-index", f"--{mark}", "app/main.c")
                self.write(self.work, "app/main.c", "int main(void) { return 1; }\n")
                self.refused("git is told not to look at a file here (app/main.c: assume-unchanged or skip-worktree)")
                self.git(self.work, "update-index", f"--no-{mark}", "app/main.c")
                self.git(self.work, "checkout", "-q", "--", "app/main.c")

    def test_an_annotated_tag_s_id_is_not_a_job_s_commit(self) -> None:
        self.game(settings())
        self.git(self.desk, "tag", "-a", "-m", "a made-up tag", "v1", self.commit)
        self.git(self.desk, "push", "-q", "origin", "v1")
        self.git(self.work, "fetch", "-q", "origin", "tag", "v1")
        tag = self.git(self.work, "rev-parse", "v1")
        self.assertNotEqual(tag, self.commit)
        why = f"its commit {tag[:10]} is the id of a tag, not of a commit: a job names the commit itself"
        self.assign(self.job(commit=tag))
        self.refused(why)
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(commit=tag, where="here", state="waiting", slot=None)]}))
        self.refused(why, "tools", "--here")

    def test_the_id_of_a_tree_a_file_or_a_tag_of_a_tree_is_not_a_commit_that_is_missing(self) -> None:
        self.game(settings())
        tree = self.git(self.work, "rev-parse", "HEAD^{tree}")
        self.git(self.work, "tag", "-a", "-m", "a made-up tag of a tree", "of-a-tree", tree)
        for what, name, kind in (("a tree", tree, "tree"), ("a file", self.git(self.work, "rev-parse", "HEAD:app/main.c"), "blob"),
                                 ("a tag of a tree", self.git(self.work, "rev-parse", "of-a-tree"), "tag")):
            with self.subTest(what):
                self.assign(self.job(commit=name))
                self.refused(f"its commit {name[:10]} is the id of a {kind}, not of a commit: a job names the commit itself")


class RecordNotWritten(Made):
    """The command ran and its record cannot be written. The tool puts something in the record's way itself."""
    A_FOLDER = "import os\nos.makedirs('agents/runs/jobs/tools/record-try1.json')\n"  # in the record's own place
    A_FILE = ("import os, shutil, time\nwhile not os.path.exists('agents/runs/jobs/tools/still-running.json'):\n    time.sleep(0.02)\n"
              "shutil.rmtree('agents/runs/jobs/tools')\nopen('agents/runs/jobs/tools', 'w').close()\n")  # in the folder's place

    def tool(self, script: str) -> None:
        self.game(settings())
        self.write(self.desk, "tests/tools_check.py", script)
        self.commit = self.push("a tool that is in its record's way")
        self.git(self.work, "pull", "-q")

    def ran(self, done: subprocess.CompletedProcess, then: str = "") -> None:
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (1, "", 1), done.stderr)
        self.assertRegex(done.stderr, r"^job 'tools' ran \(done, exit code 0\), but its record agents/runs/jobs/tools/record-try1\.json "
                                      r"could not be written: \[Errno \d+\] [^\n]*" + re.escape(then) + r"\n$")
        self.assertNotIn("does not run", done.stderr)

    def test_on_a_slot_the_line_says_that_the_command_ran(self) -> None:
        for shape, script in (("a folder in the record's place", self.A_FOLDER), ("a file in the folder's place", self.A_FILE)):
            with self.subTest(shape):
                self.setUp()
                self.tool(script)
                self.assign(self.job())
                self.ran(self.run_job("tools", "--slot", "3"))

    def test_here_the_queue_still_has_the_job_as_running(self) -> None:
        self.tool(self.A_FOLDER)
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None)]}))
        self.ran(self.run_job("tools", "--here"), "; the queue still has it as running")
        self.assertEqual(json.loads((self.work / QUEUE).read_text())["jobs"][0]["state"], "running")


class NotStarted(Made):
    """A record that cannot be written where the command was never started, or ends with a code the locks also give."""

    def made(self, wait_minutes: str) -> None:
        text = settings(APPROVED.replace("[script-check]", "[made-up]"), MADE_UP)
        self.game(text.replace("  wait_minutes: 10 ", f"  wait_minutes: {wait_minutes} "))
        self.assign(self.job(kind="made-up", command=["python3", "tests/made_up.py"]))

    def in_the_way(self) -> None:
        """A folder takes the record's place while the run goes on."""
        self.until(self.work / "agents/runs/jobs/tools/still-running.json")
        (self.work / "agents/runs/jobs/tools/record-try1.json").mkdir()

    def waiting_run(self, env: dict) -> tuple[subprocess.Popen, subprocess.Popen]:
        """(a job that holds the group, this job's run, which waits for it with its record's place taken)."""
        holder = self.start([sys.executable, str(self.work / "agents/orchestrator/locks.py"), "run", "--job", "holder", "--kind", "made-up", "--", *SLOW])
        self.until(self.work / "agents/runs/slow.txt")
        run = subprocess.Popen(self.line("tools", "--slot", "3"), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env)
        self.addCleanup(lambda: run.returncode is None and (run.kill(), run.communicate()))
        self.in_the_way()
        return holder, run

    def said(self, run: subprocess.Popen, start: str) -> None:
        out, err = run.communicate(timeout=60)
        self.assertEqual((run.returncode, out), (1, ""), err)
        self.assertIn(f"{start} agents/runs/jobs/tools/record-try1.json could not be written: ", err.splitlines()[-1])

    def test_the_line_says_that_the_command_did_not_run_when_the_locks_were_not_had(self) -> None:
        self.made("0.05")  # the wait gives up after three seconds
        _, run = self.waiting_run(self.env)
        self.said(run, "job 'tools' did not run its command (lock-timeout, exit code 74), and its record")

    def test_and_when_the_command_could_not_be_started(self) -> None:
        self.made("1")
        (self.root / "bin").mkdir()
        os.symlink(shutil.which("git"), self.root / "bin/git")  # git and no python3, so the command cannot be started
        holder, run = self.waiting_run({**self.env, "PATH": str(self.root / "bin")})
        self.write(self.work, "agents/runs/release", "")
        self.assertEqual(holder.wait(timeout=60), 0)
        self.said(run, "job 'tools' did not run its command (failed, exit code 127), and its record")

    def test_a_command_that_ends_with_the_locks_own_code_did_run(self) -> None:
        self.game(settings())
        self.write(self.desk, "tests/tools_check.py", "import os, sys\nos.makedirs('agents/runs/jobs/tools/record-try1.json')\nsys.exit(74)\n")
        self.commit = self.push("a tool that ends with 74")
        self.git(self.work, "pull", "-q")
        self.assign(self.job())
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual(done.returncode, 1)
        self.assertIn("job 'tools' ran (lock-timeout, exit code 74), but its record", done.stderr)


class RecordCanBeKept(Made):
    """A job whose record cannot be kept does not start: the same line would run its command again."""

    def refused(self, why: str, *words: str) -> None:
        done = self.run_job(*words or ("tools", "--slot", "3"))
        self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (3, "", 1), done.stderr)
        self.assertIn(f"job 'tools' does not run: its record agents/runs/jobs/tools/record-try1.json {why}", done.stderr)
        self.assertFalse((self.work / "agents/runs/ran.txt").exists())

    def link(self, path: str) -> None:
        (self.work / path).parent.mkdir(parents=True, exist_ok=True)
        os.symlink(self.root / "nowhere/at-all", self.work / path)

    def test_a_link_to_nothing_in_the_records_place_stops_every_start(self) -> None:
        self.game(settings())
        self.assign(self.job())
        self.link("agents/runs/jobs/tools/record-try1.json")
        for attempt in (1, 2):
            with self.subTest(attempt):
                self.refused("is a link, so it cannot be kept")

    def test_a_file_that_cannot_be_made_beside_it_stops_the_job(self) -> None:
        self.game(settings())
        self.assign(self.job())
        (self.work / "agents/runs/jobs/tools/record-try1.json.part").mkdir(parents=True)
        self.refused("cannot be kept: ")

    def test_here_the_queue_is_left_as_it_was(self) -> None:
        for shape in ("a link to nothing", "a file in the folder's place"):
            with self.subTest(shape):
                self.setUp()
                self.game(settings())
                self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None)]}))
                before = (self.work / QUEUE).read_bytes()
                if shape == "a link to nothing":
                    self.link("agents/runs/jobs/tools/record-try1.json")
                    self.refused("is a link, so it cannot be kept", "tools", "--here")
                else:
                    self.write(self.work, "agents/runs/jobs/tools", "")
                    self.refused("cannot be kept: ", "tools", "--here")
                self.assertEqual((self.work / QUEUE).read_bytes(), before)

    def test_the_second_try_is_asked_about_its_own_record_and_a_cut_off_probe_does_not_stop_it(self) -> None:
        self.game(settings())
        self.assign(self.job(tries=1))
        self.write(self.work, "agents/runs/jobs/tools/record-try1.json", "of the first try")
        self.link("agents/runs/jobs/tools/record-try2.json")
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual(done.returncode, 3, done.stderr)
        self.assertIn("record-try2.json is a link", done.stderr)
        (self.work / "agents/runs/jobs/tools/record-try2.json").unlink()
        self.write(self.work, "agents/runs/jobs/tools/record-try2.json.part", "left by a run that was cut off")
        done = self.run_job("tools", "--slot", "3")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(sorted(self.files("tools")), ["record-try1.json", "record-try2.json"])


# a made-up kind that runs a stand-in for sim.py under its own name, and writes what sim.py writes
AS_SIM = ('  made-results:\n    priority: blocking-test\n    emulators: 0\n    cores: 1\n    groups: [sim]\n    minutes: 20\n    retries: 1\n'
          '    needs_model: false\n    commands:\n      - start: [python3, agents/sim/sim.py]\n'
          '        rest: " --out agents/results/rounds/[a-z0-9/_.-]+[.]csv --summary agents/results/rounds/[a-z0-9/_.-]+[.]csv( [a-z]+)?"\n')
STAND_IN_SIM = """import os, sys
out, summary = sys.argv[sys.argv.index('--out') + 1], sys.argv[sys.argv.index('--summary') + 1]
open(out, 'w').write('rows\\n')
open(out[:-4] + '.json', 'w').write('settings\\n')
if 'link' in sys.argv:
    os.symlink('sim.csv', summary)
elif 'none' not in sys.argv:
    open(summary, 'w').write('table\\n')
sys.exit(1 if 'fail' in sys.argv else 0)
"""


class ResultsInRecord(Made):
    """The record of a try that ended as done holds the size and sha1 of each file its command left."""

    def ran(self, name: str, *more: str) -> dict:
        folder = f"agents/results/rounds/r1/jobs/{name}"
        self.assign(self.job(name, kind="made-results", round="r1",
                             command=["python3", "agents/sim/sim.py", "--out", f"{folder}/sim.csv", "--summary", f"{folder}/sum.csv", *more]))
        done = self.run_job(name, "--slot", "3")
        self.assertEqual(done.returncode, 1 if "fail" in more else 0, done.stderr)
        return json.loads((self.work / folder / "record-try1.json").read_text())

    def made(self) -> None:
        self.game(settings(APPROVED.replace("[script-check]", "[script-check, made-results]"), AS_SIM))
        self.write(self.desk, "agents/sim/sim.py", STAND_IN_SIM)
        self.commit = self.push("the stand-in simulator")
        self.git(self.work, "pull", "-q")

    def result(self, name: str, file: str, text: bytes) -> dict:
        return {"path": f"agents/results/rounds/r1/jobs/{name}/{file}", "bytes": len(text), "sha1": sha(text)}

    def test_a_done_try_names_the_files_after_out_and_summary_and_the_settings_file(self) -> None:
        self.made()
        self.assertEqual(self.ran("whole")["results"], [self.result("whole", "sim.csv", b"rows\n"), self.result("whole", "sum.csv", b"table\n"),
                                                        self.result("whole", "sim.json", b"settings\n")])

    def test_a_file_that_is_not_there_or_is_a_link_is_not_listed(self) -> None:
        self.made()
        for name, more in (("without", "none"), ("linked", "link")):
            with self.subTest(name):
                self.assertEqual([r["path"].rsplit("/", 1)[1] for r in self.ran(name, more)["results"]], ["sim.csv", "sim.json"])
                (self.work / "agents/results/rounds/r1/jobs" / name / "sum.csv").unlink(missing_ok=True)

    def test_a_try_that_did_not_end_as_done_and_a_command_that_names_no_file_give_no_results(self) -> None:
        self.made()
        self.assign(self.job())  # first: a script-check runs only where nothing is new, and the other job leaves files
        self.assertEqual(self.run_job("tools", "--slot", "3").returncode, 0)
        self.assertNotIn("results", json.loads(self.files("tools")["record-try1.json"]))
        self.assertNotIn("results", self.ran("failed", "fail"))


class LastEvent(Made):
    def test_a_queue_that_refuses_the_last_event_is_told_apart_from_a_job_that_does_not_run(self) -> None:
        self.game(settings())
        self.write(self.desk, "tests/tools_check.py", "open('agents/orchestrator/queue.json', 'w').write('{\"jobs\": []}')\n")  # the job is gone when it ends
        self.commit = self.push("a tool that empties the queue")
        self.git(self.work, "pull", "-q")
        self.write(self.work, QUEUE, json.dumps({"jobs": [self.job(where="here", state="waiting", slot=None)]}))
        done = self.run_job("tools", "--here")
        self.assertEqual((done.returncode, done.stdout, done.stderr.count("\n")), (1, "", 1), done.stderr)
        self.assertRegex(done.stderr, r"^job 'tools' ran \(done, exit code 0\) and its record is agents/runs/jobs/tools/record-try1\.json, "
                                      r"but the queue did not take that it ended: the queue has no job tools")
        self.assertEqual(json.loads(self.files("tools")["record-try1.json"])["state"], "done")


if __name__ == "__main__":
    unittest.main()
