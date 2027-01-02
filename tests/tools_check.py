#!/usr/bin/env python3
"""Checks of the tools that need no build and no emulator: python3 tests/tools_check.py

The exit codes a script can trust (check_sets.py, fleet.sh check, screens.py, lag_survey.py), the names fleet.sh takes,
that a start of the emulator that fails leaves none running, that no saved game of the players' is written over and what
their keeper commits and pushes, that the players' scripts and screens.py stop when not told
what to read, how the story check reads `--bosses`, clip.py's words and its joining, worktree.sh's look at the build, which lines base_lines.py calls
Emerald's, what docs_check.py says of a document's commands, what evidence_check.py says of changed evidence, that
gfx_check.py names a generated screen that its script does not draw, and that no tracked Python file imports the
simulator's file, which runs when it is imported. What would need the ROM or an emulator is stood in for."""
import argparse
import ast
import collections
import contextlib
import csv
import datetime
import errno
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
import stat
import struct
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import types
import unittest
import warnings
import zlib
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "agents/orchestrator"))
import conf  # noqa: E402
import job_auth  # noqa: E402  (a made-up list's digest is the one the tool writes)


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
    def run_on(self, *mon: str, built: bool = True) -> subprocess.CompletedProcess:
        """check_sets.py on a made-up party file and made-up learnsets (it reads them from the folder it runs in).
        `built=False`: without the table the build writes."""
        data = self.root / "app/src/data"
        write(data / "pokemon/all_learnables.json", '{"ZIGZAGOON": ["MOVE_TACKLE"]}')
        if built:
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

    def test_without_a_build_it_is_not_run(self) -> None:
        done = self.run_on("Zigzagoon @ Oran Berry", "- Tackle", "- Surf", built=False)  # a set with a fault: not looked at
        self.assertEqual((done.returncode, done.stderr), (3, ""), done.stdout)
        self.assertEqual(done.stdout, "not run: app/src/data/pokemon/teachable_learnsets.h is missing; the build writes it (make -j4)\n")

    def test_the_routing_table_says_it_needs_the_build(self) -> None:
        self.assertIs(conf.load(REPO / "agents/config/test-routing.yaml")["checks"]["sets"].get("needs_build"), True)

    @unittest.skipUnless((REPO / "app/src/data/pokemon/teachable_learnsets.h").exists(), "the build writes a table it reads")
    def test_the_game_itself(self) -> None:
        done = subprocess.run([sys.executable, "agents/sim/check_sets.py"], cwd=REPO, capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stdout), (0, ""), done.stderr)


class Fleet(Folder):
    NAMES = ("TYPES", "TAG", "MODEL", "EFFORT", "LEVELS", "STARTERS", "J", "STOP_AT", "GAME_KTOKENS", "HOLD_FIVE", "HOLD_WEEK",
             "TRAVEL", "INTERVIEW", "BOSSES")  # the settings a fleet line may set, as `fleet.sh` lists them
    SETTINGS = {"TYPES": "FIRE WATER", "TAG": "r6", "MODEL": "haiku", "EFFORT": "high", "LEVELS": "average",
                "STARTERS": "0 1 2", "J": "3", "STOP_AT": "4070908800", "GAME_KTOKENS": "9000", "HOLD_FIVE": "0.85",
                "HOLD_WEEK": "0.80", "TRAVEL": "mixed", "INTERVIEW": "1"}

    BASICS = ("sh", "dirname", "tr", "mkdir", "env", "cat", "tail", "wc", "ps", "grep", "mv", "git", "python3")

    def setUp(self) -> None:
        """A copy of `fleet.sh` with a stand-in for all it starts, each of which adds a line to `started`. `uv` ends as
        told, keeps the environment of a check in `given` and writes the simulator's rows; `batch.sh` keeps the
        environment of a play line in `given` and names `fleet.sh` itself as its launcher, which is running. Under the
        real `batch.sh`, `setsid` is the launcher: it notes its process id in `launchers` and runs as long as this folder
        is there (`LAUNCHER=dies`: it ends at once). The PATH is `bin` alone: the stand-ins and the system's BASICS."""
        super().setUp()
        self.script = copy("agents/players/fleet.sh", self.root)
        copy("agents/orchestrator/job_auth.py", self.root)
        copy("agents/orchestrator/conf.py", self.root)
        self.started = started = self.root / "started"
        write(self.root / "agents/players/batch.sh",
              f'[ -z "$BATCH_ENDS" ] || exit $BATCH_ENDS\necho batch >> "{started}"\nenv > given\n'
              'echo "the games" >> agents/results/batch.log\necho $PPID > "agents/results/batch-${TAG:-high}.pid"\n')
        stand_ins = {
            "uv": f'echo uv >> "{started}"\necho "output of $2"\nenv > given\n'
                  'case "$2" in *story_check.py) exit $STORY_ENDS ;; esac\n'
                  'while [ $# -gt 0 ]; do [ "$1" = --out ] && echo row > "$2"; shift; done\n'
                  "exit $SIM_ENDS\n",
            "claude": f'echo "claude $*" >> "{started}"\n',  # nothing here calls it: a line of it fails a test
            "setsid": f'echo "$*" >> "{started}"\ncase "$*" in *playthrough.py*) ;; *) exit 0 ;; esac\n'
                      'echo "$$ $*" >> launchers\n[ "$LAUNCHER" != dies ] || exit 0\nn=0\n'
                      f'while [ -d "{self.root}" ] && [ $n -lt 1000 ]; do /bin/sleep 0.02; n=$((n + 1)); done\n',
            "pgrep": 'case "$*" in *playthrough.py*) [ "$RUNNING" != 1 ] || exit 0 ;; esac\nexit 1\n',  # else nothing runs yet
            # no wait, but the last one lets the stand-ins for what runs beside the script write their lines
            "sleep": '[ "$1" = 60 ] || exit 0\nn=0\n'
                     f'until grep -q keep.sh "{started}" && {{ [ "$INTERVIEW" != 1 ] || grep -q interview.py "{started}"; }}\n'
                     'do [ $n -lt 500 ] || exit 0; /bin/sleep 0.01; n=$((n + 1)); done\n'
                     # a launcher that is to die has ended before the script looks for it
                     'while [ "$LAUNCHER" = dies ] && ps -o stat= -p "$(cat agents/results/batch-r6.pid)" | grep -q "^[^Z]"\n'
                     'do [ $n -lt 500 ] || exit 0; /bin/sleep 0.01; n=$((n + 1)); done\n',
        }
        for name, text in stand_ins.items():
            write(self.root / "bin" / name, "#!/bin/sh\n" + text)
            (self.root / "bin" / name).chmod(0o755)
        for name in self.BASICS:
            (self.root / "bin" / name).symlink_to(shutil.which(name))

    def fleet(self, *words: str, story: int = 0, sim: int = 0, script: Path | None = None,
              **environment: str) -> subprocess.CompletedProcess:
        env = {name: value for name, value in os.environ.items() if name not in (*self.NAMES, "END_BADGE")}
        env.update(GIT_ENV, PATH=str(self.root / "bin"), STORY_ENDS=str(story), SIM_ENDS=str(sim))
        env.update(environment)
        return subprocess.run(["sh", script or self.script, *words], capture_output=True, text=True, env=env, timeout=60)

    SPENDING = ('spending:\n  approved: true\n  approved_on: "2026-12-01"\n  owner_words: "yes, up to the first mark"\n'
                '  allowance_checked: "read from the account page"\n  marks: [5000000]\n'
                '  covers:\n    kinds: [targeted-play, fleet-share]\n    machines: 1\n    until: "2099-01-01T00:00:00Z"\n')

    def authorize(self, spending: str | None = SPENDING, **changes) -> dict:
        """This folder as a checkout with a built ROM, and a GitHub stand-in whose `dev` records the spending approval
        and authorizes the job "r6-fire": for six games, of this commit and this ROM, until tomorrow. `changes` replace
        the job's own fields; `spending` is what `dev` has as agents/config/resources.yaml (None: no such file)."""
        if spending is not None:
            write(self.root / "agents/config/resources.yaml", spending)
        write(self.root / ".gitignore", "*.gba\n/given\n/started\n/launchers\n/bin/\n/origin.git/\n/agents/results/\n")
        write(self.root / "app/main.c", "int x;\n")
        write(self.root / "app/pokeemerald.gba", "the ROM")
        git(self.root, "init", "-q", "-b", "claude/r6-fire")
        commit = commit_all(self.root)
        day = lambda days: (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=days)).strftime("%Y-%m-%d")  # noqa: E731
        job = {"id": "r6-fire", "kind": "play", "state": "authorized", "owner_yes": {"date": day(0), "words": "yes, six games"},
               "expires": day(1), "branch": "claude/r6-fire", "commit": commit, "rom_sha1": hashlib.sha1(b"the ROM").hexdigest(), "games": 6,
               "settings": dict(self.SETTINGS)}
        job.update(changes)
        if isinstance(job["owner_yes"], dict):  # as `scheduler.py authorize` writes it, by the same function
            job["owner_yes"] = {**job["owner_yes"], "digest": job_auth.digest_of(job)}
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
        """The play line's own check is the gate: without one authorized job in its words it starts nothing, whatever else is said."""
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
        self.assertEqual({name: given.get(name) for name in self.NAMES}, {**self.SETTINGS, "BOSSES": None})
        self.assertEqual(sorted(self.started.read_text().splitlines()),
                         ["batch", "nohup sh agents/players/keep.sh", "nohup uv run agents/players/interview.py"])

    def test_play_hands_the_launcher_the_jobs_rom(self) -> None:
        """The ROM the launcher holds the games to is the one built here, which the job names: a JOB_ROM of the caller's
        never counts, and where the ROM cannot be read, nothing starts."""
        job = self.authorize()
        python = self.root / "bin/python3"
        real = shutil.which("python3")
        python.unlink()
        write(python, f'#!/bin/sh\n[ "$2" != -c ] || exit 1\nexec "{real}" "$@"\n')  # job_auth.py runs, the look at the ROM fails
        python.chmod(0o755)
        self.assert_no_players(self.fleet("play", "JOB=r6-fire", JOB_ROM=job["rom_sha1"]), 3, "no players: the built ROM cannot be read")
        python.unlink()
        python.symlink_to(real)
        done = self.fleet("play", "JOB=r6-fire", JOB_ROM="0" * 40)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        given = (self.root / "given").read_text().splitlines()
        self.assertEqual([line for line in given if line.startswith("JOB_ROM=")], [f"JOB_ROM={job['rom_sha1']}"])

    def test_play_ends_with_the_batchs_failure(self) -> None:
        self.authorize()
        done = self.fleet("play", "JOB=r6-fire", BATCH_ENDS="7")
        self.assertEqual(done.returncode, 7, done.stdout + done.stderr)
        self.assertFalse(self.started.exists())  # no interviewer and no keeper beside a batch that failed

    def test_play_with_a_batch_that_refuses(self) -> None:
        """With the real `batch.sh`: a launcher with the job's tag runs already, so the job fails and nothing is started."""
        copy("agents/players/batch.sh", self.root)
        self.authorize()
        done = self.fleet("play", "JOB=r6-fire", RUNNING="1")
        self.assertEqual((done.returncode, done.stdout), (1, "already running with tag r6\n"), done.stderr)
        self.assertFalse(self.started.exists())

    def test_play_with_a_launcher_that_dies_at_once(self) -> None:
        """With the real `batch.sh`: after the wait a launcher that has ended, or is left as a zombie, fails the job."""
        copy("agents/players/batch.sh", self.root)
        self.authorize()
        gone = "no games: the launcher of tag r6 is not running after the wait"
        for case, launcher, code in (("runs", "", 0), ("has ended", "dies", 4), ("is a zombie", "", 4)):
            with self.subTest(launcher=case):
                if case == "is a zombie":
                    (self.root / "bin/ps").unlink()
                    write(self.root / "bin/ps", "#!/bin/sh\necho Z\n")
                    (self.root / "bin/ps").chmod(0o755)
                done = self.fleet("play", "JOB=r6-fire", LAUNCHER=launcher)
                self.assertEqual(done.returncode, code, done.stdout + done.stderr)
                self.assertEqual(gone in done.stdout, bool(code), done.stdout)

    def test_each_tag_has_a_launcher_file_of_its_own(self) -> None:
        """`batch.sh` run by hand: `batch-TAG.pid`, `batch-high.pid` without a TAG, and each stops its own launcher only."""
        batch = copy("agents/players/batch.sh", self.root)
        results, noted = self.root / "agents/results", self.root / "launchers"
        results.mkdir(parents=True)
        for tag in ({"TAG": "r6a"}, {"TAG": "r6b"}, {}):
            done = self.fleet(script=batch, MODEL="haiku", STARTERS="0", **tag)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        for _ in range(500):  # the launchers' stand-ins run beside the script
            if noted.exists() and len(noted.read_text().splitlines()) == 3:
                break
            time.sleep(0.01)
        launchers = {line.split()[-1]: int(line.split()[0]) for line in noted.read_text().splitlines()}  # tag: process id
        self.assertEqual({path.name: int(path.read_text()) for path in results.glob("*.pid")},
                         {f"batch-{tag}.pid": launchers[tag] for tag in ("r6a", "r6b", "high")})
        running = lambda pid: subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True,  # noqa: E731
                                             text=True).stdout.strip()[:1] not in ("", "Z")
        os.kill(int((results / "batch-r6a.pid").read_text()), signal.SIGTERM)
        for _ in range(500):
            if not running(launchers["r6a"]):
                break
            time.sleep(0.01)
        self.assertEqual([running(launchers[tag]) for tag in ("r6a", "r6b", "high")], [False, True, True])

    def test_play_takes_no_draw_from_the_environment(self) -> None:
        """With the real `batch.sh`: a DRAW that a machine has lying around neither draws the job's games nor refuses them."""
        copy("agents/players/batch.sh", self.root)  # before authorize(): it is part of the job's commit
        self.authorize()
        write(self.root / "agents/results/a.json", "{}")
        launcher = "nohup uv run agents/players/playthrough.py "
        for draw in ("agents/results/a.json", "no-such.json"):
            with self.subTest(draw=draw):
                self.started.unlink(missing_ok=True)
                done = self.fleet("play", "JOB=r6-fire", DRAW=draw)
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                for _ in range(200):  # the launcher's stand-in runs beside the script
                    lines = [line for line in self.started.read_text().splitlines() if line.startswith(launcher)]
                    if lines:
                        break
                    time.sleep(0.01)
                self.assertEqual(lines, [launcher + "FIRE WATER --levels average --starters 0 1 2 -j 3 --game-ktokens 9000 --model haiku --effort high --tag r6"])

    LAUNCHED = "nohup uv run agents/players/playthrough.py "

    def launched(self, count: int = 1) -> list[str]:
        """The launcher's command lines in `started`, once there are `count` of them: its stand-in runs beside the script."""
        lines = []
        for _ in range(500):
            said = self.started.read_text().splitlines() if self.started.exists() else []
            lines = [line for line in said if line.startswith(self.LAUNCHED)]
            if len(lines) >= count:
                break
            time.sleep(0.01)
        return lines

    def test_a_job_may_end_its_games_at_a_badge(self) -> None:
        """With the real `batch.sh`: the job's END_BADGE is the launcher's `--until`, a job without it starts the line it
        always did, and an END_BADGE of the environment reaches neither."""
        copy("agents/players/batch.sh", self.root)
        for named, environment in ((None, {}), (None, {"END_BADGE": "1"}), (None, {"END_BADGE": "x"}), ("1", {}),
                                   ("5", {"END_BADGE": "1"}), ("8", {"END_BADGE": ""})):
            with self.subTest(named=named, environment=environment):
                for left in ("origin.git", ".git", "agents/results"):
                    shutil.rmtree(self.root / left, ignore_errors=True)
                self.started.unlink(missing_ok=True)
                self.authorize(settings={**self.SETTINGS, **({"END_BADGE": named} if named else {})})
                done = self.fleet("play", "JOB=r6-fire", **environment)
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                until = f"--until {named} " if named else ""
                self.assertEqual(self.launched(), [self.LAUNCHED + "FIRE WATER --levels average --starters 0 1 2 -j 3 --game-ktokens 9000 "
                                                   f"{until}--model haiku --effort high --tag r6"])

    def test_a_badge_no_job_can_name(self) -> None:
        not_one = "its END_BADGE is not a value END_BADGE can have"
        for settings, why in (*(({"END_BADGE": value}, not_one) for value in
                                ("", "0", "9", "10", "03", "-1", "a", "3 4", "3 --model x", "3\n", "3" * 40, 3, True, None)),
                              ({"end_badge": "3"}, "a setting this check does not know: 'end_badge'"),
                              ({"UNTIL": "3"}, "a setting this check does not know: 'UNTIL'")):
            with self.subTest(settings=settings):
                for left in ("origin.git", ".git"):
                    shutil.rmtree(self.root / left, ignore_errors=True)
                self.authorize(settings={**self.SETTINGS, **settings})
                self.assert_no_players(self.fleet("play", "JOB=r6-fire", END_BADGE="3"), 3, why)

    def test_one_launcher_a_tag_when_the_job_names_a_badge(self) -> None:
        """With the real `batch.sh` and a `pgrep` that matches its pattern against the running launchers' command lines."""
        copy("agents/players/batch.sh", self.root)
        write(self.root / "bin/pgrep", f'#!/bin/sh\ncase "$2" in *playthrough.py*) grep -Eq -- "$2" "{self.root}/launchers" 2>/dev/null ;; *) exit 1 ;; esac\n')
        self.authorize(settings={**self.SETTINGS, "END_BADGE": "3"})
        done = self.fleet("play", "JOB=r6-fire")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        for _ in range(500):  # the launcher's stand-in writes down its line beside the script
            if (self.root / "launchers").exists() and (self.root / "launchers").read_text().endswith("\n"):
                break
            time.sleep(0.01)
        done = self.fleet("play", "JOB=r6-fire")
        self.assertEqual((done.returncode, done.stdout), (1, "already running with tag r6\n"), done.stderr)
        self.assertEqual(len(self.launched()), 1)

    def test_check_takes_no_end_badge(self) -> None:
        """The check line plays no game."""
        done = self.fleet("check", "TYPES=FIRE", "END_BADGE=3")
        self.assert_no_players(done, 2, f"unknown name in END_BADGE=3. It takes: {' '.join(self.NAMES)}")

    def test_a_start_by_hand_with_an_end_badge(self) -> None:
        """`batch.sh` alone: the same values as a job's, any other refused with one line before anything starts."""
        batch = copy("agents/players/batch.sh", self.root)
        results = self.root / "agents/results"
        results.mkdir(parents=True)
        for value in ("", "0", "9", "10", "03", "-1", "a", "*", "3 4", "3 --model x", "3" * 40):
            with self.subTest(END_BADGE=value):
                done = self.fleet(script=batch, MODEL="haiku", STARTERS="0", END_BADGE=value)
                self.assertEqual((done.returncode, done.stdout), (2, f"not a number of Badges from 1 to 8 in END_BADGE: {value}\n"), done.stderr)
                self.assertFalse(self.started.exists())
                self.assertEqual(list(results.iterdir()), [])  # no log, no process id
        done = self.fleet(script=batch, MODEL="haiku", STARTERS="0", END_BADGE="3")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.launched(), [self.LAUNCHED + "ALL --levels average --starters 0 -j 4 --until 3 --model haiku --effort high --tag high"])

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

    def test_a_job_says_where_its_games_end_and_what_one_may_use(self) -> None:
        """STOP_AT and GAME_KTOKENS: named by the job, or no players. The environment's do not stand in for them."""
        without = lambda *names: {name: value for name, value in self.SETTINGS.items() if name not in names}  # noqa: E731
        open_, not_one = "it leaves open what decides the cost of its games: ", "is not a value"
        for settings, why in ((without("STOP_AT"), open_ + "STOP_AT"), (without("GAME_KTOKENS"), open_ + "GAME_KTOKENS"),
                              (without("STOP_AT", "GAME_KTOKENS"), open_ + "STOP_AT GAME_KTOKENS"),
                              *(({**self.SETTINGS, "GAME_KTOKENS": value}, f"its GAME_KTOKENS {not_one}")
                                for value in ("0", "", "-5", "many", "09", "1.5", "1e3", "20001", "99999", "100000", "5 --budget", "5\n", 9000)),
                              *(({**self.SETTINGS, "STOP_AT": value}, f"its STOP_AT {not_one}")
                                for value in ("", "00", "77", "-1", "never", "4070908800000", 0)),
                              ({**self.SETTINGS, "STOP_AT": "0", "GAME_KTOKENS": "1"}, None), ({**self.SETTINGS, "GAME_KTOKENS": "20000"}, None)):
            with self.subTest(settings=settings):
                for left in ("origin.git", ".git"):
                    shutil.rmtree(self.root / left, ignore_errors=True)
                self.authorize(settings=settings)
                done = self.fleet("play", "JOB=r6-fire", STOP_AT="0", GAME_KTOKENS="9000")
                if why:
                    self.assert_no_players(done, 3, why)
                    continue
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                given = (self.root / "given").read_text().splitlines()
                for name in ("STOP_AT", "GAME_KTOKENS"):
                    self.assertIn(f"{name}={settings[name]}", given)
                self.started.unlink()
                shutil.rmtree(self.root / "agents/results")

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

    def test_play_of_a_paid_round(self) -> None:
        """A job that names a round is covered by `dev`'s entry for that round and by nothing else; one that names none
        is covered only by `covers`, which cannot name the players' kinds beside `no end day`."""
        # without the paid rounds it may hold: this test puts in its own
        real = re.sub(r"(?ms)^  rounds:\n.*?(?=^machine:\n)", "", (REPO / "agents/config/resources.yaml").read_text())
        entry = ('  rounds:\n    - round: r6\n      kinds: [targeted-play, fleet-share]\n      machines: 2\n'
                 '      until: "2099-01-01T00:00:00Z"\n      approved_on: "2026-12-01"\n      owner_words: "yes, this round"\n')
        self.assertEqual(real.count("\nmachine:\n"), 1)
        ok = real.replace('  approved_on: "2026-12-30"\n', '  approved_on: "2026-12-01"\n').replace("\nmachine:\n", f"\n{entry}machine:\n")
        none = "no entry covers targeted-play jobs of the round "
        for spending, round_id, why in ((ok, "r6", None), (ok, None, "this one names no round"), (ok, "r7", none + "r7"), (ok, ["r6"], none), (ok, "", none), (real, "r6", none + "r6"),
                                        (ok.replace("2099-01-01T00:00:00Z", "2026-12-02T00:00:00Z"), "r6", "covers the round r6 until 2026-12-02T00:00:00Z"),
                                        (ok.replace("[targeted-play, fleet-share]", "[targeted-play]"), "r6", "no entry covers fleet-share jobs of the round r6"),
                                        (ok.replace("[targeted-play, fleet-share]", "[fleet-share]"), "r6", none + "r6"),
                                        (ok.replace("      machines: 2\n", "      machines: 19\n"), "r6", "no number of machines at once"),
                                        (ok.replace("    kinds: [script-check,", "    kinds: [fleet-share,"), None, "covers fleet-share, which is not a script-only check"),
                                        (ok.replace("job_kinds:", "other_kinds:"), "r6", "job_kinds does not have"),
                                        (self.SPENDING, None, None), (self.SPENDING, "r6", none + "r6")):
            with self.subTest(why=why, round=round_id):
                for left in ("origin.git", ".git", "agents/orchestrator/authorized_jobs.json", "agents/config/resources.yaml"):
                    path = self.root / left
                    shutil.rmtree(path) if path.is_dir() else path.unlink(missing_ok=True)
                self.authorize(spending=spending, **({} if round_id is None else {"round": round_id}))
                listed = subprocess.run([sys.executable, str(self.root / "agents/orchestrator/job_auth.py"), "list"], capture_output=True, text=True, env={**os.environ, **GIT_ENV})
                done = self.fleet("play", "JOB=r6-fire")
                if why:
                    self.assert_no_players(done, 3, why)
                    self.assertRegex(listed.stdout, rf"(?m)^r6-fire: no: .*{re.escape(why)}")
                    continue
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertIn("r6-fire: could start here\n", listed.stdout)
                self.started.unlink()
                shutil.rmtree(self.root / "agents/results")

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

    def publish(self, path: str, jobs: list) -> None:
        """A list of jobs committed here and pushed to the stand-in's `dev`."""
        write(self.root / path, json.dumps({"jobs": jobs}))
        commit_all(self.root)
        git(self.root, "push", "-q", "origin", "HEAD:refs/heads/dev")

    def listed(self) -> str:
        return subprocess.run([sys.executable, str(self.root / "agents/orchestrator/job_auth.py"), "list"], capture_output=True, text=True,
                              env={**os.environ, **GIT_ENV}).stdout

    def test_play_an_entry_as_authorize_writes_it_and_as_changed_afterwards(self) -> None:
        """`scheduler.py authorize` itself writes the entry, which runs the stand-in; changed after that, it does not."""
        self.authorize()
        for name in ("scheduler.py", "locks.py"):
            copy(f"agents/orchestrator/{name}", self.root)
        path = "agents/orchestrator/authorized_jobs.json"
        write(self.root / path, '{"jobs": []}')
        day = lambda days: (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=days)).strftime("%Y-%m-%d")  # noqa: E731
        made = subprocess.run([sys.executable, str(self.root / "agents/orchestrator/scheduler.py"), "authorize", "r6-fire", "--branch", "claude/r6-fire",
                               "--date", day(0), "--words", "yes, six games", "--expires", day(1), "END_BADGE=3",
                               *(f"{name}={value}" for name, value in self.SETTINGS.items())], capture_output=True, text=True, env={**os.environ, **GIT_ENV})
        self.assertEqual(made.returncode, 0, made.stderr)
        (entry,) = json.loads((self.root / path).read_text())["jobs"]
        self.publish(path, [entry])
        done = self.fleet("play", "JOB=r6-fire")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("END_BADGE=3", (self.root / "given").read_text().splitlines())
        self.started.unlink()
        shutil.rmtree(self.root / "agents/results")
        settings, yes = entry["settings"], entry["owner_yes"]
        other, none = "its settings no longer fit the owner's yes", "its owner_yes has no digest of its settings"
        for label, change, why in (("Badge", {"settings": {**settings, "END_BADGE": "8"}}, other), ("model", {"settings": {**settings, "MODEL": "opus"}}, other),
                                   ("bound", {"settings": {**settings, "GAME_KTOKENS": "20000"}}, other),
                                   ("games", {"settings": {**settings, "TYPES": "FIRE WATER GRASS"}, "games": 9}, other),
                                   ("no digest", {"owner_yes": {key: value for key, value in yes.items() if key != "digest"}}, none)):
            with self.subTest(changed=label):
                self.publish(path, [{**entry, **change}])
                self.assert_no_players(self.fleet("play", "JOB=r6-fire"), 3, why)
                self.assertRegex(self.listed(), rf"(?m)^r6-fire: no: {re.escape(why)}")

    def test_play_of_a_queues_job_of_another_round(self) -> None:
        self.authorize()
        queued = {"id": "r6-fire", "kind": "fleet-share", "round": "r7", "command": ["agents/players/fleet.sh", "play", "JOB=r6-fire"]}
        self.publish("agents/orchestrator/queue.json", [queued])
        why = "the queue's job names the round r7 and its authorized job names no round"
        self.assert_no_players(self.fleet("play", "JOB=r6-fire"), 3, why)
        self.assertIn(f"r6-fire: no: {why}", self.listed())
        del queued["round"]
        self.publish("agents/orchestrator/queue.json", [queued])
        done = self.fleet("play", "JOB=r6-fire")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_the_real_list_authorizes_the_play_test_and_nothing_else(self) -> None:
        """TLS-331: twenty games on Jan 2, 2027, two jobs on each of three machines. When the play test is over the list is
        empty again. The commit, the ROM and the hour of STOP_AT are the orchestrator's, and are not pinned."""
        (entry,) = conf.load(REPO / "agents/config/resources.yaml")["spending"]["rounds"]
        until = job_auth.moment_of(entry["until"]).timestamp()
        every = {"MODEL": "haiku", "EFFORT": "high", "LEVELS": "average", "STARTERS": "0", "J": "2", "END_BADGE": "5",
                 "GAME_KTOKENS": "3500", "HOLD_FIVE": "0.85", "HOLD_WEEK": "1.0", "TRAVEL": "explorer", "INTERVIEW": "0"}
        shares = {"m1": "FIGHTING POISON BUG", "m2": "STEEL FIRE ELECTRIC", "m3": "ICE DRAGON DARK FAIRY"}
        expected = [(f"play20-{machine}{half}", "play", "authorized", "play20", f"claude/p20-{machine}", len(share.split()), "2027-01-02",
                     entry["owner_words"], "2027-01-03", {**every, "TYPES": share, "TAG": tag}, True, "")
                    for machine, share in shares.items() for half, tag in (("a", "p20"), ("b", "p20b"))]

        def told(jobs: list) -> list:
            out = []
            for job in jobs:
                settings = dict(job["settings"])
                in_time = 0 < int(settings.pop("STOP_AT")) < until  # a moment, and before the round's last one
                out.append((job["id"], job["kind"], job["state"], job.get("round"), job["branch"], job["games"], job["owner_yes"]["date"],
                            job["owner_yes"]["words"], job["expires"], settings, in_time, job_auth.digest_fault(job)))
            return sorted(out, key=lambda row: row[0])

        jobs = json.loads((REPO / "agents/orchestrator/authorized_jobs.json").read_text())["jobs"]
        self.assertEqual(told(jobs), expected)
        # and the comparison above sees each of these in a list that `authorize` could have written: each with its own digest
        changes = ({"MODEL": "sonnet"}, {"STARTERS": "1"}, {"END_BADGE": "8"}, {"GAME_KTOKENS": "20000"}, {"STOP_AT": str(int(until) + 1)})
        others = [[{**jobs[0], "settings": {**jobs[0]["settings"], **change}}, *jobs[1:]] for change in changes]
        others.append([*jobs, {**jobs[0], "id": "play20-m4a"}])  # a seventh job
        for other in others:
            other = json.loads(json.dumps(other))
            for job in other:
                job["owner_yes"]["digest"] = job_auth.digest_of(job)
            self.assertNotEqual(told(other), expected)


