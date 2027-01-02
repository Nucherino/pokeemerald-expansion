"""agents/orchestrator/sim_jobs.py: the stored planner lines and the planner's own printing, into made-up queues in a
temporary folder. plan.py only prints; nothing is fought or started, and the stored results are only read.

    python3 -m unittest agents/orchestrator/tests/test_sim_jobs.py
"""
import contextlib
import copy
import gzip
import hashlib
import io
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import scheduler  # noqa: E402
import sim_jobs  # noqa: E402

REAL = conf.load(REPO / "agents/config/resources.yaml")
NOW = "2027-01-05T10:00:00Z"
# good on every made-up day used here, from AT to NOW: seven days, the most a yes may run
YES = {"date": "2026-12-30", "words": "yes, run it", "until": "2027-01-06"}
AT = "2026-12-30T12:00:00Z"  # inside the real spending approval, which ends before NOW
# the day of the yes for the play test's round (TLS-331): on a day before it, that entry is a fault of the whole real approval
ON = "2027-01-02T12:00:00Z"
# an approval that covers every kind of job at NOW, after the real one's last moment: here only the owner's yes can hold a job
COVERED = {**REAL, "spending": {"approved": True, "approved_on": "2027-01-05", "owner_words": "yes, up to the first mark", "allowance_checked": "read from the account's page",
                                "marks": [1000000], "covers": {"kinds": list(REAL["job_kinds"]), "machines": 18, "until": "2027-02-01T00:00:00Z"}}}
LEVERS = sorted(REPO.glob("agents/results/lever_lines/first/*.sh"))


def said_yes(yes: dict) -> tuple:
    """The yes as the command line takes it."""
    return ("--yes-date", yes["date"], "--yes-words", yes["words"], "--yes-until", yes["until"])


def planner_words(lines: str) -> list[list[str]]:
    return [line.split() for line in lines.splitlines() if line.startswith("uv run agents/sim/sim.py ")]


def after(words: list[str], option: str) -> list[str]:
    """An option's words; read here on its own, so that the script's reading is not what checks itself."""
    rest = words[words.index(option) + 1:]
    return list(itertools.takewhile(lambda word: not re.match(r"--?[a-z]", word), rest))


def kept(words: list[str]) -> list[str]:
    """A line's or command's words apart from -j, --out and --summary, which the script places itself."""
    rest = list(words)
    for option in ("-j", "--out", "--summary"):
        at = rest.index(option)
        del rest[at:at + 2]
    return rest


def cells(commands: list[list[str]]) -> Counter:
    """Every (flags, boss, type, advice, level, teams) the commands fight, as often as they fight it."""
    return Counter((tuple(after(c, "--lever") if "--lever" in c else after(c, "--profile") if "--profile" in c else ()), *cell, after(c, "-n")[0])
                   for c in commands for cell in itertools.product(*(after(c, option) for option in ("--bosses", "--types", "--advice", "--delta"))))


def fought(commands: list[list[str]]) -> int:
    return sum(int(after(c, "-n")[0]) for c in commands for _ in itertools.product(*(after(c, option) for option in ("--bosses", "--types", "--advice", "--delta"))))


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "app").mkdir()
        (self.root / "app/pokeemerald.gba").write_bytes(b"a made-up ROM")
        self.queue, self.out = self.root / "queue.json", self.root / "plan.json"

    def run_script(self, *files, rate: str | None = "2.5", more: tuple = (), out: Path | None = None) -> tuple[int, str]:
        words = [*map(str, files), "--round", "made-up", "--commit", "HEAD", "--built", str(self.root), "--queue", str(self.queue),
                 "--out", str(out or self.out), *(("--rate", rate) if rate else ()), *more]
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                code = sim_jobs.main(words)
            except SystemExit as stop:
                code = stop.code
        return code, said.getvalue()

    def run_at(self, now: str, *files, **given) -> tuple[int, str]:
        """run_script at a made-up moment: a yes has a last day, so the machine's own day must not decide."""
        with mock.patch.object(scheduler, "now_text", return_value=now):
            return self.run_script(*files, **given)

    def lines(self, text: str) -> Path:
        path = self.root / "lines.txt"
        path.write_text(text)
        return path

    def jobs(self, path: Path | None = None) -> list[dict]:
        return json.loads((path or self.out).read_text())["jobs"]

    def add(self, path: Path | None = None) -> str:
        """`scheduler.py add` of the plan, into this folder's queue with this folder's locks."""
        done = subprocess.run([sys.executable, str(HERE.parent / "scheduler.py"), "--queue", str(self.queue), "add", str(path or self.out)],
                              capture_output=True, text=True, env={**os.environ, "MONOTYPE_LOCKS": str(self.root / "locks")})
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        return done.stdout


