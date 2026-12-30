"""agents/orchestrator/aggregate.py: round 4's stored games, read where they lie, and a made-up round.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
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
import aggregate  # noqa: E402

COMMIT, ROM = "1" * 40, "2" * 40


class RoundFour(unittest.TestCase):
    """The stored games of round 4 (tags r4e, r4f, r4s). Nothing is written."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = aggregate.collect("r4")

    def test_every_stored_game_and_nothing_guessed(self) -> None:
        m = self.manifest
        self.assertEqual((m["complete"], m["comparable"]), ("yes", "unknown"))
        self.assertEqual(m["counts"], {"games_planned": 126, "games_found": 126, "games_missing": 0, "games_failed": 0, "jobs_planned": 0, "jobs_missing": 0,
                                       "jobs_failed": 0, "answers": 959, "pictures": 2186, "states": {"done": 126}})
        self.assertEqual(sorted(g["name"] for g in m["games"]), sorted(p.name for p in (REPO / "agents/saved_runs").iterdir()))
        self.assertEqual({(g["tag"], g["travel"]) for g in m["games"] if g["tag"] != "r4s"}, {("r4e", "explorer"), ("r4f", "flyer")})  # as each game's own status.json says
        for fact in aggregate.PER_GAME:
            self.assertEqual({g[fact] for g in m["games"]}, {"unknown"}, fact)  # no game recorded these, and none is made up
        self.assertEqual({g["badges"] for g in m["games"]}, {8})
        self.assertEqual(round(sum(float(g["report"]["dollars"]) for g in m["games"]), 2), 117.25)  # the report's own rows, summed

    def test_the_expected_gaps_are_named_as_gaps(self) -> None:
        self.assertEqual(self.manifest["gaps"], [
            "no game of the round records its commit, rom_sha1, model, effort, temper, slot, session_title, started, ended: each is unknown",
            "the round's commit is unknown", "the round's rom_sha1 is unknown", "the round's build is unknown", "the round's simulator is unknown",
            "not shown comparable: whether every game and job ran on one commit and one ROM is not recorded"])
        self.assertEqual((self.manifest["missing"], self.manifest["failed"], self.manifest["faults"]), ({"games": [], "jobs": []}, {"games": [], "jobs": []}, []))

    def test_the_committed_manifest_is_what_the_stored_files_say_now(self) -> None:
        self.assertEqual(json.loads((REPO / "agents/results/rounds/r4/manifest.json").read_text()), self.manifest)

    def test_the_check_does_not_pass_a_round_that_is_not_shown_comparable(self) -> None:
        before = (REPO / "agents/results/rounds/r4/manifest.json").read_bytes()
        done = subprocess.run([sys.executable, str(HERE.parent / "aggregate.py"), "r4", "--check"], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stdout.splitlines()[0]), (1, "round r4: complete: yes; comparable: unknown"))
        self.assertNotIn("wrote", done.stdout)
        self.assertEqual((REPO / "agents/results/rounds/r4/manifest.json").read_bytes(), before)