class Batch(Folder):
    def test_a_setting_brings_no_option(self) -> None:
        script = copy("agents/players/batch.sh", self.root)
        write(self.root / "bin/setsid", f'#!/bin/sh\necho "$*" > "{self.root}/words"\nmv "{self.root}/words" "{self.root}/started"\n')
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
        (self.root / "started").unlink()
        for value in ("0", "", "-5", "many", "5 6", "5 --budget", "09", "20001", "1000000"):
            with self.subTest(GAME_KTOKENS=value):
                done = run(GAME_KTOKENS=value)
                self.assertEqual((done.returncode, len(done.stdout.splitlines())), (2, 1), done.stdout + done.stderr)
                self.assertRegex(done.stdout, "not a number from 1 to 20000 in GAME_KTOKENS|not a plain word in a setting")
                self.assertFalse((self.root / "started").exists())
        self.assertEqual(run(GAME_KTOKENS="9000", MODEL="haiku", STARTERS="0").returncode, 0)
        for _ in range(200):
            if (self.root / "started").exists():
                break
            time.sleep(0.01)
        self.assertEqual((self.root / "started").read_text().strip(), "nohup uv run agents/players/playthrough.py ALL --levels average "
                         "--starters 0 -j 4 --game-ktokens 9000 --model haiku --effort high --tag high")

    def test_a_start_by_hand_names_the_model_and_the_starters(self) -> None:
        script = copy("agents/players/batch.sh", self.root)
        write(self.root / "a.json", "{}")
        for name in ("setsid", "uv", "pgrep", "nohup"):  # nothing at all is started, not even to look or to check a draw
            write(self.root / "bin" / name, f'#!/bin/sh\necho "{name} $*" >> "{self.root}/started"\nexit 1\n')
            (self.root / "bin" / name).chmod(0o755)
        (self.root / "agents/results").mkdir(parents=True)
        env = {name: value for name, value in os.environ.items() if name not in (*Fleet.NAMES, "DRAW")}
        env["PATH"] = f"{self.root / 'bin'}:{os.environ['PATH']}"
        for given, named in (({}, "MODEL and STARTERS"), ({"MODEL": "haiku"}, "STARTERS"), ({"STARTERS": "0 1 2"}, "MODEL"),
                             ({"MODEL": "", "STARTERS": "0"}, "MODEL"), ({"MODEL": "none", "STARTERS": "0"}, "MODEL"),
                             ({"MODEL": "haiku", "STARTERS": " "}, "STARTERS")):
            for words in ((), ("DRAW=a.json",)):
                with self.subTest(given=given, words=words):
                    done = subprocess.run(["sh", script, *words], capture_output=True, text=True, timeout=30, env={**env, "TYPES": "FIRE", **given})
                    self.assertEqual((done.returncode, done.stdout, done.stderr),
                                     (2, f"batch.sh: a start must name {named}: there is no default\n", ""))
                    self.assertFalse((self.root / "started").exists())
                    self.assertEqual(list((self.root / "agents/results").iterdir()), [])  # no log, no process id


# In place of `claude`: a player whose session does to the run's folder what the game's tools would (a new game empties
# it and copies the ROM; status.json is read, gone on with and written whole). It notes in `players` what it was given.
# PLAYER_KTOKENS: what its session costs, in thousand weighted tokens. PLAYER_TYPE: the type it picks. PLAYER_WAITS: it
# goes on only once a file `go` is there. PLAYER_SAYS: a line of its session's log. PLAYER_ENDS=unbegun: it never starts the game.
PLAYER = """#!{python}
import json, os, shutil, sys, time
from pathlib import Path
word = lambda option: sys.argv[sys.argv.index(option) + 1]
server = json.loads(word("--mcp-config"))["mcpServers"]["gba"]
env, root = server["env"], Path(server["args"][-1]).parents[2]
run = root / "agents/runs" / env["PLAY_RUN"]
with open(root / "players", "a") as log:
    log.write(json.dumps({{"run": run.name, "system": word("--system-prompt"), "travel": env["PLAY_TRAVEL"],
                          "waiting": sorted(path.name for path in run.glob("ask*"))}}) + "\\n")
if os.environ.get("PLAYER_KTOKENS"):  # a token written counts five
    print(json.dumps({{"type": "result", "usage": {{"output_tokens": 200 * int(os.environ["PLAYER_KTOKENS"])}}}}), flush=True)
print(os.environ.get("PLAYER_SAYS", ""), flush=True)
for _ in range(3000 if os.environ.get("PLAYER_WAITS") else 0):
    if (root / "go").exists():
        break
    time.sleep(0.02)
if os.environ.get("PLAYER_ENDS") == "unbegun":
    sys.exit()
if not (run / "game.gba").exists():
    shutil.rmtree(run, ignore_errors=True)
    run.mkdir(parents=True)
    shutil.copy(root / "app/pokeemerald.gba", run / "game.gba")
    (run / "game.sav").write_text("a save")
    (run / "journal.md").write_text("a note\\n")
    (run / "battles.csv").write_text("kind,start,end,opponent,outcome,party,foe\\n")
status = run / "status.json"
said = json.loads(status.read_text()) if status.exists() else {{"state": "playing", "badges": 0, "trainers": 0,
                                                               "playtime": 0, "progress_at": 0, "losses": {{}}}}
said.update(playtime=said["playtime"] + 100, type=os.environ.get("PLAYER_TYPE") or run.name.split("-")[0].upper(), state=os.environ.get("PLAYER_ENDS", "playing"))
status.write_text(json.dumps(said))
"""
# The launcher, with its 30-second looks at a running session made short.
SOON = """import runpy, sys, time
wait = time.sleep
time.sleep = lambda seconds: wait(0.02)
sys.argv = sys.argv[1:]
sys.path.insert(0, sys.argv[0].rpartition("/")[0])
runpy.run_path(sys.argv[0], run_name="__main__")
"""
FACTS = ("commit", "rom_sha1", "model", "effort", "temper", "slot", "session_title", "started", "ended")


