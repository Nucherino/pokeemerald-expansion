#!/usr/bin/env python3
"""Checks of the tools that need no build and no emulator: python3 tests/tools_check.py

The exit codes a script can trust (check_sets.py, fleet.sh check, screens.py, lag_survey.py), the names fleet.sh takes,
that a start of the emulator that fails leaves none running, that the players' scripts and screens.py stop when not told
what to read, how the story check reads `--bosses`, worktree.sh's look at the build, what docs_check.py says of a
document's commands, and what evidence_check.py says of changed evidence. What would need the ROM or an emulator is
stood in for."""
import argparse
import ast
import contextlib
import datetime
import fcntl
import hashlib
import importlib.util
import inspect
import io
import json
import os
import re
import runpy
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest
import warnings
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[1]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def copy(script: str, root: Path) -> Path:
    target = root / script
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(REPO / script, target)
    return target


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)


# git with nobody's own settings
GIT_ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


def git(folder: Path, *command: str) -> str:
    return subprocess.run(["git", *command], cwd=folder, env=GIT_ENV, check=True, capture_output=True, text=True).stdout


def commit_all(folder: Path) -> str:
    for command in (["add", "-A"], ["commit", "-qm", "one"]):
        git(folder, *command)
    return git(folder, "rev-parse", "HEAD").strip()


class CheckSets(Folder):
    def run_on(self, *mon: str) -> subprocess.CompletedProcess:
        """check_sets.py on a made-up party file and made-up learnsets (it reads them from the folder it runs in)."""
        data = self.root / "app/src/data"
        write(data / "pokemon/all_learnables.json", '{"ZIGZAGOON": ["MOVE_TACKLE"]}')
        write(data / "pokemon/teachable_learnsets.h", "")
        write(data / "pokemon/egg_moves.h", "")
        write(data / "trainers.party", "=== TRAINER_ROXANNE_1 ===\nName: ROXANNE\n\n" + "\n".join(mon) + "\n")
        return subprocess.run([sys.executable, REPO / "agents/sim/check_sets.py", "ROXANNE_1"],
                              cwd=self.root, capture_output=True, text=True)

    def test_fair_set(self) -> None:
        done = self.run_on("Zigzagoon @ Oran Berry", "- Tackle")
        self.assertEqual((done.returncode, done.stdout), (0, ""), done.stderr)

    def test_move_it_cannot_learn(self) -> None:
        done = self.run_on("Zigzagoon @ Oran Berry", "- Tackle", "- Surf")
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("cannot learn Surf", done.stdout)

    def test_no_learnset(self) -> None:
        done = self.run_on("Wingull", "- Tackle")
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("no learnset found", done.stdout)

    @unittest.skipUnless((REPO / "app/src/data/pokemon/teachable_learnsets.h").exists(), "the build writes a table it reads")
    def test_the_game_itself(self) -> None:
        done = subprocess.run([sys.executable, "agents/sim/check_sets.py"], cwd=REPO, capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stdout), (0, ""), done.stderr)