class MadeUp(unittest.TestCase):
    """A made-up round in a made-up folder: three machines' branches, one job left out, one failed."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.round = self.root / "agents/results/rounds/r9"
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-grass", "sim-ice"])

    def describe(self, **parts) -> None:
        self.round.mkdir(parents=True, exist_ok=True)
        (self.round / "round.json").write_text(json.dumps({"round": "r9", "about": "made up", "recorded": {"commit": COMMIT, "rom_sha1": ROM}, **parts}))

    def record(self, job: str, attempt: int, state: str, root: Path | None = None, **more) -> None:
        path = (root or self.root) / f"agents/results/rounds/r9/jobs/{job}/record-try{attempt}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"job": job, "kind": "sim-share", "try": attempt, "slot": 3, "commit": COMMIT, "rom_sha1": ROM, "state": state,
                                    "exit_code": 0 if state == "done" else 1, "started": "2027-01-05T09:00:00Z", "ended": "2027-01-05T10:00:00Z", "minutes": 60, **more}))

    def game(self, name: str, state: str = "done", without: tuple = (), again: bool = False, **status) -> None:
        folder = self.root / "agents/saved_runs" / name
        folder.mkdir(parents=True, exist_ok=again)
        for file in aggregate.NEEDED:
            if file not in without:
                (folder / file).write_text(json.dumps({"state": state, "badges": 8, "type": name.split("-")[0].upper(), "travel": "flyer", **status}) if file == "status.json" else "x")

    def git(self, *words: str) -> None:
        env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
        done = subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, env=env)
        self.assertEqual(done.returncode, 0, done.stderr)

    def repository(self) -> None:
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "the round's description")

    def branch(self, name: str, make) -> None:
        """A branch off main with what `make` writes; main is checked out again after it."""
        self.git("checkout", "-q", "-b", name, "main")
        make()
        self.git("add", "-A")
        self.git("commit", "-q", "-m", name)
        self.git("checkout", "-q", "main")

    def own(self, job: str, name: str = "") -> str:
        return f"agents/results/rounds/r9/jobs/{job}/{name}"

    def sim(self, job: str, attempt: int = 1, state: str = "done", out: str = "", files: dict | None = None) -> None:
        """A simulator job's record, and beside it the files given by name."""
        command = ["python3", "agents/sim/sim.py", "--out", out or self.own(job, "sim.csv"), "--summary", self.own(job, "summary.csv")]
        self.record(job, attempt, state, command=command)
        for name, data in (files or {}).items():
            (self.root / self.own(job, name)).write_bytes(data)

    def stored(self) -> dict[str, bytes]:
        return {p.relative_to(self.root).as_posix(): p.read_bytes() for p in (self.round / "jobs").rglob("*") if p.is_file()}

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_jobs_result_files_come_with_its_record_and_are_never_overwritten(self) -> None:
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-ice"])
        self.repository()
        csv, table = b"boss,type\r\nROXANNE,FIRE\n\xff", b"boss,weak\n"
        self.branch("slot-3", lambda: self.sim("sim-fire", files={"sim.csv": csv, "summary.csv": table}))
        self.branch("slot-4", lambda: self.sim("sim-water", files={"sim.csv": csv}))  # its summary never arrived
        self.branch("slot-5", lambda: self.record("sim-ice", 1, "done", command=["python3", "tests/play/smoke.py"]))
        refs = ["slot-3", "slot-4", "slot-5"]
        lines = aggregate.from_branches("r9", refs, self.root)
        self.assertEqual(lines[3:], [f"slot-3: took {self.own('sim-fire', 'sim.csv')}", f"slot-3: took {self.own('sim-fire', 'summary.csv')}",
                                     f"slot-4: took {self.own('sim-water', 'sim.csv')}"])
        self.assertEqual(((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), (self.root / self.own("sim-fire", "summary.csv")).read_bytes()), (csv, table))
        m = aggregate.collect("r9", self.root)
        fire, water, ice = m["jobs"]
        self.assertEqual(fire["results"], [{"path": self.own("sim-fire", name), "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()}
                                           for name, data in (("sim.csv", csv), ("summary.csv", table))])
        self.assertEqual((fire["missing_results"], water["missing_results"], ice["results"], ice["missing_results"]), ([], [self.own("sim-water", "summary.csv")], [], []))
        self.assertEqual((m["complete"], m["failed"]["jobs"], m["counts"]["jobs_failed"]), ("no", ["sim-water"], 1))
        self.assertIn(f"FAILED job: sim-water: done with exit code 0 at try 1, without its result files: {self.own('sim-water', 'summary.csv')}", aggregate.summary(m))
        before = self.stored()
        self.assertEqual(aggregate.from_branches("r9", refs, self.root), [f"{ref}: nothing new (1 records that are here already)" for ref in refs])
        self.assertEqual(self.stored(), before)
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        self.assertEqual(aggregate.from_branches("r9", ["slot-3"], self.root)[1:],
                         [f"slot-3: {self.own('sim-fire', 'sim.csv')} is here already with other content: kept as it is, not overwritten"])
        self.assertEqual((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), b"other bytes")
        (self.root / self.own("sim-fire", "summary.csv")).write_bytes(b"")
        self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["missing_results"], [self.own("sim-fire", "summary.csv") + " (empty)"])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_an_older_trys_files_do_not_stand_in_for_the_newest(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        self.branch("slot-3", lambda: self.sim("sim-fire", 1, "timed-out", files={"sim.csv": b"half", "summary.csv": b"half"}))
        self.branch("slot-4", lambda: self.sim("sim-fire", 2, files={"sim.csv": b"whole"}))
        lines = aggregate.from_branches("r9", ["slot-3", "slot-4"], self.root)  # the older try's branch is named first
        self.assertEqual(lines[2:], [f"slot-3: {self.own('sim-fire', name)} not taken: the branch does not have the job's newest record here (record-try2.json)"
                                     for name in ("sim.csv", "summary.csv")] + [f"slot-4: took {self.own('sim-fire', 'sim.csv')}"])
        self.assertEqual((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), b"whole")
        self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["missing_results"], [self.own("sim-fire", "summary.csv")])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_try_that_did_not_end_as_done_leaves_no_files_in_a_later_collections_way(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        names = ("sim.csv", "summary.csv")
        self.branch("slot-3", lambda: self.sim("sim-fire", 1, "timed-out", files=dict.fromkeys(names, b"half")))
        first = aggregate.from_branches("r9", ["slot-3"], self.root)
        self.assertEqual(first[1:], [f"slot-3: {self.own('sim-fire', name)} not taken: the job's newest record here (record-try1.json) does not say done with exit code 0"
                                     for name in names])
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "what was collected")
        self.branch("slot-4", lambda: self.sim("sim-fire", 2, files=dict.fromkeys(names, b"whole")))
        second = aggregate.from_branches("r9", ["slot-4"], self.root)
        self.assertEqual(second[1:], [f"slot-4: took {self.own('sim-fire', name)}" for name in names])
        self.assertEqual([(self.root / self.own("sim-fire", name)).read_bytes() for name in names], [b"whole", b"whole"])
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], [r["sha1"] for r in m["jobs"][0]["results"]]), ("yes", [hashlib.sha1(b"whole").hexdigest()] * 2))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_result_path_that_leaves_the_jobs_own_folder_is_not_read_or_written(self) -> None:
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        away = Path(outside.name).resolve() / "away.csv"
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        for number, out in enumerate((self.own("sim-fire", "../sim-water/sim.csv"), self.own("sim-fire", "../../../../../../away.csv"), str(away),
                                      self.own("sim-fire", "deeper/sim.csv"), "agents/results/away.csv", self.own("sim-fire", ".."))):
            with self.subTest(out=out):
                def make() -> None:
                    self.sim("sim-fire", number + 1, out=out, files={"summary.csv": b"table"})
                    (self.root / "agents/results/away.csv").write_bytes(b"on the branch")

                self.branch(f"slot-{number}", make)
                lines = aggregate.from_branches("r9", [f"slot-{number}"], self.root)
                self.assertIn(f"slot-{number}: {self.own('sim-fire', f'record-try{number + 1}.json')} names {out}, which is not a file of the job's own folder: not taken", lines)
                self.assertFalse(away.exists() or (self.root / "agents/results/away.csv").exists() or (self.round / "jobs/sim-water").exists())
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["failed"]["jobs"], m["jobs"][0]["missing_results"]), (["sim-fire"], [f"{out} (not a file of the job's own folder)"]))

        # A link that waits here where the file would go, and a link on a branch in a result file's place.
        away.write_bytes(b"not the job's")
        self.branch("linked-there", lambda: self.sim("sim-fire", 7, files={"sim.csv": b"rows", "summary.csv": b"table"}))
        self.sim("sim-fire", 7)
        for target in (away, away.with_name("not-there.csv")):
            link = self.root / self.own("sim-fire", "sim.csv")
            link.unlink(missing_ok=True)
            link.symlink_to(target)
            self.assertIn("is not a file of the job's own folder", " ".join(aggregate.results_from_branch("r9", "linked-there", self.root)))
            self.assertEqual((away.read_bytes(), away.with_name("not-there.csv").exists()), (b"not the job's", False))
            self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["results"], [{"path": self.own("sim-fire", "summary.csv"), "bytes": 5,
                                                                                         "sha1": hashlib.sha1(b"table").hexdigest()}])
        link.unlink()
        shutil.rmtree(self.round / "jobs")  # none of it was committed here, and the next branch takes what lies here

        def a_link() -> None:
            self.sim("sim-fire", 8)
            (self.root / self.own("sim-fire", "sim.csv")).symlink_to(away)

        self.branch("a-link", a_link)
        self.assertEqual(aggregate.from_branches("r9", ["a-link"], self.root), [f"a-link: took {self.own('sim-fire', 'record-try8.json')}"])
        self.assertFalse((self.root / self.own("sim-fire", "sim.csv")).is_symlink() or (self.root / self.own("sim-fire", "sim.csv")).exists())

    def test_a_missing_job_is_missing_and_a_failed_job_is_failed(self) -> None:
        self.record("sim-fire", 1, "done")
        self.record("sim-water", 1, "failed")
        self.record("sim-water", 2, "done")
        self.record("sim-grass", 1, "timed-out")
        self.record("sim-dark", 1, "done")  # nobody planned it
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["missing"]["jobs"], m["failed"]["jobs"]), ("no", ["sim-ice"], ["sim-grass"]))
        self.assertEqual({j["id"]: j["state"] for j in m["jobs"]}, {"sim-fire": "done", "sim-water": "done", "sim-grass": "timed-out", "sim-ice": "missing", "sim-dark": "not planned"})
        self.assertEqual([t["state"] for t in next(j for j in m["jobs"] if j["id"] == "sim-water")["tries"]], ["failed", "done"])  # the failed try stays on the record
        self.assertEqual((m["counts"]["jobs_planned"], m["counts"]["jobs_missing"], m["counts"]["jobs_failed"]), (4, 1, 1))
        said = aggregate.summary(m)
        self.assertIn("MISSING job: sim-ice has no record", said)
        self.assertIn("FAILED job: sim-grass: timed-out with exit code 1 at try 1", said)
        self.record("sim-grass", 2, "done")
        self.record("sim-ice", 1, "done")
        whole = aggregate.collect("r9", self.root)
        self.assertEqual((whole["complete"], whole["comparable"], whole["gaps"][-1:]), ("yes", "yes", ["the round's machines is unknown"]))

    def test_a_record_that_cannot_be_read_is_not_a_job_that_is_done(self) -> None:
        for job in ("sim-fire", "sim-water", "sim-grass"):
            self.record(job, 1, "done")
        (self.round / "jobs/sim-ice").mkdir(parents=True)
        (self.round / "jobs/sim-ice/record-try1.json").write_text('{"state": "done"')
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["failed"]["jobs"], m["jobs"][3]["state"]), ("no", ["sim-ice"], "unreadable record"))

    def test_two_commits_or_two_roms_are_not_comparable(self) -> None:
        for job in ("sim-fire", "sim-water", "sim-grass"):
            self.record(job, 1, "done")
        self.record("sim-ice", 1, "done", commit="3" * 40)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["comparable"]), ("yes", "no"))
        self.assertIn("not comparable: 2 commits and 1 ROMs among the round's games and jobs", m["gaps"])
        self.record("sim-ice", 2, "done", rom_sha1="unknown")
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "unknown")
        self.record("sim-ice", 3, "done")
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "yes")
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-grass", "sim-ice"], recorded={"commit": "4" * 40, "rom_sha1": ROM})
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "no")  # one commit, and not the round's
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-grass", "sim-ice"], recorded={"commit": COMMIT, "rom_sha1": "9" * 40})
        other_rom = aggregate.collect("r9", self.root)
        self.assertEqual(other_rom["comparable"], "no")  # one ROM, and not the round's
        self.assertIn("not comparable: 1 commits and 1 ROMs among the round's games and jobs; none is the ROM the round records (9999999999)", other_rom["gaps"])
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-grass", "sim-ice"], recorded={"commit": "unknown", "rom_sha1": "unknown"})
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "yes")  # shown by the records themselves

    def test_only_40_hex_digits_are_a_commit_or_a_roms_hash(self) -> None:
        """What agrees without being a hash shows nothing: two games that both say "x" ran on no known commit."""
        names = ["fire-average-0-r9a", "water-average-0-r9a"]
        self.describe(games={"r9a": names}, jobs=[], recorded={})
        for name in names:
            self.game(name, commit="x", rom_sha1="x")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["complete"]), ("unknown", "no"))
        self.assertEqual(m["faults"], [f"{name}: its {fact} is 'x', not 40 hex digits: not compared" for name in names for fact in ("commit", "rom_sha1")])
        for junk in ("1" * 39, "1" * 41, "g" * 40, "A" * 40, COMMIT + "\n", "", None, 7, ["x"]):
            with self.subTest(junk=junk):
                for name in names:
                    self.game(name, again=True, commit=junk, rom_sha1=ROM)
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["comparable"], len(m["faults"])), ("unknown", 2))
        for name in names:
            self.game(name, again=True, commit="unknown", rom_sha1=ROM)  # what playthrough.py writes for a fact it cannot know
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["faults"]), ("unknown", []))
        for name in names:
            self.game(name, again=True, commit=COMMIT, rom_sha1=ROM)
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "yes")
        self.describe(games={"r9a": names}, jobs=["sim-fire"], recorded={})
        self.record("sim-fire", 1, "done", commit="x")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["faults"]), ("unknown", ["job sim-fire: its commit is 'x', not 40 hex digits: not compared"]))
        self.record("sim-fire", 2, "done")
        self.describe(games={"r9a": names}, jobs=["sim-fire"], recorded={"commit": "x", "rom_sha1": ROM})
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["faults"]), ("unknown", ["round.json: its commit is 'x', not 40 hex digits: not compared"]))

    def test_a_round_with_something_missing_is_not_shown_comparable(self) -> None:
        names = ["fire-average-0-r9a", "water-average-0-r9a"]
        self.describe(games={"r9a": names}, jobs=[])
        self.game(names[0], commit=COMMIT, rom_sha1=ROM)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["gaps"][-1]), ("unknown", "not shown comparable: 1 planned games and 0 planned jobs are missing"))
        self.game(names[1], commit=COMMIT, rom_sha1=ROM)
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "yes")
        self.describe(games={"r9a": names}, jobs=["sim-fire"])
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["gaps"][-1]), ("unknown", "not shown comparable: 0 planned games and 1 planned jobs are missing"))
        self.record("sim-fire", 1, "done", commit="3" * 40)
        self.describe(games={"r9a": names}, jobs=["sim-fire", "sim-ice"])
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "no")  # two commits are seen, whatever is missing

    def test_a_run_named_twice_in_the_table_of_games_is_a_fault(self) -> None:
        names = ["fire-average-0-r9a", "water-average-0-r9a"]
        self.describe(games={"r9a": names}, jobs=[])
        for name in names:
            self.game(name)
        table = self.root / "agents/results/playthrough_runs.csv"
        table.write_text(f"run,dollars\n{names[0]},1\n{names[1]},2\nanother-rounds-game,3\nanother-rounds-game,3\n{names[0]},9\n")
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["faults"], [f"{names[0]}: agents/results/playthrough_runs.csv names it more than once, at lines 2 and 6: no row is taken"])
        self.assertEqual([g["report"] for g in m["games"]], ["unknown", {"dollars": "2"}])
        self.assertEqual(m["complete"], "no")
        self.assertNotIn("have no row", " ".join(m["gaps"]))

    def test_a_job_is_done_only_with_exit_code_0(self) -> None:
        for job in ("sim-fire", "sim-water", "sim-grass"):
            self.record(job, 1, "done")
        for code in (1, "0", None, True, False, 0.0, "unknown"):
            with self.subTest(code=code):
                self.record("sim-ice", 1, "done", exit_code=code)
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["complete"], m["failed"]["jobs"]), ("no", ["sim-ice"]))
        self.record("sim-ice", 1, "done", exit_code=0)
        self.assertEqual(aggregate.collect("r9", self.root)["complete"], "yes")

    def test_a_game_that_is_not_done_is_not_done(self) -> None:
        """What got past the first version: games still playing, parked or new, with empty files, counted as a complete round."""
        names = [f"{kind}-average-0-r9a" for kind in ("fire", "water", "grass", "ice", "dark", "bug", "rock")]
        self.describe(games={"r9a": names}, jobs=[])
        for name, state in zip(names, ("done", "playing", "parked", "new", "running", "unknown", "failed")):
            self.game(name, state=state)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["counts"]["games_failed"], m["failed"]["games"]), ("no", 6, sorted(names[1:])))
        self.assertIn("FAILED game: water-average-0-r9a: its state is playing, not done", aggregate.summary(m))
        for name in names[1:]:
            self.game(name, again=True)
        self.assertEqual(aggregate.collect("r9", self.root)["complete"], "yes")
        (self.root / "agents/saved_runs" / names[0] / "game.sav").write_text("")
        cut = aggregate.collect("r9", self.root)
        self.assertEqual((cut["complete"], cut["failed"]["games"], cut["games"][2]["files"]["missing"]), ("no", [names[0]], ["game.sav (empty)"]))
        self.assertIn("FAILED game: fire-average-0-r9a: without game.sav (empty)", aggregate.summary(cut))

    def test_a_games_own_facts_are_read_and_nothing_else_is_filled_in(self) -> None:
        names = ["fire-average-0-r9a", "water-average-0-r9a"]
        self.describe(games={"r9a": names}, jobs=[])
        self.game(names[0], commit=COMMIT, rom_sha1=ROM, model="haiku", effort="high", temper="story", slot=4, started="2027-01-05T09:00:00Z")
        self.game(names[1], commit=COMMIT, rom_sha1=ROM, model="", effort=None, temper=["story"])
        m = aggregate.collect("r9", self.root)
        fire, water = (next(g for g in m["games"] if g["name"] == name) for name in names)
        self.assertEqual({fact: fire[fact] for fact in aggregate.PER_GAME}, {"commit": COMMIT, "rom_sha1": ROM, "model": "haiku", "effort": "high", "temper": "story", "slot": 4,
                                                                             "session_title": "unknown", "started": "2027-01-05T09:00:00Z", "ended": "unknown"})
        self.assertEqual((water["model"], water["effort"], water["temper"]), ("unknown", "unknown", "unknown"))  # an empty or odd value is not a fact
        self.assertEqual((m["complete"], m["comparable"]), ("yes", "yes"))  # both games name the round's commit and ROM
        self.assertIn("no game of the round records its session_title, ended: each is unknown", m["gaps"])
        self.game(names[1], again=True, commit=COMMIT, rom_sha1="8" * 40)
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "no")

    def test_a_game_in_another_types_folder_and_a_round_that_plans_nothing(self) -> None:
        self.describe(games={"r9a": ["fire-average-0-r9a"]}, jobs=[])
        self.game("fire-average-0-r9a", type="WATER")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["faults"]), ("no", ["fire-average-0-r9a: its status.json says type WATER, and its folder's name says FIRE"]))
        self.describe(games={}, jobs=[])
        empty = aggregate.collect("r9", self.root)
        self.assertEqual((empty["complete"], empty["faults"]), ("no", ["the round plans no game and no job: there is nothing to be complete"]))

    def test_games_missing_cut_short_and_not_planned(self) -> None:
        self.describe(games={"r9a": ["fire-average-0-r9a", "water-average-1-r9a", "grass-average-2-r9a", "ice-average-0-r9a"], "r9s": "one game a type"}, jobs=[])
        self.game("fire-average-0-r9a")
        self.game("water-average-1-r9a", without=("game.sav",))
        self.game("grass-average-2-r9a", state="stuck", why="lost in a cave")
        self.game("dark-average-0-r9a")
        for kind in aggregate.TYPES[:-1]:
            self.game(f"{kind.lower()}-average-1-r9s")
        self.game("normal-average-2-r9s")
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["missing"]["games"], ["ice-average-0-r9a", "fairy-average-?-r9s"])
        self.assertEqual(m["failed"]["games"], ["grass-average-2-r9a", "water-average-1-r9a"])
        self.assertEqual(m["faults"], ["dark-average-0-r9a: stored, and not in the plan of the tag r9a", "r9s: NORMAL has 2 games, and the plan is one game a type"])
        self.assertEqual((m["complete"], m["counts"]["games_found"], m["counts"]["games_missing"], m["counts"]["games_failed"]), ("no", 22, 2, 2))
        grass = next(g for g in m["games"] if g["name"] == "grass-average-2-r9a")
        self.assertEqual((grass["state"], grass["why"], grass["report"], grass["model"]), ("stuck", "lost in a cave", "unknown", "unknown"))
        self.assertIn("22 games have no row in agents/results/playthrough_runs.csv", " ".join(m["gaps"]))
        (self.root / "agents/saved_runs/fire-average-0-r9a/status.json").write_text("{")
        self.assertIn("fire-average-0-r9a", aggregate.collect("r9", self.root)["failed"]["games"])

    def test_what_is_not_a_round(self) -> None:
        with self.assertRaisesRegex(aggregate.No, "round.json is missing or does not describe the round r8"):
            aggregate.collect("r8", self.root)
        self.describe(games={"r9a": "whoever turns up"}, jobs=[])
        with self.assertRaisesRegex(aggregate.No, "the plan of the tag r9a is not one this script knows"):
            aggregate.collect("r9", self.root)
        done = subprocess.run([sys.executable, str(HERE.parent / "aggregate.py"), "../r4"], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (2, "a round's name is small letters, digits, dots and dashes\n"))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_three_machines_branches_with_one_job_left_out(self) -> None:
        git = self.git
        self.repository()
        for branch, job, state in (("slot-3", "sim-fire", "done"), ("slot-4", "sim-water", "failed"), ("slot-5", "sim-grass", "done")):
            git("checkout", "-q", "-b", branch, "main")
            self.record(job, 1, state)
            (self.root / "notes.txt").write_text("not a record\n")
            git("add", "-A")
            git("commit", "-q", "-m", f"{job} on {branch}")
        git("checkout", "-q", "main")
        self.assertFalse((self.round / "jobs").exists())
        lines = [line for ref in ("slot-3", "slot-4", "slot-5", "slot-6") for line in aggregate.from_branch("r9", ref, self.root)]
        self.assertEqual(lines[:3], [f"slot-{n}: took agents/results/rounds/r9/jobs/sim-{kind}/record-try1.json" for n, kind in ((3, "fire"), (4, "water"), (5, "grass"))])
        self.assertIn("slot-6: cannot be read", lines[3])
        self.assertFalse((self.root / "notes.txt").exists())  # only records are taken
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["missing"]["jobs"], m["failed"]["jobs"]), ("no", ["sim-ice"], ["sim-water"]))
        self.record("sim-fire", 1, "failed")  # the copy here now differs from the branch's
        self.assertEqual(aggregate.from_branch("r9", "slot-3", self.root),
                         ["slot-3: agents/results/rounds/r9/jobs/sim-fire/record-try1.json is here already with other content: kept as it is, not overwritten"])
        self.assertEqual(aggregate.from_branch("r9", "slot-4", self.root), ["slot-4: nothing new (1 records that are here already)"])
        self.assertEqual(aggregate.from_branch("r9", "main", self.root), ["main: no record of the round r9"])


if __name__ == "__main__":
    unittest.main()