class Stored(Folder):
    def test_every_stored_line_is_queued_and_none_gets_a_slot_without_a_yes(self) -> None:
        # a queue for each run that was made, as the rounds were: the queue's own checks grow with its square
        rounds = [*(sorted(REPO.glob(f"agents/results/calibration_ctl/topup{n}/*.sh")) for n in (1, 2, 3)), LEVERS]
        self.assertEqual([len(files) for files in rounds], [18] * 4)
        keys, taken = [], 0
        for number, files in enumerate(rounds):
            with self.subTest(round=files[0].parent.name):
                self.queue, self.out = self.root / f"queue-{number}.json", self.root / f"plan-{number}.json"
                lines = [words for path in files for words in planner_words(path.read_text())]
                code, said = self.run_script(*files)
                self.assertEqual(code, 0, said[-2000:])
                jobs = self.jobs()
                self.assertEqual(len(jobs), len(lines))  # none of them is longer than a job may take
                self.assertNotIn("owner_yes", {name for job in jobs for name in job})
                self.assertIn(f"{len(jobs)} jobs: {len(jobs)} waiting", self.add())
                commands = [job["command"] for job in jobs]
                self.assertEqual(cells(commands), cells(lines))
                for job, words in zip(jobs, lines):
                    self.assertEqual(kept(job["command"]), kept(words))  # --mode too: without it sim.py fights played mode
                    self.assertEqual(after(job["command"], "-j"), after(words, "-j"))
                    folder = f"agents/results/rounds/made-up/jobs/{job['id']}/"
                    self.assertEqual(job["command"][3:8:2], ["-j", "--out", "--summary"])
                    self.assertTrue(job["command"][6].startswith(folder) and job["command"][8].startswith(folder), job["command"])
                keys += [job["key"] for job in jobs]
                taken += len(lines)
                if files is LEVERS:  # what agents/sim/README.md counts as the rows of the first lever run
                    self.assertEqual(fought(commands), 1008720)
                self.no_slot_without_a_yes(jobs)
        self.assertEqual((taken, len(set(keys))), (2713, 2713))

    def no_slot_without_a_yes(self, jobs: list[dict]) -> None:
        data = json.loads(self.queue.read_text())
        queue = scheduler.Queue(copy.deepcopy(data), COVERED)
        orders = queue.plan(NOW, record=True)
        self.assertEqual(len(orders), len(jobs))
        self.assertEqual([order for order in orders if not (order.startswith("HELD: ") and "no dated yes of the owner" in order)], [])
        self.assertEqual(queue.busy_slots(), {})
        # the same queue with a yes: nothing but the yes held them
        for job in data["jobs"]:
            job["owner_yes"] = dict(YES)
            job["owner_yes"]["digest"] = scheduler.digest_of(job)  # as `add` writes it: the yes names its job
        queue = scheduler.Queue(data, COVERED)
        queue.plan(NOW, record=True)
        self.assertEqual(len(queue.busy_slots()), REAL["pool"]["slots"] - REAL["pool"]["test_slots"])

    def test_a_job_for_here_without_a_yes_does_not_run(self) -> None:
        code, said = self.run_script(LEVERS[0], more=("--where", "here"))
        self.assertEqual(code, 0, said[-2000:])
        self.assertIn("the queue would hold", said)
        self.add()
        orders = scheduler.Queue(json.loads(self.queue.read_text()), COVERED).plan(NOW)
        self.assertTrue(orders and all(order.startswith("HELD: ") for order in orders), orders[:3])

    def test_the_yes_is_the_callers_and_is_written_as_given(self) -> None:
        code, said = self.run_at(AT, LEVERS[0], more=said_yes(YES))
        self.assertEqual(code, 0, said[-2000:])
        self.assertEqual([job["owner_yes"] for job in self.jobs()], [YES] * len(self.jobs()))
        # the real approval holds no entry for a round of the simulator: with a dated yes the queue still holds every one of
        # these jobs on a cloud machine. With a made-up entry for their round none is held up to its last moment and all are
        # held after it; an entry for another round covers none of them. The script is handed the time.
        self.assertEqual({job["where"] for job in self.jobs()}, {"pool"})
        last = "2026-12-31T19:00:00Z"
        entry = {"round": "made-up", "kinds": ["sim-share"], "machines": 18, "until": last, "approved_on": "2026-12-30", "owner_words": "yes"}
        uncovered = (f"the spending approval does not cover sim-share jobs: it covers {', '.join(REAL['spending']['covers']['kinds'])} "
                     "(spending.covers.kinds); any other job needs an entry for its round, and no entry covers sim-share jobs of the round "
                     "made-up (spending.rounds)")
        for name, of_round, now, why in (
                ("real", None, ON, uncovered), ("another", "another", AT, uncovered), ("last", "made-up", last, None),
                ("after", "made-up", "2026-12-31T19:00:01Z",
                 f"the spending approval covers the round made-up until {last}, and it is 2026-12-31T19:00:01Z (spending.rounds)")):
            settings = contextlib.nullcontext()  # the real file, as the script reads it
            if of_round:
                made_up = {**REAL, "spending": {**REAL["spending"], "rounds": [{**entry, "round": of_round}]}}
                settings = mock.patch.object(sim_jobs.conf, "load", return_value=made_up)
            out = self.root / f"{name}.json"
            with self.subTest(name), settings:
                code, said = self.run_at(now, LEVERS[0], more=said_yes(YES), out=out)
                self.assertEqual(code, 0, said[-2000:])
                self.assertEqual([line for line in said.splitlines() if line.startswith("the queue would hold")],
                                 [f"the queue would hold {len(self.jobs(out)):,} of them now: {why}"] if why else [])
        for more in (("--yes-date", YES["date"]), ("--yes-words", YES["words"]), said_yes({"date": "2999-01-01", "words": "yes", "until": "2999-01-02"}),
                     said_yes({**YES, "words": "  "})):
            code, said = self.run_at(AT, LEVERS[0], more=more, out=self.root / "refused.json")
            self.assertEqual(code, 2, said)
        self.assertFalse((self.root / "refused.json").exists())