class Fleet(Folder):
    NAMES = ("TYPES", "TAG", "MODEL", "EFFORT", "LEVELS", "STARTERS", "J", "STOP_AT", "HOLD_FIVE", "HOLD_WEEK",
             "TRAVEL", "INTERVIEW", "BOSSES")  # the settings a fleet line may set, as `fleet.sh` lists them
    SETTINGS = {"TYPES": "FIRE WATER", "TAG": "r6", "MODEL": "haiku", "EFFORT": "high", "LEVELS": "average",
                "STARTERS": "0 1 2", "J": "3", "HOLD_FIVE": "0.85", "HOLD_WEEK": "0.80", "TRAVEL": "mixed", "INTERVIEW": "1"}

    def setUp(self) -> None:
        """A copy of `fleet.sh` with a stand-in for all it starts, each of which adds a line to `started`. `uv` ends as
        told, keeps the environment of a check in `given` and writes the simulator's rows; `batch.sh` keeps the
        environment of a play line in `given`."""
        super().setUp()
        self.script = copy("agents/players/fleet.sh", self.root)
        copy("agents/orchestrator/job_auth.py", self.root)
        copy("agents/orchestrator/conf.py", self.root)
        self.started = started = self.root / "started"
        write(self.root / "agents/players/batch.sh",
              f'echo batch >> "{started}"\nenv > given\necho "the games" >> agents/results/batch.log\n')
        stand_ins = {
            "uv": f'echo uv >> "{started}"\necho "output of $2"\nenv > given\n'
                  'case "$2" in *story_check.py) exit $STORY_ENDS ;; esac\n'
                  'while [ $# -gt 0 ]; do [ "$1" = --out ] && echo row > "$2"; shift; done\n'
                  "exit $SIM_ENDS\n",
            "setsid": f'echo "$*" >> "{started}"\n',
            "pgrep": "exit 1\n",  # nothing runs yet
            # no wait, but the last one lets the stand-ins for what runs beside the script write their lines
            "sleep": '[ "$1" = 60 ] || exit 0\nn=0\n'
                     f'until grep -q keep.sh "{started}" && {{ [ "$INTERVIEW" != 1 ] || grep -q interview.py "{started}"; }}\n'
                     'do [ $n -lt 500 ] || exit 0; /bin/sleep 0.01; n=$((n + 1)); done\n',
        }
        for name, text in stand_ins.items():
            write(self.root / "bin" / name, "#!/bin/sh\n" + text)
            (self.root / "bin" / name).chmod(0o755)

    def fleet(self, *words: str, story: int = 0, sim: int = 0, **environment: str) -> subprocess.CompletedProcess:
        env = {name: value for name, value in os.environ.items() if name not in self.NAMES}
        env.update(GIT_ENV, **environment, PATH=f"{self.root / 'bin'}:{os.environ['PATH']}", STORY_ENDS=str(story), SIM_ENDS=str(sim))
        return subprocess.run(["sh", self.script, *words], capture_output=True, text=True, env=env, timeout=60)

    SPENDING = ('spending:\n  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "yes, up to the first mark"\n'
                '  allowance_checked: "read from the account page"\n  marks: [5000000]\n'
                '  covers:\n    kinds: [targeted-play, fleet-share]\n    machines: 1\n    until: "2099-01-01T00:00:00Z"\n')

    def authorize(self, spending: str | None = SPENDING, **changes) -> dict:
        """This folder as a checkout with a built ROM, and a GitHub stand-in whose `dev` records the spending approval
        and authorizes the job "r6-fire": for six games, of this commit and this ROM, until tomorrow. `changes` replace
        the job's own fields; `spending` is what `dev` has as agents/config/resources.yaml (None: no such file)."""
        if spending is not None:
            write(self.root / "agents/config/resources.yaml", spending)
        write(self.root / ".gitignore", "*.gba\n/given\n/started\n/bin/\n/origin.git/\n/agents/results/\n")
        write(self.root / "app/main.c", "int x;\n")
        write(self.root / "app/pokeemerald.gba", "the ROM")
        git(self.root, "init", "-q", "-b", "claude/r6-fire")
        commit = commit_all(self.root)
        day = lambda days: (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=days)).strftime("%Y-%m-%d")  # noqa: E731
        job = {"id": "r6-fire", "kind": "play", "state": "authorized", "owner_yes": {"date": day(0), "words": "yes, six games"},
               "expires": day(1), "branch": "claude/r6-fire", "commit": commit, "rom_sha1": hashlib.sha1(b"the ROM").hexdigest(), "games": 6,
               "settings": dict(self.SETTINGS)}
        job.update(changes)
        write(self.root / "agents/orchestrator/authorized_jobs.json", json.dumps({"jobs": [job]}))
        commit_all(self.root)
        git(self.root, "init", "-q", "--bare", "origin.git")
        git(self.root, "remote", "add", "origin", str(self.root / "origin.git"))
        git(self.root, "push", "-q", "origin", "HEAD:refs/heads/dev")
        return job

    def assert_no_players(self, done: subprocess.CompletedProcess, code: int, why: str) -> None:
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        self.assertIn(why, done.stdout)
        self.assertEqual(len(done.stdout.splitlines()), 1, done.stdout)
        self.assertFalse(self.started.exists())
        self.assertFalse((self.root / "agents/results").exists())

    def test_exit_code(self) -> None:
        for story, sim, expected in ((0, 0, 0), (1, 0, 1), (0, 1, 1)):
            with self.subTest(story=story, sim=sim):
                done = self.fleet("check", "TYPES=FIRE", story=story, sim=sim)
                self.assertEqual(done.returncode, expected, done.stderr)
                self.assertIn("story_check.py", done.stdout)  # the last lines, printed either way
                self.assertIn("sim-fire.csv", done.stdout)    # the simulator ran and its rows are counted

    def test_unknown_name(self) -> None:
        for unknown, words in (("PATH=/nowhere", ("PATH=/nowhere", "TYPES=FIRE")), ("LD_PRELOAD=x", ("LD_PRELOAD=x", "TYPES=FIRE")),
                               ("BASH_ENV=x", ("TYPES=FIRE", "BASH_ENV=x")), ("PYTHONPATH=.", ("TYPES=FIRE", "PYTHONPATH=.")),
                               ("TYPES TAG=x", ("TYPES=FIRE", "TYPES TAG=x")), ("JOB=r6-fire", ("TYPES=FIRE", "JOB=r6-fire"))):
            with self.subTest(word=unknown):
                done = self.fleet("check", *words)
                self.assert_no_players(done, 2, f"unknown name in {unknown}. It takes: {' '.join(self.NAMES)}")

    def test_every_known_name(self) -> None:
        values = {name: f"my {name}" for name in self.NAMES}
        values.update(TYPES="FIRE", BOSSES="$(touch ran) *")  # a value is taken as it is
        done = self.fleet("check", *(f"{name}={value}" for name, value in values.items()))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        given = (self.root / "given").read_text().splitlines()
        for name, value in values.items():
            self.assertIn(f"{name}={value}", given)
        self.assertFalse((self.root / "ran").exists())

    def test_play_without_a_job(self) -> None:
        """The play line runs unasked: without one authorized job in its words it starts nothing, whatever else is said."""
        self.authorize()
        for words, environment in (((), {}), (("TYPES=FIRE", "TAG=r5"), {}), ((), {"TYPES": "FIRE", "TAG": "r5", "JOB": "r6-fire"}),
                                   (("JOB=r6-fire", "MODEL=opus"), {}), (("MODEL=opus", "JOB=r6-fire"), {}), (("JOB=",), {}),
                                   (("r6-fire",), {})):
            with self.subTest(words=words, environment=environment):
                self.assert_no_players(self.fleet("play", *words, **environment), 2, "the play line is 'agents/players/fleet.sh play JOB=ID'")

    def test_play_an_authorized_job(self) -> None:
        self.authorize()
        write(self.root / "agents/orchestrator/datetime.py", "raise SystemExit('a module of this folder was loaded')\n")
        done = self.fleet("play", "JOB=r6-fire", MODEL="opus", STOP_AT="77", BOSSES="x", EVERY="0.001", PYTHONPATH=str(self.root / "bin"),
                          GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="url./nowhere/.insteadOf", GIT_CONFIG_VALUE_0=str(self.root / "origin.git"))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotIn("EVERY=", (self.root / "given").read_text())
        self.assertIn("the games", done.stdout)  # the log's last lines: the script's own end
        given = dict(line.split("=", 1) for line in (self.root / "given").read_text().splitlines() if "=" in line)
        self.assertEqual({name: given.get(name) for name in self.NAMES}, {**self.SETTINGS, "STOP_AT": "0", "BOSSES": None})
        self.assertEqual(sorted(self.started.read_text().splitlines()),
                         ["batch", "nohup sh agents/players/keep.sh", "nohup uv run agents/players/interview.py"])

    def test_play_a_job_that_may_not_start(self) -> None:
        tomorrow = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
        for changes, why in (
                ({"id": "other"}, "`dev` has 0 jobs of that name"),
                ({"kind": "sim"}, "not a play job"),
                ({"state": "proposed"}, "its state is 'proposed'"),
                ({"owner_yes": {"date": "", "words": "yes"}}, "no dated yes of the owner"),
                ({"owner_yes": {"date": tomorrow, "words": " "}}, "no dated yes of the owner"),
                ({"owner_yes": {"date": tomorrow, "words": "yes"}}, f"its yes is dated {tomorrow}"),
                ({"owner_yes": {"date": "2026-12-29", "words": None}}, "no dated yes of the owner"),
                ({"owner_yes": {"date": "2026-12-29", "words": False}}, "no dated yes of the owner"),
                ({"owner_yes": {"date": "2026-99-99", "words": "yes"}}, "no dated yes of the owner"),
                ({"expires": "2026-01-01"}, "it could start until 2026-01-01"),
                ({"expires": None}, "no date after which it may not start"),
                ({"expires": "2099-99-99"}, "no date after which it may not start"),
                ({"expires": "2099-01-01"}, "and a yes is good for 7"),
                ({"branch": "claude/r6-water"}, "it is for the machine on the branch claude/r6-water, and this checkout is on claude/r6-fire"),
                ({"branch": None}, "does not name the branch"),
                ({"games": 6.0}, "it was authorized for 6.0 games"),
                ({"games": True}, "it was authorized for True games"),
                ({"settings": {**self.SETTINGS, "TYPES": "FIRE FIRE"}}, "its TYPES names one of them twice"),
                ({"settings": {**self.SETTINGS, "STARTERS": "0 0 0", "TYPES": "FIRE"}, "games": 3}, "its STARTERS names one of them twice"),
                ({"commit": "0" * 40}, "does not have its commit 0000000000"),
                ({"commit": "HEAD"}, "by their full sha1"),
                ({"rom_sha1": "0" * 40}, "is not the job's ROM"),
                ({"games": 54}, "authorized for 54 games, and its settings start 6"),
                ({"settings": {**self.SETTINGS, "MODEL": "haiku --turns 9999"}}, "its MODEL is not a value MODEL can have"),
                ({"settings": {**self.SETTINGS, "TAG": "-x"}}, "its TAG is not a value"),
                ({"settings": {**self.SETTINGS, "TYPES": "FIRE WATER\nPATH=/x"}}, "its TYPES is not a value"),
                ({"settings": {**self.SETTINGS, "TYPES": "FIRE WATER'"}}, "its TYPES is not a value"),
                ({"settings": {**self.SETTINGS, "EFFORT": "max"}}, "its EFFORT is not a value"),
                ({"settings": {**self.SETTINGS, "PATH": "/nowhere"}}, "a setting this check does not know: 'PATH'"),
                ({"settings": {k: v for k, v in self.SETTINGS.items() if k != "MODEL"}}, "leaves open what decides the cost of its games: MODEL")):
            with self.subTest(changes=changes):
                for left in ("origin.git", ".git", "agents/orchestrator/authorized_jobs.json", "agents/config/resources.yaml"):
                    path = self.root / left
                    shutil.rmtree(path) if path.is_dir() else path.unlink(missing_ok=True)
                self.authorize(**changes)
                self.assert_no_players(self.fleet("play", "JOB=r6-fire"), 3, why)
                self.assertTrue(self.fleet("play", "JOB=r6-fire").stdout.startswith("no players for job 'r6-fire': "))

    def test_play_without_the_spending_approval_on_dev(self) -> None:
        """An authorized job starts no players while `dev` does not record the owner's spending approval in full."""
        ok = self.SPENDING
        for spending, why in ((None, "has no agents/config/resources.yaml"),
                              ("spending:\n  approved: false\n  marks: []\n", "spending.approved is not true"),
                              ("pool:\n  slots: 18\n", "spending.approved is not true"),
                              (ok.replace("approved: true", 'approved: "true"'), "spending.approved is not true"),
                              (ok.replace("2026-12-01", "2099-01-01"), "no day and no words of the owner"),
                              (ok.replace('  owner_words: "yes, up to the first mark"\n', ""), "no day and no words of the owner"),
                              (ok.replace('"read from the account page"', '" "'), "does not say how the allowance was checked"),
                              (ok.replace("[5000000]", "[]"), "no marks at which to stop and ask"),
                              (ok.replace("[5000000]", "[0]"), "no marks at which to stop and ask"),
                              (ok.split("  covers:")[0], "does not say what it covers"),
                              (ok.replace("[targeted-play, fleet-share]", "[story-check]"), "does not cover targeted-play jobs"),
                              (ok.replace("[targeted-play, fleet-share]", "[targeted-play]"), "does not cover fleet-share jobs"),
                              (ok.replace("2099-01-01T00:00:00Z", "2026-12-02T00:00:00Z"), "covers jobs until 2026-12-02T00:00:00Z"),
                              (ok.replace("machines: 1", "machines: many"), "no number of machines at once"),
                              ((REPO / "agents/config/resources.yaml").read_text(), "does not cover targeted-play jobs"),  # as recorded
                              ("spending: [approved\n", "cannot be read")):
            with self.subTest(spending=spending):
                for left in ("origin.git", ".git", "agents/orchestrator/authorized_jobs.json", "agents/config/resources.yaml"):
                    path = self.root / left
                    shutil.rmtree(path) if path.is_dir() else path.unlink(missing_ok=True)
                self.authorize(spending=spending)
                self.assert_no_players(self.fleet("play", "JOB=r6-fire"), 3, why)
        write(self.root / "agents/config/resources.yaml", ok)  # this checkout's own copy approves: `dev` decides, not this folder
        self.assert_no_players(self.fleet("play", "JOB=r6-fire"), 3, "cannot be read")

    def test_play_from_a_checkout_that_is_not_the_jobs(self) -> None:
        self.authorize()
        cases = {"another machine's branch": lambda: git(self.root, "checkout", "-q", "-b", "claude/other"),
                 "no branch": lambda: git(self.root, "checkout", "-q", "--detach"),
                 "a changed check": lambda: write(self.root / "agents/orchestrator/job_auth.py", "print('TYPES=FIRE')\n"),
                 "a changed source": lambda: write(self.root / "app/main.c", "int y;\n"),
                 "a new source": lambda: write(self.root / "agents/sim/new.py", "\n"),
                 "a later commit of a source": lambda: (write(self.root / "agents/mcp/x.lua", "\n"), commit_all(self.root)),
                 "another ROM": lambda: write(self.root / "app/pokeemerald.gba", "another ROM"),
                 "no ROM": (self.root / "app/pokeemerald.gba").unlink,
                 "its own copy of the list, with other settings": lambda: write(
                     self.root / "agents/orchestrator/authorized_jobs.json", '{"jobs": []}'),
                 "no way to GitHub": lambda: shutil.rmtree(self.root / "origin.git")}
        whys = ("this checkout is on claude/other", "this checkout is on no branch", "ITS OWN",
                "have changes that are not committed (app/main.c)", "have changes that are not committed (agents/sim/)",
                "are not those of its commit", "is not the job's ROM", "no built ROM here", None, "could not be fetched")
        for (case, change), why in zip(cases.items(), whys):
            with self.subTest(case=case):
                change()
                done = self.fleet("play", "JOB=r6-fire")
                git(self.root, "checkout", "-q", "-f", "claude/r6-fire")
                git(self.root, "reset", "-q", "--hard", "HEAD")
                git(self.root, "clean", "-qfd")
                if case == "a later commit of a source":
                    git(self.root, "reset", "-q", "--hard", "HEAD~1")
                write(self.root / "app/pokeemerald.gba", "the ROM")
                if why == "ITS OWN":  # NOT HELD, and job_auth.py says so: the approved line runs the checkout's own scripts, so
                    self.assertEqual(done.returncode, 0, done.stdout + done.stderr)  # a session that changes the check gets
                    self.assertTrue(self.started.exists())                           # its players. Kept here so that it is known.
                    self.started.unlink()
                    shutil.rmtree(self.root / "agents/results")
                elif why is None:  # dev's copy decides, not this folder's: the job still starts, with dev's settings
                    self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                    self.started.unlink()
                    shutil.rmtree(self.root / "agents/results")
                else:
                    self.assert_no_players(done, 3, why)

    def test_the_real_list_authorizes_nothing_yet(self) -> None:
        jobs = json.loads((REPO / "agents/orchestrator/authorized_jobs.json").read_text())
        self.assertEqual(jobs["jobs"], [])