class Launcher(Folder):
    """playthrough.py itself, in a made-up checkout, with a stand-in for `claude`: no player is ever started."""
    MOMENT = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"

    def setUp(self) -> None:
        super().setUp()
        for script in ("agents/players/playthrough.py", "agents/players/backup.py", "app/data/maps/Route101/scripts.inc"):
            copy(script, self.root)
        write(self.root / "app/pokeemerald.gba", "the ROM")
        write(self.root / ".gitignore", "*.gba\n__pycache__\n")
        write(self.root / "bin/claude", PLAYER.format(python=sys.executable))
        (self.root / "bin/claude").chmod(0o755)
        git(self.root, "init", "-q")
        self.commit = commit_all(self.root)
        source = (REPO / "agents/players/playthrough.py").read_text()
        self.tempers = next(ast.literal_eval(node.value) for node in ast.parse(source).body
                            if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "TEMPERS")
        self.types = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "app/data/maps/Route101/scripts.inc").read_text())

    def launch(self, *words: str, **environment: str) -> subprocess.CompletedProcess:
        """A start as a person types it, with the model and the starters it must name; `words` may name others."""
        return self.typed("--model", "sonnet", "--starters", "0", "1", "2", "--levels", "average", "-j", "1", *words, **environment)

    def typed(self, *words: str, wait: bool = True, **environment: str) -> subprocess.CompletedProcess | subprocess.Popen:
        # nothing of this machine's environment, and a PATH on which the only `claude` is the stand-in
        env = {"PATH": f"{self.root / 'bin'}:/usr/bin:/bin", "HOME": str(self.root / "home"),
               "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", **environment}
        self.assertEqual(shutil.which("claude", path=env["PATH"]), str(self.root / "bin/claude"))
        command = [sys.executable, "-c", SOON, str(self.root / "agents/players/playthrough.py"), *words]
        if not wait:
            return subprocess.Popen(command, cwd=self.root, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        (self.root / "players").unlink(missing_ok=True)
        return subprocess.run(command, cwd=self.root, env=env, capture_output=True, text=True, timeout=120)

    def one_game(self, *words: str, sessions: int = 1, **environment: str) -> dict:
        """The status.json of fire-average-0-r9a after a launch."""
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", str(sessions), *words, **environment)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return json.loads((self.root / "agents/runs/fire-average-0-r9a/status.json").read_text())

    def started(self) -> dict[str, tuple[str, str]]:
        """{run: (temper, way of travel)} of the players the last launch started."""
        players = self.root / "players"
        rows = [json.loads(line) for line in players.read_text().splitlines()] if players.exists() else []
        return {row["run"]: (next(name for name, text in self.tempers.items() if text in row["system"]), row["travel"]) for row in rows}

    def draw(self, change=lambda games: None) -> tuple[str, list[dict]]:
        out = self.root / "draw.json"
        subprocess.run([sys.executable, REPO / "agents/orchestrator/draw.py", "r9", "--out", str(out)], check=True, capture_output=True)
        made = json.loads(out.read_text())
        change(made["games"])
        out.write_text(json.dumps(made))
        return str(out), made["games"]

    def todays(self, tag: str, mixed: bool) -> dict[str, tuple[str, str]]:
        """The rule as it was before there was a draw, written out: temper and travel from type and starter."""
        return {f"{kind.lower()}-average-{starter}-{tag}": (list(self.tempers)[(3 * index + starter) % 6],
                                                            ("explorer", "flyer")[(index + starter) % 2] if mixed else "flyer")
                for index, kind in enumerate(self.types) for starter in (0, 1, 2)}

    def test_without_a_draw_the_games_are_those_of_before(self) -> None:
        for tag, environment in (("r9a", {}), ("r9b", {"TRAVEL": "mixed"})):
            with self.subTest(environment=environment):
                done = self.launch("ALL", "--tag", tag, "--sessions", "1", **environment)
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertEqual(self.started(), self.todays(tag, bool(environment)))

    def test_with_a_draw_the_games_have_its_temper_and_travel(self) -> None:
        file, games = self.draw()
        done = self.launch("ALL", "--tag", "r9a", "--sessions", "1", "--draw", file, TRAVEL="explorer")  # the draw's word counts
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        drawn = {f"{game['type'].lower()}-average-{game['starter']}-r9a": (game["temper"], game["travel"]) for game in games}
        self.assertEqual(self.started(), drawn)
        self.assertNotEqual(drawn, self.todays("r9a", True))
        said = json.loads((self.root / "agents/runs/fire-average-0-r9a/status.json").read_text())
        self.assertEqual(said["temper"], drawn["fire-average-0-r9a"][0])

    def test_a_game_the_draw_does_not_name_is_refused(self) -> None:
        def without(games: list) -> None:
            games[:] = [game for game in games if (game["type"], game["starter"]) != ("FIRE", 1)]

        def refused(why: str, file: str, *words: str) -> None:
            done = self.launch("FIRE", "--tag", "r9a", "--draw", file, *words)
            self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
            self.assertIn(why, done.stderr)
            self.assertFalse((self.root / "players").exists())  # not the named games either: nothing starts
            self.assertFalse((self.root / "agents/runs").exists())

        refused("does not name 1 of the games: FIRE-average-1", self.draw(without)[0])
        file = self.draw()[0]
        refused("does not name 3 of the games: FIRE-expert-0", file, "--levels", "expert")  # the draw names average games
        refused("is there twice, or its temper or way of travel is not one", self.draw(lambda games: games[0].update(temper="patient"))[0])
        refused("is there twice", self.draw(lambda games: games.append(dict(games[0])))[0])
        write(self.root / "draw.json", "[1]")
        refused("cannot be read as a draw", str(self.root / "draw.json"))
        refused("cannot be read as a draw", str(self.root / "no-such.json"))

    def test_a_question_left_waiting_is_dropped_before_the_next_session(self) -> None:
        folder = self.root / "agents/runs/fire-average-0-r9a"
        cases = ((("ask.txt",), []), (("ask.asked.txt",), []), ((), ["ask.last.json"]))
        for number, (waiting, left) in enumerate(cases, 1):  # one session more each time: the game goes on
            with self.subTest(waiting):
                for name, content in (("game.gba", "the ROM"), ("game.sav", "a save"), ("interview.md", "- an answer\n"),
                                      ("ask.last.json", "{}"), *((name, "About your team: full?\n") for name in waiting)):
                    write(folder / name, content)
                done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", str(number))
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertEqual(json.loads((self.root / "players").read_text().splitlines()[0])["waiting"], left)
                self.assertEqual((folder / "interview.md").read_text(), "- an answer\n")

    def unread_draws(self) -> dict[str, str]:
        """{what is wrong: the file}: draws that exist as files and that the launcher refuses."""
        files = {name: self.root / f"{name}.json" for name in ("empty", "binary", "no-list", "no-games")}
        for name, content in (("empty", b""), ("binary", bytes(range(256))), ("no-list", b"[1]"), ("no-games", b'{"games": []}')):
            files[name].write_bytes(content)
        return {name: str(file) for name, file in files.items()}

    def test_a_refused_draw_is_one_line_that_names_it(self) -> None:
        """An empty --draw (an unset variable in a line) is no more "no draw"; nothing starts and nothing is written."""
        cases = [("an empty word", "", '--draw "" names no file'), ("a folder", str(self.root / "bin"), str(self.root / "bin")),
                 ("missing", str(self.root / "no-such.json"), str(self.root / "no-such.json")),
                 *((name, file, file) for name, file in self.unread_draws().items())]
        for case, file, named in cases:
            with self.subTest(case=case):
                done = self.launch("FIRE", "--tag", "r9a", "--draw", file)
                self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (2, "", 1), done.stderr)
                self.assertIn(named, done.stderr)
                self.assertLess(len(done.stderr), 400, done.stderr)  # not the file's content
                for left in ("players", "agents/runs", "agents/saved_runs"):
                    self.assertFalse((self.root / left).exists(), left)

    def test_a_draw_that_is_only_checked_starts_nothing(self) -> None:
        for words in (("--draw", self.draw()[0]), ()):
            with self.subTest(words=words):
                done = self.launch("ALL", "--check-draw", *words)
                self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))
                for left in ("players", "agents/runs", "agents/saved_runs", "agents/results"):
                    self.assertFalse((self.root / left).exists(), left)

    def batch(self, *words: str) -> subprocess.CompletedProcess:
        """The real batch.sh over the real launcher, which the stand-in for `uv` runs to check a draw and for nothing
        else. The games' launcher is the stand-in for `setsid`: its words go to `launched` and nothing is run."""
        copy("agents/players/batch.sh", self.root)
        for name, script in (("uv", f'case "$*" in "run "*" --check-draw") shift; exec "{sys.executable}" "$@" ;; esac\nexit 9\n'),
                             ("setsid", f'echo "$*" >> "{self.root}/launched"\n'), ("pgrep", "exit 1\n")):
            write(self.root / "bin" / name, "#!/bin/sh\n" + script)
            (self.root / "bin" / name).chmod(0o755)
        (self.root / "agents/results").mkdir(parents=True, exist_ok=True)
        env = {"PATH": f"{self.root / 'bin'}:/usr/bin:/bin", "HOME": str(self.root / "home"), "TYPES": "FIRE",
               "MODEL": "haiku", "STARTERS": "0"}
        for name in ("uv", "setsid", "pgrep", "claude"):
            self.assertEqual(shutil.which(name, path=env["PATH"]), str(self.root / "bin" / name))
        return subprocess.run(["sh", self.root / "agents/players/batch.sh", *words], cwd=self.root, env=env,
                              capture_output=True, text=True, timeout=60)

    def test_batch_says_started_only_for_a_draw_the_launcher_reads(self) -> None:
        cases = [("an empty word", "", "DRAW="), ("a folder", str(self.root / "bin"), str(self.root / "bin")),
                 ("missing", "no-such.json", "no-such.json"), *((name, file, file) for name, file in self.unread_draws().items())]
        for case, file, named in cases:
            with self.subTest(case=case):
                done = self.batch(f"DRAW={file}")
                said = (done.stdout + done.stderr).splitlines()
                self.assertEqual((done.returncode, len(said)), (2, 1), said)
                self.assertIn(named, said[0])
                self.assertNotIn("started", said[0])
                self.assertFalse((self.root / "launched").exists())
                self.assertEqual(list((self.root / "agents/results").iterdir()), [])  # no log, no process id
        file = self.draw()[0]
        done = self.batch(f"DRAW={file}")
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "started, log in agents/results/batch.log\n", ""))
        for _ in range(200):  # the launcher's stand-in runs beside the script
            if (self.root / "launched").exists() and (self.root / "launched").read_text().endswith("\n"):
                break
            time.sleep(0.01)
        self.assertEqual((self.root / "launched").read_text(), "nohup uv run agents/players/playthrough.py FIRE --levels average "
                         f"--starters 0 -j 4 --draw {file} --model haiku --effort high --tag high\n")
        self.assertFalse((self.root / "players").exists())

    def test_a_started_game_holds_its_facts_and_a_resumed_one_keeps_its_start(self) -> None:
        folder, saved = self.root / "agents/runs/fire-average-0-r9a", self.root / "agents/saved_runs/fire-average-0-r9a"
        given = {"SLOT": "3", "SESSION_TITLE": "r9 fire: the 2nd try (a.m.)\nand a second line"}
        first = self.one_game("--model", "haiku", "--effort", "high", **given)
        facts = {"commit": self.commit, "rom_sha1": hashlib.sha1(b"the ROM").hexdigest(), "model": "haiku", "effort": "high",
                 "temper": self.todays("r9a", False)["fire-average-0-r9a"][0], "slot": "3", "session_title": "r9 fire the 2nd try a.m."}
        self.assertEqual({name: first[name] for name in facts}, facts)
        self.assertRegex(first["started"], self.MOMENT)
        self.assertNotIn("ended", first)
        self.assertEqual(json.loads((saved / "status.json").read_text()), first)
        time.sleep(1.1)  # the moments are whole seconds
        # as a launcher killed during the first session leaves it: the facts only beside the sessions' logs
        write(folder / "status.json", json.dumps({key: value for key, value in first.items() if key not in FACTS}))
        second = self.one_game("--model", "haiku", "--effort", "high", sessions=2, SLOT="4")  # another slot: the start's stays
        self.assertEqual(len(self.started()), 1)
        self.assertEqual({name: second[name] for name in (*facts, "started")}, {**facts, "started": first["started"]})
        # as a game put back on a new machine from saved_runs/: the facts only in status.json
        (self.root / "agents/runs/fire-average-0-r9a.sessions/facts").unlink()
        last = self.one_game("--model", "haiku", "--effort", "high", sessions=3, PLAYER_ENDS="done")
        self.assertEqual({name: last[name] for name in (*facts, "started", "state")}, {**facts, "started": first["started"], "state": "done"})
        self.assertRegex(last["ended"], self.MOMENT)
        self.assertGreater(last["ended"], last["started"])
        self.assertEqual(json.loads((saved / "status.json").read_text()), last)
        again = self.one_game("--model", "haiku", "--effort", "high", sessions=9)  # over: nothing is played or changed
        self.assertEqual((self.started(), again), ({}, last))

    def test_what_changed_or_was_never_known_is_unknown(self) -> None:
        write(self.root / "app/changed.c", "not committed\n")
        file, games = self.draw()
        first = self.one_game("--draw", file)
        self.assertEqual([first[name] for name in ("commit", "slot", "session_title", "model", "effort")],
                         ["unknown", "unknown", "unknown", "sonnet", "low"])
        later = self.one_game("--model", "haiku", sessions=2)  # another model, and no draw: the rule's temper
        self.assertEqual(later["model"], "unknown")
        ruled = self.todays("r9a", False)["fire-average-0-r9a"][0]
        drawn = next(game["temper"] for game in games if (game["type"], game["starter"]) == ("FIRE", 0))
        self.assertEqual(later["temper"], drawn if drawn == ruled else "unknown")
        self.assertEqual((later["effort"], later["started"]), ("low", first["started"]))
        write(self.root / "agents/runs/fire-average-0-r9a/game.gba", "another ROM")  # as move_run.sh does
        self.assertEqual(self.one_game("--model", "haiku", sessions=3)["rom_sha1"], "unknown")

    def test_a_game_started_before_the_facts_gets_none(self) -> None:
        folder = self.root / "agents/runs/fire-average-0-r9a"
        write(folder / "game.gba", "an older ROM")
        write(folder / "status.json", json.dumps({"state": "playing", "badges": 2, "trainers": 9, "playtime": 50, "progress_at": 0, "losses": {}}))
        said = self.one_game(PLAYER_ENDS="done", SLOT="1")
        self.assertEqual((said["state"], sorted(set(said) & set(FACTS))), ("done", []))

    def test_a_game_the_launcher_ends_as_stuck_has_an_end(self) -> None:
        said = self.one_game(sessions=20)  # no new trainer, level, Badge or place in six sessions
        self.assertEqual(said["state"], "stuck")
        self.assertRegex(said["ended"], self.MOMENT)
        self.assertEqual(json.loads((self.root / "agents/saved_runs/fire-average-0-r9a/status.json").read_text()), said)

    def logs(self) -> int:
        return len(list((self.root / "agents/runs/fire-average-0-r9a.sessions").glob("session-*.json")))

    def test_a_game_at_its_bound_gets_no_further_session(self) -> None:
        folder, saved = self.root / "agents/runs/fire-average-0-r9a", self.root / "agents/saved_runs/fire-average-0-r9a"
        for each, sessions in ((49, 3), (50, 2), (51, 2), (400, 1)):  # under, at, over the bound; one session above it
            with self.subTest(each=each):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)  # a saved game alone starts nothing
                said = self.one_game("--game-ktokens", "100", sessions=20, PLAYER_KTOKENS=str(each))
                self.assertEqual((self.logs(), said["state"]), (sessions, "spent"))
                self.assertEqual(said["why"], f"its sessions used {each * sessions} thousand weighted tokens, and one game may use 100")
                self.assertRegex(said["ended"], self.MOMENT)
                self.assertEqual(((folder / "game.sav").read_text(), (folder / "journal.md").read_text()), ("a save", "a note\n"))
                self.assertEqual(json.loads((saved / "status.json").read_text()), said)
        with open(self.root / "agents/results/playthrough_runs.csv") as table:
            self.assertEqual([(row["state"], row["ktokens"]) for row in csv.DictReader(table)], [("spent", "400")])
        self.assertEqual(self.one_game("--game-ktokens", "9000", sessions=20), said)  # over until a person says otherwise
        self.assertEqual(self.started(), {})
        said["state"] = "playing"
        write(folder / "status.json", json.dumps(said))
        self.assertEqual(self.one_game("--game-ktokens", "400", sessions=20)["state"], "spent")  # and then its bound still holds
        self.assertEqual(self.started(), {})
        write(folder / "status.json", json.dumps(said))
        self.assertEqual(self.one_game("--game-ktokens", "401", sessions=20, PLAYER_KTOKENS="1")["state"], "spent")
        self.assertEqual(self.logs(), 2)

    def test_a_game_that_ends_in_its_last_session_is_done_not_spent(self) -> None:
        said = self.one_game("--game-ktokens", "100", sessions=20, PLAYER_KTOKENS="400", PLAYER_ENDS="done")
        self.assertEqual((said["state"], "why" in said, self.logs()), ("done", False, 1))

    def test_a_game_begun_again_does_not_begin_its_bound_again(self) -> None:
        """A player that picks another type is started over: what its sessions cost still counts."""
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100", PLAYER_KTOKENS="40", PLAYER_TYPE="WATER")
        self.assertEqual((done.returncode, self.logs()), (0, 3), done.stdout + done.stderr)
        self.assertEqual(done.stdout.count("picked WATER, not FIRE; starting over"), 3)
        self.assertIn("no further session, 120 of its 100 thousand weighted tokens are used", done.stdout)

    def test_a_bound_that_is_none_is_refused(self) -> None:
        for value in ("0", "", "-5", "many", "09", "1.5", "20001"):
            with self.subTest(value=value):
                done = self.launch("FIRE", f"--game-ktokens={value}")
                self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
                self.assertIn("is not a whole number from 1 to 20000", done.stderr)
                self.assertFalse((self.root / "players").exists())

    def player_gone(self) -> None:
        """Waits until the game's last player has ended (Z: nobody has collected it yet)."""
        player = (self.root / "agents/runs/fire-average-0-r9a.sessions/player").read_text().split()[0]
        for _ in range(1000):
            if subprocess.run(["ps", "-o", "stat=", "-p", player], capture_output=True, text=True).stdout.strip()[:1] in ("", "Z"):
                return
            time.sleep(0.02)
        self.fail("the stand-in for the player still runs")

    def test_a_player_that_outlives_its_launcher_is_not_paid_twice(self) -> None:
        """kill -9 of a launcher whose player plays on: the next launchers leave the game alone until that player has
        ended, and then play it with no file removed. What the player used meanwhile counts."""
        players, sessions = self.root / "players", self.root / "agents/runs/fire-average-0-r9a.sessions"
        words = ("FIRE", "--model", "sonnet", "--levels", "average", "--tag", "r9a", "--starters", "0", "--game-ktokens", "100")
        first = self.typed(*words, "--sessions", "1", wait=False, PLAYER_WAITS="1", PLAYER_KTOKENS="60")
        try:
            for _ in range(1000):
                if players.exists() and players.read_text().endswith("\n"):
                    break
                time.sleep(0.02)
            self.assertEqual(list(self.started()), ["fire-average-0-r9a"])
            first.kill()  # -9
            first.wait(30)
            for launcher in ("second", "third"):
                with self.subTest(launcher=launcher):
                    done = self.typed(*words, "--sessions", "9")
                    self.assertEqual((done.returncode, done.stderr), (0, ""))
                    self.assertRegex(done.stdout, r"\A\d\d:\d\d fire-average-0-r9a: skipped, a player session whose launcher has ended still plays it\n\Z")
                    self.assertEqual((self.started(), self.logs()), ({}, 1))
                    self.assertFalse((self.root / "agents/results").exists())
        finally:
            first.kill()
            first.wait(30)
            write(self.root / "go", "")  # the player, left alone, ends by itself
        self.player_gone()
        done = self.typed(*words, "--sessions", "9", PLAYER_KTOKENS="40")
        self.assertEqual((done.returncode, list(self.started()), self.logs()), (0, ["fire-average-0-r9a"], 2), done.stdout + done.stderr)
        self.assertIn("no further session, 100 of its 100 thousand", done.stdout)
        # a process that lives and is the one written down; then its id with another start, as after the id came round again
        stat, boot = (sessions / "player").read_text().splitlines()
        mine = Path("/proc/self/stat").read_text().strip()
        fields = mine.rpartition(")")[2].split()
        for case, said, boot_id, plays in (("lives", mine, boot, False), ("another start", mine.replace(f" {fields[19]} ", " 1 "), boot, True),
                                           ("another boot", mine, "another", True), ("cut short", mine[:9], "", True)):
            with self.subTest(case=case):
                shutil.rmtree(self.root / "agents/runs/fire-average-0-r9a")
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)  # a saved game alone starts nothing
                write(sessions / "player", f"{said}\n{boot_id}\n")
                self.typed(*words[:-2], "--sessions", str(self.logs() + 1))
                self.assertEqual(bool(self.started()), plays)
                write(self.root / "agents/runs/fire-average-0-r9a/kept", "")

    def test_no_claude_ends_the_launcher(self) -> None:
        """As before the session was started through a shell: fleet.sh looks whether the launcher still runs."""
        (self.root / "bin/claude").unlink()
        done = subprocess.run([sys.executable, "-c", SOON, str(self.root / "agents/players/playthrough.py"), "FIRE", "--model", "haiku", "--starters", "0"],
                              cwd=self.root, env={"PATH": str(self.root / "bin"), "HOME": str(self.root / "home")}, capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 1, done.stdout)
        self.assertIn("claude is not installed here", done.stderr)

    def test_the_bound_goes_with_the_game(self) -> None:
        """What a game has used is in its status.json, which the backup keeps: a prune, a lost folder and a restore on
        another machine do not begin the bound again, and what it uses there is added."""
        run, sessions = self.root / "agents/runs/fire-average-0-r9a", self.root / "agents/runs/fire-average-0-r9a.sessions"
        for name in ("pokeemerald.map", "pokeemerald.elf"):
            write(self.root / "app" / name, "")
        write(self.root / "bin/nm", "#!/bin/sh\n")
        (self.root / "bin/nm").chmod(0o755)
        env = {**os.environ, "PATH": f"{self.root / 'bin'}:/usr/bin:/bin"}
        backup = lambda word: subprocess.run([sys.executable, self.root / "agents/players/backup.py", word, "fire-average-0-r9a"],  # noqa: E731
                                             check=True, env=env, capture_output=True, text=True).stdout
        said = self.one_game(sessions=2, PLAYER_KTOKENS="30")  # no bound: what it uses is written down all the same
        self.assertEqual((said["state"], said["used_tokens"]), ("playing", 60000))
        for machine, used in (("second", 90000), ("third", 120000)):
            with self.subTest(machine=machine):
                backup("prune")
                shutil.rmtree(self.root / "agents/runs")
                self.assertIn("restored", backup("restore"))
                self.assertFalse(sessions.exists())
                said = self.one_game("--game-ktokens", "110", sessions=1, PLAYER_KTOKENS="30")
                self.assertEqual((said["used_tokens"], said["state"]), (used, "spent" if used > 110000 else "playing"))
        self.assertIn("its sessions used 120 thousand", said["why"])
        shutil.rmtree(sessions)  # at its bound, and no log is left
        write(run / "status.json", json.dumps({**said, "state": "playing"}))
        self.assertEqual(self.one_game("--game-ktokens", "120", sessions=9)["state"], "spent")
        self.assertEqual(self.started(), {})
        # a session whose launcher was killed is in the logs and not yet in the state: it is added, once
        write(run / "status.json", json.dumps({**said, "state": "playing", "used_tokens": 50000, "used_tokens_here": 0}))
        write(sessions / "session-1.json", json.dumps({"type": "result", "usage": {"output_tokens": 2000}}))
        for _ in range(2):
            self.assertEqual(self.one_game("--game-ktokens", "900", sessions=2, PLAYER_KTOKENS="7")["used_tokens"], 67000)

    def test_a_cut_short_state_file_does_not_lower_the_total(self) -> None:
        """The logs are gone (pruned, or the run was restored) and status.json is cut short: the copy beside them counts,
        else the saved game's, and where neither holds a total the game is not started."""
        run, sessions = self.root / "agents/runs/fire-average-0-r9a", self.root / "agents/runs/fire-average-0-r9a.sessions"
        words = ("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100")
        said = self.one_game(sessions=2, PLAYER_KTOKENS="30")
        for log in sessions.glob("session-*.json"):
            log.unlink()
        for case, gone in (("beside", self.root / "agents/saved_runs"), ("saved", sessions / "used")):
            with self.subTest(case=case):
                write(run / "status.json", '{"state": "pla')
                if case == "saved":
                    write(self.root / "agents/saved_runs/fire-average-0-r9a/status.json", json.dumps(said))
                shutil.rmtree(gone) if gone.is_dir() else gone.unlink(missing_ok=True)
                done = self.launch(*words, "--sessions", "9", PLAYER_KTOKENS="50")
                self.assertIn("no further session, 110 of its 100 thousand", done.stdout)
                self.assertEqual(len(self.started()), 1)
                json.loads((run / "status.json").read_text())  # set aside: the player wrote a whole one
                self.assertEqual((run / "status.json.cut-short").read_text(), '{"state": "pla')
                for log in sessions.glob("session-*.json"):
                    log.unlink()
        shutil.rmtree(self.root / "agents/saved_runs")
        (sessions / "used").unlink(missing_ok=True)
        write(run / "status.json", '{"state": "pla')
        done = self.launch(*words, "--sessions", "9")
        self.assertEqual((done.returncode, self.started()), (0, {}), done.stdout + done.stderr)
        self.assertIn("fire-average-0-r9a: not started: agents/runs/fire-average-0-r9a/status.json cannot be read", done.stdout)
        self.assertEqual((run / "status.json").read_text(), '{"state": "pla')
        self.follow_the_line(done)

    def follow_the_line(self, refused: subprocess.CompletedProcess) -> None:
        """Does what the not-started line says, with 70000 for N: the game starts and counts on from there."""
        how = re.search(r'write (\{"used_tokens": N\}), with that number for N, into (\S+)', refused.stdout)
        self.assertIsNotNone(how, refused.stdout)
        write(Path(how[2]), how[1].replace("N}", "70000}"))
        said = self.one_game("--game-ktokens", "100", PLAYER_KTOKENS="7")
        self.assertEqual((said["used_tokens"], said["state"], len(self.started())), (77000, "playing", 1))

    def test_a_saved_state_file_that_is_cut_short_says_the_same_way_on(self) -> None:
        write(self.root / "agents/saved_runs/fire-average-0-r9a/status.json", '{"state": "pla')
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100", "--sessions", "1")
        self.assertEqual((done.returncode, self.started()), (0, {}), done.stdout + done.stderr)
        self.assertIn("fire-average-0-r9a: not started: agents/saved_runs/fire-average-0-r9a/status.json cannot be read", done.stdout)
        self.follow_the_line(done)

    def test_a_game_saved_without_a_save_file_keeps_its_total(self) -> None:
        """Another machine: `restore` has no game.sav to go on with and the game starts anew, with what it used before."""
        name = "fire-average-0-r9a"
        self.one_game(sessions=2, PLAYER_KTOKENS="30")
        (self.root / "agents/saved_runs" / name / "game.sav").unlink()
        shutil.rmtree(self.root / "agents/runs")
        self.assertIn("start it anew", self.backup("restore", name).stdout)
        said = self.one_game("--game-ktokens", "100", sessions=9, PLAYER_KTOKENS="50")
        self.assertEqual((said["used_tokens"], said["state"], len(self.started())), (110000, "spent", 1))
        # one session here, the game then went further elsewhere: the smaller total left here does not hide the saved one
        shutil.rmtree(self.root / "agents/runs")
        shutil.rmtree(self.root / "agents/saved_runs")
        self.one_game(PLAYER_KTOKENS="30")
        status = self.root / "agents/saved_runs" / name / "status.json"
        write(status, json.dumps({**json.loads(status.read_text()), "used_tokens": 110000}))
        (self.root / "agents/saved_runs" / name / "game.sav").unlink()
        shutil.rmtree(self.root / "agents/runs" / name)  # its sessions' folder, with `used`, stays
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100", "--sessions", "9", PLAYER_KTOKENS="50")
        self.assertEqual(self.started(), {}, done.stdout)
        self.assertIn("no further session, 110 of its 100 thousand", done.stdout)

    def test_a_tool_server_that_holds_the_run_folder_gets_no_session_paid(self) -> None:
        lock = self.root / "agents/runs/.fire-average-0-r9a.lock"
        write(lock, json.dumps({"pid": 4321, "since": "2026-12-31T10:00:00Z"}))
        with open(lock, "a") as held:
            fcntl.flock(held, fcntl.LOCK_EX)
            done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", "1")
            self.assertEqual((done.returncode, self.started()), (0, {}), done.stdout + done.stderr)
            self.assertIn("skipped, another process holds its run folder (process 4321, since 2026-12-31T10:00:00Z): a start after "
                          "that process has ended plays it", done.stdout)
        self.one_game()  # the file stays, and means nothing once nobody holds it
        self.assertEqual(len(self.started()), 1)

    def test_an_emulator_left_on_the_run_folder_gets_no_session_paid(self) -> None:
        game = self.root.resolve() / "agents/runs/fire-average-0-r9a/game.gba"
        left = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)", str(game)])  # only its command line counts
        try:
            done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", "1")
            self.assertEqual((done.returncode, self.started()), (0, {}), done.stdout + done.stderr)
            self.assertIn(f"skipped, an emulator still runs on its run folder (process {left.pid})", done.stdout)
        finally:
            left.kill()
            left.wait(30)
        self.one_game()
        self.assertEqual(len(self.started()), 1)

    def test_a_game_never_begun_and_at_its_bound_is_not_told_to_run_again(self) -> None:
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100", PLAYER_KTOKENS="100", PLAYER_ENDS="unbegun")
        self.assertEqual((done.returncode, self.logs()), (0, 1), done.stdout + done.stderr)
        self.assertIn("fire-average-0-r9a: new, at its bound, no game begun: this command starts nothing more, it goes on only when a "
                      "person names a bound above what the game has used, or none\n", done.stdout)
        self.assertNotIn("run the command again", done.stdout)
        self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100")
        self.assertEqual(self.started(), {})
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "101", "--sessions", "2")
        self.assertEqual(len(self.started()), 1)
        self.assertIn("playing, stopped by the launcher: run the command again to go on", done.stdout)

    def test_a_line_of_a_log_that_is_no_object_is_passed_over(self) -> None:
        for line in ("7", "null", '"a word"', "[1]", "no JSON"):
            with self.subTest(line=line):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                # (a game that begins is also saved by backup.py, which reads the logs in its own way)
                done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--game-ktokens", "100", PLAYER_KTOKENS="50", PLAYER_SAYS=line, PLAYER_ENDS="unbegun")
                self.assertEqual((done.returncode, self.logs()), (0, 2), done.stdout + done.stderr)
                self.assertIn("100 of its 100 thousand weighted tokens are used", done.stdout)

    def backup(self, *words: str) -> subprocess.CompletedProcess:
        """backup.py in this folder, with a built ROM to put a game back on."""
        for name in ("pokeemerald.map", "pokeemerald.elf"):
            write(self.root / "app" / name, "")
        write(self.root / "bin/nm", "#!/bin/sh\n")
        (self.root / "bin/nm").chmod(0o755)
        env = {**os.environ, "PATH": f"{self.root / 'bin'}:/usr/bin:/bin"}
        return subprocess.run([sys.executable, self.root / "agents/players/backup.py", *words],
                              cwd=self.root, env=env, capture_output=True, text=True, timeout=60)

    def saved(self) -> dict[str, bytes]:
        folder = self.root / "agents/saved_runs"
        return {str(path.relative_to(folder)): path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file()}

    def test_a_saved_game_that_is_not_here_starts_nothing(self) -> None:
        """A machine that was replaced: the start line begins no game anew, also not the start's other games."""
        run = self.root / "agents/runs/fire-average-0-r9a"
        self.one_game()
        kept = self.saved()
        shutil.rmtree(self.root / "agents/runs")
        words = ("FIRE", "--tag", "r9a", "--sessions", "1")
        done = self.launch(*words)
        self.assertEqual((done.returncode, done.stdout, self.started()), (3, "", {}), done.stderr)
        self.assertEqual(len(done.stderr.splitlines()), 1, done.stderr)
        self.assertIn("nothing is started: fire-average-0-r9a: saved in agents/saved_runs/", done.stderr)
        self.assertIn("`uv run agents/players/backup.py restore fire-average-0-r9a`", done.stderr)
        self.assertFalse((self.root / "agents/runs").exists())
        for files in ((), ("game.gba",), ("game.sav", "status.json")):  # a folder that holds no game to go on with
            with self.subTest(files=files):
                shutil.rmtree(run, ignore_errors=True)
                run.mkdir(parents=True)
                for file in files:
                    write(run / file, "{}")
                done = self.launch(*words)
                self.assertEqual((done.returncode, self.started()), (3, {}), done.stdout + done.stderr)
                self.assertEqual(sorted(path.name for path in run.iterdir()), sorted(files))
        self.assertEqual(self.saved(), kept)
        shutil.rmtree(run)
        self.assertEqual(self.backup("restore", "fire-average-0-r9a").stdout, "fire-average-0-r9a restored\n")
        done = self.launch(*words[:-1], "2")
        self.assertEqual((done.returncode, len(self.started())), (0, 3), done.stdout + done.stderr)

    def test_a_game_that_goes_while_the_start_waits_is_not_begun_anew(self) -> None:
        """play() looks again, under the game's lock: with -j a game can wait hours for its turn."""
        self.one_game()
        shutil.rmtree(self.root / "agents/runs/fire-average-0-r9a")
        said = io.StringIO()
        with mock.patch.object(sys, "path", [str(self.root / "agents/players"), *sys.path]), mock.patch.dict(sys.modules):
            sys.modules.pop("backup", None)
            play = runpy.run_path(str(self.root / "agents/players/playthrough.py"), run_name="launcher")["play"]
            with contextlib.redirect_stdout(said):
                self.assertFalse(play("fire-average-0-r9a"))
        self.assertRegex(said.getvalue(), r"\A\d\d:\d\d skipped, fire-average-0-r9a: saved in agents/saved_runs/ [^\n]*\n\Z")
        self.assertFalse((self.root / "agents/runs/fire-average-0-r9a").exists())

    def test_a_restored_game_is_backed_up_again_after_a_fresh_start_by_mistake(self) -> None:
        """The fresh game's facts stay beside the sessions' logs; with them the restored game would count as another."""
        name, earlier = "fire-average-0-r9a", "2026-01-01T00:00:00Z"
        run, saved = self.root / "agents/runs" / name, self.root / "agents/saved_runs" / name / "status.json"
        beside = self.root / "agents/runs" / f"{name}.sessions"
        self.one_game(PLAYER_KTOKENS="7")  # the start by mistake, whose facts and token total stay on the machine
        write(saved, json.dumps({**json.loads(saved.read_text()), "started": earlier}))  # the saved game is an older one
        left = {file: (beside / file).read_bytes() for file in ("facts", "used")}
        self.assertEqual(self.backup("restore", name).stdout, f"{name} is here already: left as it is\n")
        self.assertEqual({file: (beside / file).read_bytes() for file in left}, left)
        shutil.rmtree(run)  # moved aside by hand
        self.assertEqual(self.backup("restore", name).stdout, f"{name} restored\n")
        self.assertEqual(((beside / "facts").exists(), (beside / "used").read_bytes()), (False, left["used"]))
        said = self.one_game(sessions=2)
        self.assertEqual((len(self.started()), said["started"]), (1, earlier))
        done = self.backup("save", name)
        self.assertEqual((done.returncode, done.stdout), (0, f"{name} saved\n"))
        self.assertEqual(json.loads(saved.read_text())["started"], earlier)
        kept = self.saved()
        write(run / "status.json", json.dumps({**said, "started": "2026-02-02T00:00:00Z"}))  # truly another game
        done = self.backup("save", name)
        self.assertEqual((done.returncode, self.saved()), (1, kept))
        self.assertIn(f"(the saved one began: {earlier}, this one: 2026-02-02T00:00:00Z): the two did not begin at the same time\n", done.stdout)

    def test_the_backup_writes_over_no_saved_game_with_a_lesser_one(self) -> None:
        name = "fire-average-0-r9a"
        run = self.root / "agents/runs" / name
        said = {**self.one_game(PLAYER_KTOKENS="30"), "badges": 2, "trainers": 9}
        write(run / "status.json", json.dumps(said))
        self.assertEqual(self.backup("save", name).stdout, f"{name} saved\n")  # further: written
        kept, save = self.saved(), (run / "game.sav").read_text()
        state = lambda **change: write(run / "status.json", json.dumps({**said, **change}))  # noqa: E731
        cases = {"agents/runs/ has no save file of it": lambda: (run / "game.sav").unlink(),
                 "its save file is shorter than the saved one": lambda: write(run / "game.sav", "a"),
                 "the two did not begin at the same time": lambda: state(started="2026-01-01T00:00:00Z"),
                 "its badges is 2, and this one's is 1": lambda: state(badges=1),
                 "its trainers is 9, and this one's is 8": lambda: state(trainers=8),
                 "its used_tokens is 30000, and this one's is 7": lambda: state(used_tokens=7),
                 "its own status.json cannot be read": lambda: write(run / "status.json", '{"state": "pla'),
                 "did not begin at the same time": lambda: write(run / "status.json", json.dumps({"state": "playing", "badges": 0}))}
        for why, change in cases.items():
            with self.subTest(why=why):
                change()
                done = self.backup("save", name)
                self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
                self.assertRegex(done.stdout, rf"\A{name} NOT saved, the saved game stays as it is: [^\n]*{re.escape(why)}\n\Z")
                self.assertEqual(self.saved(), kept)
                write(run / "game.sav", save)
                state()
        shutil.rmtree(run)  # begun anew by hand, and another game of the same save
        write(run / "game.sav", save)
        write(self.root / "agents/runs/water-average-0-r9a/game.sav", "another game")
        done = self.backup("save")
        self.assertEqual((done.returncode, done.stdout.splitlines()[1]), (1, "water-average-0-r9a saved"), done.stdout + done.stderr)
        self.assertEqual({path: data for path, data in self.saved().items() if path.startswith(name)}, kept)

    def test_the_launcher_says_when_a_game_is_not_backed_up(self) -> None:
        status = self.root / "agents/saved_runs/fire-average-0-r9a/status.json"
        write(status, json.dumps({**self.one_game(), "badges": 5}))  # the saved game is further than the one here
        kept = self.saved()
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", "2")
        self.assertEqual((done.returncode, list(self.started())), (0, ["fire-average-0-r9a"]), done.stdout + done.stderr)
        self.assertIn("fire-average-0-r9a: NOT backed up, the saved game stays as it is: the saved game is further", done.stdout)
        self.assertEqual(self.saved(), kept)

    def test_a_game_that_is_begun_again_leaves_no_saved_game_behind(self) -> None:
        """A game of another type is thrown away: saved, it would keep the one begun anew from being saved."""
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", "1", PLAYER_TYPE="WATER")
        self.assertIn("picked WATER, not FIRE; starting over", done.stdout)
        self.assertEqual(self.saved(), {})
        self.assertEqual(self.one_game(sessions=2)["type"], "FIRE")
        self.assertIn("fire-average-0-r9a/game.sav", self.saved())
        shutil.rmtree(self.root / "agents/runs")
        shutil.rmtree(self.root / "agents/saved_runs")
        self.one_game(PLAYER_TYPE="NONE")  # no type chosen yet: saved, and nothing that could be lost
        shutil.rmtree(self.root / "agents/runs")
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", "1")
        self.assertEqual((done.returncode, list(self.started())), (0, ["fire-average-0-r9a"]), done.stdout + done.stderr)
        self.assertNotIn("NOT backed up", done.stdout)

    def test_a_line_of_a_log_that_is_no_object_does_not_end_the_backup(self) -> None:
        log = self.root / "agents/saved_runs/fire-average-0-r9a/sessions/session-1.json"
        for line in ("[]", "5", "null", '"a word"'):
            with self.subTest(line=line):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)
                self.one_game(PLAYER_SAYS=line, PLAYER_KTOKENS="7")
                self.assertEqual([json.loads(row)["type"] for row in log.read_text().splitlines()], ["result"])
                done = self.backup("save", "fire-average-0-r9a")
                self.assertEqual((done.returncode, done.stdout), (0, "fire-average-0-r9a saved\n"), done.stderr)

    def test_a_game_on_another_rom_than_it_began_with_says_both(self) -> None:
        name, old, new = "fire-average-0-r9a", hashlib.sha1(b"the ROM").hexdigest(), hashlib.sha1(b"a newer ROM").hexdigest()
        first = self.one_game()
        self.assertEqual((first["rom_sha1"], "rom_sha1_begun" in first, "rom_sha1_playing" in first), (old, False, False))
        shutil.rmtree(self.root / "agents/runs")  # another machine, with another build
        write(self.root / "app/pokeemerald.gba", "a newer ROM")
        self.backup("restore", name)
        line = f"{name}: began on ROM {old[:10]}, plays ROM {new[:10]}"
        for sessions in (2, 3):
            with self.subTest(sessions=sessions):
                done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", str(sessions))
                said = json.loads((self.root / "agents/runs" / name / "status.json").read_text())
                self.assertEqual([said[key] for key in ("rom_sha1", "rom_sha1_begun", "rom_sha1_playing")], ["unknown", old, new])
                self.assertEqual(json.loads((self.root / "agents/saved_runs" / name / "status.json").read_text()), said)
                self.assertIn(line + "\n", done.stdout)
                self.assertIn(f"## On another ROM than they began with (1)\n- {line}\n",
                              (self.root / "agents/results/agent_reports.md").read_text())
                (self.root / "agents/runs" / f"{name}.sessions/facts").unlink()  # then as put back once more

    def test_a_game_back_on_the_rom_it_began_with_is_still_listed(self) -> None:
        name, old = "fire-average-0-r9a", hashlib.sha1(b"the ROM").hexdigest()
        self.one_game()
        for sessions, rom in ((2, "a newer ROM"), (3, "the ROM")):  # there and back, as move_run.sh does
            write(self.root / "agents/runs" / name / "game.gba", rom)
            done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", str(sessions))
        line = f"{name}: began on ROM {old[:10]}, plays it again after another one"
        report = (self.root / "agents/results/agent_reports.md").read_text()
        self.assertIn(line + "\n", done.stdout)
        self.assertIn(f"## Back on the ROM they began with (1)\n- {line}\n", report)
        self.assertNotIn("## On another ROM", report)

    def test_a_rom_that_was_never_recorded_is_unknown(self) -> None:
        name, older = "fire-average-0-r9a", hashlib.sha1(b"an older ROM").hexdigest()
        run = self.root / "agents/runs" / name
        write(run / "game.gba", "an older ROM")
        write(run / "game.sav", "a save")
        write(run / "status.json", json.dumps({"state": "playing", "badges": 2, "trainers": 9, "playtime": 50, "progress_at": 0, "losses": {}}))
        said = self.one_game()  # a game from before the facts: played, not refused
        self.assertEqual(([said[key] for key in ("rom_sha1_begun", "rom_sha1_playing")], "rom_sha1" in said, len(self.started())),
                         (["unknown", older], False, 1))
        self.assertNotIn("On another ROM", (self.root / "agents/results/agent_reports.md").read_text())
        shutil.rmtree(self.root / "agents/runs")
        shutil.rmtree(self.root / "agents/saved_runs")
        said = self.one_game()
        write(run / "status.json", json.dumps({key: value for key, value in said.items() if key != "rom_sha1"}))  # and facts that name none
        (self.root / "agents/runs" / f"{name}.sessions/facts").unlink()
        write(run / "game.gba", "an older ROM")
        said = self.one_game(sessions=2)
        self.assertEqual([said[key] for key in ("rom_sha1", "rom_sha1_begun", "rom_sha1_playing")], ["unknown", "unknown", older])

    def test_under_a_job_a_game_on_another_rom_gets_no_session(self) -> None:
        job, other = hashlib.sha1(b"the ROM").hexdigest()[:10], hashlib.sha1(b"another ROM").hexdigest()[:10]
        under = {"JOB_ROM": hashlib.sha1(b"the ROM").hexdigest()}
        words = ("FIRE", "--tag", "r9a", "--starters", "0", "1", "--sessions")
        name, second = "fire-average-0-r9a", "fire-average-1-r9a"
        run = self.root / "agents/runs" / name
        self.assertEqual((self.launch(*words, "1", **under).returncode, len(self.started())), (0, 2))  # new games are played
        write(run / "game.gba", "another ROM")  # put on another build
        done = self.launch(*words, "2", **under)
        self.assertEqual((done.returncode, list(self.started())), (0, [second]), done.stdout + done.stderr)  # the other goes on
        last = done.stdout.splitlines()[-1]
        self.assertEqual(last[6:], f"{name}: NOT PLAYED under this job, it is on ROM {other}, the job's ROM is {job}: move it with "
                         f"`sh agents/players/move_run.sh {name}` while nobody plays it, or leave it out of the round")
        self.assertEqual(done.stdout.count(last), 2)  # when it was refused, and last
        done = self.launch(*words, "2")  # a start by hand plays it on, as before
        self.assertEqual((done.returncode, list(self.started())), (0, [name]), done.stdout + done.stderr)
        self.assertNotIn("NOT PLAYED", done.stdout)
        write(run / "game.gba", "the ROM")  # as move_run.sh leaves it: it began on the job's ROM
        done = self.launch(*words, "3", **under)
        self.assertEqual((done.returncode, sorted(self.started())), (0, [name, second]), done.stdout + done.stderr)
        self.assertNotIn("NOT PLAYED", done.stdout)
        write(run / "game.gba", "another ROM")
        write(run / "status.json", json.dumps({**json.loads((run / "status.json").read_text()), "state": "done"}))
        self.assertNotIn("NOT PLAYED", self.launch(*words, "4", **under).stdout)  # a game that is over gets no session anyway

    def test_under_a_job_the_refusal_is_said_again_when_another_game_raises(self) -> None:
        words = ("FIRE", "--tag", "r9a", "--starters", "0", "1", "--sessions")
        self.launch(*words, "1")
        write(self.root / "agents/runs/fire-average-0-r9a/game.gba", "another ROM")
        journal = self.root / "agents/runs/fire-average-1-r9a/journal.md"
        journal.unlink()
        journal.mkdir()  # the second game's session raises when it reads its notes
        done = self.launch(*words, "2", JOB_ROM=hashlib.sha1(b"the ROM").hexdigest())
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("IsADirectoryError", done.stderr)
        refused = [line for line in done.stdout.splitlines() if "fire-average-0-r9a: NOT PLAYED under this job" in line]
        self.assertEqual((len(refused), len(set(refused))), (2, 1), done.stdout)

    def test_under_a_job_a_restored_game_is_judged_by_its_record_too(self) -> None:
        """`restore` puts the built ROM beside a saved game, whatever that one was played on."""
        name, words = "fire-average-0-r9a", ("FIRE", "--tag", "r9a", "--starters", "0", "--sessions", "2")  # restore brings the first's log
        job, older = hashlib.sha1(b"the ROM").hexdigest(), hashlib.sha1(b"an older ROM").hexdigest()
        saved, kept = self.root / "agents/saved_runs" / name, self.root / "kept"
        self.one_game()
        said = {key: value for key, value in json.loads((saved / "status.json").read_text()).items() if not key.startswith("rom_sha1")}
        shutil.copytree(saved, kept)
        for record, named, alone in (({"rom_sha1": older}, older, False),
                                     ({"rom_sha1": "unknown", "rom_sha1_begun": older, "rom_sha1_playing": job}, older, False),
                                     ({"rom_sha1": "unknown", "rom_sha1_begun": job, "rom_sha1_playing": older}, older, False),
                                     ({"rom_sha1": job}, None, False), ({"rom_sha1": "unknown"}, None, True), ({}, None, True)):
            with self.subTest(record=record):
                shutil.rmtree(self.root / "agents/runs")
                shutil.rmtree(saved)
                shutil.copytree(kept, saved)  # as it was after its one session
                write(saved / "status.json", json.dumps({**said, **record}))
                self.assertEqual(self.backup("restore", name).stdout, f"{name} restored\n")
                done = self.launch(*words, JOB_ROM=job)
                self.assertEqual((done.returncode, len(self.started())), (0, 0 if named else 1), done.stdout + done.stderr)
                self.assertEqual("its game.gba alone is judged" in done.stdout, alone, done.stdout)
                if named:
                    self.assertEqual(done.stdout.splitlines()[-1][6:], f"{name}: NOT PLAYED under this job, its record names ROM {named[:10]}, "
                                     f"its game.gba is ROM {job[:10]}, the job's ROM is {job[:10]}: move_run.sh changes the copy and not that "
                                     "record, so it starts again as a new game under a new --tag, or is left out of the round")

    def test_under_a_job_a_game_with_no_recorded_rom_is_judged_by_its_copy(self) -> None:
        name, job = "fire-average-0-r9a", hashlib.sha1(b"the ROM").hexdigest()
        run, words = self.root / "agents/runs" / name, ("FIRE", "--tag", "r9a", "--starters", "0", "--sessions", "1")
        write(run / "game.gba", "an older ROM")  # a game from before the facts
        write(run / "game.sav", "a save")
        write(run / "status.json", json.dumps({"state": "playing", "badges": 2, "trainers": 9, "playtime": 50, "progress_at": 0, "losses": {}}))
        done = self.launch(*words, JOB_ROM=job)
        self.assertEqual((done.returncode, self.started()), (0, {}), done.stdout + done.stderr)
        self.assertIn(f"the job's ROM is {job[:10]} (no ROM of it is recorded, so its game.gba alone is judged): move it with",
                      done.stdout.splitlines()[-1])
        write(run / "game.gba", "the ROM")
        done = self.launch(*words, JOB_ROM=job)
        self.assertEqual((done.returncode, len(self.started())), (0, 1), done.stdout + done.stderr)
        self.assertIn(f"{name}: on the job's ROM {job[:10]} (no ROM of it is recorded, so its game.gba alone is judged)\n", done.stdout)

    def test_the_table_keeps_the_row_of_a_game_it_did_not_play(self) -> None:
        def rows() -> list[tuple[str, str]]:
            with open(self.root / "agents/results/playthrough_runs.csv") as table:
                return [(row["run"], row["sessions"]) for row in csv.DictReader(table)]

        words = ("--tag", "r9a", "--starters", "0", "1", "--sessions")
        self.launch("FIRE", *words, "1")
        self.launch("WATER", *words, "1")  # another type's start
        self.assertEqual([run for run, _ in rows()], ["fire-average-0-r9a", "fire-average-1-r9a", "water-average-0-r9a", "water-average-1-r9a"])
        with open(self.root / "agents/runs/fire-average-0-r9a.sessions/lock", "a") as held:  # another launcher plays it
            fcntl.flock(held, fcntl.LOCK_EX)
            done = self.launch("FIRE", *words, "2")
        self.assertIn("fire-average-0-r9a: skipped, another launcher plays it", done.stdout)
        self.assertEqual(rows(), [("fire-average-0-r9a", "1"), ("fire-average-1-r9a", "2"), ("water-average-0-r9a", "1"), ("water-average-1-r9a", "1")])

    def test_one_game_has_one_launcher(self) -> None:
        """A second launcher skips the game the first one plays, plays the other one, and reports only that. The first
        one's lock goes with it when it is killed, although its file stays."""
        players, lock = self.root / "players", self.root / "agents/runs/fire-average-0-r9a.sessions/lock"
        words = ("--model", "sonnet", "--levels", "average", "--tag", "r9a", "--sessions", "1")
        first = self.typed("FIRE", *words, "--starters", "0", wait=False, PLAYER_WAITS="1", PLAYER_KTOKENS="7")
        try:
            for _ in range(1000):
                if players.exists() and players.read_text().endswith("\n"):
                    break
                time.sleep(0.02)
            self.assertEqual(list(self.started()), ["fire-average-0-r9a"])
            second = self.typed("FIRE", *words[:-1], "9", "--starters", "0")
            self.assertEqual((second.returncode, second.stderr), (0, ""))
            self.assertRegex(second.stdout, r"\A\d\d:\d\d fire-average-0-r9a: skipped, another launcher plays it\n\Z")
            self.assertEqual((self.started(), self.logs()), ({}, 1))
            self.assertFalse((self.root / "agents/results").exists())  # it played nothing and reports nothing
            both = self.typed("FIRE", *words, "--starters", "0", "1", PLAYER_ENDS="done")
            self.assertEqual((both.returncode, list(self.started())), (0, ["fire-average-1-r9a"]), both.stdout + both.stderr)
            with open(self.root / "agents/results/playthrough_runs.csv") as table:
                self.assertEqual([row["run"] for row in csv.DictReader(table)], ["fire-average-1-r9a"])
        finally:
            first.kill()  # -9
            first.wait(30)
            write(self.root / "go", "")  # its player, left alone, ends by itself
        self.player_gone()
        self.assertTrue(lock.exists())
        third = self.typed("FIRE", *words[:-1], "2", "--starters", "0")
        self.assertEqual((third.returncode, list(self.started()), self.logs()), (0, ["fire-average-0-r9a"], 2), third.stdout + third.stderr)

    def test_a_start_by_hand_names_the_model_and_the_starters(self) -> None:
        model, starters = ("--model", "haiku"), ("--starters", "0")
        for words, named in (((), "--model and --starters"), (model, "--starters"), (starters, "--model"),
                             ((*starters, "--model", ""), "--model"), ((*starters, "--model", "none"), "--model")):
            with self.subTest(words=words):
                done = self.typed("FIRE", *words)
                self.assertEqual((done.returncode, done.stdout, done.stderr),
                                 (2, "", f"playthrough.py: a start must name {named}: there is no default\n"))
                for left in ("players", "agents/runs", "agents/results"):
                    self.assertFalse((self.root / left).exists(), left)
        done = self.typed("FIRE", "--check-draw", "--levels", "average", "--draw", self.draw()[0])
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))
        done = self.typed("--report", "FIRE")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertFalse((self.root / "players").exists())
        done = self.typed("FIRE", *model, *starters, "--levels", "average", "--sessions", "1")
        self.assertEqual((done.returncode, list(self.started())), (0, ["fire-average-0"]), done.stdout + done.stderr)

    def test_no_path_address_or_id_comes_in_by_the_environment(self) -> None:
        with mock.patch.object(sys, "path", [str(self.root / "agents/players"), *sys.path]), mock.patch.dict(sys.modules):
            sys.modules.pop("backup", None)
            one_line = runpy.run_path(str(self.root / "agents/players/playthrough.py"), run_name="launcher")["one_line"]
        for value, kept in (("", "unknown"), ("\n", "unknown"), ("/home/someone/work", "unknown"), ("C:\\Users\\x", "unknown"),
                            ("someone@host", "unknown"), ("session_01AbcdEfgh", "unknown"), ("cse_01AbcdEfgh", "unknown"),
                            ("run 0f8fad5b-d9cb-469f-a165-70867728950e", "unknown"), ("Zoé's  run\t#2", "Zos run2"),
                            ("fleet r9_a, slot-3.", "fleet r9_a slot-3."), ("x" * 200, "x" * 80),
                            ("SESSION_01ABCDEFGH", "unknown"), ("session-01AbcdEfgh", "unknown"), ("CSE-01AbcdEfgh", "unknown"),
                            ("se$ssion_01AbcdEfgh", "unknown"), ("x " * 37 + "session_01AbcdEfgh", "unknown"),
                            ("0F8FAD5B-D9CB-469F-A165-70867728950E", "unknown"), ("0f8fad5bd9cb469fa16570867728950e", "unknown"),
                            ("01AbcdEfghIjklMnopQrstUv", "unknown"), ("agent_01AbcdEfghIjklMnopQrstUv", "unknown"),
                            ("r9 session 2, 2026-12-30 run 01", "r9 session 2 2026-12-30 run 01")):
            with self.subTest(value=value):
                self.assertEqual(one_line(value), kept)

    def test_aggregate_reads_the_facts(self) -> None:
        spec = importlib.util.spec_from_file_location("aggregate_checked", REPO / "agents/orchestrator/aggregate.py")
        aggregate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(aggregate)
        self.assertEqual(aggregate.PER_GAME, FACTS)
        write(self.root / "agents/results/rounds/r9/round.json",
              json.dumps({"round": "r9", "games": {"r9a": ["fire-average-0-r9a"]}, "jobs": []}))
        for environment, unknown in (({"SLOT": "2", "SESSION_TITLE": "r9 fire"}, []), ({}, ["slot", "session_title"])):
            with self.subTest(environment=environment):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)  # a saved game alone starts nothing
                self.one_game(PLAYER_ENDS="done", **environment)
                made = aggregate.collect("r9", self.root)
                self.assertEqual((made["complete"], made["comparable"]), ("yes", "yes"))
                self.assertEqual([fact for fact in FACTS if made["games"][0][fact] == "unknown"], unknown)


