#!/usr/bin/env python3
"""Checks the settings of the agents' roles: python3 agents/orchestrator/check_config.py [ROOT] [--only RULE]

Only the orchestrator starts cloud sessions or scheduled tasks. So every role file in .claude/agents/ has to
withhold, in its header, the tools that start them. Exit code 1 names each file that does not, and what is wrong.
ROOT is the folder to check (this repository when not given).

The seats: agents/config/models.yaml says which model and effort each seat has, which role file serves it and
which seats have none. A role file, a launcher's own default or a table in agents/teams/README.md that says
something else is a fault, and so is a script or a document that still names the proposed table of Dec 29 or the
folder of its draft role files.

A model or an effort set elsewhere (also the rule `seats`): a key of .claude/settings.json or settings.local.json, at
any depth, whose name says model, effort or thinking; and a tracked script that is not one of the three launchers and
names the client's variables for them, or names the `claude` program and holds --model, --fallback-model, --effort, or
-m before a model's name or a variable named for one (so that `python -m` is left alone). Read are shell,
Python and JavaScript files, Makefiles, what is in .github/ as YAML and any file that starts with `#!`; not read by
this search of scripts are the game under app/ (app/dev_scripts/ is), tests/, agents/orchestrator/tests/ and this file.
Comment lines do not count. A flag put together at run time, handed to another script that hands it on, or -m before
any other word is not found. The search for the retired table's names goes its own way (SCANNED): it reads tests/.

Also set elsewhere: a key `model` or `effort`, in any case, in the head of any file under the commands/ or skills/
folder of a .claude/ folder (read from disk for the root's, and where git tracks it for one further down; the head runs
from a first line `---` to the next, or to the end; how it is read: see below). Not found there: a head that does not
start on the first line, a file in UTF-16, and what is behind a link (the rule `unasked` faults the link itself).
And in a launcher, a model or an effort flag beyond those WRITTEN counts is a fault. In a Python launcher a comment or a
text that names the flag counts too, so these are not seen: an unquoted flag and its value inside a command written as
one string, or a flag joined to its value from a second text (`"... --model " + name`), that takes the place of the one in
playthrough.py's usage line; `-m opus` inside such a string, since only a quoted `-m` is counted; and a flag's name split
into two texts (`"--mo" "del"`). These are the ways known, not a whole list.

The project's settings (the rule `unasked`, the owner's yes of Dec 30, TLS-115): .claude/settings.json lets nothing run
without a question. It is JSON whose one key is `permissions`, whose one key is `allow`, an empty list; anything else
there is a fault. Since TLS-175 also what the repository could carry beside it: a second settings file under a .claude/
folder that git tracks (a .json whose name holds "settings", such as settings.local.json), and a role file whose header
names a permission mode. No value of that key is listed as one that asks, so every value, known or not, is a fault; no
role file needs the key. Since TLS-193 also: a link that git tracks in place of a .claude/ folder or anywhere in one, in
any case of its letters (what is behind it is another path); `hooks` as a key in a role file's head; a command's or a
skill's file whose head names allowed-tools; and a head of one of those three kinds of file that holds a !!binary text,
which can spell any key, or that YAML's reader cannot read.

How a head is read: by this script's own reader, which undoes YAML's escapes and a line joined by `\\` before it looks,
and, where the PyYAML package is installed, by YAML's own reader too; what either of them finds counts. Without the
package a head that is not YAML is no fault, and the script's reader is not YAML's: a key can be written in ways that
only YAML's reader finds.

The keys of a role file's head that are compared (name, model, effort and maxTurns by `seats`; disallowedTools and tools
by `session_tools`) are read both ways too. The script's reader takes a value from a line that starts `key:`, and the same
key found any other way in the head is a fault. YAML's reader has to read the head and to agree. Without the package,
text quoted over several lines can hold such a `key:` line, and the line is taken for the key.

Not read by `unasked`: local settings that git does not track, a user's own settings and a session's permission mode;
hooks in a command's or a skill's head; a submodule in place of a .claude/ folder. A role file that the index lists and
the disk lacks is not read. One that is not UTF-8 is read as if it were: in UTF-16 its mode is not seen. A session whose
mode does not ask can still run a command; the evidence the repository has for that is the cloud session of
agents/results/audit-dec30/probe/driver.md, which ran its job's commands at a commit whose settings named none of them.

The names of Python files (the rule `module_names`, TLS-184): a script run by its path finds what is beside it before
the standard library's, so a tracked .py file outside app/ that is named like a module of the standard library is a
fault, and so is the __init__.py of a package of such a name, or a tracked link to such a package. Since TLS-230 the same
holds directly in each folder of app/ where the build runs a script (BUILD_FOLDERS), since the build would load such a
file without a guarded one being touched. That list is written here: a test of test_check_config.py, not this check,
holds it against the make files. Capitals in a file's or a package's name make no difference: the cautious side, a disk
may not tell them apart. A folder of such a name without __init__.py is none, since a module of the standard library that
the platform has still comes first. The names are sys.stdlib_module_names of the Python that runs the check (3.10 or
later), so another version finds other names (`pipes` is one up to 3.12 only), and `test`, the standard library's own
tests, is not among them. Not looked at: the rest of app/, the folders below a listed one too (the game's and the base
project's scripts, although other scripts put some of those folders on their path), a .pyw, .pyc or compiled module, and
a file git does not track. Run by its path, this script keeps its own folder off the path while it imports, so that the
file it looks for cannot take the place of a module it uses.

Commands that work through a folder (the rule `folder_commands`, the owner's yes of Dec 30, TLS-212): every role file
in .claude/agents/, below its head, and agents/teams/README.md hold FOLDER_RULE as a paragraph of its own, word for
word; where its lines break makes no difference. The words are kept here alone. Not counted: what stands in a head, in
an HTML comment or in a block of code. That a file holds the words does not show that an agent follows them.

Lists of tools (the rule `tool_lists`, the owner's yes of Dec 30, TLS-181): every role file in .claude/agents/ but those
of the seats that build (BUILDERS) has a `tools` line that names what the seat holds, so that a seat that only reads
is not given everything the session has. It faults a missing or empty line and a name with a `*`. Which names the line
holds is not judged here (`session_tools` faults the withheld ones), and that a file is not a builder's does not make
its seat unable to write: a list can name the shell, and for some seats the tools that edit files.

The header line is a setting, not yet a proof. This reads what a file asks for. Whether the runtime really
withholds the tools (also those loaded later through a search) is shown only by starting each role once, which
waits for the owner's yes.
"""
import sys  # part of Python itself: no file can take its place

