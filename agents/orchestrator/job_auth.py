"""May this machine start the players of a job? `agents/players/fleet.sh play JOB=ID` asks here first.

    python3 agents/orchestrator/job_auth.py play ID     the job's settings as NAME=value lines, or one line that says why not (exit 3)
    python3 agents/orchestrator/job_auth.py list        the jobs `dev` has, and for each whether it could start here

The play line starts paid players. The project's settings (`.claude/settings.json`) let no command run without a
question, but a session whose own mode does not ask can still run the line, so this check stays the gate. What the line
starts is not in its words. It is a job in agents/orchestrator/authorized_jobs.json as the branch `dev` has it on
GitHub. The file is fetched from there each time; this checkout's own copy of the list is not read. A job starts
players only when all of this holds:

- the branch `dev` records the owner's spending approval in agents/config/resources.yaml, in full: `approved: true`,
  its day (not after today), the owner's words, how the allowance was checked, and the marks at which to stop and
  ask. Read from `dev` as GitHub has it, like the list; this checkout's own copy of that file is not read;
- that approval covers, at this moment, both kinds of job that start players (PLAY_KINDS): it names them in
  `covers.kinds`, and its `covers.until` has not passed; or the job names a `round`, and the entry of
  `spending.rounds` for that round names both, and its `until` has not passed. A job that names a round is covered by
  that round's entry alone, one that names none by `covers` alone. An approval without `covers` covers nothing;
- it is of kind `play`, in state `authorized`, with the owner's yes: its date (not after today) and its words;
- beside those words stands the `digest` that `scheduler.py authorize` wrote: of the job's id, settings, games,
  commit, ROM, branch, last day, round and the yes itself (DIGESTED). An entry without one, or changed in any of
  these since, starts nothing: a change asks for a new yes and a new `authorize`;
- where the queue on `dev` has a players' job of this id that is not withdrawn, both name the same round, or none;
- today (UTC) is not after its `expires`, which is at most MOST_DAYS after the yes;
- this checkout is on the job's `branch`. That ties a job to a branch's name, not to a machine: a second clone
  on a branch of that name starts it too. Started again where its games are, it resumes them by their names. On a
  machine that was replaced and has not put its games back first (`backup.py restore`), the launcher starts nothing
  where the checkout holds a saved game of theirs; a game it holds none of is played from the start, a second time;
- the folders a game is made of and played with, and this file (SOURCES), are in this checkout exactly those of
  the job's commit, as git sees it, with nothing changed and nothing new in them;
- the built ROM has the job's sha1;
- every setting has a name and a value this file knows (RULES), with no type, temper or starter twice, the settings
  that decide what a game costs are all there (REQUIRED), among them until when sessions start (STOP_AT, a moment,
  0 written out for games that run to their end) and how many thousand weighted tokens one game may use
  (GAME_KTOKENS: no further session starts once they are used, so a game can end over it by its last session), and
  types x tempers x starters is the number of games the job was authorized for;
- it asks for no more games at once (J) than a kind of job that starts players (PLAY_KINDS) counts emulators, by
  `dev`'s settings: the queue would start another job beside the games above the count.

A job may also name END_BADGE, 1 to 8: the number of Badges at which its games end. A job that names none plays to the
Hall of Fame. STOP_AT is a moment, not a Badge. This file checks the form of END_BADGE only: it does not read it in the
words of the owner's yes, which name it by the orchestrator's care.

By rule only the orchestrator writes that list, on the owner's word (`scheduler.py authorize`, which refuses
without the recorded spending approval), and pushes it to `dev`. Whoever can push to `dev` can write a job and the
spending approval: that is what GitHub's branch rules are for, and they are the owner's setting (decision D3).

What this is, and is not. It keeps the play line from starting players by mistake or outside a plan: with the
scripts as they are, nothing but an authorized job starts. It is not a lock against a session that changes the
checkout, and the digest is no signature: whoever writes the list can write a new one. The play line runs whatever
`fleet.sh` the checkout holds, so a session that may write files without a question can change that script or this
one, hide a change from git, or point `origin` elsewhere. And `playthrough.py` and `batch.sh` still start players
for whoever runs them by hand. What holds those is the session's permission mode and who may start sessions at all,
not this file.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
FILE = "agents/orchestrator/authorized_jobs.json"
QUEUE = "agents/orchestrator/queue.json"  # read from `dev` for one thing: the round of the job that starts this one
BRANCH = "dev"  # fixed on purpose: not an option and not read from the environment
REF = "refs/job-auth/dev"  # where the fetched copy is kept, apart from every branch
RESOURCES = "agents/config/resources.yaml"
SOURCES = ["app", "agents/mcp", "agents/players", "agents/sim", "agents/orchestrator/job_auth.py", "agents/orchestrator/conf.py"]
MOST_DAYS = 7  # a yes is good for a week at most
PLAY_KINDS = ("targeted-play", "fleet-share")  # the kinds of job that start players: a play line may be either
BUILD_KINDS = ("ticket-build",)  # the kinds of job that are a builder's machine: covered by spending.builders alone, in one pool with the checks
SIM = "agents/sim/sim.py"  # the simulator, as a kind's command names it
PLAYERS = "agents/players/"  # its scripts start players, but for FLEET_CHECK
FLEET_CHECK = ["agents/players/fleet.sh", "check"]
NO_END = "no end day"  # what spending.covers.until may say in place of a moment
ROUND = r"[a-z0-9][a-z0-9._-]{0,31}"  # a round's name, in a job and in spending.rounds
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
    "STOP_AT": r"0|[1-9][0-9]{9}",  # seconds since 1970, or 0: no moment, the games run to their end. Said either way
    # the Badges at which the games end. Not in REQUIRED, and no 9 (the launcher's "to the Hall of Fame"): naming none says it
    "END_BADGE": r"[1-8]",
    # 1 to 20000: about twice the dearest game of rounds 1 to 4 (9,442 in agents/results/playthrough_runs.csv); more bounds nothing
    "GAME_KTOKENS": r"[1-9][0-9]{0,3}|1[0-9]{4}|20000",
    "HOLD_FIVE": r"0(?:\.[0-9]{1,2})?|1(?:\.0{1,2})?",
    "HOLD_WEEK": r"0(?:\.[0-9]{1,2})?|1(?:\.0{1,2})?",
    "TRAVEL": r"flyer|explorer|mixed",
    "INTERVIEW": r"[01]",
}
REQUIRED = ["TYPES", "TAG", "MODEL", "EFFORT", "LEVELS", "STARTERS", "J", "STOP_AT", "GAME_KTOKENS", "HOLD_FIVE", "HOLD_WEEK", "TRAVEL",
            "INTERVIEW"]
# What the owner's yes is tied to (digest_of). `kind` and `state` are left out: each has one value that runs.
DIGESTED = (
    "id",         # a yes copied to another entry does not fit it
    "owner_yes",  # the words the owner said and their day; the digest itself is left out
    "settings",   # every setting of the play line: types, model, effort, bounds, END_BADGE, games at once
    "games",      # how many games the yes was for
    "commit",     # the code the games are played with
    "rom_sha1",   # the game that is played
    "branch",     # the machine
    "expires",    # the last day it may start
    "round",      # which entry of spending.rounds pays for it (none: null)
)
SHA = r"[0-9a-f]{40}"
DATE = r"20\d\d-\d\d-\d\d"
TIME = DATE + r"T\d\d:\d\d:\d\dZ"


class No(Exception):
    """Why a job starts nothing."""


def git(*command: str, timeout: int = 120) -> subprocess.CompletedProcess:
    # git's settings from the environment could send the fetch elsewhere or show another index: only these are kept
    kept = ("GIT_SSL_CAINFO", "GIT_ASKPASS", "GIT_TERMINAL_PROMPT")
    plain = {name: value for name, value in os.environ.items() if not name.startswith("GIT_") or name in kept}
    return subprocess.run(["git", "-C", str(REPO), *command], capture_output=True, text=True, timeout=timeout, env=plain)


def dated_yes(yes, today: str) -> bool:
    """A day up to today and the owner's words."""
    return (isinstance(yes, dict) and day(yes.get("date")) is not None and yes["date"] <= today[:10]
            and isinstance(yes.get("words"), str) and bool(yes["words"].strip()))


