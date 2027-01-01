"""agents/orchestrator/aggregate.py: round 4's stored games, read where they lie, and a made-up round.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import aggregate  # noqa: E402
import conf  # noqa: E402
import scheduler  # noqa: E402

COMMIT, ROM = "1" * 40, "2" * 40
PNG = b"\x89PNG\r\n\x1a\n"  # how a PNG file begins
CONFIG = "a" * 12
NO_HASH = "not shown comparable: whether every game and job ran on one commit and one ROM cannot be told: not every commit and ROM hash is 40 hex digits (see the faults)"


def settings_file(config: str = CONFIG, rom: str = ROM, **asked) -> bytes:
    """A settings file in the shape sim.py's save_run writes beside its --out."""
    settings = {"mode": "controlled", "seed": 0, "skill": "average", "healed": False, "levers": {"all": {}}, **asked, "rom": rom, "save": "s" * 40,
                "shapes": "h" * 40, "emulator": "e" * 40, "scripts": ["f" * 40]}
    return json.dumps({"runs": [{"config": config, "settings": settings, "options": {}, "commit": COMMIT, "uncommitted": False, "fights": 1, "seeds": "0" * 12,
                                 "run": "1" * 12}]}).encode()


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
        csv, table, saved = b"boss,type\r\nROXANNE,FIRE\n\xff", b"boss,weak\n", settings_file()
        self.branch("slot-3", lambda: self.sim("sim-fire", files={"sim.csv": csv, "summary.csv": table, "sim.json": saved}))
        self.branch("slot-4", lambda: self.sim("sim-water", files={"sim.csv": csv, "sim.json": saved}))  # its summary never arrived
        self.branch("slot-5", lambda: self.record("sim-ice", 1, "done", command=["python3", "tests/play/smoke.py"]))
        refs = ["slot-3", "slot-4", "slot-5"]
        lines = aggregate.from_branches("r9", refs, self.root)
        self.assertEqual(lines[3:], [f"slot-3: took {self.own('sim-fire', name)}" for name in ("sim.csv", "summary.csv", "sim.json")]
                         + [f"slot-4: took {self.own('sim-water', name)}" for name in ("sim.csv", "sim.json")])
        self.assertEqual(((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), (self.root / self.own("sim-fire", "summary.csv")).read_bytes()), (csv, table))
        m = aggregate.collect("r9", self.root)
        fire, water, ice = m["jobs"]
        self.assertEqual(fire["results"], [{"path": self.own("sim-fire", name), "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()}
                                           for name, data in (("sim.csv", csv), ("summary.csv", table), ("sim.json", saved))])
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
        self.branch("slot-3", lambda: self.sim("sim-fire", 1, "timed-out", files={"sim.csv": b"half", "summary.csv": b"half", "sim.json": b"half"}))
        self.branch("slot-4", lambda: self.sim("sim-fire", 2, files={"sim.csv": b"whole", "sim.json": settings_file()}))
        lines = aggregate.from_branches("r9", ["slot-3", "slot-4"], self.root)  # the older try's branch is named first
        self.assertEqual(lines[2:], [f"slot-3: {self.own('sim-fire', name)} not taken: the branch does not have the job's newest record here (record-try2.json)"
                                     for name in ("sim.csv", "summary.csv", "sim.json")] + [f"slot-4: took {self.own('sim-fire', name)}" for name in ("sim.csv", "sim.json")])
        self.assertEqual((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), b"whole")
        self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["missing_results"], [self.own("sim-fire", "summary.csv")])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_try_that_did_not_end_as_done_leaves_no_files_in_a_later_collections_way(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        names = ("sim.csv", "summary.csv", "sim.json")
        whole = {"sim.csv": b"whole", "summary.csv": b"whole", "sim.json": settings_file()}
        self.branch("slot-3", lambda: self.sim("sim-fire", 1, "timed-out", files=dict.fromkeys(names, b"half")))
        first = aggregate.from_branches("r9", ["slot-3"], self.root)
        self.assertEqual(first[1:], [f"slot-3: {self.own('sim-fire', name)} not taken: the job's newest record here (record-try1.json) does not say done with exit code 0"
                                     for name in names])
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "what was collected")
        self.branch("slot-4", lambda: self.sim("sim-fire", 2, files=whole))
        second = aggregate.from_branches("r9", ["slot-4"], self.root)
        self.assertEqual(second[1:], [f"slot-4: took {self.own('sim-fire', name)}" for name in names])
        self.assertEqual({name: (self.root / self.own("sim-fire", name)).read_bytes() for name in names}, whole)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], [r["sha1"] for r in m["jobs"][0]["results"]]), ("yes", [hashlib.sha1(whole[name]).hexdigest() for name in names]))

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
        link = self.root / self.own("sim-fire", "sim.csv")
        for target in (away, away.with_name("not-there.csv"), link):  # the last: a link to itself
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

    def fought(self, job: str, data: bytes | None, attempt: int = 1, state: str = "done", **record) -> None:
        """A simulator job's record and both its CSV files, and the settings file when `data` is given."""
        self.sim(job, attempt, state, files={"sim.csv": b"rows", "summary.csv": b"table", **({} if data is None else {"sim.json": data})})
        if record:
            path = self.root / self.own(job, f"record-try{attempt}.json")
            path.write_text(json.dumps({**json.loads(path.read_text()), **record}))

    def setting_gaps(self) -> list[str]:
        return [gap for gap in aggregate.collect("r9", self.root)["gaps"] if "setting" in gap]

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_the_settings_file_arrives_and_two_roms_of_one_setting_are_a_gap(self) -> None:
        other, later = "3" * 40, {"all": {"tms": "later"}}
        self.repository()
        self.branch("slot-3", lambda: self.fought("sim-fire", settings_file()))
        self.branch("slot-4", lambda: self.fought("sim-water", settings_file("b" * 12, other), rom_sha1=other))
        self.branch("slot-5", lambda: self.fought("sim-grass", settings_file("c" * 12, levers=later)))  # another setting: it differs on purpose
        self.branch("slot-6", lambda: self.fought("sim-ice", settings_file("c" * 12, levers=later)))
        lines = aggregate.from_branches("r9", [f"slot-{n}" for n in (3, 4, 5, 6)], self.root)
        for job in ("sim-fire", "sim-water", "sim-grass", "sim-ice"):
            self.assertTrue(any(line.endswith(f"took {self.own(job, 'sim.json')}") for line in lines), job)
        m = aggregate.collect("r9", self.root)
        asked = {"mode": "controlled", "seed": 0, "skill": "average", "healed": False, "levers": {"all": {}}}
        self.assertEqual(m["jobs"][1]["sim"], [{"config": "b" * 12, "rom_sha1": other, "setting": asked}])
        self.assertEqual([(j["sim"][0]["config"], j["sim"][0]["rom_sha1"]) for j in m["jobs"]], [(CONFIG, ROM), ("b" * 12, other), ("c" * 12, ROM), ("c" * 12, ROM)])
        said = [line for line in aggregate.summary(m) if "setting" in line]
        self.assertEqual(said, [f"GAP: simulator jobs of one setting differ in configuration or ROM: config {CONFIG} on ROM {ROM[:10]}: 1 (sim-fire); "
                                f"config {'b' * 12} on ROM {other[:10]}: 1 (sim-water); the setting is {json.dumps(asked, sort_keys=True)}"])

    def test_one_setting_is_what_was_asked_and_not_what_it_was_fought_with(self) -> None:
        self.describe(games={}, jobs=["sim-fire", "sim-water"])
        self.fought("sim-fire", settings_file())
        for asked in ({"seed": 1}, {"skill": "weak"}, {"healed": True}, {"mode": "played"}, {"levers": {"all": {}, "ROXANNE": {"tms": "later"}}}):
            with self.subTest(asked=asked):
                self.fought("sim-water", settings_file("b" * 12, **asked))
                self.assertEqual(self.setting_gaps(), [])
        self.fought("sim-water", settings_file("b" * 12))  # the same ROM, another configuration: an emulator or a save that is not the same
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["comparable"], len(self.setting_gaps())), ("yes", "yes", 1))
        self.fought("sim-water", settings_file())
        self.assertEqual(self.setting_gaps(), [])
        self.fought("sim-water", settings_file("b" * 12), 2, "failed")  # it is listed as failed, and its tables are not counted
        self.assertEqual(self.setting_gaps(), [])

    def test_a_settings_file_that_does_not_say_is_said_to_be_unknown(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        whole = json.loads(settings_file())
        run = whole["runs"][0]
        junk = [b"{", b"\xff", b"[]", b'{"runs": []}', b'{"runs": {"a": 1}}', b'{"runs": [{}]}']
        junk += [json.dumps({"runs": [run, bad]}).encode() for bad in (
            {**run, "config": "x"}, {**run, "config": 7}, {**run, "settings": []}, {**run, "settings": {**run["settings"], "rom": "x"}},
            {**run, "settings": {"rom": ROM}})]
        gap = ("1 simulator jobs have no settings file that says their setting, configuration and ROM, and are compared with no other: sim-fire")
        for data in junk:
            with self.subTest(data=data):
                self.fought("sim-fire", data)
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["jobs"][0]["sim"], self.setting_gaps()), ("unknown", [gap]))
        (self.root / self.own("sim-fire", "sim.json")).unlink()
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["sim"], m["jobs"][0]["missing_results"], m["failed"]["jobs"]), ("unknown", [self.own("sim-fire", "sim.json")], ["sim-fire"]))
        self.assertEqual(self.setting_gaps(), [gap])
        self.record("sim-fire", 2, "done", command=["python3", "tests/play/smoke.py", "--out", self.own("sim-fire", "sim.csv")])
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], "sim" in m["jobs"][0], self.setting_gaps()), ("yes", False, []))  # no other command writes one

    def check(self) -> int:
        """What `aggregate.py r9 --check` ends with in the made-up folder."""
        with mock.patch.object(aggregate.collect, "__defaults__", (self.root,)), contextlib.redirect_stdout(io.StringIO()):
            return aggregate.main(["r9", "--check"])

    def test_a_settings_file_that_names_another_rom_than_the_record_is_not_shown_comparable(self) -> None:
        other, third = "3" * 40, "4" * 40
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        self.assertEqual((aggregate.collect("r9", self.root)["comparable"], self.check()), ("yes", 0))
        line = f"simulator job sim-fire: its record says ROM {ROM[:10]} and its settings file says ROM {other[:10]}"
        why = "not shown comparable: 1 simulator jobs have a settings file that names another ROM than their record"
        self.fought("sim-fire", settings_file(rom=other))
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["comparable"], self.check()), ("yes", "unknown", 1))
        self.assertIn(f"GAP: {line}", aggregate.summary(m))
        self.assertIn(why, m["gaps"])
        runs = [json.loads(settings_file(config, rom))["runs"][0] for config, rom in (("a" * 12, third), ("b" * 12, ROM), ("c" * 12, other))]
        self.fought("sim-fire", json.dumps({"runs": runs}).encode())  # every run of the file is looked at
        self.assertIn(f"{line}, {third[:10]}", aggregate.collect("r9", self.root)["gaps"])
        self.describe(games={}, jobs=["sim-fire"], recorded={"commit": COMMIT, "rom_sha1": other})
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["comparable"], "no")  # the record's ROM is not the round's: that stays the stronger word
        self.assertIn(f"{line}, {third[:10]}", m["gaps"])
        self.describe(games={}, jobs=["sim-fire"])
        nameless = json.loads(settings_file())
        del nameless["runs"][0]["settings"]["rom"]
        self.fought("sim-fire", json.dumps(nameless).encode())  # it names no ROM: unknown, as a file that does not say, and nothing more
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["sim"], m["comparable"], self.check()), ("unknown", "yes", 0))

    def test_two_long_settings_do_not_read_alike_in_their_gap_lines(self) -> None:
        self.describe(games={}, jobs=["sim-fire", "sim-water", "sim-grass", "sim-ice"])
        levers = {"all": {}, "per_boss": {f"BOSS_{n}": {"tms": "later", "levels": n} for n in range(12)}}  # as long as a stored levers file
        for job, config, seed in (("sim-fire", "a", 0), ("sim-water", "b", 0), ("sim-grass", "c", 1), ("sim-ice", "d", 1)):
            self.fought(job, settings_file(config * 12, levers=levers, seed=seed))  # the keys are sorted: levers come before seed
        said = [gap.split("; the setting is ")[1] for gap in self.setting_gaps()]
        self.assertEqual((len(said), len(set(said))), (2, 2), said)
        self.assertEqual({text[:200] for text in said}, {said[0][:200]})  # what is kept for the reader is the same: the end tells them apart
        self.assertTrue(all(len(text) < 260 for text in said), said)

    def test_a_played_runs_own_keys_are_part_of_its_setting(self) -> None:
        other, played = "3" * 40, {"mode": "played", "teams": "real", "replay": False, "after_loss": False, "levels": ""}
        self.describe(games={}, jobs=["sim-fire", "sim-water"])
        self.fought("sim-fire", settings_file(**played))
        for key, value in (("teams", "sampled"), ("replay", True), ("after_loss", True), ("levels", "9" * 40)):
            with self.subTest(key=key):
                self.fought("sim-water", settings_file("b" * 12, **{**played, key: value}))
                self.assertEqual(self.setting_gaps(), [])
        self.fought("sim-water", settings_file("b" * 12, **played))  # they agree in all of them: one setting
        self.assertEqual(len(self.setting_gaps()), 1)
        self.fought("sim-water", settings_file(rom=other, **played), rom_sha1=other)
        self.assertEqual(len(self.setting_gaps()), 1)

    def test_a_settings_file_that_cannot_be_read_never_ends_in_a_traceback(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        deep = lambda depth: settings_file(levers="DEEP").replace(b'"DEEP"', b"[" * depth + b"]" * depth)  # noqa: E731
        huge = settings_file().replace(b'"seed": 0', b'"seed": ' + b"9" * 5000)
        for name, data, unknown in (("brackets", b"[" * 200000, True), ("a setting far too deep", deep(200000), True), ("a number too large", huge, True),
                                    ("a top that is no object", b"7", True), ("deep, and may be read", deep(990), False),
                                    ("deeper, and may be read", deep(1400), False)):
            with self.subTest(name):
                self.fought("sim-fire", data)
                m = aggregate.collect("r9", self.root)
                json.dumps(m, indent=1)  # what main() writes
                if unknown:
                    self.assertEqual(m["jobs"][0]["sim"], "unknown")
        saved, read = self.root / self.own("sim-fire", "sim.json"), Path.read_bytes

        def refused(path: Path) -> bytes:
            if path == saved:
                raise PermissionError("no")
            return read(path)

        with mock.patch.object(Path, "read_bytes", refused):
            m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["sim"], m["jobs"][0]["missing_results"], m["failed"]["jobs"]),
                         ("unknown", [self.own("sim-fire", "sim.json") + " (cannot be read)"], ["sim-fire"]))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_settings_file_that_is_missing_or_a_link_is_held_to_the_rules_of_a_result_file(self) -> None:
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        away = Path(outside.name).resolve() / "away.json"
        away.write_bytes(settings_file())
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        saved = self.root / self.own("sim-fire", "sim.json")

        def a_link() -> None:
            self.fought("sim-fire", None)
            saved.symlink_to(away)

        self.branch("a-link", a_link)
        self.assertEqual(aggregate.from_branches("r9", ["a-link"], self.root)[1:], [f"a-link: took {self.own('sim-fire', name)}" for name in ("sim.csv", "summary.csv")])
        self.assertFalse(saved.is_symlink() or saved.exists())  # not taken from the branch, as no link is
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["failed"]["jobs"], m["jobs"][0]["missing_results"]), (["sim-fire"], [self.own("sim-fire", "sim.json")]))
        saved.symlink_to(away)  # a link that waits here
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["missing_results"], m["jobs"][0]["sim"]), ([self.own("sim-fire", "sim.json") + " (not a file of the job's own folder)"], "unknown"))
        refused = " ".join(aggregate.results_from_branch("r9", "a-link", self.root))
        self.assertIn(f"names {self.own('sim-fire', 'sim.json')}, which is not a file of the job's own folder: not taken", refused)
        saved.unlink()
        saved.write_bytes(b"")
        self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["missing_results"], [self.own("sim-fire", "sim.json") + " (empty)"])

    def left(self, job: str, attempt: int = 1, names: tuple = ("sim.csv", "summary.csv", "sim.json")) -> None:
        """Writes into a record the `results` of the named files as they are now, as run_job.py does."""
        path = self.root / self.own(job, f"record-try{attempt}.json")
        results = [{"path": self.own(job, name), "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()}
                   for name in names for data in [(self.root / self.own(job, name)).read_bytes()]]
        path.write_text(json.dumps({**json.loads(path.read_text()), "results": results}))

    def run_main(self, *words: str) -> tuple[int, str]:
        """aggregate.py r9 in the made-up folder: what it ends with and what it prints."""
        with mock.patch.object(aggregate.collect, "__defaults__", (self.root,)), mock.patch.object(aggregate.from_branches, "__defaults__", (self.root,)), \
                mock.patch.object(aggregate, "REPO", self.root), contextlib.redirect_stdout(io.StringIO()) as said:
            code = aggregate.main(["r9", *words])
        return code, said.getvalue()

    def not_its(self, name: str) -> str:
        return f"job sim-fire: {self.own('sim-fire', name)} is not the file its record names"

    def test_a_result_file_with_other_bytes_than_its_record_names_is_a_fault(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        self.left("sim-fire")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["faults"], self.check()), ("yes", [], 0))
        self.assertNotIn("not shown to be the machine's", " ".join(m["gaps"]))
        for name in ("sim.csv", "summary.csv", "sim.json"):
            path = self.root / self.own("sim-fire", name)
            was = path.read_bytes()
            for data in (was + b"\n", b""):  # other bytes, and a file emptied since
                with self.subTest(name=name, data=data):
                    path.write_bytes(data)
                    m = aggregate.collect("r9", self.root)
                    self.assertEqual((m["complete"], m["failed"]["jobs"], m["faults"]), ("no", ["sim-fire"], [self.not_its(name)]))
                    self.assertEqual(m["jobs"][0]["missing_results"], [f"{self.own('sim-fire', name)} (not the file its record names)"])
                    self.assertNotIn(self.own("sim-fire", name), [result["path"] for result in m["jobs"][0]["results"]])
                    self.assertEqual(m["jobs"][0]["sim"] == "unknown", name == "sim.json")  # a settings file that is not the machine's is not read
                    self.assertIn(f"FAULT: {self.not_its(name)}", aggregate.summary(m))
                    self.assertEqual(self.check(), 1)
            path.write_bytes(was)

    def test_a_record_that_does_not_name_a_file_does_not_show_it_to_be_the_jobs(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        record = self.root / self.own("sim-fire", "record-try1.json")
        self.left("sim-fire", names=("sim.csv", "sim.json"))  # the command had left no summary when the record was written
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["faults"], self.check()), ("no", [self.not_its("summary.csv")], 1))
        for said in ([], None, "sim.csv", [None, 7]):  # what names no file
            with self.subTest(said=said):
                record.write_text(json.dumps({**json.loads(record.read_text()), "results": said}))
                m = aggregate.collect("r9", self.root)
                self.assertEqual(m["faults"], [self.not_its(name) for name in ("sim.csv", "summary.csv", "sim.json")])
        self.left("sim-fire")
        (self.root / self.own("sim-fire", "summary.csv")).unlink()  # a file the record names and that is not here is a fault too
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["faults"], m["jobs"][0]["missing_results"]), ("no", [self.gone("summary.csv")], [self.own("sim-fire", "summary.csv")]))
        (self.root / self.own("sim-fire", "summary.csv")).write_bytes(b"")
        self.left("sim-fire")  # the job itself left it empty
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["faults"], m["jobs"][0]["missing_results"]), ([], [self.own("sim-fire", "summary.csv") + " (empty)"]))

    def gone(self, name: str) -> str:
        return f"job sim-fire: {self.own('sim-fire', name)} is not here as a file, and its record names it"

    def linked(self, name: str) -> str:
        return f"job sim-fire: {self.own('sim-fire', name)} is a link or is reached through one"

    def test_a_result_file_that_was_swapped_or_deleted_is_named_in_the_faults_once(self) -> None:
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        away = Path(outside.name).resolve() / "away.csv"
        away.write_bytes(b"other bytes")
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        path = self.root / self.own("sim-fire", "sim.csv")

        def said(faults: list[str]) -> None:
            m = aggregate.collect("r9", self.root)
            self.assertEqual((m["complete"], m["failed"]["jobs"], m["faults"]), ("no", ["sim-fire"], faults))
            self.assertEqual([line for line in aggregate.summary(m) if line.startswith("FAULT")], [f"FAULT: {fault}" for fault in faults])
            self.assertEqual(self.check(), 1)

        for results in (False, True):  # a link is a fault with the record's field and without it
            if results:
                self.left("sim-fire")
            for target in (away, path.with_name("summary.csv"), away.with_name("not-there.csv"), path):  # the last: itself
                with self.subTest(results=results, target=target.name):
                    path.unlink()
                    path.symlink_to(target)
                    said([self.linked("sim.csv")])
            path.unlink()
            with self.subTest(results=results, shape="deleted"):
                said([self.gone("sim.csv")] if results else [])  # without the field nothing says that the file was ever there
            with self.subTest(results=results, shape="a folder in its place"):
                path.mkdir()
                said([self.gone("sim.csv")] if results else [])
                path.rmdir()
            path.write_bytes(b"rows")

    def test_a_settings_file_that_was_swapped_or_deleted_leaves_the_round_not_shown_comparable(self) -> None:
        other, why = "3" * 40, "not shown comparable: 1 simulator jobs have a settings file that was swapped or deleted (see the faults), and it is not read"
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        self.left("sim-fire")
        saved = self.root / self.own("sim-fire", "sim.json")
        self.assertEqual((aggregate.collect("r9", self.root)["comparable"], self.check()), ("yes", 0))
        away = self.root / "away.json"
        away.write_bytes(settings_file())
        for shape, make in (("another ROM", lambda: saved.write_bytes(settings_file(rom=other))), ("the same ROM", lambda: saved.write_bytes(settings_file("b" * 12))),
                            ("emptied", lambda: saved.write_bytes(b"")), ("a link", lambda: saved.symlink_to(away)), ("deleted", lambda: None)):
            with self.subTest(shape):
                saved.unlink(missing_ok=True)
                make()
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["complete"], m["comparable"], m["jobs"][0]["sim"], self.check()), ("no", "unknown", "unknown", 1))
                self.assertIn(why, m["gaps"])
        saved.write_bytes(settings_file())
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")  # a table that was swapped says nothing about the ROM
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "yes")
        self.describe(games={}, jobs=["sim-fire"], recorded={"commit": COMMIT, "rom_sha1": other})
        saved.unlink()
        self.assertEqual(aggregate.collect("r9", self.root)["comparable"], "no")  # the stronger word stays

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_branch_named_twice_is_read_once(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        self.branch("slot-3", lambda: self.fought("sim-fire", settings_file()))
        self.git("update-ref", "refs/remotes/origin/slot-3", "slot-3")
        self.run_main("--from-branch", "slot-3")
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        differs = f"{self.own('sim-fire', 'sim.csv')} is here already with other content: kept as it is, not overwritten"
        manifest = self.round / "manifest.json"
        for again in ("slot-3", "refs/heads/slot-3", "origin/slot-3"):
            with self.subTest(again):
                code, printed = self.run_main("--from-branch", "slot-3", "--from-branch", again)
                self.assertEqual((code, json.loads(manifest.read_text())["faults"]), (0, [f"slot-3: {differs}"]))
                self.assertEqual(printed.count("nothing new"), 1)
        self.assertEqual(aggregate.from_branches("r9", ["slot-9", "slot-9"], self.root), aggregate.from_branches("r9", ["slot-9"], self.root))
        shutil.rmtree(self.round / "jobs")  # untracked here, and in the way of the checkout
        self.git("checkout", "-q", "slot-3")  # the machine's local branch moves on: its two names are two states, and both are read
        (self.root / "notes.txt").write_text("more\n")
        self.git("add", "notes.txt")
        self.git("commit", "-q", "-m", "moved on")
        self.git("checkout", "-q", "main")
        self.run_main("--from-branch", "slot-3")
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        self.run_main("--from-branch", "slot-3", "--from-branch", "origin/slot-3")
        self.assertEqual(json.loads(manifest.read_text())["faults"], [f"slot-3: {differs}", f"origin/slot-3: {differs}"])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_record_changed_by_hand_does_not_hide_a_file_that_the_branchs_record_names(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        self.branch("slot-3", lambda: self.fought("sim-fire", settings_file()))
        self.run_main("--from-branch", "slot-3")
        record, manifest = self.root / self.own("sim-fire", "record-try1.json"), self.round / "manifest.json"
        whole = json.loads(record.read_text())
        (self.root / self.own("sim-fire", "summary.csv")).write_bytes(b"other bytes")
        differs = f"slot-3: {self.own('sim-fire', 'summary.csv')} is here already with other content: kept as it is, not overwritten"
        for shape, command in (("no --summary", whole["command"][:-2]), ("no command", []), ("another spelling", [*whole["command"][:-1], "./" + whole["command"][-1]])):
            with self.subTest(shape):
                record.write_text(json.dumps({**whole, "command": command}))
                code, printed = self.run_main("--from-branch", "slot-3")
                m = json.loads(manifest.read_text())
                self.assertEqual((code, m["complete"], m["faults"]), (0, "no", [differs]))
                self.assertIn(f"FAULT: {differs}\n", printed)
        record.write_text(json.dumps({**whole, "command": []}))
        (self.root / self.own("sim-fire", "summary.csv")).unlink()  # not here at all: nothing differs, and it is not taken for this record
        code, printed = self.run_main("--from-branch", "slot-3")
        self.assertIn("summary.csv not taken: the branch does not have the job's newest record here", printed)
        self.assertFalse((self.root / self.own("sim-fire", "summary.csv")).exists())

    def test_the_opening_text_says_the_exit_code_where_it_means_it(self) -> None:
        text = " ".join(aggregate.__doc__.split())
        self.assertNotIn("what --check says", text)
        self.assertEqual(text.count("--check's exit code"), 3)

    def test_a_token_file_that_holds_no_object_is_a_gap_and_no_traceback(self) -> None:
        self.four_games()
        for name in self.FOUR:  # a round that is complete and shown comparable, so that --check ends with 0
            self.game(name, again=True, commit=COMMIT, rom_sha1=ROM, started="2027-01-05T09:00:00Z")
        self.rows_of("slot-3", [(self.FOUR[0], "100")])
        path = self.round / "tokens/slot-4.json"
        for text in ("[]", "[1]", "5", "null", '"a string"', "true"):
            with self.subTest(text=text):
                path.write_text(text)
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["complete"], m["tokens"]["total_without_caretakers"], self.check()), ("yes", 100000, 0))
                self.assertIn("tokens/slot-4.json cannot be read: its rows are in no total", m["gaps"])

    def test_a_record_without_results_is_a_gap_and_no_fault(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        m = aggregate.collect("r9", self.root)
        gap = ("job sim-fire: its record names no `results`, so these files are not shown to be the machine's: sim.csv, summary.csv, sim.json")
        self.assertEqual((m["complete"], m["comparable"], m["faults"], m["failed"]["jobs"], self.check()), ("yes", "yes", [], [], 0))
        self.assertEqual([line for line in m["gaps"] if "machine's" in line], [gap])
        self.assertEqual([result["path"] for result in m["jobs"][0]["results"]], [self.own("sim-fire", name) for name in ("sim.csv", "summary.csv", "sim.json")])
        self.left("sim-fire")
        self.assertEqual(aggregate.collect("r9", self.root)["gaps"], [line for line in m["gaps"] if line != gap])  # that line is all the field takes away

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_from_a_branch_a_file_that_differs_is_a_fault_with_and_without_the_branch(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()

        def made() -> None:
            self.fought("sim-fire", settings_file())
            self.left("sim-fire")

        self.branch("slot-3", made)
        manifest = self.round / "manifest.json"
        code, said = self.run_main("--from-branch", "slot-3")
        self.assertEqual((code, json.loads(manifest.read_text())["complete"], self.check()), (0, "yes", 0))
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        differs = f"slot-3: {self.own('sim-fire', 'sim.csv')} is here already with other content: kept as it is, not overwritten"
        for words, faults in ((("--from-branch", "slot-3"), [self.not_its("sim.csv"), differs]), ((), [self.not_its("sim.csv")])):
            with self.subTest(words=words):
                code, said = self.run_main(*words)
                m = json.loads(manifest.read_text())
                self.assertEqual((code, m["complete"], m["failed"]["jobs"], m["faults"]), (0, "no", ["sim-fire"], faults))
                self.assertIn(f"FAULT: {self.not_its('sim.csv')}\n", said)
                self.assertEqual(self.check(), 1)
        self.assertEqual((self.root / self.own("sim-fire", "sim.csv")).read_bytes(), b"other bytes")

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_from_a_branch_a_differing_file_of_a_record_without_results_is_a_fault_of_that_run(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        self.branch("slot-3", lambda: self.fought("sim-fire", settings_file()))
        manifest = self.round / "manifest.json"
        self.run_main("--from-branch", "slot-3")
        self.assertEqual(json.loads(manifest.read_text())["faults"], [])
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        differs = f"slot-3: {self.own('sim-fire', 'sim.csv')} is here already with other content: kept as it is, not overwritten"
        code, said = self.run_main("--from-branch", "slot-3")
        m = json.loads(manifest.read_text())
        self.assertEqual((code, m["complete"], m["faults"]), (0, "no", [differs]))
        self.assertIn(f"FAULT: {differs}\n", said)
        self.run_main()  # a later run without the branch has only the record, which names no bytes
        m = json.loads(manifest.read_text())
        self.assertEqual((m["complete"], m["faults"]), ("yes", []))
        self.assertIn("not shown to be the machine's", " ".join(m["gaps"]))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_from_a_branch_a_file_that_differs_is_a_fault_also_where_the_record_here_was_changed(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.repository()
        self.branch("slot-3", lambda: (self.fought("sim-fire", settings_file()), self.left("sim-fire")))
        self.run_main("--from-branch", "slot-3")
        manifest, record = self.round / "manifest.json", self.root / self.own("sim-fire", "record-try1.json")
        (self.root / self.own("sim-fire", "sim.csv")).write_bytes(b"other bytes")
        differs = f"slot-3: {self.own('sim-fire', 'sim.csv')} is here already with other content: kept as it is, not overwritten"
        whole = json.loads(record.read_text())
        for said in ("no results", "results of the changed file"):
            with self.subTest(said):
                record.write_text(json.dumps({key: value for key, value in whole.items() if key != "results"}))
                if said != "no results":
                    self.left("sim-fire")
                code, printed = self.run_main("--from-branch", "slot-3")
                m = json.loads(manifest.read_text())
                self.assertEqual((code, m["complete"], m["faults"]), (0, "no", [differs]))
                self.assertIn(f"FAULT: {differs}\n", printed)
        self.sim("sim-fire", 2, files={"sim.csv": b"a later try's"})  # the branch has no record of this try: nothing to differ from
        code, printed = self.run_main("--from-branch", "slot-3")
        self.assertEqual(json.loads(manifest.read_text())["faults"], [])
        self.assertIn("sim.csv not taken: the branch does not have the job's newest record here (record-try2.json)", printed)

    def table(self, file: str, header: str, *rows: str) -> None:
        path = self.root / "agents/results" / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"{line}\n" for line in (header, *rows)))

    def players(self, *rows: str) -> None:
        """A machine's table of games, as playthrough.py writes it (the columns that matter here)."""
        self.table("playthrough_runs.csv", "run,state,sessions,ktokens", *rows)

    def interviewers(self, *rows: str) -> None:
        """A machine's table of the interviewer's calls, as interview.py writes it."""
        self.table("interview_cost.csv", "time,runs,tokens,dollars", *rows)

    FOUR = [f"{kind}-average-0-r9a" for kind in ("fire", "water", "grass", "ice")]

    def four_games(self, **parts) -> None:
        self.describe(games={"r9a": self.FOUR}, jobs=[], **parts)
        for name, model in zip(self.FOUR, ("haiku", "claude-haiku-x", "claude-sonnet-x", "")):
            self.game(name, model=model, started="2027-01-05T09:00:00Z")

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_the_tokens_of_two_machines_are_the_sums_of_their_rows_and_a_machine_without_rows_is_a_gap(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games(machines=["slot-3", "slot-4", "origin/slot-5"])
        self.repository()

        def first() -> None:
            self.players(f"{fire},done,3,120", f"{water},done,2,30", "fire-average-0-r8z,done,9,9999")  # the last is another round's
            self.interviewers("2027-01-04 23:00,4,70000,0.1", "2027-01-05 09:20,2,1500,0.01", "2027-01-05 09:40,1,500,0.01")  # the first: an earlier round's

        def second() -> None:
            self.players(f"{grass},done,4,800", f"{ice},done,1,7")
            self.interviewers("2027-01-05 09:30,2,2000,0.02")

        self.branch("slot-3", first)
        self.branch("slot-4", second)
        self.branch("slot-5", lambda: (self.root / "notes.txt").write_text("no games ran here\n"))
        lines = aggregate.from_branches("r9", ["slot-3", "slot-4", "slot-5"], self.root)
        kept = "agents/results/rounds/r9/tokens"
        self.assertEqual(lines[3:], [f"slot-3: took 2 players' and 3 interviewers' token rows into {kept}/slot-3.json",
                                     f"slot-4: took 2 players' and 1 interviewers' token rows into {kept}/slot-4.json",
                                     "slot-5: no token row of the round r9"])
        self.assertFalse(any((self.root / "agents/results" / name).exists() for name in ("playthrough_runs.csv", "interview_cost.csv")))  # no table is written
        m = aggregate.collect("r9", self.root)
        self.assertEqual({key: value for key, value in m["tokens"].items() if key != "unit"}, {
            "players": {"haiku": 150000, "sonnet": 800000, "unknown": 7000}, "interviewers": {"unknown": 4000}, "caretakers": "unknown",
            "total_without_caretakers": 961000,
            "machines": {"slot-3": {"players": {"haiku": 150000}, "interviewers": {"unknown": 2000}},
                         "slot-4": {"players": {"sonnet": 800000, "unknown": 7000}, "interviewers": {"unknown": 2000}},
                         "slot-5": {"players": "unknown", "interviewers": "unknown"}}})
        for gap in ("machines with no players' token row of the round: slot-5", "machines with no interviewers' token row of the round: slot-5",
                    "the interviewers' rows name no model: their model family is unknown",
                    "1 interviewers' rows are from before the round's first recorded start (2027-01-05 09:00) and are left out",
                    "the caretakers' tokens are recorded in no file: they are unknown, and in no total"):
            self.assertIn(gap, m["gaps"])
        self.assertIn("tokens (weighted): players 957000 (haiku 150000, sonnet 800000, unknown 7000); interviewers 4000 (unknown 4000); caretakers unknown",
                      aggregate.summary(m))
        self.assertEqual((m["complete"], m["comparable"]), ("yes", "unknown"))  # no token gap changes either
        self.assertEqual(aggregate.from_branches("r9", ["slot-3", "slot-4"], self.root), [f"{ref}: no record of the round r9" for ref in ("slot-3", "slot-4")])
        before = (self.root / kept / "slot-3.json").read_bytes()
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "what was collected")
        self.branch("origin/slot-3", lambda: self.players(f"{fire},done,4,121"))  # the same machine, as fetched, with a newer row
        self.assertIn(f"origin/slot-3: {kept}/slot-3.json is here already with other rows: kept as it is, not overwritten",
                      aggregate.from_branches("r9", ["origin/slot-3"], self.root))
        self.assertEqual((self.root / kept / "slot-3.json").read_bytes(), before)

    def rows_of(self, machine: str, players: list = (), interviewers: list = ()) -> None:
        """A machine's rows as --from-branch keeps them."""
        path = self.round / "tokens" / f"{machine}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"branch": machine, "players": [{"run": run, "ktokens": tokens} for run, tokens in players],
                                    "interviewers": [dict(zip(aggregate.INTERVIEW, row)) for row in interviewers]}))

    def test_one_row_on_two_machines_counts_once_and_rows_that_differ_count_nowhere(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games()
        call = ("2027-01-05 09:20", "2", "1000", "0.01")
        self.rows_of("slot-3", [(fire, "100"), (water, "20"), (grass, "5"), (grass, "5")], [call])
        self.rows_of("slot-4", [(fire, "100"), (water, "21"), (ice, "?")], [call])
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["machines"], {"slot-3": {"players": "unknown", "interviewers": "unknown"},
                                                   "slot-3 and slot-4": {"players": {"haiku": 100000}, "interviewers": {"unknown": 1000}},
                                                   "slot-4": {"players": "unknown", "interviewers": "unknown"}})
        self.assertEqual(m["tokens"]["total_without_caretakers"], 101000)
        for gap in ("round.json names no `machines`, the branches the round's players ran on: a machine that sent no rows cannot be named",
                    f"a machine names {grass} more than once (slot-3): its players' tokens are counted nowhere",
                    f"the players' rows of {water} differ between machines, and are counted nowhere: slot-3 says 20 thousand, slot-4 says 21 thousand",
                    "2 token rows are the same on slot-3 and slot-4: each is counted once, under them together",
                    f"1 token rows hold no whole number of tokens and are in no total: {ice}"):
            self.assertIn(gap, m["gaps"])
        self.assertNotIn("have no players' token row", " ".join(m["gaps"]))

    def test_a_token_file_whose_unreadable_is_not_a_list_is_in_no_total(self) -> None:
        fire = self.FOUR[0]
        self.four_games()
        self.rows_of("slot-3", [(fire, "100")])
        path = self.round / "tokens/slot-3.json"
        whole = json.loads(path.read_text())
        for unreadable in (5, "a line", {"a": 1}, None):
            with self.subTest(unreadable=unreadable):
                path.write_text(json.dumps({**whole, "unreadable": unreadable}))
                m = aggregate.collect("r9", self.root)
                self.assertEqual(m["tokens"]["total_without_caretakers"], "unknown")
                self.assertIn("tokens/slot-3.json cannot be read: its rows are in no total", m["gaps"])

    def test_the_gaps_say_how_often_a_call_is_counted_and_how_many_rows_hold_no_number(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games()
        twice, unread = ("2027-01-05 09:20", "2", "1000", "0.01"), ("2027-01-05 09:30", "2", "?", "0.01")
        self.rows_of("slot-3", [(ice, "?")], [twice, twice, unread])
        self.rows_of("slot-4", [(ice, "?")], [twice, unread])
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["interviewers"], {"unknown": 2000})  # the call twice, as often as slot-3 holds it
        self.assertIn("1 interviewers' calls are on slot-3 and slot-4, more than once on one of them: each is counted under them together, as often as "
                      "the one that holds it most often holds it", m["gaps"])
        self.assertNotIn("counted once, under them together", " ".join(m["gaps"]))
        self.assertIn(f"4 token rows hold no whole number of tokens and are in no total: {ice}, the interviewer's call of 2027-01-05 09:30", m["gaps"])

    def machine_with_rows(self, *names: str) -> None:
        """Branches off main that each hold the same one row of a game."""
        self.four_games()
        self.repository()
        for name in names:
            self.branch(name, lambda: self.players(f"{self.FOUR[0]},done,1,100"))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_branch_is_one_machine_however_the_ref_is_written(self) -> None:
        self.machine_with_rows("slot-3")
        self.git("update-ref", "refs/remotes/origin/slot-3", "slot-3")
        kept = "agents/results/rounds/r9/tokens"
        self.assertEqual(aggregate.from_branches("r9", ["remotes/origin/slot-3"], self.root)[1:],
                         [f"remotes/origin/slot-3: took 1 players' and 0 interviewers' token rows into {kept}/slot-3.json"])
        for ref in ("slot-3", "origin/slot-3", "refs/heads/slot-3", "refs/remotes/origin/slot-3"):
            with self.subTest(ref):
                self.assertEqual(aggregate.from_branches("r9", [ref], self.root), [f"{ref}: no record of the round r9"])
        commit = subprocess.run(["git", "-C", str(self.root), "rev-parse", "slot-3"], capture_output=True, text=True, check=True).stdout.strip()
        for ref in (commit, "slot-3^{commit}", "slot-3~0"):
            with self.subTest(ref):
                self.assertEqual(aggregate.from_branches("r9", [ref], self.root)[-1],
                                 f"{ref}: its token rows are not taken: it names no branch, and a machine is its branch (name the branch, or make one here)")
        self.assertEqual([path.name for path in (self.round / "tokens").iterdir()], ["slot-3.json"])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_two_branches_with_one_file_name_are_told_apart(self) -> None:
        self.machine_with_rows("a/b", "a__b")
        kept = "agents/results/rounds/r9/tokens/a__b.json"
        aggregate.from_branches("r9", ["a/b"], self.root)
        self.assertEqual(aggregate.from_branches("r9", ["a__b"], self.root)[-1],
                         f"a__b: {kept} is here already as the file of the branch 'a/b', with the same rows: kept as it is, and the rows of 'a__b' are not kept beside it")
        self.git("checkout", "-q", "a__b")
        self.players(f"{self.FOUR[0]},done,2,200")
        self.git("commit", "-q", "-am", "newer rows")
        self.git("checkout", "-q", "main")
        self.assertIn(f"is here already as the file of the branch 'a/b', with other rows", aggregate.from_branches("r9", ["a__b"], self.root)[-1])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_branch_whose_token_file_cannot_be_named_is_refused_before_anything_is_copied(self) -> None:
        long = f"{'a' * 200}/{'b' * 100}"
        self.four_games()
        self.repository()

        def made() -> None:
            self.record("sim-fire", 1, "done")
            self.players(f"{self.FOUR[0]},done,1,100")

        self.branch("slot-3", lambda: self.record("sim-water", 1, "done"))
        self.branch(long, made)
        with self.assertRaisesRegex(aggregate.No, f"^{long}: the file for its token rows would have a name of 307 characters, and this file system allows [0-9]+: nothing is copied$"):
            aggregate.from_branches("r9", ["slot-3", long], self.root)
        self.assertFalse((self.round / "jobs").exists())
        self.assertFalse((self.round / "tokens").exists())

    def test_rows_that_are_only_here_and_rows_that_are_nowhere(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games(machines=["slot-3"])
        self.players(f"{water},done,2,30", f"{fire},done,1,999")  # merged here by hand; fire's machine row is the one that counts
        self.interviewers("2027-01-04 23:00,4,70000,0.1", "2027-01-05 09:20,2,1500,0.01", "2027-01-05 09:30,2,2000,0.02")
        self.rows_of("slot-3", [(fire, "100")], [("2027-01-05 09:20", "2", "1500", "0.01")])
        self.rows_of("a-jobs-branch", interviewers=[("2027-01-04 23:00", "4", "70000", "0.1")])  # only an earlier round's row: no machine of this one
        (self.round / "tokens/broken.json").write_bytes(b"[" * 200000)
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["machines"], {"slot-3": {"players": {"haiku": 100000}, "interviewers": {"unknown": 1500}},
                                                   "unknown": {"players": {"haiku": 30000}, "interviewers": "unknown"}})
        for gap in ("tokens/broken.json cannot be read: its rows are in no total",
                    f"2 games have no players' token row, on a machine or here, and are in no total: {grass}, {ice}",
                    "1 games have a players' token row only in this checkout's table: counted under the machine unknown",
                    "1 rows of agents/results/interview_cost.csv here are on no collected branch: they name no machine, and are not counted"):
            self.assertIn(gap, m["gaps"])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_row_that_was_cut_short_gives_no_number_and_is_named(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games(machines=["slot-3", "slot-4"])
        self.repository()
        games, calls = "agents/results/playthrough_runs.csv", "agents/results/interview_cost.csv"

        def cut(file: str, end: str) -> None:
            with open(self.root / file, "a") as table:
                table.write(end)

        def first() -> None:
            self.players(f"{fire},done,3,120")
            cut(games, f"{water},done,2,8")  # meant 800: no newline after it
            self.interviewers("2027-01-05 09:20,2,1500,0.01", "2027-01-05 09:30,2,50",  # meant 50000: no dollars field
                              "2027-01-05 09:40,1,52027-01-05 09:50,1,500,0.01")  # a cut row with the next one written onto it

        def second() -> None:  # nothing whole at all
            self.players()
            cut(games, f"{grass},done,4,8")

        self.branch("slot-3", first)
        self.branch("slot-4", second)
        lines = aggregate.from_branches("r9", ["slot-3", "slot-4"], self.root)
        self.assertIn(f"slot-4: rows that are not whole, and in no total: {games}, line 2 (starts '{grass}')", lines)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["players"], m["tokens"]["interviewers"], m["tokens"]["total_without_caretakers"]),
                         ({"haiku": 120000}, {"unknown": 1500}, 121500))
        for gap in (f"3 token rows of slot-3 are not whole (cut short, or not the header's number of fields) and are in no total: "
                    f"{games}, line 3 (starts '{water}'), {calls}, line 3 (starts '2027-01-05 09:30'), {calls}, line 4 (starts '2027-01-05 09:40')",
                    f"1 token rows of slot-4 are not whole (cut short, or not the header's number of fields) and are in no total: {games}, line 2 (starts '{grass}')",
                    "machines with no players' token row of the round: slot-4"):
            self.assertIn(gap, m["gaps"])

    def test_a_row_cut_short_in_this_checkouts_table_is_not_counted_either(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.four_games(machines=["slot-3"])
        self.players(f"{fire},done,3,120")
        with open(self.root / "agents/results/playthrough_runs.csv", "a") as table:
            table.write(f"{water},done,2,8")
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["players"], {"haiku": 120000})
        for gap in (f"3 games have no players' token row, on a machine or here, and are in no total: {grass}, {ice}, {water}",
                    "1 token rows of this checkout are not whole (cut short, or not the header's number of fields) and are in no total: "
                    f"agents/results/playthrough_runs.csv, line 3 (starts '{water}')"):
            self.assertIn(gap, m["gaps"])

    def test_an_interviewers_call_after_the_machines_games_ended_is_another_rounds(self) -> None:
        fire, water, grass, ice = self.FOUR
        self.describe(games={"r9a": self.FOUR}, jobs=[], machines=["slot-3", "slot-4"])
        for name, ended in zip(self.FOUR, ("10:00", "11:00", "20:00", "20:00")):
            self.game(name, started="2027-01-05T09:00:00Z", ended=f"2027-01-05T{ended}:00Z")
        self.rows_of("slot-3", [(fire, "1"), (water, "1")], [("2027-01-05 11:10", "1", "10", "0"),  # under way as its last game ended
                                                             ("2027-01-05 11:11", "1", "999", "0"),  # its machine plays another round
                                                             ("2027-03-01 09:00", "1", "999999", "0")])
        self.rows_of("slot-4", [(grass, "1"), (ice, "1")], [("2027-01-05 15:00", "1", "200", "0")])  # this one still plays then
        self.rows_of("no-games", interviewers=[("2027-01-05 20:10", "1", "3000", "0"), ("2027-01-05 20:11", "1", "999", "0")])  # by all the round's games
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["interviewers"], {"unknown": 3210})
        self.assertIn("3 interviewers' rows are from more than 10 minutes after the last recorded end of their machine's games and are left out", m["gaps"])
        self.assertNotIn("records no end", " ".join(m["gaps"]))
        self.game(water, again=True, started="2027-01-05T09:00:00Z")  # slot-3 has a game without an end now
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["interviewers"], {"unknown": 3210 + 999 + 999 + 999999})
        self.assertIn("5 interviewers' rows are counted though a game they could be about records no end: a later round's call cannot be told from this one's", m["gaps"])

    def test_a_round_stored_before_tokens_were_collected_has_none_and_a_new_one_always_says(self) -> None:
        self.describe(games={"r9a": self.FOUR}, jobs=[])
        for name in self.FOUR:
            self.game(name)
        m = aggregate.collect("r9", self.root)
        self.assertEqual(("tokens" in m, [gap for gap in m["gaps"] if "token" in gap]), (False, []))
        self.game(self.FOUR[0], again=True, slot="3")  # one fact of its own: a game of a round that is collected now
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["players"], m["tokens"]["total_without_caretakers"], m["tokens"]["caretakers"]), ("unknown", "unknown", "unknown"))
        self.assertIn("tokens (weighted): players unknown; interviewers unknown; caretakers unknown", aggregate.summary(m))
        self.describe(games={"r9a": self.FOUR}, jobs=[], machines="slot-3")
        with self.assertRaisesRegex(aggregate.No, "round.json is missing or does not describe"):
            aggregate.collect("r9", self.root)

    def test_a_rom_named_by_one_run_counts_though_another_run_does_not_say(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        other = "3" * 40
        runs = [json.loads(settings_file(rom=other))["runs"][0], json.loads(settings_file("x"))["runs"][0]]  # the second: no configuration
        self.fought("sim-fire", json.dumps({"runs": runs}).encode())
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["sim"], m["comparable"], self.check()), ("unknown", "unknown", 1))
        self.assertIn(f"simulator job sim-fire: its record says ROM {ROM[:10]} and its settings file says ROM {other[:10]}", m["gaps"])

    def test_sim_py_is_known_however_its_path_is_spelled(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file(), command=["python3", "./agents/sim/sim.py", "--out", self.own("sim-fire", "sim.csv")])
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["jobs"][0]["sim"][0]["config"], [r["path"] for r in m["jobs"][0]["results"]]),
                         (CONFIG, [self.own("sim-fire", "sim.csv"), self.own("sim-fire", "sim.json")]))
        (self.root / self.own("sim-fire", "sim.json")).unlink()
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["jobs"][0]["missing_results"]), ("no", [self.own("sim-fire", "sim.json")]))

    def test_a_job_record_nested_too_deep_is_one_that_cannot_be_read(self) -> None:
        self.describe(games={}, jobs=["sim-fire"])
        self.record("sim-fire", 1, "done")
        (self.root / self.own("sim-fire", "record-try1.json")).write_bytes(b"[" * 200000)
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["failed"]["jobs"], m["jobs"][0]["state"]), (["sim-fire"], "unreadable record"))
        self.assertEqual(aggregate.command_of(self.root / self.own("sim-fire", "record-try1.json")), [])

    def test_a_setting_that_cannot_be_written_into_the_manifest_is_unknown(self) -> None:
        """An older Python reads deeper than it writes with an indent; here the writing is made to fail so."""
        self.describe(games={}, jobs=["sim-fire"])
        self.fought("sim-fire", settings_file())
        saved = self.root / self.own("sim-fire", "sim.json")
        self.assertNotEqual(aggregate.runs_in(saved), "unknown")
        with mock.patch.object(aggregate.json, "dumps", side_effect=RecursionError):
            self.assertEqual(aggregate.runs_in(saved), "unknown")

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
                self.assertEqual(m["gaps"][-1], NO_HASH)
        for name in names:
            self.game(name, again=True, commit="unknown", rom_sha1=ROM)  # what playthrough.py writes for a fact it cannot know
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["comparable"], m["faults"]), ("unknown", []))
        self.assertEqual(m["gaps"][-1], "not shown comparable: whether every game and job ran on one commit and one ROM is not recorded")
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
        self.assertEqual(m["gaps"][-1], NO_HASH)  # the games and the job record theirs: it is round.json's that is no hash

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

    # -- the caretakers' file --------------------------------------------------------------------------------------

    def caretakers(self, *rows) -> None:
        self.round.mkdir(parents=True, exist_ok=True)
        (self.round / "caretakers.json").write_text(json.dumps(list(rows)))

    def about_caretakers(self) -> tuple[object, list[str]]:
        """(the manifest's `caretakers`, the gaps that speak of them)."""
        m = aggregate.collect("r9", self.root)
        return m["tokens"]["caretakers"], [gap for gap in m["gaps"] if "caretaker" in gap]

    def pool_round(self) -> None:
        """A round of two jobs on the pool's slots 3 and 4: round.json names no machine."""
        self.describe(games={}, jobs=["sim-fire", "sim-water"], machines=[])
        self.record("sim-fire", 1, "done")
        self.record("sim-water", 1, "done", slot=4)

    NO_FILE = "the caretakers' tokens are recorded in no file: they are unknown, and in no total"
    NO_ROW = "the caretakers' tokens are unknown: caretakers.json has no row for these machines of the round: "

    def test_a_caretakers_row_for_every_machine_gives_their_sum_and_one_machine_without_gives_unknown(self) -> None:
        self.pool_round()
        before = aggregate.collect("r9", self.root)
        self.assertEqual(before["tokens"], {"unit": before["tokens"]["unit"], "players": "unknown", "interviewers": "unknown", "caretakers": "unknown",
                                            "total_without_caretakers": "unknown", "machines": {}})  # without the file: as it read before there was one
        self.assertIn(self.NO_FILE, before["gaps"])
        # 1000 + 1.25 * 2000 + 0.1 * 30000 + 5 * 400 = 8500
        self.caretakers(caretaker("claude/pool-slot-3"), caretaker(4, "sonnet", output_tokens=1000, dollars=1.5, day="2027-01-05"))
        m = aggregate.collect("r9", self.root)
        self.assertEqual({key: value for key, value in m["tokens"].items() if key != "unit"}, {
            "players": "unknown", "interviewers": "unknown", "caretakers": {"haiku": 8500, "sonnet": 11500},
            "total_without_caretakers": "unknown", "total_with_caretakers": 20000,
            "machines": {"slot-3": {"players": "unknown", "interviewers": "unknown", "caretakers": {"haiku": 8500}},
                         "slot-4": {"players": "unknown", "interviewers": "unknown", "caretakers": {"sonnet": 11500}}}})
        self.assertEqual([gap for gap in m["gaps"] if "caretaker" in gap], [])
        self.assertIn("tokens (weighted): players unknown; interviewers unknown; caretakers 20000 (haiku 8500, sonnet 11500)", aggregate.summary(m))
        self.assertEqual((m["complete"], m["comparable"], self.check()), ("yes", "yes", 0))
        self.caretakers(caretaker("slot-3"))
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["caretakers"], m["tokens"]["total_with_caretakers"], self.about_caretakers()[1]), ("unknown", "unknown", [self.NO_ROW + "slot-4"]))
        self.assertEqual((m["complete"], m["comparable"], self.check()), ("yes", "yes", 0))

    def test_the_caretakers_stand_in_the_total_of_a_players_round(self) -> None:
        self.four_games(machines=["slot-3", "origin/play-slot-4"])
        fire, water, grass, ice = self.FOUR
        self.rows_of("slot-3", players=[(fire, "100"), (water, "20")])
        self.rows_of("play-slot-4", players=[(grass, "3"), (ice, "1")])
        self.caretakers(caretaker("slot-3"), caretaker(4))  # a slot's number is the branch that ends in it
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["caretakers"], m["tokens"]["total_without_caretakers"], m["tokens"]["total_with_caretakers"]), ({"haiku": 17000}, 124000, 141000))
        self.assertEqual(m["tokens"]["machines"]["play-slot-4"]["caretakers"], {"haiku": 8500})
        self.caretakers(caretaker("slot-3"))
        self.assertEqual(self.about_caretakers(), ("unknown", [self.NO_ROW + "play-slot-4"]))
        self.caretakers(caretaker("slot-3"), caretaker("claude/check-slot-4"))  # another branch is another machine
        self.assertEqual(self.about_caretakers(), ("unknown", [self.NO_ROW + "play-slot-4",
                                                               "caretakers.json has rows for machines the round's files do not name, counted with the others: claude/check-slot-4"]))
        shutil.rmtree(self.round / "tokens")  # no player's row arrived: the caretakers alone are no total of the round
        self.caretakers(caretaker("slot-3"), caretaker(4))
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["caretakers"], m["tokens"]["total_with_caretakers"]), ({"haiku": 17000}, "unknown"))

    def test_a_slot_is_one_machine_however_a_row_writes_it(self) -> None:
        self.describe(games={}, jobs=["sim-fire"], machines=[])
        self.record("sim-fire", 1, "done")
        for machine in (3, "3", "slot 3", "slot-3", "claude/pool-slot-3", "origin/claude/pool-slot-3"):
            with self.subTest(machine=machine):
                self.caretakers(caretaker(machine))
                self.assertEqual(self.about_caretakers(), ({"haiku": 8500}, []))

    def test_every_try_of_a_job_names_a_machine_that_needs_a_row(self) -> None:
        self.describe(games={}, jobs=["sim-fire"], machines=[])
        self.record("sim-fire", 1, "failed", slot=5)
        self.record("sim-fire", 2, "done")
        self.caretakers(caretaker(3))
        self.assertEqual(self.about_caretakers(), ("unknown", [self.NO_ROW + "slot-5"]))
        self.caretakers(caretaker(3), caretaker(5))
        self.assertEqual(self.about_caretakers(), ({"haiku": 17000}, []))
        self.record("sim-fire", 1, "done", slot="here")  # this machine has no caretaker
        self.assertEqual(self.about_caretakers()[1], ["caretakers.json has rows for machines the round's files do not name, counted with the others: slot-5"])
        self.assertEqual(self.about_caretakers()[0], {"haiku": 17000})

    def test_a_machine_that_cannot_be_named_leaves_the_caretakers_unknown(self) -> None:
        nameless = "the caretakers' tokens are unknown: 1 jobs have no record that says on which machine each try ran: sim-fire"
        self.describe(games={}, jobs=["sim-fire"], machines=[])
        self.caretakers(caretaker(3))
        unnamed = "caretakers.json has rows for machines the round's files do not name, counted with the others: slot-3"
        self.assertEqual(self.about_caretakers(), ("unknown", [nameless, unnamed]))  # no record
        for slot in (None, "3", 0, True):
            with self.subTest(slot=slot):
                self.record("sim-fire", 1, "done", slot=slot)
                self.assertEqual(self.about_caretakers(), ("unknown", [nameless, unnamed]))
        self.record("sim-fire", 1, "done")
        self.assertEqual(self.about_caretakers(), ({"haiku": 8500}, []))
        (self.round / "tokens").mkdir()
        (self.round / "tokens/slot-4.json").write_text("{")
        self.assertEqual(self.about_caretakers(), ("unknown", ["the caretakers' tokens are unknown: a token file cannot be read, so it cannot be told that every machine has a row"]))
        self.four_games()  # games, and no `machines`; the round had no tokens at all without the file
        shutil.rmtree(self.round / "tokens")
        shutil.rmtree(self.round / "jobs")
        self.assertEqual(self.about_caretakers(), ("unknown", ["the caretakers' tokens are unknown: round.json names no `machines`, so it cannot be told that every machine has a row",
                                                               unnamed]))
        self.assertEqual(aggregate.collect("r9", self.root)["tokens"]["total_with_caretakers"], "unknown")

    def test_a_caretakers_file_that_cannot_be_read_is_one_gap_and_no_traceback(self) -> None:
        self.pool_round()
        path = self.round / "caretakers.json"
        gap = "caretakers.json cannot be read as a list of rows: the caretakers' tokens are unknown"

        def held(data: bytes) -> None:
            path.write_bytes(data)

        for name, make in (("no JSON", lambda: held(b"{")), ("no text", lambda: held(b"\xff")), ("an object", lambda: held(b"{}")), ("a number", lambda: held(b"7")),
                           ("too deep", lambda: held(b"[" * 200000)), ("a folder", path.mkdir), ("a link to nothing", lambda: path.symlink_to("not-there"))):
            with self.subTest(name):
                make()
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["tokens"]["caretakers"], m["tokens"]["total_with_caretakers"], self.about_caretakers()[1]), ("unknown", "unknown", [gap]))
                self.assertEqual((m["complete"], m["comparable"], self.check()), ("yes", "yes", 0))
                path.rmdir() if path.is_dir() else path.unlink()
        path.write_bytes(b"\xef\xbb\xbf" + json.dumps([caretaker(3), caretaker(4)]).encode())  # a byte-order mark is read
        self.assertEqual(self.about_caretakers(), ({"haiku": 17000}, []))

    def test_a_caretakers_row_that_is_not_whole_is_named_and_the_sum_is_unknown(self) -> None:
        self.pool_round()
        short = caretaker(4)
        del short["output_tokens"]
        no_number = "caretakers.json, row 3 (slot-4) holds no whole number of tokens as "
        cases = [(7, "caretakers.json, row 3 is no object: it is in no total"),
                 (short, no_number + "output_tokens: it is in no total"),
                 (caretaker(4, input_tokens=-1), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens=1.5), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens="1000"), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens="9" * 100000), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens=True), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens=10 ** 30), no_number + "input_tokens: it is in no total"),
                 (caretaker(4, input_tokens=None, output_tokens=float("nan")), no_number + "input_tokens, output_tokens: it is in no total"),
                 (caretaker(4, input_tokens=0, cache_creation_input_tokens=0, cache_read_input_tokens=0, output_tokens=0),
                  "caretakers.json, row 3 (slot-4) holds 0 tokens of every kind, and a session that ran used some: it is in no total"),
                 *((caretaker(machine), "caretakers.json, row 3 names no machine: it is in no total") for machine in (None, "", [], True, -4, 10 ** 30, "x" * 101, "a\nb"))]
        for bad, gap in cases:
            with self.subTest(bad=str(bad)[:200]):
                self.caretakers(caretaker(3), caretaker(4), bad)  # slot 4 has a whole row too: its sum would leave this one out
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["tokens"]["caretakers"], m["tokens"]["total_with_caretakers"], self.about_caretakers()[1]), ("unknown", "unknown", [gap]))
                self.assertEqual(m["tokens"]["machines"]["slot-4"]["caretakers"], "unknown")
                self.assertEqual((m["complete"], m["comparable"], self.check()), ("yes", "yes", 0))
        self.caretakers(caretaker(3), caretaker(4, output_tokens="x"))  # the one row of its machine: one line, not a second for "no row"
        self.assertEqual(self.about_caretakers()[1], ["caretakers.json, row 2 (slot-4) holds no whole number of tokens as output_tokens: it is in no total"])
        self.assertEqual(aggregate.collect("r9", self.root)["tokens"]["machines"]["slot-3"]["caretakers"], {"haiku": 8500})

    def test_two_caretakers_of_one_machine_count_and_one_row_twice_counts_once(self) -> None:
        self.pool_round()
        second = caretaker(3, output_tokens=0, extra="kept out")
        self.caretakers(caretaker(3), second, caretaker(4), caretaker("slot-3"))
        self.assertEqual(self.about_caretakers(), ({"haiku": 8500 + 6500 + 8500},
                                                   ["caretakers.json, row 4 (slot-3) is row 1 again (the same machine, family and counts): counted once"]))

    def test_a_family_that_is_not_one_of_the_four_counts_under_unknown(self) -> None:
        self.pool_round()
        for said in ("gpt", "claude-haiku-9", "", None, ["haiku"]):
            with self.subTest(said=said):
                self.caretakers(caretaker(3, said), caretaker(4))
                self.assertEqual(self.about_caretakers(), ({"haiku": 8500, "unknown": 8500},
                                                           ["caretakers.json, row 1 (slot-3) names none of the families haiku, sonnet, opus, fable: counted under unknown"]))

    def test_an_empty_caretakers_file_is_unknown(self) -> None:
        self.pool_round()
        self.caretakers()
        self.assertEqual(self.about_caretakers(), ("unknown", [self.NO_ROW + "slot-3, slot-4"]))
        shutil.rmtree(self.round / "jobs")
        self.describe(games={}, jobs=[], machines=[])
        self.assertEqual(self.about_caretakers(), ("unknown", ["the caretakers' tokens are unknown: caretakers.json holds no row"]))

    def test_a_round_without_games_leaves_an_interviewers_row_out_and_says_so(self) -> None:
        left_out = ("1 interviewers' rows are left out: no game of the round is stored and their machines have no players' row of it, "
                    "so nothing shows that they are this round's")
        call = ("2027-01-05 09:20", "2", "1000", "0.01")
        self.describe(games={}, jobs=[], machines=[])
        self.rows_of("slot-3", interviewers=[call])
        self.caretakers(caretaker("slot-3"))
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["tokens"]["interviewers"], m["tokens"]["total_without_caretakers"], m["tokens"]["caretakers"]), ("unknown", "unknown", {"haiku": 8500}))
        self.assertEqual([gap for gap in m["gaps"] if "interviewers' rows" in gap], [left_out])  # not also "every one is counted"
        self.assertEqual(self.check(), 1)  # it plans nothing, as without the row
        self.pool_round()  # two jobs that are done: the row changes no verdict and no exit code
        self.caretakers(caretaker("slot-3"), caretaker(4))
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["complete"], m["comparable"], m["tokens"]["total_with_caretakers"], self.check()), ("yes", "yes", 17000, 0))
        self.assertIn(left_out, m["gaps"])
        with mock.patch.object(aggregate.collect, "__defaults__", (self.root,)), mock.patch.object(aggregate, "REPO", self.root), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(aggregate.main(["r9"]), 0)
        self.assertEqual(json.loads((self.round / "manifest.json").read_text())["tokens"]["interviewers"], "unknown")
        # Games planned and none stored: a machine with a players' row of the round keeps its call, the other's is left out.
        self.describe(games={"r9a": self.FOUR}, jobs=[], machines=[])
        self.rows_of("slot-3", players=[(self.FOUR[0], "100")], interviewers=[call])
        self.rows_of("slot-4", interviewers=[("2027-01-05 09:30", "2", "500", "0.01")])
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["tokens"]["interviewers"], {"unknown": 1000})
        self.assertIn(left_out, m["gaps"])
        self.assertNotIn("every one is counted", " ".join(m["gaps"]))

    def test_a_caretakers_row_takes_only_a_name_a_machine_has(self) -> None:
        self.pool_round()
        self.describe(games={}, jobs=["sim-fire", "sim-water"], machines=["slot-3", "spare-box"])
        rows = (caretaker(3), caretaker(4), caretaker("origin/spare-box"))  # a whole row for every machine
        refused = "caretakers.json, row 4 names no machine: it is in no total"
        for word in ("session_EXAMPLEONLY", "EXAMPLEONLY", "session_EXAMPLEONLY-slot-3", "session_EXAMPLEONLY/slot 3", "claude/EXAMPLEONLY-slot-3",
                     "claude/pool-slot-3-EXAMPLEONLY", "claude/pool EXAMPLEONLY", "Slot-3", "here", "build box", "/tmp/build-box"):
            with self.subTest(word=word):
                self.caretakers(*rows, caretaker(word))
                m = aggregate.collect("r9", self.root)
                self.assertEqual((m["tokens"]["caretakers"], self.about_caretakers()[1]), ("unknown", [refused]))
                self.assertNotIn(word, json.dumps([m["tokens"], m["gaps"]]))  # copied nowhere
        for word in (3, "slot 3", "claude/pool-slot-3", "refs/remotes/origin/claude/check-slot-3"):
            with self.subTest(word=word):
                self.caretakers(*rows, caretaker(word, "sonnet"))
                self.assertEqual(self.about_caretakers()[0], {"haiku": 25500, "sonnet": 8500})

    def sheets(self, job: str, files: dict | None = None, state: str = "done") -> None:
        """A picture job's record as run_job.py writes it (a folder is no result file of its own), and its sheets."""
        self.record(job, 1, state, results=[], command=["uv", "run", "tests/play/anim_sheet.py", "SURF", "--out", self.own(job, "sheets")])
        for name, data in (files or {}).items():
            path = self.root / self.own(job, f"sheets/{name}")
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_a_pool_machines_sheets_are_collected_as_results_and_no_commit_takes_them(self) -> None:
        self.describe(games={}, jobs=["shots"])
        self.repository()
        files = {"surf.png": PNG + b"sheet", "surf.gif": b"GIF89a film"}
        self.branch("slot-3", lambda: self.sheets("shots", {**files, "frames.txt": b"no picture"}))
        lines = aggregate.from_branches("r9", ["slot-3"], self.root)
        self.assertEqual(lines[1:], [f"slot-3: took {self.own('shots', f'sheets/{name}')}" for name in ("surf.gif", "surf.png")])
        m = aggregate.collect("r9", self.root)
        self.assertEqual(m["jobs"][0]["results"], [{"path": self.own("shots", f"sheets/{name}"), "bytes": len(files[name]), "sha1": hashlib.sha1(files[name]).hexdigest()}
                                                   for name in ("surf.gif", "surf.png")])
        self.assertEqual((m["complete"], m["faults"], m["jobs"][0]["missing_results"]), ("yes", [], []))
        self.assertIn("job shots: no record holds the size or sha1 of a sheet, so its sheets are not shown to be the machine's", m["gaps"])
        aggregate.keep_sheets_out(m, self.root)
        named = {"round": "r9", "jobs": [{"id": "sheets", "results": [{"path": self.own("sheets", "sim.csv")}]}]}  # a job that is called so
        aggregate.keep_sheets_out(named, self.root)
        self.assertFalse((self.root / self.own("sheets", ".gitignore")).exists())
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "what was collected")
        held = subprocess.run(["git", "-C", str(self.root), "ls-files", self.own("shots", "sheets")], capture_output=True, text=True).stdout.split()
        self.assertEqual(held, [self.own("shots", "sheets/.gitignore")])
        for name in files:  # as a clone has the round: the .gitignore and no sheet
            (self.root / self.own("shots", f"sheets/{name}")).unlink()
        clone = aggregate.collect("r9", self.root)
        self.assertEqual((clone["complete"], clone["jobs"][0]["results"], clone["jobs"][0]["missing_results"]), ("yes", [], []))
        self.assertIn("job shots: its sheets are not kept in git, and none is here", clone["gaps"])

    def test_a_picture_job_without_a_sheet_or_with_a_linked_one_has_failed(self) -> None:
        self.describe(games={}, jobs=["shots"])
        self.sheets("shots")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["failed"]["jobs"], m["jobs"][0]["missing_results"]), (["shots"], [self.own("shots", "sheets") + " (no sheet)"]))
        self.sheets("shots", {"surf.png": b""})
        self.assertEqual(aggregate.collect("r9", self.root)["jobs"][0]["missing_results"], [self.own("shots", "sheets/surf.png") + " (empty)"])
        (self.root / self.own("shots", "sheets/surf.png")).unlink()
        (self.root / self.own("shots", "sheets/surf.png")).symlink_to(self.round / "round.json")
        m = aggregate.collect("r9", self.root)
        self.assertEqual((m["failed"]["jobs"], m["jobs"][0]["results"]), (["shots"], []))
        self.assertEqual(m["faults"], [f"job shots: {self.own('shots', 'sheets/surf.png')} is {aggregate.LINKED}"])

    def test_the_picture_kind_may_draw_into_its_own_folder_and_draw_sprite_and_album_sheets(self) -> None:
        queue = types.SimpleNamespace(settings=conf.load(REPO / "agents/config/resources.yaml"))
        fault = lambda *command: scheduler.Queue.command_fault(queue, {"kind": "picture-sheets", "id": "shots", "round": "r9", "command": list(command)})  # noqa: E731
        anim = ("uv", "run", "tests/play/anim_sheet.py", "SURF")
        self.assertEqual(fault(*anim, "--out", self.own("shots", "sheets")), "")
        self.assertIn("its own folder", fault(*anim, "--out", self.own("other", "sheets")))
        self.assertIn("may only go on as", fault(*anim, "--out", "agents/results/sheets"))
        self.assertEqual(fault("uv", "run", "agents/players/album.py", "water-average-0-r4e", "--kinds", "front,back", "--new"), "")
        sprites = ("uv", "run", "--with", "pillow", "app/dev_scripts/monotype_sprite_looks.py", "--sheet")
        self.assertEqual(fault(*sprites, "tests/play/results/sprites", "dugtrio"), "")
        self.assertIn("may only go on as", fault(*sprites, "app/graphics/x"))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_the_sheet_a_ticket_cites_is_kept_and_counted(self) -> None:
        for script in ("agents/players/backup.py", "agents/.gitignore", "tests/play/.gitignore"):
            (self.root / script).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(REPO / script, self.root / script)
        backup = lambda *words: subprocess.run([sys.executable, self.root / "agents/players/backup.py", *words], cwd=self.root, capture_output=True, text=True)  # noqa: E731
        drawn = self.root / "tests/play/results/anim/surf.png"
        drawn.parent.mkdir(parents=True)
        drawn.write_bytes(PNG + b"before")

        def ticket(name: str, team: str, evidence: str) -> None:
            path = self.root / f"agents/tickets/open/{name}-x.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"---\nid: {name}\nteam: {team}\nevidence: {evidence}\n---\n")

        done = backup("sheet", "r9", str(drawn))
        self.assertEqual((done.returncode, done.stdout), (0, "agents/results/rounds/r9/sheets/surf.png\n"))
        ticket("ANI-001", "animation", done.stdout.strip())
        ticket("ANI-002", "animation", "tests/play/results/anim/surf.png")  # cited where it was drawn: no clone has it
        ticket("SPR-001", "sprites", "the album's sheet of the backs; app/graphics/pokemon/muk/back.png")  # the game's art is no sheet
        ticket("UI-001", "ui", "agents/runs/fire-average-1-r4s/shots/bug-4.png")  # saved with the game
        ticket("UI-002", "ui", "app/src/party_menu.c, line 3")  # cites no picture
        ticket("TLS-001", "tools", "a sheet")  # no art ticket
        for path in ("agents/saved_runs/fire-average-1-r4s/shots/bug-4.png", "app/graphics/pokemon/muk/back.png"):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_bytes(PNG)
        self.repository()
        self.assertEqual(backup("cited").stdout, "art tickets that cite a sheet or picture: 4; of those, cite one that git holds: 2\n"
                                                 "cite none that git holds: ANI-002 SPR-001\n")
        drawn.write_bytes(PNG + b"after")  # a kept sheet is evidence: another picture of its name goes beside it
        again = backup("sheet", "r9", str(drawn)).stdout.strip()
        self.assertEqual(again, f"agents/results/rounds/r9/sheets/surf-{hashlib.sha1(PNG + b'after').hexdigest()[:8]}.png")
        self.assertEqual((self.root / "agents/results/rounds/r9/sheets/surf.png").read_bytes(), PNG + b"before")
        drawn.write_bytes(b"a log, not a picture")
        for words, said in ((("r9", str(drawn)), "is not a .png or .gif picture"), (("../x", str(drawn)), "a round's name"), (("r9", "none.png"), "cannot be read")):
            done = backup("sheet", *words)
            self.assertEqual((done.returncode, done.stdout), (1, ""))
            self.assertIn(said, done.stderr)


def caretaker(machine, family="haiku", **counts) -> dict:
    """A row of the caretakers' file, of 8500 weighted tokens unless a count is given."""
    return {"machine": machine, "family": family, "input_tokens": 1000, "cache_creation_input_tokens": 2000, "cache_read_input_tokens": 30000,
            "output_tokens": 400, **counts}


if __name__ == "__main__":
    unittest.main()