# In place of `claude`, for a game's saves at its Badges: it does the steps of its session in moves.json, one after the
# other. {"badges": 1, ...} is what the tools write into status.json, {"save": FILE} the emulator writing game.sav,
# {"seen": FILE} waits for the launcher's look to keep a save of that name (and goes on without it after some seconds),
# {"run": COMMAND} is a person's command meanwhile.
BADGE_PLAYER = """#!{python}
import json, shutil, subprocess, sys, time
from pathlib import Path
server = json.loads(sys.argv[sys.argv.index("--mcp-config") + 1])["mcpServers"]["gba"]
root = Path(server["args"][-1]).parents[2]
run, moves = root / "agents/runs" / server["env"]["PLAY_RUN"], json.loads((root / "moves.json").read_text())
if not (run / "game.gba").exists():
    shutil.rmtree(run, ignore_errors=True)
    run.mkdir(parents=True)
    for end in ("gba", "map"):
        shutil.copy(root / "app" / ("pokeemerald." + end), run / ("game." + end))
said = {{"state": "playing", "type": "FIRE", "badges": 0, "trainers": 0, "playtime": 0, "progress_at": 0, "losses": {{}}}}
if (run / "status.json").exists():
    said = json.loads((run / "status.json").read_text())
for move in moves.pop(0):
    if "save" in move:
        shutil.copy(root / "saves" / move["save"], run / "game.new")  # in one step: a file half written has a test of its own
        (run / "game.new").replace(run / "game.sav")
    elif "seen" in move:
        for _ in range(250):
            if list((run / "badges").glob(move["seen"])):
                break
            time.sleep(0.02)
    elif "run" in move:
        subprocess.run(move["run"], check=True, stdout=subprocess.DEVNULL)
    else:
        said.update(move, playtime=said["playtime"] + 100)
        (run / "status.new").write_text(json.dumps(said))
        (run / "status.new").replace(run / "status.json")
(root / "moves.json").write_text(json.dumps(moves))
"""


def game_save(number: int, badges: int, played: int, before: int = 0, clock: bytes = b"") -> bytes:
    """A game.sav as the game writes it: save `number` in its slot, the one before it (with `before` Badges) in the other
    one, and mGBA's clock behind them. The places are those BadgeSaves.setUp puts into its made-up ROM."""
    slots = {}
    for count, held, seconds in ((number, badges, played), (number - 1, before, played - 1)):
        blocks = {sector: bytearray(0xFF4) for sector in range(14)}
        struct.pack_into("<HBB", blocks[0], 14, seconds // 3600, seconds // 60 % 60, seconds % 60)
        for flag in range(0x867, 0x867 + held):
            blocks[2][0x1320 - 0xF80 + flag // 8] |= 1 << flag % 8
        slots[count % 2] = b"".join(bytes(block) + struct.pack("<HHII", sector, 0, 0x08012025, count) for sector, block in blocks.items())
    return (slots[0] + slots[1]).ljust(0x20000, b"\xff") + clock.ljust(16, b"\0")


class BadgeSaves(Folder):
    """The saves the launcher keeps of a game, one from after each Badge: Launcher's made-up checkout with a player of its own."""
    NAME = "fire-average-0-r9a"
    typed, launch = Launcher.typed, Launcher.launch

    def setUp(self) -> None:
        super().setUp()
        for script in ("agents/players/playthrough.py", "agents/players/backup.py", "app/data/maps/Route101/scripts.inc"):
            copy(script, self.root)
        table = [0] * 36
        table[1], table[2], table[17] = 0x1320, 0x867, 14
        (self.root / "app/pokeemerald.gba").write_bytes(b"the ROM." + struct.pack("<36H", *table))
        write(self.root / "app/pokeemerald.map", "                0x08000008                gMonotypeHarnessInfo\n")
        write(self.root / "app/pokeemerald.elf", "")
        for name, text in (("claude", BADGE_PLAYER.format(python=sys.executable)), ("nm", "#!/bin/sh\n")):
            write(self.root / "bin" / name, text)
            (self.root / "bin" / name).chmod(0o755)
        self.run_folder, self.stored = self.root / "agents/runs" / self.NAME, self.root / "agents/saved_runs" / self.NAME
        self.rom = hashlib.sha1((self.root / "app/pokeemerald.gba").read_bytes()).hexdigest()
        (self.root / "saves").mkdir()

    def file(self, badges: int, played: int) -> str:
        return f"badge-{badges}_played-{played}_rom-{self.rom}.sav"

    def save(self, name: str, *words, **more) -> str:
        """The sha1 of the save now in saves/NAME: a comparison of the files themselves would print them."""
        data = game_save(*words, **more)
        (self.root / "saves" / name).write_bytes(data)
        return hashlib.sha1(data).hexdigest()

    def play(self, *sessions: list[dict], number: int = 0) -> str:
        """What the launcher said; number: the sessions in all, where the game had some before."""
        write(self.root / "moves.json", json.dumps(sessions))
        done = self.launch("FIRE", "--starters", "0", "--tag", "r9a", "--sessions", str(number or len(sessions)))
        self.assertEqual((done.returncode, done.stderr, json.loads((self.root / "moves.json").read_text())), (0, "", []), done.stdout)
        return done.stdout

    def backup(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, self.root / "agents/players/backup.py", *words], cwd=self.root, capture_output=True, text=True,
                              timeout=60, env={**os.environ, "PATH": f"{self.root / 'bin'}:/usr/bin:/bin"})

    def kept(self, game: Path = None) -> dict[str, str]:
        return {path.name: hashlib.sha1(path.read_bytes()).hexdigest() for path in ((game or self.run_folder) / "badges").glob("*") if path.name != "list.json"}

    def listed(self, game: Path = None) -> list[tuple]:
        path = (game or self.run_folder) / "badges/list.json"
        return [tuple(row.values()) for row in json.loads(path.read_text())] if path.exists() else []

    def three(self) -> dict[str, str]:
        """A game that wins three Badges in one session, and the saves that should be kept of it."""
        moves = [{"save": "0"}, {"badges": 0}]
        self.save("0", 1, 0, 50)
        want = {}
        for badge in (1, 2, 3):
            want[self.file(badge, 1000 * badge)] = self.save(str(badge), 2 * badge, badge, 1000 * badge, badge - 1)
            self.save(f"{badge}b", 2 * badge + 1, badge, 1000 * badge + 500, badge)  # the game is saved again before the next Badge
            moves += [{"badges": badge}, {"save": str(badge)}, {"seen": f"badge-{badge}_*"}, {"save": f"{badge}b"}]
        self.play(moves)
        return want

    def test_each_badge_leaves_a_save_and_none_is_written_over(self) -> None:
        want = self.three()
        self.assertEqual(self.kept(), want)
        rows = [(badge, self.file(badge, 1000 * badge), badge, 1000 * badge, self.rom) for badge in (1, 2, 3)]
        self.assertEqual(self.listed(), rows)
        self.assertEqual((self.kept(self.stored), self.listed(self.stored)), (want, rows))  # by the launcher's own backup
        times = {path: path.stat().st_mtime_ns for path in self.root.glob(f"agents/*/{self.NAME}/badges/*")}
        self.assertEqual(len(times), 8)
        self.save("later", 9, 3, 9000, 3)
        self.play([{"save": "later"}, {"badges": 3}], number=2)  # a second session, and a second launcher
        self.assertEqual({path: path.stat().st_mtime_ns for path in times}, times)
        self.assertEqual((self.kept(), self.kept(self.stored)), (want, want))

    def test_backup_stores_brings_back_and_leaves_them(self) -> None:
        want = self.three()
        rows = self.listed()
        for file in want:  # one that is stored already is not written again
            write(self.stored / "badges" / file, f"stored {file}")
        self.assertEqual(self.backup("save", self.NAME).stdout, f"{self.NAME} saved\n")
        self.assertEqual({file: (self.stored / "badges" / file).read_text() for file in self.kept(self.stored)}, {file: f"stored {file}" for file in want})
        shutil.rmtree(self.stored / "badges")
        self.backup("save", self.NAME)
        self.backup("prune", self.NAME)
        self.assertEqual((self.kept(self.stored), self.listed(self.stored)), (want, rows))
        shutil.rmtree(self.root / "agents/runs")
        self.assertEqual(self.backup("restore", self.NAME).stdout, f"{self.NAME} restored\n")
        self.assertEqual((self.kept(), self.listed()), (want, rows))
        want[self.file(4, 9000)] = self.save("4", 8, 4, 9000, 3)
        self.play([{"badges": 4}, {"save": "4"}], number=1)  # the restored game goes on
        self.assertEqual((self.kept(), self.kept(self.stored)), (want, want))

    def test_a_save_from_before_the_badge_is_not_taken_for_it(self) -> None:
        """mGBA writes the file without the game being saved (its clock, a snapshot loaded), and a game that goes back to its
        last save (restored) has a Badge in status.json that it must win again."""
        self.save("before", 4, 0, 900)
        self.save("clock", 4, 0, 900, clock=b"a later time")
        self.save("without", 5, 0, 950)
        self.play([{"save": "before"}, {"badges": 1}, {"save": "clock"}])
        self.assertEqual((self.kept(), self.listed()), ({}, [(1, None, None, None, None)]))  # also a game its job ends there
        self.assertEqual(self.listed(self.stored), self.listed())
        shutil.rmtree(self.root / "agents/runs")
        self.backup("restore", self.NAME)
        self.play([{"save": "without"}, {"badges": 1}], number=2)
        self.assertEqual((self.kept(), self.listed()), ({}, [(1, None, None, None, None)]))
        want = {self.file(1, 1100): self.save("after", 6, 1, 1100)}
        self.play([{"save": "after"}, {"badges": 1}], number=3)
        self.assertEqual(self.kept(), want)

    def test_two_badges_before_one_save_leave_one(self) -> None:
        want = {self.file(2, 2000): self.save("both", 5, 2, 2000)}
        self.play([{"badges": 1}, {"badges": 2}, {"save": "both"}, {"badges": 3}])
        self.assertEqual(self.kept(), want)
        both = (self.file(2, 2000), 2, 2000, self.rom)
        self.assertEqual(self.listed(), [(1, *both), (2, *both), (3, None, None, None, None)])

    def test_a_save_being_written_is_not_copied(self) -> None:
        """The emulator can stand still in the middle of one, between two calls of the player."""
        whole, new = self.save("new", 6, 2, 2000, 1), (self.root / "saves/new").read_bytes()
        size = 0x1000
        for name, data in {"half": new[:7 * size] + game_save(4, 0, 900)[7 * size:14 * size] + new[14 * size:],
                           "erased": new[:7 * size] + b"\xff" * size + new[8 * size:], "short": new[:20 * size], "empty": b""}.items():
            with self.subTest(name=name):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)
                (self.root / "saves" / name).write_bytes(data)
                self.play([{"save": name}, {"badges": 2}])
                self.assertEqual(self.kept(), {})
                self.play([{"save": "new"}], number=2)
                self.assertEqual(self.kept(), {self.file(2, 2000): whole})

    def test_a_game_begun_again_keeps_none_of_the_other(self) -> None:
        self.save("1", 5, 1, 1000)
        want = {self.file(1, 1200): self.save("2", 6, 1, 1200)}
        said = self.play([{"badges": 1, "type": "WATER"}, {"save": "1"}, {"seen": "badge-1_*"}], [{"badges": 1}, {"save": "2"}])
        self.assertIn("picked WATER, not FIRE; starting over", said)
        self.assertEqual((self.kept(), self.kept(self.stored)), (want, want))

    def test_a_copy_that_fails_ends_nothing(self) -> None:
        self.save("1", 5, 1, 1000)
        in_the_way = {"run": ["touch", str(self.run_folder / "badges")]}  # a file where the folder should be
        said = self.play([in_the_way, {"save": "1"}, {"badges": 1}], [{"badges": 1}])
        self.assertEqual(said.count("no save kept for its newest Badge so far: "), 1, said)
        self.assertIn(f"{self.NAME}: session 2 starts", said)
        self.assertTrue((self.stored / "game.sav").exists())
        (self.run_folder / "badges").unlink()
        shutil.rmtree(self.stored / "badges")
        write(self.stored / "badges", "")  # and one in the stored game
        self.assertIn(f"{self.NAME}: not every save of badges/ was copied: ", self.play([{"badges": 1}], number=3))
        self.assertEqual(list(self.kept()), [self.file(1, 1000)])

    def test_a_saved_game_without_a_state_is_not_written_over(self) -> None:
        self.save("1", 5, 1, 1000)
        self.play([{"badges": 1}, {"save": "1"}])
        for state in (None, "{}"):
            with self.subTest(state=state):
                (self.stored / "status.json").unlink(missing_ok=True)
                if state:
                    write(self.stored / "status.json", state)
                before = {path: path.read_bytes() for path in self.stored.rglob("*") if path.is_file()}
                done = self.backup("save", self.NAME)
                self.assertEqual((done.returncode, done.stdout), (1, f"{self.NAME} NOT saved, the saved game stays as it is: the saved game has "
                                                                  "no state in a status.json: nothing shows that this is the same game\n"), done.stderr)
                self.assertEqual({path: path.read_bytes() for path in self.stored.rglob("*") if path.is_file()}, before)

    def test_a_save_by_hand_in_the_first_session_does_not_stop_the_later_ones(self) -> None:
        self.save("1", 5, 0, 1000)
        by_hand = {"run": [sys.executable, str(self.root / "agents/players/backup.py"), "save", self.NAME]}
        for notes in ("", "- [0:05] a first note\n"):
            with self.subTest(notes=notes):
                shutil.rmtree(self.root / "agents/runs", ignore_errors=True)
                shutil.rmtree(self.root / "agents/saved_runs", ignore_errors=True)
                write(self.root / "notes", notes)
                self.assertNotIn("NOT backed up", self.play([{"badges": 0}, {"save": "1"}, {"run": ["cp", str(self.root / "notes"),
                                                            str(self.run_folder / "journal.md")]}, by_hand, {"badges": 0}]))
                self.assertIn("started", json.loads((self.stored / "status.json").read_text()))
        said = json.loads((self.stored / "status.json").read_text())
        del said["started"]
        for name, other in {"other notes": lambda: write(self.run_folder / "journal.md", "- [0:05] another game's note\n"),
                            "no notes to compare, and a Badge": lambda: ((self.stored / "journal.md").unlink(), said.update(badges=1))}.items():
            with self.subTest(name=name):
                other()
                write(self.stored / "status.json", json.dumps(said))
                write(self.run_folder / "status.json", json.dumps({**said, "started": "2026-12-31T00:00:00Z"}))
                done = self.backup("save", self.NAME)
                self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
                self.assertIn("did not begin at the same time", done.stdout)

    def test_a_report_in_the_copy_saved_by_hand_shows_which_game_it_is(self) -> None:
        said = {"state": "playing", "type": "FIRE", "badges": 0, "trainers": 0, "playtime": 100}
        for book in ("bugs.md", "hints.md"):
            for own, code in (("", 1), ("- another game's\n", 1), ("- the first\n- the second\n", 0)):
                with self.subTest(book=book, own=own):
                    for folder, text, state in ((self.stored, "- the first\n", said), (self.run_folder, own, {**said, "started": "2026-12-31T00:00:00Z"})):
                        shutil.rmtree(folder, ignore_errors=True)
                        write(folder / "game.sav", "a save")
                        write(folder / "status.json", json.dumps(state))
                        write(folder / book, text)
                    done = self.backup("save", self.NAME)
                    self.assertEqual(done.returncode, code, done.stdout + done.stderr)
                    self.assertEqual((self.stored / book).read_text(), "- the first\n" if code else own)

    def test_a_copy_cut_off_by_a_kill_is_not_beside_the_kept_saves(self) -> None:
        """Two processes that die in the middle of their copy: each leaves a file of its own, where git does not look."""
        copy("agents/.gitignore", self.root)
        git(self.root, "init", "-q")
        (self.run_folder / "badges").mkdir(parents=True)
        self.stored.mkdir(parents=True)
        script = ("import os, pathlib, sys; sys.path.insert(0, sys.argv[1]); import backup; "
                  "pathlib.Path.replace = lambda *_: os._exit(9); backup.put(backup.SAVED / sys.argv[2] / 'badges' / sys.argv[3], b'a save')")
        for _ in range(2):
            died = subprocess.run([sys.executable, "-B", "-c", script, str(self.root / "agents/players"), self.NAME, self.file(1, 1000)], timeout=60)
            self.assertEqual(died.returncode, 9)
        self.assertEqual(list((self.stored / "badges").iterdir()), [])
        self.assertEqual(len(list((self.root / "agents/runs").glob(".being-written-*"))), 2)
        self.assertNotIn("being-written", git(self.root, "status", "--porcelain", "--untracked-files=all"))

    def test_the_rounds_collector_reads_such_a_game(self) -> None:
        self.three()
        for file in ("journal.md", "battles.csv"):
            write(self.stored / file, "a line\n")
        spec = importlib.util.spec_from_file_location("aggregate_checked", REPO / "agents/orchestrator/aggregate.py")
        aggregate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(aggregate)
        with_them = aggregate.game(self.stored, self.NAME, {})
        self.assertEqual((with_them["badges"], with_them["files"]["missing"]), (3, []))
        shutil.rmtree(self.stored / "badges")
        self.assertEqual(aggregate.game(self.stored, self.NAME, {}), with_them)


class Keeper(Folder):
    """keep.sh in a made-up repository with a bare remote of its own, and stand-ins for pgrep, sleep and uv: no launcher,
    no wait and no player."""
    PATHS = ["agents/results/agent_reports.md", "agents/results/playthrough_runs.csv", "agents/saved_runs/fire-average-0-r9a/game.sav"]
    FAILED = "agents/results/backup-failed.log"
    MESSAGE = "Playtest: backup and reports of the running games\n\n"

    def setUp(self) -> None:
        super().setUp()
        self.repo, self.remote = self.root / "checkout", self.root / "origin.git"
        copy("agents/players/keep.sh", self.repo)
        copy("agents/.gitignore", self.repo)
        write(self.repo / self.PATHS[2], "a save")
        write(self.repo / "other.txt", "one")
        git(self.root, "init", "-q", "--bare", "origin.git")
        git(self.repo, "init", "-q", "-b", "master")
        git(self.repo, "remote", "add", "origin", str(self.remote))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "one", "--author=owner <o@o>")
        git(self.repo, "push", "-q", "origin", "master")
        git(self.repo, "checkout", "-q", "-b", "claude/r9")
        write(self.repo / "agents/results/batch.log", "started\n")
        for name, text in {"pgrep": "exit 0", "sleep": "exit 0",
                           "uv": "mkdir -p agents/results; echo reports > agents/results/agent_reports.md; "
                                 "echo row > agents/results/playthrough_runs.csv; echo the table"}.items():
            write(self.root / "bin" / name, f"#!/bin/sh\n{text}\n")
            (self.root / "bin" / name).chmod(0o755)

    def keep(self) -> subprocess.CompletedProcess:
        env = {**GIT_ENV, "PATH": f"{self.root / 'bin'}:{os.environ['PATH']}", "ROUNDS": "1"}
        for name in ("pgrep", "sleep", "uv"):
            self.assertEqual(shutil.which(name, path=env["PATH"]), str(self.root / "bin" / name))
        return subprocess.run(["sh", self.repo / "agents/players/keep.sh"], capture_output=True, text=True, env=env, timeout=60)

    def at(self, ref: str = "HEAD", folder: Path = None) -> str:
        return git(folder or self.repo, "rev-parse", ref).strip()

    def failed(self) -> str | None:
        path = self.repo / self.FAILED
        return path.read_text() if path.exists() else None

    def test_it_commits_the_backups_paths_and_nothing_else(self) -> None:
        write(self.repo / "other.txt", "two")
        write(self.repo / "agents/results/notes.md", "mine")
        git(self.repo, "add", "other.txt", "agents/results/notes.md")
        done = self.keep()
        self.assertEqual((done.returncode, done.stderr, self.failed()), (0, "", None), done.stdout)
        self.assertEqual(git(self.repo, "show", "--name-only", "--format=", "HEAD").split(), self.PATHS[:2])
        self.assertEqual(git(self.repo, "diff", "--cached", "--name-only").split(), ["agents/results/notes.md", "other.txt"])
        self.assertEqual(git(self.repo, "log", "-1", "--format=%an <%ae>%n%B"), "owner <o@o>\n" + self.MESSAGE)
        self.assertEqual(self.at("claude/r9", self.remote), self.at())
        write(self.repo / self.PATHS[2], "a later save")
        self.keep()
        self.assertEqual(git(self.repo, "show", "--name-only", "--format=", "HEAD").split(), self.PATHS[2:])
        self.assertEqual(done.stdout.splitlines(), ["the table", "started", "BATCH STILL RUNNING: start keep.sh again"])

    def test_it_pushes_neither_dev_nor_master_nor_from_no_branch(self) -> None:
        git(self.repo, "tag", "dev")  # a tag of the name: git then calls the branch heads/dev
        remote = git(self.remote, "for-each-ref")
        head = self.at()
        for name, words in (("master", ["checkout", "-q", "master"]), ("dev", ["checkout", "-q", "-B", "dev"]),
                            ("no branch", ["checkout", "-q", "--detach"])):
            with self.subTest(name=name):
                git(self.repo, *words)
                write(self.repo / self.PATHS[2], f"a save on {name}")
                done = self.keep()
                self.assertEqual((done.returncode, done.stdout), (1, "NO BACKUP: keep.sh commits and pushes a session's own "
                                 f"branch only, and this checkout is on {name}\n"), done.stderr)
                self.assertEqual((self.at(), git(self.remote, "for-each-ref")), (head, remote))
                self.assertEqual(git(self.repo, "diff", "--cached", "--name-only"), "")
                self.assertIn(f" {name}: no backup", self.failed())
                git(self.repo, "checkout", "-q", "--", self.PATHS[2])

    def assert_failed(self, done: subprocess.CompletedProcess, why: str) -> None:
        said = self.failed()
        self.assertRegex(said or "", rf"\A\d{{4}}-\d\d-\d\dT\d\d:\d\d:\d\dZ claude/r9: {why}[^\n]*\n\Z")
        self.assertEqual(done.stdout.splitlines()[-2:], [f"BACKUP FAILED ({self.FAILED}): {said.strip()}",
                                                         "BATCH STILL RUNNING: start keep.sh again"])
        self.assertNotIn("backup-failed", git(self.repo, "ls-files") + git(self.repo, "status", "--porcelain"))

    def test_a_backup_that_fails_is_said_until_one_works(self) -> None:
        for why, path, hook in (("git push failed: error: failed to push some refs to ", self.remote / "hooks/pre-receive", "exit 1"),
                                ("git commit failed: ", self.repo / ".git/hooks/pre-commit", "echo refused >&2; exit 1"),
                                ("git add failed: ", self.repo / ".git/index.lock", "")):
            with self.subTest(why=why):
                write(self.repo / self.PATHS[2], why)
                write(path, f"#!/bin/sh\n{hook}\n")
                path.chmod(0o755)
                self.assert_failed(self.keep(), why)
                path.unlink()
                done = self.keep()
                self.assertEqual((done.returncode, self.failed()), (0, None), done.stdout + done.stderr)
                self.assertNotIn("BACKUP FAILED", done.stdout)
                self.assertEqual(self.at("claude/r9", self.remote), self.at())
        self.remote.rename(self.root / "gone.git")
        self.assert_failed(self.keep(), "git push failed: ")


class BatchDraw(Folder):
    def test_a_draw_is_a_word_of_the_line_and_passed_on_whole(self) -> None:
        script = copy("agents/players/batch.sh", self.root)
        write(self.root / "bin/setsid", f'#!/bin/sh\nprintf "%s\\n" "$@" > "{self.root}/words"\nmv "{self.root}/words" "{self.root}/started"\n')
        write(self.root / "bin/pgrep", "#!/bin/sh\nexit 1\n")
        write(self.root / "bin/uv", "#!/bin/sh\nexit 0\n")  # the launcher's check of the draw: Launcher has the real one
        for name in ("setsid", "pgrep", "uv"):
            (self.root / "bin" / name).chmod(0o755)
        (self.root / "agents/results").mkdir(parents=True)
        write(self.root / "a draw *.json", "{}")
        env = {name: value for name, value in os.environ.items() if name not in (*Fleet.NAMES, "DRAW")}
        env.update(PATH=f"{self.root / 'bin'}:{os.environ['PATH']}", MODEL="haiku", STARTERS="0")
        run = lambda *words, **environment: subprocess.run(  # noqa: E731
            ["sh", script, *words], capture_output=True, text=True, timeout=30, env={**env, **environment})
        for word, why in (("DRAW=--report", "not a file in DRAW"), ("DRAW=no-such.json", "no such draw"),
                          ("DRAW=", "takes one word, DRAW=FILE"), ("TYPES=FIRE", "takes one word, DRAW=FILE")):
            with self.subTest(word=word):
                done = run(word)
                self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
                self.assertIn(why, done.stdout)
                self.assertFalse((self.root / "started").exists())
        start = "nohup uv run agents/players/playthrough.py ALL --levels average --starters 0 -j 4".split()
        rest = "--model haiku --effort high --tag high".split()
        for given, environment, words in (((), {}, []), (("DRAW=a draw *.json",), {}, ["--draw", "a draw *.json"]),
                                          ((), {"DRAW": "a draw *.json"}, []), ((), {"DRAW": "no-such.json"}, [])):
            with self.subTest(given=given, environment=environment):
                (self.root / "started").unlink(missing_ok=True)
                done = run(*given, **environment)
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertEqual("DRAW of the environment is not read" in done.stdout, bool(environment), done.stdout)
                for _ in range(200):  # the launcher's stand-in runs beside the script
                    if (self.root / "started").exists():
                        break
                    time.sleep(0.01)
                self.assertEqual((self.root / "started").read_text().splitlines(), [*start, *words, *rest])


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


class TagScreen:
    """A stand-in for `Game` on a tag battle's party screen, whose cursor moves as MonotypePartyTagStep does
    (app/src/monotype/party_grid.c): two columns, UP and DOWN past CANCEL below them, LEFT and RIGHT in a row, and
    nowhere where that row has no Pokémon. yours: how many you brought; your partner has three."""
    CANCEL = 7

    def __init__(self, start: int, yours: int = 3, column: int = 1):
        self.columns = ((0, 2, 3)[:yours], (1, 4, 5))  # the places, top down: yours, your partner's
        self.slot, self.column = start, column  # column: where CANCEL goes back to
        self.at, self.e = {"gPartyMenu": 0}, self

    def u8(self, address: int) -> int:
        return {8: 2 << 4, 9: self.slot}[address]  # the layout: PARTY_LAYOUT_MULTI; slotId

    def command(self, line: str) -> None:
        button = line.split()[1]
        if self.slot == self.CANCEL:
            if button in ("UP", "DOWN"):
                self.slot = self.columns[self.column][0 if button == "DOWN" else -1]
            return
        self.column = int(self.slot in self.columns[1])
        row = self.columns[self.column].index(self.slot)
        if button in ("UP", "DOWN"):
            row += 1 if button == "DOWN" else -1
            self.slot = self.columns[self.column][row] if 0 <= row < len(self.columns[self.column]) else self.CANCEL
        elif row < len(self.columns[not self.column]):
            self.slot = self.columns[not self.column][row]


class PartyCursor(unittest.TestCase):
    """The players' party_cursor (agents/mcp/play/menus.py) on a tag battle's screen (TLS-304)."""

    def test_a_tag_battles_cursor_reaches_your_cards_from_anywhere(self) -> None:
        with mock.patch.dict(sys.modules), mock.patch.object(sys, "path", [str(REPO / "agents/mcp"), *sys.path]):
            from play.menus import party_cursor
        for yours in (3, 2, 1):  # STEVEN lets you come with fewer: no card of yours beside some of your partner's
            places = (0, 2, 3)[:yours]
            for start in (1, 4, 5, TagScreen.CANCEL, *places):
                for target in places:
                    with self.subTest(yours=yours, start=start, target=target):
                        screen = TagScreen(start, yours)
                        self.assertTrue(party_cursor(screen, target), f"the cursor stopped at {screen.slot}")
                        self.assertEqual(screen.slot, target)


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