def moment_of(text) -> datetime.datetime | None:
    """The moment a text like 2026-12-31T19:00:00Z names, or None."""
    try:
        return datetime.datetime.fromisoformat(text[:-1] + "+00:00") if isinstance(text, str) and re.fullmatch(TIME, text) else None
    except ValueError:
        return None


def needs_own_yes(name: str, kind: dict) -> bool:
    """Whether every job of the kind needs the owner's own yes for it: a simulator's job (the idle kind too), a job
    that starts players (PLAY_KINDS) and a job with model sessions. Every other kind is a script-only check, which the
    spending approval covers as a whole. A simulator's kind runs emulators, and either holds the simulator's run
    folders alone or runs SIM itself: `build` and `fleet-check` hold the group `sim` beside others, so that no
    simulation runs beside them, and are checks. A builder's machine (`builds`) runs model sessions and is the one
    exception: the owner gave it a standing yes, which spending.builders records."""
    if name in PLAY_KINDS or (kind.get("needs_model") is not False and not builds(name, kind)):
        return True
    return simulates(kind) and kind.get("emulators") != 0


def builds(name: str, kind) -> bool:
    """Whether the kind is a builder's machine and nothing else: named in BUILD_KINDS, a session's own work with no
    command, no emulators, no run folders and nothing left running. One that could start the simulator or players by
    its own settings is none, whatever its name."""
    return (name in BUILD_KINDS and isinstance(kind, dict) and kind.get("needs_model") is True and kind.get("commands") == []
            and kind.get("emulators") == 0 and kind.get("groups") == [] and not kind.get("detached") and kind.get("priority") != "idle-simulator")


