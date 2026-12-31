"""The workflow on GitHub runs the checks of the routing table, each with the table's command:
python3 -m unittest agents/orchestrator/tests/test_ci.py

.github/workflows/ci.yml is read as text, by a reader for the shapes it uses: conf.py cannot read a workflow, and
PyYAML is not installed everywhere. What the reader cannot read is a fault that names its job, never a skip. Where
PyYAML is installed, one test more holds the reader against it.

The reader takes for a space and for a comment only what YAML does, so that it judges a line the same with and without
PyYAML. A line that starts with any other space is refused, and so is a line it cannot place: one that stands deeper
than a `|` block's key after a comment at that indent or less has ended the block. So are U+FFFE and U+FFFF anywhere,
and a line of spaces above a `|` block's first line of text that is longer than that line's indent, none of which
PyYAML takes. After a block's last line of text, a line of spaces longer than the indent is part of the script, as YAML
has it.

A line of a step that names a check's script, or runs make, must be the table's command and nothing else but what
GitHub needs: `xvfb-run [-a]` before it; `-O` and `-j$(nproc)` after make's; `${{ matrix.X }}` after a check with
`parts`; `| tee FILE` under `set -o pipefail`. A check has its step only where nothing else in the step, its `if` or
its job's `if` can leave it out or lose its exit code, and in one job only.

What could change a run from outside those lines is held too: a key at the top that is not read; the top `env`, which
is exactly ENV (an `env` of a job or a step is not read, so it is refused); a checkout's `with`, which may only ask
for the depth of the history, all of it where a check of HISTORY runs; and the job `all`, which always runs, needs
every other job and fails unless each one's result is success; GITHUB_ENV and GITHUB_PATH, which change the steps
after, are named by no step but PATH_LINE. A check that needs the build stands, after it, in the job that builds the
ROM, or in a job that needs that one and has unpacked its pack.

Beyond the checks, the workflow is held to what EXPECTED writes out. faults() names why an edit is refused: the
triggers (ON) and what a run may do (PERMISSIONS), a secret, the actions (ACTIONS), a job's runner, needs, `if` and
time limit, the values of `env`, and every step: a check of the table run as the table does, or a step of EXPECTED
with its `run`, `uses` and `with` word for word. .github/ holds the workflow and nothing else. Last, one test
compares the whole workflow with EXPECTED, so that any other edit fails too until this file changes with it.
"""
import importlib.util
import re
import shlex
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402

try:
    import yaml
except ImportError:  # not installed everywhere: the workflow is read without it
    yaml = None

