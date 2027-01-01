"""agents/orchestrator/gate_parts.py: a made-up repository with a made-up check in parts, a bare repository as its
origin, and clones of it as the check machines. No real check, machine, session or emulator is started, and nothing
is pushed anywhere real.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import hashlib
import json
import os
import re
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
import scheduler  # noqa: E402

TABLE = '''master:
  pushes_allowed: false
  why: "made up"
second_parties: [owner, qa-release]
tiers: [quick, build, play]
checks:
  lint:
    tier: quick
    kind: script-check
    command: [python3, tests/say.py, lint]
    pass: "^lint ok$"
  build:
    tier: build
    kind: script-check
    command: [python3, tests/say.py, build]
    pass: "^build ok$"
  long:
    tier: play
    kind: script-check
    command: [python3, tests/say.py, long]
    parts: [ONE, TWO, THREE, FOUR, FIVE]
    pass: "[0-9]+/[0-9]+ clean"
    equal: "([0-9]+)/([0-9]+) clean"
    needs_rom: true
always: [lint]
rules:
  - paths: ["src/**"]
    checks: [long]
    why: "the game"
  - paths: ["docs/**", "agents/**"]
    checks: []
    why: "the rest"
'''
SAY = '''import os, pathlib, sys, time
name, words = sys.argv[1], sys.argv[2:]
if name == "build":  # the made-up ROM is made of the made-up game
    pathlib.Path("app").mkdir(exist_ok=True)
    pathlib.Path("app/pokeemerald.gba").write_text("ROM of " + pathlib.Path("src/game.txt").read_text())
if name == "long":
    time.sleep(1)
    print(f"{len(words) or 5}/{len(words) or 5} clean")
else:
    print(f"{name} ok")
sys.exit(int(os.environ.get(f"SAY_{name.upper()}_CODE") or 0))
'''
YES = ("--yes-date", "2026-12-01", "--yes-words", "yes, made up")


class Kind(unittest.TestCase):
    """The kind gate-part as agents/config/resources.yaml has it."""

    def test_the_queue_takes_the_one_command_and_no_other_word(self) -> None:
        real = conf.load(REPO / "agents/config/resources.yaml")
        words = ["python3", "agents/orchestrator/pre_push.py", "--base", "1" * 40, "--only", "story", "--part", "2/5"]

        def refused(command: list[str]) -> str:
            return scheduler.Queue({"jobs": []}, real).refusal({"id": "one", "kind": "gate-part", "where": "pool", "commit": "1" * 40, "rom_sha1": "2" * 40, "key": "one", "command": command})

        self.assertEqual(refused(words), "")
        self.assertEqual(real["job_kinds"]["gate-part"]["groups"], [])
        self.assertEqual((real["job_kinds"]["gate-part"]["emulators"], real["job_kinds"]["gate-part"]["minutes"]), (0, 150))
        self.assertIn("gate-part", real["spending"]["covers"]["kinds"])
        for place, word in ((3, "origin/dev"), (3, "1" * 39), (4, "--skip"), (5, "../story"), (5, "--gate"), (6, "--without"), (7, "0/5"), (7, "2"), (7, "2/5/5"), (1, "agents/orchestrator/run_job.py")):
            with self.subTest(word=word):
                self.assertTrue(refused([*words[:place], word, *words[place + 1:]]))
        for more in (["--list"], ["--skip", "story"], ["x"]):
            self.assertIn("its command may only go on as", refused([*words, *more]))
        self.assertTrue(refused(words[:6]))  # the whole check is not a part


class Parts(unittest.TestCase):
    """`here` is the orchestrator's checkout, `dev` a second worktree of it on dev, and each machine a clone."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.here, self.dev, self.origin = self.root / "here", self.root / "dev", self.root / "origin.git"
        self.env = {**{name: value for name, value in os.environ.items() if not name.startswith(("GIT_", "MONOTYPE_", "SAY_"))},
                    "MONOTYPE_LOCKS": str(self.root / "locks"), "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig"), "GIT_CONFIG_NOSYSTEM": "1"}
        (self.root / "gitconfig").write_text("[user]\n\tname = made up\n\temail = made-up@example.invalid\n[init]\n\tdefaultBranch = dev\n[advice]\n\tdetachedHead = false\n")
        for name in ("pre_push.py", "conf.py", "locks.py", "scheduler.py", "run_job.py", "job_auth.py", "gate_parts.py"):
            (self.here / "agents/orchestrator").mkdir(parents=True, exist_ok=True)
            shutil.copy(HERE.parent / name, self.here / "agents/orchestrator" / name)
        settings = (REPO / "agents/config/resources.yaml").read_text()
        settings, found = re.subn(r'(?m)^    until: ".*"$', '    until: "2099-12-31T19:00:00Z"', settings)  # the real one ends; the machine's own clock is read here
        self.assertEqual(found, 2)  # the checks' and the builders'
        settings = re.sub(r'(?m)^  approved_on: ".*"$', '  approved_on: "2026-12-01"', settings)
        shutil.copytree(REPO / ".githooks", self.here / ".githooks")
        for path, text in {"agents/config/resources.yaml": settings, "agents/config/test-routing.yaml": TABLE, "tests/say.py": SAY, "src/game.txt": "one\n",
                           ".gitignore": "/app/pokeemerald.gba\nagents/runs/\n__pycache__/\n"}.items():
            self.write(path, text)
        subprocess.run(["git", "init", "-q", "--bare", str(self.origin)], check=True, env=self.env)
        self.git("init", "-q")
        self.git("remote", "add", "origin", str(self.origin))
        self.start = self.commit("the start")
        self.git("push", "-q", "origin", "dev")
        self.git("checkout", "-q", "-b", "claude/candidate")
        self.git("worktree", "add", "-q", str(self.dev), "dev")

    # -- the made-up world -----------------------------------------------------------------------------------------
    def write(self, path: str, text: str, at: Path | None = None) -> None:
        file = (at or self.here) / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def git(self, *words: str, at: Path | None = None) -> str:
        done = subprocess.run(["git", "-C", str(at or self.here), *words], capture_output=True, text=True, env=self.env)
        self.assertEqual(done.returncode, 0, f"git {' '.join(words)}: {done.stderr}")
        return done.stdout.strip()

    def commit(self, message: str, at: Path | None = None) -> str:
        self.git("add", "-A", at=at)
        self.git("commit", "-q", "-m", message, at=at)
        return self.git("rev-parse", "HEAD", at=at)

    def tool(self, script: str, *words: str, at: Path | None = None, code: int = 0, **env: str) -> str:
        """What one of the scripts prints, run in a checkout; it must end with this exit code."""
        at = at or self.here
        done = subprocess.run([sys.executable, str(at / "agents/orchestrator" / script), *words], capture_output=True, text=True, env={**self.env, **env}, timeout=100, cwd=at)
        self.assertEqual(done.returncode, code, f"{script} {' '.join(words)}\n{done.stdout}{done.stderr}")
        return done.stdout + done.stderr

    def candidate(self, text: str = "two\n") -> str:
        """The candidate commit, built here, with its build record committed after it."""
        self.write("src/game.txt", text)
        made = self.commit("the change")
        self.tool("pre_push.py", "--base", self.git("rev-parse", "origin/dev"), "--only", "build")
        self.commit("the build's record")
        return made

    def queued(self, made: str, base: str, n: int = 2) -> list[dict]:
        """The plan made and queued in the checkout of dev, each job given its slot, dev pushed."""
        out = self.root / f"plan-{made[:8]}.json"
        self.tool("gate_parts.py", "plan", "long", str(n), "--commit", made, "--base", base, "--built", str(self.here), "--out", str(out), *YES, at=self.dev)
        self.tool("scheduler.py", "add", str(out), at=self.dev)
        orders = self.tool("scheduler.py", "plan", at=self.dev)
        self.assertEqual(orders.count("START: slot"), n, orders)
        self.commit("the queue", at=self.dev)
        self.git("push", "-q", "origin", "dev", at=self.dev)
        return json.loads(out.read_text())["jobs"]

    def merged(self) -> str:
        self.git("merge", "-q", "--no-ff", "-m", "dev, with the queue", "dev")
        self.git("push", "-q", "origin", "claude/candidate")
        return self.git("rev-parse", "HEAD")

    def machine(self, slot: int, merge: str, base: str) -> Path:
        """A check machine as CHECKER.md brings it to the commit: a clone, the same one for every job of the slot."""
        at = self.root / f"machine-{slot}"
        if not at.exists():
            subprocess.run(["git", "clone", "-q", str(self.origin), str(at)], check=True, env=self.env)
        self.git("fetch", "-q", "origin", "claude/candidate", at=at)
        self.git("checkout", "-q", "--force", "--detach", merge, at=at)
        self.tool("pre_push.py", "--base", base, "--only", "build", at=at)
        return at

    def ready(self, n: int = 2) -> tuple[str, str, list[dict]]:
        """(the base, the merge commit, the jobs) with everything done up to the machines."""
        made, base = self.candidate(), self.start
        jobs = self.queued(made, base, n)
        return base, self.merged(), jobs

    def published(self, slot: int, at: Path, job: dict, **more) -> str:
        return self.tool("gate_parts.py", "publish", "--branch", f"claude/check-slot-{slot}", "--job", job["id"], at=at, **more)

    def fetched(self) -> list[str]:
        self.git("fetch", "-q", "origin", "+refs/heads/claude/check-slot-*:refs/remotes/origin/claude/check-slot-*")
        return self.git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/claude/check-slot-*").splitlines()

    def state(self, at: Path) -> tuple:
        """Everything about a checkout that publishing must leave alone."""
        git_dir = Path(self.git("rev-parse", "--absolute-git-dir", at=at))
        files = {str(file.relative_to(at)): file.read_bytes() for file in at.rglob("*") if file.is_file() and git_dir not in file.parents and "__pycache__" not in file.parts}
        return (git_dir / "HEAD").read_text(), self.git("ls-files", "--stage", at=at), self.git("status", "--porcelain", at=at), files, self.git("for-each-ref", "refs/heads", at=at)

    # -- plan ------------------------------------------------------------------------------------------------------
    def test_plan_writes_jobs_the_queue_takes(self) -> None:
        made = self.candidate()
        out = self.root / "plan.json"
        words = ("plan", "long", "2", "--commit", made, "--base", self.start, "--first-slot", "4", "--out", str(out), *YES)
        self.assertIn("2 jobs for", self.tool("gate_parts.py", *words, "--built", str(self.here), at=self.dev))
        jobs = json.loads(out.read_text())["jobs"]
        rom = hashlib.sha1((self.here / "app/pokeemerald.gba").read_bytes()).hexdigest()
        self.assertEqual([(job["kind"], job["where"], job["pin_slot"], job["commit"], job["rom_sha1"], job["owner_yes"]) for job in jobs],
                         [("gate-part", "pool", slot, made, rom, {"date": "2026-12-01", "words": "yes, made up"}) for slot in (4, 5)])
        self.assertEqual(jobs[1]["command"], ["python3", "agents/orchestrator/pre_push.py", "--base", self.start, "--only", "long", "--part", "2/2"])
        self.assertEqual(self.git("status", "--porcelain", at=self.dev), "")  # it wrote the plan and nothing else: no queue
        self.assertIn("is there already", self.tool("gate_parts.py", *words, code=2))
        self.tool("scheduler.py", "add", str(out), at=self.dev)
        self.assertIn("START: slot 4 takes " + jobs[0]["id"], self.tool("scheduler.py", "plan", at=self.dev))
        self.assertIn("the queue already has a job", self.tool("gate_parts.py", *words[:-6], "--out", str(self.root / "again.json"), *YES, "--built", str(self.here), at=self.dev, code=2))

    def test_plan_refuses_what_would_fail_on_the_machines(self) -> None:
        made = self.candidate()

        def refused(why: str, *words: str, at: Path | None = None) -> None:
            out = self.root / "refused.json"
            with self.subTest(why=why):
                self.assertIn(why, self.tool("gate_parts.py", "plan", *words, "--out", str(out), at=at, code=2))
                self.assertFalse(out.exists())

        whole = ("--commit", made, "--base", self.start)
        refused("no passing build record", "long", "2", *whole, *YES, at=self.dev)  # nothing is built in the checkout of dev
        refused("N from 1 to 5", "long", "6", *whole, *YES)
        refused("has no `parts`", "lint", "2", *whole, *YES)
        refused("has no check nothing", "nothing", "2", *whole, *YES)
        refused("the owner's yes is a day up to today", "long", "2", *whole, "--yes-date", "2099-01-01", "--yes-words", "yes")
        refused("the owner's yes is a day up to today", "long", "2", *whole, "--yes-date", "2026-12-01", "--yes-words", " ")
        refused("pin_slot is the number of one of the pool's slots", "long", "2", *whole, *YES, "--first-slot", "18")
        refused("does not need long", "long", "2", "--commit", self.start, "--base", self.start, *YES)
        rom = self.here / "app/pokeemerald.gba"
        kept = rom.read_text()
        rom.write_text("another ROM")
        refused("is not the one the build's record", "long", "2", *whole, *YES)
        rom.write_text(kept)
        self.write("src/more.txt", "x")  # a commit without a build of its own, though the ROM lies there
        refused("no passing build record", "long", "2", "--commit", self.commit("more"), "--base", self.start, *YES)
        self.write("tests/new.py", "", at=self.dev)  # dev went on with a tool: the machines would not have the job's sources
        refused("has sources that", "long", "2", "--commit", made, "--base", self.commit("a tool on dev", at=self.dev), *YES)

    # -- publish ---------------------------------------------------------------------------------------------------
    def test_publish_adds_the_records_and_leaves_the_checkout_alone(self) -> None:
        base, merge, jobs = self.ready()
        at = self.machine(1, merge, base)
        self.assertIn("no job has ended here", self.published(1, at, jobs[0], code=2))
        self.git("push", "-q", "origin", f"{self.start}:refs/heads/claude/check-slot-1")
        self.write("docs/earlier.md", "x")  # the branch has a commit of its own that the checked commit does not hold
        earlier = self.commit("an earlier commit of the branch")
        self.git("push", "-q", "origin", f"{earlier}:refs/heads/claude/check-slot-1")
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=at)
        before = self.state(at)
        self.assertIn("long part 1/2 passed; published on claude/check-slot-1 as ", self.published(1, at, jobs[0]))
        self.assertEqual(self.state(at), before)
        self.assertEqual(self.git("rev-parse", "HEAD", at=at), merge)
        (tip,) = self.fetched()
        self.assertEqual(self.git("rev-list", "--parents", "-n", "1", tip).split()[1:], [merge, earlier])
        self.assertEqual(self.git("diff", "--name-status", merge, tip).splitlines(),
                         [f"A\tagents/results/checks/{merge}/long.part-1-of-2.json", f"A\tagents/runs/jobs/{jobs[0]['id']}/record-try1.json"])
        message = self.git("log", "-1", "--format=%B", tip)
        self.assertEqual(message, f"Records: long part 1/2 for {merge[:10]}: passed (the job {jobs[0]['id']}, try 1)")
        first = self.git("rev-parse", tip)
        self.assertIn("already published", self.published(1, at, jobs[0]))  # again: no second commit
        self.assertEqual(self.git("rev-parse", *self.fetched()), first)

    def test_publish_keeps_the_machines_other_part_of_the_commit(self) -> None:
        base, merge, jobs = self.ready()
        at = self.machine(1, merge, base)
        queue = json.loads((self.dev / "agents/orchestrator/queue.json").read_text())  # both parts on slot 1, one after the other
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=at)
        self.published(1, at, jobs[0])
        queue["jobs"][0].update(state="done", slot=None)
        queue["jobs"][1].update(slot=1)
        self.write("agents/orchestrator/queue.json", json.dumps(queue), at=self.dev)
        self.commit("the second part goes to slot 1", at=self.dev)
        self.git("push", "-q", "origin", "dev", at=self.dev)
        self.tool("run_job.py", jobs[1]["id"], "--slot", "1", at=at)
        self.assertIn(f"the job that ended last here is {jobs[1]['id']}, not", self.published(1, at, jobs[0], code=2))
        self.published(1, at, jobs[1])
        self.tool("pre_push.py", "--base", base, "--only", "build")  # the ROM the parts are held against
        self.tool("gate_parts.py", "collect", "long", "--from", *self.fetched(), "--base", base)
        self.assertEqual(sorted(file.name for file in (self.here / f"agents/results/checks/{merge}").glob("long.*")), ["long.part-1-of-2.json", "long.part-2-of-2.json"])

    def test_publish_refuses(self) -> None:
        base, merge, jobs = self.ready()
        at = self.machine(1, merge, base)
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=at, code=1, SAY_LONG_CODE="1")  # a failed part has its records too
        part = at / f"agents/results/checks/{merge}/long.part-1-of-2.json"
        kept = part.read_text()

        def refused(why: str, branch: str = "claude/check-slot-1") -> None:
            with self.subTest(why=why):
                self.assertIn(why, self.tool("gate_parts.py", "publish", "--branch", branch, at=at, code=2))
                self.assertEqual(self.fetched(), [])

        self.git("checkout", "-q", "claude/candidate")
        self.write("src/later.txt", "later")  # the candidate's branch went on: a commit of records on it would drop this
        later = self.commit("later work")
        self.git("push", "-q", "origin", "claude/candidate")
        for branch in ("dev", "master", "claude/", "claude/a b", "claude/candidate", "claude/check-slot-", "claude/check-slot-0", "claude/check-slot-1x", "claude/check-slot-1/x"):
            refused("is not a check machine's own branch", branch)
        self.assertEqual(self.git("ls-remote", "origin", "refs/heads/claude/candidate").split()[0], later)
        refused("ran on slot 1, and claude/check-slot-2 is the branch of slot 2", "claude/check-slot-2")
        for changed in ({"commit": self.start}, {"check": "lint"}, {"part": {"k": 2, "n": 2}}):
            part.write_text(json.dumps({**json.loads(kept), **changed}))
            refused("names another commit, check or part")
        for changed in ({"rom_sha1": "0" * 40}, {"state": "passed"}, {"started": "2026-01-01T00:00:00Z", "ended": "2026-01-01T00:00:01Z"}):
            part.write_text(json.dumps({**json.loads(kept), **changed}))
            refused("is not the record the job")
        part.unlink()
        refused("the part has no record")
        part.write_text(kept)
        self.write("src/game.txt", "changed", at=at)
        refused("the checkout is not the checked commit")
        self.git("checkout", "-q", "--", "src/game.txt", at=at)
        self.write("src/new.txt", "new", at=at)
        refused("src/new.txt is changed or new")
        (at / "src/new.txt").unlink()
        alive = at / "agents/runs/jobs/other/still-running.json"
        self.write(str(alive.relative_to(at)), "{}", at=at)
        refused("the job other has not ended here")
        alive.unlink()
        self.assertIn("part 1/2 failed", self.published(1, at, jobs[0]))

    # -- collect ---------------------------------------------------------------------------------------------------
    def test_collect_says_what_is_missing_and_keeps_a_different_file(self) -> None:
        base, merge, jobs = self.ready()
        for slot in (1, 2):
            at = self.machine(slot, merge, base)
            self.tool("run_job.py", jobs[slot - 1]["id"], "--slot", str(slot), at=at)
            self.published(slot, at, jobs[slot - 1])
        one, two = self.fetched()
        self.tool("pre_push.py", "--base", base, "--without", "long")
        checks = self.here / f"agents/results/checks/{merge}"
        head, status = self.git("rev-parse", "HEAD"), self.git("status", "--porcelain")

        said = self.tool("gate_parts.py", "collect", "long", "--from", one, "--base", base, code=1)
        self.assertIn("parts here: 1/2; missing: 2/2", said)
        self.assertIn("the gate: long: part 2/2: no record", said)
        self.assertIn("would NOT count", said)
        self.assertEqual((self.git("rev-parse", "HEAD"), self.git("status", "--porcelain")), (head, status))  # nothing committed, nothing staged

        other = checks / "long.part-2-of-2.json"
        other.write_text("{}")  # a different file is here: it stays
        said = self.tool("gate_parts.py", "collect", "long", "--from", one, two, "--base", base, code=1)
        self.assertIn(f"{two}: long.part-2-of-2.json (passed): NOT copied: a different file is here, and it stays", said)
        self.assertIn(f"{one}: long.part-1-of-2.json (passed): already here", said)
        self.assertEqual(other.read_text(), "{}")

        other.unlink()
        build = checks / "build.json"  # the gate's own rule: a part counts only on the ROM that the build's record names
        kept = build.read_text()
        build.unlink()
        said = self.tool("gate_parts.py", "collect", "long", "--from", two, "--base", base, code=1)
        self.assertIn("the gate: long: part 1/2: it played a ROM", said)
        self.assertIn("the gate still asks for other things (1): build: no record", said)
        build.write_text(kept)
        said = self.tool("gate_parts.py", "collect", "long", "--from", one, two, "--base", base)
        self.assertIn("parts here: 1/2, 2/2; missing: none", said)
        self.assertIn(f"long: the gate counts what is here for {merge[:10]}", said)
        self.assertNotIn("still asks", said)
        self.assertIn("this checkout has no commit nowhere", self.tool("gate_parts.py", "collect", "long", "--from", "nowhere", "--base", base, code=2))

        self.write("src/game.txt", "three\n")  # another commit: the branches' records are not its own
        self.commit("another change")
        said = self.tool("gate_parts.py", "collect", "long", "--from", one, "--base", base, code=1)
        self.assertIn(f"{one}: no part record of long for ", said)

    def test_collect_takes_no_job_of_an_earlier_run(self) -> None:
        base, first, jobs = self.ready(3)
        for slot, job in enumerate(jobs, 1):
            at = self.machine(slot, first, base)
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at)
            self.published(slot, at, job)
        queue = json.loads((self.dev / "agents/orchestrator/queue.json").read_text())
        for job in queue["jobs"]:
            job.update(state="done", slot=None)
        self.write("agents/orchestrator/queue.json", json.dumps(queue), at=self.dev)
        self.commit("the first run is over", at=self.dev)
        second = self.queued(self.candidate("three\n"), base, 2)  # the same base: only the commit tells the runs apart
        merge = self.merged()
        for slot, job in enumerate(second, 1):
            at = self.machine(slot, merge, base)
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at)
            self.published(slot, at, job)
        self.tool("pre_push.py", "--base", base, "--without", "long")
        refs = self.fetched()
        self.assertEqual(len(refs), 3)
        for ref, job in zip(refs, second):  # and publishing did not carry the first run's record along
            self.assertEqual(self.git("ls-tree", "-r", "--name-only", ref, "agents/runs/jobs"), f"agents/runs/jobs/{job['id']}/record-try1.json")
        said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base, "--round", "second")
        self.assertIn(f"{refs[2]}: no part record of long for {merge[:10]}", said)
        self.assertEqual(sorted(file.name for file in (self.here / "agents/results/rounds/second/jobs").iterdir()), sorted(job["id"] for job in second))
        self.assertEqual(said.count("scheduler.py event started"), 2)
        for job in jobs:
            self.assertNotIn(job["id"], said)

    def test_collect_copies_no_record_that_cannot_count_and_a_failed_one(self) -> None:
        base, merge, jobs = self.ready()
        at = self.machine(1, merge, base)
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=at, code=1, SAY_LONG_CODE="1")
        self.published(1, at, jobs[0])
        (ref,) = self.fetched()
        checks = f"agents/results/checks/{merge}"
        file = f"{checks}/long.part-1-of-2.json"
        failed = json.loads(self.git("show", f"{ref}:{file}"))
        self.tool("pre_push.py", "--base", base, "--without", "long")
        passed = {**failed, "state": "passed", "why": "", "exit_code": 0}

        def branch(name: str, **records: dict) -> str:
            self.git("checkout", "-q", "--detach", merge, at=self.dev)
            for part, record in records.items():
                self.write(f"{checks}/long.{part.replace('_', '-')}.json", json.dumps(record), at=self.dev)
            self.commit(name, at=self.dev)
            self.git("branch", "-f", name, "HEAD", at=self.dev)
            return name

        def collected(*refs: str, code: int = 1, more: tuple = ()) -> str:
            return self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base, *more, code=code)

        for why, record in (("it played a ROM", {**passed, "rom_sha1": "0" * 40}), ("it played a ROM", {**failed, "rom_sha1": "0" * 40}),
                            ("another commit or another check", {**passed, "commit": self.start}), ("another part or of other words", {**passed, "part": {"k": 1, "n": 2, "words": ["TWO"]}}),
                            ("another command", {**passed, "command": ["true"]}), ("a part is not left out by itself", {**passed, "state": "skipped"})):
            with self.subTest(why=why, state=record["state"]):
                said = collected(branch("bad", part_1_of_2=record))
                self.assertRegex(said, rf"bad: long\.part-1-of-2\.json: NOT copied: it cannot count: .*{why}")
                self.assertFalse((self.here / file).exists())

        third = {**passed, "part": {"k": 1, "n": 3, "words": ["ONE", "FOUR"]}}
        mixed = branch("mixed", part_1_of_3=third)
        self.assertIn("more than one N (2, 3)", collected(ref, mixed, code=2))
        self.assertFalse((self.here / file).exists())
        said = collected(ref, mixed, more=("--parts", "2"))
        self.assertIn("mixed: long.part-1-of-3.json: not copied: it is not of the 2 parts", said)
        self.assertFalse((self.here / f"{checks}/long.part-1-of-3.json").exists())
        self.assertIn(f"{ref}: long.part-1-of-2.json (failed): copied", said)  # a true result
        self.assertIn(f"the orchestrator takes this file out by hand: {file}", said)
        self.assertIn("the gate: long: part 1/2: failed: exit code 1", said)
        kept = (self.here / file).read_bytes()
        good = {**passed, "last_lines": ["3/3 clean"], "judged_on": ["3/3 clean"]}
        again = branch("again", part_1_of_2=good)
        said = collected(again)
        self.assertIn("NOT copied: a different file is here", said)
        self.assertIn(f"the orchestrator takes this file out by hand: {file}", said)
        self.assertEqual((self.here / file).read_bytes(), kept)
        (self.here / file).unlink()
        self.assertIn("again: long.part-1-of-2.json (passed): copied", collected(again))

    def test_a_candidate_that_is_given_up_frees_its_slots_for_the_next_plan(self) -> None:
        """docs/WORKFLOWS.md, "When the candidate is given up": nothing was pushed, and the same machines take the new jobs.
        The third machine left nothing: no part record, and so no branch."""
        base, merge, jobs = self.ready(3)
        for slot, job in enumerate(jobs[:2], 1):
            at, bad = self.machine(slot, merge, base), slot == 1
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at, code=int(bad), **({"SAY_LONG_CODE": "1"} if bad else {}))
            self.published(slot, at, job)
        self.tool("pre_push.py", "--base", base, "--without", "long")
        refs = self.fetched()
        self.assertEqual(refs, ["origin/claude/check-slot-1", "origin/claude/check-slot-2"])
        said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, "origin/claude/check-slot-3", "--base", base, "--round", "given-up", code=2)
        self.assertEqual(said, "refused: this checkout has no commit origin/claude/check-slot-3\n")  # no event command, no folder
        self.assertFalse((self.here / "agents/results/rounds").exists())
        said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base, "--round", "given-up", code=1)
        self.assertNotIn(jobs[2]["id"], said)
        rounds = self.dev / "agents/results/rounds"
        rounds.mkdir(parents=True)
        shutil.move(self.here / "agents/results/rounds/given-up", rounds)
        for line in said.splitlines():
            if line.startswith("  python3 agents/orchestrator/scheduler.py event "):
                self.tool("scheduler.py", *line.split()[2:], at=self.dev)
        self.tool("scheduler.py", "event", "slot-lost", "--job", jobs[2]["id"], "--session-ended", at=self.dev)
        self.assertIn("1 done, 2 stopped", self.tool("scheduler.py", "status", at=self.dev))
        self.commit("what became of the jobs", at=self.dev)
        self.git("push", "-q", "origin", "dev", at=self.dev)
        base = self.git("rev-parse", "HEAD", at=self.dev)
        self.git("fetch", "-q", "origin", "dev")
        jobs = self.queued(self.candidate("fixed\n"), base, 3)  # it asserts three START lines
        self.assertEqual([job["slot"] for job in json.loads((self.dev / "agents/orchestrator/queue.json").read_text())["jobs"]], [None] * 3 + [1, 2, 3])
        merge = self.merged()
        for slot, job in enumerate(jobs, 1):
            at = self.machine(slot, merge, base)
            self.assertIn(f"{job['id']}: done", self.tool("run_job.py", job["id"], "--slot", str(slot), at=at))
            self.published(slot, at, job)
        self.tool("pre_push.py", "--base", base, "--without", "long")
        self.assertIn("the gate counts what is here", self.tool("gate_parts.py", "collect", "long", "--from", *self.fetched(), "--base", base))

    # -- later records of the same name (NAME.run-2.json), and the gate's kinds ------------------------------------
    def test_a_machines_second_run_of_a_part_is_published_collected_and_counted(self) -> None:
        settings = self.dev / "agents/config/resources.yaml"
        made_up, found = re.subn(r"(?s)(\n  gate-part:\n.*?\n    retries: )0", r"\g<1>1", settings.read_text())  # the real kind has none
        self.assertEqual(found, 1)
        settings.write_text(made_up)
        base = self.commit("a second try, made up", at=self.dev)
        self.git("push", "-q", "origin", "dev", at=self.dev)
        self.git("merge", "-q", "--ff-only", "dev")
        made = self.candidate()
        jobs = self.queued(made, base)
        merge = self.merged()
        checks = f"agents/results/checks/{merge}"
        first, second = self.machine(1, merge, base), self.machine(2, merge, base)
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=first, code=1, SAY_LONG_CODE="1")
        self.published(1, first, jobs[0])
        self.tool("run_job.py", jobs[1]["id"], "--slot", "2", at=second)
        self.published(2, second, jobs[1])
        self.tool("pre_push.py", "--base", base, "--without", "long")
        self.tool("gate_parts.py", "collect", "long", "--from", *self.fetched(), "--base", base, code=1)
        records = self.commit("the records, with the failed part's")
        self.git("push", "-q", "origin", "claude/candidate")
        self.tool("scheduler.py", "event", "failed", "--job", jobs[0]["id"], "--session-ended", at=self.dev)
        self.assertIn("START: slot 1 takes " + jobs[0]["id"], self.tool("scheduler.py", "plan", at=self.dev))
        self.commit("the second try", at=self.dev)
        self.git("push", "-q", "origin", "dev", at=self.dev)

        first = self.machine(1, records, base)  # the failed record is committed here, so the run writes run-2 beside it
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=first)
        self.assertIn("long part 1/2 passed; published on claude/check-slot-1 as ", self.published(1, first, jobs[0]))
        refs = self.fetched()
        self.assertEqual([name for name in self.git("ls-tree", "--name-only", refs[0], f"{checks}/").splitlines()],
                         [f"{checks}/long.part-1-of-2.json", f"{checks}/long.part-1-of-2.run-2.json"])
        said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base, "--round", "again")
        self.assertIn(f"{refs[0]}: long.part-1-of-2.run-2.json (passed): copied", said)
        self.assertIn("parts here: 1/2, 2/2; missing: none", said)
        self.assertIn("the gate counts what is here", said)
        self.assertNotIn("takes this file out by hand", said)  # the failed record has a later one beside it
        # the events of the try that is collected, not of the one before it, which the queue has already
        rounds = self.dev / "agents/results/rounds"
        rounds.mkdir(parents=True)
        shutil.move(self.here / "agents/results/rounds/again", rounds)
        events = [line.split()[2:] for line in said.splitlines() if line.startswith("  python3 agents/orchestrator/scheduler.py event ")]
        self.assertEqual([words[words.index("--job") + 1] for words in events], [jobs[0]["id"]] * 2 + [jobs[1]["id"]] * 2, said)
        self.assertIn("record-try2.json", " ".join(events[1]))
        for words in events:
            self.tool("scheduler.py", *words, at=self.dev)
        self.assertIn("2 done", self.tool("scheduler.py", "status", at=self.dev))

    def test_the_newest_build_record_names_the_rom_for_plan_and_collect(self) -> None:
        def built_twice(commit: str) -> None:
            """A build that fails, its record committed, then one that passes: build.run-2.json."""
            self.tool("pre_push.py", "--base", self.start, "--only", "build", code=1, SAY_BUILD_CODE="1")
            self.commit("the failed build's record")
            self.tool("pre_push.py", "--base", self.start, "--only", "build")
            self.assertTrue((self.here / f"agents/results/checks/{commit}/build.run-2.json").is_file())

        self.write("src/game.txt", "two\n")
        made = self.commit("the change")
        built_twice(made)
        self.commit("the second build's record")
        jobs = self.queued(made, self.start)
        rom = hashlib.sha1((self.here / "app/pokeemerald.gba").read_bytes()).hexdigest()
        self.assertEqual([job["rom_sha1"] for job in jobs], [rom, rom])
        merge = self.merged()
        for slot, job in enumerate(jobs, 1):
            at = self.machine(slot, merge, self.start)
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at)
            self.published(slot, at, job)
        built_twice(merge)
        said = self.tool("gate_parts.py", "collect", "long", "--from", *self.fetched(), "--base", self.start)
        self.assertNotIn("NOT copied", said)
        self.assertIn("the gate counts what is here", said)

    def test_collect_sorts_the_gates_reasons_by_their_kinds_whatever_they_say(self) -> None:
        """The sentences the sorting could lean on are worded anew in the checkout that collects: only what the gate
        says beside each of them is left to sort by."""
        guard = 'guards:\n  - name: stand-in\n    paths: ["tests/**", "src/**"]\n    why: "made up"\n'
        self.write("agents/config/test-routing.yaml", TABLE + guard)  # so the change asks for a second party's word too
        base, merge, jobs = self.ready()
        at = self.machine(1, merge, base)
        self.tool("run_job.py", jobs[0]["id"], "--slot", "1", at=at, code=1, SAY_LONG_CODE="1")
        self.published(1, at, jobs[0])
        (ref,) = self.fetched()
        self.tool("pre_push.py", "--base", base, "--only", "build")
        script = self.here / "agents/orchestrator/pre_push.py"
        text = script.read_text()
        for sentence, anew in (('f"{label}: it played a ROM (', 'f"{label}: the ROM it ran ('), ('f"guard {name}: {fault}"', 'f"the guard {name} says: {fault}"'),
                               ('f"part {k}/{n}: "', 'f"share {k} of {n}: "'), ('Problem(f"{name}: {one}"', 'Problem(f"check {name}, {one}"'),
                               ('none = f"no record for', 'none = f"nothing recorded for'),
                               ('f"{name}: part {which}" if which', 'f"check {name}, share {which}" if which'),
                               ("f\"{record.get('state')}: {record.get('why')}\"", "f\"it ended {record.get('state')}, because {record.get('why')}\"")):
            self.assertEqual(text.count(sentence), 1, sentence)
            text = text.replace(sentence, anew)
        script.write_text(text)
        said = self.tool("gate_parts.py", "collect", "long", "--from", ref, "--base", merge, code=1)  # a change that does not need the check
        self.assertIn(f"{ref}: long.part-1-of-2.json: NOT copied: it cannot count: the change from {merge[:10]} to here does not need long", said)
        build = self.here / f"agents/results/checks/{merge}/build.json"
        kept = build.read_text()
        build.write_text(json.dumps({**json.loads(kept), "rom_sha1": "0" * 40}))
        said = self.tool("gate_parts.py", "collect", "long", "--from", ref, "--base", base, code=1)
        (refused,) = [line for line in said.splitlines() if "NOT copied: it cannot count: " in line]
        self.assertIn(f"{ref}: long.part-1-of-2.json: NOT copied: it cannot count: check long, share 1/2: the ROM it ran (", refused)
        self.assertNotIn("share 2", refused)  # the other part is no reason
        build.write_text(kept)
        said = self.tool("gate_parts.py", "collect", "long", "--from", ref, "--base", base, code=1)
        self.assertIn(f"{ref}: long.part-1-of-2.json (failed): copied", said)  # that it failed is a result, no reason
        against = [line for line in said.splitlines() if line.startswith("the gate: ")]
        self.assertEqual([line.split(":")[1] for line in against], [" check long, share 1 of 2", " check long, share 2 of 2"], said)
        self.assertRegex(said, r"(?m)^the gate still asks for other things \(2\): check lint, nothing recorded.*; the guard stand-in says: ")

    def test_collect_names_a_record_of_another_file_mode(self) -> None:
        """`publish` writes 100644 only, so such a branch is made by hand."""
        base, merge, jobs = self.ready()
        for slot, job in enumerate(jobs, 1):
            at = self.machine(slot, merge, base)
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at)
            self.published(slot, at, job)
        one, two = self.fetched()
        self.tool("pre_push.py", "--base", base, "--without", "long")
        file = f"agents/results/checks/{merge}/long.part-1-of-2.json"
        job = f"agents/runs/jobs/{jobs[0]['id']}/record-try1.json"
        self.git("checkout", "-q", "--detach", one, at=self.dev)
        self.git("update-index", "--chmod=+x", file, job, at=self.dev)
        self.git("commit", "-q", "-m", "executable", at=self.dev)  # not self.commit: its `add -A` would take the bit off
        self.git("branch", "executable", "HEAD", at=self.dev)
        why = "NOT copied: its file mode is 100755, and publish writes 100644"

        said = self.tool("gate_parts.py", "collect", "long", "--from", "executable", two, "--base", base, code=1).splitlines()
        self.assertIn(f"executable: long.part-1-of-2.json: {why}", said)
        self.assertIn(f"executable: {job}: {why}", said)
        self.assertEqual(said[-1], "long: the gate would NOT count what is here")
        self.assertFalse((self.here / file).exists())

        said = self.tool("gate_parts.py", "collect", "long", "--from", one, two, "executable", "--base", base)  # the exit code stays 0
        self.assertIn(f"executable: long.part-1-of-2.json: {why}", said.splitlines())

    def test_the_last_line_names_what_was_not_copied_and_the_note_says_what_taking_a_file_out_does(self) -> None:
        base, merge, jobs = self.ready()
        for slot, job in enumerate(jobs, 1):
            at = self.machine(slot, merge, base)
            self.tool("run_job.py", job["id"], "--slot", str(slot), at=at)
            self.published(slot, at, job)
        refs = self.fetched()
        self.tool("pre_push.py", "--base", base, "--without", "long")
        checks = f"agents/results/checks/{merge}"
        passed = json.loads(self.git("show", f"{refs[0]}:{checks}/long.part-1-of-2.json"))
        counts = f"the gate counts what is here for {merge[:10]}, once {checks}/ is committed"

        def offered(branch: str, file: str, **changed) -> str:
            """A branch with another record of part 1."""
            self.git("checkout", "-q", "--detach", merge, at=self.dev)
            self.write(f"{checks}/{file}", json.dumps({**passed, **changed}), at=self.dev)
            self.commit(branch, at=self.dev)
            self.git("branch", "-f", branch, "HEAD", at=self.dev)
            return branch

        def collected(*more: str, code: int = 1) -> list[str]:
            return self.tool("gate_parts.py", "collect", "long", "--base", base, "--from", *refs, *more, code=code).splitlines()

        self.assertEqual(collected(code=0)[-1], f"long: {counts}")
        second = "long.part-1-of-2.run-2.json"  # the newest record of the part cannot count, the older one passed
        self.assertEqual(collected(offered("stale", second, rom_sha1="0" * 40))[-1], f"long: NOT copied: stale: {second} (it cannot count); {counts}")
        other = offered("other", "long.part-1-of-2.json", seconds=999)
        self.assertEqual(collected(other)[-1], f"long: NOT copied: other: long.part-1-of-2.json (a different file is here); {counts}")
        job = f"agents/results/rounds/made-up/jobs/{jobs[0]['id']}/record-try1.json"
        self.write(job, "{}")
        self.assertEqual(collected("--round", "made-up")[-1], f"long: NOT copied: {job} (a different file is here); {counts}")

        said = collected(offered("later", second, state="failed", why="exit code 1", exit_code=1))  # a failure above a pass
        self.assertIn(f"{second}: the part failed. Before its second try is collected, the orchestrator takes this file out by hand: {checks}/{second}. "
                      "Not where an older passing record of the part lies below it: taking this file out would make that record the newest again, and the "
                      "failure would be gone without a new run. There, commit this failed record and then run the part.", said)
        self.assertEqual(said[-1], "long: the gate would NOT count what is here")
        (self.here / checks / second).unlink()  # what the note warns of: no run, and the failure is gone
        self.assertEqual(collected(code=0)[-1], f"long: {counts}")

    # -- the order of events, agents/results/audit-dec30/plan.md, section 3 ----------------------------------------
    def test_the_order_of_events_twice_on_the_same_two_machines(self) -> None:
        self.git("config", "core.hooksPath", ".githooks")
        base = self.start
        for turn, text in enumerate(("two\n", "three\n"), 1):
            with self.subTest(turn=turn):
                made = self.candidate(text)  # 1: the candidate, built here
                out = self.root / f"plan-{turn}.json"  # 2: the jobs, planned and queued in a checkout of dev
                self.tool("gate_parts.py", "plan", "long", "2", "--commit", made, "--base", base, "--built", str(self.here), "--out", str(out), *YES, at=self.dev)
                jobs = json.loads(out.read_text())["jobs"]
                self.tool("scheduler.py", "add", str(out), at=self.dev)
                self.assertEqual(self.tool("scheduler.py", "plan", at=self.dev).count("START: slot"), 2)
                self.commit("the queue", at=self.dev)
                self.tool("pre_push.py", at=self.dev)
                self.commit("its records", at=self.dev)
                self.git("push", "-q", "origin", "dev", at=self.dev)
                merge = self.merged()  # 3
                self.assertEqual(len(self.git("rev-list", "--parents", "-n", "1", merge).split()), 3)
                for slot, job in enumerate(jobs, 1):  # 4: the machines, kept from the first turn; and the other checks here
                    at = self.machine(slot, merge, base)
                    self.assertIn(f"{job['id']}: done", self.tool("run_job.py", job["id"], "--slot", str(slot), at=at))
                    self.published(slot, at, job)  # 5
                self.tool("pre_push.py", "--base", base, "--without", "long")
                refs = self.fetched()
                self.assertEqual(len(refs), 2)
                self.assertIn("the gate counts what is here", self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base))
                records = self.commit("the records")
                self.assertEqual(self.tool("pre_push.py", "--gate", self.git("rev-parse", "origin/dev"), records), "")
                self.git("push", "-q", "origin", "HEAD:dev")  # through the hook
                said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, code=1)  # origin/dev holds the change now
                self.assertIn(f"give the same --base as in the runs (--base {base})", said)
                said = self.tool("gate_parts.py", "collect", "long", "--from", *refs, "--base", base, "--round", "made-up")  # 6: after the push
                self.git("merge", "-q", "--ff-only", "claude/candidate", at=self.dev)
                shutil.copytree(self.here / "agents/results/rounds", self.dev / "agents/results/rounds", dirs_exist_ok=True)
                shutil.rmtree(self.here / "agents/results/rounds/made-up")
                events = [line.split()[2:] for line in said.splitlines() if line.startswith("  python3 agents/orchestrator/scheduler.py event ")]
                self.assertEqual(len(events), 4)
                for words in events:
                    self.tool("scheduler.py", *words, at=self.dev)
                self.assertIn(f"{2 * turn} done", self.tool("scheduler.py", "status", at=self.dev).splitlines()[-1])
                self.commit("what happened", at=self.dev)
                self.tool("pre_push.py", at=self.dev)
                self.commit("the records of that", at=self.dev)
                self.git("push", "-q", "origin", "dev", at=self.dev)
                self.git("fetch", "-q", "origin")
                self.git("merge", "-q", "--ff-only", "origin/dev")
                base = self.git("rev-parse", "HEAD")


if __name__ == "__main__":
    unittest.main()