class BaseLines(Folder):
    """base_lines.py on a made-up map folder beside a made-up base folder."""

    def run_on(self, *words: str) -> subprocess.CompletedProcess:
        copy("agents/teams/base_lines.py", self.root)
        write(self.root / "app/data/maps/Town/scripts.inc",
              'Town_EventScript_Man::\n\tmsgbox Town_Text_Same, MSGBOX_NPC @ not Text_Comment\n\tmsgbox Town_Text_Changed\n'
              '\tmsgbox Town_Text_Rewrapped\n\tmsgbox Text_Shared\n\ttypeline LINE_TOWN\n\tend\n\n'
              'Town_Text_Same:\n\t.string "The sea is\\n"\n\t.string "calm.$"\n\n'
              'Town_Text_Changed:\n\t.string "A new POKéMON!$"\n\n'
              'Town_Text_Rewrapped:\n\t.string "Come back\\n"\n\t.string "soon.\\p"\n\t.string "Bye.$"\n')
        write(self.root / "app/data/scripts/shared.inc", 'Text_Shared::\n\t.string "A GREEN thing.$"\n')
        write(self.root / "app/data/text/match_call.inc", 'MatchCall_Text_Ours::\n\t.string "So gr\\n"\n\t.string "een.$"\n'
              'MatchCall_Text_Call::\n\t.string "All green\\n"\n\t.string "here.$"\n')
        write(self.root / "base/data/maps/Town/scripts.inc",
              'Town_Text_Same:\n\t.string "The sea is\\n"\n\t.string "calm.$"\n\n'
              'Town_Text_Changed:\n\t.string "A green POKéMON!$"\n\n'
              'Town_Text_Rewrapped:\n\t.string "Come\\n"\n\t.string "back soon.\\lBye.$"\n')
        write(self.root / "base/data/scripts/shared.inc", 'Text_Shared::\n\t.string "A GREEN thing.$"\n')
        write(self.root / "base/data/text/match_call.inc", 'MatchCall_Text_Call::\n\t.string "All green here.$"\n')
        return subprocess.run([sys.executable, "-I", "agents/teams/base_lines.py", *words], cwd=self.root,
                              capture_output=True, text=True, encoding="utf-8")

    def marks(self, said: str) -> dict[str, str]:
        return {label: mark.strip() for mark, label in re.findall(r"^(.*?)app/data/\S+:\d+  (\w+)$", said, re.M)}

    def test_emeralds_lines_and_the_hacks(self) -> None:
        done = self.run_on("Town", "--words", "green", "--base", "base")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.marks(done.stdout), {"Town_Text_Same": "Emerald's", "Town_Text_Changed": "the hack's",
                                                   "Town_Text_Rewrapped": "Emerald's", "Text_Shared": "Emerald's",
                                                   "MatchCall_Text_Call": "Emerald's"})
        self.assertIn("-- 3 texts: 2 Emerald's, 1 the hack's\n", done.stdout)
        self.assertIn("LINE_TOWN", done.stdout)
        self.assertIn("named by its scripts, written elsewhere\nEmerald's  app/data/scripts/shared.inc:1  Text_Shared\n",
                      done.stdout)  # --words finds it too: its mark alone does not show that the map's part is there
        self.assertNotIn("has no map", done.stdout)

    def test_a_map_the_base_does_not_have(self) -> None:
        write(self.root / "app/data/maps/NewCave/scripts.inc", 'NewCave_Text_Sign:\n\t.string "A cave.$"\n')
        done = self.run_on("NewCave", "--base", "base")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("the base project has no map NewCave: it is a new map of the hack\n", done.stdout)

    def test_no_base_marks_nothing(self) -> None:
        done = self.run_on("Town")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("cannot be told from the hack's", done.stdout)
        self.assertEqual(set(self.marks(done.stdout).values()), {""})
        self.assertIn("-- 3 texts\n", done.stdout)

    def test_a_folder_that_is_not_the_base_is_refused(self) -> None:
        for words in (("Town", "--base", "app/data"), ("Nowhere",), ()):
            done = self.run_on(*words)
            self.assertEqual((done.returncode, done.stdout), (2, ""), words)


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


class DocumentsSince(Folder):
    """docs_check.py --since on a made-up repository: which documents name what changed after a commit."""

    def base(self, pages: dict[str, str]) -> str:
        copy("tests/docs_check.py", self.root)
        for script in ("tools/run.py", "tools/sub/deep.py", "tools/still.py", "tools/gone.py"):
            write(self.root / script, "one\n")
        for page, text in pages.items():
            write(self.root / page, text)
        git(self.root, "init", "-q")
        return commit_all(self.root)

    def since(self, base: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "tests/docs_check.py", "--since", base], cwd=self.root, env=GIT_ENV,
                              capture_output=True, text=True)

    def listed(self, base: str) -> str:
        done = self.since(base)
        self.assertEqual((done.returncode, done.stderr), (0, ""), done.stdout)
        return done.stdout

    def test_the_page_that_names_the_changed_script(self) -> None:
        base = self.base({"one.md": "Title\n\nRun `python3 tools/run.py`.\n", "two.md": "Run `tools/still.py`.\n"})
        write(self.root / "tools/run.py", "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base), f"one.md:3: tools/run.py\n1 documents to read: they name what changed since {base}\n")
        self.assertEqual(git(self.root, "status", "--porcelain"), "")

    def test_a_page_that_names_a_folder(self) -> None:
        base = self.base({"one.md": "All of `tools/sub/` here.\n", "two.md": "`tools/other/`, and the word `tools`.\n"})
        write(self.root / "tools/sub/deep.py", "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base), f"one.md:1: tools/sub/\n1 documents to read: they name what changed since {base}\n")

    def test_the_ways_a_page_names_a_file(self) -> None:
        base = self.base({"tools/README.md": "`run.py` and\n[the other](sub/deep.py#top).\n\n"
                                             "```sh\npython3 tools/run.py:12\n```\nWas `gone.py`; `still.py` stays.\n"})
        write(self.root / "tools/run.py", "two\n")
        write(self.root / "tools/sub/deep.py", "two\n")
        (self.root / "tools/gone.py").unlink()
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1],
                         ["tools/README.md:1: tools/run.py", "tools/README.md:2: tools/sub/deep.py",
                          "tools/README.md:5: tools/run.py", "tools/README.md:7: tools/gone.py"])

    def test_a_name_at_the_root_and_beside_the_page(self) -> None:
        base = self.base({"tools/README.md": "`run.py`\n`still.py`\n", "run.py": "one\n", "still.py": "one\n"})
        write(self.root / "tools/run.py", "two\n")  # changed beside the page, not at the root
        write(self.root / "still.py", "two\n")  # and the other way round
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["tools/README.md:1: tools/run.py",
                                                               "tools/README.md:2: still.py"])

    def test_a_file_name_that_only_one_file_has(self) -> None:
        base = self.base({"one.md": "`deep.py` and `twice.py`\n", "a/twice.py": "one\n", "b/twice.py": "one\n"})
        write(self.root / "tools/sub/deep.py", "two\n")
        write(self.root / "a/twice.py", "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["one.md:1: tools/sub/deep.py"])

    def test_a_file_name_without_a_dot(self) -> None:
        base = self.base({"one.md": "The `keeper` script.\n```sh\nkeeper:12\n```\n",
                          "two.md": "`keeper -d x`, `bash keeper`, and the word keeper.\n", "tools/sub/keeper": "one\n"})
        write(self.root / "tools/sub/keeper", "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["one.md:1: tools/sub/keeper", "one.md:3: tools/sub/keeper"])

    def test_a_name_too_long_for_the_disk(self) -> None:
        long = "x" * 300
        base = self.base({"one.md": f"`tools/{long}/a.py`\n[a link]({long}.md)\n`tools/run.py`\n",
                          "two.md": "`tools/run.py`\n"})
        write(self.root / "tools/run.py", "two\n")
        commit_all(self.root)
        done = self.since(base)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.splitlines()[:-1], ["one.md:3: tools/run.py", "two.md:1: tools/run.py"])
        said = done.stderr.splitlines()
        self.assertEqual(len(said), 2, done.stderr)
        for line, number in zip(said, (1, 2)):
            self.assertIn(f"one.md:{number}: a name too long for the disk", line)

    def test_a_renamed_file(self) -> None:
        base = self.base({"one.md": "`tools/run.py`\n"})
        git(self.root, "mv", "tools/run.py", "tools/moved.py")
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["one.md:1: tools/run.py"])

    def test_a_top_folder_alone_and_the_order_of_pages(self) -> None:
        base = self.base({"a.md": "`agents/` and [all](agents/).\n", "b.md": "`agents/sim/`\n",
                          "c.md": "`agents/sim/`\n`agents/sim/x.py`\n", "agents/sim/x.py": "one\n"})
        write(self.root / "agents/sim/x.py", "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1],
                         ["c.md:1: agents/sim/", "c.md:2: agents/sim/x.py", "b.md:1: agents/sim/"])

    def test_a_path_written_from_inside_app(self) -> None:
        base = self.base({"docs/one.md": "`src/x.c` and `src/sub/`.\n```\nsrc/gone.c:12\n```\n",
                          "docs/two.md": "`src/still.c`, `src/x.h` and [a link](src/x.c).\n",
                          "app/src/x.c": "one\n", "app/src/still.c": "one\n", "app/src/gone.c": "one\n",
                          "app/src/sub/y.c": "one\n"})
        write(self.root / "app/src/x.c", "two\n")
        write(self.root / "app/src/sub/y.c", "two\n")
        (self.root / "app/src/gone.c").unlink()
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["docs/one.md:1: app/src/sub/", "docs/one.md:1: app/src/x.c",
                                                               "docs/one.md:3: app/src/gone.c"])

    def test_a_name_at_the_root_and_inside_app(self) -> None:
        base = self.base({"one.md": "`tools/run.py`\n`tools/still.py`\n", "app/tools/run.py": "one\n",
                          "app/tools/still.py": "one\n"})
        write(self.root / "app/tools/run.py", "two\n")  # changed inside app/, not at the root
        write(self.root / "tools/still.py", "two\n")  # and the other way round
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["one.md:1: app/tools/run.py", "one.md:2: tools/still.py"])

    def test_what_is_not_read_from_inside_app(self) -> None:
        base = self.base({"docs/one.md": "`data/`, `Makefile` and `../README.md`.\n", "docs/two.md": "`data/maps/`\n",
                          "README.md": "one\n", "app/README.md": "one\n", "Makefile": "one\n", "app/Makefile": "one\n",
                          "app/data/maps/m.inc": "one\n"})
        for changed in ("app/README.md", "app/Makefile", "app/data/maps/m.inc"):
            write(self.root / changed, "two\n")
        commit_all(self.root)
        self.assertEqual(self.listed(base).splitlines()[:-1], ["docs/two.md:1: app/data/maps/"])

    def test_a_reader_that_stops_early(self) -> None:
        base = self.base({"one.md": "`tools/run.py`\n"})
        write(self.root / "tools/run.py", "two\n")
        commit_all(self.root)
        # PYTHONUNBUFFERED writes at once, so the last flush is only tried without it, whatever this machine sets
        buffered = {name: value for name, value in GIT_ENV.items() if name != "PYTHONUNBUFFERED"}
        for lines in (1, 2000):  # the pipe breaks at the last flush, and in the middle of the list
            write(self.root / "one.md", "`tools/run.py`\n" * lines)
            for unbuffered, env in (("unset", buffered), ("set", dict(buffered, PYTHONUNBUFFERED="1"))):
                read, broken = os.pipe()
                os.close(read)  # nobody reads: the first write fails
                try:
                    done = subprocess.run([sys.executable, "tests/docs_check.py", "--since", base], cwd=self.root,
                                          env=env, stdout=broken, stderr=subprocess.PIPE, text=True)
                finally:
                    os.close(broken)
                self.assertEqual((done.returncode, done.stderr), (0, ""),
                                 f"{lines} lines, PYTHONUNBUFFERED {unbuffered}")

    def test_an_empty_base(self) -> None:
        self.base({"one.md": "`tools/run.py`\n"})
        done = self.since("")
        self.assertEqual((done.returncode, done.stdout), (2, ""), done.stderr)
        self.assertEqual(done.stderr.count("\n"), 1, done.stderr)
        self.assertIn("empty base", done.stderr)

    def test_a_base_that_git_does_not_know(self) -> None:
        self.base({"one.md": "`tools/run.py`\n"})
        done = self.since("no-such-commit")
        self.assertEqual((done.returncode, done.stdout), (2, ""), done.stderr)
        self.assertEqual(done.stderr.count("\n"), 1, done.stderr)
        self.assertIn("no-such-commit", done.stderr)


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

    def first_line(self, dev: str = "") -> str:
        """What the check says it compares with: `dev` is the made-up origin/dev's commit, or "" where there is none."""
        if dev:
            return f"compared with the audit's commit {self.base[:10]} and with origin/dev as last fetched, {dev[:10]}"
        return f"no origin/dev in this clone: compared with the audit's commit {self.base[:10]} only"

    def found(self, *lines: str, where: str = "in the working tree", dev: str = "") -> None:
        code, said = self.check()
        self.assertEqual(code, 1, said)
        self.assertEqual(said.splitlines()[:-1], [self.first_line(dev), *(f"{line} ({where})" for line in lines)])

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
        for name in self.REPORTS:  # each written from the new round's games alone: the other rounds' rows are gone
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

    def test_the_first_pass_s_brief_may_differ_and_no_file_beside_it(self) -> None:
        brief, beside = "agents/sim/calibration/MACHINE.md", "agents/sim/calibration/targets.json"
        write(self.repo / brief, "kept\n")
        write(self.repo / beside, "kept\n")
        before, self.base = self.base, commit_all(self.repo)
        write(self.script, self.script.read_text().replace(before, self.base))  # it stands in for the audit's commit
        write(self.repo / brief, "corrected\n")
        code, said = self.check()
        self.assertEqual(code, 0, said)
        self.assertIn("10 stored files", said)  # the brief and the file beside it are both held
        commit_all(self.repo)
        code, said = self.check()
        self.assertEqual(code, 0, said)
        for name in ("agents/results/sim.csv", "agents/saved_runs/run/game.sav", beside, "agents/sim/sim.py"):
            write(self.repo / name, "other\n")
        self.found("changed: agents/results/sim.csv", "changed: agents/saved_runs/run/game.sav", f"changed: {beside}",
                   "changed: agents/sim/sim.py")

    def test_the_list_of_what_may_differ_is_this_one(self) -> None:
        spec = importlib.util.spec_from_file_location("evidence_listed", self.script)  # the real script's ALLOWED
        checked = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checked)
        self.maxDiff = None
        self.assertEqual({path: entry[0] for path, entry in checked.ALLOWED.items()}, {
            "agents/results/rounds.md": "grows",
            "agents/results/gym_attempts.csv": "grows",
            "agents/results/playthrough_runs.csv": "grows",
            "agents/results/audit-dec30/ledger.md": "differs",
            "agents/results/audit-dec30/plan.md": "differs",
            "agents/results/audit-dec30/registry.md": "differs",
            "agents/results/audit-dec30/risks.md": "differs",
            "agents/results/audit-dec30/baseline/tests.md": "differs",
            "agents/sim/calibration/MACHINE.md": "differs",
        })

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

    MANIFEST = "agents/results/rounds/r9/manifest.json"  # stored after the audit's commit
    LATER = "agents/tickets/archive/BUG-002-b.md"  # closed after the audit's commit
    LATER_TEXT = "---\nstatus: done\n---\n## What\nit broke too\n\n## Log\n- fixed\n"

    def fetch_dev(self) -> str:
        """Commits what the made-up repository holds now and makes it the fetched origin/dev."""
        commit = commit_all(self.repo)
        git(self.repo, "update-ref", "refs/remotes/origin/dev", commit)
        return commit

    def made_up_dev(self) -> str:
        """A dev that holds more than the audit's commit: a later file, a later ticket and a row more in rounds.md."""
        write(self.repo / self.MANIFEST, '{"round": 9}\n')
        write(self.repo / self.LATER, self.LATER_TEXT)
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n| three |\n")
        return self.fetch_dev()

    def passes(self, dev: str = "") -> str:
        code, said = self.check()
        self.assertEqual(code, 0, said)
        self.assertEqual(said.splitlines()[0], self.first_line(dev))
        return said.splitlines()[-1]

    def test_dev_as_it_is(self) -> None:
        dev = self.made_up_dev()
        self.assertEqual(self.passes(dev),
                         f"8 stored files and 1 closed tickets against {self.base[:10]}, 9 stored files and 2 closed "
                         f"tickets against origin/dev {dev[:10]}, 0 later records: 0 changed or missing")

    def test_a_file_only_dev_holds_is_changed(self) -> None:
        dev = self.made_up_dev()
        write(self.repo / self.MANIFEST, '{"round": 10}\n')
        self.found(f"changed: {self.MANIFEST}", dev=dev)
        commit_all(self.repo)
        self.found(f"changed: {self.MANIFEST}", where="in the working tree and in the last commit", dev=dev)
        write(self.repo / self.MANIFEST, '{"round": 9}\n')  # put back on disk, the commit stays
        self.found(f"changed: {self.MANIFEST}", where="in the last commit", dev=dev)

    def test_a_file_only_dev_holds_is_deleted(self) -> None:
        dev = self.made_up_dev()
        (self.repo / self.MANIFEST).unlink()
        self.found(f"missing: {self.MANIFEST}", dev=dev)
        commit_all(self.repo)
        self.found(f"missing: {self.MANIFEST}", where="in the working tree and in the last commit", dev=dev)

    def test_a_link_and_a_mode_of_a_file_only_dev_holds(self) -> None:
        dev = self.made_up_dev()
        (self.repo / self.MANIFEST).chmod(0o755)
        self.found(f"mode changed (100644 to 100755): {self.MANIFEST}", dev=dev)
        shutil.move(self.repo / "agents/results/rounds", self.root / "moved")
        (self.repo / "agents/results/rounds").symlink_to(self.root / "moved")
        self.found("a link where a file was: agents/results/rounds", dev=dev)

    def test_a_ticket_closed_after_the_audit_loses_a_line(self) -> None:
        dev = self.made_up_dev()
        write(self.repo / self.LATER, self.LATER_TEXT.replace("- fixed\n", ""))
        self.found(f"text taken out or altered: {self.LATER}", dev=dev)
        (self.repo / self.LATER).unlink()
        self.found(f"missing: {self.LATER}", dev=dev)

    def test_dev_s_lines_stay_in_what_may_grow(self) -> None:
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\nit broke\n\n## Log\n- fixed\n- seen again\n")
        dev = self.made_up_dev()
        # every line of the audit's commit is there, the ones dev added since are not
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\nit broke\n\n## Log\n- fixed\n")
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n")
        self.found("lines taken out or altered: agents/results/rounds.md", f"text taken out or altered: {self.TICKET}",
                   dev=dev)

    def test_new_grown_and_allowed_files_pass_beside_dev(self) -> None:
        documents = [f"agents/results/audit-dec30/{name}"
                     for name in ("ledger.md", "plan.md", "registry.md", "risks.md", "baseline/tests.md")]
        other = "agents/results/audit-dec30/audit/engineering.json"
        for name in (*documents, other):
            write(self.repo / name, "as dev has it\n")
        dev = self.made_up_dev()
        write(self.repo / "agents/results/rounds/r10/manifest.json", "new\n")
        write(self.repo / "agents/tickets/archive/BUG-003-c.md", self.LATER_TEXT)
        write(self.repo / self.LATER, self.LATER_TEXT + "- seen again\n")
        write(self.repo / "agents/results/rounds.md", "| one |\n| two |\n| three |\n| four |\n")
        for name in documents:
            write(self.repo / name, "written on\n")
        self.passes(dev)
        commit_all(self.repo)
        self.passes(dev)
        write(self.repo / other, "rewritten\n")  # beside the documents, and not one of them
        self.found(f"changed: {other}", dev=dev)

    def test_dev_does_not_excuse_a_change_from_the_audit_s_commit(self) -> None:
        write(self.repo / "agents/results/sim.csv", "other\n")
        (self.repo / "agents/saved_runs/run/game.sav").unlink()
        write(self.repo / self.TICKET, "---\nstatus: done\n---\n## What\n")
        dev = self.made_up_dev()  # dev holds the faults too
        self.found("changed: agents/results/sim.csv", "missing: agents/saved_runs/run/game.sav",
                   f"text taken out or altered: {self.TICKET}", where="in the working tree and in the last commit", dev=dev)

    def test_without_origin_dev(self) -> None:
        self.made_up_dev()
        git(self.repo, "update-ref", "-d", "refs/remotes/origin/dev")
        git(self.repo, "tag", "origin/dev")  # a name like it is not the fetched dev
        write(self.repo / self.MANIFEST, '{"round": 10}\n')  # not in the audit's commit: not watched here
        self.assertEqual(self.passes(), f"8 stored files and 1 closed tickets against {self.base[:10]}, 0 later records: "
                                        "nothing differs from the audit's commit. Not compared with origin/dev, so the push "
                                        "gate does not count this run: `git fetch origin dev:refs/remotes/origin/dev` brings the "
                                        "comparison")
        write(self.repo / "agents/results/sim.csv", "other\n")
        self.found("changed: agents/results/sim.csv")

    def test_the_gate_counts_only_a_run_that_compared_with_dev(self) -> None:
        # the gate's own reading of a run, with the entry its own table has for this check
        spec = importlib.util.spec_from_file_location("pre_push_checked", REPO / "agents/orchestrator/pre_push.py")
        pre_push = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pre_push)
        check = pre_push.conf.load(REPO / pre_push.ROUTING)["checks"]["evidence"]

        def judged(code: int) -> str:
            run, said = self.check()
            self.assertEqual(run, code, said)
            return pre_push.judge(check, run, said)[0]

        dev = self.made_up_dev()
        git(self.repo, "update-ref", "-d", "refs/remotes/origin/dev")
        self.assertEqual(judged(0), "failed")  # nothing differs, and nothing was compared with dev
        self.assertNotRegex(self.check()[1], re.compile(check["pass"], re.M))
        write(self.repo / "agents/results/sim.csv", "other\n")
        self.assertEqual(judged(1), "failed")
        write(self.repo / "agents/results/sim.csv", "kept\n")
        git(self.repo, "update-ref", "refs/remotes/origin/dev", dev)
        self.assertEqual(judged(0), "passed")

    def test_the_command_the_check_names_brings_dev_into_a_clone_of_one_branch(self) -> None:
        dev = self.made_up_dev()
        git(self.repo, "branch", "dev")
        write(self.repo / "later", "later\n")
        commit_all(self.repo)  # the other branch holds all that dev holds, and a commit more
        shown = git(self.repo, "symbolic-ref", "--short", "HEAD").strip()
        clone = self.root / "clone"
        git(self.root, "clone", "-q", "--single-branch", "--branch", shown, self.repo.as_uri(), str(clone))

        def last_line(code: int) -> str:
            run, said = self.check(clone)
            self.assertEqual(run, code, said)
            return said.splitlines()[-1]

        def do_as_told(line: str) -> None:  # the command as the line prints it, between the backticks
            subprocess.run(re.search("`(git [^`]+)`", line)[1], shell=True, cwd=clone, env=GIT_ENV, check=True,
                           capture_output=True)

        def compared_with_dev() -> None:
            line = last_line(0)
            self.assertIn(f"against origin/dev {dev[:10]}", line)
            self.assertIn(": 0 changed or missing", line)  # the words the push gate reads a pass from

        line = last_line(0)
        self.assertIn("Not compared with origin/dev", line)
        do_as_told(line)
        compared_with_dev()
        ref = clone / ".git/refs/remotes/origin/dev"
        ref.write_text("garbage\n")
        line = last_line(3)
        self.assertIn("not run: ", line)
        ref.unlink()
        do_as_told(line)
        compared_with_dev()

    DEV = "refs/remotes/origin/dev"
    FETCH = "git fetch origin dev:refs/remotes/origin/dev"
    REFETCH = "git fetch --refetch origin dev:refs/remotes/origin/dev"
    THE_REF = f"the file {DEV} and its line in packed-refs, each if it is there"
    BELOW = f"each line of packed-refs for a name below {DEV}/ and the folder logs/{DEV}, each if it is there"
    FOLDER = f"the folder {DEV} with what it holds, {BELOW}"

    def not_run_line(self, why: str, remove: str = THE_REF, fetch: str = FETCH) -> str:
        return (f"not run: refs/remotes/origin/dev is there but cannot be read as a commit ({why}). Remove {remove} by "
                f"hand, in the clone's .git (a worktree uses the main checkout's), then `{fetch}`.")

    def not_run(self, why: str, remove: str = THE_REF, fetch: str = FETCH, folder: Path = None) -> str:
        code, said = self.check(folder)
        self.assertEqual(code, 3, said)
        self.assertEqual(said.splitlines(), [self.not_run_line(why, remove, fetch)])
        self.assertNotIn(": 0 changed or missing", said)  # the line the push gate reads a pass from
        return said

    def ref_to_spoil(self) -> Path:
        """A made-up dev with a file only it holds deleted. Returns the ref's file, to be written by hand, as a damaged
        or half-fetched clone has it: git update-ref writes none of these."""
        self.made_up_dev()
        (self.repo / self.MANIFEST).unlink()
        return self.repo / ".git/refs/remotes/origin/dev"

    def test_origin_dev_names_an_object_the_clone_lacks(self) -> None:
        ref = self.ref_to_spoil()
        for name in ("1" * 40, "0" * 40):
            with self.subTest(name=name):
                ref.write_text(f"{name}\n")
                self.not_run(f"the object it names, {name[:10]}, is not in this clone or is damaged",
                             f"{self.THE_REF}, and the file objects/{name[:2]}/{name[2:]} if it is there", self.REFETCH)

    def test_origin_dev_names_what_is_not_a_commit(self) -> None:
        ref = self.ref_to_spoil()
        for kind, path in (("blob", "agents/results/sim.csv"), ("tree", "agents/results")):
            with self.subTest(kind=kind):
                name = git(self.repo, "rev-parse", f"HEAD:{path}").strip()
                ref.write_text(f"{name}\n")
                self.not_run(f"it names a {kind}, {name[:10]}")

    def test_origin_dev_is_a_ref_git_cannot_read(self) -> None:
        ref = self.ref_to_spoil()
        for held in ("", "garbage\n", "ref: refs/remotes/origin/gone\n"):  # cut short, spoilt, dangling
            with self.subTest(held=held):
                ref.write_text(held)
                self.not_run("git cannot read the ref: it is broken, or points to nothing")
        ref.unlink()  # no ref at all: that alone goes on, and compares with the audit's commit
        self.passes()

    def tree_line(self, dev: str) -> str:
        return (f"not run: refs/remotes/origin/dev names {dev[:10]}, and a tree of that commit is not in this clone or is "
                f"damaged. Clone again, or try `{self.REFETCH}` (it brings a missing object, not a damaged one).")

    def test_a_tree_of_dev_s_commit_is_missing(self) -> None:
        dev = self.made_up_dev()
        git(self.repo, "reset", "-q", "--soft", self.base)  # HEAD keeps its own trees
        for name in (f"{dev}^{{tree}}", f"{dev}:agents/results/rounds/r9"):
            with self.subTest(name=name):
                tree = git(self.repo, "rev-parse", name).strip()
                held = self.repo / ".git/objects" / tree[:2] / tree[2:]
                kept = held.read_bytes()
                held.unlink()
                try:
                    code, said = self.check()
                    self.assertEqual(code, 3, said)
                    self.assertEqual(said.splitlines(), [self.tree_line(dev)])
                finally:
                    held.write_bytes(kept)

    def test_a_link_or_a_folder_where_origin_dev_should_be(self) -> None:
        ref = self.ref_to_spoil()
        ref.unlink()
        for held, make, why in (("a link to nowhere", lambda: ref.symlink_to(self.root / "gone"), "is a link to nowhere"),
                                ("a link loop", lambda: ref.symlink_to(ref.name), "is a link loop"),
                                ("a folder", ref.mkdir, "is a folder")):
            with self.subTest(held=held):
                make()
                try:
                    self.not_run(f"refs/remotes/origin/dev {why}", self.FOLDER if held == "a folder" else self.THE_REF)
                finally:
                    ref.rmdir() if held == "a folder" else ref.unlink()
        above = ref.parent
        above.rmdir()
        for held, make, why in (("a link to nowhere", lambda: above.symlink_to(self.root / "gone"), "is a link to nowhere"),
                                ("a link loop", lambda: above.symlink_to(above.name), "is a link loop"),
                                ("a file", lambda: above.write_text(""), "is a file where a folder should be")):
            with self.subTest(above=held):
                make()
                try:
                    self.not_run(f"refs/remotes/origin {why}", "refs/remotes/origin")
                finally:
                    above.unlink()
        self.passes()  # nothing left there

    def test_a_bad_line_for_origin_dev_in_packed_refs(self) -> None:
        dev = self.made_up_dev()
        git(self.repo, "pack-refs", "--all")
        self.passes(dev)  # a good line is read
        # HEAD's branch gets a file of its own again, so that it stays readable whatever packed-refs holds
        write(self.repo / ".git" / git(self.repo, "symbolic-ref", "HEAD").strip(), f"{dev}\n")
        (self.repo / self.MANIFEST).unlink()
        packed = self.repo / ".git/packed-refs"
        ref = "refs/remotes/origin/dev"
        good = packed.read_text()
        self.assertIn(f"{dev} {ref}\n", good)
        spoilt = [f"{dev}  {ref}\n", f"{dev} {ref} \n", f"{dev} {ref}\r\n", f"{dev}{ref}\n"]
        # damage right after the name, or right before it: what is left is no ref's name
        spoilt += [f"{dev} {ref}{end}\n" for end in ("\0", "\0\0\0", "\x01", "\x7f", ".", "/", ":", "~", ".lock")]
        spoilt += [f"{dev} {start}{ref}\n" for start in ("\0", "\x01", "/", ".", "x")]
        for line in spoilt:  # git passes over these
            with self.subTest(line=line):
                packed.write_bytes(good.replace(f"{dev} {ref}\n", line).encode())  # the other refs stay
                self.not_run("packed-refs has a line with its name, and git cannot read it", "that line of packed-refs")
        packed.unlink()
        packed.symlink_to(self.root / "gone")
        self.not_run("packed-refs is a link to nowhere", "packed-refs")

    def test_a_link_to_nowhere_seen_from_a_worktree(self) -> None:
        ref = self.ref_to_spoil()
        tree = self.root / "tree"
        git(self.repo, "worktree", "add", "-q", "--detach", str(tree))
        write(tree / "tests/evidence_check.py", self.script.read_text())
        ref.unlink()
        ref.symlink_to(self.root / "gone")
        code, said = self.check(tree)
        self.assertEqual(code, 3, said)
        self.assertIn("(refs/remotes/origin/dev is a link to nowhere)", said)

    def test_a_tag_of_that_name_is_not_the_fetched_dev(self) -> None:
        self.made_up_dev()
        git(self.repo, "update-ref", "-d", "refs/remotes/origin/dev")
        git(self.repo, "tag", "refs/remotes/origin/dev")  # refs/tags/refs/remotes/origin/dev
        git(self.repo, "branch", "refs/remotes/origin/dev")
        git(self.repo, "update-ref", "refs/remotes/origin/dev2", "HEAD")  # a name that only starts like it
        (self.repo / self.MANIFEST).unlink()  # only the tag and the branch hold it: not watched here
        self.passes()
        git(self.repo, "pack-refs", "--all")  # their lines in packed-refs are not lines for the ref
        self.passes()
        ref = self.repo / ".git/refs/remotes/origin/dev"
        for held in ("garbage\n", "ref: refs/remotes/origin/gone\n"):  # the tag is not taken in a broken ref's place
            with self.subTest(held=held):
                write(ref, held)
                self.not_run("git cannot read the ref: it is broken, or points to nothing")
        ref.unlink()
        git(self.repo, "update-ref", "refs/remotes/origin/dev/x", "HEAD")
        git(self.repo, "pack-refs", "--all")  # a branch below the name, packed, is not the ref either
        self.passes()

    # The advice of a line, in a clone of one branch, where a plain `git fetch origin` does not bring dev: what the
    # line says is removed by hand is removed here, then the command it prints is run.

    def clone_of_one_branch(self) -> tuple[Path, str]:
        """A clone of the made-up repository's one branch, a commit past its dev, with the objects in files of their
        own (a clone by path copies them so) and dev fetched. Returns (the clone, dev's commit)."""
        dev = self.made_up_dev()
        git(self.repo, "branch", "dev")
        write(self.repo / "later", "later\n")
        commit_all(self.repo)
        shown = git(self.repo, "symbolic-ref", "--short", "HEAD").strip()
        clone = self.root / "clone"
        git(self.root, "clone", "-q", "--single-branch", "--branch", shown, str(self.repo), str(clone))
        self.do_as_told(clone, f"`{self.FETCH}`")
        self.compared(clone, dev)
        return clone, dev

    def do_as_told(self, clone: Path, line: str) -> None:
        """Runs the fetch a line prints between backticks."""
        subprocess.run(re.search("`(git fetch [^`]+)`", line)[1], shell=True, cwd=clone, env=GIT_ENV, check=True,
                       capture_output=True)

    def compared(self, clone: Path, dev: str) -> None:
        code, said = self.check(clone)
        self.assertEqual(code, 0, said)
        self.assertIn(f"against origin/dev {dev[:10]}", said)
        self.assertIn(": 0 changed or missing", said)

    @staticmethod
    def object_of(clone: Path, name: str) -> Path:
        return clone / ".git/objects" / name[:2] / name[2:]

    def remove_below(self, clone: Path) -> None:
        packed = clone / ".git/packed-refs"
        if packed.exists():
            packed.write_text("".join(line for line in packed.read_text().splitlines(True) if f" {self.DEV}/" not in line))
        shutil.rmtree(clone / ".git/logs" / self.DEV, ignore_errors=True)

    def test_a_blob_the_check_has_to_compare_is_missing(self) -> None:
        clone, dev = self.clone_of_one_branch()
        # a file that may grow and a ticket with a line more, which are read; then a clone as it was checked out, where
        # dev's rounds.md is what the last commit holds and is read to be compared with the audit's
        for path, more in (("agents/results/rounds.md", "| four |\n"), (self.LATER, "- seen again\n"),
                           ("agents/results/rounds.md", "")):
            for held in (None, b"junk"):
                with self.subTest(path=path, more=more, held=held):
                    name = git(clone, "rev-parse", f"{dev}:{path}").strip()
                    before = (clone / path).read_text()
                    write(clone / path, before + more)
                    lost = self.object_of(clone, name)
                    lost.unlink()
                    if held:
                        lost.write_bytes(held)
                    code, said = self.check(clone)
                    self.assertEqual(code, 3, said)
                    self.assertEqual(said.splitlines(), [
                        f"not run: git cannot read {path} (blob {name[:10]}), which the check has to compare: the object "
                        f"is not in this clone or is damaged. Remove the file objects/{name[:2]}/{name[2:]} in the "
                        f"clone's .git if it is there, then `{self.REFETCH}`, or clone again. A fetch does not bring what "
                        "only this clone had."])
                    lost.unlink(missing_ok=True)
                    self.do_as_told(clone, said)
                    self.compared(clone, dev)
                    write(clone / path, before)

    def test_a_tree_of_dev_s_commit_comes_back_with_the_command_named(self) -> None:
        clone, dev = self.clone_of_one_branch()
        self.object_of(clone, git(clone, "rev-parse", f"{dev}:agents/results/rounds").strip()).unlink()
        git(clone, "reset", "-q", "--soft", "HEAD")
        code, said = self.check(clone)
        self.assertEqual((code, said.splitlines()), (3, [self.tree_line(dev)]))
        self.do_as_told(clone, said)
        self.compared(clone, dev)

    def check_within(self, folder: Path, seconds: int = 10) -> tuple[int, str]:
        """As `check`, with a time limit of its own: a check that waits fails this test, not the run."""
        run = subprocess.Popen([sys.executable, "tests/evidence_check.py"], cwd=folder, env=GIT_ENV, text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        try:
            said, errors = run.communicate(timeout=seconds)
        except subprocess.TimeoutExpired:
            os.killpg(run.pid, signal.SIGKILL)  # the git that waits goes with it
            run.communicate()
            self.fail(f"the check has not ended after {seconds} seconds")
        self.assertEqual(errors, "")
        return run.returncode, said

    def test_a_pipe_a_socket_or_a_device_where_origin_dev_should_be(self) -> None:
        clone, dev = self.clone_of_one_branch()
        ref, packed, pipe = clone / ".git" / self.DEV, clone / ".git/packed-refs", self.root / "pipe"
        os.mkfifo(pipe)
        for held, at, make, why in (
                ("a pipe", ref, lambda: os.mkfifo(ref), "is a named pipe"),
                ("a link to a pipe", ref, lambda: ref.symlink_to(pipe), "is a named pipe"),
                ("a socket", ref, lambda: os.mknod(ref, stat.S_IFSOCK | 0o600), "is a socket"),
                ("a device", ref, lambda: ref.symlink_to(os.devnull), "is a device"),
                ("a pipe for packed-refs", packed, lambda: os.mkfifo(packed), "is a named pipe")):
            with self.subTest(held=held):
                at.unlink(missing_ok=True)
                make()
                name = self.DEV if at == ref else "packed-refs"
                code, said = self.check_within(clone)
                self.assertEqual(code, 3, said)
                self.assertEqual(said.splitlines(),
                                 [self.not_run_line(f"{name} {why}", self.THE_REF if at == ref else "packed-refs")])
                at.unlink()
                self.do_as_told(clone, said)
                self.compared(clone, dev)

    def test_a_folder_where_origin_dev_should_be_is_removed_as_the_line_says(self) -> None:
        clone, dev = self.clone_of_one_branch()
        ref = clone / ".git" / self.DEV

        def below(pack: bool) -> None:
            git(clone, "update-ref", "-d", self.DEV)
            git(clone, "update-ref", f"{self.DEV}/x", "HEAD")
            if pack:
                git(clone, "pack-refs", "--all")
                ref.mkdir(exist_ok=True)

        def empty() -> None:
            ref.unlink()
            ref.mkdir()

        for held, make in (("a branch below it", lambda: below(False)), ("a packed one and a folder", lambda: below(True)),
                           ("an empty folder", empty)):
            with self.subTest(held=held):
                make()
                said = self.not_run(f"{self.DEV} is a folder", self.FOLDER, folder=clone)
                shutil.rmtree(ref)
                self.remove_below(clone)
                self.do_as_told(clone, said)
                self.compared(clone, dev)

    def test_a_packed_branch_below_origin_dev_is_named_with_the_command(self) -> None:
        clone, dev = self.clone_of_one_branch()
        git(clone, "update-ref", "-d", self.DEV)
        git(clone, "update-ref", f"{self.DEV}/x", "HEAD")
        git(clone, "pack-refs", "--all")  # no folder is left where the ref would be
        code, said = self.check(clone)
        self.assertEqual(code, 0, said)
        self.assertTrue(said.splitlines()[-1].endswith(f"brings the comparison, after you remove by hand {self.BELOW}"), said)
        self.remove_below(clone)
        self.do_as_told(clone, said)
        self.compared(clone, dev)

    def test_a_packed_refs_that_may_not_be_read_is_not_to_be_removed(self) -> None:
        self.made_up_dev()
        spec = importlib.util.spec_from_file_location("evidence_checked", self.script)
        checked = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checked)
        # stood in for: a run as root may read every file
        with mock.patch.object(Path, "read_bytes", side_effect=PermissionError(errno.EACCES, "Permission denied")):
            git(self.repo, "update-ref", "-d", self.DEV)
            why, remove = checked.in_its_place()
        self.assertEqual((why, remove), ("packed-refs: Permission denied", ""))
        self.assertTrue(checked.by_hand(remove).startswith("Put that right by hand, in the clone's .git "), checked.by_hand(remove))

    def test_the_advice_for_a_damaged_ref_works_where_it_is_printed(self) -> None:
        clone, dev = self.clone_of_one_branch()
        ref, packed = clone / ".git" / self.DEV, clone / ".git/packed-refs"

        def drop_ref() -> None:  # the file and the line in packed-refs, each if it is there
            ref.unlink(missing_ok=True)
            packed.write_text("".join(line for line in packed.read_text().splitlines(True) if self.DEV not in line))

        broken = "git cannot read the ref: it is broken, or points to nothing"
        ref.write_text("garbage\n")
        with self.subTest("a broken loose ref, which git update-ref -d refuses"):
            said = self.not_run(broken, folder=clone)
            self.assertNotEqual(subprocess.run(["git", "update-ref", "-d", self.DEV], cwd=clone, env=GIT_ENV,
                                               capture_output=True).returncode, 0)
            drop_ref()
            self.do_as_told(clone, said)
            self.compared(clone, dev)
        with self.subTest("a ref that names a blob"):
            name = git(clone, "rev-parse", "HEAD:later").strip()
            ref.write_text(f"{name}\n")
            said = self.not_run(f"it names a blob, {name[:10]}", folder=clone)
            drop_ref()
            self.do_as_told(clone, said)
            self.compared(clone, dev)
        for held in (None, b"junk"):  # dev's commit, which the clone's own branch has a later one of
            with self.subTest("dev's commit is lost", held=held):
                lost = self.object_of(clone, dev)
                lost.unlink()
                if held:
                    lost.write_bytes(held)
                said = self.not_run(f"the object it names, {dev[:10]}, is not in this clone or is damaged",
                                    f"{self.THE_REF}, and the file objects/{dev[:2]}/{dev[2:]} if it is there",
                                    self.REFETCH, folder=clone)
                drop_ref()
                lost.unlink(missing_ok=True)
                self.do_as_told(clone, said)
                self.compared(clone, dev)
        with self.subTest("a bad line of packed-refs"):
            git(clone, "pack-refs", "--all")
            packed.write_text(packed.read_text().replace(f"{dev} {self.DEV}\n", f"{dev}{self.DEV}\n"))
            said = self.not_run("packed-refs has a line with its name, and git cannot read it", "that line of packed-refs",
                                folder=clone)
            packed.write_text(packed.read_text().replace(f"{dev}{self.DEV}\n", ""))
            self.do_as_told(clone, said)
            self.compared(clone, dev)
        above = ref.parent
        with self.subTest("a file where the folder above should be"):
            shutil.rmtree(above)
            above.write_text("")
            said = self.not_run("refs/remotes/origin is a file where a folder should be", "refs/remotes/origin",
                                folder=clone)
            above.unlink()
            self.do_as_told(clone, said)
            self.compared(clone, dev)
        with self.subTest("packed-refs is a link to nowhere"):
            # HEAD's branch keeps a file of its own, so that it stays readable without packed-refs
            write(clone / ".git" / git(clone, "symbolic-ref", "HEAD").strip(), git(clone, "rev-parse", "HEAD"))
            drop_ref()
            packed.unlink()
            packed.symlink_to(self.root / "gone")
            said = self.not_run("packed-refs is a link to nowhere", "packed-refs", folder=clone)
            packed.unlink()
            self.do_as_told(clone, said)
            self.compared(clone, dev)

    # A file on disk that may not be read. The first three need a run that a file's permissions stop.

    def unreadable_line(self, path: str) -> str:
        return (f"not run: {path} on disk cannot be read (Permission denied), and the check has to compare it. Nothing was "
                "compared. Run the check again when the file, and each folder above it, can be read.")

    def not_read(self, taken: str, named: str) -> None:
        """With no right to `taken`, a file or folder of the made-up repository, the check is not run and names `named`."""
        path = self.repo / taken
        mode = path.stat().st_mode
        path.chmod(0)
        self.addCleanup(path.chmod, mode)
        try:
            os.listdir(path) if path.is_dir() else path.read_bytes()
        except PermissionError:
            code, said = self.check()
            self.assertEqual((code, said.splitlines()), (3, [self.unreadable_line(named)]))
        else:
            self.skipTest("this run may read every file, whatever its permissions (as root does)")

    def test_a_stored_file_that_may_not_be_read(self) -> None:
        self.not_read("agents/saved_runs/run/game.sav", "agents/saved_runs/run/game.sav")

    def test_a_closed_ticket_that_may_not_be_read(self) -> None:
        self.not_read(self.TICKET, self.TICKET)

    def test_a_saved_run_s_folder_that_may_not_be_read(self) -> None:
        self.not_read("agents/saved_runs/run", "agents/saved_runs/run/game.sav")

    def test_a_refused_read_is_not_run_also_where_every_file_can_be_read(self) -> None:
        """The disk's refusal stood in for, since the three tests above are skipped as root."""
        spec = importlib.util.spec_from_file_location("evidence_refused", self.script)
        checked = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checked)
        name = "agents/results/sim.csv"
        refused, real_git = checked.ROOT / name, checked.git

        def no_hash(*args: str, **more) -> bytes:  # as git ends when it may not open a file
            if args[0] == "hash-object":
                raise subprocess.CalledProcessError(128, args)
            return real_git(*args, **more)

        def refusing(method: str):
            real = getattr(Path, method)

            def call(path: Path):
                if path == refused:
                    raise PermissionError(errno.EACCES, "Permission denied")
                return real(path)
            return mock.patch.object(Path, method, call)

        # the file cannot be opened; then the look itself is refused, as below a folder that may not be entered
        for held, patches in (("the file", (mock.patch.object(checked, "git", no_hash), refusing("read_bytes"))),
                              ("the look", (refusing("is_symlink"),))):
            with self.subTest(held=held), contextlib.redirect_stdout(io.StringIO()) as out:
                for patch in patches:
                    patch.start()
                try:
                    code = checked.main()
                finally:
                    mock.patch.stopall()
                self.assertEqual((code, out.getvalue().splitlines()), (3, [self.unreadable_line(name)]))
        # git fails and no file is refused: that is not a file's fault, and it stays a failure
        with mock.patch.object(checked, "git", no_hash), self.assertRaises(subprocess.CalledProcessError):
            checked.main()