WORKFLOW = REPO / ".github/workflows/ci.yml"
TABLE = REPO / "agents/config/test-routing.yaml"
GITHUB = REPO / ".github"
JOBS = ["scripts", "build", "unit", "play", "story", "all"]
# When the workflow runs and what a run may do. Held apart from EXPECTED: each is a decision of its own.
TOP_BLOCKS = {
    "on": (["  push:", "    branches: [master]", "  workflow_dispatch:"],
           "it starts on a push to master and by hand, and on nothing else"),
    "permissions": (["  contents: read"], "a run may read the repository and nothing more"),
    "concurrency": (["  group: ci-${{ github.ref }}", "  cancel-in-progress: true"],
                    "a newer push replaces the run of the one before, of the same branch only"),
}
# The actions the workflow uses, at their versions, each with what its steps are held to.
ACTIONS = {
    "actions/checkout@v4": "it checks out the commit that started the run",
    "actions/cache/save@v4": "only built.tar.gz goes in, under a key with this run's commit in it: a fixed key keeps an old ROM",
    "actions/cache/restore@v4": "only built.tar.gz comes out, under a key with this run's commit in it: not an old ROM",
    "actions/upload-artifact@v4": "only the story check's sheets leave a run: no ROM leaves the machine that built it",
}
SECRET = re.compile(r"\bsecrets\b\s*[.\[)}]|\bgithub_token\b|\bgithub\s*\.\s*token\b", re.IGNORECASE)
# The checks that pass, but check less, without the compiler.
NEEDS_COMPILER = {"orchestrator-tests": "the Makefile test of test_locks.py is skipped without it, and the check passes"}
MATRIX = re.compile(r"(\n      matrix:\n        type: )\[[^\[\]]*\]")
TOP_KEYS = {"name", "on", "permissions", "concurrency", "env", "jobs"}
# The variables every step of every job sees. make takes each variable of its environment as one of its own, so one
# more (MAKEFLAGS, TESTS) can change what a check does: a new one is named here, with why it cannot.
ENV = {
    "COMPILER": "package names, which only the workflow's own apt-get lines read; neither a Makefile nor a script does",
    "EMULATOR": "package names, which only the workflow's own apt-get lines read; neither a Makefile nor a script does",
    "BUILT": "the built ROM's cache entry, named by commit and run: without them a later run would play an old ROM",
}
HISTORY = ["evidence"]  # the checks that compare with an old commit, so their checkout takes the whole history
# The checks that read what the build writes: those the table marks `needs_rom`, and these, held here with their reason.
NEEDS_BUILD = {
    "palettes": "compares the built palettes: without the build it compares none and passes (marked needs_rom too)",
    "sets": "reads app/src/data/pokemon/teachable_learnsets.h, which the build writes",
    "tools": "one of its tests reads that same table and is skipped without it",
}
# The one line that may name GITHUB_PATH: setup.sh puts uv in ~/.local/bin, and the steps after it run `uv run`.
PATH_LINE = 'bash agents/mcp/setup.sh && echo "$HOME/.local/bin" >> "$GITHUB_PATH"'
STEERS = re.compile(r"github(_|\s*\.\s*)(env|path)\b|github\s*\[", re.IGNORECASE)  # the files, or their expressions
RESULTS = re.compile(r'test "((?:\$\{\{ needs\.[\w-]+\.result \}\})+)" = ((?:success)+)')
JOB_KEYS = {"name", "runs-on", "needs", "if", "timeout-minutes", "strategy", "steps"}
STEP_KEYS = {"name", "uses", "with", "run", "if", "shell"}
ALWAYS = (None, "${{ !cancelled() }}")  # the conditions of a step that runs although one before it failed, or as usual
KEY = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*):(?: +(.*))?$")
# The workflow as it is meant to be: without the blank lines and comments outside its `|` blocks, and with [TYPES] for
# the story job's matrix, which is held to the routing table's parts.
EXPECTED = r"""name: CI
on:
  push:
    branches: [master]
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
env:
  COMPILER: binutils-arm-none-eabi gcc-arm-none-eabi libnewlib-arm-none-eabi libpng-dev python3
  EMULATOR: squashfs-tools xvfb libegl1 libopengl0 libxkbcommon-x11-0 libxcb-cursor0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxcb-xinerama0 libxcb-xkb1 libpulse0 libasound2t64
  BUILT: built-${{ github.sha }}-${{ github.run_id }}-${{ github.run_attempt }}
jobs:
  scripts:
    name: Checks that need no build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Check that the documents name only files that exist and commands that can run
        run: python3 tests/docs_check.py
      - name: Check that the stored evidence and the simulator's files are unchanged
        run: python3 tests/evidence_check.py
      - name: Check the tickets
        run: python3 agents/tickets/ticket.py check
      - name: Check the roles, seats and settings of the teams
        run: python3 agents/orchestrator/check_config.py
      - name: The tests of the simulator
        run: python3 -m unittest discover -s agents/sim/tests
      - name: The tests of the calibration
        run: python3 -m unittest discover -s agents/sim/calibration/tests
      - name: Check the calibration reports
        run: python3 agents/sim/calibration/check.py
      - name: The tests that read the game's trainers, species and maps
        run: python3 -m unittest agents/orchestrator/tests/test_level_curve.py agents/orchestrator/tests/test_map_check.py agents/orchestrator/tests/test_map_sketch.py agents/orchestrator/tests/test_map_table.py
      - name: Install the compiler
        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER
      - name: The tests of the orchestrator's scripts
        run: python3 -m unittest discover -s agents/orchestrator/tests
  build:
    name: Build the ROM, once
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install the compiler
        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER
      - name: Build the ROM
        run: make -j4 -O
      - name: Check the Pokémon's richer colours
        run: python3 app/dev_scripts/monotype_rich_palettes.py --check
      - name: Check that the Leaders', the Elite Four's and the Champion's moves are ones their Pokémon can learn
        run: |
          set -o pipefail
          python3 agents/sim/check_sets.py | tee sets.txt
          test ! -s sets.txt
      - name: The tests of the tools
        run: python3 tests/tools_check.py
      - name: Pack what the jobs that play the ROM need
        run: |
          { printf 'app/pokeemerald.%s\n' gba elf map
            git ls-files -o -i --exclude-standard app/include app/src app/data | grep -E '\.(h|inc|json)$'; } > built.txt
          tar -czf built.tar.gz -T built.txt
          ls -l built.tar.gz
      - uses: actions/cache/save@v4
        with:
          path: built.tar.gz
          key: ${{ env.BUILT }}
  unit:
    name: Unit tests
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install the compiler
        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER
      - name: Build the test ROM and run the unit tests
        run: make check -j4
  play:
    name: Smoke test, the players' tools and the release build
    needs: build
    runs-on: ubuntu-latest
    timeout-minutes: 60
    steps:
      - uses: actions/checkout@v4
      - name: Install the compiler and what the emulator needs
        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER $EMULATOR
      - uses: actions/cache/restore@v4
        with:
          path: built.tar.gz
          key: ${{ env.BUILT }}
          fail-on-cache-miss: true
      - name: Unpack the ROM
        run: tar -xzmf built.tar.gz && rm built.tar.gz
      - name: Install the emulator
        run: bash agents/mcp/setup.sh && echo "$HOME/.local/bin" >> "$GITHUB_PATH"
      - name: Smoke test (every type and starter through the first battle)
        run: uv run tests/play/smoke.py -j 4
      - name: The script inside the emulator
        if: ${{ !cancelled() }}
        run: uv run tests/play/check_harness.py
      - name: The emulator server
        if: ${{ !cancelled() }}
        run: uv run tests/play/check_server.py
      - name: The players' tools
        if: ${{ !cancelled() }}
        run: uv run tests/play/check_play.py
      - name: A double battle after a knock-out (BUG-017)
        if: ${{ !cancelled() }}
        run: uv run tests/play/check_double_ko.py
      - name: Build the release ROM
        if: ${{ !cancelled() }}
        run: make -j$(nproc) -O release
      - name: Smoke test on the release ROM
        if: ${{ !cancelled() }}
        run: |
          for end in gba elf map; do cp app/pokeemerald-release.$end app/pokeemerald.$end; done
          uv run tests/play/smoke.py -j 4
  story:
    name: Story check (${{ matrix.type }})
    needs: build
    runs-on: ubuntu-latest
    timeout-minutes: 60
    strategy:
      fail-fast: false
      matrix:
        type: [TYPES]
    steps:
      - uses: actions/checkout@v4
      - name: Install the preprocessor and what the emulator needs
        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER $EMULATOR
      - uses: actions/cache/restore@v4
        with:
          path: built.tar.gz
          key: ${{ env.BUILT }}
          fail-on-cache-miss: true
      - name: Unpack the ROM
        run: tar -xzmf built.tar.gz && rm built.tar.gz
      - name: Install the emulator
        run: bash agents/mcp/setup.sh && echo "$HOME/.local/bin" >> "$GITHUB_PATH"
      - name: Play every scene as ${{ matrix.type }}
        run: uv run tests/play/story_check.py -j 4 ${{ matrix.type }}
      - name: Keep the sheet of text boxes when the type failed
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: story-${{ matrix.type }}
          path: tests/play/results/story/
          retention-days: 7
          if-no-files-found: ignore
  all:
    name: All checks
    needs: [scripts, build, unit, play, story]
    if: always()
    runs-on: ubuntu-latest
    steps:
      - name: Did every check pass?
        run: |
          echo "scripts ${{ needs.scripts.result }}, build ${{ needs.build.result }}, unit ${{ needs.unit.result }}, play ${{ needs.play.result }}, story ${{ needs.story.result }}"
          test "${{ needs.scripts.result }}${{ needs.build.result }}${{ needs.unit.result }}${{ needs.play.result }}${{ needs.story.result }}" = successsuccesssuccesssuccesssuccess
"""


class Unread(Exception):
    """A shape of the workflow that the reader does not know."""


def said(line: str) -> bool:
    """Neither blank nor a comment, as YAML has it: any other space than the plain one is text to it."""
    rest = line.lstrip(" ")
    return bool(rest) and not rest.startswith("#")


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def astray(lines: list[str]) -> int | None:
    """The number of the first line that stands deeper than a `|` block's key after a comment at the key's indent or less
    has ended the block: it is no part of the script for YAML, and the reader below would take it for one. A line of
    spaces after such a comment is no part of it either, and is emptied in `lines`."""
    key, ended = None, False
    for number, line in enumerate(lines, 1):
        if not line.strip(" "):
            if ended:
                lines[number - 1] = ""
            continue
        if key is not None:
            if indent_of(line) > key:
                if ended:
                    return number
                continue
            if not said(line):
                ended = True
                continue
            key, ended = None, False
        if said(line) and re.search(r": +\|-? *$", line):
            key = indent_of(line) + (2 if line.lstrip(" ").startswith("- ") else 0)
    return None


def mapping(lines: list[str], indent: int, where: str) -> dict[str, tuple[str, list[str]]]:
    """key -> (what stands after it on its line, the lines under it), of the keys at this indent."""
    out, under = {}, None
    for line in lines:
        if under is not None and (not line.strip() or indent_of(line) > indent):
            under.append(line)
        elif said(line):
            found = KEY.match(line[indent:]) if indent_of(line) == indent else None
            if not found or found[1] in out:
                raise Unread(f"{where}: cannot read the line `{line.strip()}`")
            value, under = (found[2] or "").strip(" "), []
            out[found[1]] = ("" if value.startswith("#") else value, under)
    return out