# Python put this script's folder first on the path: a json.py there would be the json below. -P and -I leave it off.
if __name__ == "__main__" and not getattr(sys.flags, "safe_path", False):
    del sys.path[0]

import base64
import json
import os
import re
import subprocess
from collections import Counter
from pathlib import Path

try:
    import yaml  # where it is installed, the head of a role, command or skill file is also read by YAML's own reader
except ImportError:
    yaml = None

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402  (what it imports is loaded above)
del sys.path[0]

ROOT = Path(__file__).resolve().parents[2]
SERVER = "mcp__claude-code-remote"  # withholds every tool of that server
WITHHELD = [SERVER, "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger"]
# The role files of the seats that build. Every other role file names its tools (the rule `tool_lists`).
BUILDERS = (".claude/agents/coder.md", ".claude/agents/senior-coder.md")
SETTINGS = ".claude/settings.json"
SECOND = r"(?i)(?:^|/)\.claude/(?:.*/)?[^/]*settings[^/]*\.json$"  # a settings file; only SETTINGS itself may be tracked
ROLE_FILE = r"(?i)(?:^|/)\.claude/agents/.*\.md$"  # also of a .claude/ folder further down
MODE = r"(?i)permission[_-]?mode"  # the key, however it is quoted, spaced, indented or put between braces
ALLOWED = r"(?i)allowed[_-]?tools"  # in a command's or a skill's head: what may run without a question
IN_CLAUDE = r"(?i)(?:^|/)\.claude(?:/|$)"  # a .claude/ folder itself, or anything in one: none of it may be a link
BINARY = r"!(?:!binary|<tag:yaml\.org,2002:binary>)"  # a text that only YAML's reader can turn back into letters
# The folders of app/ where the build runs a script, each with one script it runs there (the rule `module_names`). A test
# holds them against the make files: a script the build starts to run from another folder of app/ fails it.
BUILD_FOLDERS = {
    "app": "app/check_history.sh",
    "app/dev_scripts": "app/dev_scripts/monotype_rich_palettes.py",
    "app/tools/learnset_helpers": "app/tools/learnset_helpers/make_teachables.py",
    "app/tools/mining_minigame": "app/tools/mining_minigame/analyze_sprites.py",
    "app/tools/misc": "app/tools/misc/make_scr_cmd_constants.py",
    "app/tools/wild_encounters": "app/tools/wild_encounters/wild_encounters_to_header.py",
}
# What every role file and the teams' guide say (the rule `folder_commands`). Changed here, it is changed there too.
FOLDER_RULE = " ".join("""
A command that works through a folder and everything below it (`chmod -R`, `rm -r`, `find` with `-delete` or `-exec`,
`git clean`, and any other like them) is run only with an absolute path that begins with your own scratch folder or your
own worktree and has no `..` in it, and only after `test -d` on that path has succeeded. Never give it a relative path or
`.`. Never give it a variable that could be empty (with `D` empty, `rm -r "$D/old"` removes `/old`). Never run it after a
`cd` whose failure the line does not stop at: write `cd X && ...`, not `cd X; ...`. A script of several lines begins with
`set -eu`. Nothing outside your own scratch folder and worktree is yours to change; if a command of yours did change
something there, report that first, with the command and the time.
""".split())


def header(text: str) -> dict[str, str]:
    """The fields between the first two `---` lines. A line that does not start a field belongs to the one before."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return {}
    fields, key = {}, None
    for line in lines[1:lines.index("---", 1)]:
        if field := re.match(r"([A-Za-z]+):(.*)", line):
            key, fields[field[1]] = field[1], field[2]
        elif key:
            fields[key] += "\n" + line
    return fields


def front_of(text: str) -> tuple[str, bool]:
    """The head of a file, from a first line `---` to the next one, or to the end; and whether there was a next one."""
    lines = text.removeprefix("\ufeff").split("\n")
    if lines[0].rstrip() != "---":
        return "", False
    end = next((at for at, line in enumerate(lines[1:], 1) if line.rstrip() == "---"), None)
    return "\n".join(lines[1:end]), end is not None


def undone(head: str) -> str:
    """The head without what can hide a key's letters from a search: the other line breaks YAML knows, a line joined by
    `\\` at its end, and the escapes of a double-quoted text."""
    head = re.sub("\\\\\n[ \t]*", "", re.sub("[\r\x85\u2028\u2029]", "\n", head))
    return re.sub(r"\\(?:x([0-9A-Fa-f]{2})|u([0-9A-Fa-f]{4})|U(00(?:0[0-9A-Fa-f]|10)[0-9A-Fa-f]{4}))",
                  lambda found: chr(int(found[1] or found[2] or found[3], 16)), head)


def written(head: str, name: str) -> list[str]:
    """The keys of this name (a pattern) that the script's own reader finds in an undone() head: before a `:`, at the
    start of a line or inside braces or brackets; after `?`; after an anchor, where an alias can make a key of it; and
    alone between braces."""
    start, mark = r"(?:^|[{\[,])[ \t]*", r"(?:![^\s,\[\]{}]*|&[^\s,\[\]{}]+|[>|][-+0-9]*)"
    ways = (rf"""{start}(?:(?:[-?:]|{mark})[ \t]+)*["']?({name})["']?[ \t]*:""",
            rf"""{start}(?:-[ \t]+)*\?\s+(?:{mark}\s+)*["']?({name})(?![\w-])""",
            rf"""(?<![^\s\[{{,])&(?!&)[^\s,\[\]{{}}]+\s+(?:{mark}\s+)*["']?({name})(?![\w-])""",
            rf"""\{{\s*["']?({name})["']?\s*[,}}]""")
    return [found[1] for way in ways for found in re.finditer(way, head, re.I | re.M)]


