"""agents/config/test-routing.yaml asks for every check that reads a changed file: the real table, the cases by name,
and one rule that keeps them from going stale. No check is run.

    python3 -m unittest agents/orchestrator/tests/test_routing.py

The rule: each file a check's script reaches by its imports asks for that check. The script is the one the command
names (for `unittest discover`, every .py file in and below the folder); each `import` and `from` statement is read
with ast, inside functions too, and followed on. A name is a tracked .py file beside the file that imports it or, when
there is none, in any folder of the repository, so a folder put on sys.path is found without reading that line.

The rule does not see: a file read at run time, a script loaded by its path (runpy, spec_from_file_location), a
program that is started (subprocess), and what a `make` command compiles. Cases by name below hold some of these, the
ones found by reading the scripts: the list is not proven complete, and a new one is added by hand.
"""
import ast
import functools
import itertools
import posixpath
import re
import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import check_config  # noqa: E402
import conf  # noqa: E402
import pre_push  # noqa: E402
import reference  # noqa: E402

TABLE = pre_push.routing()
FILES = [name for name in subprocess.run(["git", "-C", str(REPO), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0") if name]
PYTHON = {name for name in FILES if name.endswith(".py")}
FOLDERS = sorted({"" if str(up) == "." else str(up) for name in PYTHON for up in PurePosixPath(name).parents})

SERVER = ["play-tools", "server", "tools", "smoke", "harness", "double-ko", "story"]
SETTINGS = ["config", "orchestrator-tests"]
# Each path asks for at least these checks.
CASES = {
    "agents/mcp/mcp_server.py": SERVER,
    "agents/mcp/harness.lua": SERVER,
    "agents/mcp/play/story.py": SERVER,
    "tests/play/story_check.py": ["story", "double-ko", "harness"],  # check_double_ko.py and check_harness.py import it
    # read by the settings check or by the orchestrator's tests
    "agents/players/bosses.py": SETTINGS,
    "agents/players/fleet.sh": SETTINGS,
    "app/Makefile": SETTINGS,
    "agents/saved_runs/bug-average-0-r4e/journal.md": SETTINGS,
    "agents/results/rounds/r4/manifest.json": SETTINGS,
    "agents/results/playthrough_runs.csv": SETTINGS,
    ".github/workflows/ci.yml": SETTINGS,  # test_ci.py holds it against the table
    "app/src/monotype/trials.c": ["orchestrator-tests", "story"],  # the story check's parts are its types (test_pre_push.py)
    "app/data/maps/Route101/scripts.inc": ["orchestrator-tests", "story"],  # test_draw.py reads the types offered there
    "app/src/new_game.c": ["story"],  # New Game+: a base file that a scene of the story check plays
    # what test_reference.py holds the reference pages against
    **{name: ["orchestrator-tests"] for name in [*reference.OTHER_SCRIPTS, reference.RISKS]},
}
# What tests/tools_check.py loads, copies, starts or reads by path, outside the folders whose rules ask for `tools`.
TOOLS_READS = [
    "agents/config/resources.yaml",  # the recorded spending approval, read as it is
    "agents/orchestrator/authorized_jobs.json",  # the real list authorizes nothing
    "agents/orchestrator/job_auth.py", "agents/orchestrator/conf.py",  # copied beside fleet.sh, which runs them
    "agents/orchestrator/draw.py",  # started, to make a draw
    "agents/orchestrator/aggregate.py",  # loaded, to read a game's facts
    "app/data/maps/Route101/scripts.inc",  # the types offered there
    "app/include/constants/pokemon.h", "app/include/constants/species.h",  # mcp_server.py reads them when it is loaded
    "app/src/monotype/trials.c",  # the story check's trials, taken out of its source
]
# What decides whether a job that costs money may start: the guard `approvals` holds these seven, the three of
# STARTERS and the four of LOADED below, no file beside them.
APPROVALS = [
    "agents/orchestrator/job_auth.py",  # reads the owner's dated yes
    "agents/orchestrator/scheduler.py", "agents/orchestrator/run_job.py",  # the queue and the job runner
    "agents/config/resources.yaml",  # the recorded spending approval
    "agents/orchestrator/authorized_jobs.json",  # the authorized play jobs
    ".claude/settings.json",  # the line that lets a command run unasked
    "agents/players/fleet.sh",  # the play line
]
BESIDE_APPROVALS = ["agents/orchestrator/aggregate.py", "agents/players/fleet_machine.md", "agents/config/models.yaml"]
# What in the end starts a paid session (TLS-185): the play line starts the first, which starts the second, and the
# third beside them. The same guard holds these three, not a file that lies beside them.
STARTERS = ["agents/players/batch.sh", "agents/players/playthrough.py", "agents/players/interview.py"]
BESIDE_STARTERS = ["agents/players/README.md", "agents/players/album.py"]
# What those load or the play line starts, and the queue's file (TLS-218): the same guard.
LOADED = ["agents/players/backup.py", "agents/players/keep.sh", "agents/mcp/mcp_server.py", "agents/orchestrator/queue.json"]
# The rules as they were at d30a5046 (TLS-120), kept here because a shallow checkout does not hold that commit: no
# tracked file asks for fewer checks than under these, the documents under agents/mcp/ excepted. A change that means
# to ask for fewer changes this copy too and says why.
# Changed by TLS-138: a ticket's file, BOARD.md and CLOSED.md ask for no config and no orchestrator-tests: `ticket.py
# check`, run for every change, now holds what only the orchestrator's tests compared them with, and check_config.py
# reads nothing under agents/tickets/.
# Changed by TLS-294: a file under agents/work/ (a round's working papers) may ask for no more than `config` beside the
# checks of every change. A list or a picture there was a path no rule knew, so it asked every check; nothing there
# reaches the game.
FLOOR = r'''
rules:
  - paths: ["app/**", Makefile]
    except: ["app/**/*.md"]
    checks: [unit-tests, smoke]
    why: "what the game is built from"
  - paths: ["app/data/**", "app/src/monotype/**", "app/include/monotype*", "app/dev_scripts/**"]
    checks: [story]
    why: "dialogue, scenes and map scripts, and the scripts that write them"
  - paths: ["app/src/battle*", "app/src/monotype/**", "app/data/battle_*", "app/include/battle*"]
    checks: [double-ko]
    why: "the battle's turns, its menus and the knock-out animations"
  - paths: ["app/src/data/**", "app/src/monotype/data/**", "app/include/constants/**", "app/include/config/**"]
    checks: [sets]
    why: "teams, moves, stats and levels"
  - paths: ["app/graphics/**", "app/dev_scripts/monotype_rich_palettes.py", "app/src/data/graphics/**", "app/src/data/pokemon_graphics/**"]
    checks: [palettes]
    why: "the Pokémon's colours, pictures and palettes"
  - paths: ["agents/mcp/**"]
    checks: [play-tools, server, tools, smoke]
    why: "the emulator server and the players' tools"
  - paths: [agents/mcp/harness.lua]
    checks: [harness]
    why: "the script inside the emulator"
  - paths:
      - "agents/players/**"
      - "agents/teams/**"
      - agents/sim/check_sets.py
      - tests/tools_check.py
      - tests/docs_check.py
      - tests/evidence_check.py
      - tests/play/screens.py
      - tests/play/lag_survey.py
      - tests/play/anim_sheet.py
      - tests/play/story_check.py
    checks: [tools]
    why: "tools that have their tests in tests/tools_check.py"
  - paths:
      - ".claude/**"
      - "agents/config/**"
      - "agents/orchestrator/**"
      - "agents/tickets/**"
      - agents/teams/README.md
      - agents/players/batch.sh
      - agents/players/playthrough.py
      - agents/players/interview.py
      - ".githooks/**"
    except: [agents/tickets/BOARD.md, agents/tickets/CLOSED.md, "agents/tickets/open/*.md", "agents/tickets/archive/*.md"]
    checks: [config, orchestrator-tests]
    why: "roles, seats, settings, tickets and the orchestrator's scripts"
  - paths: ["agents/sim/**"]
    checks: [sim-tests, sets, tools, calibration-tests, calibration-check]
    why: "the simulator and the scripts that read its results"
  - paths: ["agents/results/calibration*/**", "agents/results/sim_*"]
    checks: [calibration-check]
    why: "the committed calibration reports and the fights they are made from"
  - paths: ["tests/unit/**"]
    checks: [unit-tests]
    why: "the tests inside the game"
  - paths: [tests/play/smoke.py]
    checks: [smoke]
    why: "the check itself"
  - paths: [tests/play/story_check.py]
    checks: [story]
    why: "the check itself"
  - paths: [tests/play/check_play.py]
    checks: [play-tools]
    why: "the check itself"
  - paths: [tests/play/check_server.py]
    checks: [server]
    why: "the check itself"
  - paths: [tests/play/check_harness.py]
    checks: [harness]
    why: "the check itself"
  - paths: [tests/play/check_double_ko.py]
    checks: [double-ko]
    why: "the check itself"
  - paths: ["docs/**", "**/*.md", "*.md", "agents/results/**", "agents/saved_runs/**", ".gitignore", ".gitattributes"]
    checks: []
    why: "documents and stored results: the checks run for every change read them"
  - paths: [".github/**"]
    checks: []
    why: "the workflow runs on GitHub's machines; no check here can run it, so a change to it is proven only by a run there"
  - paths: ["showcase/**"]
    checks: []
    why: "the showcase's page has no check of its own; it is looked at before it is updated"
  - paths: ["agents/work/**"]
    checks: [config]
    why: "a running round's working papers"
'''


# The one exception to FLOOR (TLS-312): these two, and no third, ask for fewer checks than under it, where no rule knew
# them and they asked every check. The owner, Jan 1, 2027: "Yes the two new scripts, tests/gfx_check.py (TLS-161) and
# tests/play/clip.py (TLS-309), get their entries in the push gate's table". Each is given with the script it stands beside.
OWNERS_YES = {"tests/gfx_check.py": "tests/play/screens.py", "tests/play/clip.py": "tests/play/anim_sheet.py"}


# What check_config.py reads and can fault: files that asked for no `config` before TLS-174, one or more for each folder,
# pattern and kind of script. How they are known: settings_check_reads() below, by the script's own lists (an audit hook
# on the script's process showed the same files being opened).
CONFIG_READS = [
    "Makefile", "app/config.mk",
    "app/dev_scripts/monotype_mentor_text.py", "app/dev_scripts/followers/rename.sh",
    "agents/mcp/mcp_server.py", "agents/mcp/harness.lua", "agents/mcp/cloud_setup.sh",
    "agents/sim/bands.py", "agents/sim/overnight.sh",
    "agents/teams/worktree.sh",
    "agents/results/calibration_ctl/topup1/BUG.sh",
    "docs/team-setup.html", "showcase/index.html", "showcase/showcase_data.py",
    "tests/docs_check.py", "tests/play/story_check.py", "tests/unit/bag.c",
    # documents, searched for a retired name
    "README.md", "CLAUDE.md", "app/README.md", "agents/README.md", "agents/mcp/README.md", "docs/STORY.md", "tests/README.md",
]
# What the orchestrator's tests read outside their own folder and did not ask for them before TLS-174. Found by reading
# the tests, with a trace of the files they open (strace) as a second look.
TESTS_READ = [
    "app/config.mk",  # test_locks.py, through `make -n`
    "agents/mcp/cloud_setup.sh",  # test_pre_push.py, the line that switches the push hook on
    ".gitignore",  # test_check_config.py copies it
    "agents/sim/calibration/plan.py", "agents/sim/calibration/matchups_measured.csv", "agents/sim/calibration/targets.json",  # test_sim_jobs.py runs plan.py
    "agents/results/calibration_ctl/topup1/BUG.sh", "agents/results/lever_lines/first/BUG.sh",  # test_sim_jobs.py plans their lines
    "agents/mcp/mcp_server.py", "agents/sim/overnight.sh",  # test_digest.py reads every script under agents/ and tests/
    "tests/play/smoke.py", "app/dev_scripts/monotype_boss_text.py", "app/dev_scripts/monotype_rich_palettes.py",  # this file reads what each check imports
]


def settings_check_reads(files: list[str] = FILES) -> set[str]:
    """The files of `files` (the tracked ones) that check_config.py reads whole, by its own lists: a script (for a model or
    an effort), a file of the folders and patterns it searches for a retired name, a settings or role file of any .claude/
    folder, and a command or skill file of one (for the model or the effort in its head). Not the files it opens for their
    first two bytes alone, to see whether they are scripts."""
    def script(name: str) -> bool:
        if name.startswith(check_config.NOT_READ) and not name.startswith("app/dev_scripts/") or not (REPO / name).is_file():
            return False
        if name.endswith(check_config.SCRIPTS) or PurePosixPath(name).name == "Makefile" or name.startswith(".github/") and name.endswith((".yml", ".yaml")):
            return True
        with (REPO / name).open("rb") as file:
            return file.read(2) == b"#!"

    searched = tuple(f"{folder}/" for folder in check_config.SCANNED)
    also = [pre_push.pattern(glob) for glob in check_config.ALSO]
    return {name for name in files if script(name)
            or (name.startswith(searched) or any(glob.fullmatch(name) for glob in also)) and not name.startswith(check_config.NOT_SCANNED)
            or any(re.search(read, name) for read in (check_config.SECOND, check_config.ROLE_FILE, check_config.HEADS))}


# The guards as they were at 824bdf6b (before TLS-215): no tracked file asks for fewer guards than under these. A change
# that means to take a file from a guard changes this copy too and says why.
GUARD_FLOOR = r'''
guards:
  - name: gate
    paths: [agents/orchestrator/pre_push.py, agents/orchestrator/conf.py, agents/orchestrator/locks.py, ".githooks/**", agents/config/test-routing.yaml]
  - name: gate-inputs
    paths: [GNUmakefile, makefile, Makefile, app/GNUmakefile, app/makefile, app/Makefile, agents/config/resources.yaml, "app/*.mk", "app/libagbsyscall/**/GNUmakefile", "app/libagbsyscall/**/makefile", "app/libagbsyscall/**/Makefile", "app/tools/**/GNUmakefile", "app/tools/**/makefile", "app/tools/**/Makefile"]
  - name: approvals
    paths: [agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/run_job.py, agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, .claude/settings.json, agents/players/fleet.sh, agents/players/batch.sh, agents/players/playthrough.py, agents/players/interview.py]
  - name: check-scripts
    paths: [tests/docs_check.py, tests/evidence_check.py, tests/tools_check.py, agents/tickets/ticket.py, agents/orchestrator/check_config.py, agents/sim/check_sets.py, agents/sim/calibration/check.py, app/dev_scripts/monotype_rich_palettes.py, tests/play/smoke.py, tests/play/check_server.py, tests/play/check_play.py, tests/play/check_harness.py, tests/play/check_double_ko.py, tests/play/story_check.py]
  - name: test-folders
    paths: ["agents/orchestrator/tests/**", "agents/sim/tests/**", "agents/sim/calibration/tests/**"]
  - name: unit-tests
    paths: ["tests/unit/**"]
'''


def needs(path: str, table: dict = TABLE) -> set[str]:
    return set(pre_push.needed([path], table)[0])


def guarded_files(paths: list[str], table: dict = TABLE) -> dict[str, set[str]]:
    """Each guard with those of `paths` it covers, as the gate asks for a push that changes them (git's listing is given)."""
    with mock.patch.object(pre_push, "file_names", return_value=paths):
        return {name: set(covered) for name, (covered, _) in pre_push.guarded("HEAD", "HEAD", table, table).items()}


def guards(path: str) -> set[str]:
    """The guards a push that changes this path alone needs a word for."""
    return set(guarded_files([path]))


def imports(file: str) -> set[str]:
    """The repository's files that this file's import statements name."""
    own, out = str(PurePosixPath(file).parent), set()

    def found(folder: str, parts: list[str]) -> set[str]:
        stems = [str(PurePosixPath(folder, *parts[:end])) for end in range(1, len(parts) + 1)]
        return {name for stem in stems for name in (f"{stem}.py", f"{stem}/__init__.py") if name in PYTHON}

    for node in ast.walk(ast.parse((REPO / file).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            named = [(0, alias.name.split(".")) for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            named = [(node.level, [*(node.module.split(".") if node.module else []), alias.name]) for alias in node.names]
        else:
            continue
        for level, parts in named:
            if level:
                folders = [str(PurePosixPath(file).parents[level - 1])]
            else:
                folders = [own] if found(own, parts) else FOLDERS
            out = out.union(*(found(folder, parts) for folder in folders))
    return out


def reached(command: list[str]) -> set[str]:
    """The scripts a command runs and every file of the repository they import, however far."""
    words = [word.removeprefix("./").rstrip("/") for word in command]
    todo = [name for name in PYTHON if any(name == word or name.startswith(f"{word}/") for word in words)]
    seen: set[str] = set()
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += imports(name)
    return seen


MAKE_NAMES = ("GNUmakefile", "makefile", "Makefile")  # in the order GNU make looks for them in a folder


def build_make_files() -> dict[str, set[str]]:
    """The make files of app/ that its build includes or runs, by reading app/Makefile and app/make_tools.mk: what the
    `include` lines name, the file after `$(MAKE) -f` and the make file of each folder after `$(MAKE) -C`. Where that
    folder is `$@` or `$(tooldir)`, the lists of tools are read too. The files they name are not read in turn."""
    lines = [line.split("#")[0] for name in ("app/Makefile", "app/make_tools.mk")
             for line in (REPO / name).read_text(encoding="utf-8").replace("\\\n", " ").splitlines()]

    def words(variable: str) -> list[str]:
        return [word for line in lines if (value := re.match(rf"{variable}[ \t]*[:+?]?=(.*)", line)) for word in value[1].split()]

    def after(option: str) -> set[str]:
        found = rf"\$\(MAKE\)[^;|&]*?[ \t]{option}[ \t]+(\$\([^)]*\)|[^ \t;)]+)"
        return {word for line in lines for word in re.findall(found, line)}

    included = set()
    for line in lines:
        if match := re.match(r"[ \t]*([-s]?)include[ \t]+(.*)", line):
            # an optional include of a variable names the dependency files the build writes itself
            included |= {f"app/{word}" for word in match[2].split() if not (match[1] and "$" in word)}
    folders = after("-C")
    if folders & {"$@", "$(tooldir)"}:
        lists = {name for line in lines for name in re.findall(r"\$\((\w+):%=\$\(TOOLS_DIR\)/%\)", line)}
        folders -= {"$@", "$(tooldir)"}
        folders |= {f"{words('TOOLS_DIR')[0]}/{tool}" for name in lists for tool in words(name)}
    run = {next((f"app/{folder}/{name}" for name in MAKE_NAMES if f"app/{folder}/{name}" in FILES), f"app/{folder}/Makefile")
           for folder in folders}
    return {"include": included, "-f": {f"app/{word}" for word in after("-f")}, "-C": run}


SCRIPT_ENDINGS = (".py", ".sh", ".bash", ".pl", ".rb", ".js")
MAKE_WORD = r"(?:\$[({][\w.-]+[)}]|[\w./+-])+"  # a path as a make file writes it, with its variables


def build_scripts(makes: dict[str, str], files: list[str]) -> tuple[set[str], list[str]]:
    """The scripts that these make files ({path: text}) name, in a recipe, a $(shell ...) or a variable, each taken from
    the folder of its make file; and what cannot be followed: a word that ends like a script and is no file of `files`,
    and a line that starts Python with no script found on it. A script has such an ending or starts with `#!`. A variable
    is read from every make file of the folder, with each one-word value it is given in any of them."""
    tracked = set(files)
    lines = [(str(PurePosixPath(name).parent), re.sub(r"(^|\s)#.*", "", line))
             for name, text in makes.items() for line in text.replace("\\\n", " ").splitlines()]
    values: dict[tuple[str, str], set[str]] = {}
    for folder, line in lines:
        if match := re.match(rf"[ \t]*(?:(?:override|export)[ \t]+)*([\w.-]+)[ \t]*[:+?]*=[ \t]*({MAKE_WORD})[ \t]*$", line):
            values.setdefault((folder, match[1]), set()).add(match[2])

    def spelled(folder: str, word: str, depth: int = 0) -> set[str]:
        for match in re.finditer(r"\$[({]([\w.-]+)[)}]", word):
            if depth < 8 and (folder, match[1]) in values:
                return set().union(*(spelled(folder, word[:match.start()] + value + word[match.end():], depth + 1)
                                     for value in values[folder, match[1]]))
        return {word}

    def is_script(name: str) -> bool:
        if name.endswith(SCRIPT_ENDINGS):
            return True
        if name not in tracked or not (REPO / name).is_file():
            return False
        with (REPO / name).open("rb") as file:
            return file.read(2) == b"#!"

    scripts, lost = set(), []
    for folder, line in lines:
        found = set()
        for word in re.findall(MAKE_WORD, line):
            for path in spelled(folder, word):
                name = posixpath.normpath(posixpath.join(folder, path))
                if is_script(name):
                    found.add(name)
        scripts |= found & tracked
        lost += [f"{folder}: {name}" for name in sorted(found - tracked)]
        if not found and re.search(r"(?<![\w./-])python[0-9.]*(?![\w/-])", line):
            lost.append(f"{folder}: {line.strip()}")
    return scripts, lost


class Routing(unittest.TestCase):
    def setUp(self) -> None:  # every tracked file is asked about: each pattern is made once
        patterns = mock.patch.object(pre_push, "pattern", functools.lru_cache(maxsize=None)(pre_push.pattern))
        patterns.start()
        self.addCleanup(patterns.stop)

    def test_the_cases_by_name(self) -> None:
        for path, checks in CASES.items():
            with self.subTest(path=path):
                self.assertIn(path, FILES)  # a case whose file is gone proves nothing
                self.assertEqual(sorted(set(checks) - needs(path)), [], "not asked for")

    def test_what_the_settings_check_reads_asks_for_it(self) -> None:
        for path in CONFIG_READS:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("config", needs(path))

    def test_every_file_the_settings_check_reads_whole_asks_for_it(self) -> None:
        read = settings_check_reads()
        self.assertLessEqual(set(CONFIG_READS), read)  # the lists taken from the script reach the files named above
        self.assertEqual(sorted(name for name in read if "config" not in needs(name))[:10], [])

    def test_a_file_in_a_claude_folder_anywhere_asks_for_the_settings_check(self) -> None:
        for path in ("docs/.claude/settings.local.json", "app/.claude/agents/x.md", "showcase/.claude/settings.json", "app/.claude/settings.local.json"):
            with self.subTest(path=path):
                self.assertIn("config", needs(path))
        self.assertLessEqual({"build", "unit-tests", "smoke", "story"}, needs("app/.claude/settings.local.json"))

    def test_a_claude_folder_written_in_any_case_asks_for_the_settings_check(self) -> None:
        # the last of these three asked before the rules for the other cases: the folder itself is in small letters
        named = [".Claude/commands/x.md", "app/.CLAUDE/skills/y/SKILL.md", "docs/.claude/Commands/x.md"]
        folders = (".Claude", ".CLAUDE", ".cLaUdE")
        made_up = [f"{depth}{folder}/{file}" for folder in folders for depth, file in
                   (("", "commands/x.md"), ("app/", "skills/y/run"), ("agents/results/a/b/", "settings.local.json"))]
        every = ["." + "".join(letters) for letters in itertools.product(*((letter, letter.upper()) for letter in "claude"))]
        self.assertEqual(len(set(every)), 64)
        made_up += [path for folder in every for path in (f"{folder}/agents/x.md", f"docs/a/{folder}/agents/x.md",
                    f"app/{folder}/settings.json", f"app/src/a/{folder}/commands/x",
                    f"agents/results/{folder}/settings.json", f"agents/results/a/b/{folder}/skills/y/z.txt")]
        self.assertEqual([path for path in [*named, *made_up] if "config" not in needs(path)][:10], [])
        for path in ("app/.claudex/x.h", "app/x.Claude/x.h", "app/.Claude", "agents/results/.Claudex/x.json"):
            with self.subTest(beside=path):
                self.assertNotIn("config", needs(path))

    def test_the_list_of_what_the_settings_check_reads_holds_the_heads_of_command_and_skill_files(self) -> None:
        # none is tracked today, so the list is asked about made-up names, which only the heads' pattern takes
        heads = ["app/.claude/commands/x.md", "app/.Claude/commands/x.md", "app/.CLAUDE/skills/y/SKILL.md", "app/a/.claude/skills/y/run"]
        beside = ["app/.claude/other/x.md", "app/.claudex/commands/x.md", "app/commands/x.md"]
        self.assertEqual(settings_check_reads([*heads, *beside]), set(heads))
        self.assertEqual([path for path in heads if "config" not in needs(path)], [])
        with mock.patch.object(check_config, "HEADS", r"^app/commands/"):  # the pattern is the check's own, not a copy
            self.assertEqual(settings_check_reads([*heads, *beside]), {"app/commands/x.md"})

    def test_a_stored_file_without_an_ending_asks_for_the_settings_check_and_a_record_beside_it_does_not(self) -> None:
        for path in ("agents/results/a/run", "agents/results/run", "agents/results/a.b/c/run"):
            with self.subTest(path=path):
                self.assertIn("config", needs(path))
        for path in ("agents/results/x/notes.md", "agents/results/x/data.csv", "agents/results/x/record.json", "agents/results/run/notes.md"):
            with self.subTest(record=path):
                self.assertEqual(needs(path), set(TABLE["always"]))

    def test_a_path_beside_the_new_rules_that_no_rule_knows_still_gets_every_check(self) -> None:
        for path in ("new_folder/.claude/settings.json", "agents/new/.claude/settings.json", "agents/new/tool.py", "tests/play/new.py", "new.mk",
                     ".Claude/settings.json", ".CLAUDE/commands/run", "new_folder/.Claude/settings.json", "agents/new/.cLaUdE/settings.local.json"):
            with self.subTest(path=path):
                self.assertEqual(needs(path), set(TABLE["checks"]))

    def test_a_rounds_working_papers_ask_for_the_quick_checks_only(self) -> None:
        quick = {*TABLE["always"], "config"}
        papers = [f"agents/work/ideas-1/{name}" for name in ("evidence/list.csv", "picture.png", "notes.txt", "page.md")]
        for path in [*papers, "agents/work/list.csv"]:
            with self.subTest(path=path):
                self.assertEqual(needs(path), quick)
        self.assertEqual(set(pre_push.needed(papers, TABLE)[0]), quick)
        for path in ("agents/work/ideas-1/tool.py", "agents/work/ideas-1/evidence/run.sh", "agents/work/tool.py"):
            with self.subTest(script=path):
                self.assertEqual(needs(path), quick | {"orchestrator-tests"} | ({"tools"} if path.endswith(".py") else set()))
        for path in ("agents/list.csv", "agents/workshop/list.csv"):
            with self.subTest(beside=path):
                self.assertEqual(needs(path), set(TABLE["checks"]))

    def test_the_trainers_the_species_and_the_maps_ask_for_the_tests_that_read_them(self) -> None:
        self.assertEqual(TABLE["checks"]["game-tables"]["command"], ["python3", "-m", "unittest", *(f"agents/orchestrator/tests/test_{name}.py" for name in ("level_curve", "map_check", "map_sketch", "map_table"))])
        for path in ("app/src/data/trainers.party", "app/src/data/pokemon/species_info/gen_1_families.h", "app/data/maps/Route101/map.json", "app/data/layouts/layouts.json",
                     # read by the same tests and their scripts
                     "app/data/tilesets/primary/general/metatile_attributes.bin", "app/src/data/tilesets/headers.h", "app/src/graphics.c",
                     "app/src/metatile_behavior.c", "app/include/constants/metatile_behaviors.h", "app/include/constants/event_objects.h",
                     "app/include/constants/species.h", "app/include/constants/monotype_quests.h", "app/src/battle_script_commands.c",
                     "app/src/data/wild_encounters.json", "app/src/data/region_map/region_map_sections.json",
                     "app/src/monotype/data/bosses.h", "app/src/monotype/data/rivals.h",
                     # what the check's command runs: its test files and the scripts they import
                     *(f"agents/orchestrator/tests/test_{name}.py" for name in ("level_curve", "map_check", "map_sketch", "map_table")),
                     *(f"agents/orchestrator/{name}.py" for name in ("level_curve", "map_check", "map_sketch", "map_table", "digest", "team_digest"))):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("game-tables", needs(path))
        for path in ("app/src/main.c", "app/data/scripts/day_care.inc", "app/src/data/items.h", "app/include/constants/items.h",
                     "app/src/monotype/mentor.c", "agents/orchestrator/draw.py"):
            with self.subTest(beside=path):
                self.assertIn(path, FILES)
                self.assertNotIn("game-tables", needs(path))

    def test_what_the_orchestrators_tests_read_asks_for_them(self) -> None:
        for path in TESTS_READ:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("orchestrator-tests", needs(path))
        makes = [name for name in FILES if PurePosixPath(name).parent == PurePosixPath("app") and name.endswith(".mk")]
        imported = set().union(*(reached(entry["command"]) for entry in TABLE["checks"].values()))
        # test_digest.py's three patterns
        scripts = {name for name in FILES if (name.startswith("agents/") and name.endswith((".py", ".sh")) or name.startswith("tests/") and name.endswith(".py"))
                   and not {"saved_runs", "runs"} & set(PurePosixPath(name).parts)}
        self.assertTrue(makes and imported and scripts)
        self.assertEqual(sorted(name for name in {*makes, *imported, *scripts} if "orchestrator-tests" not in needs(name))[:10], [])

    def test_what_tools_check_reads_by_path_asks_for_tools(self) -> None:
        for path in TOOLS_READS:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("tools", needs(path))

    # TLS-231: tests/tools_check.py reads every tracked Python file outside app/ (class SimulatorImports).
    def test_a_changed_python_file_outside_app_asks_for_tools(self) -> None:
        for path in ("agents/orchestrator/scheduler.py", "agents/tickets/ticket.py", "showcase/showcase_data.py", "tests/play/smoke.py"):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("tools", needs(path))
        outside = sorted(name for name in PYTHON if not name.startswith("app/"))
        self.assertEqual([name for name in outside if "tools" not in needs(name)][:10], [])
        folders = (".claude", ".githooks", ".github", "agents/config", "agents/orchestrator", "agents/tickets", "agents/results",
                   "agents/saved_runs", "agents/work", "docs", "showcase", "tests/unit")
        made_up = [f"{folder}/{depth}new.py" for folder in folders for depth in ("", "a/b/")]  # none of these exists
        self.assertEqual([path for path in made_up if "tools" not in needs(path)], [])

    # A rule that names a path no other rule knows would take every check but its own from it.
    def test_the_rule_for_python_files_names_only_paths_another_rule_knows(self) -> None:
        found = [rule for rule in TABLE["rules"] if rule["why"].startswith("tests/tools_check.py reads every tracked Python file")]
        self.assertEqual([rule["checks"] for rule in found], [["tools"]])
        without = dict(TABLE, rules=[rule for rule in TABLE["rules"] if rule is not found[0]])
        made_up = [glob.replace("**/", depth).replace("*", "new") for glob in found[0]["paths"] for depth in ("", "a/b/")]
        self.assertEqual(pre_push.needed(made_up, without)[1], [])
        for path in ("new.py", "new_folder/new.py", "agents/new.py", "agents/new/new.py", "tests/new.py", "tests/play/check_new.py"):
            with self.subTest(unknown=path):
                self.assertEqual(needs(path), set(TABLE["checks"]))

    def test_every_file_the_rom_is_built_from_asks_for_the_story_check(self) -> None:
        built = [name for name in FILES if name == "Makefile" or (name.startswith("app/") and not name.endswith(".md"))]
        self.assertIn("app/src/new_game.c", built)
        self.assertEqual([name for name in built if "story" not in needs(name)][:10], [])

    def test_a_document_under_agents_mcp_asks_for_no_emulator_and_no_build(self) -> None:
        checks = needs("agents/mcp/README.md")
        self.assertEqual(sorted(name for name in checks if TABLE["checks"][name]["tier"] != "quick" or TABLE["checks"][name].get("needs_rom")), [])

    def test_a_ticket_the_board_and_the_closed_list_ask_for_the_always_run_checks_only(self) -> None:
        always = set(TABLE["always"])
        opened = next(name for name in FILES if name.startswith("agents/tickets/open/"))
        closed = next(name for name in FILES if name.startswith("agents/tickets/archive/"))
        pages = ["agents/tickets/BOARD.md", "agents/tickets/CLOSED.md"]
        for path in (opened, closed, *pages):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual(needs(path), always)
        self.assertEqual(set(pre_push.needed([opened, closed, *pages], TABLE)[0]), always)
        self.assertNotIn("orchestrator-tests", always)
        # the tool, its document and its table; the queue's file, which test_scheduler.py reads as it is
        for path in ("agents/tickets/ticket.py", "agents/tickets/README.md", "agents/tickets/migration.tsv", "agents/orchestrator/queue.json"):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertLessEqual(set(SETTINGS), needs(path))
        for script in ("agents/tickets/ticket.py", "agents/orchestrator/scheduler.py"):
            with self.subTest(beside=script):
                self.assertLessEqual(set(SETTINGS), set(pre_push.needed([opened, script], TABLE)[0]))

    def test_what_approves_a_paid_job_is_guarded_and_the_files_beside_it_are_not(self) -> None:
        for path in [*APPROVALS, *BESIDE_APPROVALS]:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual("approvals" in guards(path), path in APPROVALS)

    def test_the_scripts_that_start_players_are_guarded_and_the_files_beside_them_are_not(self) -> None:
        for path in [*STARTERS, *BESIDE_STARTERS]:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual("approvals" in guards(path), path in STARTERS)

    def test_the_guard_over_paid_work_names_these_fourteen_files_and_nothing_else(self) -> None:
        named = next(guard["paths"] for guard in TABLE["guards"] if guard["name"] == "approvals")
        self.assertEqual(sorted(named), sorted([*APPROVALS, *STARTERS, *LOADED]))
        self.assertEqual([path for path in LOADED if path not in FILES or "approvals" not in guards(path)], [])

    def test_the_spending_approval_needs_the_word_of_both_guards_that_name_it(self) -> None:
        self.assertEqual(guards("agents/config/resources.yaml"), {"approvals", "gate-inputs"})

    def test_every_name_gnu_make_reads_in_the_two_folders_is_a_gate_input(self) -> None:  # of the six, only the two named Makefile exist today
        for path in ("GNUmakefile", "makefile", "Makefile", "app/GNUmakefile", "app/makefile", "app/Makefile"):
            with self.subTest(path=path):
                self.assertIn("gate-inputs", guards(path))

    def test_every_make_file_the_build_includes_or_runs_is_a_gate_input(self) -> None:
        named = build_make_files()
        for how, files in named.items():  # a reading that finds nothing would pass
            self.assertTrue(files, f"no make file is found by `{how}`")
        for path in sorted(set().union(*named.values())):
            with self.subTest(path=path):
                self.assertIn(path, FILES)  # a name that was not read right is no tracked file
                self.assertIn("gate-inputs", guards(path))

    def test_a_new_make_file_of_the_build_is_a_gate_input_and_a_source_beside_it_is_not(self) -> None:  # none of these exists
        new = ["app/x.mk", *(f"app/{folder}/{name}" for folder in ("tools/x", "tools/x/y", "libagbsyscall") for name in MAKE_NAMES)]
        for path in new:
            with self.subTest(path=path):
                self.assertIn("gate-inputs", guards(path))
        for path in ("app/tools/gbafix/gbafix.c", "app/libagbsyscall/libagbsyscall.s"):
            with self.subTest(beside=path):
                self.assertIn(path, FILES)
                self.assertNotIn("gate-inputs", guards(path))

    def test_every_script_the_build_runs_is_under_a_guard(self) -> None:
        makes = {name: (REPO / name).read_text(encoding="utf-8") for name in FILES
                 if (name.endswith(".mk") or PurePosixPath(name).name in MAKE_NAMES) and "gate-inputs" in guards(name)}
        scripts, lost = build_scripts(makes, FILES)
        self.assertEqual(lost, [], "a make file of the build runs what this test cannot find")
        # one for each way a script is named today, so that a reading that finds less cannot pass
        for name in ("app/check_history.sh", "agents/orchestrator/locks.py", "app/dev_scripts/monotype_rich_palettes.py",
                     "app/tools/learnset_helpers/make_teachables.py", "app/tools/misc/make_scr_cmd_constants.py"):
            self.assertIn(name, scripts)
        todo = list(scripts)
        while todo:  # and each module a script imports from its own folder, which is run with it
            name = todo.pop()
            if name in PYTHON:
                beside = {module for module in imports(name) if module.startswith(f"{PurePosixPath(name).parent}/")}
                todo += beside - scripts
                scripts |= beside
        for name in sorted(scripts):
            with self.subTest(script=name):
                self.assertTrue(guards(name), "the build runs it and it is under no guard")
        # a line added later is found, and no guard holds its script until the table names it (none of these exists)
        later = {"app/Makefile": "TOOLS_DIR := tools\nNEW_DIR := $(TOOLS_DIR)/newtool\n",
                 "app/x.mk": "x.h: x.json\n\tpython3 $(NEW_DIR)/gen.py  # not old.py\n\t@$(SHELL) ./new.sh\n"
                             "Y := $(shell python3 -m gen)\n\tpython3 $(NO_DIR)/lost.py\n"}
        found, lost = build_scripts(later, ["app/tools/newtool/gen.py", "app/new.sh"])
        self.assertEqual(found, {"app/tools/newtool/gen.py", "app/new.sh"})
        self.assertEqual(lost, ["app: Y := $(shell python3 -m gen)", "app: app/$(NO_DIR)/lost.py"])
        self.assertEqual(guarded_files(sorted(found)), {})

    def test_a_module_beside_a_build_script_is_guarded_and_a_script_run_by_hand_is_not(self) -> None:
        for path in ("app/tools/learnset_helpers/x.py", "app/tools/mining_minigame/x/y.py", "app/tools/misc/re.py",
                     "app/tools/wild_encounters/json.py"):  # none of these exists
            with self.subTest(path=path):
                self.assertIn("gate-inputs", guards(path))
        for path in ("app/tools/find_func/find_func.py", "app/tools/wav2agb/test_fast_compress.sh", "app/dev_scripts/make_bps.py",
                     "app/tools/learnset_helpers/porymoves_files/sv.json"):
            with self.subTest(beside=path):
                self.assertIn(path, FILES)
                self.assertNotIn("gate-inputs", guards(path))

    # The owner, Dec 30: the guard names the scripts the build runs, not the list of music. The build makes rules of that
    # list, but it changes whenever a song is added, and ordinary game work asks no second party's word. The limit is
    # written where the guard is described: in its `why`, which the gate prints and the reference page shows.
    def test_the_list_of_music_is_under_no_guard_and_the_guard_says_so(self) -> None:
        music = "app/sound/songs/midi/midi.cfg"
        self.assertIn(music, FILES)
        self.assertEqual(guards(music), set())
        self.assertIn(music, next(guard["why"] for guard in TABLE["guards"] if guard["name"] == "gate-inputs"))

    def test_no_file_asks_for_fewer_guards_than_before(self) -> None:
        before = guarded_files(FILES, dict(TABLE, guards=[dict(guard, why="before") for guard in conf.loads(GUARD_FLOOR, "GUARD_FLOOR")["guards"]]))
        now = guarded_files(FILES)
        for guard, files in before.items():
            with self.subTest(guard=guard):
                self.assertEqual(sorted(files - now.get(guard, set()))[:10], [], "no longer guarded")
        self.assertIn("app/check_history.sh", now["gate-inputs"] - before["gate-inputs"])  # the copy is of the table before

    # TLS-312: each of the two is guarded as a check's script, and asks what the script beside it asks for.
    def test_the_two_new_scripts_ask_what_the_script_beside_each_asks_and_are_guarded(self) -> None:
        for path, beside in OWNERS_YES.items():
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual(needs(path), needs(beside))
                self.assertEqual(needs(path), {*TABLE["always"], "tools", "config", "orchestrator-tests"})
                self.assertEqual(guards(path), {"check-scripts"})

    def test_each_file_a_checks_script_imports_asks_for_that_check(self) -> None:
        missing = []
        for check, entry in TABLE["checks"].items():
            files = reached(entry["command"])
            if entry["command"][0] != "make":  # a command whose script is not found would pass this with nothing
                self.assertTrue(files, f"no script of this repository is found in the command of {check}")
            missing += [f"{check}: {name}" for name in sorted(files) if check not in needs(name)]
        self.assertEqual(missing, [], "a change of the file does not ask for the check that imports it")

    def test_the_imports_are_followed_to_the_files_they_name(self) -> None:
        story = reached(TABLE["checks"]["story"]["command"])
        for name in ("agents/mcp/mcp_server.py", "agents/mcp/play/__init__.py", "agents/mcp/play/story.py",
                     "app/dev_scripts/monotype_boss_text.py", "tests/play/check_save.py"):
            self.assertIn(name, story)
        self.assertIn("tests/play/story_check.py", reached(TABLE["checks"]["harness"]["command"]))

    def test_no_file_asks_for_fewer_checks_than_before(self) -> None:
        before = dict(TABLE, rules=conf.loads(FLOOR, "FLOOR")["rules"])
        fewer = {}
        for name in FILES:
            if name.startswith("agents/mcp/") and name.endswith(".md") or name in OWNERS_YES:
                continue
            if lost := needs(name, before) - needs(name):
                fewer[name] = sorted(lost)
        self.assertEqual(dict(list(fewer.items())[:10]), {}, f"{len(fewer)} files ask for fewer checks")


if __name__ == "__main__":
    unittest.main()