class LastDay(Folder):
    """--yes-until, the last day of the owner's yes: the queue's own rule, asked before the plan is written."""

    LINE = ("uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY --types FIRE --advice full --delta 0 -n 63 "
            "--out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_sim_ctl_FIRE.csv")

    def test_the_yes_is_given_whole_or_not_at_all(self) -> None:
        words = [("--yes-date", YES["date"]), ("--yes-words", YES["words"]), ("--yes-until", YES["until"])]
        parts = [part for size in (1, 2) for part in itertools.combinations(words, size)]
        self.assertEqual(len(parts), 6)
        for part in parts:
            with self.subTest(given=[option for option, _ in part]):
                code, said = self.run_at(AT, self.lines(self.LINE), more=tuple(itertools.chain(*part)))
                self.assertEqual((code, len(said.splitlines())), (2, 1), said)
                self.assertIn("(--yes-date, --yes-words, --yes-until): all three, or none", said)
                self.assertFalse(self.out.exists())

    def test_a_yes_the_queue_would_not_take_or_would_hold_writes_no_file(self) -> None:
        # NOW is after the real spending approval's last moment too: that reason must not hide the yes's own
        for date, until, why in (("2026-12-30", "2027-01-04", "was good until 2027-01-04 (UTC), and that day is over"),
                                 ("2027-01-01", "2027-01-09", "runs 8 days, until 2027-01-09, and a yes is good for 7 at most"),
                                 ("2027-01-05", "2027-01-04", "2027-01-04, is before the day of the yes"),
                                 ("2027-01-05", "soon", "is not a day like 2026-12-31: 'soon'"),
                                 ("2027-01-05", "", "is not a day like 2026-12-31: ''")):
            with self.subTest(until=until):
                more = said_yes({"date": date, "words": "yes, run it", "until": until})
                code, said = self.run_at(NOW, self.lines(self.LINE), more=more)
                self.assertEqual((code, len(said.splitlines())), (2, 1), said)
                self.assertIn(why, said)
                self.assertFalse(self.out.exists())
                older = self.root / "older.json"
                older.write_text("an older plan")
                code, said = self.run_at(NOW, self.lines(self.LINE), more=more, out=older)
                self.assertEqual(code, 2, said)
                self.assertIn(why, said)
                self.assertEqual(older.read_text(), "an older plan")
        self.assertFalse(self.queue.exists())  # the planner writes no queue
        for name, date, until in (("today", "2027-01-05", "2027-01-05"), ("a week", "2027-01-01", "2027-01-08")):
            with self.subTest(written=name):
                yes = {"date": date, "words": "yes, run it", "until": until}
                out = self.root / f"{name}.json"
                code, said = self.run_at(NOW, self.lines(self.LINE), more=said_yes(yes), out=out)
                self.assertEqual(code, 0, said)
                self.assertEqual([job["owner_yes"] for job in self.jobs(out)], [yes])  # as given, and no digest: `add` writes it

    def test_an_added_plan_runs_and_an_entry_changed_by_hand_is_held(self) -> None:
        code, said = self.run_at(NOW, self.lines(self.LINE), more=said_yes(YES))
        self.assertEqual(code, 0, said)
        self.add()
        data = json.loads(self.queue.read_text())
        (order,) = scheduler.Queue(copy.deepcopy(data), COVERED).plan(NOW)
        self.assertTrue(order.startswith("START: "), order)
        command = data["jobs"][0]["command"]
        command[command.index("-n") + 1] = "64"
        (order,) = scheduler.Queue(data, COVERED).plan(NOW)
        self.assertTrue(order.startswith("HELD: ") and "the owner's yes was given for another job than this entry now is" in order, order)