def simulates(kind: dict) -> bool:
    """Whether the kind holds the simulator's run folders alone or runs SIM, however its command spells the path."""
    return kind.get("groups") == ["sim"] or any(os.path.normpath(word) == SIM for entry in kind.get("commands") or [] for word in entry["start"])


def endless(name: str, kind) -> bool:
    """Whether the spending approval may cover the kind with no end day: a script-only check (needs_own_yes says no),
    and, stricter than that, by its own settings no idle work, no simulator's kind even without emulators, nothing
    that starts players or leaves programs running, and not a session's own work (a kind without commands)."""
    if not isinstance(kind, dict) or needs_own_yes(name, kind) or simulates(kind) or not kind.get("commands"):
        return False
    starts = [[os.path.normpath(word) for word in entry["start"]] for entry in kind["commands"]]
    plays = any(word.startswith(PLAYERS) for start in starts if start[:2] != FLEET_CHECK for word in start)
    return not plays and not kind.get("detached") and kind.get("groups") != ["players"] and kind.get("priority") != "idle-simulator"


def covers_fault(covers, job_kinds, known: bool = True) -> str:
    """'' when spending.covers is whole: kinds of job (with `known`, each one of `job_kinds`), a number of pool slots, and
    a last moment or the words NO_END. The words stand only beside kinds that are all in `job_kinds` and `endless`."""
    job_kinds = job_kinds if isinstance(job_kinds, dict) else {}
    if not isinstance(covers, dict):
        return "the spending approval does not say what it covers (spending.covers), so it covers nothing"
    kinds = covers.get("kinds")
    if not isinstance(kinds, list) or not kinds or not all(isinstance(kind, str) for kind in kinds):
        return "the spending approval names no kinds of job (spending.covers.kinds)"
    unknown = [kind for kind in kinds if (known or covers.get("until") == NO_END) and kind not in job_kinds]
    if unknown:
        return f"the spending approval covers a kind of job that job_kinds does not have: {unknown[0]} (spending.covers.kinds)"
    if type(covers.get("machines")) is not int or covers["machines"] < 1:
        return "the spending approval has no number of machines at once (spending.covers.machines)"
    if covers.get("until") == NO_END:
        paid = [kind for kind in kinds if not endless(kind, job_kinds[kind])]
        return f"the spending approval has no end day and covers {paid[0]}, which is not a script-only check (spending.covers.until)" if paid else ""
    if moment_of(covers.get("until")) is None:
        return f"the spending approval has no last moment like 2026-12-31T19:00:00Z, nor the words `{NO_END}` (spending.covers.until)"
    return ""