def scalar(value: str, under: list[str], where: str) -> str:
    """A value on one line, or a `|` block."""
    if value in ("|", "|-"):
        first = next((at for at, line in enumerate(under) if line.strip()), len(under))
        inside = indent_of(under[first]) if first < len(under) else 0
        end = next((at for at, line in enumerate(under) if line.strip() and indent_of(line) < inside), len(under))
        if not inside or any(len(line) > inside for line in under[:first]) or any(said(line) for line in under[end:]):
            raise Unread(f"{where}: cannot read its block of text")
        script = [line[inside:] for line in under[:end]]
        while script and not script[-1]:  # YAML drops the empty lines at the end, not the spaces past the indent
            script.pop()
        return "\n".join(script) + ("\n" if value == "|" else "")
    if not value or value[0] in ">|'\"&*[{" or any(said(line) for line in under):
        raise Unread(f"{where}: cannot read the value `{value}` (one plain line or a `|` block is read)")
    return value.split(" #")[0].strip(" ")


def matrix_of(value: str, under: list[str], where: str) -> dict[str, list[str]]:
    """The matrix of a `strategy`: each axis a list in brackets."""
    if value:
        raise Unread(f"{where}: cannot read its strategy")
    keys = mapping(under, 6, where)
    if set(keys) - {"fail-fast", "max-parallel", "matrix"} or keys.get("matrix", ("x", []))[0]:
        raise Unread(f"{where}: cannot read its strategy (fail-fast, max-parallel and matrix are read)")
    axes = {}
    for axis, (first, rest) in mapping(keys["matrix"][1], 8, where).items():
        flow = " ".join([first, *(line.strip(" ") for line in rest if said(line))])
        found = re.fullmatch(r"\[ *([A-Za-z0-9_-]+(?: *, *[A-Za-z0-9_-]+)*) *\]", flow)
        if not found:
            raise Unread(f"{where}: cannot read the matrix's `{axis}` (a list of words in brackets is read)")
        axes[axis] = [word.strip(" ") for word in found[1].split(",")]
    return axes


def step_of(lines: list[str], where: str) -> dict:
    keys = mapping(lines, 8, where)
    if set(keys) - STEP_KEYS:
        raise Unread(f"{where}: the step has keys that are not read: {', '.join(sorted(set(keys) - STEP_KEYS))}")
    step = {key: scalar(*keys[key], where) for key in keys if key != "with"}
    if "with" in keys:
        value, under = keys["with"]
        if value:
            raise Unread(f"{where}: cannot read its `with` (one key to a line is read)")
        step["with"] = {key: scalar(*pair, f"{where}, with {key}") for key, pair in mapping(under, 10, where).items()}
    if "run" not in step and "uses" not in step:
        raise Unread(f"{where}: a step that neither runs nor uses anything")
    return step


def read(text: str) -> dict[str, dict]:
    """The jobs: name -> {"if", "needs", "matrix", "steps"}."""
    if "\t" in text:
        raise Unread("the workflow: a tab")
    lines = text.split("\n")
    for number, line in enumerate(lines, 1):
        if line[:len(line) - len(line.lstrip())].strip(" "):
            raise Unread(f"the workflow, line {number}: it starts with a space that is not the plain one, which YAML reads as text")
    if number := astray(lines):
        raise Unread(f"the workflow, line {number}: cannot place `{lines[number - 1].strip()}`: a comment above it has ended "
                     f"the block of text it stands in")
    top = mapping(lines, 0, "the workflow")
    if set(top) - TOP_KEYS or "jobs" not in top or top["jobs"][0]:
        raise Unread(f"the workflow: cannot read it (keys that are not read: {sorted(set(top) - TOP_KEYS)}; one `jobs:`)")
    value, under = top.get("env", ("", []))
    env = {} if value else mapping(under, 2, "the workflow's env")
    if value or set(env) != set(ENV):
        raise Unread(f"the workflow's env: it holds {value or sorted(env)}, not exactly {sorted(ENV)}")
    for key, pair in env.items():
        scalar(*pair, f"the workflow's env, {key}")
    jobs = {}
    for name, (value, under) in mapping(top["jobs"][1], 2, "the workflow's jobs").items():
        where = f"job {name}"
        keys = mapping(under, 4, where)
        if "permissions" in keys:
            raise Unread(f"{where}: has `permissions` of its own: only the top block grants, `contents: read`")
        if value or set(keys) - JOB_KEYS or "steps" not in keys or keys["steps"][0]:
            raise Unread(f"{where}: cannot read it (its keys: {', '.join(keys)})")
        items = []
        for line in keys["steps"][1]:
            if line.startswith("      - "):
                items.append(["        " + line[8:]])
            elif items and (not line.strip() or indent_of(line) > 6):
                items[-1].append(line)
            elif said(line):
                raise Unread(f"{where}: cannot read the line `{line.strip()}` among its steps")
        jobs[name] = {**{key: scalar(*keys[key], f"{where}, {key}") if key in keys else None
                         for key in ("runs-on", "timeout-minutes")},
                      "if": scalar(*keys["if"], where) if "if" in keys else None,
                      "needs": keys["needs"][0] if "needs" in keys else None,
                      "matrix": matrix_of(*keys["strategy"], where) if "strategy" in keys else {},
                      "steps": [step_of(item, f"{where}, step {number}") for number, item in enumerate(items, 1)]}
    return jobs


def target_of(line: str, checks: dict) -> list[str]:
    """The checks a line of a script speaks of: by the script or folder their command names, or by make's targets."""
    said_of = {name: [word for word in check["command"] if "/" in word and word in line]
               for name, check in checks.items() if check["command"][0] != "make"}
    # A check may run files of a folder that another check runs whole (game-tables, orchestrator-tests): a folder that is
    # only said as part of another check's file is not spoken of.
    longer = [word for words in said_of.values() for word in words]
    named = [name for name, words in said_of.items() if any(not any(other.startswith(f"{word}/") for other in longer) for word in words)]
    for after in re.findall(r"(?<![\w./-])make(?![\w./-])([^;&|]*)", line):
        targets = [word for word in after.split() if not word.startswith("-") and word != "$(nproc)"]
        if targets == ["release"]:  # the release build is the workflow's own: no check of the table
            continue
        found = [name for name, check in checks.items()
                 if check["command"][0] == "make" and [w for w in check["command"][1:] if not w.startswith("-")] == targets]
        named += found or ["?"]
    return named


def command_line(line: str, check: dict, pipefail: bool) -> tuple[str | None, str | None, str | None]:
    """(what is wrong with the line that runs a check, the matrix axis it takes its part from, the file it tees to)."""
    try:
        # `#` starts a comment only after a space, for YAML as for the shell: shlex would take `4#` for `4` and a comment
        line = re.sub(r"(^| )#.*", r"\1", line)
        words = shlex.split(re.sub(r"\$\{\{\s*matrix\.([\w-]+)\s*\}\}", r"@matrix.\1", line))
    except ValueError:
        return "cannot be read", None, None
    tee = axis = None
    if len(words) > 3 and words[-3:-1] == ["|", "tee"]:
        if not pipefail:
            return "loses its exit code in a pipe (no `set -o pipefail` before it)", None, None
        words, tee = words[:-3], words[-1]
    if words[:1] == ["xvfb-run"]:
        words = words[2:] if words[1:2] == ["-a"] else words[1:]
    if words[:1] == ["make"]:
        words = [word for word in words if word not in ("-O", "-j$(nproc)")]
    if "parts" in check:
        if not words or not words[-1].startswith("@matrix."):
            return "does not take its part from the job's matrix", None, None
        words, axis = words[:-1], words[-1].removeprefix("@matrix.")
    if words != check["command"]:
        return "runs other words than the table's", None, None
    return None, axis, tee