def one_line(error: Exception) -> str:
    return " ".join(str(error).split())[:120] or type(error).__name__


def yaml_keys(head: str) -> tuple[list[str], str]:
    """Every key of every mapping that YAML's own reader finds in this head, at any depth, and why it could not read the
    head (empty: it could, or the package is not installed). Nothing is built from the head."""
    if yaml is None:
        return [], ""
    keys, seen = [], set()
    try:
        left = list(yaml.compose_all(head, Loader=yaml.SafeLoader))
        while left:  # an alias is the same node again, also inside itself
            node = left.pop()
            if id(node) in seen:
                continue
            seen.add(id(node))
            if isinstance(node, yaml.SequenceNode):
                left += node.value
            elif isinstance(node, yaml.MappingNode):
                for key, value in node.value:
                    left += [key, value]
                    if isinstance(key, yaml.ScalarNode):
                        binary = key.tag.endswith(":binary")
                        keys.append(base64.b64decode(key.value).decode(errors="replace") if binary else key.value)
    except Exception as error:  # whatever it is: one line of fault, no traceback
        return keys, one_line(error)
    return keys, ""


def role_yaml(text: str) -> tuple[dict | None, str]:
    """The top keys and values of a role file's closed head as YAML's own reader takes them, and why it could not read
    them. None: nothing to compare, for it could not, there is no such head or the package is not installed."""
    front, closed = front_of(text)
    if yaml is None or not closed:
        return None, ""
    try:
        said = yaml.safe_load(front)
    except Exception as error:  # as in yaml_keys()
        return None, one_line(error)
    return said if isinstance(said, dict) else {}, ""


def other_ways(text: str, *names: str) -> list[str]:
    """A fault's words for each of these keys that a role file's head writes also other than as a line that starts
    `name:` (quoted, with escapes, folded, tagged, indented, between braces). YAML's reader can take such a key for the
    same one, so it can take the place of the line that header() read."""
    front, closed = front_of(text)
    plain = undone(front) if closed else ""
    return [f"its header writes {name} another way than on a line that starts `{name}:`, which can take that line's place"
            for name in names if len(written(plain, name)) > len(re.findall(rf"^{name}:", front, re.M))]


def session_tools(root: Path) -> tuple[str, list[str]]:
    """No role may start cloud sessions or scheduled tasks."""
    files = sorted((root / ".claude/agents").rglob("*.md"))
    faults = [] if files else [".claude/agents: no role file found"]
    for path in files:
        name = path.relative_to(root).as_posix()
        if not path.is_file():  # a link that leads nowhere, or to a folder
            faults.append(f"{name} cannot be read: it is no file")
            continue
        text = path.read_text()
        fields, (said, why) = header(text), role_yaml(text)
        withheld = [[entry.strip() for entry in fields.get("disallowedTools", "").split(",")]]
        tools = [fields.get("tools", "")]
        if said is not None:  # what YAML's reader gives has to pass as well
            value = said.get("disallowedTools")
            withheld.append(value if isinstance(value, list) else [entry.strip() for entry in str(value).split(",")])
            tools.append(str(said.get("tools", "")))
        if lacks := [tool for tool in WITHHELD if any(tool not in entries for entries in withheld)]:
            faults.append(f"{name}: disallowedTools lacks " + ", ".join(lacks))
        # a `tools` line, in any of YAML's ways of writing a list, must not ask for them
        asked = ([tool for tool in re.split(r"[\s,\[\]\"']+", value) if tool in WITHHELD or tool.startswith(SERVER + "__")]
                 for value in tools)
        if named := next(filter(None, asked), []):
            faults.append(f"{name}: tools names " + ", ".join(named))
        faults += [f"{name}: {words}" for words in other_ways(text, "disallowedTools", "tools")]
        if why:
            faults.append(f"{name}: its header cannot be read as YAML, so its tools are not known: {why}")
    checked = f"{len(files)} role files ({', '.join(f.stem for f in files)}) for the session tools: {', '.join(WITHHELD)}"
    return checked, faults


def tool_lists(root: Path) -> tuple[str, list[str]]:
    """A seat that does not build holds what its role file's `tools` line names, so the file has one."""
    files = [path for path in sorted((root / ".claude/agents").rglob("*.md"))
             if path.relative_to(root).as_posix() not in BUILDERS]
    faults = []
    for path in files:
        name = path.relative_to(root).as_posix()
        if not path.is_file():
            faults.append(f"{name} cannot be read: it is no file")
            continue
        text = path.read_text()
        said = role_yaml(text)[0]  # a head YAML cannot read is the fault of `session_tools`
        values = [re.sub(r"#.*", "", header(text).get("tools", ""))]
        if said is not None:  # what YAML's reader gives has to pass as well
            values.append(str(said.get("tools") or ""))
        lists = [[entry for entry in re.split(r"[\s,\[\]\"']+", value) if entry not in ("", "-")] for value in values]
        if not all(lists):
            faults.append(f"{name}: it has no `tools` line that names what the seat holds, so the seat is given every tool "
                          f"that its disallowedTools does not name")
        elif wide := [entry for entries in lists for entry in entries if "*" in entry]:
            faults.append(f"{name}: tools holds {wide[0]}, which is no name of a tool: the line names each one")
    return f"{len(files)} role files of seats that do not build for a `tools` line", faults