def rounds_fault(spending: dict, job_kinds, slots, today: str = "9999-12-31") -> str:
    """'' when spending.rounds is left out or whole: a list with one entry for each paid round the owner said yes to.
    An entry has its `round`, `kinds` that `covers` does not name, `machines` (1 to the pool's `slots`), `until` (a moment,
    never NO_END) and the owner's yes: its day, up to `today`, and its words."""
    rounds = spending.get("rounds")
    if rounds is None:
        return ""
    if not isinstance(rounds, list):
        return "the paid rounds of the spending approval are not a list (spending.rounds)"
    job_kinds = job_kinds if isinstance(job_kinds, dict) else {}
    covers = spending.get("covers")
    covered, seen = covers.get("kinds") if isinstance(covers, dict) else None, []
    for place, entry in enumerate(rounds, 1):
        name = entry.get("round") if isinstance(entry, dict) else None
        if not isinstance(name, str) or not re.fullmatch(ROUND, name):
            return f"entry {place} of the spending approval's paid rounds names no round (spending.rounds)"
        its = f"the spending approval's entry for the round {name}"
        if name in seen:
            return f"the spending approval has two entries for the round {name} (spending.rounds)"
        seen.append(name)
        kinds = entry.get("kinds")
        if not isinstance(kinds, list) or not kinds or not all(isinstance(kind, str) for kind in kinds):
            return f"{its} names no kinds of job (spending.rounds)"
        if unknown := [kind for kind in kinds if kind not in job_kinds]:
            return f"{its} names a kind of job that job_kinds does not have: {unknown[0]} (spending.rounds)"
        if built := [kind for kind in kinds if kind in BUILD_KINDS]:
            return f"{its} names {built[0]}, and a builder's machine is counted with the checks' alone (spending.builders)"
        if twice := [kind for kind in kinds if kind in (covered or [])]:
            return f"{its} names {twice[0]}, which spending.covers names too (spending.rounds)"
        if type(slots) is not int or type(entry.get("machines")) is not int or not 1 <= entry["machines"] <= slots:
            return f"{its} has no number of machines at once from 1 to the pool's {slots} (spending.rounds, pool.slots)"
        if moment_of(entry.get("until")) is None:
            return f"{its} has no last moment like 2026-12-31T19:00:00Z (spending.rounds)"
        if not dated_yes({"date": entry.get("approved_on"), "words": entry.get("owner_words")}, today):
            return f"{its} has no day and no words of the owner (approved_on, owner_words in spending.rounds)"
    return ""


