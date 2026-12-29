#!/usr/bin/env python3
"""Checks of the tools that need no build and no emulator: python3 tests/tools_check.py

The exit codes a script can trust (check_sets.py, fleet.sh check, screens.py, lag_survey.py), how the story check reads
`--bosses`, and worktree.sh's look at the build. What would need the ROM or an emulator is stood in for."""
import argparse
import ast
import contextlib
import io
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import time
import types
import unittest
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
    def check(self, story: int, sim: int) -> subprocess.CompletedProcess:
        """`fleet.sh check` with a stand-in `uv`, which ends as told and writes the simulator's rows."""
        script = copy("agents/players/fleet.sh", self.root)
        uv = self.root / "bin/uv"
        write(uv, '#!/bin/sh\necho "output of $2"\n'
                  f'case "$2" in *story_check.py) exit {story} ;; esac\n'
                  'while [ $# -gt 0 ]; do [ "$1" = --out ] && echo row > "$2"; shift; done\n'
                  f"exit {sim}\n")
        uv.chmod(0o755)
        return subprocess.run(["sh", script, "check", "TYPES=FIRE"], capture_output=True, text=True,
                              env=dict(os.environ, PATH=f"{uv.parent}:{os.environ['PATH']}"))

    def test_exit_code(self) -> None:
        for story, sim, expected in ((0, 0, 0), (1, 0, 1), (0, 1, 1)):
            with self.subTest(story=story, sim=sim):
                done = self.check(story, sim)
                self.assertEqual(done.returncode, expected, done.stderr)
                self.assertIn("story_check.py", done.stdout)  # the last lines, printed either way
                self.assertIn("sim-fire.csv", done.stdout)    # the simulator ran and its rows are counted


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
    def pictures(self, tm_taught: bool) -> int:
        """screens.py's picture of a Pokémon learning a move, on a stand-in game: with no TM to teach it is a problem."""
        class Run:
            def screen(self): return "MainCB2" if tm_taught else "CB2_Overworld"  # MainCB2: the move to forget
            def press(self, *args, **more): pass

        gba = mock.MagicMock(ROM_START=0, AGENTS=self.root)
        emu = gba.launch.return_value
        emu.symbols, emu.rom = {"gMonotypeHarnessInfo": 0, "gBagPosition": 0}, bytes(18)
        story_check = types.SimpleNamespace(Run=Run, function_names=dict, gba=gba, WARP_DESTINATION=0, MENU_CURSOR=0)
        stands_in = {"story_check": story_check, "PIL": mock.MagicMock(), "play": mock.MagicMock(), "play.common": mock.MagicMock()}
        with mock.patch.dict(sys.modules, stands_in), \
                mock.patch.object(sys, "argv", ["screens.py", str(self.root / "out"), "learn"]), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as end:
            runpy.run_path(str(REPO / "tests/play/screens.py"), run_name="__main__")
        return end.exception.code

    def test_exit_code(self) -> None:
        self.assertEqual(self.pictures(tm_taught=True), 0)
        self.assertEqual(self.pictures(tm_taught=False), 1)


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
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
        self.script = copy("agents/teams/worktree.sh", self.main)
        write(self.main / "app/.gitignore", "*.gba\n")
        self.source = self.main / "app/main.c"
        write(self.source, "int x;\n")
        for command in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "one"]):
            subprocess.run(["git", *command], cwd=self.main, env=self.env, check=True)

    def build(self, seconds_from_now: int) -> None:
        rom = self.main / "app/pokeemerald.gba"
        write(rom, "rom")
        when = time.time() + seconds_from_now
        os.utime(rom, (when, when))

    def make_worktree(self) -> subprocess.CompletedProcess:
        return subprocess.run(["sh", self.script, "T-1"], env=self.env, capture_output=True, text=True)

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
        subprocess.run(["git", "config", "status.showUntrackedFiles", "no"], cwd=self.main, env=self.env, check=True)
        self.test_new_file_not_committed()

    def test_build_of_this_commit(self) -> None:
        self.build(60)
        done = self.make_worktree()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue((self.root / "wt/T-1/app/pokeemerald.gba").exists())


if __name__ == "__main__":
    unittest.main()