def verdict_faults(jobs: dict) -> list[str]:
    """Why the job `all` could pass although another job did not."""
    if "all" not in jobs:
        return ["job all: there is none, so no one job says whether every check passed"]
    body, others = jobs["all"], sorted(name for name in jobs if name != "all")
    out = []
    needs = re.fullmatch(r"\[(.*)\]", body["needs"] or "")
    if not needs or sorted(word.strip() for word in needs[1].split(",")) != others:
        out.append(f"job all: it needs {body['needs']}, not every other job, each once: {others}")
    if body["if"] != "always()":
        out.append("job all: without `if: always()` it is skipped, not failed, when a job it needs fails")
    steps = body["steps"]
    lines = [line.strip() for line in steps[0].get("run", "").split("\n") if said(line)] if len(steps) == 1 else []
    last = RESULTS.fullmatch(lines[-1]) if lines else None
    if (not last or set(steps[0]) - {"name", "run"}
            or not all(re.fullmatch(r'echo "[^"`\\]*"', line) and "$(" not in line for line in lines[:-1])
            or sorted(re.findall(r"needs\.([\w-]+)\.result", last[1])) != others or last[2] != "success" * len(others)):
        out.append(f"job all: it is not one step that only echoes and then tests that the result of each of {others} is success")
    return out


def checkouts(body: dict) -> list[dict]:
    """What each checkout step of a job asks for."""
    return [step.get("with", {}) for step in body["steps"] if step.get("uses", "").lower().startswith("actions/checkout@")]


def lines_of(step: dict) -> list[str]:
    script = re.sub(r"\\\n *", " ", step.get("run", ""))
    return [line.strip(" ") for line in script.split("\n") if said(line)]


def built_from(jobs: dict, build: dict) -> dict[str, int]:
    """job -> the number of the step after which the build is in its tree: the build's own step, or, in a job that needs
    that one, the step that unpacks the pack it saved in the cache. A job that is not here has no build."""
    out, saved = {}, []
    for job, body in jobs.items():
        for number, step in enumerate(body["steps"], 1):
            lines = lines_of(step)
            if (body["if"] is None and step.get("if") in ALWAYS and len(lines) == 1
                    and command_line(lines[0], build, False)[0] is None):
                out[job] = number
                saved += [(job, later["with"].get("path"), later["with"].get("key")) for later in body["steps"][number:]
                          if later.get("uses", "").startswith("actions/cache/save@") and "if" not in later and "with" in later]
                break
    for job, body in jobs.items():
        for builder, pack, key in saved:
            restored = False
            for number, step in enumerate(body["steps"], 1):
                if job in out or builder not in re.findall(r"[\w-]+", body["needs"] or "") or not pack or "if" in step:
                    continue
                asked = step.get("with", {})
                if step.get("uses", "").startswith("actions/cache/restore@"):
                    restored = restored or (asked.get("path"), asked.get("key")) == (pack, key)
                elif restored and any(re.match(rf"tar -x[a-z]*f {re.escape(pack)}(\s|$)", line) for line in lines_of(step)):
                    out[job] = number
    return out


def check_of(step: dict, checks: dict) -> str | None:
    """The check a step runs, when it does nothing else beside; else None."""
    lines = lines_of(step)
    named = [(at, names) for at, line in enumerate(lines) if (names := target_of(line, checks))]
    if ("uses" in step or "with" in step or step.get("shell") not in (None, "bash")
            or len(named) != 1 or len(named[0][1]) != 1 or named[0][1] == ["?"]):
        return None
    at, name = named[0][0], named[0][1][0]
    why, _, tee = command_line(lines[at], checks[name], "set -o pipefail" in lines[:at] or step.get("shell") == "bash")
    return None if why or set(lines) - {lines[at], "set -o pipefail", f"test ! -s {tee}"} else name


def described(step: dict) -> str:
    if "uses" in step:
        return f"`{step['uses']}` with {step.get('with', {})}"
    return "`" + step.get("run", "").strip().replace("\n", "; ") + "`"


def top_faults(text: str) -> list[str]:
    """What stands outside the jobs: odd characters, secrets, the triggers, the permissions, the values of `env`."""
    odd = conf.ODD.search(text) or re.search("[\ufffe\uffff]", text)  # the last two: conf.ODD takes them, YAML does not
    out = ["the workflow: a character that is not plain text, which may end a line for GitHub"] if odd else []
    out += [f"line {number}: `{line.strip()}` uses a secret or the run's token: no step needs one"
            for number, line in enumerate(text.split("\n"), 1) if SECRET.search(line)]
    try:
        top = mapping(text.split("\n"), 0, "the workflow")
        env = mapping(top.get("env", ("", []))[1], 2, "the workflow's env")
    except Unread:  # read() says so
        return out
    for key, (wanted, why) in TOP_BLOCKS.items():
        value, under = top.get(key, (None, []))
        has = [line.rstrip() for line in under if said(line)]
        if value != "" or has != wanted:
            says = "there is none" if value is None else f"it says {value or [line.strip() for line in has]}"
            out.append(f"the workflow's `{key}`: {says}: {why}")
    meant = mapping(mapping(EXPECTED.split("\n"), 0, "EXPECTED")["env"][1], 2, "EXPECTED's env")
    out += [f"the workflow's env {key}: `{env[key][0]}`, not `{meant[key][0]}`: {why}"
            for key, why in ENV.items() if key in env and env[key][0] != meant[key][0]]
    return out


def held_faults(jobs: dict, checks: dict) -> list[str]:
    """Where a job or a step is not what EXPECTED writes out. A check's own step may stand where the table lets it."""
    meant = read(EXPECTED)
    out = [f"job {job}: it is gone" for job in meant if job not in jobs]
    for job, body in jobs.items():
        if job not in meant:
            out.append(f"job {job}: this test does not know it: every job and step is written out in EXPECTED")
        wanted = meant.get(job, {"steps": []})
        out += [f"job {job}: its `{key}` is `{body[key]}`, where this test has `{wanted[key]}`"
                for key in ("runs-on", "needs", "if", "timeout-minutes") if job in meant and body[key] != wanted[key]]
        ifs = {check_of(step, checks): step.get("if") for step in wanted["steps"]}
        left = [step for step in wanted["steps"] if check_of(step, checks) is None]
        installed = False
        for number, step in enumerate(body["steps"], 1):
            where = f"job {job}, step {number} ({step.get('name', 'no name')})"
            name, pinned = check_of(step, checks), None
            if "shell" in step:
                out.append(f"{where}: names a shell (`{step['shell']}`), which no step does")
            if "uses" in step and step["uses"] not in ACTIONS:
                out.append(f"{where}: `{step['uses']}` is none of the actions the workflow may use: {', '.join(ACTIONS)}")
            if name is None:
                pinned = next((one for one in left if all(one.get(key) == step.get(key) for key in ("run", "uses", "with"))), None)
                if pinned is None:
                    why = ACTIONS.get(step.get("uses"), "add it to EXPECTED only with a second party's word")
                    out.append(f"{where}: {described(step)} is neither a check of the table, run as the table does, nor a "
                               f"step this test has: {why}")
                    continue
                left.remove(pinned)
            meant_if = ifs.get(name) if name else pinned.get("if")
            if step.get("if") != meant_if:
                out.append(f"{where}: its `if` is `{step.get('if')}`, where this test has `{meant_if}`")
            if name in NEEDS_COMPILER and not installed:
                out.append(f"check {name}: {where} runs it without the compiler installed before it: {NEEDS_COMPILER[name]}")
            installed = installed or ("if" not in step and bool(re.search(r"apt-get install .*\$COMPILER\b", step.get("run", ""))))
        out += [f"job {job}: a step this test has is gone or changed: {described(step)}" for step in left]
    return out