# How each launcher writes its own model and effort. Per launcher and setting: the pattern whose one group is the
# value (every match must be that value), then patterns with how often each must be found, so that a second way of
# setting it in the same file is a fault. Shell files are read without their comment lines.
# A Python launcher's flags are counted wherever they stand, comments and texts too: playthrough.py's usage line is one of
# each, and its quoted flags are counted again, so that the line cannot go and make room for a quoted flag. An unquoted
# `--model x` or `--effort x` inside a command written as one string can take the line's place and is not seen.
OTHER_WAYS = {  # ways a Python launcher could set them that are not the one way it does: none may be found
    "model": {r"\bargs\.model\s*=(?!=)": 0, r"set_defaults\(": 0, r"ANTHROPIC_MODEL": 0, r"""["']-m["']""": 0, r"setattr\(\s*args": 0, r"--model=": 0, r"--fallback-model": 0},
    "effort": {r"\bargs\.effort\s*=(?!=)": 0, r"--effort=": 0},
}
WRITTEN = {
    "agents/players/batch.sh": {
        "model": (r"\$\{MODEL:-([\w.-]+)\}", {r"--model\b": 1, r'--model "?\$\{MODEL:-[\w.-]+\}': 1, r"(?<![\w-])-m\b": 0, r"--fallback-model": 0}),
        "effort": (r"\$\{EFFORT:-(\w+)\}", {r"--effort\b": 1, r'--effort "?\$\{EFFORT:-\w+\}': 1})},
    "agents/players/playthrough.py": {
        "model": (r'add_argument\("--model", default="([\w.-]+)"', {r'add_argument\(\s*"--model"': 1, r'"--model",\s*["\']': 0,
                                                               r"--model(?![\w-])": 3, r"""["']--model["']""": 2, **OTHER_WAYS["model"]}),
        "effort": (r'add_argument\("--effort", default="(\w+)"', {r'add_argument\(\s*"--effort"': 1, r'CLAUDE_CODE_EFFORT_LEVEL"\s*:\s*["\']': 0,
                                                                 r"CLAUDE_CODE_EFFORT_LEVEL": 1,  # named once: where the session's environment gets args.effort
                                                                 r"--effort(?![\w-])": 2, r"""["']--effort["']""": 1,
                                                                 **OTHER_WAYS["effort"]})},
    "agents/players/interview.py": {
        "model": (r'"--model", "([\w.-]+)"', {r"--model": 1, **OTHER_WAYS["model"]}),
        "effort": (r'"CLAUDE_CODE_EFFORT_LEVEL": "(\w+)"', {r"CLAUDE_CODE_EFFORT_LEVEL": 1, r"--effort(?![\w-])": 0, **OTHER_WAYS["effort"]})},
}
# A shell line that sets one of the two itself: MODEL=x (also after export, in quotes), ${MODEL:=x}, read MODEL, or
# the client's own variables for them.
ASSIGNED = (r"(?:^|[\s;&|(\"'])(?:export\s+|declare\s+(?:-\w+\s+)*|local\s+|readonly\s+)?(?:MODEL|EFFORT)\+?=(?!\*)|\$\{(?:MODEL|EFFORT):?=|"
            r"\b(?:read|printf\s+-v|getopts\s+\S+)\s+(?:-\w+\s+)*(?:MODEL|EFFORT)\b|\bANTHROPIC_MODEL\b|\bCLAUDE_CODE_EFFORT_LEVEL=")
# The proposed table and its draft roles are in force now and gone: nothing may name them or bring them back.
RETIRED = {"models.proposed": "agents/config/models.proposed.yaml", "proposed-roles": "agents/config/proposed-roles"}
# Where their names are looked for: every script and document here. Results, tickets and saved games are dated records
# and keep what they said. A name put together from parts at run time is not found by reading files.
SCANNED = ("agents", "tests", "docs", "app/dev_scripts", ".githooks", ".github", ".claude", "showcase")
ALSO = ("Makefile", "app/Makefile", "app/*.mk", "app/*.md", "*.md", "*.sh", "*.py", "*.json", "*.toml", "*.yaml", "*.yml")  # by pattern
NOT_SCANNED = ("agents/runs/", "agents/saved_runs/", "agents/results/", "agents/tickets/",
               "agents/orchestrator/check_config.py", "agents/orchestrator/tests/")


# Where else a model or an effort could be set: see the head of this file.
SETTINGS_FILES = (SETTINGS, ".claude/settings.local.json")
VARIABLES = r"\b(?:ANTHROPIC_(?:\w+_)?MODEL|CLAUDE_CODE_SUBAGENT_MODEL|CLAUDE_CODE_EFFORT_LEVEL|MAX_THINKING_TOKENS)\b"
COMPARED = ("ANTHROPIC_MODEL", "CLAUDE_CODE_EFFORT_LEVEL")  # in a launcher, its entry in WRITTEN counts these two
FLAGS = r"(?<![\w-])--(?:fallback-)?(?:model|effort)(?![\w-])"
PROGRAM = r"(?<![\w.-])claude(?![\w./-])"  # the word, not .claude/, claude.ai or a branch claude/...
SHORT = (r"""(?<![\w-])-m(?:["']?[\s,\\]*["']?(?:opus|sonnet|haiku|fable|best|claude-[\w.-]+|\$\{?\w*(?i:model))"""
         r"""|["'],\s*[\w.]*(?i:model))""")  # claude's -m: only before what reads as a model
SCRIPTS = (".sh", ".bash", ".zsh", ".py", ".js", ".mjs", ".cjs", ".ts", ".mk")
NOT_READ = ("app/", "tests/", "agents/orchestrator/tests/", "agents/orchestrator/check_config.py")  # but app/dev_scripts/ is read
HEADS = r"(?i)(?:^|/)\.claude/(?:commands|skills)/"  # command and skill files, also of a .claude/ folder further down
HEAD_KEY = r"""(?im)(?:^|[{,])[ \t]*["']?(model|effort)["']?[ \t]*:"""  # at the start of a line or inside braces