def builders_fault(spending: dict, job_kinds) -> str:
    """'' when spending.builders is left out or whole: the owner's standing yes for builders' machines. It has `kinds`
    (each one `builds`, none that `covers` names too), `machines`, `until` (a moment or NO_END) and the owner's yes: its
    day and its words. Whether that day has come is asked for a builder's job alone (spending_fault)."""
    entry = spending.get("builders")
    if entry is None:
        return ""
    its = "the spending approval's entry for builders"
    if not isinstance(entry, dict):
        return f"{its} is not a list of settings (spending.builders)"
    kinds, job_kinds = entry.get("kinds"), job_kinds if isinstance(job_kinds, dict) else {}
    if not isinstance(kinds, list) or not kinds or not all(isinstance(kind, str) for kind in kinds):
        return f"{its} names no kinds of job (spending.builders.kinds)"
    if other := [kind for kind in kinds if not builds(kind, job_kinds.get(kind))]:
        return f"{its} names {other[0]}, which is not a builder's machine (spending.builders.kinds)"
    covers = spending.get("covers")
    if twice := [kind for kind in kinds if kind in ((covers.get("kinds") if isinstance(covers, dict) else None) or [])]:
        return f"{its} names {twice[0]}, which spending.covers names too (spending.builders.kinds)"
    if type(entry.get("machines")) is not int or entry["machines"] < 1:
        return f"{its} has no number of machines at once (spending.builders.machines)"
    if entry.get("until") != NO_END and moment_of(entry.get("until")) is None:
        return f"{its} has no last moment like 2026-12-31T19:00:00Z, nor the words `{NO_END}` (spending.builders.until)"
    if not dated_yes({"date": entry.get("approved_on"), "words": entry.get("owner_words")}, "9999-12-31"):
        return f"{its} has no day and no words of the owner (approved_on, owner_words in spending.builders)"
    return ""


def one_pool(spending: dict) -> list[dict]:
    """The parts of a whole spending approval whose slots are counted together: the checks' and the builders'."""
    return [part for part in (spending["covers"], spending.get("builders")) if part is not None]


def part_of(spending: dict, kind, round_id) -> dict | None:
    """The part of a whole spending approval that a job of this kind and round falls under, its last moment aside:
    `covers` when it names the kind, or `builders`, whatever the round; else the entry of `rounds` for the round that
    names it."""
    if kind in spending["covers"]["kinds"]:
        return spending["covers"]
    if kind in (spending.get("builders") or {}).get("kinds", []):
        return spending["builders"]
    return next((entry for entry in spending.get("rounds") or [] if entry["round"] == round_id and kind in entry["kinds"]), None)


def spending_fault(settings, kind: str, when: datetime.datetime, round_id=None) -> str:
    """'' when the owner's spending approval is recorded in full and covers a job of this kind and round at this moment;
    otherwise what is missing, or what of the job is outside it. How many machines it covers is the queue's to count."""
    s = settings.get("spending") if isinstance(settings, dict) else None
    if not isinstance(s, dict) or s.get("approved") is not True:
        return f"no spending approval is recorded in {RESOURCES} (spending.approved is not true)"
    when = when.astimezone(datetime.timezone.utc)
    if not dated_yes({"date": s.get("approved_on"), "words": s.get("owner_words")}, when.strftime("%Y-%m-%d")):
        return "the spending approval has no day and no words of the owner (spending.approved_on, spending.owner_words)"
    if not isinstance(s.get("allowance_checked"), str) or not s["allowance_checked"].strip():
        return "the spending approval does not say how the allowance was checked (spending.allowance_checked)"
    if not isinstance(s.get("marks"), list) or not s["marks"] or not all(type(mark) is int and mark > 0 for mark in s["marks"]):
        return "the spending approval has no marks at which to stop and ask (spending.marks)"
    covers, job_kinds, pool = s.get("covers"), settings.get("job_kinds"), settings.get("pool")
    if why := covers_fault(covers, job_kinds, known=False):
        return why
    if why := rounds_fault(s, job_kinds, pool.get("slots") if isinstance(pool, dict) else None, when.strftime("%Y-%m-%d")):
        return why
    if why := builders_fault(s, job_kinds):
        return why
    part = part_of(s, kind, round_id)
    if part is None and kind in BUILD_KINDS:
        return f"the spending approval does not cover {kind} jobs: it has no entry for builders' machines that names them (spending.builders)"
    if part is None:
        looked = "this one names no round" if round_id is None else f"no entry covers {kind} jobs of the round {str(round_id)[:40]}"
        return (f"the spending approval does not cover {kind} jobs: it covers {', '.join(covers['kinds'])} (spending.covers.kinds); "
                f"any other job needs an entry for its round, and {looked} (spending.rounds)")
    if part is s.get("builders") and part["approved_on"] > when.strftime("%Y-%m-%d"):
        return f"the owner's yes for builders' machines is of {part['approved_on']}, and it is {when:%Y-%m-%d} (spending.builders.approved_on)"
    if part["until"] != NO_END and when > moment_of(part["until"]):
        what, where = (("jobs", "spending.covers.until") if part is covers else ("builders' machines", "spending.builders.until") if part is s.get("builders")
                       else (f"the round {round_id}", "spending.rounds"))
        return f"the spending approval covers {what} until {part['until']}, and it is {when:%Y-%m-%dT%H:%M:%SZ} ({where})"
    return ""