def folder_faults(folder: Path) -> list[str]:
    """What is in .github/ beside the workflow: another workflow, an action or dependabot would run or be granted."""
    found = {path.relative_to(folder).as_posix(): path for path in folder.rglob("*") if path.is_symlink() or not path.is_dir()}
    out = [f".github/{name}: .github/ holds workflows/ci.yml and nothing else" for name in sorted(found) if name != "workflows/ci.yml"]
    ci = found.get("workflows/ci.yml")
    return out if ci and not ci.is_symlink() else [*out, ".github/workflows/ci.yml: it is not there as a file of its own"]


def significant(text: str) -> str:
    """The workflow as EXPECTED writes it."""
    out, block = [], None
    for line in text.split("\n"):
        if block is not None and (not line.strip(" ") or indent_of(line) > block):
            if line.strip(" "):  # in a `|` block a line that starts with # is part of what runs
                out.append(line)
            continue
        block = None
        if said(line):
            out.append(line)
            if re.search(r":\s*\|[-+]?\s*$", line):
                block = indent_of(line) + (2 if line.lstrip().startswith("- ") else 0)
    return MATRIX.sub(r"\1[TYPES]", "\n".join(out) + "\n")


def faults(text: str, table: dict) -> list[str]:
    """Why the workflow does not run the table's checks as the table does; nothing when it does."""
    checks = table["checks"]
    out = [f"check {name}: its command names no script or folder, so no step can be told to be its step"
           for name, check in checks.items() if check["command"][0] != "make" and not any("/" in word for word in check["command"])]
    out += top_faults(text)
    try:
        jobs = read(text)
    except Unread as error:
        return [*out, str(error)]
    out += verdict_faults(jobs)
    out += held_faults(jobs, checks)
    out += [f"check {name}: this test says it needs the build, and the table has no such check"
            for name in NEEDS_BUILD if name not in checks]
    needs_build = {name for name, check in checks.items() if check.get("needs_rom") or name in NEEDS_BUILD}
    built = built_from(jobs, checks["build"])
    covered, ran_in = set(), {name: set() for name in checks}
    for job, body in jobs.items():
        for asked in checkouts(body):
            if set(asked) - {"fetch-depth"}:
                out.append(f"job {job}: its checkout asks for {sorted(set(asked) - {'fetch-depth'})}: only fetch-depth may be "
                           f"asked for (a ref or a repository would check another commit than the one that started the run)")
        for number, step in enumerate(body["steps"], 1):
            lines = lines_of(step)
            where = f"job {job}, step {number} ({step.get('name', 'no name')})"
            if STEERS.search(step.get("run", "")) and step["run"].strip() != PATH_LINE:
                out.append(f"{where}: names GITHUB_ENV or GITHUB_PATH, which change what the steps after it run "
                           f"(only the line `{PATH_LINE}` may)")
            good = []
            for at, line in enumerate(lines):
                named = target_of(line, checks)
                if not named:
                    continue
                if len(named) != 1 or named == ["?"]:
                    out.append(f"{where}: `{line}` runs make or several checks in a way that is no check of the table")
                    continue
                name = named[0]
                check = checks[name]
                if name in needs_build and number <= built.get(job, number):
                    out.append(f"check {name}: {where} runs it without the build: the job has neither built the ROM nor "
                               f"unpacked the build's pack before that step")
                why, axis, _ = command_line(line, check, "set -o pipefail" in lines[:at] or step.get("shell") == "bash")
                if not why and "parts" in check:
                    words = body["matrix"].get(axis, [])
                    if job != "story" or set(body["matrix"]) != {axis} or sorted(words) != sorted(check["parts"]):
                        missing, extra = sorted(set(check["parts"]) - set(words)), sorted(set(words) - set(check["parts"]))
                        why = (f"is not in a story job whose matrix is exactly the table's parts, each once "
                               f"(missing: {missing}, not in the table: {extra})")
                if why:
                    out.append(f"check {name}: {where} {why}: `{line}` (the table: `{' '.join(check['command'])}`)")
                else:
                    good.append(name)
                    ran_in[name].add(job)
            only = check_of(step, checks)
            if only in good and body["if"] is None and step.get("if") in ALWAYS:
                covered.add(only)
    out += [f"check {name}: no step of its own runs `{' '.join(check['command'])}` every time"
            for name, check in checks.items() if name not in covered]
    out += [f"check {name}: more than one job runs it: {sorted(where)}" for name, where in ran_in.items() if len(where) > 1]
    for name in HISTORY:
        for job in sorted(ran_in.get(name, ())):
            asked = checkouts(jobs[job])
            if not asked or any(one.get("fetch-depth") != "0" for one in asked):
                out.append(f"check {name}: job {job} does not check out the whole history (`fetch-depth: 0`)")
    return out


# The tests that judge the workflow's file.
JUDGES = ("test_it_runs_the_checks_of_the_table", "test_it_is_the_workflow_written_out_here",
          "test_read_the_same_as_by_another_reader")


def without_the_package():
    """This file loaded once more, its import of PyYAML made to fail."""
    spec = importlib.util.spec_from_file_location("test_ci_without_yaml", __file__)
    module = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, {"yaml": None}):
        spec.loader.exec_module(module)
    return module


def passes(module, text: str) -> bool:
    """Whether the module's tests that judge the workflow pass when the file holds this text."""
    with tempfile.TemporaryDirectory() as folder, mock.patch.object(module, "WORKFLOW", Path(folder) / "ci.yml"):
        module.WORKFLOW.write_text(text, encoding="utf-8")
        result = unittest.TestResult()
        unittest.TestSuite(module.Workflow(name) for name in JUDGES).run(result)
    return result.wasSuccessful()


