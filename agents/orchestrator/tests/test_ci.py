"""The workflow on GitHub runs the checks of the routing table, each with the table's command:
python3 -m unittest agents/orchestrator/tests/test_ci.py

.github/workflows/ci.yml is read as text, by a reader for the shapes it uses: conf.py cannot read a workflow, and
PyYAML is not installed everywhere. What the reader cannot read is a fault that names its job, never a skip. Where
PyYAML is installed, one test more holds the reader against it.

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
"""
import re
import shlex
import sys
import unittest
from pathlib import Path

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
JOBS = ["scripts", "build", "unit", "play", "story", "all"]
TOP_KEYS = {"name", "on", "permissions", "concurrency", "env", "jobs"}
# The variables every step of every job sees. make takes each variable of its environment as one of its own, so one
# more (MAKEFLAGS, TESTS) can change what a check does: a new one is named here, with why it cannot.
ENV = {
    "COMPILER": "package names, which only the workflow's own apt-get lines read; neither a Makefile nor a script does",
    "EMULATOR": "package names, which only the workflow's own apt-get lines read; neither a Makefile nor a script does",
    "BUILT": "the name of the built ROM's cache entry, which only the cache steps read",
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
KEY = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*):(?:\s+(.*))?$")


class Unread(Exception):
    """A shape of the workflow that the reader does not know."""


def said(line: str) -> bool:
    return bool(line.strip()) and not line.strip().startswith("#")


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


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
            value, under = (found[2] or "").strip(), []
            out[found[1]] = ("" if value.startswith("#") else value, under)
    return out


def scalar(value: str, under: list[str], where: str) -> str:
    """A value on one line, or a `|` block."""
    if value in ("|", "|-"):
        inside = next((indent_of(line) for line in under if line.strip()), 0)
        end = next((at for at, line in enumerate(under) if line.strip() and indent_of(line) < inside), len(under))
        if not inside or any(said(line) for line in under[end:]):
            raise Unread(f"{where}: cannot read its block of text")
        return "\n".join(line[inside:] for line in under[:end]).rstrip() + ("\n" if value == "|" else "")
    if not value or value[0] in ">|'\"&*[{" or any(said(line) for line in under):
        raise Unread(f"{where}: cannot read the value `{value}` (one plain line or a `|` block is read)")
    return re.split(r"\s#", value)[0].strip()


def matrix_of(value: str, under: list[str], where: str) -> dict[str, list[str]]:
    """The matrix of a `strategy`: each axis a list in brackets."""
    if value:
        raise Unread(f"{where}: cannot read its strategy")
    keys = mapping(under, 6, where)
    if set(keys) - {"fail-fast", "max-parallel", "matrix"} or keys.get("matrix", ("x", []))[0]:
        raise Unread(f"{where}: cannot read its strategy (fail-fast, max-parallel and matrix are read)")
    axes = {}
    for axis, (first, rest) in mapping(keys["matrix"][1], 8, where).items():
        flow = " ".join([first, *(line.strip() for line in rest if said(line))])
        found = re.fullmatch(r"\[\s*([A-Za-z0-9_-]+(?:\s*,\s*[A-Za-z0-9_-]+)*)\s*\]", flow)
        if not found:
            raise Unread(f"{where}: cannot read the matrix's `{axis}` (a list of words in brackets is read)")
        axes[axis] = [word.strip() for word in found[1].split(",")]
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
    top = mapping(text.split("\n"), 0, "the workflow")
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
        jobs[name] = {"if": scalar(*keys["if"], where) if "if" in keys else None,
                      "needs": keys["needs"][0] if "needs" in keys else None,
                      "matrix": matrix_of(*keys["strategy"], where) if "strategy" in keys else {},
                      "steps": [step_of(item, f"{where}, step {number}") for number, item in enumerate(items, 1)]}
    return jobs


def target_of(line: str, checks: dict) -> list[str]:
    """The checks a line of a script speaks of: by the script or folder their command names, or by make's targets."""
    named = []
    for name, check in checks.items():
        if check["command"][0] != "make" and any("/" in word and word in line for word in check["command"]):
            named.append(name)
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
        words = shlex.split(re.sub(r"\$\{\{\s*matrix\.([\w-]+)\s*\}\}", r"@matrix.\1", line), comments=True)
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
    script = re.sub(r"\\\n\s*", " ", step.get("run", ""))
    return [line.strip() for line in script.split("\n") if said(line)]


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


def faults(text: str, table: dict) -> list[str]:
    """Why the workflow does not run the table's checks as the table does; nothing when it does."""
    checks = table["checks"]
    out = [f"check {name}: its command names no script or folder, so no step can be told to be its step"
           for name, check in checks.items() if check["command"][0] != "make" and not any("/" in word for word in check["command"])]
    try:
        jobs = read(text)
    except Unread as error:
        return [*out, str(error)]
    out += verdict_faults(jobs)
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
            good, tees, rest = [], [], []
            for at, line in enumerate(lines):
                named = target_of(line, checks)
                if not named:
                    rest.append(line)
                    continue
                if len(named) != 1 or named == ["?"]:
                    out.append(f"{where}: `{line}` runs make or several checks in a way that is no check of the table")
                    continue
                name = named[0]
                check = checks[name]
                if name in needs_build and number <= built.get(job, number):
                    out.append(f"check {name}: {where} runs it without the build: the job has neither built the ROM nor "
                               f"unpacked the build's pack before that step")
                why, axis, tee = command_line(line, check, "set -o pipefail" in lines[:at] or step.get("shell") == "bash")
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
                    tees.append(tee)
            alone = {"set -o pipefail", *(f"test ! -s {tee}" for tee in tees if tee)}
            if (len(good) == 1 and set(rest) <= alone and body["if"] is None and step.get("if") in ALWAYS
                    and step.get("shell") in (None, "bash")):
                covered.add(good[0])
    out += [f"check {name}: no step of its own runs `{' '.join(check['command'])}` every time"
            for name, check in checks.items() if name not in covered]
    out += [f"check {name}: more than one job runs it: {sorted(where)}" for name, where in ran_in.items() if len(where) > 1]
    for name in HISTORY:
        for job in sorted(ran_in.get(name, ())):
            asked = checkouts(jobs[job])
            if not asked or any(one.get("fetch-depth") != "0" for one in asked):
                out.append(f"check {name}: job {job} does not check out the whole history (`fetch-depth: 0`)")
    return out


class Workflow(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")
        self.table = conf.load(TABLE)

    def test_it_runs_the_checks_of_the_table(self) -> None:
        self.assertEqual(faults(self.text, self.table), [], "the workflow and the routing table have parted ways")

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
