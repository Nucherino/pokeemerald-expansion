"""conf.py, the reader of the settings files: python3 -m unittest discover -s agents/orchestrator/tests"""
import sys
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

    def test_every_settings_file_can_be_read(self) -> None:
        for path in sorted((HERE.parents[1] / "config").glob("*.yaml")):
            with self.subTest(file=path.name):
                self.assertTrue(conf.load(path))


if __name__ == "__main__":
    unittest.main()
