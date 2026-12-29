"""May this machine start the players of a job? `agents/players/fleet.sh play JOB=ID` asks here first.

    python3 agents/orchestrator/job_auth.py play ID     the job's settings as NAME=value lines, or one line that says why not (exit 3)
    python3 agents/orchestrator/job_auth.py list        the jobs `dev` has, and for each whether it could start here

The play line starts paid players and runs without a question (`.claude/settings.json`), so what it starts is not in
its words. It is a job in agents/orchestrator/authorized_jobs.json as the branch `dev` has it on GitHub. The file is
fetched from there each time; this checkout's own copy of the list is not read. A job starts players only when all
of this holds:

- it is of kind `play`, in state `authorized`, with the owner's yes: its date (not after today) and its words;
- today (UTC) is not after its `expires`, which is at most MOST_DAYS after the yes;
- this checkout is on the job's `branch`. That ties a job to a branch's name, not to a machine: a second clone
  on a branch of that name starts it too. Started again where its games are, it resumes them by their names; on a
  machine that was replaced and has not put its games back first (`backup.py restore`), it plays them from the
  start, a second time;
- the folders a game is made of and played with, and this file (SOURCES), are in this checkout exactly those of
  the job's commit, as git sees it, with nothing changed and nothing new in them;
- the built ROM has the job's sha1;
- every setting has a name and a value this file knows (RULES), with no type, temper or starter twice, the settings
  that decide what a game costs are all there (REQUIRED), and types x tempers x starters is the number of games the
  job was authorized for.

By rule only the orchestrator writes that list, on the owner's word (`scheduler.py authorize`, which refuses
without the recorded spending approval), and pushes it to `dev`. Whoever can push to `dev` can write a job: that is what GitHub's branch rules are
for, and they are the owner's setting (decision D3).

What this is, and is not. It keeps the approved line from starting players by mistake or outside a plan: with the
scripts as they are, nothing but an authorized job starts. It is not a lock against a session that changes the
checkout. The approved line runs whatever `fleet.sh` the checkout holds, so a session that may write files without
a question can change that script or this one, hide a change from git, or point `origin` elsewhere. And
`playthrough.py` and `batch.sh` still start players for whoever runs them by hand. What holds those is the
session's permission mode and who may start sessions at all, not this file.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
FILE = "agents/orchestrator/authorized_jobs.json"
BRANCH = "dev"  # fixed on purpose: not an option and not read from the environment
REF = "refs/job-auth/dev"  # where the fetched copy is kept, apart from every branch
SOURCES = ["app", "agents/mcp", "agents/players", "agents/sim", "agents/orchestrator/job_auth.py"]
MOST_DAYS = 7  # a yes is good for a week at most
TYPES = ("NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK "
         "FAIRY").split()
# The settings of a play line, in the order they are printed, each with what its value may be. No value can hold a
# quote, a dash at its start, or anything a shell or a command line would read as more than plain words.
RULES = {
    "TYPES": rf"(?:{'|'.join(TYPES)})(?: (?:{'|'.join(TYPES)}))*",
    "TAG": r"[a-z0-9][a-z0-9_]{0,15}",
    "MODEL": r"[a-z0-9][a-z0-9.-]{0,39}",
    "EFFORT": r"low|medium|high",
    "LEVELS": r"(?:novice|average|expert)(?: (?:novice|average|expert))*",
    "STARTERS": r"[012](?: [012])*",
    "J": r"[1-4]",
    "STOP_AT": r"[0-9]{1,10}",
    "HOLD_FIVE": r"0(?:\.[0-9]{1,2})?|1(?:\.0{1,2})?",
    "HOLD_WEEK": r"0(?:\.[0-9]{1,2})?|1(?:\.0{1,2})?",
    "TRAVEL": r"flyer|explorer|mixed",
    "INTERVIEW": r"[01]",
}
REQUIRED = ["TYPES", "TAG", "MODEL", "EFFORT", "LEVELS", "STARTERS", "J", "HOLD_FIVE", "HOLD_WEEK", "TRAVEL", "INTERVIEW"]
SHA = r"[0-9a-f]{40}"
DATE = r"20\d\d-\d\d-\d\d"


class No(Exception):
    """Why a job starts nothing."""


def git(*command: str, timeout: int = 120) -> subprocess.CompletedProcess:
    # git's settings from the environment could send the fetch elsewhere or show another index: only these are kept
    kept = ("GIT_SSL_CAINFO", "GIT_ASKPASS", "GIT_TERMINAL_PROMPT")
    plain = {name: value for name, value in os.environ.items() if not name.startswith("GIT_") or name in kept}
    return subprocess.run(["git", "-C", str(REPO), *command], capture_output=True, text=True, timeout=timeout, env=plain)


def jobs_on_dev() -> list[dict]:
    """The authorized jobs as `dev` has them on GitHub now. Anything that keeps this from being read is a refusal."""
    try:
        fetched = git("fetch", "--quiet", "--no-tags", "origin", f"+refs/heads/{BRANCH}:{REF}")
    except subprocess.TimeoutExpired:
        raise No(f"`{BRANCH}` could not be fetched in time, so nothing says which jobs are authorized") from None
    if fetched.returncode:
        raise No(f"`{BRANCH}` could not be fetched, so nothing says which jobs are authorized")
    shown = git("show", f"{REF}:{FILE}")
    if shown.returncode:
        raise No(f"`{BRANCH}` has no {FILE}")
    try:
        jobs = json.loads(shown.stdout)["jobs"]
        assert isinstance(jobs, list) and all(isinstance(job, dict) for job in jobs)
    except (ValueError, KeyError, TypeError, AssertionError, RecursionError):
        raise No(f"{FILE} on `{BRANCH}` cannot be read as a list of jobs") from None
    return jobs


def games(settings: dict) -> int:
    return len(settings["TYPES"].split()) * len(settings["LEVELS"].split()) * len(settings["STARTERS"].split())


def day(text) -> datetime.date | None:
    """The date a text like 2026-12-30 names, or None."""
    try:
        return datetime.date.fromisoformat(text) if isinstance(text, str) and re.fullmatch(DATE, text) else None
    except ValueError:
        return None


def settings_of(job: dict, today: str) -> dict:
    """The job's settings, or No with the first thing that is not as it must be."""
    text = lambda key: job.get(key) if isinstance(job.get(key), str) else ""  # noqa: E731
    if job.get("kind") != "play":
        raise No("it is not a play job")
    if job.get("state") != "authorized":
        raise No(f"its state is {job.get('state')!r}, not 'authorized'")
    yes = job.get("owner_yes") if isinstance(job.get("owner_yes"), dict) else {}
    said, last = day(yes.get("date")), day(job.get("expires"))
    if not said or not isinstance(yes.get("words"), str) or not yes["words"].strip():
        raise No("it has no dated yes of the owner with the words of that yes")
    if said > day(today):
        raise No(f"its yes is dated {said}, and today is {today}")
    if not last:
        raise No("it has no date after which it may not start")
    if day(today) > last:
        raise No(f"it could start until {last}, and today is {today}")
    if (last - said).days > MOST_DAYS:
        raise No(f"it runs {(last - said).days} days from its yes, and a yes is good for {MOST_DAYS}")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9/_.-]{0,99}", text("branch")):
        raise No("it does not name the branch of the machine it is for")
    if not re.fullmatch(SHA, text("commit")) or not re.fullmatch(SHA, text("rom_sha1")):
        raise No("it does not name its commit and its ROM by their full sha1")
    settings = job.get("settings")
    if not isinstance(settings, dict):
        raise No("it has no settings")
    for name, value in settings.items():
        if name not in RULES:
            raise No(f"it has a setting this check does not know: {name!r}")
        if not isinstance(value, str) or not re.fullmatch(RULES[name], value):
            raise No(f"its {name} is not a value {name} can have: {value!r}")
    for name in ("TYPES", "LEVELS", "STARTERS"):
        words = settings.get(name, "").split()
        if len(set(words)) != len(words):
            raise No(f"its {name} names one of them twice: {settings[name]!r}")
    missing = [name for name in REQUIRED if name not in settings]
    if missing:
        raise No(f"it leaves open what decides the cost of its games: {' '.join(missing)}")
    if type(job.get("games")) is not int or job["games"] != games(settings):
        raise No(f"it was authorized for {job.get('games')!r} games, and its settings start {games(settings)}")
    return settings


