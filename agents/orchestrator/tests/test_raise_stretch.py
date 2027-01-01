"""raise_stretch.py on a small made-up copy of the files it reads; the game's own files are never opened."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import level_curve  # noqa: E402
import raise_stretch  # noqa: E402

# The trainers a case looks at: id -> the levels of its Pokemon (None: no `Level:` line)
MADE = {
    "ANNA": [20, 21],
    "BEN_1": [22],
    "BEN_2": [50],  # BEN's rematch
    "NORMAN_1": [31, 34, 60, 33],  # Party Size 2: the last two are a swap pair and a spare
    "NORMAN_2": [55],
    "NORMAN_5": [62],
    "OUTSIDER": [7],  # a trainer of another stretch
    "SIDNEY": [67],
    "PHOEBE": [68],
    "STEVEN": [77],  # in no stretch, like PHOEBE
    "GABBY_1": [17],  # in no stretch and started by a common script
    "UNPLACED": [9],  # an entry that no script fights: never listed
    "EDGAR": [55],
    "GRUNT_SPOT_1": [50],
    "WALLY_MAUVILLE": [19],
}
MAPS = {"PetalburgCity_Gym": ["ANNA", "BEN_1"], "Route101": ["OUTSIDER"], "TerraCave_Entrance": ["GRUNT_SPOT_1"],
        "VictoryRoad_1F": ["EDGAR"], "EverGrandeCity_PhoebesRoom": ["PHOEBE"], "MeteorFalls_StevensCave": ["STEVEN"]}
# level_curve.py asks for every Leader and every trainer a story step needs, whatever the stretch
OTHERS = [n for s in level_curve.STRETCHES for n in [s["boss"], *s["required"].split()] if n not in MADE]


def party(levels: dict) -> str:
    """A trainers.party, with a comment that holds lines a careless script would take for real ones."""
    text = "/*\n=== TRAINER_ANNA ===\nLevel: 5\n*/\n\n"
    for name, made in levels.items():
        text += f"=== TRAINER_{name} ===\nName: X\nPic: Hiker\n" + ("Party Size: 2\n" if name == "NORMAN_1" else "")
        for level in made:
            text += "\nAbra @ Oran Berry\n" + ("" if level is None else f"Level: {level}\n") + "IVs: 31 Spe\n- Teleport\n"
        text += "\n/* Level: 9 */\n"
    return text


def make(root: Path, levels: dict, ends: str = "\n"):
    rows = "".join(f"    {{{badges}, 20, 2, 20}},\n" for badges in range(6))
    files = {
        level_curve.TRAINERS: party({**{n: [10] for n in OTHERS}, **levels}),
        level_curve.RIVALS: f"sRivalStages[] =\n{{\n{rows}}};\nsWallyStages[] =\n{{\n{rows}}};\n",
        level_curve.BOSSES: "{TRAINER_NORMAN_1, TRAINER_NORMAN_5, {0}},\n",
        level_curve.QUESTS: "#define MONOTYPE_LEAGUE_SPOTS 3\n#define MONOTYPE_LEAGUE_REMATCHES 4\n",
        level_curve.BATTLE: "sExperienceScalingFactors[] =\n{1, 2};\n",
        level_curve.SPECIES + "/families.h": "[SPECIES_ABRA] =\n{\n    .expYield = 62,\n},\n",
        "app/include/constants/species.h": "",
        raise_stretch.SETUP: "#define REMATCH(trainer1, trainer2, map) {}\n"
                             "[R_BEN] = REMATCH(TRAINER_BEN_1, TRAINER_BEN_2, MAP_ROUTE101),\n"
                             "[R_NORMAN] = REMATCH(TRAINER_NORMAN_1, TRAINER_NORMAN_2, TRAINER_NORMAN_5, MAP_PETALBURG_CITY),\n"
                             "[R_SIDNEY] = REMATCH(TRAINER_SIDNEY, TRAINER_SIDNEY, MAP_EVER_GRANDE_CITY),\n",
    }
    for name, trainers in MAPS.items():
        files[f"app/data/maps/{name}/scripts.inc"] = "".join(f"\ttrainerbattle_single TRAINER_{n}, A, B\n" for n in trainers)
    files["app/data/scripts/gabby.inc"] = "\ttrainerbattle_double TRAINER_GABBY_1, A, B, C\n"
    for file, text in files.items():
        path = root / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.replace("\n", ends).encode("utf-8"))


def up(names: str, add: int) -> dict:
    """MADE with `add` more levels for these trainers."""
    return {n: [level + add for level in made] if n in names.split() else made for n, made in MADE.items()}


class Case(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        make(self.root, MADE)
        self.path = self.root / level_curve.TRAINERS
        self.before = self.path.read_bytes()

    def run_(self, *arguments: str) -> tuple:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = raise_stretch.main(list(arguments), self.root)
        return code, out.getvalue(), err.getvalue()

    def expected(self, names: str, add: int) -> bytes:
        return party({**{n: [10] for n in OTHERS}, **up(names, add)}).encode("utf-8")

    def refused(self, *arguments: str) -> str:
        before = self.path.read_bytes()
        code, out, err = self.run_(*arguments, "--write")
        self.assertEqual((code, out), (1, ""), err)
        self.assertEqual(self.path.read_bytes(), before)
        return err

    def listed(self, out: str) -> dict:
        """The trainers of the table: id -> (old, new)."""
        rows = [line.split() for line in out.splitlines() if "->" in line and line.startswith("  ")]
        return {r[0]: (" ".join(r[1:r.index("->")]), " ".join(r[r.index("->") + 1:])) for r in rows}


class Stretch(Case):
    def test_nothing_is_written_without_the_word(self):
        code, out, err = self.run_("NORMAN_1", "--leader", "34", "--add", "12")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.listed(out), {"ANNA": ("20 21", "32 33"), "BEN_1": ("22", "34"),
                                            "NORMAN_1": ("31 34 60 33", "43 46 72 45")})
        self.assertIn("Nothing is written", out)
        self.assertEqual(self.path.read_bytes(), self.before)

    def test_write_changes_those_levels_and_no_other_byte(self):
        code, _, err = self.run_("trainer_norman_1", "--leader", "34", "--add", "12", "--write")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.path.read_bytes(), self.expected("ANNA BEN_1 NORMAN_1", 12))

    def test_line_ends_stay(self):
        make(self.root, MADE, "\r\n")
        code, _, err = self.run_("NORMAN_1", "--leader", "34", "--add", "12", "--write")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.path.read_bytes(), self.expected("ANNA BEN_1 NORMAN_1", 12).replace(b"\n", b"\r\n"))

    def test_second_run_is_refused(self):
        self.assertEqual(self.run_("NORMAN_1", "--leader", "34", "--add", "12", "--write")[0], 0)
        self.assertIn("46 in the file, not 34", self.refused("NORMAN_1", "--leader", "34", "--add", "12"))

    def test_rematch_is_left_out_and_raised_when_named(self):
        _, out, _ = self.run_("NORMAN_1", "--leader", "34", "--add", "12")
        self.assertIn("rematches: BEN_2, NORMAN_2, NORMAN_5\n", out)
        code, out, err = self.run_("NORMAN_1", "--leader", "34", "--add", "12", "--also", "TRAINER_BEN_2",
                                   "--also", "ANNA", "--write")
        self.assertEqual(code, 0, err)
        self.assertIn("rematches: NORMAN_2, NORMAN_5\n", out)
        self.assertEqual(self.path.read_bytes(), self.expected("ANNA BEN_1 BEN_2 NORMAN_1", 12))  # ANNA once

    def test_trainers_in_no_stretch_are_listed_and_raised_when_named(self):
        _, out, _ = self.run_("NORMAN_1", "--leader", "34", "--add", "12")
        self.assertIn("in no stretch of level_curve.py: PHOEBE, STEVEN, GABBY_1\n", out)
        code, out, err = self.run_("NORMAN_1", "--leader", "34", "--add", "12", "--also", "STEVEN", "GABBY_1", "--write")
        self.assertEqual(code, 0, err)
        self.assertIn("in no stretch of level_curve.py: PHOEBE\n", out)
        self.assertEqual(self.path.read_bytes(), self.expected("ANNA BEN_1 NORMAN_1 STEVEN GABBY_1", 12))

    def test_spots_league_rival_and_wally(self):
        code, out, err = self.run_("SIDNEY", "--leader", "67", "--add", "3")
        self.assertEqual(code, 0, err)
        self.assertEqual(sorted(self.listed(out)), ["EDGAR", "SIDNEY"])
        self.assertIn("grunts at the legendary spots: GRUNT_SPOT_1\n", out)
        self.assertIn("in no stretch of level_curve.py: PHOEBE, STEVEN, GABBY_1\n", out)
        self.assertIn("rematches: NORMAN_5\n", out)
        self.assertIn("rivals.h (in this stretch: the rival's fight 6, Wally's fight 2)", out)
        code, _, err = self.run_("SIDNEY", "--leader", "67", "--add", "3", "--also", "GRUNT_SPOT_1", "PHOEBE", "--write")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.path.read_bytes(), self.expected("EDGAR SIDNEY GRUNT_SPOT_1 PHOEBE", 3))


class Refusals(Case):
    def test_above_100_names_the_trainer(self):
        err = self.refused("NORMAN_1", "--leader", "34", "--add", "41")  # the spare, 60, would be 101
        self.assertIn("NORMAN_1 (level 60)", err)
        self.assertNotIn("ANNA", err)
        self.assertEqual(self.run_("NORMAN_1", "--leader", "34", "--add", "40")[0], 0)  # 100 itself is allowed

    def test_a_pokemon_without_a_level_is_100(self):
        make(self.root, {**MADE, "ANNA": [20, None]})
        self.assertIn("ANNA (level 100)", self.refused("NORMAN_1", "--leader", "34", "--add", "1"))

    def test_names_and_numbers(self):
        self.assertIn("rivals.h", self.refused("NORMAN_1", "--leader", "34", "--add", "1", "--also", "WALLY_MAUVILLE"))
        self.assertIn("TRAINER_NOBODY is not in", self.refused("NORMAN_1", "--leader", "34", "--add", "1",
                                                              "--also", "NOBODY"))
        for add in ("0", "-5"):
            self.assertIn("--add is 1 to 99", self.refused("NORMAN_1", "--leader", "34", "--add", add))


if __name__ == "__main__":
    unittest.main()
