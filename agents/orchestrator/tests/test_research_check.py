"""research_check.py on made-up rounds. python3 -m unittest discover -s agents/orchestrator/tests"""
import csv
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import research_check  # noqa: E402

SOURCE = {"team": "ui", "title": "A thread", "url": "https://example.org/thread/", "maker": "Maker", "dated": "", "read_on": "2026-12-30",
          "how_read": "direct", "first_hand": "yes", "used_for": "", "players_say": "", "limits": ""}
RIGHT = {"team": "ui", "piece": "Menu frame", "maker": "Maker", "source_url": "https://example.org/art_(v2)", "license": "none stated",
         "may_change": "yes", "may_pass_on": "yes", "credit_asked": "", "limits": "", "checked": "yes", "checked_on": "2026-12-30"}
PROPOSAL = """# The art lead

## A new frame
team: ui

### What
As in [the thread](https://EXAMPLE.org/thread#post-2), and at https://example.org/art_(v2).

### Proposed change
uses: Menu frame
"""


class ResearchCheck(unittest.TestCase):
    def setUp(self) -> None:
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.folder = Path(holder.name)

    def table(self, name: str, *rows: dict, columns: list[str] | None = None) -> None:
        with (self.folder / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, columns or list(research_check.LISTS[name]), extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)

    def round(self, sources=(SOURCE,), rights=(RIGHT,), proposal: str = PROPOSAL) -> None:
        self.table("sources.csv", *sources)
        self.table("rights.csv", *rights)
        (self.folder / "proposals-art.md").write_text(proposal, encoding="utf-8")

    def run_check(self) -> tuple[int, list[str]]:
        before = {path.name: path.read_bytes() for path in self.folder.iterdir()}
        done = subprocess.run([sys.executable, str(HERE.parent / "research_check.py"), str(self.folder)], capture_output=True, text=True, timeout=60)
        self.assertEqual({path.name: path.read_bytes() for path in self.folder.iterdir()}, before)  # it only reads
        self.assertEqual(done.stderr, "")
        return done.returncode, done.stdout.splitlines()

    def test_a_clean_round_ends_with_0_and_one_line_of_counts(self) -> None:
        self.round()
        self.assertEqual(self.run_check(), (0, ["OK: rows in sources.csv: 1, in rights.csv: 1; proposals files: 1, "
                                                "addresses cited: 2, pieces for use: 1; not there: nothing"]))

    def test_the_columns_may_stand_in_another_order(self) -> None:
        self.round()
        self.table("rights.csv", RIGHT, columns=list(reversed(research_check.LISTS["rights.csv"])))
        self.assertEqual(self.run_check()[0], 0)

    def test_a_missing_and_an_unknown_column_are_named(self) -> None:
        self.round()
        self.table("sources.csv", SOURCE | {"note": "x"}, columns=[name for name in SOURCE if name != "read_on"] + ["note"])
        self.assertEqual(self.run_check(), (1, ["sources.csv row 1: no column `read_on`", "sources.csv row 1: unknown column `note`"]))

    def test_a_row_without_its_day_or_its_link_is_named(self) -> None:
        self.round(sources=(SOURCE, SOURCE | {"read_on": ""}, SOURCE | {"url": ""}), rights=(RIGHT, RIGHT | {"piece": "Font", "checked_on": ""}))
        self.assertEqual(self.run_check(), (1, ["sources.csv row 3: no `read_on`", "sources.csv row 4: no `url`", "rights.csv row 3: no `checked_on`"]))

    def test_a_day_is_needed_only_where_the_piece_was_checked(self) -> None:
        self.round(rights=(RIGHT, RIGHT | {"piece": "Font", "checked": "no", "may_change": "no", "may_pass_on": "no", "checked_on": ""}))
        self.assertEqual(self.run_check()[0], 0)

    def test_words_days_and_addresses_that_are_not_allowed(self) -> None:
        self.round(sources=(SOURCE, SOURCE | {"how_read": "guessed", "read_on": "2999-01-01", "url": "see the forum"}),
                   rights=(RIGHT, RIGHT | {"piece": "Font", "may_change": "maybe", "checked_on": "2026-02-30", "license": ""}))
        self.assertEqual(self.run_check(), (1, [
            "sources.csv row 3: `url` is 'see the forum', not a plain http(s) address",
            "sources.csv row 3: `read_on` is '2999-01-01', after today",
            "sources.csv row 3: `how_read` is 'guessed', not direct or search",
            "rights.csv row 3: no `license`",
            "rights.csv row 3: `may_change` is 'maybe', not yes or no",
            "rights.csv row 3: `checked_on` is '2026-02-30', not a day like 2026-12-31"]))

    def test_a_cited_source_without_a_row_is_named(self) -> None:
        self.round(proposal=PROPOSAL + "Players say so (https://example.org/other), see <https://example.org/thread?page=2>.\n")
        self.assertEqual(self.run_check(), (1, [
            "proposals-art.md line 11: https://example.org/other has no row in sources.csv or rights.csv",
            "proposals-art.md line 11: https://example.org/thread?page=2 has no row in sources.csv or rights.csv"]))

    def test_a_piece_for_use_without_three_yes_is_named(self) -> None:
        for column in ("checked", "may_change", "may_pass_on"):
            with self.subTest(column=column):
                self.round(rights=(RIGHT | {column: "no"},))
                self.assertEqual(self.run_check(), (1, [f"proposals-art.md line 10: uses 'Menu frame', but rights.csv row 2 does not say yes to {column}"]))

    def test_a_second_row_that_says_no_is_not_outvoted(self) -> None:
        self.round(rights=(RIGHT, RIGHT | {"may_pass_on": "no"}))
        self.assertEqual(self.run_check(), (1, ["proposals-art.md line 10: uses 'Menu frame', but rights.csv row 3 does not say yes to may_pass_on"]))

    def test_a_piece_for_use_without_a_row_is_named(self) -> None:
        self.round(proposal=PROPOSAL + "- uses: `Title screen`.\n")
        self.assertEqual(self.run_check(), (1, ["proposals-art.md line 11: uses 'Title screen', which has no row in rights.csv"]))

    def test_a_uses_line_dressed_in_markdown_is_read(self) -> None:
        forms = ["**uses:** Menu frame", "**uses**: Menu frame", "`uses: Menu frame`", "_uses:_ Menu frame", "### uses: Menu frame",
                 "> uses: Menu frame", "1. uses: Menu frame", "+ uses: Menu frame", "- [ ] uses: Menu frame", "| uses: Menu frame |",
                 "uses : Menu frame", "uses\uff1a Menu frame", "2) **Uses:** *Menu frame*.",
                 "a) uses: Menu frame", "b. uses: Menu frame", "- A) uses: Menu frame", "ii. uses: Menu frame", "uses: [Menu frame];"]
        self.round(rights=(RIGHT | {"checked": "no", "may_change": "no", "may_pass_on": "no"},), proposal="\n".join(forms) + "\n")
        self.assertEqual(self.run_check(), (1, [f"proposals-art.md line {number}: uses 'Menu frame', but rights.csv row 2 does not say yes to "
                                                "checked, may_change, may_pass_on" for number in range(1, len(forms) + 1)]))

    def test_a_uses_line_that_cannot_be_read_is_a_fault(self) -> None:
        forms = ["<b>uses:</b> Menu frame", "[uses]: Menu frame", "uses (art): Menu frame", "| uses | Menu frame |"]
        self.round(proposal="\n".join(forms) + "\nIt uses: nothing.\nUsers: many.\n")
        self.assertEqual(self.run_check(), (1, [f"proposals-art.md line {number}: '{form}' is not read; write `uses: PIECE` in plain text"
                                                for number, form in enumerate(forms, 1)]))

    def test_marks_around_a_name_do_not_hide_a_rows_no(self) -> None:
        for written in ("Menu frame.", "`Menu frame`", '"menu  frame"', "**Menu frame**"):
            with self.subTest(written=written):
                self.round(rights=(RIGHT, RIGHT | {"piece": written, "may_change": "no"}))
                self.assertEqual(self.run_check(), (1, ["proposals-art.md line 10: uses 'Menu frame', but rights.csv row 3 does not say yes to may_change"]))
        self.round(rights=(RIGHT | {"piece": "Frame v2."},), proposal="uses: Frame v2.\n")
        self.assertEqual(self.run_check()[0], 0)

    def test_an_address_with_an_apostrophe_or_square_brackets(self) -> None:
        addresses = ["https://example.org/Farfetch'd", "https://example.org/King's_Rock", "https://example.org/wiki/A_[b]"]
        proposal = "[one]({0}), '{1}', [{2}]({2}) and [see {2}].\n'{0}'.\n".format(*addresses)
        self.round(sources=tuple(SOURCE | {"url": address} for address in addresses), proposal=proposal)
        self.assertEqual(self.run_check()[0], 0, self.run_check()[1])
        self.round(proposal=proposal.split("\n")[1] + "\n")
        self.assertEqual(self.run_check(), (1, [f"proposals-art.md line 1: {addresses[0]} has no row in sources.csv or rights.csv"]))

    def test_an_address_joined_to_a_listed_one_is_not_lost(self) -> None:
        listed, other = SOURCE["url"].rstrip("/"), "https://example.org/x"
        joined = ["[{0}]({1})", "[see {0}]({1})", "[{0}][{1}]", "{0}]{1}", "[![i]({0})]({1})", "{0}[{1}"]
        self.round(proposal="".join(form.format(listed, other) + "\n" for form in joined))
        self.assertEqual(self.run_check(), (1, [f"proposals-art.md line {number}: {other} has no row in sources.csv or rights.csv"
                                                for number in range(1, len(joined) + 1)]))
        archived = f"https://web.archive.org/web/2020/{other}"
        self.round(sources=(SOURCE | {"url": archived},), proposal=f"[then]({archived})\n")
        self.assertEqual(self.run_check()[0], 0, self.run_check()[1])

    def test_a_proposals_file_that_is_not_read_is_named(self) -> None:
        for name in ("Proposals.md", "proposals-art.MD"):
            (self.folder / name).write_text(PROPOSAL, encoding="utf-8")
        code, lines = self.run_check()
        self.assertEqual(code, 0)
        self.assertTrue(lines[0].endswith("; not read: Proposals.md, proposals-art.MD"), lines)

    def test_a_round_without_proposals_is_no_fault(self) -> None:
        self.table("sources.csv", SOURCE)
        self.assertEqual(self.run_check(), (0, ["OK: rows in sources.csv: 1, in rights.csv: 0; proposals files: 0, "
                                                "addresses cited: 0, pieces for use: 0; not there: rights.csv, proposals*.md"]))

    def test_proposals_without_lists_have_no_rows(self) -> None:
        (self.folder / "proposals.md").write_text(PROPOSAL, encoding="utf-8")
        code, lines = self.run_check()
        self.assertEqual((code, len(lines)), (1, 3), lines)

    def test_the_guide_names_the_same_columns(self) -> None:
        guide = (HERE.parents[1] / "teams" / "research.md").read_text(encoding="utf-8")
        for name, columns in research_check.LISTS.items():
            with self.subTest(list=name):
                paragraph = next(part for part in guide.split("\n\n") if f"in the round's `{name}`" in " ".join(part.split()))
                runs = re.findall(r"(?:`\w+`,\s+)+`\w+`", re.sub(r"\s*\([^()]*\)", "", paragraph))
                self.assertEqual(re.findall(r"\w+", max(runs, key=len)), list(columns))


if __name__ == "__main__":
    unittest.main()
