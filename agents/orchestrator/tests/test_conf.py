"""conf.py, the reader of the settings files: python3 -m unittest discover -s agents/orchestrator/tests"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402

try:
    import yaml
except ImportError:  # not installed everywhere: conf.py exists so that nothing has to be
    yaml = None

GOOD = """\
# a comment
name: the pool          # and one after a value
slots: 18
share: 0.85
on_purpose: true
nothing: null
quoted: "yes: a text # with all of it"
single: 'it''s one'
date: "2026-12-29"
list: [a, 2, "c, d", true]
empty: []
nested:
  deeper:
    key: value
  jobs:
    - kind: sim
      emulators: 4
      needs: [rom, save]
    - kind: check
      emulators: 3
  words:
    - one
    - "two words"
paths:
- app/**
- "agents/mcp/*.py"
agents/players/batch.sh:
  model: haiku
"""


class Conf(unittest.TestCase):
    def test_what_it_reads(self) -> None:
        self.assertEqual(conf.loads(GOOD), {
            "name": "the pool", "slots": 18, "share": 0.85, "on_purpose": True, "nothing": None,
            "quoted": "yes: a text # with all of it", "single": "it's one", "date": "2026-12-29", "list": ["a", 2, "c, d", True],
            "empty": [], "nested": {"deeper": {"key": "value"},
                                    "jobs": [{"kind": "sim", "emulators": 4, "needs": ["rom", "save"]}, {"kind": "check", "emulators": 3}],
                                    "words": ["one", "two words"]},
            "paths": ["app/**", "agents/mcp/*.py"], "agents/players/batch.sh": {"model": "haiku"}})
        self.assertEqual(conf.loads("- a\n- b: 1\n  c: 2\n"), ["a", {"b": 1, "c": 2}])
        self.assertEqual(conf.loads("\n# nothing\n"), {})

    def test_what_it_refuses(self) -> None:
        for text, why in (("a:\tb\n", "a tab"), ("a:\n   b: 1\n", "not by twos"), ("a: 1\na: 2\n", "twice"),
                          ("a: yes\n", "in quotes"), ("a: No\n", "in quotes"), ("a: 2026-12-29\n", "in quotes"),
                          ("a: 0123\n", "in quotes"), ("a: {b: 1}\n", "in quotes"), ("a: &x 1\n", "in quotes"),
                          ("a: |\n  text\n", "in quotes"), ("a: b: c\n", "in quotes"), ("a: 1:30\n", "in quotes"),
                          ("a: [1, 2\n", "must end on its line"), ("a: [1, [2]]\n", "plain values"),
                          ("a: 'it's'\n", "does not end"), ('a: "x\n', "does not end"), ("just words\n", "neither"),
                          ("a: 1\n  b: 2\n", "deeper"), ("  a: 1\n", "first line is indented"),
                          ("- a\nb: 1\n", "in the middle of a list"), ("a:\n  - 1\n  b: 2\n", "in the middle of a list"),
                          ("-\n", "nothing in it"), ("a: True\n", "in quotes")):
            with self.subTest(text=text):
                with self.assertRaisesRegex(conf.ConfError, why):
                    conf.loads(text, "made-up.yaml")
        with self.assertRaisesRegex(conf.ConfError, "made-up.yaml, line 3"):
            conf.loads("a: 1\nb: 2\nc: yes\n", "made-up.yaml")

    @unittest.skipUnless(yaml, "PyYAML is not installed here")
    def test_the_same_as_another_reader(self) -> None:
        self.assertEqual(conf.loads(GOOD), yaml.safe_load(GOOD))
        files = sorted((HERE.parents[1] / "config").glob("*.yaml"))
        self.assertGreaterEqual(len(files), 2)
        for path in files:
            with self.subTest(file=path.name):
                self.assertEqual(conf.load(path), yaml.safe_load(path.read_text()))

    AWKWARD = ["x 'y # z'", "- a", "-", "- - a", "1_000", "+1", "1.", "-012", "0b11", "0o17", "0x1F", "1e5", "1.5e3", ".5", "-.5", "+.5",
               "true", "True", "TRUE", "false", "null", "Null", "~", "yes", "Yes", "on", "OFF", "y", "N", ".inf", "-.inf", ".NaN",
               "2026-12-29", "2026-12-29 10:00:00", "12:30", "1:2:3", "]", "[", "=", "<<", "!x", "&a", "*a", "|", ">", "%x", "@x", "`x`",
               "a*b", "app/**", "*.py", "a *b", "a b", "a  b", "a-b", "a - b", "a/b.c", ".claude/agents/x.md", "/x", "./x", "...x", "x#y", "x #y", "x: y", "x:", ":x",
               "a,b", "a, b", "(x)", "x?", "?x", "? x", "x's", '"x" y', "'x' y", "{}", "{a}", "[]", "[a]", "[a, b]", "[a,, b]", "[- a]",
               "0", "-0", "7", "-7", "0.0", "3.14", "00", "1 2", "1x", "x1", "é", "x\\n", "''", '""', "'a''b'", '"a\\"b"', "' x '",
               "123456789012345678901234567890", "0." + "1" * 30]

    @unittest.skipUnless(yaml, "PyYAML is not installed here")
    def test_awkward_lines_are_refused_or_read_as_the_other_reader_reads_them(self) -> None:
        """Each awkward word as a value, a list item, an item in brackets and a key. Refusing is always right;
        reading it differently from PyYAML never is."""
        read = refused = 0
        for word in self.AWKWARD:
            for text in (f"a: {word}\n", f"- {word}\n", f"a: [{word}, x]\n", f"{word}: 1\n", f"a:\n  {word}: 1\n", f"a:\n  - {word}\n"):
                with self.subTest(text=text):
                    try:
                        mine = conf.loads(text)
                    except conf.ConfError:
                        refused += 1
                        continue
                    read += 1
                    self.assertEqual(mine, yaml.safe_load(text))
        self.assertGreater(read, 80)  # the test is of both: enough is read, and plenty is refused
        self.assertGreater(refused, 200)

    def test_characters_that_readers_do_not_agree_on(self) -> None:
        """A no-break space, a line mark, a carriage return and the like: one reader ends a line or a word there and
        another does not, so the file is not read at all, wherever the character stands."""
        for mark in ("\xa0", "\x7f", "\u2028", "\u2029", "\x85", "\r", "\x0c", "\x00", "\x1b", "\ufeff"):
            for text in (f"a: b{mark}c\n", f"a:{mark}b\n", f"a: b\n{mark}c: d\n", f'a: "b{mark}c"\n', f"a: b  # said{mark}\n", f"a: b{mark}\nc: d\n", f"{mark}a: b\n"):
                with self.subTest(text=text), self.assertRaisesRegex(conf.ConfError, rf"text, line [12]: a character that is not plain text \(U\+{ord(mark):04X}\)"):
                    conf.loads(text)
        self.assertEqual(conf.loads('a: "the Pokémon\'s colours — and more"\n'), {"a": "the Pokémon's colours — and more"})  # letters and marks of other languages are text

    def test_only_its_own_error(self) -> None:
        for text in ("a: " + "9" * 5000 + "\n", "".join("  " * level + "a:\n" for level in range(3000)), "a:\n" * 3 + "- " * 2000 + "x\n"):
            with self.assertRaises(conf.ConfError):
                conf.loads(text)
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "latin.yaml").write_bytes(b"a: caf\xe9\n")
            with self.assertRaisesRegex(conf.ConfError, "not text in UTF-8"):
                conf.load(Path(folder) / "latin.yaml")

    def test_every_settings_file_can_be_read(self) -> None:
        for path in sorted((HERE.parents[1] / "config").glob("*.yaml")):
            with self.subTest(file=path.name):
                self.assertTrue(conf.load(path))


if __name__ == "__main__":
    unittest.main()