def play_fault(settings, when: datetime.datetime, round_id=None) -> str:
    """'' when the spending approval covers players at this moment: every kind of job that starts them. A play job that
    names a round is covered by that round's entry of spending.rounds and by nothing else."""
    for kind in PLAY_KINDS:
        if why := spending_fault(settings, kind, when, round_id):
            return why
        if round_id is not None and part_of(settings["spending"], kind, round_id) is settings["spending"]["covers"]:
            return f"the job names a round, and no entry covers {kind} jobs of the round {str(round_id)[:40]} (spending.rounds)"
    return ""


def spending_on_dev(when: datetime.datetime, round_id=None) -> dict:
    """The settings as `dev` has them. No, unless `dev` (as fetched just before, by jobs_on_dev) records a spending
    approval that covers players now, those of the job's round when it names one."""
    shown = git("show", f"{REF}:{RESOURCES}")
    if shown.returncode:
        raise No(f"`{BRANCH}` has no {RESOURCES}, so no spending approval is recorded")
    try:
        resources = conf.loads(shown.stdout, RESOURCES)
        why = play_fault(resources, when, round_id)
    except (ValueError, TypeError, RecursionError, AttributeError, KeyError):
        raise No(f"{RESOURCES} on `{BRANCH}` cannot be read, so no spending approval is recorded") from None
    if why:
        raise No(f"on `{BRANCH}`, {why}")
    return resources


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


def until_fault(yes: dict, required: bool) -> str:
    """'' when the yes's `until`, the last day it is good for, is a day from the yes's own date to MOST_DAYS after it.
    A yes without one is at fault only where it is `required`."""
    until = yes.get("until")
    if until is None:
        return "its owner_yes has no `until`, the last day it is good for (like 2026-12-31)" if required else ""
    said, last = day(yes.get("date")), day(until)
    if not last:
        return f"the `until` of its owner_yes is not a day like 2026-12-31: {str(until)[:40]!r}"
    if not said or last < said:
        return f"the `until` of its owner_yes, {last}, is before the day of the yes"
    if (last - said).days > MOST_DAYS:
        return f"its owner_yes runs {(last - said).days} days, until {last}, and a yes is good for {MOST_DAYS} at most"
    return ""