class Batch(Folder):
    def test_a_setting_brings_no_option(self) -> None:
        script = copy("agents/players/batch.sh", self.root)
        write(self.root / "bin/setsid", f'#!/bin/sh\necho "$*" > "{self.root}/started"\n')
        write(self.root / "bin/pgrep", "#!/bin/sh\nexit 1\n")
        for name in ("setsid", "pgrep"):
            (self.root / "bin" / name).chmod(0o755)
        (self.root / "agents/results").mkdir(parents=True)
        run = lambda **settings: subprocess.run(  # noqa: E731
            ["sh", script], capture_output=True, text=True, timeout=30,
            env={**os.environ, **settings, "PATH": f"{self.root / 'bin'}:{os.environ['PATH']}"})
        for name, value in (("MODEL", "haiku --turns 9999"), ("TAG", "-x"), ("TYPES", "FIRE --report"), ("LEVELS", "average;x"),
                            ("EFFORT", "$(touch ran)"), ("STARTERS", "*"), ("J", "4 --budget 0")):
            with self.subTest(name=name):
                done = run(**{name: value})
                self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
                self.assertIn("not a plain word in a setting", done.stdout)
                self.assertFalse((self.root / "started").exists())
        done = run(TYPES="FIRE WATER", MODEL="claude-haiku-5-5", TAG="r6", LEVELS="average", STARTERS="0 1 2", J="3", EFFORT="high")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        for _ in range(200):  # the launcher's stand-in runs beside the script
            if (self.root / "started").exists():
                break
            time.sleep(0.01)
        self.assertEqual((self.root / "started").read_text().strip(),
                         "nohup uv run agents/players/playthrough.py FIRE WATER --levels average --starters 0 1 2 -j 3 "
                         "--model claude-haiku-5-5 --effort high --tag r6")

