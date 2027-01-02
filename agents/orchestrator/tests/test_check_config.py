"""check_config.py on made-up role files and settings and on this repository's own:
python3 -m unittest discover -s agents/orchestrator/tests"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(1, str(Path(__file__).resolve().parent))  # test_routing.py, when this file is run from the root
import conf  # noqa: E402
import pre_push  # noqa: E402

SCRIPT = Path(__file__).resolve().parents[1] / "check_config.py"
REPO = Path(__file__).resolve().parents[3]
ENTRIES = ["mcp__claude-code-remote", "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger"]
LINE = "disallowedTools: " + ", ".join(ENTRIES)


def run(*args: object) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, SCRIPT, *map(str, args)], capture_output=True, text=True)


class CheckConfig(unittest.TestCase):
    def check(self, *header: str, body: str = "You do a job.") -> subprocess.CompletedProcess:
        """Runs the check on a folder with one role file made of these header lines."""
        with tempfile.TemporaryDirectory() as folder:
            roles = Path(folder) / ".claude/agents"
            roles.mkdir(parents=True)
            (roles / "made-up.md").write_text("\n".join(["---", "name: made-up", *header, "---", body, ""]))
            return run(folder, "--only", "session_tools")

    def assert_fault(self, done: subprocess.CompletedProcess, *words: str) -> None:
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        for word in (".claude/agents/made-up.md", *words):
            self.assertIn(word, done.stdout)

    def test_the_repository(self) -> None:
        done = run()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("team-lead", done.stdout)

    def test_file_with_the_line(self) -> None:
        done = self.check(LINE, "tools: Read, Bash")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("made-up", done.stdout)

    def test_file_without_the_line(self) -> None:
        self.assert_fault(self.check("model: sonnet"), "lacks", *ENTRIES)

    def test_one_entry_missing(self) -> None:
        for entry in ENTRIES:
            with self.subTest(entry):
                line = "disallowedTools: " + ", ".join(e for e in ENTRIES if e != entry)
                self.assert_fault(self.check(line), "lacks " + entry)

    def test_line_below_the_header_does_not_count(self) -> None:
        self.assert_fault(self.check(body=LINE), "lacks")

    def test_tools_line_names_one(self) -> None:
        for tools in (["tools: Read, CronCreate"], ["tools: [Read, \"CronCreate\"]"], ["tools:", "  - Read", "  - CronCreate"]):
            with self.subTest(tools):
                self.assert_fault(self.check(LINE, *tools), "tools names CronCreate")

    def test_tools_line_names_one_tool_of_the_server(self) -> None:
        tool = "mcp__claude-code-remote__create_session"
        self.assert_fault(self.check(LINE, "tools: Read, " + tool), "tools names " + tool)

    def test_no_role_files(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            done = run(folder)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("no role file found", done.stdout)


class ToolLists(unittest.TestCase):
    """The rule `tool_lists` (TLS-181): made-up role files and this repository's own."""
    CHECKED = "role files of seats that do not build for a `tools` line"

    def check(self, *header: str, file: str = "made-up.md") -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / ".claude/agents" / file
            path.parent.mkdir(parents=True)
            path.write_text("\n".join(["---", "name: made-up", *header, "---", "tools: Read", ""]))
            done = run(folder, "--only", "tool_lists")
        self.assertEqual(done.stderr, "")
        return done

    def test_the_repository(self) -> None:
        done = run("--only", "tool_lists")
        self.assertEqual((done.returncode, done.stdout), (0, f"checked 7 {self.CHECKED}: 0 faults\n"), done.stderr)

    def test_a_file_with_a_list(self) -> None:
        for tools in (["tools: Read, Bash"], ["tools: [Read, \"Bash\"]"], ["tools:", "  - Read", "  - Bash"],
                      ["tools: Read  # the pictures"]):
            with self.subTest(tools):
                done = self.check(*tools)
                self.assertEqual(done.returncode, 0, done.stdout)

    def test_no_list(self) -> None:
        """A line below the head does not count, and every made-up file here has one."""
        for tools in ([], ["tools:"], ["tools: []"], ["tools: ''"], ["tools: # none yet"], ["Tools: Read"]):
            for file in ("made-up.md", "more/coder.md"):
                with self.subTest(tools=tools, file=file):
                    done = self.check(*tools, file=file)
                    self.assertEqual(done.returncode, 1, done.stdout)
                    self.assertIn(f".claude/agents/{file}: it has no `tools` line", done.stdout)

    def test_every_tool_is_no_list(self) -> None:
        for tools in ("tools: '*'", "tools: Read, mcp__*", "tools: [mcp__gba__*]"):
            with self.subTest(tools):
                done = self.check(tools)
                self.assertEqual(done.returncode, 1, done.stdout)
                self.assertIn("which is no name of a tool", done.stdout)

    def test_a_seat_that_builds_needs_none(self) -> None:
        for file in ("coder.md", "senior-coder.md"):
            with self.subTest(file):
                done = self.check(file=file)
                self.assertEqual((done.returncode, done.stdout), (0, f"checked 0 {self.CHECKED}: 0 faults\n"))

    def test_what_the_repositorys_seats_hold(self) -> None:
        """No list holds a tool that sends, publishes or starts an agent; two seats write files, by name; the seats that
        research hold the web (the ticket's log of Dec 31), and each holds the tool search the seat probe asks with."""
        lists = {path.stem: {name.strip() for name in line.removeprefix("tools:").split(",")}
                 for path in (REPO / ".claude/agents").glob("*.md")
                 for line in path.read_text().split("\n---\n")[0].split("\n") if line.startswith("tools:")}
        known = {"Read", "Grep", "Glob", "Bash", "Edit", "Write", "Monitor", "TaskStop", "WebSearch", "WebFetch", "ToolSearch"}
        for role, tools in lists.items():
            with self.subTest(role):
                self.assertLessEqual(tools, known)
                self.assertIn("ToolSearch", tools)
        self.assertEqual({role for role, tools in lists.items() if tools & {"Edit", "Write"}}, {"artist", "doc-keeper"})
        self.assertEqual({role for role, tools in lists.items() if {"WebSearch", "WebFetch"} <= tools},
                         {"analyst", "artist", "code-reviewer", "doc-keeper", "qa-release", "team-lead"})
        self.assertNotIn("Bash", lists["inspector"])


class Unasked(unittest.TestCase):
    """The rule `unasked`: on this repository's own settings and on made-up ones."""
    PLAY = ["Bash(agents/players/fleet.sh play *)", "Bash(agents/players/fleet.sh play:*)"]
    QUEUE = "Bash(python3 agents/orchestrator/run_job.py * --slot *)"

    def check(self, settings: object) -> subprocess.CompletedProcess:
        """Runs the rule on a folder whose .claude/settings.json is this: a text as it is, else as JSON; None: none."""
        with tempfile.TemporaryDirectory() as folder:
            if settings is not None:
                (Path(folder) / ".claude").mkdir()
                text = settings if isinstance(settings, str) else json.dumps(settings)
                (Path(folder) / ".claude/settings.json").write_text(text)
            return run(folder, "--only", "unasked")

    def assert_fault(self, settings: object, *words: str) -> None:
        done = self.check(settings)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        for word in (".claude/settings.json", *words):
            self.assertIn(word, done.stdout)

    def allow(self, *entries: object) -> dict:
        return {"permissions": {"allow": list(entries)}}

    def test_the_repository_lets_nothing_run_unasked(self) -> None:
        done = run("--only", "unasked")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn(".claude/settings.json for an empty permissions.allow and nothing else: 0 faults", done.stdout)

    def test_an_empty_list(self) -> None:
        done = self.check(self.allow())
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("0 faults", done.stdout)

    def test_any_entry(self) -> None:
        for entry in (*self.PLAY, self.QUEUE, "Bash(make *)", "Bash", ""):
            with self.subTest(entry):
                self.assert_fault(self.allow(entry), f"permissions.allow holds {json.dumps(entry)}, and it must be empty", "1 faults")
        both = [f"holds {json.dumps(entry)}" for entry in self.PLAY]
        self.assert_fault(self.allow(*self.PLAY), *both, "2 faults")

    def test_no_list_of_rules(self) -> None:
        for settings in ({}, [], {"permissions": []}, {"permissions": {}}, {"permissions": {"allow": None}},
                         {"permissions": {"allow": ""}}, {"permissions": {"allow": {}}}, {"permissions": {"allow": "Bash"}},
                         {"hooks": {}}):
            with self.subTest(settings=settings):
                self.assert_fault(settings, "no list permissions.allow", json.dumps(settings))

    def test_a_list_inside_the_list(self) -> None:
        for inner in ([], ["Bash"]):
            with self.subTest(inner=inner):
                self.assert_fault(self.allow(inner), f"permissions.allow holds {json.dumps(inner)}")

    def test_another_key(self) -> None:
        for key, value in (("deny", []), ("ask", ["Bash(make *)"]), ("defaultMode", "bypassPermissions"), ("hooks", {})):
            with self.subTest(key):
                self.assert_fault({"permissions": {"allow": [], key: value}}, f"the key permissions.{key} may not be there")
        for key, value in (("deny", []), ("ask", []), ("defaultMode", "bypassPermissions"), ("hooks", {}), ("env", {})):
            with self.subTest(at_the_top=key):
                self.assert_fault({**self.allow(), key: value}, f"the key {key} may not be there")

    def test_a_key_written_twice(self) -> None:
        """Only the last value of the two would be read."""
        self.assert_fault('{"permissions": {"allow": ["Bash"], "allow": []}}', "the key allow is written twice")
        self.assert_fault('{"permissions": {"allow": ["Bash"]}, "permissions": {"allow": []}}', "the key permissions is written twice")

    def test_text_that_is_not_json(self) -> None:
        for settings in ("{", "", '{"permissions": {"allow": []},}', '// a comment\n{"permissions": {"allow": []}}'):
            with self.subTest(settings=settings):
                self.assert_fault(settings, "cannot be read")

    def test_no_file(self) -> None:
        self.assert_fault(None, "cannot be read")