class Workflow(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")
        self.table = conf.load(TABLE)

    def test_it_runs_the_checks_of_the_table(self) -> None:
        self.assertEqual(faults(self.text, self.table), [], "the workflow and the routing table have parted ways")

    def test_files_of_a_folder_that_one_check_runs_whole_are_their_own_checks_and_no_other_line_passes(self) -> None:
        tables = " ".join(self.table["checks"]["game-tables"]["command"])
        folder = " ".join(self.table["checks"]["orchestrator-tests"]["command"])
        self.assertEqual(target_of(tables, self.table["checks"]), ["game-tables"])
        self.assertEqual(target_of(folder, self.table["checks"]), ["orchestrator-tests"])
        self.assert_fault(self.changed(f"        run: {tables}\n", "        run: echo\n"), "check game-tables", "no step")
        one = self.table["checks"]["game-tables"]["command"][-1]
        for line in (f"python3 -m unittest {one}", f"python3 -m unittest {folder.split()[-1]}/test_ci.py", f"{folder} && {tables}"):
            with self.subTest(line=line):
                self.assertTrue(self.changed(f"        run: {folder}\n", f"        run: {line}\n"))
                self.assertTrue(self.changed(f"        run: {tables}\n", f"        run: {line}\n"))

    def test_it_is_the_workflow_written_out_here(self) -> None:
        self.maxDiff = None
        self.assertEqual(significant(self.text), EXPECTED, "ci.yml changed: EXPECTED in this file changes with it")
        self.assertEqual(folder_faults(GITHUB), [])

    def test_any_other_edit_is_seen(self) -> None:
        for old, new in (("name: CI\n", "name: CI2\n"), ("      fail-fast: false\n", "      fail-fast: true\n"),
                         ("        run: make -j4 -O\n", "        run: xvfb-run make -j4 -O\n"),
                         ('          test ! -s sets.txt\n', '          # ${{ github.actor }}\n          test ! -s sets.txt\n')):
            with self.subTest(new):
                self.assertTrue(old in self.text, f"the workflow no longer holds {old!r}, which this test changes")
                self.assertNotEqual(significant(self.text.replace(old, new)), EXPECTED)
        self.assertEqual(significant(self.text.replace("jobs:\n", "# a note\n\njobs:\n")), EXPECTED)

    def test_what_the_workflow_may_do_and_when_it_runs(self) -> None:
        grant, push = "permissions:\n  contents: read\n", "  push:\n    branches: [master]\n"
        by_hand = "  workflow_dispatch:\n"
        cases = {
            "write-all": (grant, "permissions: write-all\n", "`permissions`", "write-all"),
            "contents: write": (grant, "permissions:\n  contents: write\n", "`permissions`", "contents: write"),
            "one permission more": (grant, grant + "  packages: write\n", "`permissions`", "packages"),
            "no permissions block": (grant, "", "`permissions`", "none"),
            "permissions of one job": ("  unit:\n", "  unit:\n    permissions: write-all\n", "job unit", "permissions"),
            "pull_request_target": (by_hand, by_hand + "  pull_request_target:\n", "`on`", "pull_request_target"),
            "pull_request": (by_hand, by_hand + "  pull_request:\n", "`on`", "pull_request"),
            "a schedule": (by_hand, by_hand + "  schedule:\n    - cron: '0 * * * *'\n", "`on`", "schedule"),
            "every branch": (push, "  push:\n", "`on`", "master"),
            "another branch": (push, "  push:\n    branches: [master, dev]\n", "`on`", "dev"),
            "no push": (push, "", "`on`", "master"),
            "triggers on one line": ("on:\n" + push + by_hand, "on: [push, pull_request]\n", "`on`", "pull_request"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_a_step_that_is_no_check_and_not_written_out_is_named(self) -> None:
        def first(step: str) -> tuple[str, str]:  # a step before the build's own
            return "      - name: Build the ROM\n", step + "      - name: Build the ROM\n"
        sheets = "          path: tests/play/results/story/\n"
        cases = {
            "the ROM uploaded": (*first("      - uses: actions/upload-artifact@v4\n        with:\n"
                                        "          path: app/pokeemerald.gba\n"), "job build", "pokeemerald.gba", "no ROM"),
            "the sheets' path widened": (sheets, "          path: app/\n", "job story", "app/", "no ROM"),
            "a push": (*first("      - run: git push origin HEAD:master\n"), "job build", "git push"),
            "a push before a check": ("        run: python3 tests/docs_check.py\n",
                                      "        run: |\n          git push\n          python3 tests/docs_check.py\n",
                                      "job scripts", "git push"),
            "someone else's action": (*first("      - uses: someone/thing@v1\n"), "job build", "someone/thing@v1", "actions"),
            "another version": ("actions/cache/save@v4", "actions/cache/save@main", "job build", "cache/save@main"),
            "a secret": (*first("      - run: curl -d ${{ secrets.TOKEN }} example.invalid\n"), "secret"),
            "the token by hand": (*first("      - run: ./x\n        env:\n          T: ${{ github.token }}\n"), "token"),
            "the token by name": (*first("      - run: echo $GITHUB_TOKEN\n"), "token"),
            "another commit": (*first("      - run: git checkout HEAD~1\n"), "job build", "git checkout HEAD~1"),
            "tests taken away": ("      - name: Build the test ROM and run the unit tests\n",
                                 "      - run: rm -rf tests/unit\n      - name: Build the test ROM and run the unit tests\n",
                                 "job unit", "rm -rf tests/unit"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_a_check_that_could_come_out_green_is_named(self) -> None:
        install = ("      - name: Install the compiler\n        run: sudo apt-get update && sudo apt-get install -y "
                   "--no-install-recommends $COMPILER\n      - name: The tests of the orchestrator's scripts\n")
        keep = "      - name: The tests of the orchestrator's scripts\n"
        unit = "  unit:\n    name: Unit tests\n    runs-on: ubuntu-latest\n"
        build_step = "        run: make -j4 -O\n"
        cases = {
            "a fixed cache key": ("key: ${{ env.BUILT }}", "key: built", "job build", "'key': 'built'", "old ROM"),
            "a fixed cache name": ("BUILT: built-${{ github.sha }}-${{ github.run_id }}-${{ github.run_attempt }}", "BUILT: built",
                                   "env BUILT", "old ROM"),
            "no compiler for the Makefile's test": (install, keep, "orchestrator-tests", "compiler", "skipped"),
            "the compiler never installed": (install, install.replace("        run:", "        if: false\n        run:"),
                                             "job scripts", "`if` is `false`"),
            "the compiler installed too late": (install, keep + "        run: python3 -m unittest discover -s "
                                                "agents/orchestrator/tests\n" + install, "orchestrator-tests", "compiler"),
            "an `if` on a check": (build_step, build_step + "        if: ${{ !cancelled() }}\n", "job build", "`if`"),
            "an `if` on a job": (unit, unit + "    if: github.ref == 'refs/heads/x'\n", "job unit", "`if`"),
            "another runner": (unit, unit.replace("ubuntu-latest", "self-hosted"), "job unit", "runs-on", "self-hosted"),
            "a failure that does not count": (unit, unit + "    continue-on-error: true\n", "job unit", "continue-on-error"),
            "no time at all": (unit, unit + "    timeout-minutes: 0\n", "job unit", "timeout-minutes"),
            "a shell that runs nothing": (build_step, build_step + "        shell: bash -n {0}\n", "job build", "shell"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_another_file_in_the_folder_is_named(self) -> None:
        for name in ("workflows/other.yml", "dependabot.yml", "actions/own/action.yml"):
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                for file in ("workflows/ci.yml", name):
                    (Path(folder) / file).parent.mkdir(parents=True, exist_ok=True)
                    (Path(folder) / file).write_text("on: push\n", encoding="utf-8")
                self.assert_fault(folder_faults(Path(folder)), name)

    def test_its_jobs(self) -> None:
        jobs = read(self.text)
        self.assertEqual(list(jobs), JOBS)
        # A script test that fails must not stop the jobs that play the ROM: they wait for the build alone.
        self.assertEqual({job: jobs[job]["needs"] for job in JOBS[:-1]},
                         {"scripts": None, "build": None, "unit": None, "play": "build", "story": "build"})

    def changed(self, old: str, new: str) -> list[str]:
        self.assertTrue(old in self.text, f"the workflow no longer holds {old!r}, which this test changes")
        return faults(self.text.replace(old, new), self.table)

    def assert_fault(self, found: list[str], *words: str) -> None:
        self.assertTrue(any(all(word in fault for word in words) for fault in found), f"no fault with {words} in {found}")

    def test_a_workflow_that_parts_from_the_table_is_named(self) -> None:
        evidence = "run: python3 tests/evidence_check.py\n"
        story = "run: uv run tests/play/story_check.py -j 4 ${{ matrix.type }}\n"
        cases = {
            "a check without a step": (evidence, "run: 'true'\n", "job scripts"),
            "a step taken out": ("      - name: Check the tickets\n        run: python3 agents/tickets/ticket.py check\n", "", "check tickets", "no step"),
            "a commented-out step": (evidence, "run: true # python3 tests/evidence_check.py\n", "check evidence", "no step"),
            "a word more": ("check_config.py\n", "check_config.py --only session_tools\n", "check config", "other words"),
            "a word less": ("smoke.py -j 4\n", "smoke.py\n", "check smoke", "other words"),
            "fewer types in the smoke test": ("smoke.py -j 4\n", "smoke.py -j 4 FIRE\n", "check smoke", "other words"),
            "a failure that is passed over": ("ticket.py check\n", "ticket.py check || true\n", "check tickets", "other words"),
            "a pipe without pipefail": ("          set -o pipefail\n", "", "check sets", "pipe"),
            "a step that is left out": (evidence, evidence + "        if: ${{ false }}\n", "check evidence", "no step"),
            "a failure that does not count": (evidence, evidence + "        continue-on-error: true\n", "job scripts", "continue-on-error"),
            "other targets of make": ("run: make check -j4\n", "run: make check -j4 TESTS=test/monotype.c\n", "job unit", "make"),
            "no unit tests": ("run: make check -j4\n", "run: make -j4\n", "check unit-tests", "no step"),
            "a type less": (", FAIRY]", "]", "check story", "FAIRY"),
            "a type more": (", FAIRY]", ", FAIRY, MYSTERY]", "check story", "MYSTERY"),
            "a type twice": (", FAIRY]", ", FAIRY, FAIRY]", "check story", "each once"),
            "one type for all the jobs": (story, story.replace("${{ matrix.type }}", "FIRE"), "check story", "matrix"),
            "types taken out of the matrix": ("      matrix:\n", "      matrix:\n        exclude: [FIRE]\n", "job story"),
            "text that is not read": (evidence, "run: >\n          python3 tests/evidence_check.py\n", "job scripts", "cannot read"),
            "a list in brackets": ("    steps:\n", "    steps: []\n", "job scripts"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_what_changes_a_run_from_outside_its_lines_is_named(self) -> None:
        depth, bare = "          fetch-depth: 0\n", "      - uses: actions/checkout@v4\n      - name:"
        asks = "      - uses: actions/checkout@v4\n        with:\n          {}\n      - name:"
        unit = "  unit:\n    name: Unit tests\n"
        story, last = "${{ needs.story.result }}\" = success", "= " + "success" * 5 + "\n"
        cases = {
            "a variable that stops make": ("env:\n", "env:\n  MAKEFLAGS: -n\n", "env", "MAKEFLAGS"),
            "a variable that narrows the unit tests": ("env:\n", "env:\n  TESTS: test/monotype.c\n", "env", "TESTS"),
            "the variables on one line": ("env:\n", "env: {MAKEFLAGS: -n}\n", "env", "MAKEFLAGS"),
            "a variable for one job": (unit, unit + "    env:\n      MAKEFLAGS: -n\n", "job unit", "env"),
            "a variable for one step": ("run: make check -j4\n", "run: make check -j4\n        env:\n          MAKEFLAGS: -n\n",
                                        "job unit", "env"),
            "a key at the top": ("\njobs:\n", "\ndefaults:\n  run:\n    shell: sh\n\njobs:\n", "workflow", "defaults"),
            "a checkout of another ref": (depth, depth + "          ref: master\n", "job scripts", "ref"),
            "a checkout of another repository": (bare, asks.format("repository: a/b"), "job unit", "repository"),
            "a checkout of some files": (bare, asks.format("sparse-checkout: docs"), "job build", "sparse-checkout"),
            "a `with` on one line": ("        with:\n" + depth, "        with: {ref: master}\n", "job scripts", "with"),
            "a history cut short": (depth, "          fetch-depth: 1\n", "check evidence", "history"),
            "no word about the history": ("        with:\n" + depth, "", "check evidence", "history"),
            "all does not wait for a job": (", story]\n    if:", "]\n    if:", "job all", "needs"),
            "all does not judge a job": (story, "\" = ", "job all", "success"),
            "all passes whatever happened": (last, last[:-1] + " || true\n", "job all", "success"),
            "all leaves before the test": ('          test "', '          echo "done"; exit 0\n          test "', "job all", "success"),
            "all passes a step that failed before": ("      - name: Did every check pass?\n",
                                                     "      - name: Did every check pass?\n        if: failure()\n", "job all"),
            "all is skipped after a failure": ("    if: always()\n", "", "job all", "always()"),
            "a check in a second job": ("        run: make check -j4\n",
                                        "        run: make check -j4\n      - run: python3 tests/docs_check.py\n",
                                        "check docs", "more than one job"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_a_check_that_needs_the_build_and_has_none_is_named(self) -> None:
        for check, step in (("palettes", "Check the Pokémon's richer colours"),
                            ("sets", "Check that the Leaders', the Elite Four's and the Champion's moves are ones their Pokémon can learn"),
                            ("tools", "The tests of the tools"), ("harness", "The script inside the emulator")):
            with self.subTest(check):
                found = re.search(rf"      - name: {re.escape(step)}\n(?:        .*\n)+", self.text)
                self.assertTrue(found, f"the workflow no longer holds the step {step!r}, which this test moves")
                moved = self.text.replace(found[0], "").replace("\n  build:\n", f"{found[0]}\n  build:\n")
                self.assert_fault(faults(moved, self.table), f"check {check}:", "job scripts", "without the build")
        compiler = "      - name: Install the compiler\n        run: sudo apt-get update && sudo apt-get install -y --no-install-recommends $COMPILER\n      - name: Build the ROM\n"
        unpack = "        run: tar -xzmf built.tar.gz && rm built.tar.gz\n"
        cases = {
            "before the build in its own job": (compiler, "      - run: python3 app/dev_scripts/monotype_rich_palettes.py --check\n" + compiler,
                                                "check palettes", "job build", "without the build"),
            "no pack saved": ("actions/cache/save@v4", "actions/cache/other@v4", "check smoke", "job play", "without the build"),
            "no pack unpacked": (unpack, "        run: ls\n", "check smoke", "job play", "without the build"),
            "a job that does not wait for the build": ("    needs: build\n", "    needs: unit\n", "check smoke", "job play", "without the build"),
        }
        for case, (old, new, *words) in cases.items():
            with self.subTest(case):
                self.assert_fault(self.changed(old, new), *words)

    def test_a_step_that_changes_the_steps_after_it_is_named(self) -> None:
        build = "        run: make -j4 -O\n"
        for case, line in {"a variable": 'echo "MAKEFLAGS=-n" >> "$GITHUB_ENV"', "a folder": 'echo "$PWD" >> "$GITHUB_PATH"',
                           "by its expression": 'echo "MAKEFLAGS=-n" >> "${{ github.env }}"'}.items():
            with self.subTest(case):
                self.assert_fault(self.changed(build, f"{build}      - run: {line}\n"), "job build", "GITHUB_ENV")
        self.assert_fault(self.changed('echo "$HOME/.local/bin"', 'echo "$HOME/other"'), "job play", "GITHUB_PATH")

    def test_a_check_added_to_the_table_is_named(self) -> None:
        self.table["checks"]["made-up"] = {"command": ["python3", "tests/made_up.py"]}
        self.assert_fault(faults(self.text, self.table), "check made-up", "no step")

    def test_what_github_needs_may_stand_around_the_words(self) -> None:
        self.assertEqual(self.changed("run: make check -j4\n", "run: xvfb-run -a make check -j4 -j$(nproc) -O\n"), [])

    def test_a_space_that_yaml_reads_as_text_is_named(self) -> None:
        evidence, pipefail = "run: python3 tests/evidence_check.py\n", "          set -o pipefail\n"
        for space in ("\u3000", "\u2003"):
            hidden = f"          {space}# || true\n"
            cases = {
                "under a check": (evidence, evidence + hidden, "space"),
                "in a script": (pipefail, pipefail + hidden, "space"),
                "as the only text of a line": (evidence, f"{evidence}          {space}\n", "space"),
                "before an end-of-line comment": (evidence, evidence[:-1] + f"{space}# || true\n", "check evidence", "other words"),
                "after a key": (evidence, evidence.replace("run: ", f"run:{space}"), "job scripts", "cannot read"),
                "in the list of types": (", FAIRY]", f",{space}FAIRY]", "job story", "matrix"),
            }
            for case, (old, new, *words) in cases.items():
                with self.subTest(case, space=ascii(space)):
                    self.assert_fault(self.changed(old, new), *words)

    def test_a_hash_that_starts_no_comment_is_named(self) -> None:
        self.assert_fault(self.changed("smoke.py -j 4\n", "smoke.py -j 4# || true\n"), "check smoke", "other words")

    def test_a_comment_that_ends_a_script_is_named(self) -> None:
        for indent in (0, 6, 8):
            note = " " * indent + "# a note\n"
            cases = {
                "between two lines": ('          test "', f'{note}          test "'),
                "before the first line": ("          set -o pipefail\n", f"{note}          set -o pipefail\n"),
                "before a deeper comment": ("          test ! -s sets.txt\n",
                                            f"          test ! -s sets.txt\n{note}          # || true\n"),
            }
            for case, (old, new) in cases.items():
                with self.subTest(case, indent=indent):
                    self.assert_fault(self.changed(old, new), "line", "cannot place")

    def test_a_line_is_judged_the_same_with_and_without_the_package(self) -> None:
        other = without_the_package()
        self.assertIsNone(other.yaml)
        here = sys.modules[__name__]  # with the package, where it is installed
        evidence, last = "run: python3 tests/evidence_check.py\n", '          test "'
        cases = {
            "the workflow as it is": ("name: CI\n", "name: CI\n", True),
            "a comment of its own under a check": (evidence, evidence + "          # || true\n", True),
            "U+3000 under a check": (evidence, evidence + "          \u3000# || true\n", False),
            "U+2003 under a check": (evidence, evidence + "          \u2003# || true\n", False),
            "U+3000 in the list of types": (", FAIRY]", ",\u3000FAIRY]", False),
            "a comment at the indent of `run:` in a script": (last, "        # a note\n" + last, False),
            "a deeper comment after one that ended a script": (
                "          test ! -s sets.txt\n", "          test ! -s sets.txt\n      # a note\n          # more\n", False),
        }
        for case, (old, new, good) in cases.items():
            with self.subTest(case):
                self.assertTrue(old in self.text, f"the workflow no longer holds {old!r}, which this test changes")
                edited = self.text.replace(old, new)
                self.assertEqual((passes(here, edited), passes(other, edited)), (good, good), "(with, without) the package")

    def test_what_yaml_refuses_or_keeps_is_judged_the_same_with_and_without_the_package(self) -> None:
        other = without_the_package()
        here = sys.modules[__name__]
        evidence = "run: python3 tests/evidence_check.py\n"
        # the first and last line of a check's script, and the last of a script written out in EXPECTED
        first, last, written = "          set -o pipefail\n", "          test ! -s sets.txt\n", "          ls -l built.tar.gz\n"
        level, deeper = " " * 10 + "\n", " " * 11 + "\n"  # lines of spaces alone: as long as the script's indent, and longer
        cases = {
            "above a script, as long as its indent": (first, level + first, True),
            "above a script, longer than its indent": (first, deeper + first, False),
            "the same, then an empty line": (first, deeper + "\n" + first, False),
            "after a check's script, longer than its indent": (last, last + deeper, True),
            "after a written-out script, as long as its indent": (written, written + level, True),
            "after a written-out script, longer than its indent": (written, written + deeper, False),
            "after a comment that ended a check's script": (last, last + "      # a note\n" + deeper, True),
            "after a comment that ended a written-out script": (written, written + "      # a note\n" + deeper, True),
            "U+FFFD in a comment": (evidence, evidence + "          # \ufffd\n", True),
            "U+FFFE in a comment": (evidence, evidence + "          # \ufffe\n", False),
            "U+FFFF in a comment": (evidence, evidence + "          # \uffff\n", False),
        }
        for case, (old, new, good) in cases.items():
            with self.subTest(case):
                self.assertTrue(old in self.text, f"the workflow no longer holds {old!r}, which this test changes")
                edited = self.text.replace(old, new)
                self.assertEqual((passes(here, edited), passes(other, edited)), (good, good), "(with, without) the package")

    def test_a_script_is_read_to_its_last_line_of_text(self) -> None:
        under = ["  a", "      ", "  ", ""]  # to YAML the spaces past the indent are text, the empty lines after are not
        self.assertEqual((scalar("|", under, "x"), scalar("|-", under, "x")), ("a\n    \n", "a\n    "))

    @unittest.skipUnless(yaml, "PyYAML is not installed here")
    def test_read_the_same_as_by_another_reader(self) -> None:
        other = yaml.safe_load(self.text)["jobs"]
        mine = read(self.text)
        self.assertEqual(list(mine), list(other))
        for job, body in other.items():
            with self.subTest(job):
                self.assertEqual([step.get("run") for step in mine[job]["steps"]], [step.get("run") for step in body["steps"]])
                self.assertEqual(mine[job]["matrix"], body.get("strategy", {}).get("matrix", {}))
                self.assertEqual([sorted(step.get("with", {})) for step in mine[job]["steps"]],
                                 [sorted(step.get("with", {})) for step in body["steps"]])


if __name__ == "__main__":
    unittest.main()
