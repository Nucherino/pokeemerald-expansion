"""The tuning scripts from before the 27 bands write only with the owner's yes (agents/sim/owner_yes.py):
python3 -m unittest discover -s agents/sim/calibration/tests -p test_tuning_guard.py

Each test works in a temporary copy of what the scripts read, so a guard that fails changes nothing here. Without the
switch the copy holds the repository's boss data and committed results; with it, data made up here (MADE_UP), so that
a change to a boss does not fail the test. No ROM, no emulator: for the shell scripts the programs they would start
are stand-ins.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RESULTS = ["agents/results/sim_r5b_FIRE.csv", "agents/results/sim_r5b_WATER.csv"]
PARTY = "app/src/data/trainers.party"
BOSSES, RIVALS = "app/src/monotype/data/bosses.h", "app/src/monotype/data/rivals.h"
COPIED = RESULTS + [PARTY, BOSSES, RIVALS, "app/src/monotype/sim.c", "app/include/constants/pokemon.h"]
ROUND = """TEAMS = {"ROXANNE_SWAPS": (None, [("Geodude", 12, "Tackle/Rock Throw")])}
SETS = {"ROXANNE": ("FIGHTING STEEL", "FLYING", "WATER")}
"""
# script -> (its arguments, the files it writes)
SCRIPTS = {
    "gym_round.py": (["../round.py"], [PARTY, BOSSES]),
    "gym_level.py": (RESULTS, [PARTY, "agents/results/gym_level.json"]),
    "rival_shift.py": (RESULTS, [BOSSES, RIVALS, "agents/results/shift_history_at_level.csv"]),
    "floor.py": (RESULTS, [BOSSES, RIVALS]),
}
SHELL = {"tune_loop.sh": ["1", "t"], "overnight.sh": []}


def shifts(table: str, rows: int) -> str:
    return f"// {table} SHIFTS BEGIN\n" + "    {0},\n" * rows + f"    // {table} SHIFTS END\n"


# What the run with the switch reads: one Gym, shift tables at zero, and lost battles that call for a change.
LOSSES = "boss,type,phase,level_offset,outcome\n" + "".join(
    f"{boss},FIRE,sample,0,lost\n" for boss in ("ROXANNE_1", "SIDNEY", "BRENDAN_RUSTBORO_MUDKIP"))
MADE_UP = {
    **dict.fromkeys(RESULTS, LOSSES),
    PARTY: "=== TRAINER_ROXANNE_1 ===\nDouble Battle: No\nParty Size: 1\n\nGeodude\nLevel: 10\n- Tackle\n",
    BOSSES: "{TRAINER_ROXANNE_1, TRAINER_ROXANNE_2, {0, 0, 0}},\n" + shifts("GYM", 8) + shifts("LEAGUE", 7),
    # rival_shift.py moves no rival: that it wrote shows because a rewrite drops the "= 0"
    RIVALS: shifts("RIVAL", 6) + shifts("WALLY", 2).replace("{0}", "{[TYPE_FIRE] = 0}", 1),
    "app/src/monotype/sim.c": "{TRAINER_ROXANNE_1, 10},\n",
}


class TuningGuard(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = Path(folder.name)
        self.repo = self.top / "repo"
        for name in COPIED + [f"agents/sim/{p.name}" for p in (ROOT / "agents/sim").iterdir() if p.is_file()]:
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, self.repo / name)
        (self.top / "round.py").write_text(ROUND)

    def files(self) -> dict:
        return {str(p.relative_to(self.repo)): p.read_bytes() for p in self.repo.rglob("*") if p.is_file()}

    def run_in_copy(self, command: list, **env) -> subprocess.CompletedProcess:
        base = {k: v for k, v in os.environ.items() if k != "OWNER_YES"}
        return subprocess.run(command, cwd=self.repo, env={**base, "PYTHONDONTWRITEBYTECODE": "1", **env},
                              capture_output=True, text=True, timeout=60)

    def test_python_scripts_write_nothing_without_the_switch(self):
        before = self.files()
        for script, (args, written) in SCRIPTS.items():
            with self.subTest(script):
                done = self.run_in_copy([sys.executable, f"agents/sim/{script}", *args])
                self.assertEqual(done.returncode, 2, done.stderr)
                self.assertIn("Nothing was written", done.stdout)
                for name in written:
                    self.assertIn(f"would write {name} ", done.stdout)
                self.assertEqual(self.files(), before)

    def test_python_scripts_write_with_the_switch(self):
        for name, text in MADE_UP.items():
            (self.repo / name).write_text(text)
        before = self.files()
        for script, (args, written) in SCRIPTS.items():
            with self.subTest(script):
                for name, data in before.items():  # each script starts from the same files
                    (self.repo / name).write_bytes(data)
                done = self.run_in_copy([sys.executable, f"agents/sim/{script}", *args, "--owner-yes"])
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertNotIn("Nothing was written", done.stdout)
                after = self.files()
                for name in written:
                    self.assertNotEqual(after.get(name), before.get(name), name)
                if script == "floor.py":  # two tables share bosses.h: the second must not undo the first
                    for table in ("GYM", "LEAGUE"):
                        block = re.compile(rf"// {table} SHIFTS BEGIN\n.*?// {table} SHIFTS END".encode(), re.S)
                        self.assertNotEqual(block.search(after[BOSSES])[0], block.search(before[BOSSES])[0], table)

    def test_shell_scripts_start_nothing_without_the_variable(self):
        stand_ins, started = self.top / "bin", self.top / "started"
        stand_ins.mkdir()
        for program in ("git", "make", "nice", "nohup", "python3", "setsid", "uv"):
            (stand_ins / program).write_text(f'#!/bin/sh\necho "{program} $*" >> "{started}"\n')
            (stand_ins / program).chmod(0o755)
        before = self.files()
        for script, args in SHELL.items():
            for env in ({}, {"OWNER_YES": "0"}):
                with self.subTest(script, **env):
                    done = self.run_in_copy(["sh", f"agents/sim/{script}", *args],
                                            PATH=f"{stand_ins}{os.pathsep}{os.environ['PATH']}", **env)
                    self.assertEqual(done.returncode, 2, done.stderr)
                    self.assertIn("nothing was started", done.stdout)
                    self.assertFalse(started.exists())
                    self.assertEqual(self.files(), before)

    def test_shell_scripts_pass_the_switch_on(self):
        for script in SHELL:
            calls = [line for line in (ROOT / "agents/sim" / script).read_text().splitlines()
                     if not line.startswith("#") and any(f"python3 agents/sim/{name}" in line for name in SCRIPTS)]
            self.assertTrue(calls, script)
            for line in calls:
                self.assertIn("--owner-yes", line, script)


if __name__ == "__main__":
    unittest.main()