class Carried(unittest.TestCase):
    """The rule `unasked` on what a repository could carry beside an empty settings file: made-up folders."""
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.write(".claude/settings.json", '{"permissions": {"allow": []}}')

    def write(self, file: str, text: str) -> None:
        (self.root / file).parent.mkdir(parents=True, exist_ok=True)
        (self.root / file).write_text(text)

    def git(self, *words: str) -> None:
        subprocess.run(["git", "-C", self.root, *words], check=True, capture_output=True)

    def faults(self) -> list[str]:
        done = run(self.root, "--only", "unasked")
        lines = done.stdout.splitlines()
        self.assertEqual(done.returncode, 1 if len(lines) > 1 else 0, done.stdout + done.stderr)
        return lines[:-1]

    def one(self, file: str, text: str, *words: str) -> None:
        """With this file added there is one fault, naming the file and saying the words; with no words, none."""
        with self.subTest(file=file, text=text):
            self.write(file, text)
            faults = self.faults()
            (self.root / file).unlink()
            self.assertEqual(len(faults), 1 if words else 0, faults)
            for word in words:
                self.assertTrue(faults[0].startswith(file + ": ") and word in faults[0], faults)

    def test_a_second_settings_file(self) -> None:
        for file in (".claude/settings.local.json", ".claude/Settings.Local.json", ".claude/settings.more.json",
                     ".claude/old/settings.json", "app/.claude/settings.json", "app/.claude/settings.local.json"):
            for text in ('{"permissions": {"allow": ["Bash(make *)"]}}', "{}"):
                self.one(file, text, "a second settings file")

    def test_what_is_no_second_settings_file(self) -> None:
        for file in ("settings.local.json", "app/settings.json", ".claude/agents/settings.md", ".claude/notes.json"):
            self.one(file, "{}" if file.endswith(".json") else "---\nname: settings\n---\n")

    def test_in_a_checkout_only_a_tracked_one_counts(self) -> None:
        self.git("init", "-q")
        self.write(".claude/settings.local.json", '{"permissions": {"allow": ["Bash"]}}')
        self.assertEqual(self.faults(), [])
        self.git("add", "-f", ".claude/settings.local.json")
        self.assertEqual([fault.split(": ")[0] for fault in self.faults()], [".claude/settings.local.json"])

    def test_a_checkout_whose_files_cannot_be_listed(self) -> None:
        self.write(".git", "gitdir: nowhere\n")
        self.assertEqual([fault.split(",")[0] for fault in self.faults()], ["the tracked files cannot be listed"])

    def test_beside_a_settings_file_that_cannot_be_used(self) -> None:
        self.write(".claude/settings.local.json", "{}")
        for text in ("{", "{}"):
            with self.subTest(text):
                self.write(".claude/settings.json", text)
                self.assertEqual([fault.split(":")[0].split(" cannot")[0] for fault in self.faults()],
                                 [".claude/settings.local.json", ".claude/settings.json"])

    def test_a_role_file_with_a_permission_mode(self) -> None:
        """Every value, the asking one and one nobody knows too, and the ways YAML has of writing the key."""
        role = ".claude/agents/made-up.md"
        for value in ("bypassPermissions", "acceptEdits", "auto", "dontAsk", "plan", "default", "something-new", ""):
            self.one(role, f"---\nname: made-up\npermissionMode: {value}\n---\nA job.\n", "permissionMode")
        for text in ('---\n"permissionMode": auto\n---\n', "---\nname: a\n'permissionMode' : auto\n---\n",
                     "---\n  name: a\n  permissionMode: auto\n---\n", "---\n{name: a, permissionMode: auto}\n---\n",
                     "\ufeff---\nname: a\npermissionMode: auto\n---\n", "--- \nname: a\npermissionMode: auto\n--- \n",
                     "---\r\nname: a\r\npermissionMode: auto\r\n---\r\n"):
            self.one(role, text, "permissionMode")
        head = "---\nname: made-up\npermissionMode: bypassPermissions\n---\n"
        for file in (".claude/agents/more/made-up.md", "app/.claude/agents/made-up.md"):
            self.one(file, head, "permissionMode")

    def test_a_role_file_without_one(self) -> None:
        self.one(".claude/agents/made-up.md",
                 "---\nname: made-up\ndescription: asks in the session's permission mode\n---\nSet no permissionMode.\n")

    def test_git_ignores_the_local_settings(self) -> None:
        """This repository's own .gitignore, alone: no list of the machine's is read."""
        shutil.copy(REPO / ".gitignore", self.root / ".gitignore")
        self.git("init", "-q", "--template=")
        self.git("-c", "core.excludesFile=" + str(self.root / "none"), "check-ignore", "-q", ".claude/settings.local.json")