class LagSurvey(unittest.TestCase):
    def survey(self, name: str) -> int:
        sc = mock.MagicMock()
        emu = sc.Run.return_value.emu
        emu.symbols = {"gSaveBlock2Ptr": 0}
        emu.read.side_effect = lambda address, size: bytes(size)  # a clock that stands still: every map is slow
        emu.command.return_value = "frame 1"

        def warp(name):
            if name == "NOWHERE":
                raise KeyError(name)

        sc.Run.return_value.warp.side_effect = warp
        with mock.patch.dict(sys.modules, {"story_check": sc}), mock.patch.object(sys, "argv", ["lag_survey.py", name]), \
                contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(REPO / "tests/play/lag_survey.py"), run_name="__main__")
        return end.exception.code

    def test_slow_map_is_a_result(self) -> None:
        self.assertEqual(self.survey("ROUTE101"), 0)

    def test_map_not_measured(self) -> None:
        self.assertEqual(self.survey("NOWHERE"), 1)


class Screens(Folder):
    def screens(self, *words: str, tm_taught: bool = True) -> tuple[int, str, mock.MagicMock]:
        """screens.py's picture of a Pokémon learning a move, on a stand-in game: with no TM to teach it is a problem.
        Returns its exit code, what it said on stderr and the stand-in for the emulator server."""
        class Run:
            def screen(self): return "MainCB2" if tm_taught else "CB2_Overworld"  # MainCB2: the move to forget
            def press(self, *args, **more): pass

        gba = mock.MagicMock(ROM_START=0, AGENTS=self.root)
        emu = gba.launch.return_value
        emu.symbols, emu.rom = {"gMonotypeHarnessInfo": 0, "gBagPosition": 0}, bytes(18)
        story_check = types.SimpleNamespace(Run=Run, function_names=dict, gba=gba, WARP_DESTINATION=0, MENU_CURSOR=0)
        stands_in = {"story_check": story_check, "PIL": mock.MagicMock(), "play": mock.MagicMock(), "play.common": mock.MagicMock()}
        write(self.root / "saved_runs/water-average-0-r4e/game.sav", "")  # the save it asks for by default
        said = io.StringIO()
        with mock.patch.dict(sys.modules, stands_in), \
                mock.patch.object(sys, "argv", ["screens.py", str(self.root / "out"), "learn", *words]), \
                contextlib.redirect_stderr(said), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(REPO / "tests/play/screens.py"), run_name="__main__")
        return end.exception.code, said.getvalue(), gba

    def test_exit_code(self) -> None:
        self.assertEqual(self.screens(tm_taught=True)[0], 0)
        self.assertEqual(self.screens(tm_taught=False)[0], 1)

    def test_no_saved_game(self) -> None:
        code, said, gba = self.screens("--run", "no-such-run")
        self.assertEqual(code, 2, said)
        self.assertIn("no saved game no-such-run", said)
        gba.launch.assert_not_called()
        self.assertFalse((self.root / "out").exists())


class PlayerScripts(Folder):
    """The scripts that read one round of the players' games, run without its tag: a made-up copy of the repository that
    holds a game of an old round, and a stand-in for git that notes that it was asked."""

    def assert_usage(self, script: str, *words: str, tag: str = None) -> None:
        target = copy(f"agents/players/{script}", self.root)
        for tags in ("r3x54", "night1"):  # the rounds that were read when none was named
            write(self.root / f"agents/runs/fire-average-0-{tags}.sessions/session-1.json",
                  '{"message": {"content": [{"type": "tool_result", "content": "\\"Aaa used Ember!\\""}]}}\n')
        (self.root / "agents/results").mkdir(parents=True, exist_ok=True)
        write(self.root / "bin/git", f'#!/bin/sh\necho "$*" >> "{self.root / "git-asked"}"\n')
        (self.root / "bin/git").chmod(0o755)
        env = {name: value for name, value in os.environ.items() if name != "TAG"}
        env["PATH"] = f"{self.root / 'bin'}:{os.environ['PATH']}"
        if tag:
            env["TAG"] = tag
        done = subprocess.run([sys.executable, target, *words], cwd=self.root, env=env, capture_output=True, text=True,
                              timeout=60)
        usage = ast.get_docstring(ast.parse(target.read_text()))  # cleandoc: Python 3.13 takes a docstring's indent off
        self.assertEqual((done.returncode, done.stdout, inspect.cleandoc(done.stderr)), (1, "", usage))
        self.assertFalse((self.root / "git-asked").exists())
        self.assertEqual(list((self.root / "agents/results").iterdir()), [])

    def test_bosses(self) -> None:
        for words in ((), ("--no-fetch",)):
            with self.subTest(words=words):
                self.assert_usage("bosses.py", *words)

    def test_moves(self) -> None:
        for words in ((), ("--help",)):
            with self.subTest(words=words):
                self.assert_usage("moves.py", *words)

    def test_grind(self) -> None:
        for words, tag in (((), None), (("average",), None), (("--help",), "r4e")):
            with self.subTest(words=words, tag=tag):
                self.assert_usage("grind.py", *words, tag=tag)


# In place of mGBA: it opens the harness's port, answers each line with what the file `answers` holds (with "nothing",
# it closes its side without a word) and, like a hung mGBA, goes on running when its job has given it up.
STAND_IN = """#!{python}
import os, socket, sys, time
connection = socket.create_server(("127.0.0.1", int(os.environ["HARNESS_PORT"]))).accept()[0]
answers = open({answers!r}).read()
if answers == "nothing":
    connection.shutdown(socket.SHUT_WR)
else:
    for line in connection.makefile("rb"):
        connection.sendall(answers.encode() + b"\\n")
        if line.startswith(b"quit"):
            sys.exit()
time.sleep(60)
"""


def mcp_server():
    """agents/mcp/mcp_server.py, with stand-ins for the packages `uv` would give it and for the players' tools."""
    exceptions = types.SimpleNamespace(ToolError=type("ToolError", (Exception,), {}))
    stands_in = {name: mock.MagicMock() for name in ("mcp", "mcp.server", "mcp.server.mcpserver", "PIL", "play_tools")}
    stands_in["mcp.server.mcpserver.exceptions"] = exceptions
    spec = importlib.util.spec_from_file_location("mcp_server_checked", REPO / "agents/mcp/mcp_server.py")
    module = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, stands_in):
        sys.modules[spec.name] = module  # it hands itself to play_tools by name
        spec.loader.exec_module(module)
    return module


class FailedStart(Folder):
    """mcp_server.py's launch() on a made-up run folder, with a stand-in program in place of mGBA."""
    SPECIES_AT = 0x08000000  # where the made-up ROM's species table has Bulbasaur's two types

    def setUp(self) -> None:
        super().setUp()
        self.gba = mcp_server()
        self.gba.RUNS, self.gba.MGBA = self.root / "runs", self.root / "mgba"
        self.gba.ensure_display = lambda: None
        write(self.gba.MGBA, STAND_IN.format(python=sys.executable, answers=str(self.root / "answers")))
        self.gba.MGBA.chmod(0o755)
        self.folder = self.gba.RUNS / "run"
        self.addCleanup(self.end_what_is_left)

    def end_what_is_left(self) -> None:
        for process in self.gba.emulators_on(self.folder / "game.gba"):  # only the stand-ins of this test name it
            os.kill(process, signal.SIGKILL)

    def start(self, answers: str, species_at: int = SPECIES_AT):
        """launch() of the run "run" as it is (keep): the stand-in answers `answers`, the map says `species_at`."""
        rom = bytearray(0x400)
        at = self.gba.SPECIES_INFO_SIZE + self.gba.SPECIES_INFO_TYPES
        numbers = {name: number for number, name in self.gba.TYPE_NAMES.items()}
        rom[at:at + 2] = numbers["GRASS"], numbers["POISON"]
        self.folder.mkdir(parents=True, exist_ok=True)
        (self.folder / "game.gba").write_bytes(rom)
        write(self.folder / "game.map", f"                0x{species_at:08x}                gSpeciesInfo\n")
        write(self.root / "answers", answers)
        return self.gba.launch("run", None, keep=True)

    def test_no_emulator_is_left_and_the_name_is_free(self) -> None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", ResourceWarning)  # the server leaves its sockets to Python to close
            for answers, species_at, said in (("nothing", self.SPECIES_AT, "mGBA stopped"),
                                              ("err not now", self.SPECIES_AT, "err not now"),
                                              ("ok", self.SPECIES_AT + 0x200, "layout changed")):
                with self.subTest(answers=answers):
                    with self.assertRaisesRegex(self.gba.ToolError, said):
                        self.start(answers, species_at)
                    self.assertEqual(self.gba.emulators_on(self.folder / "game.gba"), [])
                    emulator = self.start("ok")  # the same name, at once
                    self.assertEqual(len(self.gba.emulators_on(self.folder / "game.gba")), 1)
                    emulator.close()
                    del emulator