class Cut(Folder):
    def test_a_long_share_is_cut_and_its_parts_add_up(self) -> None:
        # plan.py only prints; without a file a type it puts all 18 types into one line, far over one job
        printed = subprocess.run([sys.executable, "agents/sim/calibration/plan.py", "--first", "60"], cwd=REPO, capture_output=True, text=True, check=True).stdout
        lines = planner_words(printed)
        asked = int(re.search(r": ([0-9,]+) fights,", printed)[1].replace(",", ""))
        self.assertEqual(fought(lines), asked)
        for rate, minutes in (("2.5", None), ("0.5", None), ("2.5", "10")):
            most = int(float(rate) * float(minutes or REAL["job_kinds"]["sim-share"]["minutes"]) * 60)
            self.assertGreater(max(fought([line]) for line in lines), most)
            out = self.root / f"plan-{rate}-{minutes}.json"
            code, said = self.run_script(self.lines(printed), rate=rate, out=out, more=("--minutes", minutes) if minutes else ())
            self.assertEqual(code, 0, said[-2000:])
            commands = [job["command"] for job in self.jobs(out)]
            self.assertLessEqual(max(fought([command]) for command in commands), most)
            self.assertEqual(fought(commands), asked)
            self.assertEqual(cells(commands), cells(lines))  # each fight of the planner's once, none besides
        self.out = out
        self.assertIn(f"{len(commands)} waiting", self.add())

    def test_a_line_that_just_fits_is_not_cut_and_one_cell_cannot_be(self) -> None:
        line = ("uv run agents/sim/sim.py -j 4 --mode controlled --lever made_up=1 other=-1 --bosses SIDNEY --types FIRE --advice full --delta 0 -1 -n 30 "
                "--out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_sim_ctl_FIRE.csv")
        for rate, jobs in (("60", 1), ("59", 2)):  # one minute: 3,600 and 3,540 fights a second's worth against the line's 60
            out = self.root / f"{rate}.json"
            code, said = self.run_script(self.lines(line), rate=str(int(rate) / 60), out=out, more=("--minutes", "1"))
            self.assertEqual((code, len(self.jobs(out))), (0, jobs), said)
        self.assertEqual(kept(self.jobs(self.root / "60.json")[0]["command"]), kept(line.split()))  # --lever: no stored line has it
        self.assertEqual([after(job["command"], "--delta") for job in self.jobs(out)], [["0"], ["-1"]])
        self.assertTrue(self.jobs(out)[0]["command"][6].endswith("/sim_ctl_fire.csv"))  # the kind takes small letters only
        code, said = self.run_script(self.lines(line), rate="0.4", more=("--minutes", "1"))
        self.assertEqual(code, 2, said)
        self.assertIn("-n cannot be cut", said)