def digest_of(job: dict) -> str:
    """The sha256, in hex, of the job's DIGESTED fields as JSON: keys sorted, no space, UTF-8."""
    named = {key: job.get(key) for key in DIGESTED}
    if isinstance(named["owner_yes"], dict):
        named["owner_yes"] = {key: value for key, value in named["owner_yes"].items() if key != "digest"}
    text = json.dumps(named, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(text.encode("utf-8", "surrogatepass")).hexdigest()  # half a pair in the words is no crash


def digest_fault(job: dict) -> str:
    """'' when the job is still the one the owner's yes was given for."""
    yes = job.get("owner_yes")
    given = yes.get("digest") if isinstance(yes, dict) else None
    if given is None:
        return "its owner_yes has no digest of its settings: `scheduler.py authorize` writes one, on the owner's yes"
    if given != digest_of(job):
        return ("its settings no longer fit the owner's yes (the digest in its owner_yes is not theirs): "
                "any change asks for a new yes and a new `scheduler.py authorize`")
    return ""


def round_fault(listed: dict, queued: dict) -> str:
    """'' unless the queue's job and the authorized job it starts name different rounds: the play line would ask for
    the spending approval of one round, and the queue would count the slot under the other."""
    if listed.get("round") == queued.get("round"):
        return ""
    ours, theirs = (f"the round {str(job['round'])[:40]}" if job.get("round") is not None else "no round" for job in (queued, listed))
    return f"the queue's job names {ours} and its authorized job names {theirs}: the two must name the same round"


def queued_fault(listed: dict) -> str:
    """round_fault against the players' job of this id in the queue as `dev` has it (fetched by jobs_on_dev). A queue
    that is not there or cannot be read has no such job: run_job.py starts nothing from it."""
    try:
        shown = git("show", f"{REF}:{QUEUE}")  # git's text is decoded here: a file that is not UTF-8 is a ValueError
        queued = [] if shown.returncode else json.loads(shown.stdout)["jobs"]
        mine = [job for job in queued if isinstance(job, dict) and job.get("id") == listed.get("id") and job.get("kind") in PLAY_KINDS
                and job.get("state") != "withdrawn"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return ""
    return next((why for job in mine if (why := round_fault(listed, job))), "")


def settings_of(job: dict, today: str, resources=None) -> dict:
    """The job's settings, or No with the first thing that is not as it must be. `resources`: the settings of
    RESOURCES, whose emulator counts hold J; where they name no count, RULES alone does."""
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
    kinds = resources.get("job_kinds") if isinstance(resources, dict) else None
    for name in PLAY_KINDS:  # the play line may be either kind, so each count holds
        kind = kinds.get(name) if isinstance(kinds, dict) else None
        counted = kind.get("emulators") if isinstance(kind, dict) else None
        if type(counted) is int and int(settings["J"]) > counted:
            raise No(f"its J asks for {settings['J']} games at once, and a {name} job counts {counted} emulators (job_kinds in {RESOURCES})")
    if why := digest_fault(job):  # last, so that a setting that is wrong in itself is named
        raise No(why)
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


def authorized(job_id: str, when: datetime.datetime) -> dict:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", job_id):
        raise No("a job's name is letters, digits, '.', '_' and '-'")
    found = [job for job in jobs_on_dev() if job.get("id") == job_id]
    resources = spending_on_dev(when, found[0].get("round") if len(found) == 1 else None)
    if len(found) != 1:
        raise No(f"`{BRANCH}` has {len(found)} jobs of that name in {FILE}")
    settings = settings_of(found[0], when.strftime("%Y-%m-%d"), resources)
    if why := queued_fault(found[0]):
        raise No(why)
    this_checkout(found[0])
    return settings


if __name__ == "__main__":
    now = datetime.datetime.now(datetime.timezone.utc)
    today = now.strftime("%Y-%m-%d")
    words = sys.argv[1:]
    if len(words) == 2 and words[0] == "play":
        try:
            settings = authorized(words[1], now)
        except No as why:
            print(f"no players for job {words[1]!r}: {why}")
            sys.exit(3)
        print("\n".join(f"{name}={settings[name]}" for name in RULES if name in settings))
    elif words == ["list"]:
        try:
            listed = jobs_on_dev()
        except No as why:
            sys.exit(f"{why}")
        try:
            spending_on_dev(now)
        except No as why:
            print(f"no job that names no round could start: {why}")
        for job in listed:
            try:
                if why := digest_fault(job):  # first: said whatever else keeps the job from starting
                    raise No(why)
                settings_of(job, today, spending_on_dev(now, job.get("round")))
                if why := queued_fault(job):
                    raise No(why)
                this_checkout(job)
                state = "could start here"
            except No as why:
                state = f"no: {why}"
            print(f"{job.get('id')}: {state}")
        print(f"{len(listed)} jobs in {FILE} on `{BRANCH}`")
    else:
        sys.exit(__doc__.split("\n\n")[1])