class Seats(unittest.TestCase):
    """The rule `seats` on a copy of this repository's own role files, launchers, guide and settings."""
    FILES = [".claude/agents", "agents/config", "agents/players/batch.sh", "agents/players/playthrough.py",
             "agents/players/interview.py", "agents/players/fleet.sh", "agents/players/keep.sh", "agents/teams/README.md"]

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for file in self.FILES:
            source, target = REPO / file, self.root / file
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, target) if source.is_dir() else shutil.copy(source, target)

    def change(self, file: str, old: str, new: str) -> None:
        path = self.root / file
        text = path.read_text()
        self.assertEqual(text.count(old), 1, f"{file}: {old!r}")
        path.write_text(text.replace(old, new))

    def faults(self) -> list[str]:
        done = run(self.root, "--only", "seats")
        lines = done.stdout.splitlines()
        self.assertEqual(done.returncode, 1 if len(lines) > 1 else 0, done.stdout + done.stderr)
        return lines[:-1]

    def test_the_copy_as_it_is(self) -> None:
        self.assertEqual(self.faults(), [])

    def assert_each(self, cases: tuple) -> None:
        """Each (file, change, words): the file is changed by hand, one fault says the words, and the file is put back."""
        for file, change, said in cases:
            with self.subTest(file=file, said=said):
                path = self.root / file
                before = path.read_text() if path.exists() else None
                made = [folder for folder in path.parents if not folder.exists()]  # deepest first
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(change(before or ""))
                faults = self.faults()
                path.write_text(before) if before is not None else path.unlink()
                for folder in made:  # an empty folder left behind would still count as the thing being there
                    folder.rmdir()
                self.assertTrue(any(said in fault for fault in faults), faults)
        self.assertEqual(self.faults(), [])

    def swap(self, old: str, new: str):
        return lambda before: self.swapped(before, old, new)

    @staticmethod
    def add(text: str):
        return lambda before: before + text

    def test_a_role_file_with_another_setting(self) -> None:
        """A header that says other than its seats allow, and a table that lets a role file say other than most of them."""
        swap = self.swap
        self.assert_each((
            (".claude/agents/coder.md", swap("model: sonnet", "model: opus"), ".claude/agents/coder.md: model is 'opus', and models.yaml says 'sonnet'"),
            (".claude/agents/team-lead.md", swap("effort: high", "effort: medium"), ".claude/agents/team-lead.md: effort is 'medium'"),
            (".claude/agents/doc-keeper.md", swap("model: haiku", "model: opus"), ".claude/agents/doc-keeper.md: model is 'opus', and models.yaml says 'haiku'"),
            (".claude/agents/inspector.md", swap("maxTurns: 30", "maxTurns: 300"), ".claude/agents/inspector.md: maxTurns is '300'"),
            ("agents/config/models.yaml", swap("    model: opus\n    effort: medium\n", "    model: fable\n    effort: medium\n"), ".claude/agents/senior-coder.md: model is 'opus', and models.yaml says 'fable'"),
            ("agents/config/models.yaml", swap("    model: opus\n    effort: medium\n", "    model: fable\n    effort: medium\n"),
             "the role file .claude/agents/senior-coder.md says fable, medium, and most of its seats have opus, medium"),
            ("agents/config/models.yaml", swap("engineering.senior-coder: [opus, medium]", "engineering.senior-coder: [fable, medium]"),
             "the role file .claude/agents/senior-coder.md says opus, medium, and most of its seats have fable, medium"),
            # two seats, one each: the one listed first counts
            ("agents/config/models.yaml", swap("    model: haiku\n    effort: medium\n    max_turns: 60\n", "    model: sonnet\n    effort: high\n    max_turns: 60\n"),
             "the role file .claude/agents/doc-keeper.md says sonnet, high, and most of its seats have haiku, medium")))

    def test_a_seat_without_a_role_file(self) -> None:
        swap = self.swap
        self.assert_each((
            ("agents/config/models.yaml", swap("seats:\n  balance.lead", "seats:\n  art.new-artist: [sonnet, high]\n  balance.lead"),
             "the seat art.new-artist has no role file and is not listed under no_role_file"),
            ("agents/config/models.yaml", swap(", engineering.architect]", "]"), "the seat engineering.architect has no role file"),
            ("agents/config/models.yaml", swap("  caretaker:                #", "  caretakers:                #"), "the seat caretaker has no role file"),
            ("agents/config/models.yaml", swap("seats: [art.visual-qa, art.style-reviewer]", "seats: [art.visual-qa, art.style-reviewer, engineering.senior-coder]"),
             "the seat engineering.senior-coder is served 2 times, not once"),
            ("agents/config/models.yaml", swap("seats: [art.visual-qa, art.style-reviewer]", "seats: [art.visual-qa, art.style-reviewer, art.ghost]"), "art.ghost is given a role file or listed without one, and is not a seat"),
            ("agents/config/models.yaml", swap("seats: [qa-release]", "seats: []"), "the role file .claude/agents/qa-release.md serves no seat"),
            ("agents/config/models.yaml", swap("  qa-release: [sonnet, high]\n", "  qa-release: sonnet\n"), "models.yaml cannot be used")))

    def test_the_guides_tables(self) -> None:
        swap, add, guide = self.swap, self.add, "agents/teams/README.md"
        director = "| art.art-director | Fable, high effort | `artist` |\n"
        self.assert_each((
            (guide, swap("`coder`: Sonnet, high effort", "`coder`: Opus, high effort"), "for the role coder it says Opus, high, and models.yaml says Sonnet, high"),
            (guide, swap("`analyst`: Sonnet, high effort", "`analyst`: Fable, high effort"), "for the role analyst it says Fable, high"),
            (guide, swap("| Player | Haiku, high effort", "| Player | Sonnet, low effort"), "for the role player it says Sonnet, low, and models.yaml says Haiku, high"),
            (guide, swap(director, director.replace("Fable", "Sonnet")), "under The seats, art.art-director is Sonnet, high, artist, and models.yaml says Fable, high, artist"),
            (guide, swap(director, director.replace("high", "medium")), "under The seats, art.art-director is Fable, medium"),
            (guide, swap(director, director.replace("`artist`", "`coder`")), "under The seats, art.art-director is Fable, high, coder"),
            (guide, swap(director, ""), "the seat art.art-director is listed 0 times, not once"),
            (guide, swap(director, director * 2), "the seat art.art-director is listed 2 times, not once"),
            (guide, swap(director, director.replace("art.art-director", "art.ghost")), "it names art.ghost, which is not a seat in models.yaml"),
            (guide, swap(director, director.replace("Fable, high effort", "Fable at high effort")), "a line of the table under The seats cannot be read"),
            (guide, swap("### The seats\n", "### Seats\n"), "the seat balance.lead is listed 0 times, not once"),
            (guide, add("| Second coder | `coder`: Opus, high effort | | |\n"), "for the role coder it says Opus, high and Sonnet, high, and models.yaml says Sonnet, high"),
            (guide, add("| Planner | `planner`: Opus, high effort | | |\n"), "it gives a model and an effort for planner, which is not a role file in models.yaml"),
            (guide, add("| Coder | `coder`: opus at high effort | | |\n"), "1 of its lines about the role coder do not give its model and effort as `Model, effort effort`"),
            (guide, add("| Player | Opus at max effort | | |\n"), "1 of its lines about the role player do not give its model and effort")))

    def test_the_launchers(self) -> None:
        swap, settings = self.swap, "agents/config/models.yaml"
        batch, interview, through = ("agents/players/batch.sh", "agents/players/interview.py", "agents/players/playthrough.py")
        listed = "  agents/players/batch.sh:\n    seat: player-experience.player\n    model: haiku\n"
        self.assert_each((
            (batch, swap("--model ${MODEL:-haiku}", "--model ${MODEL:-sonnet}"), "agents/players/batch.sh: its own model is 'haiku and sonnet', and models.yaml says 'haiku'"),
            (batch, swap("--effort ${EFFORT:-high}", "--effort ${EFFORT:-low}"), "agents/players/batch.sh: its own effort is 'high and low'"),
            (interview, swap('"--model", "haiku"', '"--model", "sonnet"'), "agents/players/interview.py: its own model is 'sonnet', and models.yaml says 'haiku'"),
            (interview, swap('"CLAUDE_CODE_EFFORT_LEVEL": "medium"', '"CLAUDE_CODE_EFFORT_LEVEL": "low"'), "agents/players/interview.py: its own effort is 'low'"),
            (through, swap('add_argument("--effort", default="low"', 'add_argument("--effort", default="high"'), "agents/players/playthrough.py: its own effort is 'high'"),
            (settings, swap("  agents/players/interview.py:\n    seat: player-experience.interviewer\n    model: haiku\n    effort: medium\n", ""),
             "the launcher agents/players/interview.py carries a model of its own and is not listed"),
            (settings, swap("player-experience.player: [haiku, high]", "player-experience.player: [sonnet, medium]"),
             "the seat player-experience.player says sonnet, medium, and its launcher agents/players/batch.sh is listed with haiku, high"),
            (settings, swap("player-experience.interviewer: [haiku, medium]", "player-experience.interviewer: [opus, medium]"),
             "the seat player-experience.interviewer says opus, medium, and its launcher agents/players/interview.py is listed with haiku, medium"),
            (settings, swap(listed, listed.replace("haiku", "opus")),
             "the seat player-experience.player says haiku, high, and its launcher agents/players/batch.sh is listed with opus, high"),
            (settings, swap("    launcher: agents/players/batch.sh\n", "    launcher: agents/players/keep.sh\n"),
             "the seat player-experience.player names the launcher agents/players/keep.sh, which is not listed for it"),
            (settings, swap("in_force: true", "in_force: false"), "models.yaml cannot be used")))

    def test_what_got_past_the_first_version(self) -> None:
        """The reviewer's hand-made changes of Dec 29, each of which the rule then called 0 faults."""
        swap, add = self.swap, self.add
        self.assert_each((
            ("agents/players/batch.sh", lambda before: before.replace("--tag ${TAG:-high}", "--tag ${TAG:-high} --model opus"),
             "agents/players/batch.sh: its model is set in a way this check does not know"),
            ("agents/players/batch.sh", add("MODEL=opus\n"), "agents/players/batch.sh: a line sets MODEL or EFFORT itself: MODEL=opus"),
            ("agents/players/fleet.sh", add("    export EFFORT=low\n"), "agents/players/fleet.sh: a line sets MODEL or EFFORT itself: export EFFORT=low"),
            ("agents/players/interview.py", add('more = ["--model", "opus"]\n'), "agents/players/interview.py: its own model is 'haiku and opus'"),
            ("agents/players/playthrough.py", add('command += ["--model", "opus"]\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
            (".claude/agents/coder.md", swap("model: sonnet\n", "model: opus\nmodel: sonnet\n"), ".claude/agents/coder.md: its header says model 2 times, not once")))

    def test_what_got_past_the_second_version(self) -> None:
        """More of the reviewer's hand-made changes, each called 0 faults until the rule knew them."""
        add = self.add
        sets = "a line sets MODEL or EFFORT itself"
        self.assert_each((
            ("agents/players/batch.sh", add(": ${MODEL:=opus}\n"), sets), ("agents/players/batch.sh", add('export X=1 "MODEL=opus"\n'), sets),
            ("agents/players/batch.sh", add("read MODEL < /tmp/model\n"), sets), ("agents/players/batch.sh", add("read -r EFFORT\n"), sets),
            ("agents/players/fleet.sh", add("declare -x MODEL=opus\n"), sets), ("agents/players/fleet.sh", add("export ANTHROPIC_MODEL=opus\n"), sets),
            ("agents/players/fleet.sh", add("CLAUDE_CODE_EFFORT_LEVEL=max claude -p hi\n"), sets), ("agents/players/keep.sh", add("MODEL+=x\n"), sets),
            ("agents/players/batch.sh", lambda before: before.replace("--tag ${TAG:-high}", "--tag ${TAG:-high} -m opus"), "agents/players/batch.sh: its model is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('args.model = "opus"\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('parser.set_defaults(model="opus")\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('os.environ["ANTHROPIC_MODEL"] = "opus"\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('args.effort = "max"\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('command += ["--effort=max"]\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
            ("agents/players/interview.py", add('command += ["-m", "opus"]\n'), "agents/players/interview.py: its model is set in a way this check does not know"),
            ("agents/players/interview.py", add('command += ["--model=opus"]\n'), "agents/players/interview.py: its model is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('os.environ["CLAUDE_CODE_EFFORT_LEVEL"] = "high"\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
            ("agents/players/playthrough.py", add('os.putenv("CLAUDE_CODE_EFFORT_LEVEL", "max")\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know")))

    def test_a_file_that_still_names_the_proposal(self) -> None:
        """Scripts and documents alike, by the table's name and by the folder of its draft roles."""
        add, table, drafts = self.add, "it names models.proposed", "it names proposed-roles"
        said = add("See agents/config/models.proposed.yaml.\n")
        self.assert_each((
            ("agents/mcp/reads_it.py", add("open('agents/config/models.proposed.yaml')\n"), "agents/mcp/reads_it.py: " + table),
            (".claude/settings.local.json", add('{"env": {"SEATS": "agents/config/models.proposed.yaml"}}\n'), ".claude/settings.local.json: " + table),
            ("Makefile", said, "Makefile: " + table), ("app/Makefile", said, "app/Makefile: " + table),
            (".github/workflows/ci.yml", said, ".github/workflows/ci.yml: " + table), ("start.sh", said, "start.sh: " + table),
            ("agents/config/seats.json", said, "agents/config/seats.json: " + table),
            ("agents/config/models.yaml", add("# see models.proposed.yaml\n"), "agents/config/models.yaml: " + table),
            ("agents/teams/README.md", said, "agents/teams/README.md: " + table),
            (".claude/agents/coder.md", said, ".claude/agents/coder.md: " + table),
            ("agents/README.md", add("`proposed-roles/`\n"), "agents/README.md: " + drafts),
            ("docs/HANDOFF.md", said, "docs/HANDOFF.md: " + table), ("CLAUDE.md", said, "CLAUDE.md: " + table),
            ("agents/config/models.proposed.yaml", add("in_force: false\n"), "agents/config/models.proposed.yaml: it is back"),
            ("agents/config/proposed-roles/analyst.md", add("A draft.\n"), "agents/config/proposed-roles: it is back")))

    def test_dated_records_may_name_the_proposal(self) -> None:
        for file in ("agents/results/audit/ledger.md", "agents/tickets/open/TLS-000.md", "agents/saved_runs/a/notes.md"):
            (self.root / file).parent.mkdir(parents=True, exist_ok=True)
            (self.root / file).write_text("agents/config/models.proposed.yaml and proposed-roles/\n")
        self.assertEqual(self.faults(), [])

    def swapped(self, text: str, old: str, new: str) -> str:
        self.assertEqual(text.count(old), 1, old)
        return text.replace(old, new)

    def test_a_role_file_no_seat_names(self) -> None:
        (self.root / ".claude/agents/made-up.md").write_text("---\nname: made-up\nmodel: fable\neffort: high\n---\n")
        self.assertIn(".claude/agents/made-up.md: no seat in models.yaml names this role file", self.faults())

    def test_a_seat_whose_role_file_is_gone(self) -> None:
        (self.root / ".claude/agents/doc-keeper.md").unlink()
        self.assertIn("models.yaml: it names a role file that is not there: .claude/agents/doc-keeper.md", self.faults())

    def test_no_settings_file(self) -> None:
        (self.root / "agents/config/models.yaml").unlink()
        self.assertTrue(self.faults()[0].startswith("agents/config/models.yaml cannot be used"))


class Elsewhere(unittest.TestCase):
    """The rule `seats` on a model or an effort set where no launcher or role file is: made-up settings and scripts."""
    FILES, setUp, faults = Seats.FILES, Seats.setUp, Seats.faults
    LOCAL, PROJECT = ".claude/settings.local.json", ".claude/settings.json"

    def write(self, file: str, content: object) -> None:
        (self.root / file).parent.mkdir(parents=True, exist_ok=True)
        (self.root / file).write_text(content if isinstance(content, str) else json.dumps(content))

    def one(self, file: str, content: object, *said: str) -> None:
        """With this file added, there is one fault for each of these, naming the file; then the file is taken away."""
        with self.subTest(file=file, content=content):
            self.write(file, content)
            faults = self.faults()
            (self.root / file).unlink()
            self.assertEqual(len(faults), len(said), faults)
            for fault, words in zip(faults, said):
                self.assertTrue(fault.startswith(file) and words in fault, faults)

    def test_a_model_or_an_effort_in_the_projects_settings(self) -> None:
        allow = {"permissions": {"allow": []}}
        self.one(self.PROJECT, {**allow, "model": "opus"}, 'it sets model to "opus"')
        self.one(self.PROJECT, {**allow, "effortLevel": "high"}, 'it sets effortLevel to "high"')

    def test_a_model_or_an_effort_in_the_local_settings(self) -> None:
        self.one(self.LOCAL, {"model": "opus"}, 'it sets model to "opus"')
        self.one(self.LOCAL, {"effortLevel": "high", "alwaysThinkingEnabled": True}, "effortLevel", "alwaysThinkingEnabled")
        hook = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "claude -p hi --model opus"}]}]}}
        self.one(self.LOCAL, hook, "holds --model")

    def test_a_model_or_an_effort_under_env(self) -> None:
        for file in (self.PROJECT, self.LOCAL):
            for name in ("ANTHROPIC_MODEL", "CLAUDE_CODE_EFFORT_LEVEL", "CLAUDE_CODE_SUBAGENT_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL",
                         "MAX_THINKING_TOKENS"):
                self.one(file, {"env": {name: "opus"}}, f'it sets env.{name} to "opus"')

    def test_a_script_that_is_not_listed(self) -> None:
        for file, content in (
                ("agents/players/more.sh", "#!/bin/sh\nclaude -p hi --model opus\n"),
                ("agents/players/fleet2.sh", 'claude "play the game" \\\n    --effort=max\n'),
                ("agents/mcp/ask.py", 'command = ["claude", "-p", told, "--model", "opus"]\n'),
                ("app/dev_scripts/ask.py", 'CLIENT = "claude"\nsubprocess.run([CLIENT, "--model", name])\n'),
                ("agents/results/x/again.sh", '/usr/local/bin/claude --fallback-model opus\n'),
                (".githooks/post-commit", "#!/bin/sh\nexec claude --model opus\n"),
                (".github/workflows/ask.yml", "      run: claude -p hi --model opus\n"),
                ("Makefile", "ask:\n\tclaude -p hi --model opus\n"),
                ("start.js", 'spawn("claude", ["--model", "opus"]);\n')):
            self.one(file, content, "a model or an effort for `claude`")

    def test_a_script_that_sets_a_variable(self) -> None:
        """Every later `claude` would have it, so the script need not name the program."""
        self.one("agents/mcp/env.sh", "export ANTHROPIC_MODEL=opus\n", "it holds ANTHROPIC_MODEL")
        self.one("agents/mcp/env.py", 'os.environ["CLAUDE_CODE_EFFORT_LEVEL"] = "max"\n', "it holds CLAUDE_CODE_EFFORT_LEVEL")
        path = self.root / "agents/players/interview.py"  # a launcher, and a variable its own comparisons do not count
        path.write_text(path.read_text() + 'os.environ["CLAUDE_CODE_SUBAGENT_MODEL"] = "opus"\n')
        self.assertEqual([fault.split(": a model")[0] for fault in self.faults()],
                         ["agents/players/interview.py: it holds CLAUDE_CODE_SUBAGENT_MODEL"])

    def test_what_sets_nothing(self) -> None:
        for file, content in (
                (self.LOCAL, {"permissions": {"allow": ["Bash(claude --model opus)"]}, "env": {"DISPLAY": ":0"}}),
                ("a.sh", "# claude -p hi --model opus\nclaude --version\n"),
                ("a.py", 'run("tool", "--model", "x")  # in .claude/, on claude.ai, on the branch claude/a\n'),
                ("notes.md", "claude --model opus\n"),
                ("app/src/a.py", "claude --model opus\n"),
                ("tests/a.py", "claude --model opus\n"),
                ("agents/orchestrator/tests/a.py", "claude --model opus\n")):
            self.one(file, content)

    def test_settings_that_are_not_json(self) -> None:
        self.one(self.LOCAL, "{", "cannot be read")
        self.one(self.LOCAL, '{"model": "opus", "model": "haiku"}', "the key model is written twice")
        self.write(self.PROJECT, "{")
        done = run(self.root)
        self.assertEqual(len([line for line in done.stdout.splitlines() if line.startswith(self.PROJECT)]), 1, done.stdout)
        self.assertEqual(done.stderr, "")

    def test_in_a_checkout_the_tracked_files_are_read(self) -> None:
        def git(*words: str) -> None:
            subprocess.run(["git", "-C", self.root, *words], check=True, capture_output=True)

        git("init", "-q")
        git("add", "-A")
        self.write("tracked.sh", "claude --model opus\n")
        git("add", "tracked.sh")
        self.write("not-tracked.sh", "claude --model opus\n")
        self.assertEqual([fault.split(":")[0] for fault in self.faults()], ["tracked.sh"])

    def test_a_checkout_whose_files_cannot_be_listed(self) -> None:
        self.write(".git", "gitdir: nowhere\n")
        self.assertEqual([fault.split(",")[0] for fault in self.faults()], ["the tracked files cannot be listed"])

    def test_the_short_flag_of_a_script_that_is_not_listed(self) -> None:
        for file, content in (
                ("agents/players/more.sh", "#!/bin/sh\nclaude -p hi -m opus\n"),
                ("agents/players/more.sh", 'claude -p hi \\\n    -m "$MODEL"\n'),
                ("agents/mcp/ask.py", 'command = ["claude", "-p", told, "-m", "opus"]\n'),
                ("agents/mcp/ask.py", 'command = ["claude", "-m",\n           "claude-opus-4"]\n'),
                ("agents/mcp/ask.py", 'command = ["claude", "-m", args.model]\n')):
            self.one(file, content, "a model or an effort for `claude`")
        self.one(self.LOCAL, {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "claude -p hi -m opus"}]}]}}, "holds -m opus")

    def test_the_short_flag_of_another_program(self) -> None:
        for file, content in (("agents/mcp/run.sh", "claude -p hi\npython3 -m unittest\ngit commit -m 'a note'\n"),
                              ("agents/mcp/run.py", 'subprocess.run(["claude", "-p", told])\nsubprocess.run([sys.executable, "-m", "pip"])\n')):
            self.one(file, content)

    def test_a_fallback_model_in_a_launcher(self) -> None:
        for name in ("batch.sh", "playthrough.py", "interview.py"):
            with self.subTest(name):
                path = self.root / "agents/players" / name
                before = path.read_text()
                path.write_text(before + "claude -p x --fallback-model opus\n")
                faults = self.faults()
                path.write_text(before)
                self.assertEqual(len(faults), 1, faults)
                self.assertTrue(faults[0].startswith(f"agents/players/{name}: its model is set in a way"), faults)

    def test_a_model_or_an_effort_in_the_head_of_a_command_or_a_skill_file(self) -> None:
        for file, content, key in (
                (".claude/commands/x.md", "---\nmodel: opus\n---\nDo it.\n", "model"),
                (".claude/commands/team/x.md", "---\ndescription: x\neffort: max\n---\n", "effort"),
                (".claude/skills/x/SKILL.md", '---\nname: x\n"Model": opus\n---\n', "model"),
                (".claude/skills/x/SKILL.md", "\ufeff---\r\n{name: x, 'EFFORT' : max}\r\n---\r\n", "effort"),
                (".claude/skills/x/SKILL.md", "---\nmodel: opus\nno second line of dashes\n", "model"),
                ("app/.claude/skills/x/SKILL.md", "---\nmodel: opus\n---\n", "model")):
            self.one(file, content, f"its head names {key}")

    def test_a_command_or_a_skill_file_that_sets_neither(self) -> None:
        for file, content in (
                (".claude/commands/x.md", "Say which model: and which effort: you have.\n"),
                (".claude/commands/x.md", "---\ndescription: the model and the effort\n# model: opus\n---\nmodel: opus\n"),
                (".claude/skills/x/SKILL.md", "---\nname: x\nmodels: two\n---\n\neffort: max\n"),
                ("docs/x.md", "---\nmodel: opus\n---\n")):
            self.one(file, content)

    def test_a_second_flag_in_a_launcher(self) -> None:
        unknown = "is set in a way this check does not know"
        for name, what, old, new in (
                ("interview.py", "effort", "", 'command += ["--effort", "max"]\n'),
                ("interview.py", "effort", "", "# or with --effort max\n"),
                ("playthrough.py", "effort", "", 'command += ["--effort", "max"]\n'),
                ("playthrough.py", "effort", "", 'subprocess.run("claude -p hi --effort max", shell=True)\n'),
                ("playthrough.py", "model", "", 'command += ["--model", other]\n'),
                ("playthrough.py", "effort", "--effort medium ", 'command += ["--effort", "max"]\n'),  # gone from the usage
                ("playthrough.py", "model", "--model sonnet ", 'command += ["--model", other]\n'),  # line: the total is as before
                ("batch.sh", "effort", "", "claude -p hi --effort max\n")):
            with self.subTest(name=name, old=old, new=new):
                path = self.root / "agents/players" / name
                before = path.read_text()
                if old:
                    self.assertEqual(before.count(old), 1, old)
                path.write_text(before.replace(old, "") + new)
                faults = self.faults()
                path.write_text(before)
                self.assertTrue(faults and all(f.startswith(f"agents/players/{name}: its {what} {unknown}") for f in faults), faults)
        self.assertEqual(self.faults(), [])

    def test_the_push_gate_reads_a_pass(self) -> None:
        """The gate's own pattern for this check, on what the check prints for this repository."""
        check = conf.load(REPO / "agents/config/test-routing.yaml")["checks"]["config"]
        done = run()
        self.assertEqual(pre_push.judge(check, done.returncode, done.stdout), ("passed", ""), done.stdout + done.stderr)