class TopUp(Folder):
    """--builds-on: the earlier result files a top-up builds on, in a made-up round of a made-up checkout."""

    LINE = ("uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY --types FIRE --advice full --delta 0 -n 63 "
            "--out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_sim_ctl_FIRE.csv")
    WATER = LINE.replace("FIRE", "WATER")

    def stored(self, path: str, data: bytes = b"pair,outcome\r\n") -> Path:
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)
        return file

    def repository(self) -> None:
        """The made-up checkout as a made-up repository whose one commit holds the stored files: `--commit HEAD` is that
        commit, and `add` reads the files from it."""
        env = {**{name: value for name, value in os.environ.items() if not name.startswith("GIT_")},
               "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}

        def git(*words: str) -> str:
            return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *words],
                                  capture_output=True, text=True, check=True, env=env).stdout.strip()

        self.stored("agents/config/resources.yaml", (REPO / "agents/config/resources.yaml").read_bytes())  # `add` reads it there
        git("init", "-q")
        git("add", "agents")
        git("commit", "-q", "-m", "stored results")
        for patched in (mock.patch.object(scheduler, "REPO", self.root),
                        mock.patch.object(sim_jobs.gate_parts, "commit_of", return_value=git("rev-parse", "HEAD"))):
            patched.start()
            self.addCleanup(patched.stop)

    def add(self, path: Path | None = None) -> str:
        """Folder.add in this process, so that it is the made-up repository that `scheduler.py add` asks."""
        said, errors = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"MONOTYPE_LOCKS": str(self.root / "locks")}), contextlib.redirect_stdout(said), contextlib.redirect_stderr(errors):
            code = scheduler.main(["--queue", str(self.queue), "add", str(path or self.out)])
        self.assertEqual(code, 0, errors.getvalue()[-2000:])
        return said.getvalue()

    def test_a_line_names_the_files_of_its_out_name_with_their_sha1(self) -> None:
        folder = "agents/results/rounds/made-up/jobs"
        packed = gzip.compress(b"pair,outcome\r\n1,won\r\n", mtime=0)
        plain, other = self.stored(f"{folder}/one/sim_ctl_fire.csv"), self.stored(f"{folder}/two/sim_ctl_fire.csv.gz", packed)
        self.repository()
        both = self.lines(f"{self.LINE}\n{self.WATER}\n")
        code, said = self.run_script(both, out=self.root / "without.json")
        self.assertEqual(code, 0, said)
        self.assertIn("a top-up's earlier fights are fought again, unless it names their files (--builds-on)", said)
        without = self.jobs(self.root / "without.json")
        code, said = self.run_script(both, more=("--builds-on", str(other), str(plain), str(plain)))
        self.assertEqual(code, 0, said)
        self.assertIn("1 of the jobs build on earlier files", said)
        fire, water = self.jobs()
        self.assertEqual(fire["builds_on"], [[f"{folder}/one/sim_ctl_fire.csv", hashlib.sha1(b"pair,outcome\r\n").hexdigest()],
                                             [f"{folder}/two/sim_ctl_fire.csv.gz", hashlib.sha1(packed).hexdigest()]])
        self.assertEqual(water, without[1])  # no file of its name: as without the option, to the last byte
        self.assertNotEqual((fire["key"], fire["id"]), (without[0]["key"], without[0]["id"]))
        self.assertEqual(kept(fire["command"]), kept(without[0]["command"]))
        self.assertIn(f"{len(self.jobs())} waiting", self.add())

    def test_a_file_that_cannot_be_built_on_writes_no_plan(self) -> None:
        folder = "agents/results/rounds/made-up/jobs/one"
        good = self.stored(f"{folder}/sim_ctl_fire.csv")
        os.symlink("sim_ctl_fire.csv", self.root / f"{folder}/link.csv")
        for file, why in ((self.stored("agents/results/rounds/another/jobs/one/sim_ctl_fire.csv"), "is not a file of the round made-up"),
                          (self.stored("agents/results/sim_ctl_fire.csv"), "is not a file of the round made-up"),
                          (self.root / f"{folder}/gone.csv", "is no file here"), (self.root / folder, "is no file here"),
                          (self.root / f"{folder}/link.csv", "is a link"),
                          (self.stored(f"{folder}/sim_ctl_fire.json"), "is no .csv or .csv.gz file"),
                          (self.stored(f"{folder}/sim_ctl_water.csv"), "no line writes into a file of its name")):
            with self.subTest(file=file.name, why=why):
                code, said = self.run_script(self.lines(self.LINE), more=("--builds-on", str(good), str(file)))
                self.assertEqual((code, len(said.splitlines())), (2, 1), said)
                self.assertIn(why, said)
                self.assertFalse(self.out.exists())

    def test_a_rate_that_overflows_is_refused_in_one_line(self) -> None:
        for rate in ("1e308", "1e305"):  # times the kind's 120 minutes and 60 it is no number any more
            with self.subTest(rate=rate):
                code, said = self.run_script(self.lines(self.LINE), rate=rate)
                self.assertEqual((code, len(said.splitlines())), (2, 1), said)
                self.assertIn("refused: --rate is a number of fights a second above 0", said)
                self.assertFalse(self.out.exists())
        code, said = self.run_script(self.lines(self.LINE), rate="1e304")
        self.assertEqual(code, 0, said)