class AnimSheet(Folder):
    """anim_sheet.py's --before, with a stand-in for the emulator and one for Pillow (no game, and neither is needed): a
    picture is a file of JSON that says what was pasted where and what was written where."""

    MOVES = {"FLAMETHROWER": ("Flamethrower", "Move_FLAMETHROWER", 15)}

    def setUp(self) -> None:
        super().setUp()
        spec = importlib.util.spec_from_file_location("anim_sheet_checked", REPO / "tests/play/anim_sheet.py")
        self.script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.script)
        self.out, self.kept = self.root / "out", self.root / "before"
        self.asked = []  # everything the stand-in for the emulator was asked

    def pillow(self) -> types.SimpleNamespace:
        class Picture:
            def __init__(self, content: str = None, pasted: dict = None):
                self.content, self.pasted, self.said = content, pasted or {}, []

            def __enter__(self): return self
            def __exit__(self, *error): pass
            def convert(self, mode): return self
            def resize(self, size, how): return self
            def paste(self, picture, at): self.pasted["%d %d" % at] = picture.content
            def text(self, at, words, **how): self.said.append([*at, words])

            def crop(self, box):  # only a whole picture can be cut out, where one was pasted
                assert (box[2] - box[0], box[3] - box[1]) == (240, 160), box
                return Picture(self.pasted["%d %d" % box[:2]])

            def save(self, path, **how):
                write(Path(path), json.dumps({"content": self.content, "pasted": self.pasted, "said": self.said}))

        def opened(path):
            held = json.loads(Path(path).read_text())
            return Picture(held["content"], held["pasted"])

        return types.SimpleNamespace(Image=types.SimpleNamespace(new=lambda *how: Picture(), open=opened, NEAREST=0),
                                     ImageDraw=types.SimpleNamespace(Draw=lambda picture: picture),
                                     ImageFont=types.SimpleNamespace(load_default=lambda size: None))

    def run_it(self, *words: str, frames: int = 11, game: str = "old") -> tuple[int, str, str]:
        """One run for Flamethrower, on a game whose move takes `frames` frames and whose pictures read "`game` N".
        Returns the exit code, stdout and stderr."""
        test = self

        class Battle:
            def __init__(battle, player, foe, side):
                test.asked.append("launch")
                battle.script_frame, battle.emu = 6, mock.MagicMock()
                battle.shot_every = test.script.GIF_STEP

            def record(battle, move, name, pp):
                test.asked.append(move)
                shots = []
                for frame in range(frames):
                    shots.append(None if frame % battle.shot_every else test.root / f"frames/{frame:04d}.png")
                    if shots[-1]:
                        write(shots[-1], json.dumps({"content": f"{game} {frame}", "pasted": {}}))
                return shots, ""

        story_check = types.SimpleNamespace(SPECIES_IDS={"DRAGONITE": 1, "AMPHAROS": 2, "SNORLAX": 3})
        said, complained = io.StringIO(), io.StringIO()
        with mock.patch.object(self.script, "Battle", Battle), mock.patch.object(self.script, "REPO", self.root), \
                mock.patch.object(self.script, "move_table", return_value=self.MOVES), \
                mock.patch.dict(sys.modules, {"PIL": self.pillow(), "story_check": story_check}), \
                mock.patch.object(sys, "argv", ["anim_sheet.py", "Flamethrower", "--out", str(self.out), *words]), \
                mock.patch.object(sys, "path", list(sys.path)), \
                contextlib.redirect_stdout(said), contextlib.redirect_stderr(complained), \
                self.assertRaises(SystemExit) as end:
            self.script.main()
        return end.exception.code, said.getvalue(), complained.getvalue()

    def done(self, *words: str, **game) -> str:
        code, said, complained = self.run_it(*words, **game)
        self.assertEqual((code, complained), (0, ""), said)
        return said

    def files(self, folder: Path) -> dict[str, bytes]:
        return {path.name: path.read_bytes() for path in folder.iterdir()} if folder.exists() else {}

    def pictures(self, sheet: Path) -> list[tuple[str, str]]:
        """Each number on a sheet and the picture under it (None: an empty place). The titles are left out."""
        held = json.loads(sheet.read_text())
        return [(words, held["pasted"].get(f"{x} {y + 14}")) for x, y, words in held["said"] if y >= 26]

    def test_without_the_option_nothing_is_new(self) -> None:
        line = (f"Flamethrower: 11 frames, 0.2 s, animation from frame 6, {self.out / 'flamethrower.png'} "
                f"{self.out / 'flamethrower.gif'}")
        self.assertEqual(self.done(), line + "\n")
        plain = self.files(self.out)
        self.assertEqual(sorted(plain), ["flamethrower.gif", "flamethrower.png"])
        self.assertEqual(sorted(path.name for path in self.root.iterdir()), ["frames", "out"])
        # and the option changes neither file, only adds to the line
        said = self.done("--before", str(self.kept))
        self.assertEqual(said, f"{line}, before kept: {self.kept / 'flamethrower-before.png'}\n")
        self.assertEqual(self.files(self.out), plain)

    def test_two_runs_leave_a_before_an_after_and_a_sheet_of_both(self) -> None:
        self.done("--before", str(self.kept))
        before = self.files(self.kept)
        self.assertEqual(sorted(before), [f"flamethrower-before.{kind}" for kind in ("gif", "json", "png")])
        self.assertEqual(before["flamethrower-before.png"], self.files(self.out)["flamethrower.png"])
        self.assertNotIn("flamethrower-compare.png", self.files(self.out))

        said = self.done("--before", str(self.kept), frames=19, game="new")  # the move got longer
        compare = self.out / "flamethrower-compare.png"
        self.assertIn(f", compare: {compare} (before: {self.kept / 'flamethrower-before.png'})", said)
        self.assertEqual(self.files(self.kept), before)
        self.assertEqual(sorted(self.files(self.out)),
                         ["flamethrower-compare.png", "flamethrower.gif", "flamethrower.png"])
        self.assertEqual(self.pictures(self.out / "flamethrower.png")[-1], ("18", "new 18"))
        self.assertEqual(self.pictures(compare), [
            ("before 0", "old 0"), ("after 0", "new 0"), ("before 4", "old 4"), ("after 4", "new 4"),
            ("before 8", "old 8"), ("after 8", "new 8"), ("before: ended at 10", None), ("after 12", "new 12"),
            ("before: ended at 10", None), ("after 16", "new 16"), ("before 10 (last)", "old 10"),
            ("after 18 (last)", "new 18")])
        titles = [words for x, y, words in json.loads(compare.read_text())["said"][:2]]
        self.assertRegex(titles[0], "^before: Flamethrower .* 11 frames")
        self.assertRegex(titles[1], "^after: Flamethrower .* 19 frames")
        self.assertEqual(self.asked, ["launch", "FLAMETHROWER"] * 2)

    def test_a_before_is_replaced_only_on_request(self) -> None:
        self.done("--before", str(self.kept))
        before = self.files(self.kept)
        for game in ("new", "newer"):
            self.done("--before", str(self.kept), game=game)
        self.assertEqual(self.files(self.kept), before)
        self.assertEqual(self.pictures(self.out / "flamethrower-compare.png")[:2],
                         [("before 0", "old 0"), ("after 0", "newer 0")])
        # the other side has a "before" of its own
        self.assertIn("before kept", self.done("--before", str(self.kept), "--side", "foe", game="foe"))
        self.assertEqual({name: held for name, held in self.files(self.kept).items() if "-foe" not in name}, before)

        said = self.done("--before", str(self.kept), "--replace-before", game="newest")
        self.assertIn("before kept", said)
        self.assertNotIn("flamethrower-compare.png", self.files(self.out))  # it showed the one that is gone
        self.done("--before", str(self.kept), game="last")
        self.assertEqual(self.pictures(self.out / "flamethrower-compare.png")[:2],
                         [("before 0", "newest 0"), ("after 0", "last 0")])

    def test_what_cannot_be_compared_is_refused_before_the_emulator(self) -> None:
        self.done("--before", str(self.kept))
        before, written = self.files(self.kept), self.files(self.out)
        write(self.root / "a-file", "")
        evidence = self.root / "agents/results/anim"
        self.asked.clear()
        for why, words in (("was made with --step 4", ("--before", str(self.kept), "--step", "2")),
                           ("was made with --user DRAGONITE", ("--before", str(self.kept), "--user", "SNORLAX")),
                           ("stored evidence", ("--before", str(evidence), "--replace-before")),
                           ("is not a folder", ("--before", str(self.root / "a-file"))),
                           ("needs --before", ("--replace-before",))):
            with self.subTest(why):
                code, said, complained = self.run_it(*words, game="new")
                self.assertEqual((code, said), (2, ""))
                self.assertIn(why, complained)
        self.assertEqual((self.files(self.kept), self.files(self.out)), (before, written))
        self.assertFalse(evidence.exists())
        (self.kept / "flamethrower-before.json").unlink()  # half a "before": not compared with, and not overwritten
        code, said, complained = self.run_it("--before", str(self.kept), game="new")
        self.assertEqual(code, 2, said)
        self.assertIn("are not both whole", complained)
        self.assertEqual(self.files(self.kept)["flamethrower-before.png"], before["flamethrower-before.png"])
        self.assertEqual(self.asked, [])

    def test_a_before_that_cannot_be_read_is_refused_before_the_emulator(self) -> None:
        self.done("--before", str(self.kept))
        whole, written = self.files(self.kept), self.files(self.out)
        self.asked.clear()
        notes = json.loads(whole["flamethrower-before.json"])
        for kind in ("png", "gif", "json"):
            name = f"flamethrower-before.{kind}"
            damaged = [None, b"", whole[name][:len(whole[name]) // 2], b"some text"]  # None: the file is gone
            if kind == "json":
                damaged += [json.dumps(held).encode() for held in (
                    [1], {**notes, "frames": "11"}, {key: value for key, value in notes.items() if key != "step"})]
            for content in damaged:
                with self.subTest(kind, content=content and content[:20]):
                    (self.kept / name).unlink() if content is None else (self.kept / name).write_bytes(content)
                    try:
                        code, said, complained = self.run_it("--before", str(self.kept), game="new")
                    finally:
                        (self.kept / name).write_bytes(whole[name])
                    self.assertEqual((code, said), (2, ""))
                    error = complained.splitlines()[-1]
                    self.assertIn(str(self.kept / name), error)
                    self.assertIn("--replace-before", error)
        self.assertEqual((self.asked, self.files(self.out)), ([], written))
        (self.kept / "flamethrower-before.png").write_bytes(b"")  # and the word it gives does keep a new one
        self.assertIn("before kept", self.done("--before", str(self.kept), "--replace-before"))
        self.assertEqual(self.files(self.kept), whole)

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "Pillow is not installed")
    def test_no_picture_that_is_cut_short_passes_with_the_real_pillow(self) -> None:
        from PIL import Image

        kept = self.root / "flamethrower-before"
        sheet, gif = kept.with_suffix(".png"), kept.with_suffix(".gif")
        pictures = [Image.new("RGB", (48, 32), (60 * i, 9, 9)) for i in range(4)]
        pictures[0].save(sheet)
        pictures[0].save(gif, save_all=True, append_images=pictures[1:], duration=30)
        write(kept.with_suffix(".json"), json.dumps({"step": 4, "frames": 7, "title": "t"}))
        self.assertEqual(self.script.unfit_before(kept, {"step": 4}), "")
        for path, cuts in ((sheet, lambda data: (len(data) // 2,)),
                           # the second: cut between two frames, which Pillow reads as a shorter GIF
                           (gif, lambda data: (len(data) // 2, data.rindex(b"\x21\xf9\x04")))):
            data = path.read_bytes()
            for cut in cuts(data):
                with self.subTest(path.suffix, cut=cut):
                    path.write_bytes(data[:cut])
                    self.assertIn(f"{path} is missing or cannot be read", self.script.unfit_before(kept, {"step": 4}))
            path.write_bytes(data)

    def test_the_comparison_draws_no_column_twice(self) -> None:
        def columns(*frames):
            return [(f"{word} {frame}", f"{game} {frame}") for frame in frames
                    for word, game in (("before", "old"), ("after", "new"))]

        def last(then, now):
            return [(f"before {then} (last)", f"old {then}"), (f"after {now} (last)", f"new {now}")]

        # every run's last frame is one that the step shows anyway
        for then, now, expected in ((9, 9, columns(0, 4) + last(8, 8)),
                                    (9, 13, columns(0, 4, 8) + last(8, 12)),
                                    (13, 9, columns(0, 4, 8) + last(12, 8))):
            with self.subTest(before=then, after=now):
                self.done("--before", str(self.kept), "--replace-before", frames=then)
                self.done("--before", str(self.kept), frames=now, game="new")
                self.assertEqual(self.pictures(self.out / "flamethrower-compare.png"), expected)

    def test_a_move_named_twice_is_played_once_with_before(self) -> None:
        # the second name stands after the options here, so the parser is told to read it as it reads two names in a row
        with mock.patch.object(argparse.ArgumentParser, "parse_args", argparse.ArgumentParser.parse_intermixed_args):
            said = self.done("--before", str(self.kept), "FLAMETHROWER")
            self.assertEqual(self.asked, ["launch", "FLAMETHROWER"])
            self.assertEqual((said.count("\n"), said.count("before kept")), (1, 1), said)
            self.assertNotIn("flamethrower-compare.png", self.files(self.out))  # not a run beside itself
            self.asked.clear()
            self.done("FLAMETHROWER")  # without --before, as ever
            self.assertEqual(self.asked, ["launch", "FLAMETHROWER", "FLAMETHROWER"])

    def test_a_before_that_names_no_folder_is_refused_in_one_line(self) -> None:
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.root)  # an empty name is the current folder: not the repository's, should one be taken
        write(self.root / "a-file", "")
        for folder, why in (("", "the folder's name is empty"), (" ", "the folder's name is empty"),
                            (str(self.root / "a-file/before"), "cannot be made (Not a directory)")):
            with self.subTest(folder=folder):
                code, said, complained = self.run_it("--before", folder)
                self.assertEqual((code, said), (2, ""))
                self.assertIn(why, complained.splitlines()[-1])
        self.assertEqual((self.asked, sorted(path.name for path in self.root.iterdir())), ([], ["a-file"]))


# The simulator's file ends with a bare `main()`, so whoever imports it starts the simulator. The check reads the
# tracked Python files and runs none of them. Text in a string is only text, unless the file hands it to Python to run:
# to exec, eval or compile, or as the word after "-c" in a list of words. Such text is read as code like the file,
# without the indent all its lines share; an f-string or a text added up with `+` is also read in one piece, with `_` for
# each value that goes in. A text that is no Python that way is read once more with `_` in each blank of `%` or .format.
#
# What it cannot see: a module's name or a path put together at run time, or one that comes through an attribute, a
# loop, a comprehension, a function's argument or return, or another module's constant; a loader called by another name,
# and __import__'s `fromlist`; code a shell script gives to Python, or that reaches it on its standard input or in a
# command written as one string; code that is Python only with its blanks filled (a blank that stands for a whole
# statement, a part of a word, an indent, or a piece of the code that a name holds); a file that git does not track, or
# one under app/.
# It takes any other file of the name sim.py, loaded by its path, for the simulator's.
SIMULATOR_PATH = re.compile(r"(^|/)sim\.py$")
# the calls that load a module: the place and the keyword of the argument that says which
LOADS_BY_PATH = {"spec_from_file_location": (1, "location"), "SourceFileLoader": (1, "path"), "run_path": (0, "path_name")}
LOADS_BY_NAME = {"import_module": (0, "name"), "__import__": (0, "name"), "run_module": (0, "mod_name"),
                 "find_spec": (0, "name")}
SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)
# a blank of `%` or .format, and the signs those two write twice for one of its own
BLANK = re.compile(r"\{\{|\}\}|%%|\{[^{}\n]*\}|%(\([^()\n]*\))?[-#0+]*[\d.*]*[sradif]")


class Clip(Folder):
    """clip.py's words and its joining of pictures and sound, with stand-ins for the emulator and ffmpeg."""

    MOVES = {"SLASH": ("Slash", "Move_SLASH", 20), "SPLASH": ("Splash", "Move_SPLASH", 40),
             "ICY_WIND": ("Icy Wind", "Move_ICY_WIND", 15)}

    def setUp(self) -> None:
        super().setUp()
        with mock.patch.object(sys, "path", [str(REPO / "tests/play"), *sys.path]), mock.patch.dict(sys.modules):
            spec = importlib.util.spec_from_file_location("clip_checked", REPO / "tests/play/clip.py")
            self.script = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.script)
        self.filmed = []

    def run_it(self, *words: str) -> tuple[int, str]:
        def film(turns, player, foe, folder, out):
            battle = self.script.anim_sheet.Battle
            self.filmed.append((turns, player, foe, out, battle.fast, battle.item, battle.hp))
            return "the line", True

        stubs = {"story_check": types.SimpleNamespace(SPECIES_IDS={"DRAGONITE": 1, "AMPHAROS": 2, "FARFETCHD": 3}),
                 "play": types.ModuleType("play"), "play.common": types.SimpleNamespace(ITEM_IDS={"LEEK": 393})}
        complained = io.StringIO()
        with mock.patch.object(self.script, "film", film), mock.patch.object(self.script, "REPO", self.root), \
                mock.patch.object(self.script.anim_sheet, "move_table", return_value=self.MOVES), \
                mock.patch.dict(sys.modules, stubs), mock.patch.object(sys, "path", list(sys.path)), \
                mock.patch.object(sys, "argv", ["clip.py", *words]), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(complained), \
                self.assertRaises(SystemExit) as end:
            self.script.main()
        return end.exception.code, complained.getvalue()

    def test_the_words_become_turns_and_options(self) -> None:
        self.assertEqual(self.run_it("Slash", "icy wind/SLASH", "--user", "Farfetchd", "--item", "leek", "--fast",
                                     "--hp", "500"), (0, ""))
        out = self.root / "tests/play/results/clips/slash-icy_wind-fast.mp4"
        self.assertEqual(self.filmed, [([("SLASH", "SPLASH"), ("ICY_WIND", "SLASH")], "FARFETCHD", "AMPHAROS", out,
                                        True, 393, 500)])
        self.assertEqual(self.run_it("Slash", "--out", str(self.root / "a.mp4")), (0, ""))
        self.assertEqual(self.filmed[-1][3:], (self.root / "a.mp4", False, 0, 0))

    def test_a_wrong_word_stops_it_before_the_emulator(self) -> None:
        for words, said in ((("Slosh",), "no such move: Slosh"), (("Slash/Slosh",), "no such move: Slosh"),
                            (("Slash", "--user", "Nobody"), "no such species: NOBODY"),
                            (("Slash", "--item", "Twig"), "no such item: Twig"), (("Slash", "--hp", "1000"), "--hp"),
                            ((), "MOVE[/FOEMOVE]")):
            code, complained = self.run_it(*words)
            self.assertEqual(code, 2, words)
            self.assertIn(said, complained)
        self.assertEqual(self.filmed, [])

    def test_the_sound_is_cut_where_it_begins_and_the_devices_silences_are_taken_out(self) -> None:
        cut, loud, soft, quiet = self.script.cut, struct.pack("<2h", 900, -900), struct.pack("<2h", 3, 3), bytes(4)
        frame = round(1 / self.script.FPS * 48000)  # pairs of samples in one frame
        part, taken, left = cut(quiet * 5000 + loud * frame * 3 + quiet * 5000, 2, 48000, 2)
        self.assertEqual((part, taken, left), (loud * round(2 / self.script.FPS * 48000), 0, 0))
        dry = quiet * self.script.GAP_SAMPLES
        self.assertEqual(cut(loud * 100 + dry + loud * 2000, 2, 48000, 2), (loud * round(2 / self.script.FPS * 48000),
                                                                           self.script.GAP_SAMPLES, 0))
        faded = loud * 100 + soft * 20 + dry + soft * 20 + loud * 2000  # the game's own silence: it stays
        part, taken, left = cut(faded, 2, 48000, 2)
        self.assertEqual((taken, left, part), (0, 1, faded[:len(part)]))
        long = loud * 100 + quiet * (self.script.DRY_SAMPLES + 1) + loud * 2000
        self.assertEqual(cut(long, 2, 48000, 5)[1:], (0, 1))
        self.assertEqual(cut(quiet * 10 + loud * 7, 2, 48000, 2), (loud * 7, 0, 0))  # a short recording stays short

    def test_ffmpeg_gets_the_pictures_and_the_sound(self) -> None:
        with mock.patch.object(self.script.subprocess, "run") as run:
            self.script.join(self.root, b"abcd", 2, 48000, self.root / "out.mp4")
        command = run.call_args.args[0]
        self.assertEqual((self.root / "sound.raw").read_bytes(), b"abcd")
        self.assertEqual(run.call_args.kwargs, {"check": True})
        pictures = command[command.index("-framerate"):command.index("-f")]
        self.assertEqual(pictures, ["-framerate", "59.7275", "-i", str(self.root / "%05d.png")])
        sound = command[command.index("-f"):command.index("-vf")]
        self.assertEqual(sound, ["-f", "s16le", "-ar", "48000", "-ac", "2", "-i", str(self.root / "sound.raw")])
        self.assertIn("scale=720:480:flags=neighbor,format=yuv420p", command)
        self.assertEqual(command[-1], str(self.root / "out.mp4"))

    def test_the_sound_is_read_from_the_pipe(self) -> None:
        pipe = self.root / "pipe"
        os.mkfifo(pipe)
        sound = self.script.Sound(pipe)
        sound.kept = bytearray()
        sound.start()
        header = bytearray(44)
        struct.pack_into("<HI", header, 22, 2, 48000)
        pipe.write_bytes(bytes(header) + b"wxyz" * 100)
        sound.join(timeout=10)
        self.assertEqual((sound.channels, sound.rate, bytes(sound.kept)), (2, 48000, b"wxyz" * 100))


# A made-up picture generator, made as the real ones are: it goes to app/, draws from an old commit with `git show` and
# writes a picture (a grey row, a pixel for each letter of art.txt) and a text palette with Windows line ends.
GENERATOR = r"""import os, struct, subprocess, zlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
pixels = subprocess.run(["git", "show", "HEAD:art.txt"], capture_output=True, check=True).stdout.strip()
def chunk(kind, data): return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
open("graphics/made_up/screen.png", "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", len(pixels), 1, 8, 0, 0, 0, 0))
                                                + chunk(b"IDAT", zlib.compress(b"\0" + pixels)) + chunk(b"IEND", b""))
open("graphics/made_up/screen.pal", "wb").write(b"JASC-PAL\r\n" + pixels + b"\r\n")
"""


def grey_row(pixels: bytes, level: int = -1) -> bytes:
    """The PNG the made-up generator writes; another `level` packs the same picture into other bytes."""
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    head = struct.pack(">IIBBBBB", len(pixels), 1, 8, 0, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", zlib.compress(b"\0" + pixels, level)) + chunk(b"IEND", b"")


class GeneratedScreens(Folder):
    PICTURE, PALETTE = "app/graphics/made_up/screen.png", "app/graphics/made_up/screen.pal"

    def setUp(self) -> None:
        super().setUp()
        self.repo = self.root / "repo"
        copy("tests/gfx_check.py", self.repo)
        self.generator = self.repo / "app/dev_scripts/monotype_made_up_gfx.py"
        write(self.generator, GENERATOR)
        write(self.repo / "art.txt", "abcd\n")
        write(self.repo / self.PALETTE, "JASC-PAL\nabcd\n")
        (self.repo / self.PICTURE).write_bytes(grey_row(b"abcd"))
        git(self.repo, "init", "-q")
        commit_all(self.repo)

    def check(self, code: int, *arguments: str, repo: Path | None = None) -> str:
        done = subprocess.run([sys.executable, "tests/gfx_check.py", *arguments], cwd=repo or self.repo, env=GIT_ENV,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        return done.stdout

    def test_a_screen_as_its_script_draws_it_passes(self) -> None:
        said = self.check(0, "-v")
        self.assertIn(f"{self.PICTURE}: same (monotype_made_up_gfx.py)", said)
        self.assertIn("1 picture generators, 2 files compared, 0 differ, 0 generators failed", said)

    def test_one_changed_pixel_fails_and_names_the_file_and_nothing_is_written(self) -> None:
        (self.repo / self.PICTURE).write_bytes(grey_row(b"abXd"))
        said = self.check(1)
        self.assertIn(f"{self.PICTURE}: not what monotype_made_up_gfx.py draws\n", said)
        self.assertNotIn(self.PALETTE, said)
        self.assertEqual((self.repo / self.PICTURE).read_bytes(), grey_row(b"abXd"))
        self.assertEqual(git(self.repo, "status", "--porcelain").split(), ["M", self.PICTURE])

    def test_a_changed_palette_fails_and_names_the_file(self) -> None:
        write(self.repo / self.PALETTE, "JASC-PAL\nabXd\n")
        self.assertIn(f"{self.PALETTE}: not what monotype_made_up_gfx.py draws\n", self.check(1))

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "Pillow is not installed")
    def test_the_same_picture_packed_otherwise_passes(self) -> None:
        self.assertNotEqual(grey_row(b"abcd", 0), grey_row(b"abcd"))
        (self.repo / self.PICTURE).write_bytes(grey_row(b"abcd", 0))
        self.check(0)

    def test_a_drawn_file_that_is_not_in_the_game_is_named(self) -> None:
        (self.repo / self.PICTURE).unlink()
        self.assertIn(f"{self.PICTURE}: monotype_made_up_gfx.py draws it and it is not in the game", self.check(1))
        self.assertFalse((self.repo / self.PICTURE).exists())

    def test_a_generator_that_fails_or_writes_nothing_is_named(self) -> None:
        write(self.repo / "app/dev_scripts/monotype_broken_gfx.py", "raise SystemExit('no art')\n")
        write(self.repo / "app/dev_scripts/monotype_idle_gfx.py", "pass\n")
        said = self.check(1)
        self.assertIn("app/dev_scripts/monotype_broken_gfx.py: ended with exit code 1: no art", said)
        self.assertIn("app/dev_scripts/monotype_idle_gfx.py: wrote no file", said)
        self.assertIn("0 differ, 2 generators failed", said)

    def test_a_file_one_generator_writes_is_put_back_before_the_next_one(self) -> None:
        write(self.repo / "app/dev_scripts/monotype_zzz_gfx.py",  # runs after the made-up one and copies what it finds
              "import os\nos.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))\n"
              "found = open('graphics/made_up/screen.png', 'rb').read()\nopen('graphics/made_up/screen.png', 'wb').write(found)\n")
        (self.repo / self.PICTURE).write_bytes(grey_row(b"abXd"))
        said = self.check(1)
        self.assertIn(f"{self.PICTURE}: not what monotype_made_up_gfx.py draws", said)
        self.assertNotIn(f"{self.PICTURE}: not what monotype_zzz_gfx.py draws", said)

    def test_a_shallow_clone_without_the_old_commit_is_not_run(self) -> None:
        write(self.generator, GENERATOR.replace("HEAD:art.txt", "HEAD~1:art.txt"))
        commit_all(self.repo)
        self.check(0)
        git(self.root, "clone", "-q", "--depth", "1", self.repo.as_uri(), "shallow")
        self.assertIn("not run: this clone is shallow", self.check(3, repo=self.root / "shallow"))

    def test_the_game_itself_and_the_routing_table(self) -> None:
        """Every screen of the game is as drawn, and a change of each drawn file and of its script asks for this check."""
        done = subprocess.run([sys.executable, "tests/gfx_check.py", "-v"], cwd=REPO, capture_output=True, text=True)
        if done.returncode == 3:  # a shallow clone, as on GitHub's machines
            self.skipTest(done.stdout.strip().splitlines()[-1])
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        drawn = re.findall(r"^(\S+): same \((\S+)\)$", done.stdout, re.MULTILINE)
        self.assertTrue(drawn)
        spec = importlib.util.spec_from_file_location("pre_push_routed", REPO / "agents/orchestrator/pre_push.py")
        pre_push = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pre_push)
        table = pre_push.routing()
        paths = {path for path, _ in drawn} | {f"app/dev_scripts/{name}" for _, name in drawn}
        self.assertEqual([path for path in sorted(paths) if "tools" not in pre_push.needed([path], table)[0]], [])


def simulator_module(name: str) -> bool:
    return any(name == module or name.startswith(module + ".") for module in ("sim", "agents.sim.sim"))


def names_of(scope: ast.AST) -> dict[str, list[ast.AST]]:
    """What each name of one scope is given in it (a function or class inside it has a scope of its own)."""
    names, nodes = {}, list(ast.iter_child_nodes(scope))
    for node in nodes:  # the list grows as it is read
        if not isinstance(node, SCOPES):
            nodes += ast.iter_child_nodes(node)
        if isinstance(node, ast.arg):  # a function's own argument hides the name outside; what it holds is not known
            names.setdefault(node.arg, [])
        targets = (node.targets if isinstance(node, ast.Assign) else
                   [node.target] if isinstance(node, (ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) else
                   [node.optional_vars] if isinstance(node, ast.withitem) else [])
        value = node.context_expr if isinstance(node, ast.withitem) else getattr(node, "value", None)
        for target in targets:
            if isinstance(target, ast.Name) and value is not None:
                names.setdefault(target.id, []).append(value)
    return names


def in_one_piece(expression: ast.AST) -> str:
    """An f-string or a text added up with `+` as one text, with `_` for each part that is not written out in it."""
    if isinstance(expression, ast.JoinedStr):
        return "".join(map(in_one_piece, expression.values))
    if isinstance(expression, ast.BinOp) and isinstance(expression.op, ast.Add):
        return in_one_piece(expression.left) + in_one_piece(expression.right)
    if isinstance(expression, ast.Constant) and isinstance(expression.value, str):
        return expression.value
    return "_"


def strings_of(expression: ast.AST, scopes: list, seen: set):
    """The strings an expression holds, itself or through the names it reads. Not through a comprehension: what picks
    parts out of a thing is not that thing (test_run_job.py compiles one function of the simulator's file that way)."""
    if isinstance(expression, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
        return
    if isinstance(expression, ast.JoinedStr) or isinstance(getattr(expression, "op", None), ast.Add):
        yield in_one_piece(expression)  # and below, its parts and what the names in it hold
    if isinstance(expression, ast.Constant) and isinstance(expression.value, str):
        yield expression.value
    elif isinstance(expression, ast.Call) and getattr(expression.func, "id", "") == "compile" and expression.args:
        yield from strings_of(expression.args[0], scopes, seen)  # its file name is only a label, also inside exec
    elif isinstance(expression, ast.Name):
        for depth in range(len(scopes), 0, -1):
            if expression.id in scopes[depth - 1]:
                for value in scopes[depth - 1][expression.id]:
                    if value not in seen:
                        seen.add(value)
                        yield from strings_of(value, scopes[:depth], seen)
                break
    else:
        for child in ast.iter_child_nodes(expression):
            yield from strings_of(child, scopes, seen)


def text_imports(text: str, path: str) -> bool:
    """Whether a string that is run as code imports the simulator; no, if it is no Python, blanks filled or not."""
    text = textwrap.dedent(text)
    for code in (text, BLANK.sub(lambda blank: {"{{": "{", "}}": "}", "%%": "%"}.get(blank[0], "_"), text)):
        try:
            tree = ast.parse(code)
        except (SyntaxError, ValueError):
            continue
        return any(import_lines(tree, path, [names_of(tree)]))
    return False


def import_lines(node: ast.AST, path: str, scopes: list):
    """The line of each import of the simulator's file in `node`, a part of the file at `path`."""
    if isinstance(node, SCOPES):
        scopes = [*scopes, names_of(node)]
    if isinstance(node, ast.Import):
        if any(simulator_module(alias.name) for alias in node.names):
            yield node.lineno
    elif isinstance(node, ast.ImportFrom):
        parts = node.module.split(".") if node.module else []
        if node.level:  # a relative import starts at the file's own folder, or one above
            folder = path.split("/")[:-1]
            parts = folder[:max(0, len(folder) - node.level + 1)] + parts
        module = ".".join(parts)
        if any(map(simulator_module, [module, *(f"{module}.{alias.name}" for alias in node.names)])):
            yield node.lineno
    elif isinstance(node, (ast.List, ast.Tuple)):
        for word, after in zip(node.elts, node.elts[1:]):
            if isinstance(word, ast.Constant) and word.value == "-c":
                if any(text_imports(text, path) for text in strings_of(after, scopes, set())):
                    yield after.lineno
    elif isinstance(node, ast.Call):
        called = getattr(node.func, "id", getattr(node.func, "attr", ""))

        def given(place: int, keyword: str) -> list[str]:
            argument = node.args[place] if len(node.args) > place else next(
                (word.value for word in node.keywords if word.arg == keyword), None)
            return [] if argument is None else list(strings_of(argument, scopes, set()))

        if called in LOADS_BY_PATH:
            if any(map(SIMULATOR_PATH.search, given(*LOADS_BY_PATH[called]))):
                yield node.lineno
        elif called in LOADS_BY_NAME:
            if any(simulator_module(name.lstrip(".")) for name in given(*LOADS_BY_NAME[called])):
                yield node.lineno
        elif isinstance(node.func, ast.Name) and called in ("exec", "eval", "compile"):  # not re.compile
            # the file's text, read and run, or code that imports it
            if any(SIMULATOR_PATH.search(text) or text_imports(text, path) for text in given(0, "source")):
                yield node.lineno
    for child in ast.iter_child_nodes(node):
        yield from import_lines(child, path, scopes)


def simulator_imports(root: Path) -> list[str]:
    """A line for each import of the simulator's file in a tracked Python file of `root` outside app/: a file whose
    name ends in .py, or whose first line starts it with python or `uv run`."""
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True).stdout
    faults = []
    for path in sorted(os.fsdecode(listed).split("\0")):
        file = root / path
        if not path or path.startswith("app/") or not file.is_file():
            continue
        if not path.endswith(".py"):
            with file.open("rb") as held:
                if not re.match(rb"#!.*(python|uv run)", held.readline(200)):
                    continue
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")  # what Python says of a file's escapes is not this check's
                tree = ast.parse(file.read_bytes())
        except (SyntaxError, ValueError) as error:
            faults.append(f"{path}:{getattr(error, 'lineno', None) or 1}: cannot be read as Python, so its imports "
                          f"are not checked: {getattr(error, 'msg', error)}")
            continue
        faults += [f"{path}:{line}: imports agents/sim/sim.py, which runs when imported: start it as a command, or "
                   f"copy what is needed with a comment" for line in sorted(set(import_lines(tree, path, [names_of(tree)])))]
    return faults


class SimulatorImports(Folder):
    """No tracked Python file imports the simulator's file. The made-up scripts here are only read, never run."""

    def faults(self, files: dict[str, str]) -> list[str]:
        """The places the check faults in a made-up repository that tracks these files, as `file:line`."""
        for path, text in files.items():
            write(self.root / path, text)
        git(self.root, "init", "-q")
        git(self.root, "add", "-A")
        return [":".join(fault.split(":")[:2]) for fault in simulator_imports(self.root)]

    def each_is_faulted(self, *scripts: str, folder: str = "tools") -> None:
        """Every script has its one import on its last line."""
        files = {f"{folder}/s{number:02}.py": script + "\n" for number, script in enumerate(scripts)}
        self.assertEqual(self.faults(files), [f"{path}:{text.count(chr(10))}" for path, text in files.items()])

    def test_the_repository(self) -> None:
        faults = simulator_imports(REPO)
        self.assertEqual(faults, [], "\n".join(faults))

    def test_import(self) -> None:
        self.each_is_faulted("import sim", "import os, sim", "import sim as s", "import agents.sim.sim",
                             "def f():\n    import sim", "class C:\n    if 1:\n        import sim",
                             "try:\n    with x:\n        import sim")

    def test_from_sim_import(self) -> None:
        self.each_is_faulted("from sim import settings_of", "from sim import *", "from agents.sim import bands, sim",
                             "from agents.sim.sim import finish as f", "def f():\n    from sim import main")

    def test_a_relative_import_in_the_simulators_folder(self) -> None:
        self.assertEqual(self.faults({"agents/sim/a.py": "from . import sim\n", "agents/sim/b.py": "from .sim import main\n",
                                      "agents/sim/calibration/c.py": "from .. import sim\n",
                                      "agents/sim/calibration/d.py": "from . import sim\n", "tools/e.py": "from . import sim\n"}),
                         ["agents/sim/a.py:1", "agents/sim/b.py:1", "agents/sim/calibration/c.py:1"])

    def test_loaded_by_its_path(self) -> None:
        self.each_is_faulted(
            'importlib.util.spec_from_file_location("x", "agents/sim/sim.py")',
            'path = REPO / "agents" / "sim" / "sim.py"\nname = "x"\nspec_from_file_location(name, path)',
            'def f():\n    path = os.path.join(HERE, "sim.py")\n    spec_from_file_location("x", location=str(path))',
            'SourceFileLoader("x", f"{HERE}/sim.py").load_module()',
            'SIM = "agents/sim/sim.py"\ndef f():\n    runpy.run_path(SIM)',
            'importlib.import_module("sim")', 'import_module(".sim", "agents.sim")', '__import__("sim")',
            'NAME = "agents.sim.sim"\nimportlib.import_module(NAME)', 'runpy.run_module("sim")',
            'importlib.util.find_spec("sim")',
            'exec(open("agents/sim/sim.py").read())',
            'code = Path("agents/sim/sim.py").read_text()\nexec(compile(code, "x", "exec"))',
            'with open("agents/sim/sim.py") as held:\n    exec(held.read(), {})',
            'tree = ast.parse(Path("agents/sim/sim.py").read_text())\ncompile(tree, "x", "exec")')

    def test_code_in_a_string_that_is_run(self) -> None:
        self.each_is_faulted('exec("import sim")', 'eval("__import__(\'sim\')")', 'CODE = "from sim import main"\nexec(CODE)',
                             'subprocess.run([sys.executable, "-c", "import sys; import sim"])',
                             'CODE = "import sim"\nsubprocess.run(("python3", "-c", CODE))')

    def test_code_in_a_string_with_blanks_or_an_indent(self) -> None:
        self.each_is_faulted(
            'subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {D!r}); import sim"])',
            'CODE = f"x = {y}; import sim"\nsubprocess.run(["python3", "-c", CODE])',
            'exec(f"x = {y}; import sim")',
            'exec("sys.path.insert(0, " + repr(D) + "); import sim")',
            'subprocess.run(["python3", "-c", "sys.path.insert(0, %r); import sim" % D])',
            'exec("sys.path.insert(0, %(at)r); import sim" % {"at": D})',
            'CODE = "d = {{}}; sys.path.insert(0, {at!r}); import sim"\nexec(CODE.format(at=D))',
            'subprocess.run(["python3", "-c", textwrap.dedent("""\\n    import sim\\n""")])',
            'exec(textwrap.dedent(f"""\\n    x = {y}\\n    import sim\\n"""))')

    def test_what_is_no_import(self) -> None:
        self.assertEqual(self.faults({
            "tools/command.py": 'subprocess.run(["uv", "run", "agents/sim/sim.py", "-j", "4"])\n'
                                'subprocess.run([sys.executable, "-m", "sim"])\nos.system("uv run agents/sim/sim.py")\n'
                                'subprocess.run(["sh", "-c", "uv run agents/sim/sim.py"])\n',
            "tools/text.py": '"""Never `import sim`."""\nSIM = "agents/sim/sim.py"  # import sim\n'
                             'write("x.py", "import sim\\n")\nre.compile("sim.py")\nPATTERN = "from sim import x"\n',
            "tools/bytes.py": 'SIM = "agents/sim/sim.py"\nsha = hashlib.sha1((REPO / SIM).read_bytes())\n'
                              'tree = ast.parse((REPO / SIM).read_text())\n'
                              'made = [node for node in tree.body if node.name == "settings_of"]\n'
                              'exec(compile(ast.Module(made, []), "sim.py", "exec"), {})\n',
            "tools/other.py": "import simulate, sim_tools\nimport agents.sim.check_sets\nfrom agents.sim import bands\n"
                              "from simulate import sim\nsim = 1\nimportlib.import_module('sim_tools')\n"
                              "runpy.run_path('tools/my_sim.py')\nspec_from_file_location('sim', 'tools/other.py')\n",
            "tools/scope.py": 'def f():\n    path = "agents/sim/sim.py"\n\ndef g(path):\n    runpy.run_path(path)\n',
        }), [])

    def test_which_files_are_read(self) -> None:
        write(self.root / "untracked.py", "import sim\n")
        files = {"tools/run": "#!/usr/bin/env python3\nimport sim\n", "tools/uv": "#!/usr/bin/env -S uv run --script\nimport sim\n",
                 "tools/run.sh": "#!/bin/sh\nimport sim\n", "tools/notes.md": "import sim\n", "app/x.py": "import sim\n",
                 ".gitignore": "untracked.py\n"}
        self.assertEqual(self.faults(files), ["tools/run:2", "tools/uv:2"])

    def test_a_file_that_cannot_be_read_as_python(self) -> None:
        (self.root / "bytes.py").write_bytes(b"x = '\xff'\n")
        self.assertEqual([fault.split(":")[0] for fault in self.faults({"broken.py": "import os\nimport (\n"})],
                         ["broken.py", "bytes.py"])


class Interviewer(Folder):
    """interview.py on made-up run folders, with a stand-in for the one call it makes (no player and no model), and what
    play_tools.py writes of the pictures a player is shown (no emulator)."""

    FIGHT = "start,kind,opponent,outcome,party_after\n3700,trainer,BRAWLY_1,won,VENIPEDE:20\n"

    def load(self, path: str) -> types.ModuleType:
        """A copy of the script of its own, and of what it imports: nothing done to it needs to be put back."""
        spec = importlib.util.spec_from_file_location(f"{Path(path).stem}_checked", REPO / path)
        module = importlib.util.module_from_spec(spec)
        folders = [str(REPO / "agents/players"), str(REPO / "agents/mcp")]
        with mock.patch.object(sys, "path", folders + sys.path), mock.patch.dict(sys.modules):
            spec.loader.exec_module(module)
        return module

    def setUp(self) -> None:
        super().setUp()
        self.script = self.load("agents/players/interview.py")
        self.script.RUNS = self.root
        self.script.backup.SAVED = self.root / "saved"
        self.script.status = lambda name: {"state": "playing", "type": "BUG", "travel": "flyer", "badges": 2, "playtime": 7300}
        self.lives = True  # the run's player session: no process stands behind a made-up run
        self.script.player_lives = lambda name: self.lives
        self.real_ask = self.script.ask
        self.script.ask = lambda told, asked: self.fail("no answer was made up for this call")
        self.script.QUESTIONS = self.root / "questions.csv"  # never a round's real one
        self.script.EVERY = 0  # no pause between two calls of one test; the tests of the pause set their own
        self.play = self.load("agents/mcp/play_tools.py")

    def run_folder(self, name: str = "one", *asked: str, fight: bool = False, last: int = None) -> Path:
        """A run whose player has answered `asked`, in this order; with `fight`, its session has played a boss fight."""
        folder, sessions = self.root / name, self.root / f"{name}.sessions"
        folder.mkdir(exist_ok=True)
        write(sessions / "session-1.json",
              '{"message": {"content": [{"type": "tool_result", "content": "play time 1:00"}]}}\n')
        write(folder / "interview.md", "".join(f"- [1:00, 2 badges] Q: {question} | A: fine\n" for question in asked))
        write(folder / "battles.csv", self.FIGHT if fight else "start,kind,opponent,outcome,party_after\n")
        if last is not None:
            write(folder / "ask.last.json", json.dumps({"playtime": last, "badges": 1, "bosses": 0}))
        return folder

    def picture(self, folder: Path, playtime: int, label: str) -> None:
        self.play.shown(folder, playtime, 2, [(label, folder / "album/0001.png")])

    def chosen(self, *asked: str, fight: bool = False, pictures: tuple = (), last: int = None) -> str:
        folder = self.run_folder("one", *asked, fight=fight, last=last)
        (folder / "shown.csv").unlink(missing_ok=True)
        for playtime in pictures:
            self.picture(folder, playtime, "Route102, the first time here")
        told, mark = self.script.facts("one")
        key = mark["topic"]
        self.assertEqual(re.findall(r"(?m)^topic (\w+): ", told), [key], told)
        self.assertIn(f'begin the question with "{self.script.OPENERS[key]}"', told)
        return key

    def openers(self, *keys: str) -> list:
        return [f"{self.script.OPENERS[key]} how was it?" for key in keys]

    def start(self, name: str) -> int:
        return zlib.crc32(name.encode()) % len(self.script.TOPICS)

    def starting_at(self, row: int) -> str:
        """A made-up run name whose start row is `row`."""
        return next(name for name in (f"game-{i}" for i in range(1000)) if self.start(name) == row)

    def test_the_topic_asked_least_often_and_a_tie_from_the_runs_start_row(self) -> None:
        self.assertEqual(self.start("one"), 1)  # "team": where the run of this test starts
        self.assertEqual(self.chosen(), "team")
        self.assertEqual(self.chosen(fight=True), "team")
        self.assertEqual(self.chosen(*self.openers("team")), "training")
        every = ("team", "training", "story", "words", "places", "pace")
        self.assertEqual(self.chosen(*self.openers(*every)), "team")
        self.assertEqual(self.chosen(*self.openers(*every, "team", "training", "words", "places", "pace")), "story")
        # all of interview.md is counted, not only what the interviewer is shown; capital letters are not regarded
        self.assertEqual(self.chosen("ABOUT YOUR TEAM: full?", *self.openers(*every[1:]), *self.openers(*every[1:])), "team")
        self.assertEqual(self.chosen(*self.openers("team", *every), *["How was About your team: today?"] * 9), "training")

    def test_each_run_is_given_the_row_of_its_own_start(self) -> None:
        for row, (key, *_) in enumerate(self.script.TOPICS):
            name = self.starting_at(row)
            self.picture(self.run_folder(name, fight=True), 6000, "Route102, the first time here")
            with self.subTest(key):
                self.assertEqual(self.script.facts(name)[1]["topic"], key)

    def test_a_run_is_asked_all_eight_topics_in_turn_from_its_start_row(self) -> None:
        name, asked, keys = self.starting_at(5), [], []
        for _ in self.script.TOPICS:
            folder = self.run_folder(name, *asked, fight=True)
            self.picture(folder, 6000, "Route102, the first time here")
            keys.append(self.script.facts(name)[1]["topic"])
            asked += self.openers(keys[-1])
        self.assertEqual(keys, ["places", "pace", "looks", "fight", "team", "training", "story", "words"])

    def test_a_start_row_that_cannot_be_asked_is_passed_over(self) -> None:
        name = self.starting_at(0)  # "fight"
        self.run_folder(name)
        self.assertEqual(self.script.facts(name)[1]["topic"], "team")

    def test_a_fight_only_with_a_boss_fight_and_looks_only_with_a_picture(self) -> None:
        rest = self.openers("team", "training", "story", "words", "places", "pace")  # fight and looks: never asked
        self.assertEqual(self.chosen(*rest), "team")
        self.assertEqual(self.chosen(*rest, fight=True), "fight")
        self.assertEqual(self.chosen(*rest, pictures=(6000,)), "looks")
        self.assertEqual(self.chosen(*rest, pictures=(6000,), last=5000), "looks")
        self.assertEqual(self.chosen(*rest, pictures=(4000, 5000), last=5000), "team")  # none since the last question
        self.run_folder("one", *rest, fight=True)
        write(self.root / "one.sessions/session-2.json",  # a newer session: the fight was another's
              '{"message": {"content": [{"type": "tool_result", "content": "play time 2:00"}]}}\n')
        self.assertEqual(self.script.facts("one")[1]["topic"], "team")

    def test_a_player_shown_nothing_is_never_asked_about_looks(self) -> None:
        asked, keys = [], []
        for _ in range(20):
            keys.append(self.chosen(*asked, fight=True))
            asked += self.openers(keys[-1])
        self.assertEqual(sorted(set(keys)), sorted(key for key in self.script.OPENERS if key != "looks"))

    def test_the_facts_list_the_newest_pictures_since_the_last_question(self) -> None:
        folder = self.run_folder(last=5000)
        self.picture(folder, 4999, "older")
        self.picture(folder, 5000, "of the last question's time")
        self.assertNotIn("shown since", self.script.facts("one")[0])
        for number in range(12):
            self.picture(folder, 5001 + number, f"place {number}")
        self.picture(folder, 6000, "place 5")  # seen twice: named once
        told = self.script.facts("one")[0]
        self.assertIn("\nshown since the last question: "
                      + " | ".join(f"place {number}" for number in (5, 11, 10, 9, 8, 7, 6, 4, 3, 2)) + "\n", told)
        (folder / "ask.last.json").unlink()  # nothing was asked yet: every picture of the running session
        self.picture(folder, 3600, "the first")
        self.assertIn("the first", self.script.facts("one")[0])

    def test_no_picture_of_an_earlier_session_is_listed(self) -> None:
        folder = self.run_folder()
        self.picture(folder, 6000, "of the session before")
        later = self.root / "one.sessions/session-2.json"
        write(later, '{"message": {"content": [{"type": "tool_result", "content": "play time 2:00"}]}}\n')
        self.picture(folder, 7199, "before it began")
        self.assertNotIn("shown since", self.script.facts("one")[0])
        self.picture(folder, 7200, "as it began")
        self.assertIn("\nshown since the last question: as it began\n", self.script.facts("one")[0])
        write(later, "")  # it has said no play time yet: which pictures are its own, nothing tells
        self.assertNotIn("shown since", self.script.facts("one")[0])

    def test_the_openers_differ_and_the_teams_are_the_ticket_tools(self) -> None:
        tickets = self.load("agents/tickets/ticket.py")
        self.assertEqual([row[0] for row in self.script.TOPICS],
                         ["fight", "team", "training", "story", "words", "places", "pace", "looks"])
        self.assertEqual(len({row[1].lower() for row in self.script.TOPICS}), len(self.script.TOPICS))
        for key, opener, teams, _ in self.script.TOPICS:
            with self.subTest(key):
                self.assertRegex(opener, r"^About [^:]+:$")
                self.assertTrue(teams)
                self.assertLessEqual(set(teams), set(tickets.TEAMS))

    def test_nothing_asks_about_what_a_player_cannot_see_or_hear(self) -> None:
        for text in (self.script.BRIEF, *(row[3] for row in self.script.TOPICS)):
            for sentence in re.split(r"(?<=[.?!])\s+", " ".join(text.split())):
                if re.search(r"(?i)animat|sound|music|aura|vs screen|mega evol", sentence):
                    self.assertTrue(sentence.startswith("Never "), sentence)

    REST = ("team", "training", "story", "words", "places", "pace")  # every topic but the fight and the looks

    def test_between_two_sessions_neither_looks_nor_a_fight_is_offered(self) -> None:
        folder = self.run_folder("one", *self.openers(*self.REST), fight=True)
        self.picture(folder, 6000, "Route102, the first time here")
        self.lives = False  # its session has ended, the next has not begun
        told, mark = self.script.facts("one")
        self.assertEqual(mark["topic"], "team")
        self.assertNotIn("boss fight:", told)
        self.assertNotIn("shown since", told)
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            self.script.interview()  # no call is made: setUp's stand-in would fail the test
        self.assertIn(" nothing new to ask about\n", said.getvalue())
        self.assertEqual([name for name in ("ask.txt", "ask.last.json", "ask.tmp") if (folder / name).exists()], [])

    def test_a_question_whose_session_ends_during_the_call_is_dropped(self) -> None:
        def ends() -> None:
            self.lives = False

        def next_one_runs() -> None:
            write(self.root / "one.sessions/session-2.json", "")

        for meanwhile in (ends, next_one_runs):
            with self.subTest(meanwhile.__name__):
                folder, self.lives = self.run_folder(), True

                def reply(told: str, asked: int) -> str:
                    meanwhile()
                    return json.dumps({"one": "About your team: full?"})

                self.script.ask, said = reply, io.StringIO()
                with contextlib.redirect_stdout(said):
                    self.script.interview()
                self.assertIn(" one: not asked, ", said.getvalue())
                self.assertEqual([name for name in ("ask.txt", "ask.last.json") if (folder / name).exists()], [])
                self.assertEqual(self.script.MISSED, {})

    def unusable(self, reply: str, why: str) -> None:
        """The run "one" gets `reply`: said in one line, one miss for its topic, and it moves on to the next."""
        self.script.MISSED.clear()
        folder = self.run_folder()
        self.script.ask, said = lambda told, asked: reply, io.StringIO()
        with contextlib.redirect_stdout(said):
            self.script.interview()
        self.assertEqual(len(said.getvalue().splitlines()), 1, said.getvalue())
        self.assertIn(why, said.getvalue())
        self.assertEqual(self.script.MISSED, {"one": {"team": 1}})
        self.assertEqual(self.script.facts("one")[1]["topic"], "training")
        self.assertFalse((folder / "ask.txt").exists())

    def test_an_answer_that_leaves_a_run_out_counts_a_miss(self) -> None:
        self.unusable('{"another": "About your team: full?"}', " one: skipped, the answer leaves it out")

    def test_an_empty_question_counts_a_miss(self) -> None:
        for question in ("", " \n ", 7, None):
            with self.subTest(question):
                self.unusable(json.dumps({"one": question}), " one: skipped, its question is empty or no text")

    def test_an_answer_without_json_counts_a_miss(self) -> None:
        for reply in ("I would rather\nnot.", "{not json}"):
            with self.subTest(reply):
                self.unusable(reply, " no JSON in the answer, round skipped: ")

    def test_the_built_brief_forbids_what_a_player_cannot_see_or_hear(self) -> None:
        self.run_folder()
        _, _, brief, _ = self.a_round("About your team: full?")
        sentences = re.split(r"(?<=[.?!])\s+", " ".join(brief.split()))
        naming = [sentence for sentence in sentences if self.script.UNSEEN.search(sentence)]
        for word in ("animation", "sound", "music", "aura", "VS screen"):
            self.assertTrue(any(sentence.startswith("Never ") and word in sentence for sentence in naming), word)
        self.assertEqual([sentence for sentence in naming if not sentence.startswith("Never ")], [])

    def test_no_line_of_the_built_facts_names_what_a_player_cannot_see_or_hear(self) -> None:
        asked, keys = [], []
        for _ in self.script.TOPICS:  # every topic's facts, with a fight, a picture, a review and what was asked before
            folder = self.run_folder("one", *asked, fight=True)
            self.picture(folder, 6000, "Route102, the first time here")
            write(folder / "bugs.md", "- [1:00] (review) 8/10 good\n")
            for left in ("ask.txt", "ask.last.json"):
                (folder / left).unlink(missing_ok=True)
            keys.append(self.script.facts("one")[1]["topic"])
            _, told, _, _ = self.a_round(f"{self.script.OPENERS[keys[-1]]} how was it?")
            self.assertEqual([line for line in told.splitlines()
                              if not line.startswith("topic looks:") and self.script.UNSEEN.search(line)], [])
            asked += self.openers(keys[-1])
        self.assertEqual(sorted(keys), sorted(self.script.OPENERS))
        folder = self.run_folder()  # and a round without a fight
        for left in ("ask.txt", "ask.last.json"):
            (folder / left).unlink(missing_ok=True)
        _, told, _, _ = self.a_round(f"{self.script.OPENERS[self.script.facts('one')[1]['topic']]} how was it?")
        self.assertIn("\nno boss fight to ask about\n", told)
        self.assertEqual([line for line in told.splitlines()
                          if not line.startswith("topic looks:") and self.script.UNSEEN.search(line)], [])

    def test_a_value_that_is_no_number_does_not_stop_the_facts(self) -> None:
        folder = self.run_folder()
        for value in ("soon", None, [1], float("inf")):
            with self.subTest(value):
                write(folder / "ask.last.json", json.dumps({"playtime": value, "badges": 1, "bosses": 0}))
                self.assertIsNotNone(self.script.facts("one"))  # as if nothing was asked yet
        write(folder / "shown.csv", "playtime,badges,label,picture\n\u00b2,2,damaged,1.png\n7200,2,Petalburg,2.png\n")
        self.assertEqual(self.script.shown_since(folder, 0), ["Petalburg"])

    def test_a_question_without_its_opener_is_skipped_and_said(self) -> None:
        wrong, right = self.run_folder("wrong"), self.run_folder("right")
        answer = {"wrong": "Was About training: a good one?", "right": "  about THE words:   was a line unclear?"}
        self.script.ask = lambda told, asked: json.dumps(answer)
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            self.script.interview()
        self.assertEqual((right / "ask.txt").read_text(), "about THE words: was a line unclear?\n")
        self.assertEqual(json.loads((right / "ask.last.json").read_text())["topic"], "words")
        self.assertEqual([path for path in ("ask.txt", "ask.last.json", "ask.tmp") if (wrong / path).exists()], [])
        self.assertIn(' wrong: skipped, the question does not begin with "About training:": Was About training: a good one?\n',
                      said.getvalue())

    def answered(self, question: str) -> str:
        """One round in which the stand-in puts `question` to the run "one"; returns what the script printed."""
        self.script.ask = lambda told, asked: json.dumps({"one": question})
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            self.script.interview()
        return said.getvalue()

    def test_a_missed_opener_moves_the_run_on_to_its_next_topic(self) -> None:
        folder = self.run_folder()
        files = sorted(path.name for path in folder.iterdir())
        keys = []
        for _ in range(7):  # no fight and no picture: six topics, then the first missed one again
            keys.append(self.script.facts("one")[1]["topic"])
            self.assertIn(" one: skipped, ", self.answered("How was it?"))
        self.assertEqual(keys, ["team", "training", "story", "words", "places", "pace", "team"])
        self.assertEqual(sorted(path.name for path in folder.iterdir()), files)  # no ask.txt, nothing of a miss is stored

    def test_a_question_that_is_only_its_opener_is_skipped_and_counted(self) -> None:
        folder = self.run_folder()
        for question, key, opener in (("About your team:", "team", "About your team:"),
                                      ("About training: ...?", "training", "About training:")):
            self.assertEqual(self.script.facts("one")[1]["topic"], key)
            self.assertIn(f' one: skipped, the question asks nothing after "{opener}": {question}\n', self.answered(question))
            self.assertFalse((folder / "ask.txt").exists())
        self.assertEqual(self.script.facts("one")[1]["topic"], "story")
        self.answered("About the story: 1?")  # one letter or digit is something
        self.assertEqual((folder / "ask.txt").read_text(), "About the story: 1?\n")

    def test_the_pictures_shown_are_written_down(self) -> None:
        folder = self.run_folder()
        self.play.shown(folder, 100, 1, [("Route102,\n the first time here", folder / "album/0001.png"),
                                         ("PIDGEY against a wild BUG", folder / "album/0002.png")])
        self.play.shown(folder, 200, 2, [("a, b", folder / "album/0003.png")])
        with open(folder / "shown.csv", newline="") as file:
            self.assertEqual(list(csv.reader(file)), [["playtime", "badges", "label", "picture"],
                                                      ["100", "1", "Route102, the first time here", "0001.png"],
                                                      ["100", "1", "PIDGEY against a wild BUG", "0002.png"],
                                                      ["200", "2", "a, b", "0003.png"]])
        self.play.shown(self.root / "no such run", 100, 1, [("a", folder / "album/0001.png")])  # no error reaches a reply

    def test_an_empty_list_of_pictures_is_given_its_header(self) -> None:
        folder = self.run_folder()
        write(folder / "shown.csv", "")  # cut short by a crash
        self.picture(folder, 100, "Petalburg")
        self.assertEqual(self.script.shown_since(folder, 0), ["Petalburg"])

    def test_only_a_reply_that_carries_pictures_writes_them_down(self) -> None:
        folder = self.run_folder()
        tools, play = {}, self.play

        def tool(**_):
            return lambda function: tools.setdefault(function.__name__, function)

        def no_game(name):
            raise LookupError

        def state(name: str) -> str:
            return "a reply"

        play.looking.state, play.game = state, no_game
        server = types.SimpleNamespace(mcp=types.SimpleNamespace(tool=tool), ToolError=LookupError,
                                       PILImage=mock.MagicMock(), Image=mock.MagicMock())
        with mock.patch.dict(os.environ, PLAY_RUN="one"):
            play.register(server)
            for pictures in (False, True):
                play.PICTURES = pictures
                play.games["one"] = types.SimpleNamespace(e=types.SimpleNamespace(folder=folder), status={"playtime": 7, "badges": 3},
                                                          fresh=[("Petalburg", folder / "album/0001.png")])
                tools["state"]()
                self.assertEqual((folder / "shown.csv").exists(), pictures)
        self.assertEqual((folder / "shown.csv").read_text().splitlines()[1:], ["7,3,Petalburg,0001.png"])

    HEADER = "topic,team,proposal,question\n"

    def asked_file(self, *rows: str) -> None:
        write(self.script.QUESTIONS, self.HEADER + "".join(f"{row}\n" for row in rows))

    def a_round(self, reply: str) -> tuple:
        """A round with the script's own ask(), only the client stood in for: (the command it would run, what was printed)."""
        commands, said = [], io.StringIO()
        self.script.ask, self.script.HOME, self.script.RESULTS = self.real_ask, self.root / "home", self.root / "results"

        def client(command, **_):
            commands.append(command)
            return types.SimpleNamespace(returncode=0, stderr="", stdout=json.dumps({"result": json.dumps({"one": reply})}))

        with mock.patch.object(self.script.subprocess, "run", client), contextlib.redirect_stdout(said):
            self.script.interview()
        brief = commands[0][commands[0].index("--system-prompt") + 1]
        return commands[0], commands[0][2], brief, said.getvalue()

    def test_a_rounds_question_of_the_runs_topic_is_asked_once(self) -> None:
        folder = self.run_folder()  # its topic: "team"
        self.asked_file('story,story,Mt. Pyre,"Why do you go to Mt. Pyre, as far as you know?"',
                        "team,balance,The pool,Which Pokemon did you miss?", "team,balance,The pool,Which one did you drop?")
        _, told, brief, _ = self.a_round("About your team: which  pokemon did you MISS?")
        self.assertIn("\nround's question: Which Pokemon did you miss?", told)
        self.assertNotIn("Mt. Pyre", told)  # another topic's
        self.assertNotIn("did you drop", told)  # one at a time: the first of the file
        self.assertEqual(brief, self.script.BRIEF + self.script.OWN)
        self.assertEqual((folder / "ask.txt").read_text(), "About your team: which pokemon did you MISS?\n")
        others = self.openers("training", "story", "words", "places", "pace") * 2
        for left in ("ask.txt", "ask.last.json"):  # answered, and a later round
            (folder / left).unlink()
        for asked, then in ((["which pokemon did you miss?"], "Which one did you drop?"),
                            (["which pokemon did you miss?", "Which one  did you drop?"], None)):
            self.run_folder("one", *(f"About your team: {question}" for question in asked), *others)
            told = self.script.facts("one", self.script.round_questions())[0]
            self.assertIn("\ntopic team: ", told)
            if then:
                self.assertIn(f"\nround's question: {then}", told)
            else:
                self.assertNotIn("round's question", told)

    def test_words_that_stand_only_in_an_answer_were_not_asked(self) -> None:
        folder = self.run_folder()
        write(folder / "interview.md", "- [1:00, 2 badges] Q: About training: much? | A: Which one did you miss?\n")
        told = self.script.facts("one", [("team", "Which one did you miss?")])[0]
        self.assertIn("\nround's question: Which one did you miss?", told)

    def test_a_question_without_the_rounds_words_is_a_miss(self) -> None:
        folder = self.run_folder()
        self.asked_file("team,balance,The pool,Which Pokemon did you miss?")
        *_, said = self.a_round("About your team: which Pokemon did you want?")
        self.assertIn(' one: skipped, the question does not hold the round\'s question after "About your team:": ', said)
        self.assertFalse((folder / "ask.txt").exists())
        self.assertEqual(self.script.MISSED, {"one": {"team": 1}})

    def test_without_the_file_or_with_a_bad_one_the_call_is_the_same(self) -> None:
        folder = self.run_folder()

        def once() -> tuple:
            for left in ("ask.txt", "ask.last.json"):
                (folder / left).unlink(missing_ok=True)
            self.script.MISSED.clear()  # each file on its own: a miss would move the run on to another topic
            command, _, _, said = self.a_round("About your team: full?")
            return command, (folder / "ask.last.json").read_text(), said

        command, mark, said = once()
        # byte for byte what it was before there was a file: the brief, the facts and the mark
        self.assertEqual(command[command.index("--system-prompt") + 1], self.script.BRIEF)
        self.assertEqual(command[2], "\n".join((
            "## one", "type BUG, starter ?, travels as a flyer, 2 badges, 2:01 of play", "party (species:level): ?",
            "no boss fight to ask about",
            f'topic team: begin the question with "About your team:" and ask about: {self.script.TOPICS[1][3]}')))
        self.assertEqual(mark, '{"playtime": 7300, "badges": 2, "bosses": 0, "topic": "team"}')
        self.assertNotIn("questions.csv", said)
        row = self.HEADER + "team,balance,x,"
        for text, why in (("", "lacks a column"), ("topic,question\nteam,Why?\n", "lacks a column"), (self.HEADER, ""),
                          (self.HEADER + "weather,balance,x,Why?\n", "line 2 left out, unknown topic 'weather'"),
                          (row + "\n", "it has no question"), (row + "Why, then?\n", "more cells than columns"),
                          (row + "Did the music fit?\n", "not asked about 'music'"),
                          (row + "Was the VS screen long?\n", "not asked about 'VS screen'"),
                          (row + "Did the type aura help?\n", "not asked about 'aura'"),
                          (row + "Was an animation slow?\n", "not asked about 'animation'"),
                          (row + "Which sounds stayed?\n", "not asked about 'sounds'"),
                          (row + '"Why?\nteam,balance,x,Was it raining?\n', "it cannot be read"),  # a quote never closed
                          (row + '"Why did you\nstop?"\n', "its question holds a line break"),
                          (row + "Why did you\x00 stop?\n", "a character that cannot be printed"),
                          (row + "Why did you\x07 stop?\n", "a character that cannot be printed"),
                          (row + 'Was the "gym" hard?\n', "write it without double quotes"),
                          (b"\xff\xfe\x00", "it cannot be read"), (None, "it cannot be read")):
            with self.subTest(text):
                if text is None:
                    self.script.QUESTIONS.unlink()
                    self.script.QUESTIONS.mkdir()  # there, and no file that can be opened
                else:
                    self.script.QUESTIONS.write_bytes(text if isinstance(text, bytes) else text.encode())
                again, kept, said = once()
                self.assertEqual((again, kept), (command, mark))
                self.assertIn(why, said)

    def test_a_row_left_out_leaves_the_other_rows(self) -> None:
        self.asked_file("weather,balance,x,Why?", "team,balance,x,Did it sound right?", "team,balance,x,Why\x00?",
                        'team,balance,x,Was the "gym" hard?', 'team,balance,x,"Why\nthen?"', "team,balance,x,Was it raining?")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.script.round_questions(), [("team", "Was it raining?")])
        folder = self.run_folder()
        _, told, _, _ = self.a_round("About your team: Was it raining?")
        self.assertIn("\nround's question: Was it raining?", told)
        self.assertEqual((folder / "ask.txt").read_text(), "About your team: Was it raining?\n")

    def pauses(self, badges: int = 0) -> None:
        """A made-up clock, made-up runs with `badges` and a stand-in that answers for every run; self.calls holds
        (minute, names) of each call."""
        self.minute, self.calls, self.failing, self.said = 0, [], False, io.StringIO()
        self.badges, began = collections.defaultdict(lambda: badges), time.time()
        self.script.EVERY = 20
        self.script.time = types.SimpleNamespace(time=lambda: began + 60 * self.minute, strftime=time.strftime)
        self.script.status = lambda name: {"state": "playing", "badges": self.badges[name], "playtime": 360}

        def reply(told: str, asked: int) -> str:
            names = re.findall(r"(?m)^## (.+)$", told)
            self.calls.append((self.minute, names))
            if self.failing:
                raise ValueError("claude ended with 1")
            openers = re.findall(r'begin the question with "([^"]+)"', told)
            return json.dumps({name: f"{opener} how was it?" for name, opener in zip(names, openers)})

        self.script.ask = reply

    def look(self, *minutes: int) -> None:
        """A look at each of these minutes; a question of the look before has been taken and answered."""
        for self.minute in minutes:
            for waiting in self.root.glob("*/ask.txt"):
                waiting.unlink()
            with contextlib.redirect_stdout(self.said):
                with contextlib.suppress(ValueError):  # as main() does for a call that failed
                    self.script.interview()

    def test_looks_with_nothing_to_tell_pay_no_call_and_say_so_once(self) -> None:
        self.run_folder()
        self.pauses()
        self.asked_file("weather,balance,x,Why?")  # its fault is said with a call, not at every look
        self.look(*range(100))
        self.assertEqual(self.calls, [])
        self.assertEqual(self.said.getvalue().count("\n"), 1, self.said.getvalue())
        self.badges["one"] = 1
        self.look(100)
        self.assertIn("line 2 left out", self.said.getvalue())
        self.look(101)  # something was asked in between: said again
        self.assertEqual(self.said.getvalue().count(" nothing new to ask about\n"), 2, self.said.getvalue())

    def test_a_short_game_is_asked_at_the_next_look_and_again_only_after_the_pause(self) -> None:
        folder = self.run_folder()
        self.pauses()
        self.look(*range(6))
        self.badges["one"] = 1
        self.look(6)
        self.assertEqual(self.calls, [(6, ["one"])])
        self.badges["one"] = 2  # a Badge and a boss fight in the pause change nothing
        write(folder / "battles.csv", self.FIGHT)
        self.look(*range(7, 26))
        self.assertEqual(len(self.calls), 1)
        self.look(26)
        self.assertEqual(self.calls[1:], [(26, ["one"])])
        self.look(*range(27, 90))  # the pause is over and nothing is new
        self.assertEqual(len(self.calls), 2)

    def test_a_failed_call_is_not_paid_again_before_the_pause_has_passed(self) -> None:
        self.run_folder()
        self.pauses(badges=1)
        self.failing = True
        self.look(*range(41))
        self.assertEqual([minute for minute, _ in self.calls], [0, 20, 40])

    def test_each_run_has_its_own_pause_and_one_call_takes_those_due_together(self) -> None:
        for name in ("one", "two"):
            self.run_folder(name)
        self.pauses()
        for minute in range(50):
            if minute in (3, 9):
                self.badges["one" if minute == 3 else "two"] = 1
            if minute == 25:
                self.badges.update(one=2, two=2)
            if minute == 40:
                self.badges.update(one=3, two=3)
            self.look(minute)
        # minute 40: "one" was last asked at 25, "two" at 29
        self.assertEqual(self.calls, [(3, ["one"]), (9, ["two"]), (25, ["one"]), (29, ["two"]), (45, ["one"]), (49, ["two"])])
        self.calls.clear()
        self.badges.update(one=4, two=4)
        self.look(100)
        self.assertEqual(self.calls, [(100, ["one", "two"])])

    def test_a_script_started_again_goes_by_the_time_of_the_last_question(self) -> None:
        folder = self.run_folder()
        self.pauses(badges=1)
        self.look(0)
        written = self.script.time.time()
        os.utime(folder / "ask.last.json", (written, written))
        self.script.CALLED.clear()  # what a new start does not have
        self.badges["one"] = 2
        self.look(*range(1, 20))
        self.assertEqual(len(self.calls), 1)
        self.look(20)
        self.assertEqual([minute for minute, _ in self.calls], [0, 20])

    def test_a_last_question_dated_in_the_future_holds_nothing_up(self) -> None:
        folder = self.run_folder()
        self.pauses(badges=1)
        write(folder / "ask.last.json", "{}")
        ahead = self.script.time.time() + 3600
        os.utime(folder / "ask.last.json", (ahead, ahead))
        self.look(0)
        self.assertEqual(self.calls, [(0, ["one"])])

    def test_a_run_that_cannot_be_read_is_said_once_not_at_every_look(self) -> None:
        self.run_folder()
        self.pauses()

        def damaged(name: str) -> dict:
            raise ValueError("cut short")

        readable, self.script.status = self.script.status, damaged
        self.look(*range(5))
        self.assertEqual(self.said.getvalue().count(" one: skipped, "), 1, self.said.getvalue())
        self.script.status = readable
        self.look(5)
        self.script.status = damaged
        self.look(6)  # it could be read in between: said again
        self.assertEqual(self.said.getvalue().count(" one: skipped, "), 2, self.said.getvalue())

    def test_the_script_looks_every_minute_while_a_launcher_runs(self) -> None:
        looks, slept = [], []
        self.script.EVERY = 20
        self.script.interview = lambda: looks.append(len(slept))
        self.script.playing = lambda: len(slept) < 3
        self.script.time = types.SimpleNamespace(time=lambda: 60 * len(slept), sleep=slept.append, strftime=time.strftime)
        with mock.patch.object(sys, "argv", ["interview.py"]), contextlib.redirect_stdout(io.StringIO()):
            self.script.main()
        self.assertEqual((looks, slept), ([0, 1, 2], [60, 60, 60]))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_the_proposals_form_takes_a_question_and_does_not_ask_for_one(self) -> None:
        """proposal-round.js run as the body of a function, with stand-ins for the Workflow tool's: no agent."""
        probe = """
const source = require('fs').readFileSync(process.argv[1], 'utf8').replace('export ', '')
const run = new (Object.getPrototypeOf(async () => {}).constructor)('args', 'agent', 'parallel', 'log', source)
const seen = {}
const item = { seat: { name: 's', role: 'r', report_by: 5 }, owner_team: 'o', teams: ['story'], papers: ['p'] }
run({ step: 'proposals', round: 'made-up', question: 'q', items: [item] },
  async (prompt, opts) => { Object.assign(seen, { prompt, form: opts.schema }); return {} },
  all => Promise.all(all.map(one => one())), () => {}).then(() => console.log(JSON.stringify(seen)))
"""
        done = subprocess.run(["node", "-e", probe, str(REPO / "agents/orchestrator/workflows/proposal-round.js")],
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        seen = json.loads(done.stdout)
        field = seen["form"]["properties"]["questions"]
        self.assertNotIn("questions", seen["form"]["required"])
        self.assertIn("proposals_file", seen["form"]["required"])
        self.assertEqual(field["items"]["required"], ["proposal", "team", "topic", "question"])
        self.assertEqual(field["items"]["properties"]["topic"]["enum"], list(self.script.OPENERS))
        self.assertIn("names ONE question", seen["prompt"])
        self.assertIn("the orchestrator decides whether another agent takes it", seen["prompt"])


class ShowcaseData(Folder):
    def run_script(self, clerk: str | None = None) -> subprocess.CompletedProcess:
        """showcase_data.py in a folder of its own (it writes sprites.png there) over links to the game's files, with
        `clerk`, if given, as the TM clerk's list in place of the game's."""
        copy("showcase/showcase_data.py", self.root)
        (self.root / "app/data/scripts").mkdir(parents=True)
        for folder in ("app", "app/data", "app/data/scripts"):
            for entry in (REPO / folder).iterdir():
                if not (self.root / folder / entry.name).exists():
                    (self.root / folder / entry.name).symlink_to(entry)
        if clerk is not None:
            listed = self.root / "app/data/scripts/tm_shop.inc"
            listed.unlink()  # the link, so that the game's own file is not written through it
            listed.write_text(clerk)
        return subprocess.run([sys.executable, "showcase/showcase_data.py"], cwd=self.root, capture_output=True, text=True)

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "Pillow is not installed")
    def test_battle_items_are_a_list_of_their_own(self) -> None:
        done = self.run_script()
        self.assertEqual(done.returncode, 0, done.stderr)
        data = json.loads(done.stdout.removeprefix("window.MT=").rstrip().removesuffix(";"))
        counts = {"Focus Sash": 7, "Assault Vest": 9, "Life Orb": 11, "Choice Scarf": 13, "Choice Band": 14, "Choice Specs": 14}
        evolution = {name for _, names in data["evoItems"] for name in names}
        self.assertEqual(evolution & set(counts), set())
        self.assertEqual(data.get("battleItems"), [{"name": n, "badges": b, "once": True} for n, b in counts.items()])

    def test_an_item_the_script_does_not_know_stops_it(self) -> None:
        done = self.run_script("\t.2byte ITEM_TM100\n\t.2byte ITEM_FIRE_STONE\n\t.2byte ITEM_LEFTOVERS\n\tpokemartlistend\n")
        self.assertEqual((done.returncode, done.stdout), (1, ""), done.stderr)
        self.assertIn("ITEM_LEFTOVERS", done.stderr)


if __name__ == "__main__":
    unittest.main()