def this_checkout(job: dict) -> None:
    """No, unless this checkout's sources and ROM are the job's."""
    commit = job["commit"]
    branch = git("symbolic-ref", "--quiet", "--short", "HEAD").stdout.strip()
    if branch != job["branch"]:
        raise No(f"it is for the machine on the branch {job['branch']}, and this checkout is on {branch or 'no branch'}")
    if git("cat-file", "-e", f"{commit}^{{commit}}").returncode:
        raise No(f"this checkout does not have its commit {commit[:10]}")
    if git("diff", "--quiet", commit, "HEAD", "--", *SOURCES).returncode:
        raise No(f"the sources here ({', '.join(SOURCES[:4])} and this check) are not those of its commit {commit[:10]}")
    changed = git("status", "--porcelain", "--untracked-files=normal", "--", *SOURCES)
    if changed.returncode or changed.stdout.strip():
        first = changed.stdout.splitlines()[0][3:] if changed.stdout.strip() else "git status failed"
        raise No(f"the sources here have changes that are not committed ({first})")
    rom = REPO / "app/pokeemerald.gba"
    if not rom.is_file():
        raise No("there is no built ROM here")
    if hashlib.sha1(rom.read_bytes()).hexdigest() != job["rom_sha1"]:
        raise No("the ROM built here is not the job's ROM")


def authorized(job_id: str, today: str) -> dict:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", job_id):
        raise No("a job's name is letters, digits, '.', '_' and '-'")
    found = [job for job in jobs_on_dev() if job.get("id") == job_id]
    if len(found) != 1:
        raise No(f"`{BRANCH}` has {len(found)} jobs of that name in {FILE}")
    settings = settings_of(found[0], today)
    this_checkout(found[0])
    return settings


if __name__ == "__main__":
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    words = sys.argv[1:]
    if len(words) == 2 and words[0] == "play":
        try:
            settings = authorized(words[1], today)
        except No as why:
            print(f"no players for job {words[1]!r}: {why}")
            sys.exit(3)
        print("\n".join(f"{name}={settings[name]}" for name in RULES if name in settings))
    elif words == ["list"]:
        try:
            listed = jobs_on_dev()
        except No as why:
            sys.exit(f"{why}")
        for job in listed:
            try:
                settings_of(job, today)
                this_checkout(job)
                state = "could start here"
            except No as why:
                state = f"no: {why}"
            print(f"{job.get('id')}: {state}")
        print(f"{len(listed)} jobs in {FILE} on `{BRANCH}`")
    else:
        sys.exit(__doc__.split("\n\n")[1])