class Again(Folder):
    """--again: a round's failed shares, and those whose yes ended, planned anew from a made-up queue."""

    LINE = ("uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY --types FIRE --advice full --delta 0 -n 63 "
            "--out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_sim_ctl_FIRE.csv")
    WATER = LINE.replace("FIRE", "WATER")
    THEN = {"date": "2026-12-30", "words": "yes, run it", "until": "2026-12-31"}  # over at NOW
    NEW = {"date": "2027-01-05", "words": "yes, again", "until": "2027-01-06"}

    def queued(self, *states: str, until: str = "2026-12-31", lines: str | None = None) -> list[dict]:
        """A queue of one share a state, made by the planner and `add`; the state is set by hand, as `event` leaves it."""
        lines = lines or "\n".join(self.LINE.replace("FIRE", kind) for kind in ("FIRE", "WATER", "GRASS", "ICE")[:len(states)])
        code, said = self.run_at(AT, self.lines(lines), more=said_yes({**self.THEN, "until": until}), out=self.root / "first.json")
        self.assertEqual(code, 0, said)
        self.add(self.root / "first.json")
        data = json.loads(self.queue.read_text())
        for job, state in zip(data["jobs"], states):
            job["state"] = state
            if state == "stopped":
                job.update(tries=1, reason="timed-out")
        self.write_queue(data["jobs"])
        return data["jobs"]

    def write_queue(self, jobs: list) -> None:
        self.queue.write_text(json.dumps({"jobs": jobs}))

    def again(self, now: str = NOW, yes: dict | None = NEW, more: tuple = (), round_id: str = "made-up", out: Path | None = None) -> tuple[int, str]:
        words = ["--again", "--round", round_id, "--queue", str(self.queue), "--out", str(out or self.out),
                 *(said_yes(yes) if yes else ()), *more]
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said), mock.patch.object(scheduler, "now_text", return_value=now):
            code = sim_jobs.main(words)
        return code, said.getvalue()

    def refused(self, why: str, **given) -> str:
        before = self.queue.read_bytes() if self.queue.exists() else None
        code, said = self.again(**given)
        self.assertEqual((code, len(said.splitlines())), (2, 1), said)
        self.assertIn(why, said)
        self.assertFalse(self.out.exists())
        self.assertEqual(self.queue.read_bytes() if self.queue.exists() else None, before)
        return said

    def test_the_failed_share_is_planned_and_the_done_one_is_not(self) -> None:
        failed, done = self.queued("stopped", "done")
        before = self.queue.read_bytes()
        code, said = self.again()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.queue.read_bytes(), before)  # the planner queues nothing
        (job,) = self.jobs()
        self.assertEqual(job["id"], f"{failed['id']}-again2")
        self.assertEqual(job["owner_yes"], self.NEW)
        self.assertIs(job["repeat_on_purpose"], True)
        for name in ("kind", "where", "commit", "rom_sha1", "key", "round"):
            self.assertEqual(job[name], failed[name], name)
        self.assertEqual(kept(job["command"]), kept(failed["command"]))
        self.assertEqual(after(job["command"], "-j"), after(failed["command"], "-j"))
        folder = f"agents/results/rounds/made-up/jobs/{job['id']}/"
        self.assertEqual([job["command"][6], job["command"][8]], [folder + "sim_ctl_fire.csv", folder + "summary_sim_ctl_fire.csv"])
        self.assertIn(f"{failed['id']} (stopped, timed-out) -> {job['id']}", said)
        self.assertNotIn(done["id"], said)
        self.assertIn("1 done", said)
        self.assertIn("3 jobs: 1 waiting", self.add())
        orders = scheduler.Queue(json.loads(self.queue.read_text()), COVERED).plan(NOW)
        (start,) = [order for order in orders if order.startswith("START: ")]
        self.assertIn(job["id"], start)

    def test_a_share_whose_yes_ended_is_planned_and_one_with_a_good_yes_waits(self) -> None:
        (ended,) = self.queued("waiting")
        self.refused("nothing to plan again in the round made-up", now="2026-12-31T23:59:59Z", yes={**self.THEN, "words": "yes, again"})
        code, said = self.again(now="2027-01-01T00:00:00Z", yes={"date": "2027-01-01", "words": "yes, again", "until": "2027-01-02"})
        self.assertEqual(code, 0, said)
        self.assertEqual([job["id"] for job in self.jobs()], [f"{ended['id']}-again2"])
        self.assertIn("(its yes ended 2026-12-31)", said)
        self.assertIn(f"withdraw the entries whose yes ended (scheduler.py event withdrawn --job ID --reason TEXT): {ended['id']}\n", said)
        self.add()

    def test_a_share_is_planned_once_and_never_after_it_is_done(self) -> None:
        (first,) = self.queued("stopped")
        self.assertEqual(self.again()[0], 0)
        self.add()
        data = json.loads(self.queue.read_text())["jobs"]
        second = data[1]
        self.out = self.root / "second.json"
        self.refused("(1 still waiting or running)")
        for state in ("assigned", "running"):
            self.write_queue([first, {**second, "state": state, "slot": 5}])
            self.refused("(1 still waiting or running)")
        self.write_queue([first, {**second, "state": "done"}])
        self.refused("(1 done)")
        self.write_queue([first, {**second, "state": "withdrawn"}])  # the newest entry says the share is not wanted
        self.refused("(1 withdrawn)")
        self.write_queue([first, {**second, "state": "stopped", "tries": 1}])  # both failed: one entry, after the newer one
        code, said = self.again()
        self.assertEqual(code, 0, said)
        self.assertEqual([job["id"] for job in self.jobs()], [f"{first['id']}-again3"])
        self.assertTrue(self.jobs()[0]["note"].endswith(f"; again for {second['id']}"))
        self.assertEqual(self.jobs()[0]["note"].count("again for"), 1)

    def test_the_same_work_done_under_another_round_or_key_is_not_planned(self) -> None:
        (failed,) = self.queued("stopped")
        for change in ({"round": "another"}, {"key": "typed by hand"}):  # one key, or one command, commit and ROM
            with self.subTest(change=change):
                done = {**copy.deepcopy(failed), **change, "id": "by-hand", "state": "done"}
                self.write_queue([failed, done])
                self.refused("(1 done)")

    def test_without_a_good_new_yes_nothing_is_written(self) -> None:
        self.queued("stopped", "done")
        self.refused("--again writes nothing without the owner's new yes", yes=None)
        self.refused("that day is over", yes=self.THEN)
        self.refused("is before the day of the yes", yes={**self.NEW, "until": "2027-01-04"})
        self.refused("a yes is good for 7 at most", yes={**self.NEW, "until": "2027-01-13"})
        self.refused("all three, or none", yes=None, more=("--yes-date", "2027-01-05"))

    def test_a_round_with_nothing_failed_writes_nothing(self) -> None:
        self.refused("(the queue has no sim-share job of it)")  # no queue file at all
        self.queued("done", "done")
        self.refused("nothing to plan again in the round made-up: none of its shares is stopped or waits with a yes that ended (2 done)")
        self.refused("(the queue has no sim-share job of it)", round_id="another")

    def test_what_the_queue_says_is_not_given_again(self) -> None:
        self.queued("stopped")
        for more in (("--commit", "HEAD"), ("--rate", "2.5"), ("--minutes", "5"), ("--where", "here"), ("--built", "."),
                     ("--builds-on", "x.csv"), ("lines.txt",)):
            with self.subTest(more=more):
                self.refused("--again reads the shares from the queue and takes no", more=more)

    def test_an_entry_that_is_not_whole_is_named_and_not_copied(self) -> None:
        (failed,) = self.queued("stopped")
        self.write_queue([{**failed, "commit": "short"}])
        self.refused(f"{failed['id']}: the queue's entry is not whole")