def listed(root: Path, *options: str) -> list[str]:
    """What `git ls-files` says about root."""
    # a hook's environment can point git at another checkout than the one asked about
    env = {key: value for key, value in os.environ.items() if key not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR")}
    done = subprocess.run(["git", "-C", str(root), "ls-files", "-z", *options], capture_output=True, env=env, check=True)
    return os.fsdecode(done.stdout).split("\0")[:-1]


def tracked(root: Path) -> list[str]:
    """The files git tracks under root. A folder that is no checkout (a made-up one) is walked."""
    if not (root / ".git").exists():
        return sorted(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file())
    return listed(root)


def links(root: Path) -> list[str]:
    """The links git tracks under root (their mode is 120000, also where the disk has a plain file in their place). A
    folder that is no checkout is walked."""
    if not (root / ".git").exists():
        return sorted(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_symlink())
    return sorted({entry.partition("\t")[2] for entry in listed(root, "-s") if entry.startswith("120000 ")})


def settings_faults(root: Path) -> list[str]:
    faults = []
    for name in SETTINGS_FILES:
        if not (root / name).exists():
            continue
        try:
            left = [((), json.loads((root / name).read_text(), object_pairs_hook=once))]
        except (OSError, ValueError, RecursionError) as error:
            if name != SETTINGS:  # the rule `unasked` says this about SETTINGS
                faults.append(f"{name} cannot be read: {error}")
            continue
        while left:  # not by recursion: a deep file must not end in a traceback
            at, value = left.pop(0)
            if at and re.search(r"(?i)model|effort|thinking", at[-1]):
                faults.append(f"{name}: it sets {json.dumps('.'.join(at))[1:-1]} to {json.dumps(value)[:80]}")
            elif isinstance(value, (dict, list)):
                left += [((*at, str(key)), inner) for key, inner in (value.items() if isinstance(value, dict) else enumerate(value))]
            elif isinstance(value, str) and at[:1] != ("permissions",):  # a hook's command; a permission rule sets nothing
                short = f"|{SHORT}" if re.search(PROGRAM, value) else ""
                if found := re.search(f"{FLAGS}|{VARIABLES}{short}", value):
                    faults.append(f"{name}: {json.dumps('.'.join(at))[1:-1]} holds {' '.join(found[0].split())}: {json.dumps(value)[:80]}")
    return faults


def command_heads(root: Path, files: list[str]) -> tuple[list[tuple[str, str, bool]], list[str]]:
    """(name, head, whether the head has its closing line) of each command's and skill's file, and a fault for each that
    cannot be read."""
    heads, faults = [], []
    here = {path.relative_to(root).as_posix() for folder in ("commands", "skills") for path in (root / ".claude" / folder).rglob("*")}
    for name in sorted(here | {name for name in files if re.search(HEADS, name)}):
        if not (root / name).is_file():
            continue
        try:
            heads.append((name, *front_of((root / name).read_text(encoding="utf-8-sig", errors="replace"))))
        except OSError as error:
            faults.append(f"{name} cannot be read: {error}")
    return heads, faults


def head_faults(root: Path, files: list[str]) -> list[str]:
    """A model or an effort in the head of a command's or a skill's file."""
    heads, faults = command_heads(root, files)
    for name, head, closed in heads:
        plain = undone(head)
        keys = re.findall(HEAD_KEY, head) + re.findall(HEAD_KEY, plain) + written(plain, "model|effort")
        keys += [key for key in (yaml_keys(head)[0] if closed else []) if key.lower() in ("model", "effort")]
        if keys := {key.lower() for key in keys}:
            faults.append(f"{name}: its head names {' and '.join(sorted(keys))}: a model or an effort that is not compared "
                          f"with models.yaml")
    return faults


def set_elsewhere(root: Path) -> tuple[int, list[str]]:
    """A model or an effort in a settings file, in the head of a command or skill file, or in a script that is not
    compared. Also: how many scripts were read."""
    faults, read = settings_faults(root), 0
    try:
        files = tracked(root)
    except (OSError, subprocess.CalledProcessError) as error:
        return read, faults + head_faults(root, []) + [f"the tracked files cannot be listed, so no script was read: {error}"]
    faults += head_faults(root, files)
    for name in files:
        path = root / name
        if name.startswith(NOT_READ) and not name.startswith("app/dev_scripts/") or not path.is_file():
            continue
        try:
            with path.open("rb") as file:
                start = file.read(2)
                if not (name.endswith(SCRIPTS) or Path(name).name == "Makefile" or start == b"#!"
                        or name.startswith(".github/") and name.endswith((".yml", ".yaml"))):
                    continue
                text = (start + file.read()).decode(errors="replace")
        except OSError as error:
            faults.append(f"{name} cannot be read: {error}")
            continue
        read += 1
        comment = ("//", "/*", "* ") if name.endswith((".js", ".mjs", ".cjs", ".ts")) else "#"
        code = "\n".join(line for line in text.split("\n") if not line.lstrip().startswith(comment))
        found = set(re.findall(VARIABLES, code)) - set(COMPARED if name in WRITTEN else ())
        if name not in WRITTEN and re.search(PROGRAM, code):
            found |= set(re.findall(FLAGS, code)) | ({"-m"} if re.search(SHORT, code) else set())  # a match can span lines
        if found:
            faults.append(f"{name}: it holds {', '.join(sorted(found))}: a model or an effort for `claude` that is not "
                          f"compared with models.yaml")
    return read, faults


def code_of(file: str, text: str) -> str:
    return "\n".join(line for line in text.split("\n") if not line.lstrip().startswith("#")) if file.endswith(".sh") else text


def readable(table: dict, roles: dict, bare: dict, launchers: dict) -> bool:
    """A seat is [model, effort]; the other three sections are mappings of mappings, a role file's with its seats."""
    pairs = all(isinstance(s, list) and len(s) == 2 and all(isinstance(v, str) for v in s) for s in table.values())
    maps = all(isinstance(entry, dict) for entry in [*roles.values(), *bare.values(), *launchers.values()])
    return pairs and maps and all(isinstance(entry.get("seats"), list) and all(isinstance(s, str) for s in entry["seats"])
                                  for entry in roles.values())


def guide_faults(guide: str, table: dict, roles: dict) -> list[str]:
    """The two tables of agents/teams/README.md against the settings: roles under "Who does what", seats under "The seats"."""
    faults, where = [], "agents/teams/README.md"
    stems = {Path(file).stem: entry for file, entry in roles.items()}
    rows = {name: re.findall(rf"`{re.escape(name)}`: (\w+), (\w+) effort", guide) for name in stems}
    for name in sorted(set(re.findall(r"`([\w-]+)`: \w+, \w+ effort", guide)) - set(stems)):
        faults.append(f"{where}: it gives a model and an effort for {name}, which is not a role file in models.yaml")
    wanted = {name: (str(entry.get("model")).capitalize(), str(entry.get("effort"))) for name, entry in stems.items()}
    player = "player-experience.player"
    if player in table:
        rows["player"] = re.findall(r"^\| Player \| (\w+), (\w+) effort", guide, re.M)
        wanted["player"] = (table[player][0].capitalize(), table[player][1])
    for name, found in rows.items():  # a second line about a role, worded another way, would say something this cannot read
        about = len(re.findall(r"^\| Player \|", guide, re.M) if name == "player" else re.findall(rf"`{re.escape(name)}`:", guide))
        if about > len(found):
            faults.append(f"{where}: {about - len(found)} of its lines about the role {name} do not give its model and effort as `Model, effort effort`")
        if not found or set(found) != {wanted[name]}:
            said = " and ".join(sorted({", ".join(row) for row in found})) or "nothing"
            faults.append(f"{where}: for the role {name} it says {said}, and models.yaml says {', '.join(wanted[name])}")
    file_of = {seat: Path(file).stem for file, entry in roles.items() for seat in entry["seats"]}
    section = re.search(r"^### The seats\n(.*?)(?=^#|\Z)", guide, re.M | re.S)
    listed = Counter()
    for line in (section[1] if section else "").split("\n"):
        if not line.startswith("|") or line == "| Seats | Runs with | Role file |" or re.fullmatch(r"[|:\s-]+", line):
            continue
        row = re.fullmatch(r"\| ([\w., -]+?) \| (\w+), (\w+) effort \| (none|`[\w-]+`) \|", line)
        if not row:
            faults.append(f"{where}: a line of the table under The seats cannot be read: {line[:80]}")
            continue
        for seat in row[1].split(", "):
            listed[seat] += 1
            if seat not in table:
                faults.append(f"{where}: under The seats it names {seat}, which is not a seat in models.yaml")
                continue
            said = (row[2], row[3], row[4].strip("`"))
            right = (table[seat][0].capitalize(), table[seat][1], file_of.get(seat, "none"))
            if said != right:
                faults.append(f"{where}: under The seats, {seat} is {', '.join(said)}, and models.yaml says {', '.join(right)} (model, effort, role file)")
    for seat in table:
        if listed[seat] != 1:
            faults.append(f"{where}: under The seats, the seat {seat} is listed {listed[seat]} times, not once")
    return faults


def seats(root: Path) -> tuple[str, list[str]]:
    """Role files, launchers and the guide's tables say what agents/config/models.yaml says, and say it once."""
    checked = "agents/config/models.yaml against the role files, the launchers and agents/teams/README.md"
    try:
        settings = conf.load(root / "agents/config/models.yaml")
        table, roles, bare, launchers = (settings[key] for key in ("seats", "role_files", "no_role_file", "launchers"))
        assert settings.get("in_force") is True, "agents/config/models.yaml: in_force is not true"
        assert readable(table, roles, bare, launchers), "a seat is not [model, effort], or a role file or a launcher is not a mapping"
    except (OSError, KeyError, TypeError, AttributeError, AssertionError, conf.ConfError) as error:
        return checked, [f"agents/config/models.yaml cannot be used: {error}"]
    faults = []
    served = Counter(seat for entry in roles.values() for seat in entry["seats"])
    for seat in table:  # every seat is started one way: from one role file, or it is listed as having none
        if served[seat] + (seat in bare) != 1:
            ways = [file for file, entry in roles.items() if seat in entry["seats"]] + (["no_role_file"] if seat in bare else [])
            faults.append(f"models.yaml: the seat {seat} has no role file and is not listed under no_role_file" if not ways else
                          f"models.yaml: the seat {seat} is served {len(ways)} times, not once: {', '.join(ways)}")
    for seat in sorted((set(served) | set(bare)) - set(table)):
        faults.append(f"models.yaml: {seat} is given a role file or listed without one, and is not a seat")
    for file, entry in roles.items():
        if not (root / file).is_file() or not file.startswith(".claude/agents/"):
            faults.append(f"models.yaml: it names a role file that is not there: {file}")
        have = [tuple(table[seat]) for seat in entry["seats"] if seat in table]
        most = Counter(have).most_common(1)  # a tie goes to the seat listed first
        if not most:
            faults.append(f"models.yaml: the role file {file} serves no seat")
        elif (entry.get("model"), entry.get("effort")) != most[0][0]:
            faults.append(f"models.yaml: the role file {file} says {entry.get('model')}, {entry.get('effort')}, and most of its seats "
                          f"have {', '.join(most[0][0])}")
    for path in sorted((root / ".claude/agents").rglob("*.md")):
        name = path.relative_to(root).as_posix()
        if not path.is_file():
            faults.append(f"{name} cannot be read: it is no file")
            continue
        text = path.read_text()
        fields = {k: v.strip() for k, v in header(text).items()}
        if name not in roles:
            faults.append(f"{name}: no seat in models.yaml names this role file")
            continue
        head = text.split("---\n")[1] if text.count("---\n") >= 2 else ""
        said, why = role_yaml(text)
        for field, key in (("name", None), ("model", "model"), ("effort", "effort"), ("maxTurns", "max_turns")):
            wanted = path.stem if key is None else roles[name].get(key)
            if fields.get(field) != str(wanted):
                faults.append(f"{name}: {field} is {fields.get(field)!r}, and models.yaml says {wanted!r} for this role file")
            elif said is not None and str(said.get(field)) != str(wanted):
                faults.append(f"{name}: {field} is {said.get(field)!r} to YAML's reader, and models.yaml says {wanted!r} for "
                              f"this role file")
            if len(re.findall(rf"^{field}\s*:", head, re.M)) != 1:
                faults.append(f"{name}: its header says {field} {len(re.findall(rf'^{field}[ ]*:', head, re.M))} times, not once")
        faults += [f"{name}: {words}" for words in other_ways(text, "name", "model", "effort", "maxTurns")]
        if why:
            faults.append(f"{name}: its header cannot be read as YAML, so its settings are not known: {why}")
    for name, entry in bare.items():
        if "launcher" in entry and name in table:  # a seat that a script starts runs with what that script writes
            said = launchers.get(entry["launcher"])
            if not said or said.get("seat") != name:
                faults.append(f"models.yaml: the seat {name} names the launcher {entry['launcher']}, which is not listed for it")
            elif [said.get("model"), said.get("effort")] != table[name]:
                faults.append(f"models.yaml: the seat {name} says {', '.join(table[name])}, and its launcher "
                              f"{entry['launcher']} is listed with {said.get('model')}, {said.get('effort')}")
    for file, said in launchers.items():
        if said.get("seat") not in table:
            faults.append(f"models.yaml: the launcher {file} is for the seat {said.get('seat')!r}, which is not a seat")
        if file not in WRITTEN or not (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} is not a file this check can read")
            continue
        code = code_of(file, (root / file).read_text())
        for what, (value, counts) in WRITTEN[file].items():
            found = re.findall(value, code)
            if not found or set(found) != {str(said.get(what))}:
                faults.append(f"{file}: its own {what} is {' and '.join(sorted(set(found))) or 'not found'!r}, and models.yaml says {said.get(what)!r}")
            for pattern, times in counts.items():
                if len(re.findall(pattern, code)) != times:
                    faults.append(f"{file}: its {what} is set in a way this check does not know "
                                  f"({len(re.findall(pattern, code))} of /{pattern}/, where {times} is right)")
    for file in sorted(set(WRITTEN) - set(launchers)):
        if (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} carries a model of its own and is not listed")
    for path in sorted((root / "agents/players").glob("*.sh")) if (root / "agents/players").is_dir() else []:
        name = path.relative_to(root).as_posix()
        for line in code_of(name, path.read_text()).split("\n"):
            if re.search(ASSIGNED, line):
                faults.append(f"{name}: a line sets MODEL or EFFORT itself: {line.strip()[:80]}")
    guide = (root / "agents/teams/README.md").read_text() if (root / "agents/teams/README.md").is_file() else ""
    faults += guide_faults(guide, table, roles)
    for word, gone in RETIRED.items():
        if (root / gone).exists():
            faults.append(f"{gone}: it is back; the seats in force are in agents/config/models.yaml")
    files = [path for folder in SCANNED for path in (sorted((root / folder).rglob("*")) if (root / folder).is_dir() else [])]
    files += [path for pattern in ALSO for path in sorted(root.glob(pattern))]
    for path in files:
        name = path.relative_to(root).as_posix()
        if path.is_file() and not name.startswith(NOT_SCANNED) and "__pycache__" not in name and path.stat().st_size < 400_000:
            try:
                text = path.read_text()
            except (UnicodeDecodeError, OSError):
                continue
            faults += [f"{name}: it names {word}, which is gone: the seats in force are in agents/config/models.yaml"
                       for word in RETIRED if word in text]
    read, elsewhere = set_elsewhere(root)
    # the push gate reads the end of this line (agents/config/test-routing.yaml): what is new stands before it
    checked = f"the settings files and {read} scripts for a model or an effort set elsewhere, and {checked}"
    return checked, faults + elsewhere


def once(pairs: list) -> dict:
    """A key written twice would leave only its last value to be read here."""
    if twice := [key for key, times in Counter(key for key, _ in pairs).items() if times > 1]:
        raise ValueError(f"the key {twice[0]} is written twice")
    return dict(pairs)


def carried(root: Path) -> list[str]:
    """Beside SETTINGS: a second settings file that git tracks, a link in or in place of a .claude/ folder, a role file
    with a permission mode or hooks of its own, and a command's or a skill's file that allows tools."""
    faults = []
    try:
        files, linked = tracked(root), links(root)
    except (OSError, subprocess.CalledProcessError) as error:
        files, linked = [], []
        faults = [f"the tracked files cannot be listed, so no second settings file was looked for: {error}"]
    faults += [f"{name}: git tracks it, a second settings file; only {SETTINGS} may be committed"
               for name in files if name != SETTINGS and re.search(SECOND, name)]
    faults += [f"{name}: it is a link: what is behind it is another path, and nothing of a .claude/ folder may be one"
               for name in linked if re.search(IN_CLAUDE, name)]
    roles = {path.relative_to(root).as_posix() for path in (root / ".claude/agents").rglob("*.md")}
    for name in sorted(roles | {name for name in files if re.search(ROLE_FILE, name)}):
        if not (root / name).is_file():
            continue
        text = (root / name).read_text(errors="replace")
        lines = text.split("\n")
        head = "\n".join(lines[1:lines.index("---", 1)]) if header(text) else text  # no header to tell apart: all of it
        plain, (front, closed) = undone(head), front_of(text)
        keys, why = yaml_keys(front) if closed else ([], "")
        if key := next(filter(None, (re.search(MODE, said) for said in (head, plain, *keys))), None):
            faults.append(f"{name}: its header names {key[0]}: a role file may not set a permission mode, whatever the value")
        if written(plain, "hooks") or "hooks" in (said.lower() for said in keys):
            faults.append(f"{name}: its header names hooks: a role file may not set them, for they run commands without a "
                          f"question")
        if re.search(BINARY, head):
            faults.append(f"{name}: its header holds a !!binary text, which can spell any key")
        if why:
            faults.append(f"{name}: its header cannot be read as YAML, so its keys are not known: {why}")
    heads, unread = command_heads(root, files)
    faults += unread
    for name, head, closed in heads:
        keys, why = yaml_keys(head) if closed else ([], "")
        if key := next(filter(None, (re.search(ALLOWED, said) for said in (head, undone(head), *keys))), None):
            faults.append(f"{name}: its head names {key[0]}: a command or a skill file may not allow tools to run without "
                          f"a question")
        if re.search(BINARY, head):
            faults.append(f"{name}: its head holds a !!binary text, which can spell any key")
        if why:
            faults.append(f"{name}: its head cannot be read as YAML, so its keys are not known: {why}")
    return faults


def unasked(root: Path) -> tuple[str, list[str]]:
    """The repository lets nothing run without a question: an empty permissions.allow and nothing else in the project's
    settings, and nothing that carried() finds."""
    reader = "YAML's reader and its own" if yaml else "its own reader alone, PyYAML not being installed"
    checked = (f"the .claude/ folders for a link, the heads of the role files for a permission mode and hooks and those "
               f"of the command and skill files for allowed tools (by {reader}), the tracked files for a second settings "
               f"file, and {SETTINGS} for an empty permissions.allow and nothing else")
    faults = carried(root)
    try:
        settings = json.loads((root / SETTINGS).read_text(), object_pairs_hook=once)
    except (OSError, ValueError, RecursionError) as error:
        return checked, faults + [f"{SETTINGS} cannot be read: {error}"]
    permissions = settings.get("permissions") if isinstance(settings, dict) else None
    allow = permissions.get("allow") if isinstance(permissions, dict) else None
    if not isinstance(allow, list):
        return checked, faults + [f"{SETTINGS}: it has no list permissions.allow; it says {json.dumps(settings)[:200]}"]
    faults += [f"{SETTINGS}: the key {key} may not be there" for key in settings if key != "permissions"]
    faults += [f"{SETTINGS}: the key permissions.{key} may not be there" for key in permissions if key != "allow"]
    faults += [f"{SETTINGS}: permissions.allow holds {json.dumps(entry)}, and it must be empty" for entry in allow]
    return checked, faults


def module_names(root: Path) -> tuple[str, list[str]]:
    """No tracked Python file outside app/, or beside a script the build runs, is named like a module of the standard
    library: see the head of this file."""
    standard = {name.lower(): name for name in sys.stdlib_module_names}
    checked = (f"the tracked Python files outside app/ and beside the build's scripts in {len(BUILD_FOLDERS)} folders of "
               f"app/ ({', '.join(BUILD_FOLDERS)}) for a name of a module of Python "
               f"{sys.version_info.major}.{sys.version_info.minor}'s standard library")
    try:
        files = tracked(root)
    except (OSError, subprocess.CalledProcessError) as error:
        return checked, [f"the tracked files cannot be listed, so no file's name was looked at: {error}"]
    faults = []
    for name in files:
        path = Path(name)
        if path.suffix.lower() == ".py" and path.stem.lower() == "__init__":
            path = path.parent  # what an import names is the package's folder
            module = path.name
        elif path.suffix.lower() == ".py":
            module = path.stem
        elif (root / name / "__init__.py").is_file():  # git lists a link to a package's folder by the link's own name
            module = path.name
        else:
            continue
        beside = BUILD_FOLDERS.get(path.parent.as_posix())  # the folder a script would find the module in
        if name.startswith("app/") and not beside:
            continue
        if found := standard.get(module.lower()):
            faults.append(f"{name}: a script run from beside it can take it for {found}, a module of Python's standard "
                          f"library; it needs another name" + (f" (the build runs {beside} there)" if beside else ""))
    return checked, faults


def body_of(text: str) -> str:
    """What stands below a role file's closed head; nothing where there is no such head."""
    if not front_of(text)[1]:
        return ""
    return re.split(r"(?m)^---[^\S\n]*$", text.removeprefix("\ufeff"), maxsplit=2)[2]


def paragraphs(text: str) -> list[str]:
    """The paragraphs of a Markdown text, each with its words one space apart. A comment and a fenced block of code
    become one sign each, so that a paragraph inside one, or with one inside it, is another; an indented block of code is
    left out."""
    for hidden in (r"(?s)<!--.*?(?:-->|\Z)", r"(?ms)^ {0,3}(`{3,}|~{3,}).*?(?:^ {0,3}\1[`~ \t]*$|\Z)"):
        text = re.sub(hidden, "\0", text)
    return [" ".join(part.split()) for part in re.split(r"\n\s*\n", text) if not re.match(r"\n*(?: {4}|\t)", part)]


def folder_commands(root: Path) -> tuple[str, list[str]]:
    """Every role file, below its head, and agents/teams/README.md hold FOLDER_RULE as a paragraph of its own."""
    files = sorted((root / ".claude/agents").rglob("*.md"))
    guide = root / "agents/teams/README.md"
    faults = []
    for path in [*files, guide]:
        name = path.relative_to(root).as_posix()
        if not path.is_file():
            faults.append(f"{name} cannot be read: it is no file")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if FOLDER_RULE not in paragraphs(text if path == guide else body_of(text)):
            faults.append(f"{name}: it lacks the paragraph on commands that work through a folder, word for word and on "
                          f"its own (FOLDER_RULE in agents/orchestrator/check_config.py)")
    return f"{len(files)} role files and agents/teams/README.md for the paragraph on commands that work through a folder", faults


# each takes the root and returns what it checked and the faults it found
RULES = [session_tools, tool_lists, seats, unasked, module_names, folder_commands]

if __name__ == "__main__":
    words = sys.argv[1:]
    only = words[words.index("--only") + 1] if "--only" in words else None
    words = [word for word in words if word not in ("--only", only)]
    if only and only not in [rule.__name__ for rule in RULES]:
        sys.exit(f"no rule {only}; there is: {' '.join(rule.__name__ for rule in RULES)}")
    root = Path(words[0]) if words else ROOT
    bad = 0
    for rule in [rule for rule in RULES if only in (None, rule.__name__)]:
        checked, faults = rule(root)
        for fault in faults:
            print(fault)
        print(f"checked {checked}: {len(faults)} faults")
        bad += len(faults)
    sys.exit(1 if bad else 0)