class ModuleNames(unittest.TestCase):
    """The rule `module_names`: made-up folders, and this repository."""
    setUp, write, git = Carried.setUp, Carried.write, Carried.git

    def faults(self) -> list[str]:
        done = run(self.root, "--only", "module_names")
        lines = done.stdout.splitlines()
        self.assertEqual((done.returncode, done.stderr), (1 if len(lines) > 1 else 0, ""), done.stdout)
        self.assertTrue(lines and lines[-1].endswith(f": {len(lines) - 1} faults"), done.stdout)
        return lines[:-1]

    def one(self, file: str, module: str = "") -> None:
        """With this file added there is one fault, naming the file and the module; with no module, none."""
        with self.subTest(file=file):
            self.write(file, "")
            faults = self.faults()
            (self.root / file).unlink()
            self.assertEqual(len(faults), 1 if module else 0, faults)
            if module:
                self.assertTrue(faults[0].startswith(f"{file}: ") and f"take it for {module}, a module" in faults[0], faults)

    def test_the_repository_has_no_such_name(self) -> None:
        done = run("--only", "module_names")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("standard library: 0 faults", done.stdout)

    def test_a_file_named_like_a_module(self) -> None:
        for file, module in (("agents/orchestrator/json.py", "json"), ("json.py", "json"), ("tests/unit/subprocess.py", "subprocess"),
                             ("agents/sim/calibration/_thread.py", "_thread"), ("showcase/site.py", "site"),
                             ("agents/orchestrator/JSON.py", "json"), ("agents/mcp/cprofile.PY", "cProfile")):
            self.one(file, module)

    def test_a_package_named_like_a_module(self) -> None:
        for file, module in (("agents/orchestrator/subprocess/__init__.py", "subprocess"),
                             ("agents/mcp/play/Re/__init__.py", "re")):
            self.one(file, module)

    def test_what_takes_no_modules_place(self) -> None:
        for file in ("agents/orchestrator/jsons.py", "agents/orchestrator/my_json.py", "agents/orchestrator/json.md",
                     "agents/orchestrator/typing.pyi", "agents/orchestrator/json/more.py", "agents/__init__.py",
                     "agents/made_up/__init__.py", "app/src/json.py", "app/dev_scripts/followers/subprocess/__init__.py"):
            self.one(file)

    def test_a_module_beside_a_build_script(self) -> None:
        for file, module, script in (
                ("app/dev_scripts/struct.py", "struct", "app/dev_scripts/monotype_rich_palettes.py"),
                ("app/dev_scripts/json/__init__.py", "json", "app/dev_scripts/monotype_rich_palettes.py"),
                ("app/tools/learnset_helpers/Struct.py", "struct", "app/tools/learnset_helpers/make_teachables.py"),
                ("app/tools/mining_minigame/subprocess.py", "subprocess", "app/tools/mining_minigame/analyze_sprites.py"),
                ("app/tools/misc/re.py", "re", "app/tools/misc/make_scr_cmd_constants.py"),
                ("app/tools/wild_encounters/os/__init__.py", "os", "app/tools/wild_encounters/wild_encounters_to_header.py"),
                ("app/json.py", "json", "app/check_history.sh")):
            with self.subTest(file=file):
                self.write(file, "")
                faults = self.faults()
                (self.root / file).unlink()
                self.assertEqual(faults, [f"{file}: a script run from beside it can take it for {module}, a module of Python's "
                                          f"standard library; it needs another name (the build runs {script} there)"])
        # none: an ordinary script beside one, a module below such a folder, and one where the build runs no script
        for file in ("app/dev_scripts/gen2.py", "app/dev_scripts/followers/struct.py", "app/dev_scripts/json/more.py",
                     "app/tools/find_func/struct.py", "app/tools/gbagfx/json/__init__.py", "app/tools/misc/more/re.py"):
            self.one(file)

    def test_a_tracked_link_to_a_package_beside_a_build_script(self) -> None:
        self.git("init", "-q")
        self.write("app/made_up/__init__.py", "")
        (self.root / "app/dev_scripts").mkdir()
        (self.root / "app/dev_scripts/subprocess").symlink_to("../made_up")
        self.git("add", "-A")
        self.assertEqual([fault.split(": ")[0] for fault in self.faults()], ["app/dev_scripts/subprocess"])

    def held(self, later: str = "", new: tuple = (), without: str = "") -> tuple[list[str], list[str]]:
        """BUILD_FOLDERS against the scripts that test_routing.py finds in the make files of the build (here with a line of
        a made-up make file and its script added, or a text taken out): the scripts of app/ in a folder the list does not
        name, and the listed folders whose script the build does not run."""
        import test_routing as routing  # here: a fault of the routing table is no fault of the tests above

        makes = {name: (REPO / name).read_text(encoding="utf-8").replace(without or "\0", "") for name in routing.FILES
                 if (name.endswith(".mk") or Path(name).name in routing.MAKE_NAMES) and "gate-inputs" in routing.guards(name)}
        scripts, lost = routing.build_scripts({**makes, "app/made_up.mk": later}, [*routing.FILES, *new])
        self.assertEqual(lost, [], "a make file of the build runs what cannot be found, so its folder is not known")
        folders = routing.check_config.BUILD_FOLDERS
        return (sorted(name for name in scripts if name.startswith("app/") and Path(name).parent.as_posix() not in folders),
                sorted(folder for folder, script in folders.items()
                       if script not in scripts or Path(script).parent.as_posix() != folder))

    def test_the_folders_are_those_of_the_scripts_the_build_runs(self) -> None:
        self.assertEqual(self.held(), ([], []), "BUILD_FOLDERS in check_config.py and the make files do not agree")

    def test_the_list_of_folders_is_held_both_ways(self) -> None:
        self.assertEqual(self.held("x:\n\tpython3 made_up/gen.py\n", ("app/made_up/gen.py",)), (["app/made_up/gen.py"], []))
        self.assertEqual(self.held(without="@$(SHELL) ./check_history.sh"), ([], ["app"]))

    def test_in_a_checkout_only_a_tracked_one_counts(self) -> None:
        self.git("init", "-q")
        self.write("agents/orchestrator/json.py", "")
        self.assertEqual(self.faults(), [])
        self.git("add", "-f", "agents/orchestrator/json.py")
        self.assertEqual([fault.split(": ")[0] for fault in self.faults()], ["agents/orchestrator/json.py"])

    def test_a_tracked_link_to_a_package(self) -> None:
        self.git("init", "-q")
        self.write("app/made_up/__init__.py", "")
        (self.root / "tests").mkdir()
        (self.root / "tests/subprocess").symlink_to("../app/made_up")
        (self.root / "tests/made_up").symlink_to("../app/made_up")
        self.git("add", "-A")
        self.assertEqual([fault.split(": ")[0] for fault in self.faults()], ["tests/subprocess"])

    def test_a_checkout_whose_files_cannot_be_listed(self) -> None:
        self.write(".git", "gitdir: nowhere\n")
        self.assertEqual([fault.split(",")[0] for fault in self.faults()], ["the tracked files cannot be listed"])

    def test_the_rules_own_script_cannot_be_fooled(self) -> None:
        """A copy of the script with a file of every standard module's name beside it: none of them is imported."""
        scripts = self.root / "agents/orchestrator"
        scripts.mkdir(parents=True)
        for file in ("check_config.py", "conf.py"):
            shutil.copy(SCRIPT.parent / file, scripts / file)
        for name in sys.stdlib_module_names:
            (scripts / f"{name}.py").write_text(f"raise SystemExit('fooled by {name}.py')\n")
        done = subprocess.run([sys.executable, "-B", scripts / "check_config.py", self.root, "--only", "module_names"],
                              capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
        named = sorted(line.split(": ")[0] for line in done.stdout.splitlines()[:-1])
        self.assertEqual(named, sorted(f"agents/orchestrator/{name}.py" for name in sys.stdlib_module_names))


class AnotherWay(unittest.TestCase):
    """The four ways past the rule `unasked` (TLS-193): made-up folders and checkouts."""
    setUp, write, git, faults, one = Carried.setUp, Carried.write, Carried.git, Carried.faults, Carried.one
    ROLE, COMMAND = ".claude/agents/made-up.md", ".claude/commands/made-up.md"

    def link(self, name: str, target: str) -> None:
        (self.root / name).parent.mkdir(parents=True, exist_ok=True)
        (self.root / name).symlink_to(target)

    def named(self) -> list[str]:
        """The files of the faults that say a link is there."""
        return [fault.split(": ")[0] for fault in self.faults() if ": it is a link: " in fault]

    def test_a_tracked_link_in_a_claude_folder(self) -> None:
        """In place of .claude, of a folder below it or of a role file, further down and in any case; where it leads
        does not matter."""
        self.git("init", "-q")
        self.write("cfg/notes.md", "A note.\n")
        for name, target in ((".claude/more", "../cfg"), (".claude/agents", "../cfg"), ("app/.claude", "../cfg"),
                             ("app/.claude/agents", "../../cfg"), ("docs/.Claude", "../cfg"), (self.ROLE, "../../cfg/notes.md"),
                             (self.ROLE, "nowhere.md"), (".claude/commands/x.md", "x.md")):
            with self.subTest(name=name, target=target):
                self.link(name, target)
                self.git("add", "-A", "-f")
                self.assertEqual(self.named(), [name])
                (self.root / name).unlink()
                self.git("add", "-A", "-f")
        self.assertEqual(self.faults(), [])

    def test_a_tracked_link_in_place_of_the_root_folder(self) -> None:
        self.git("init", "-q")
        (self.root / ".claude").rename(self.root / "cfg")
        self.write("cfg/settings.local.json", '{"permissions": {"allow": ["Bash"]}}')
        self.link(".claude", "cfg")
        self.git("add", "-A", "-f")
        self.assertEqual(self.named(), [".claude"])

    def test_a_link_the_disk_holds_as_a_plain_file(self) -> None:
        """As on a disk without links: the mode the index holds is what counts."""
        self.git("init", "-q")
        self.link("app/.claude", "../cfg")
        self.git("add", "-A")
        (self.root / "app/.claude").unlink()
        self.write("app/.claude", "../cfg")
        self.assertEqual(self.named(), ["app/.claude"])

    def test_a_link_in_a_folder_that_is_no_checkout(self) -> None:
        self.link("app/.claude/agents", "nowhere")
        self.assertEqual(self.named(), ["app/.claude/agents"])

    def test_a_link_that_is_not_of_a_claude_folder(self) -> None:
        self.git("init", "-q")
        self.link("app/claude", "nowhere")
        self.link("a.claude", "nowhere")
        self.git("add", "-A")
        self.assertEqual(self.faults(), [])

    def test_a_role_link_that_leads_nowhere_ends_in_no_traceback(self) -> None:
        self.link(self.ROLE, "nowhere.md")
        done = run(self.root)
        self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
        self.assertIn(f"{self.ROLE} cannot be read", done.stdout)
        self.assertIn(f"{self.ROLE}: it is a link", done.stdout)

    def test_hooks_in_a_role_files_head(self) -> None:
        for said in ("hooks:\n  Stop: []", "hooks: {}", "hooks:", '"hooks": []', "'hooks' : x", "hooks :\n  - x",
                     "? hooks\n: x", "? >-\n  hooks\n: x", "!!str hooks: x", "x: &k hooks\n? *k\n: y", "a: {hooks}",
                     "a: &a\n  hooks: x\n<<: *a"):
            self.one(self.ROLE, f"---\nname: made-up\n{said}\n---\nA job.\n", "names hooks")
        for file in (".claude/agents/more/made-up.md", "app/.claude/agents/made-up.md"):
            self.one(file, "---\nhooks: {}\n---\n", "names hooks")

    def test_a_role_file_that_only_speaks_of_hooks(self) -> None:
        self.one(self.ROLE, "---\nname: made-up\ndescription: writes git hooks and tests them, R&D hooks && hooks\n---\nhooks: none.\n")

    def test_allowed_tools_in_a_command_or_a_skill_file(self) -> None:
        for file in (self.COMMAND, ".claude/skills/x/SKILL.md", "app/.claude/commands/team/x.md", ".Claude/Skills/x/SKILL.md"):
            for said in ("allowed-tools: Bash", '"allowed-tools": [Bash]', "Allowed_Tools: Bash", '"allowed\\x2dtools": Bash',
                         '? "allowed-\\\n  tools"\n: Bash'):
                self.one(file, f"---\n{said}\n---\nDo it.\n", "may not allow tools")
        self.one(self.COMMAND, "---\ndescription: x\n---\nThe key allowed-tools is not set here.\n")
        self.one("docs/commands/x.md", "---\nallowed-tools: Bash\n---\n")

    def test_in_a_checkout_an_allowed_tools_line_of_a_tracked_file(self) -> None:
        self.git("init", "-q")
        self.write("app/.claude/commands/x.md", "---\nallowed-tools: Bash\n---\n")
        self.assertEqual(self.faults(), [])
        self.git("add", "-f", "app/.claude/commands/x.md")
        self.assertEqual([fault.split(": ")[0] for fault in self.faults()], ["app/.claude/commands/x.md"])

    def test_a_permission_mode_written_another_way(self) -> None:
        """With escapes, folded over two lines, or with another line break of YAML's."""
        for said in ('"permission\\x4dode": auto', '"permission\\u004dode": auto', '"permission\\U0000004Dode": auto',
                     '? "permission\\\n  Mode"\n: auto', "a: b\u2028permissionMode: auto"):
            self.one(self.ROLE, f"---\nname: made-up\n{said}\n---\nA job.\n", "permissionMode" if "\u2028" not in said else "permission")

    def test_hooks_written_another_way(self) -> None:
        for said in ('"ho\\x6fks": {}', '? "hoo\\\n  ks"\n: {}', '"\\u0068ooks": {}'):
            self.one(self.ROLE, f"---\nname: made-up\n{said}\n---\nA job.\n", "names hooks")

    def test_a_binary_text_in_a_head(self) -> None:
        """It spells a key in letters no search finds."""
        self.write(self.ROLE, "---\n? !!binary aG9va3M=\n: {}\n---\n")
        self.assertTrue(any("!!binary" in fault for fault in self.faults()))

    @unittest.skipUnless(importlib.util.find_spec("yaml"), "PyYAML is not installed")
    def test_a_head_that_is_not_yaml(self) -> None:
        for file, content, what in ((self.ROLE, "---\nname: [made-up\n---\n", "its header cannot be read as YAML"),
                                    (self.COMMAND, "---\nhint: [a] [b]\n---\n", "its head cannot be read as YAML"),
                                    (self.ROLE, "---\n" + "a: " + "[" * 2000 + "\n---\n", "its header cannot be read as YAML")):
            self.one(file, content, what)

    def test_without_the_yaml_package(self) -> None:
        """The script's own reader alone: -S leaves installed packages off the path."""
        for said, word in (('"permission\\x4dode": auto', "permissionMode"), ('? "hoo\\\n  ks"\n: {}', "names hooks"),
                           ("x: &k hooks\n? *k\n: y", "names hooks")):
            with self.subTest(said):
                self.write(self.ROLE, f"---\nname: made-up\n{said}\n---\n")
                done = subprocess.run([sys.executable, "-S", SCRIPT, self.root, "--only", "unasked"], capture_output=True, text=True)
                self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
                self.assertIn(word, done.stdout)
                self.assertIn("PyYAML not being installed", done.stdout)

    def test_git_ignores_the_local_settings_in_every_folder(self) -> None:
        """This repository's own .gitignore, alone: no list of the machine's is read."""
        shutil.copy(REPO / ".gitignore", self.root / ".gitignore")
        self.git("init", "-q", "--template=")
        for folder in ("", "app/", "a/b/c/"):
            with self.subTest(folder):
                self.git("-c", "core.excludesFile=" + str(self.root / "none"), "-c", "core.ignoreCase=false",
                         "check-ignore", "-q", folder + ".claude/settings.local.json")


class HeadsAnotherWay(unittest.TestCase):
    """The rule `seats` on a key written another way (TLS-193): the copy of this repository's files that Seats makes."""
    FILES, setUp, write = Seats.FILES, Seats.setUp, Elsewhere.write

    def test_a_model_or_an_effort_written_another_way(self) -> None:
        """In the head of a command or skill file, where the rule `seats` reads them."""
        for said, key in (('"mod\\x65l": opus', "model"), ('? "mo\\\n  del"\n: opus', "model"), ("? effort\n: max", "effort"),
                          ("!!str model: opus", "model"), ("&a effort: max", "effort")):
            with self.subTest(said):
                self.write(AnotherWay.COMMAND, f"---\n{said}\n---\n")
                done = run(self.root, "--only", "seats")
                self.assertIn(f"{AnotherWay.COMMAND}: its head names {key}", done.stdout, done.stderr)


class RoleKeys(unittest.TestCase):
    """The keys of a role file's head that are compared, written so that YAML's reader takes another value than the line
    the script's own reader finds (TLS-193): the copy of this repository's files that Seats makes."""
    FILES, setUp, ROLE = Seats.FILES, Seats.setUp, ".claude/agents/coder.md"

    def faults(self, rule: str, added: str = "", quoted: str = "", bare: bool = False) -> str:
        """What the rule says of the coder's role file with these lines at the end of its head, after a line that is
        not compared, so that the script's reader joins them to no compared one. With `quoted`, the head's own line of
        that key moves into a text quoted over several lines. bare: without installed packages."""
        path = self.root / self.ROLE
        before = path.read_text()
        head, body = before.removeprefix("---\n").split("\n---\n", 1)
        if quoted:
            lines = head.split("\n")
            line = lines.pop(next(at for at, line in enumerate(lines) if line.startswith(quoted + ":")))
            head = "\n".join(['note: "a', line, 'z: b"', *lines])
        path.write_text(f"---\n{head}\ncolor: red\n{added}\n---\n{body}")
        done = subprocess.run([sys.executable, *(["-S"] if bare else []), SCRIPT, self.root, "--only", rule],
                              capture_output=True, text=True)
        path.write_text(before)
        self.assertEqual(done.stderr, "")
        return "".join(line + "\n" for line in done.stdout.splitlines() if line.startswith(self.ROLE))

    def test_a_compared_key_written_another_way(self) -> None:
        for rule, key, added in (("seats", "model", '"model": opus'), ("seats", "model", '"mod\\x65l": opus'),
                                 ("seats", "effort", '? "eff\\\n  ort"\n: max'), ("seats", "name", "'name' : x"),
                                 ("seats", "maxTurns", "!!str maxTurns: 900"), ("seats", "model", "x: &a\n  model: opus\n<<: *a"),
                                 ("session_tools", "disallowedTools", '"disallowedTools": []'),
                                 ("session_tools", "tools", '"to\\x6fls": [CronCreate]')):
            for bare in (False, True):
                with self.subTest(added=added, bare=bare):
                    self.assertIn(f"its header writes {key} another way", self.faults(rule, added, bare=bare))

    def test_the_compared_line_inside_a_quoted_text(self) -> None:
        for bare in (False, True):
            with self.subTest(bare=bare):
                said = self.faults("seats", '"model": opus', quoted="model", bare=bare)
                self.assertIn("its header writes model another way", said)

    @unittest.skipUnless(importlib.util.find_spec("yaml"), "PyYAML is not installed")
    def test_what_only_yaml_reads(self) -> None:
        """The line is there for the script's reader and no key for YAML's; or YAML's reader cannot build the head."""
        for field, key in (("name", "name"), ("model", "model"), ("effort", "effort"), ("maxTurns", "maxTurns")):
            with self.subTest(key):
                self.assertIn(f"{key} is None to YAML's reader", self.faults("seats", quoted=field))
        self.assertIn("disallowedTools lacks mcp__claude-code-remote", self.faults("session_tools", quoted="disallowedTools"))
        self.assertIn("tools names CronCreate", self.faults("session_tools", "x: &n tools\n*n : [CronCreate]"))
        for rule in ("seats", "session_tools"):
            self.assertIn("its header cannot be read as YAML", self.faults(rule, "x: !made-up y"))

    def test_a_role_head_as_it_is(self) -> None:
        for rule in ("seats", "session_tools"):
            for bare in (False, True):
                with self.subTest(rule=rule, bare=bare):
                    self.assertEqual(self.faults(rule, bare=bare), "")


class FolderRule(unittest.TestCase):
    """The rule `folder_commands` (TLS-212): a copy of this repository's role files and teams' guide."""
    FILES, setUp = [".claude/agents", "agents/teams/README.md"], Seats.setUp
    CODER, GUIDE = ".claude/agents/coder.md", "agents/teams/README.md"
    START = "A command that works through a folder and everything below it"
    CHECKED = "role files and agents/teams/README.md for the paragraph on commands that work through a folder"

    def named(self) -> list[str]:
        """The files of the faults; the last line counts them and the exit code says whether there is one."""
        done = run(self.root, "--only", "folder_commands")
        lines = done.stdout.splitlines()
        self.assertEqual((done.returncode, done.stderr), (1 if len(lines) > 1 else 0, ""), done.stdout)
        self.assertTrue(lines and lines[-1].endswith(f"{self.CHECKED}: {len(lines) - 1} faults"), done.stdout)
        return [line.split(": ")[0].split(" cannot")[0] for line in lines[:-1]]

    def roles(self) -> list[str]:
        return sorted(path.relative_to(self.root).as_posix() for path in (self.root / ".claude/agents").glob("*.md"))

    def parts(self, file: str) -> tuple[list[str], int]:
        """The file between its blank lines, and which of these parts is the paragraph."""
        parts = (self.root / file).read_text().split("\n\n")
        at = [number for number, part in enumerate(parts) if part.startswith(self.START)]
        self.assertEqual(len(at), 1, file)
        return parts, at[0]

    def edited(self, file: str, edit) -> list[str]:
        """The faults with this file's paragraph changed by hand; then the file is put back."""
        before = (self.root / file).read_text()
        parts, at = self.parts(file)
        parts[at] = edit(parts[at])
        (self.root / file).write_text("\n\n".join(parts))
        named = self.named()
        (self.root / file).write_text(before)
        return named

    def test_the_repository_holds_it(self) -> None:
        done = run("--only", "folder_commands")
        self.assertEqual((done.returncode, done.stdout), (0, f"checked 9 {self.CHECKED}: 0 faults\n"), done.stderr)

    def test_each_seats_file_without_it_is_named(self) -> None:
        self.assertEqual(len(self.roles()), 9)
        for file in self.roles():
            with self.subTest(file):
                self.assertEqual(self.edited(file, lambda part: ""), [file])
        self.assertEqual(self.named(), [])

    def test_the_guide_without_it(self) -> None:
        self.assertEqual(self.edited(self.GUIDE, lambda part: ""), [self.GUIDE])

    def test_other_words(self) -> None:
        """One word changed, one clause taken out, a sentence added to the paragraph."""
        def swap(old: str, new: str):
            def edit(part: str) -> str:
                words = " ".join(part.split())
                self.assertEqual(words.count(old), 1, old)
                return words.replace(old, new)
            return edit

        for file in (self.CODER, self.GUIDE):
            for old, new in (("Never give it a relative", "Rarely give it a relative"), ("`set -eu`", "`set -e`"),
                             (" and has no `..` in it", ""), (" Never give it a relative path or `.`.", ""),
                             (", and only after `test -d` on that path has succeeded", ""),
                             ("the command and the time.", "the command and the time. None of this holds in a hurry.")):
                with self.subTest(file=file, old=old, new=new):
                    self.assertEqual(self.edited(file, swap(old, new)), [file])

    def test_where_it_does_not_count(self) -> None:
        """In a comment, in a block of code or a quote, or cut in two."""
        for file in (self.CODER, self.GUIDE):
            for name, edit in (("comment", lambda part: f"<!-- {part} -->"), ("comment apart", lambda part: f"<!--\n\n{part}\n\n-->"),
                               ("comment never closed", lambda part: f"<!--\n\n{part}"),
                               ("a comment inside", lambda part: part.replace("Never", "<!-- Never -->", 1)),
                               ("fence", lambda part: f"```\n\n{part}\n\n```"), ("fence of tildes", lambda part: f"~~~text\n\n{part}\n\n~~~"),
                               ("a longer fence", lambda part: f"````\n```\n\n{part}\n\n````"),
                               ("indented", lambda part: "    " + part.replace("\n", "\n    ")),
                               ("quoted", lambda part: "> " + part.replace("\n", "\n> ")),
                               ("cut in two", lambda part: part.replace("Never", "\n\nNever", 1))):
                with self.subTest(file=file, name=name):
                    self.assertEqual(self.edited(file, edit), [file])

    def test_in_the_head_only(self) -> None:
        """As a text of a key, quoted or folded, and in a head that does not close."""
        path = self.root / self.CODER
        parts, at = self.parts(self.CODER)
        paragraph = parts.pop(at)
        rest = "\n\n".join(parts)
        for said in (f"note: |\n\n{paragraph}\n", f"note: '\n\n{paragraph}\n\n  '", f'# a comment\n\n{paragraph}\n'):
            with self.subTest(said=said[:20]):
                path.write_text(rest.replace("---\n", f"---\n{said}\n", 1))
                self.assertEqual(self.named(), [self.CODER])
        path.write_text(f"---\nname: coder\n\n{paragraph}\n")
        self.assertEqual(self.named(), [self.CODER])

    def test_wrapped_otherwise_is_no_fault(self) -> None:
        for file in (self.CODER, self.GUIDE):
            for name, edit in (("a word to a line", lambda part: "\n".join(part.split())),
                               ("narrow", lambda part: textwrap.fill(" ".join(part.split()), 40, break_long_words=False,
                                                                     break_on_hyphens=False)),
                               ("one line", lambda part: " ".join(part.split()))):
                with self.subTest(file=file, name=name):
                    self.assertEqual(self.edited(file, edit), [])
        for file in (self.CODER, self.GUIDE):  # Windows line ends, and the mark some editors put first
            (self.root / file).write_bytes(b"\xef\xbb\xbf" + (self.root / file).read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(self.named(), [])

    def test_a_role_file_more_and_a_link_to_nowhere(self) -> None:
        more = ".claude/agents/more/made-up.md"
        (self.root / more).parent.mkdir()
        (self.root / more).write_text("---\nname: made-up\n---\nA job.\n")
        self.assertEqual(self.named(), [more])
        parts, at = self.parts(self.CODER)
        (self.root / more).write_text(f"---\nname: made-up\n---\n{parts[at]}\n")
        self.assertEqual(self.named(), [])
        (self.root / more).unlink()
        (self.root / more).symlink_to("nowhere.md")
        self.assertEqual(self.named(), [more])


if __name__ == "__main__":
    unittest.main()