class Refused(Folder):
    LINE = ("uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY --types FIRE --advice full --delta 0 -n 63 "
            "--out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_sim_ctl_FIRE.csv")

    def test_what_is_no_plan_writes_no_file(self) -> None:
        for text, more, why in (("# 0 pooled cells need fights\n", (), "no sim.py line"), ("echo hello\n", (), "not a line of the planner"),
                                (self.LINE + " --replay", (), "--replay"), (self.LINE.replace(" -n 63", ""), (), "no -n"),
                                (self.LINE.replace("controlled", "played"), (), "controlled"), (self.LINE.replace("-j 4", "-j 6"), (), "may only go on"),
                                (self.LINE + "\n" + self.LINE, (), "already has a job"), (self.LINE, ("--minutes", "121"), "at most the 120")):
            code, said = self.run_script(self.lines(text), more=more)
            self.assertEqual(code, 2, said)
            self.assertIn(why, said)
            self.assertFalse(self.out.exists())
        for rate in ("0", "-1", "nan", "inf", None):  # no rate is assumed
            self.assertEqual(self.run_script(self.lines(self.LINE), rate=rate)[0], 2)
        self.assertFalse(self.out.exists())

    def test_the_same_fights_are_not_queued_twice_and_a_plan_is_not_written_over(self) -> None:
        self.assertEqual(self.run_script(self.lines(self.LINE))[0], 0)
        code, said = self.run_script(self.lines(self.LINE))
        self.assertEqual(code, 2)
        self.assertIn("is there already", said)
        self.add()
        code, said = self.run_script(self.lines(self.LINE.replace("sim_ctl_FIRE", "another")), out=self.root / "again.json")
        self.assertEqual(code, 2, said)
        self.assertIn("already", said)


if __name__ == "__main__":
    unittest.main()