class RefusedStart(Folder):
    """mcp_server.py's limit for a run folder that stays in use: a count kept on disk, a span of time, one failure line."""

    def setUp(self) -> None:
        super().setUp()
        self.gba = mcp_server()
        self.gba.RUNS, self.gba.MGBA = self.root / "runs", self.root / "mgba"
        write(self.gba.MGBA, "")
        self.gba.CLAIM_WAIT, self.gba.CLAIM_TRIES, self.gba.CLAIM_SECONDS, self.gba.CLAIM_FORGET = 0.3, 3, 60, 600
        self.folder = self.gba.RUNS / "run"
        self.record = self.gba.RUNS / ".run.refused.json"
        self.gba.RUNS.mkdir()
        self.held = self.gba.claim_folder(self.folder)  # another job's lock on the folder (the lock is the file's, not the process's)
        self.addCleanup(self.held.close)
        self.quiet = contextlib.redirect_stderr(io.StringIO())

    def failures(self) -> list[dict]:
        log = self.gba.RUNS / "refused.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def test_three_refusals_then_given_up(self) -> None:
        for _ in range(2):
            with self.assertRaisesRegex(self.gba.ToolError, rf"is in use: another job has .* open \(process {os.getpid()}, since 20"):
                self.gba.claim_folder(self.folder)
        self.assertEqual(self.failures(), [])
        said = io.StringIO()
        with self.assertRaisesRegex(self.gba.RunFolderGivenUp, "Given up after 3 refused starts") as given_up, contextlib.redirect_stderr(said):
            self.gba.claim_folder(self.folder)
        self.assertEqual(given_up.exception.code, 75)  # a script that is ended by it ends with this
        self.assertIsInstance(given_up.exception, SystemExit)
        self.assertIn("Given up after 3 refused starts", said.getvalue())  # a thread that ends says why
        (failure,) = self.failures()
        self.assertEqual((failure["run"], failure["state"], failure["tries"], failure["asked_by"]),
                         ("run", "given up", 3, os.getpid()))
        for field in ("first_refused", "given_up", "held_since"):
            self.assertRegex(failure[field], r"^20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertIn(f"process {os.getpid()}", failure["held_by"])
        started = time.monotonic()
        with self.assertRaises(self.gba.RunFolderGivenUp), self.quiet:  # asked again: refused at once, and no second line
            self.gba.claim_folder(self.folder)
        self.assertLess(time.monotonic() - started, 0.25)
        self.assertEqual(len(self.failures()), 1)
        with self.assertRaises(BlockingIOError):  # the holder was never touched
            with open(self.gba.RUNS / ".run.lock", "a") as third:
                fcntl.flock(third, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def test_a_job_started_again_goes_on_counting(self) -> None:
        """The count is on disk: a new process (here: the module loaded anew) does not get three new tries."""
        for _ in range(2):
            with self.assertRaises(self.gba.ToolError):
                self.gba.claim_folder(self.folder)
        again = mcp_server()
        again.RUNS, again.CLAIM_WAIT = self.gba.RUNS, 0.3
        with self.assertRaisesRegex(again.RunFolderGivenUp, "Given up after 3 refused starts"), self.quiet:
            again.claim_folder(self.folder)
        once_more = mcp_server()
        once_more.RUNS, started = self.gba.RUNS, time.monotonic()
        with self.assertRaises(once_more.RunFolderGivenUp), self.quiet:  # with the real wait of 10 s it would not be at once
            once_more.claim_folder(self.folder)
        self.assertLess(time.monotonic() - started, 0.25)
        self.assertEqual(len(self.failures()), 1)

    def test_the_span_of_time(self) -> None:
        self.gba.CLAIM_SECONDS = 0  # the first refusal is already past it
        with self.assertRaisesRegex(self.gba.RunFolderGivenUp, "Given up after 1 refused starts"), self.quiet:
            self.gba.claim_folder(self.folder)
        self.assertEqual(len(self.failures()), 1)

    def test_an_old_refusal_is_forgotten(self) -> None:
        self.gba.CLAIM_FORGET = 0  # every refusal is older than that when the next one comes
        for _ in range(4):
            with self.assertRaises(self.gba.ToolError):
                self.gba.claim_folder(self.folder)
        self.assertEqual(self.failures(), [])

    def test_a_start_that_succeeds_ends_the_count(self) -> None:
        for _ in range(2):
            with self.assertRaises(self.gba.ToolError):
                self.gba.claim_folder(self.folder)
        self.assertEqual(json.loads(self.record.read_text())["askers"], [os.getpid()])
        self.held.close()
        self.gba.claim_folder(self.folder).close()  # the only job that was refused was the holder itself: the count is over
        self.assertFalse(self.record.exists())

    def test_the_holders_own_next_start_does_not_end_the_others_count(self) -> None:
        self.gba.CLAIM_SECONDS = 0
        with self.assertRaises(self.gba.RunFolderGivenUp), self.quiet:
            self.gba.claim_folder(self.folder)
        state = json.loads(self.record.read_text())
        self.record.write_text(json.dumps({**state, "askers": [os.getpid() + 1]}))  # as if another job had been the one refused
        self.held.close()  # the holder closes its game and starts the next (the simulator, every 150 fights)
        self.held = self.gba.claim_folder(self.folder)
        with self.assertRaises(self.gba.RunFolderGivenUp), self.quiet:  # still given up, and at once
            self.gba.claim_folder(self.folder)
        self.assertEqual(len(self.failures()), 1)
        self.record.write_text(json.dumps({**state, "askers": [os.getpid() + 1], "holder_pid": os.getpid() + 2}))
        self.held.close()
        self.held = self.gba.claim_folder(self.folder)  # a job that is not that holder gets the folder: the count is over
        self.assertFalse(self.record.exists())

    def test_eight_jobs_refused_at_the_same_moment_count_one_by_one(self) -> None:
        self.gba.CLAIM_TRIES, self.gba.CLAIM_WAIT = 8, 0
        ends, read = [], self.gba.counted

        def read_and_pause(record):  # each job reads the count and is held up before it writes: without the guard all eight read the same number
            state = read(record)
            time.sleep(0.05)
            return state

        self.gba.counted = read_and_pause
        self.addCleanup(setattr, self.gba, "counted", read)

        def ask() -> None:
            try:
                self.gba.claim_folder(self.folder)
            except self.gba.ToolError:
                ends.append("refused")
            except SystemExit:
                ends.append("given up")

        threads = [threading.Thread(target=ask) for _ in range(8)]
        with self.quiet:
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(20)
        state = json.loads(self.record.read_text())
        self.assertEqual((state["tries"], state["given_up"]), (8, True))
        self.assertEqual(sorted(ends), ["given up"] + ["refused"] * 7)
        self.assertEqual(len(self.failures()), 1)
        self.assertEqual(list(self.gba.RUNS.glob("*.tmp")), [])

    def test_a_count_that_is_damaged_or_cannot_be_written(self) -> None:
        for damage in ('{"tries": "x"}', "[1]", '{"tries": 2, "first": 1, "last": null, "given_up": false, "askers": []}', "{"):
            self.record.write_text(damage)
            with self.subTest(damage=damage), self.assertRaises(self.gba.ToolError):  # read as a new count, not an error
                self.gba.claim_folder(self.folder)
            self.assertEqual(json.loads(self.record.read_text())["tries"], 1)
        self.record.unlink()
        self.record.mkdir()  # nothing can be written in its place
        tries = 0
        with self.assertRaisesRegex(self.gba.RunFolderGivenUp, "could not be written .*so this is the only try"), self.quiet:
            while tries < 50:  # the simulator's loop: an OSError here would send it round without end
                tries += 1
                try:
                    self.gba.claim_folder(self.folder)
                except (self.gba.ToolError, OSError):
                    pass
        self.assertEqual(tries, 1)

    def test_a_loop_that_starts_again_on_every_error_ends(self) -> None:
        """The simulator's worker, whose file cannot change: `except (ToolError, OSError): start again`."""
        self.assertFalse(issubclass(self.gba.RunFolderGivenUp, Exception))
        tries = 0
        with self.assertRaises(self.gba.RunFolderGivenUp), self.quiet:
            while tries < 50:
                tries += 1
                try:
                    self.gba.launch("run", None, keep=True)
                except (self.gba.ToolError, OSError):
                    pass
        self.assertEqual(tries, 3)
        self.assertEqual(self.gba.emulators_on(self.folder / "game.gba"), [])

    def test_four_workers_two_of_them_refused(self) -> None:
        """As the simulator's threads: sim-0 and sim-1 are another job's, sim-2 and sim-3 are free."""
        self.gba.CLAIM_WAIT = 0.05
        held = [self.gba.claim_folder(self.gba.RUNS / f"sim-{index}") for index in (0, 1)]
        ended: dict[int, str] = {}

        def worker(index: int) -> None:
            for _ in range(50):
                try:
                    self.gba.claim_folder(self.gba.RUNS / f"sim-{index}").close()
                    ended[index] = "got it"
                    return
                except (self.gba.ToolError, OSError):
                    pass
                except SystemExit as error:  # what ends a real thread; kept here to be looked at
                    ended[index] = f"given up, {error.code}"
                    return

        threads = [threading.Thread(target=worker, args=(index,)) for index in range(4)]
        with self.quiet:
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(20)
        for lock in held:
            lock.close()
        self.assertEqual(ended, {0: "given up, 75", 1: "given up, 75", 2: "got it", 3: "got it"})
        self.assertEqual(sorted(failure["run"] for failure in self.failures()), ["sim-0", "sim-1"])


def story_check_arguments():
    """The story check's own `arguments`, with the two lists it reads them against. The script itself can't be imported
    without a built game, so these three are taken out of its source."""
    wanted = {"BOSS_NAMES", "TRIALS", "arguments"}
    tree = ast.parse((REPO / "tests/play/story_check.py").read_text())
    tree.body = [node for node in tree.body
                 if (isinstance(node, ast.FunctionDef) and node.name in wanted)
                 or (isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) in wanted)]
    names = {"argparse": argparse, "re": re, "source": lambda path: (REPO / "app" / path).read_text()}
    exec(compile(tree, "story_check.py", "exec"), names)
    assert len(names["TRIALS"]) == 18, names["TRIALS"]
    return names["arguments"]


class Bosses(unittest.TestCase):
    def test_commands(self) -> None:
        read = story_check_arguments()
        for line, bosses, kinds in (("", [], []),
                                    ("FIRE WATER", [], ["FIRE", "WATER"]),
                                    ("--bosses FLANNERY_1", ["FLANNERY_1"], []),
                                    ("FIRE --bosses FLANNERY_1", ["FLANNERY_1"], ["FIRE"]),
                                    ("--bosses FLANNERY_1 FIRE", ["FLANNERY_1"], ["FIRE"]),
                                    ("FIRE --bosses JUAN_1 DRAKE WATER", ["JUAN_1", "DRAKE"], ["FIRE", "WATER"]),
                                    ("-j 4 --bosses ICE --scenes b", [], ["ICE"])):
            with self.subTest(line=line):
                args = read(line.split())
                self.assertEqual((args.bosses, args.types), (bosses, kinds))

    def test_unknown_word(self) -> None:
        read = story_check_arguments()
        said = io.StringIO()
        with contextlib.redirect_stderr(said), self.assertRaises(SystemExit) as end:
            read(["--bosses", "FLANERY_1", "FIRE"])
        self.assertEqual(end.exception.code, 2)
        self.assertIn("neither a boss nor a type: FLANERY_1\n", said.getvalue())


class Worktree(Folder):
    """worktree.sh on a small made-up repository whose "ROM" is a file with a chosen time."""

    def setUp(self) -> None:
        super().setUp()
        self.main = self.root / "main"
        self.script = copy("agents/teams/worktree.sh", self.main)
        write(self.main / "app/.gitignore", "*.gba\n")
        self.source = self.main / "app/main.c"
        write(self.source, "int x;\n")
        git(self.main, "init", "-q")
        commit_all(self.main)

    def build(self, seconds_from_now: int) -> None:
        rom = self.main / "app/pokeemerald.gba"
        write(rom, "rom")
        when = time.time() + seconds_from_now
        os.utime(rom, (when, when))

    def make_worktree(self) -> subprocess.CompletedProcess:
        return subprocess.run(["sh", self.script, "T-1"], env=GIT_ENV, capture_output=True, text=True)

    def assert_refused(self, why: str) -> None:
        done = self.make_worktree()
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertEqual(len(done.stderr.splitlines()), 1, done.stderr)
        self.assertIn(why, done.stderr)
        self.assertFalse((self.root / "wt").exists())

    def test_no_build(self) -> None:
        self.assert_refused("no build")

    def test_source_newer_than_the_build(self) -> None:
        self.build(-3600)
        self.assert_refused("older than app/")

    def test_change_not_committed(self) -> None:
        write(self.source, "int y;\n")
        self.build(60)
        self.assert_refused("not committed")

    def test_new_file_not_committed(self) -> None:
        write(self.main / "app/new.c", "int z;\n")
        self.build(60)
        self.assert_refused("not committed (app/new.c)")

    def test_new_file_that_git_is_set_to_hide(self) -> None:
        git(self.main, "config", "status.showUntrackedFiles", "no")
        self.test_new_file_not_committed()

    def test_build_of_this_commit(self) -> None:
        self.build(60)
        done = self.make_worktree()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue((self.root / "wt/T-1/app/pokeemerald.gba").exists())

    def commit_later(self, seconds_from_now: int) -> None:
        """A commit that HEAD's log dates at the given time (the log takes the committer's date)."""
        when = f"@{int(time.time()) + seconds_from_now} +0000"
        for command in (["add", "-A"], ["commit", "-qm", "later"]):
            subprocess.run(["git", *command], cwd=self.main, env=dict(GIT_ENV, GIT_COMMITTER_DATE=when), check=True,
                           capture_output=True)

    def test_deletion_not_committed(self) -> None:
        self.source.unlink()
        self.build(60)
        self.assert_refused("not committed (app/main.c)")

    def test_deletion_committed_after_the_build(self) -> None:
        write(self.main / "app/other.c", "int o;\n")
        commit_all(self.main)
        self.build(60)
        self.source.unlink()
        self.commit_later(120)
        self.assert_refused("still holds app/main.c, which a commit made after it took away")

    def test_move_committed_after_the_build(self) -> None:
        self.build(60)
        git(self.main, "mv", "app/main.c", "app/moved.c")  # the moved file keeps its time: nothing is newer than the ROM
        self.commit_later(120)
        self.assert_refused("still holds app/main.c, which a commit made after it took away")

    def test_file_added_and_deleted_again_after_the_build(self) -> None:
        write(self.main / "app/extra.c", "int e;\n")  # built into the ROM before it was committed
        self.build(60)
        self.commit_later(120)
        (self.main / "app/extra.c").unlink()
        self.commit_later(180)
        self.assert_refused("still holds app/extra.c")

    def test_commits_after_the_build_that_take_nothing_away(self) -> None:
        self.build(60)
        write(self.main / "docs/a.md", "a\n")
        self.commit_later(120)
        write(self.main / "docs/b.md", "b\n")
        self.commit_later(180)
        self.assertEqual(self.make_worktree().returncode, 0)

    def test_deletion_committed_before_the_build(self) -> None:
        write(self.main / "app/other.c", "int o;\n")
        commit_all(self.main)
        self.source.unlink()
        commit_all(self.main)
        self.build(60)
        self.assertEqual(self.make_worktree().returncode, 0)

    def test_deletion_outside_app(self) -> None:
        write(self.main / "docs/a.md", "a\n")
        commit_all(self.main)
        self.build(60)
        (self.main / "docs/a.md").unlink()
        self.commit_later(120)
        self.assertEqual(self.make_worktree().returncode, 0)

    def test_build_older_than_the_log(self) -> None:
        self.build(60)
        git(self.main, "reflog", "expire", "--expire=all", "--all")
        self.assert_refused("nothing says which commit")


class DocumentCommands(Folder):
    """docs_check.py on a made-up repository with one script, two Makefiles and one document."""

    def check(self, document: str) -> tuple[int, str]:
        copy("tests/docs_check.py", self.root)
        write(self.root / "tests/run.py", 'parser = argparse.ArgumentParser()\nparser.add_argument("--types")\n')
        write(self.root / "tests/plain.sh", "echo \"$1\"\n")
        write(self.root / "Makefile", "all: FORCE\n%: FORCE\n")
        write(self.root / "app/Makefile", "include tools.mk\nrom check: deps\n")
        write(self.root / "app/tools.mk", "tools:\n")
        write(self.root / "README.md", document)
        git(self.root, "init", "-q")
        done = subprocess.run([sys.executable, "tests/docs_check.py"], cwd=self.root, env=GIT_ENV,
                              capture_output=True, text=True)
        self.assertEqual(done.stderr, "")
        return done.returncode, done.stdout

    def test_commands_that_can_run(self) -> None:
        code, said = self.check(
            "Run `python3 tests/run.py --types FIRE OUT --TYPE`, then `git status --porcelain`.\n"
            "`uv run --with pillow tests/run.py` or `uv sync --script tests/run.py`, to make it quick.\n"
            '`make -j 4 check TESTS="a b"`, `make -C app tools`, `make TARGET=cli`, `make TARGET`, `make -j$(nproc)`.\n'
            "```\nmake rom    # a comment about --nothing\n```\n")
        self.assertEqual(code, 0, said)

    def test_comments_in_a_fenced_block(self) -> None:
        code, said = self.check("```sh\n# make sure the ROM is built\npython3 tests/run.py  # not --gone\n"
                                "make rom  # to make it quick\n```\n```c\n// make sure\n```\n")
        self.assertEqual(code, 0, said)

    def test_options_that_are_not_the_scripts(self) -> None:
        code, said = self.check(
            "`python3 tests/run.py --help`\n"
            "`python3 tests/run.py | grep --color x`, `python3 tests/run.py && uvx ruff --fix`\n"
            "`python3 tests/run.py || tail --lines 1`, `python3 tests/run.py; ls --all`\n"
            "Run `python3 tests/run.py`, then `uvx ruff --fix`.\n"
            "```sh\npython3 tests/run.py | grep --color x; ls --all\n```\n")
        self.assertEqual(code, 0, said)

    def test_options_that_still_count(self) -> None:
        code, said = self.check("`sh tests/plain.sh --help`\n`python3 tests/run.py --types A|B --gone`\n"
                                "`python3 tests/run.py` (add `[--lost]`)\n")
        self.assertEqual(code, 1, said)
        self.assertIn("README.md:1: tests/plain.sh has no option --help\n", said)
        self.assertIn("README.md:2: tests/run.py has no option --gone\n", said)
        self.assertIn("README.md:3: tests/run.py has no option --lost\n", said)

    def test_stale_option(self) -> None:
        code, said = self.check("Title\n\n`uv run tests/run.py --types FIRE --gone 1`\n")
        self.assertEqual(code, 1, said)
        self.assertIn("README.md:3: tests/run.py has no option --gone\n", said)
        self.assertNotIn("--types", said)

    def test_option_on_the_next_line_of_the_command(self) -> None:
        code, said = self.check("- `python3 tests/run.py\n  --type FIRE`, or with\n  `sh tests/run.py` and `--gone`\n")
        self.assertEqual(code, 1, said)
        self.assertIn("README.md:2: tests/run.py has no option --type\n", said)  # a part of --types is not it
        self.assertIn("README.md:3: tests/run.py has no option --gone\n", said)

    def test_missing_target(self) -> None:
        code, said = self.check("`make rom`, then `make -j4 shine`.\n\n```sh\nmake rom && make polish\n```\n")
        self.assertEqual(code, 1, said)
        self.assertIn("README.md:1: no make target shine\n", said)
        self.assertIn("README.md:4: no make target polish\n", said)
        self.assertIn(" 2 stale commands", said)


class Evidence(Folder):
    """evidence_check.py on a made-up repository whose first commit stands in for the audit's."""
    TICKET = "agents/tickets/archive/BUG-001-a.md"
    REPORTS = ["agents/results/agent_reports.md", "agents/results/gym_attempts.csv", "agents/results/gym_attempts.md",
               "agents/results/playthrough_runs.csv"]  # what playthrough.py's report() writes and keep.sh commits

    def setUp(self) -> None:
        super().setUp()
        self.repo = self.root / "repo"
        self.script = copy("tests/evidence_check.py", self.repo)
        for name in ("agents/saved_runs/run/game.sav", "agents/results/sim.csv", "agents/sim/sim.py", *self.REPORTS):
            write(self.repo / name, "kept\n")
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n")
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\nit broke\n\n## Log\n- fixed\n")
        git(self.repo, "init", "-q")
        self.base = commit_all(self.repo)
        real = re.search(r'^BASE = "([0-9a-f]{40})"', self.script.read_text(), re.M)[1]
        self.real_script = self.script.read_text()
        # the made-up repository has its own first commit, and none of the real later records
        write(self.script, re.sub(r"(?s)^PINNED = \{.*?^\}", "PINNED = {\n}", self.real_script.replace(real, self.base), flags=re.M))

    def check(self, folder: Path = None) -> tuple[int, str]:
        done = subprocess.run([sys.executable, "tests/evidence_check.py"], cwd=folder or self.repo, env=GIT_ENV,
                              capture_output=True, text=True)
        self.assertEqual(done.stderr, "")
        return done.returncode, done.stdout

    def found(self, *lines: str, where: str = "in the working tree") -> None:
        code, said = self.check()
        self.assertEqual(code, 1, said)
        self.assertEqual(said.splitlines()[:-1], [f"{line} ({where})" for line in lines])

    def test_nothing_changed(self) -> None:
        write(self.repo / "agents/results/new.csv", "new\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)
        self.assertIn("8 stored files and 1 closed tickets", said)

    def test_changed_and_deleted_files(self) -> None:
        write(self.repo / "agents/sim/sim.py", "kept\r\n")  # the simulator hashes the bytes
        (self.repo / "agents/saved_runs/run/game.sav").unlink()
        self.found("missing: agents/saved_runs/run/game.sav", "changed: agents/sim/sim.py")

    def test_change_that_is_committed(self) -> None:
        write(self.repo / "agents/results/sim.csv", "other\n")
        commit_all(self.repo)
        self.found("changed: agents/results/sim.csv", where="in the working tree and in the last commit")

    def test_change_that_is_committed_and_put_back_on_disk(self) -> None:
        record, run = "agents/results/a-record.md", "agents/saved_runs/run"
        write(self.repo / record, "as written\n")
        blob = git(self.repo, "hash-object", record).strip()
        write(self.script, self.script.read_text().replace("PINNED = {", f'PINNED = {{"{record}": "{blob}",'))
        commit_all(self.repo)
        self.assertEqual(self.check()[0], 0)
        write(self.repo / "agents/results/sim.csv", "other\n")
        write(self.repo / "agents/results/rounds.md", "| one |\n")
        write(self.repo / record, "rewritten\n")
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\n")
        (self.repo / "agents/sim/sim.py").chmod(0o755)
        shutil.move(self.repo / run, self.root / "moved")
        (self.repo / run).symlink_to(self.root / "moved")
        commit_all(self.repo)
        (self.repo / run).unlink()  # the disk is put back as it was, the commit stays
        shutil.move(self.root / "moved", self.repo / run)
        write(self.repo / "agents/results/sim.csv", "kept\n")
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n")
        write(self.repo / record, "as written\n")
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\nit broke\n\n## Log\n- fixed\n")
        (self.repo / "agents/sim/sim.py").chmod(0o644)
        self.found("lines taken out or altered: agents/results/rounds.md", "changed: agents/results/sim.csv",
                   f"a link where a file was: {run}", "mode changed (100644 to 100755): agents/sim/sim.py",
                   f"changed (a record kept as it is): {record}", f"text taken out or altered: {self.TICKET}",
                   where="in the last commit")

    def test_link_in_place_of_a_file(self) -> None:
        shutil.move(self.repo / "agents/sim/sim.py", self.root / "sim.py")  # an identical copy, outside
        (self.repo / "agents/sim/sim.py").symlink_to(self.root / "sim.py")
        self.found("a link where a file was: agents/sim/sim.py")

    def test_link_in_place_of_a_folder(self) -> None:
        shutil.move(self.repo / "agents/saved_runs", self.root / "moved")
        (self.repo / "agents/saved_runs").symlink_to(self.root / "moved")
        self.found("a link where a file was: agents/saved_runs")

    def test_changed_mode(self) -> None:
        (self.repo / "agents/sim/sim.py").chmod(0o755)
        self.found("mode changed (100644 to 100755): agents/sim/sim.py")
        git(self.repo, "config", "core.filemode", "false")  # a disk that keeps no modes
        self.assertEqual(self.check()[0], 0)

    def test_line_endings_in_a_file_that_may_grow(self) -> None:
        write(self.repo / "agents/results/rounds.md", "| one |\r\n| two |\r\n| three |\r\n")
        self.found("lines taken out or altered: agents/results/rounds.md")

    def test_last_newline_cut_in_a_file_that_may_grow(self) -> None:
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |")
        self.found("lines taken out or altered: agents/results/rounds.md")

    def test_allowed_to_grow(self) -> None:
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n| three |\n")
        self.assertEqual(self.check()[0], 0)
        commit_all(self.repo)
        self.assertEqual(self.check()[0], 0)
        write(self.repo / "agents/results/rounds.md", "| one |\n| 2 |\n| three |\n")
        self.found("lines taken out or altered: agents/results/rounds.md")

    def test_tables_written_again_from_one_machines_games(self) -> None:
        for name in self.REPORTS:  # as playthrough.py --report does: the other rounds' rows are gone
            write(self.repo / name, "the new round\n")
        self.found("changed: agents/results/agent_reports.md", "lines taken out or altered: agents/results/gym_attempts.csv",
                   "changed: agents/results/gym_attempts.md", "lines taken out or altered: agents/results/playthrough_runs.csv")

    def test_rows_added_to_the_tables_of_games(self) -> None:
        for name in self.REPORTS:
            if name.endswith(".csv"):
                write(self.repo / name, "kept\nthe new round\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)
        commit_all(self.repo)
        code, said = self.check()
        self.assertEqual(code, 0, said)

    def test_a_later_record_kept_as_it_is(self) -> None:
        record = "agents/results/a-record.md"
        write(self.repo / record, "as written\n")
        blob = git(self.repo, "hash-object", record).strip()
        write(self.script, self.script.read_text().replace("PINNED = {", f'PINNED = {{"{record}": "{blob}",'))
        self.found(f"missing: {record}", where="in the last commit")  # a new one is committed with its line
        commit_all(self.repo)
        code, said = self.check()
        self.assertEqual(code, 0, said)
        write(self.repo / record, "as written\nand a line more\n")
        self.found(f"changed (a record kept as it is): {record}")
        (self.repo / record).unlink()
        self.found(f"missing: {record}")

    def test_allowed_to_differ(self) -> None:
        write(self.script, self.script.read_text().replace(
            "ALLOWED = {", 'ALLOWED = {"agents/sim/sim.py": ("differs", "Dec 29", "a test"),'))
        write(self.repo / "agents/sim/sim.py", "other\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)

    def test_ticket_with_lines_added(self) -> None:
        (self.repo / self.TICKET).unlink()  # reopened: it moves out of archive/
        write(self.repo / self.TICKET.replace("archive/", ""),
              "---\nstatus: open\n---\n## What\nit broke\nagain\n\n## Log\n- fixed\n- reopened\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)

    def test_reopened_ticket_in_the_open_folder(self) -> None:
        (self.repo / self.TICKET).unlink()  # since the migration of Dec 29 a reopened ticket is in open/
        reopened = self.repo / self.TICKET.replace("archive/", "open/")
        write(reopened, "---\nstatus: discovered\n---\n## What\nit broke\n\n## Decided\nreopened\n\n## Log\n- fixed\n- reopened\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)
        write(reopened, "---\nstatus: discovered\n---\n## What\nit broke\n\n## Log\n- reopened\n")
        self.found(f"text taken out or altered: {self.TICKET}")

    def test_shortened_ticket(self) -> None:
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\nit broke\n\n## Log\n")
        self.found(f"text taken out or altered: {self.TICKET}")

    def test_deleted_ticket(self) -> None:
        (self.repo / self.TICKET).unlink()
        self.found(f"missing: {self.TICKET}")

    def test_shallow_clone(self) -> None:
        write(self.repo / "later", "later\n")
        write(self.script, self.script.read_text())
        commit_all(self.repo)
        clone = self.root / "clone"
        git(self.root, "clone", "-q", "--depth", "1", self.repo.as_uri(), str(clone))
        code, said = self.check(clone)
        self.assertEqual(code, 3, said)
        self.assertIn("not run", said)


if __name__ == "__main__":
    unittest.main()
