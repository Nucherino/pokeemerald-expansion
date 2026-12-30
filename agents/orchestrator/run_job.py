"""Runs one job of the queue on this machine: checks it, takes its locks, runs its command, writes its record.

    python3 agents/orchestrator/run_job.py ID --slot N     on a pool machine: the queue as the branch `dev` has it on GitHub
    python3 agents/orchestrator/run_job.py ID --here       on the orchestrator's machine: this checkout's own queue

On a pool machine `dev` alone decides what may run: the queue, and from agents/config/resources.yaml the sections
`spending` (the approval), `pool`, `job_kinds` (the kinds with their command patterns) and `retired_profiles` (DEVS),
all read from the one commit one fetch brought; a `dev` with no `retired_profiles` retires nothing, and one where it is
anything but a list of names runs nothing. `priorities` and the machine's own sections are this checkout's. A kind's
limits are `dev`'s too: the locks and the time limit are read from this checkout, so a job whose kind has other
`minutes`, `emulators`, `groups`, `retries` or `detached` here than on `dev` does not run on a slot. With --here all of the settings
are this checkout's and nothing is compared. Starts of this script in one repository take turns to fetch, and a fetch
that fails is tried once more after a short wait.

A kind of job says on which commit a slot may run it (`commit` in `job_kinds`, read from `dev`). `any`: every commit,
also one on its way to `dev`, as the checks need. `on dev`, and a kind without the setting or with another word: only a
commit that `dev`, as that same fetch brought it, holds, so that no result of a round is of a commit that did not reach
`dev`. A `dev` that cannot be fetched runs nothing of either sort. --here does not ask this.

Nothing runs (exit 3, one line that says why) unless all of this holds:
- the queue has the job, once, and its entry is whole (scheduler.py, `fault`: its kind, where it runs, its state, its
  tries, its commit and ROM, and a command that is one its kind may run, to the last word);
- its commit is a commit's id, not that of an annotated tag or another object;
- on a slot, its kind's limits are the same here as on `dev` (above);
- for a slot, it is assigned to that slot; here, it is a job for here that waits, and no other queued job runs here;
- for a slot, unless its kind says `commit: any`, `dev` holds its commit;
- it is not held: it has the owner's dated yes where it needs one, and the spending approval is recorded where it
  costs tokens (scheduler.py, `held`);
- the folders a game is made of, played with and checked with (SOURCES) are in this checkout exactly those of the
  job's commit, with nothing changed and nothing new in them, and the built ROM has the job's sha1; a file of the
  stored results that the command names (a simulator job's levels, shapes or options) is the commit's as well; none
  of these files is marked assume-unchanged or skip-worktree, which would hide a change of it;
- for a kind of job that says `reads: everything` in `job_kinds`, every tracked file is the job's commit's and nothing
  in the whole checkout is changed or new (whole_checkout says what is left out); another word there runs nothing. Before
  that, this try's own record-tryN.json.part, which a run that was cut off may leave (next line), is taken away: that one
  file, and only when it is a plain file, no link and reached through none, that git shows as new;
- this try of the job has no record here yet, and one can be kept: the record's place is no link, git tracks no file under
  the name record-tryN.json.part, and a file of that name can be made and written beside the record's place. A job whose
  record cannot be kept would run again for the same line;
- each file that its `builds_on` names (a top-up's earlier results) is here, is no link and is reached through none, has
  the sha1 the job names (of the file as stored, packed or not), is the commit's, is unpacked where it is packed (.gz)
  and has the first one's header line; beside it lies the simulator's settings file (the same name, ending .json),
  held by the job's commit in the same way, readable, of the job's ROM and agreeing with the other named ones in what
  sim.py compares (SETTINGS); and what an earlier try left under the job's --out and its settings file begins with
  these;
- a top-up's command asks for sim.py's controlled mode (below);
- no run of the job is already under way on this machine. Such a second run writes nothing in the job's folder.

Replace refs (`git replace`) are ignored by this script's own git calls. Not held: a checkout whose remote, refs,
index, ignore rules or git settings were changed on purpose in another way, and a job whose commit has an older copy of
this script, since the machine runs the copy of the job's commit.

A top-up (`builds_on`) finds its earlier rows where its command writes: before the start they are written under the
name of its --out, in the job's own folder, the header once and then the rows of each file in the order named, so that
sim.py does not fight again what they hold, and beside them the first file's settings file, under the name sim.py
gives the job's own. A packed result's settings file has the name the plain one's had (sim.py writes no packed file).
The named files are only read. What an earlier try left under these two names is kept when it begins with these rows
and these runs, so a retry has each row once and keeps what that try fought. The record has the job's `builds_on`: a
file with such a record holds rows of earlier runs. A row that two named files both hold is written twice: to tell
that two rows are one fight takes the simulator's key. The scripts of agents/sim/calibration/ count such a fight
once; bands.py, fit.py, floor.py, gym_level.py and rival_shift.py read no row of the controlled mode, the only one
a top-up runs in.

A top-up runs in the controlled mode only: the last `--mode` of its command is `--mode controlled`, in these two words,
and it names no `--config`, whose saved runs bring their own mode. As the last word for the mode, or anywhere for
`--config`, another spelling that sim.py may take (an abbreviation, `--mode=...`) is not read and refuses the job. Only
in that mode does sim.py compare the job's own settings with the copied file's: it stops the job where they differ,
before it fights, and the job has then started and ends as failed. In the played mode, which a command that names none
gets, it compares nothing and would put rows fought under other settings beside the earlier ones. Of the job's own
settings only the ROM is held here.

Then the command runs through locks.py (the kind's locks, its limit on waiting and on running). A job whose command
leaves programs running (the players: `detached` in its kind) lasts until those have ended; it is not recorded as
done before. Beside the record there is a file `still-running.json`, written again every minute while the job
lasts and removed when it ends. The record says how the job ended: its exit code and one of the states done,
failed, lock-timeout, timed-out. An exit code of 0 says the tool ended, not that its result is good: the
collection reads the tool's own files. The record of a try that ended as done also says which files the tool
left: `results`, the size and sha1 of each file the command names after --out and --summary, and of the settings
file sim.py writes beside its --out (the same name, ending .json), as they are when the record is written. Only a
plain file of the job's own folder is read; one that is not there or cannot be read is not listed. A command that
names no file gives no `results`.

A players job (`fleet.sh play JOB=ID`) is also checked by job_auth.py, against the list of authorized jobs and the
spending approval on `dev`. None has been run through this script on a real machine: a full game lasts longer than
the two hours a cloud session's background command may last, and how a machine keeps this script alive that long
is not settled.

Where the record goes: agents/results/rounds/ROUND/jobs/ID/ when the job names its round, else agents/runs/jobs/ID/
(not in git). With --here the job's start and end are also written into this checkout's queue. With --slot the
queue is not written: the orchestrator records what happened (scheduler.py event) from the record a machine pushes.
When a job ran here and the queue does not take its end, one line says so and names the record (exit 1). A record
that cannot be written is one line too (exit 1): whether the command ran (it did not where the locks were not had
in time, or it could not be started), and which file could not be written; the queue is then not told that the job
ended.
"""
import argparse
import contextlib
import fcntl
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import job_auth  # noqa: E402
import locks  # noqa: E402
import scheduler  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
QUEUE = "agents/orchestrator/queue.json"
DEVS = ("spending", "pool", "job_kinds", "retired_profiles")  # the sections of the settings that a pool machine takes from `dev`
SOURCES = ["Makefile", "app", "tests", "agents/mcp", "agents/players", "agents/sim", "agents/config", "agents/orchestrator",
           "agents/tickets/ticket.py",  # every folder and file a job's command can run or read as a setting
           f":(exclude){QUEUE}", f":(exclude){job_auth.FILE}"]  # the two lists change while jobs run; they are read, not run
RECORDS = re.compile(r"agents/(results/rounds/[^/]+/jobs|runs/jobs)/")  # where folder_of() puts a job's record
STILL_RUNNING_SECONDS = 60
FETCH_AGAIN_SECONDS = 2  # a fetch that failed (another git may have been writing the ref) is tried once more, after this
LIMITS = ("minutes", "emulators", "groups", "retries", "detached")  # what of a job's kind must be `dev`'s on a slot
REFUSED = 3
SIM = "agents/sim/sim.py"  # it also writes a settings file beside its --out, which its command does not name
# What sim.py hashes into a run's `config`, and `config` is all it compares before it goes on with a result
# (agents/sim/sim.py: settings_of() makes them, save_run() stops a controlled run under another one). Not imported: it
# loads the emulators' helpers. test_run_job.py reads its text and fails when its settings are others than these.
SETTINGS = ("mode", "seed", "skill", "healed", "teams", "replay", "after_loss", "levels", "levers", "rom", "save", "shapes",
            "emulator", "scripts")
STATES = {0: "done", locks.LOCK_TIMEOUT: "lock-timeout", locks.TIMED_OUT: "timed-out"}


class No(Exception):
    """Why the job does not run."""


class Unwritten(Exception):
    """A job's record could not be written: the record, its file, why, and whether the command was started."""


def git(*words: str) -> subprocess.CompletedProcess:
    """job_auth's git, with replace refs ignored: `git replace` shows one object in the place of another."""
    return job_auth.git("--no-replace-objects", *words)


@contextlib.contextmanager
def one_fetch():
    """Starts in one repository, its worktrees included, take turns: two fetches at once race for one ref and one of
    them fails. The lock is on git's own folder, so no file is made; the holder's git calls have their time limit."""
    handle = os.open(REPO / git("rev-parse", "--git-common-dir").stdout.strip(), os.O_RDONLY)
    try:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield
    finally:
        os.close(handle)


def on_dev() -> tuple[dict, dict, str]:
    """The queue as `dev` has it on GitHub now, the sections DEVS of its settings, and the id of the one commit both
    were read from: the ref is asked once, so that nothing that moves it can mix two states of `dev`."""
    words = ("fetch", "--quiet", "--no-tags", "origin", f"+refs/heads/{job_auth.BRANCH}:{job_auth.REF}")
    with one_fetch():
        try:
            fetched = git(*words)
            if fetched.returncode:
                time.sleep(FETCH_AGAIN_SECONDS)
                fetched = git(*words)
        except subprocess.TimeoutExpired:
            raise No(f"`{job_auth.BRANCH}` could not be fetched in time, so nothing says what this machine is to run") from None
        if fetched.returncode:
            raise No(f"`{job_auth.BRANCH}` could not be fetched (tried twice), so nothing says what this machine is to run")
        dev = git("rev-parse", "--verify", "--quiet", f"{job_auth.REF}^{{commit}}").stdout.strip()
    shown = git("show", f"{dev}:{QUEUE}") if dev else None
    if shown is None or shown.returncode:
        raise No(f"`{job_auth.BRANCH}` could not be fetched or has no {QUEUE}, so nothing says what this machine is to run "
                 "(the fetch went through: the file is not there)")
    try:
        data = json.loads(shown.stdout)
        assert isinstance(data["jobs"], list) and all(isinstance(job, dict) for job in data["jobs"])
    except (ValueError, KeyError, TypeError, AssertionError, RecursionError):
        raise No(f"{QUEUE} on `{job_auth.BRANCH}` cannot be read as a queue") from None
    unread = f"{job_auth.RESOURCES} on `{job_auth.BRANCH}` cannot be read, so nothing says what may run here"
    try:
        shown = git("show", f"{dev}:{job_auth.RESOURCES}")
        if shown.returncode:
            raise No(f"`{job_auth.BRANCH}` has no {job_auth.RESOURCES}, so nothing says what may run here")
        settings = conf.loads(shown.stdout, job_auth.RESOURCES)
        assert isinstance(settings, dict)
    except (ValueError, TypeError, AssertionError, RecursionError, subprocess.TimeoutExpired):
        raise No(unread) from None
    # retired_profiles may be left out, as scheduler.py reads it; without one of the others nothing runs. scheduler.py
    # checks the shape of the others and goes through this one as it is, so a text or a mapping would retire nothing
    retired = settings.get("retired_profiles", [])
    if not isinstance(retired, list) or not all(isinstance(name, str) for name in retired):
        raise No(f"{job_auth.RESOURCES} on `{job_auth.BRANCH}`: retired_profiles is not a list of names")
    return data, {**{name: settings.get(name) for name in DEVS}, "retired_profiles": retired}, dev


def same_limits(name: str, here, devs: dict) -> None:
    """No, unless the job's kind as this checkout has it, which the locks and the time limit are read from, has `dev`'s
    limits. Nothing is taken over from `dev`: the run is refused."""
    if not isinstance(here, dict):
        raise No(f"this checkout's {job_auth.RESOURCES} has no kind {name}, so its locks cannot be taken")
    for limit in LIMITS:
        mine, theirs = (sorted(value, key=str) if isinstance(value, list) else value for value in (here.get(limit), devs.get(limit)))
        if mine != theirs:  # the order of the groups says nothing, so both are sorted
            raise No(f"its kind {name} has `{limit}` {mine!r} in this checkout's {job_auth.RESOURCES} and {theirs!r} on "
                     f"`{job_auth.BRANCH}`, and on a slot a kind's limits are `{job_auth.BRANCH}`'s")


def not_hidden(*paths: str) -> None:
    """No, when git is told not to look at one of these files: status and diff would then not show its change."""
    listed = git("ls-files", "-v", "--", *paths)
    first = next((line[2:] for line in listed.stdout.splitlines() if line[0] == "S" or line[0].islower()), None)
    if listed.returncode or first:
        raise No(f"git is told not to look at a file here ({first or 'git ls-files failed'}: assume-unchanged or "
                 "skip-worktree), so a change of it would not be seen")


def whole_checkout(commit: str, reads, alive: str) -> None:
    """For a kind of job with the setting `reads`: No, unless every tracked file of the last commit here is as the job's
    commit has it and nothing is changed or new. Left out: the queue, the list of authorized jobs, and in the record
    folders the committed files that the job's commit does not have (the records of earlier jobs on this branch).
    Not seen, because git does not show them: a new file that git ignores (a .gitignore, .git/info/exclude,
    core.excludesFile), a new empty folder, and a changed mode where core.fileMode is false.
    `alive`: the job's own still-running.json, which the line names for what it is."""
    if reads != "everything":
        raise No(f"its kind's setting `reads` is {reads!r}, and only `everything` is defined")
    paths = [".", f":(exclude){QUEUE}", f":(exclude){job_auth.FILE}"]
    differ = git("diff", "--name-status", "--no-renames", commit, "HEAD", "--", *paths)
    first = next((path for how, path in (line.split("\t", 1) for line in differ.stdout.splitlines())
                  if how != "A" or not RECORDS.match(path)), None)
    if differ.returncode or first:
        raise No(f"the sources here are not those of the job's commit {commit[:10]} ({first or 'git diff failed'})")
    changed = git("status", "--porcelain", "--untracked-files=all", "--", *paths)
    if any(line[3:] == alive for line in changed.stdout.splitlines()):  # a second start of a job that names a round sees it
        raise No(f"a run of it is under way on this machine, or was cut off: {alive} is there")
    if changed.returncode or changed.stdout.strip():
        first = changed.stdout.splitlines()[0][3:] if changed.stdout.strip() else "git status failed"
        raise No(f"the sources here have changes that are not committed ({first})")
    not_hidden(*paths)


def this_checkout(job: dict, kind: dict) -> None:
    commit = job["commit"]
    # asked first: a tree's or a file's id, or a tag of a tree, would else read as a commit that is not here. git peels a
    # tag of a commit, so everything below would pass on the commit it names
    if other := scheduler.not_a_commit(commit):
        raise No(other)
    if git("cat-file", "-e", f"{commit}^{{commit}}").returncode:
        raise No(f"this checkout does not have the job's commit {commit[:10]}")
    if "reads" in kind:  # more than the comparison of SOURCES below, which every kind still passes
        remove_left_probe(job)
        whole_checkout(commit, kind["reads"], f"{folder_of(job).relative_to(REPO)}/still-running.json")
    if git("diff", "--quiet", commit, "HEAD", "--", *SOURCES).returncode:
        raise No(f"the sources here are not those of the job's commit {commit[:10]}")
    changed = git("status", "--porcelain", "--untracked-files=normal", "--", *SOURCES)
    if changed.returncode or changed.stdout.strip():
        first = changed.stdout.splitlines()[0][3:] if changed.stdout.strip() else "git status failed"
        raise No(f"the sources here have changes that are not committed ({first})")
    not_hidden(*SOURCES)
    command = job.get("command") or []
    for place, word in enumerate(command):  # what the command reads from the stored results (levels, shapes, options) is the commit's too
        if word.startswith("agents/results/") and (not place or command[place - 1] not in scheduler.WRITES) and (
                git("ls-files", "--error-unmatch", "--", word).returncode or git("diff", "--quiet", commit, "--", word).returncode):
            raise No(f"its command reads {word}, which is not here as the job's commit {commit[:10]} has it")
        if word.startswith("agents/results/"):
            not_hidden(word)
    rom = REPO / "app/pokeemerald.gba"
    if not rom.is_file():
        raise No("there is no built ROM here")
    if hashlib.sha1(rom.read_bytes()).hexdigest() != job["rom_sha1"]:
        raise No("the ROM built here is not the job's ROM")


def on_reviewed_commit(job: dict, kind: dict, dev: str) -> None:
    """No, unless the job's kind says `commit: any` or `dev`, the commit on_dev() has just read, holds the job's commit."""
    if kind.get("commit") == "any" or not git("merge-base", "--is-ancestor", job["commit"], dev).returncode:
        return
    only = f"and a {job['kind']} job runs only on one that it holds"
    if git("rev-parse", "--is-shallow-repository").stdout.strip() == "true":  # git's no may be for want of history
        raise No(f"this checkout is shallow and does not show that `{job_auth.BRANCH}` holds its commit {job['commit'][:10]}, "
                 f"{only}: run `git fetch --unshallow origin`, then this again")
    raise No(f"`{job_auth.BRANCH}` does not hold its commit {job['commit'][:10]}, {only}")


def checked(queue: scheduler.Queue, job_id: str, slot: int | None, now: str) -> dict:
    """The job, or No with the first thing that is not as it must be."""
    try:
        job = queue.job(job_id)
    except scheduler.No as why:
        raise No(str(why)) from None
    if sum(isinstance(other, dict) and other.get("id") == job_id for other in queue.data["jobs"]) > 1:
        raise No("the queue has more than one entry with its id, and which one is meant cannot be told")
    if queue.fault(job):
        raise No(f"the queue's entry is not whole: {queue.fault(job)}")
    if slot is not None and (job.get("where") != "pool" or job.get("state") != "assigned" or job.get("slot") != slot):
        raise No(f"it is not assigned to slot {slot} (it is {job.get('state')}" + (f", slot {job['slot']})" if job.get("slot") else ")"))
    if slot is None and (job.get("where") != "here" or job.get("state") != "waiting"):
        raise No(f"it is not a job that waits to run here (it is {job.get('state')}, for {job.get('where')})")
    if queue.held(job, now):
        raise No(queue.held(job, now))
    if not job["command"]:
        raise No("it is a session's own work and has no command to run")
    this_checkout(job, queue.kind(job))
    return job


def folder_of(job: dict) -> Path:
    return REPO / (f"agents/results/rounds/{job['round']}/jobs/{job['id']}" if job.get("round") else f"agents/runs/jobs/{job['id']}")


def linked(path: Path) -> bool:
    """Whether the file, or a folder of this checkout that it is reached through, is a link."""
    return any(part.is_symlink() for part in (path, *path.parents) if part != REPO and part.is_relative_to(REPO))


def held_file(job: dict, name: str, this: str, sha1: str = "") -> bytes:
    """The bytes of a file a top-up builds on: No, unless it is a plain file here, no link and reached through none, has
    `sha1` where one is given, and is as the job's commit has it. `this` begins the line that says so."""
    path = REPO / name
    if linked(path):
        raise No(f"{this} is a link or is reached through one")
    if not path.is_file():
        raise No(f"{this} is not here as a file")
    data = path.read_bytes()
    found = hashlib.sha1(data).hexdigest()
    if sha1 and found != sha1:
        raise No(f"it builds on {name}, whose sha1 (of the file as stored, packed or not) is {found[:10]} here and not the {sha1[:10]} the job names")
    if git("ls-files", "--error-unmatch", "--", name).returncode or git("diff", "--quiet", job["commit"], "--", name).returncode:
        raise No(f"{this} is not here as the job's commit {job['commit'][:10]} has it")
    not_hidden(name)
    return data


def runs_of(data: bytes, this: str) -> list[dict]:
    """The runs of a settings file as sim.py writes it; No for one that cannot be read as that."""
    try:
        runs = json.loads(data)["runs"]
        assert isinstance(runs, list) and runs
        assert all(isinstance(run["settings"], dict) and isinstance(run["config"], str) and isinstance(run["run"], str) for run in runs)
    except (ValueError, KeyError, TypeError, AssertionError, RecursionError):
        raise No(f"{this} cannot be read as the simulator's settings file") from None
    return runs


def other_settings(run: dict, first: dict) -> str:
    """What sim.py compares and `run` has other than `first`, by name; '' when they agree."""
    differ = [f"`{key}`" for key in SETTINGS if run["settings"].get(key) != first["settings"].get(key)]
    return ", ".join(differ) or ("`config`" if run["config"] != first["config"] else "")


def earlier_rows(job: dict) -> tuple[bytes, bytes] | None:
    """What a top-up builds on: the header line and the rows of its files in the order named, and the first one's settings
    file; None for a job without `builds_on`; No when one of them is not as it must be. The files are only read, and
    nothing is written."""
    if "builds_on" not in job:
        return None
    text, header, settings, first_run, first_named = b"", None, b"", None, ""
    for name, sha1 in job["builds_on"]:
        this = f"it builds on {name}, which"
        data = held_file(job, name, this, sha1)
        if name.endswith(".gz"):
            try:
                data = gzip.decompress(data)
            except (OSError, EOFError, zlib.error):
                raise No(f"{this} cannot be unpacked as gzip") from None
        first, _, rows = data.partition(b"\n")
        if not first.strip():
            raise No(f"{this} has no header line")
        if header is None:
            header, rows = first.rstrip(b"\r"), data  # the first file as it is, its header with it
        elif first.rstrip(b"\r") != header:
            raise No(f"it builds on {name}, whose columns are not those of the first file it names: one file cannot hold both")
        text += rows if not rows or rows.endswith(b"\n") else rows + b"\r\n"  # the next row must not join the last one

        beside = re.sub(r"[.]csv([.]gz)?$", ".json", name)
        its = f"it builds on {name}, whose settings file {beside}"
        stored = held_file(job, beside, its)
        for run in runs_of(stored, its):
            if (rom := run["settings"].get("rom")) != job["rom_sha1"]:
                raise No(f"{its} has the `rom` {str(rom)[:10]!r} and the job's ROM is {job['rom_sha1'][:10]}: rows of another game are not topped up")
            if first_run is None:
                settings, first_run, first_named = stored, run, beside
            elif differ := other_settings(run, first_run):
                raise No(f"{its} has a run with another {differ} than the first run of {first_named}: one file holds one setting")
    return text, settings


def put_earlier(job: dict, earlier: tuple[bytes, bytes] | None) -> None:
    """Writes earlier_rows() before the start: the rows under the name of the command's --out, in the job's own folder,
    and the settings file beside them, where sim.py looks for it. What an earlier try left there and begins with them is
    kept; anything else, or a link, is No, and then neither is written and what is there is left as it is. A write that
    fails by itself (a full disk) refuses the job too: the settings file, written first, may then be there, and a later
    try keeps it."""
    if earlier is None:
        return
    rows, settings = earlier
    command = job["command"]
    out = REPO / command[max(place for place, word in enumerate(command[:-1]) if word == "--out") + 1]  # sim.py takes the last one
    beside = Path(os.path.splitext(out)[0] + ".json")  # sim.py's own name for it
    name = out.relative_to(REPO)
    if linked(out):
        raise No(f"its --out {name} is a link or is reached through one, so the rows it builds on are not written there")
    if out.exists() and not (out.is_file() and out.read_bytes().startswith(rows)):
        raise No(f"its --out {name} is there already and does not begin with the rows it builds on: it is left as it is")
    if linked(beside):
        raise No(f"the settings file {beside.relative_to(REPO)} of its --out is a link or is reached through one")
    if beside.exists():
        this = f"the settings file {beside.relative_to(REPO)} of its --out is there already and"
        if not beside.is_file():
            raise No(f"{this} is not a file: it is left as it is")
        left, named = runs_of(beside.read_bytes(), this), runs_of(settings, this)
        if left[:len(named)] != named:
            raise No(f"{this} does not begin with the runs of the one it builds on: it is left as it is")
        for run in left[len(named):]:  # sim.py adds the runs of each try
            if differ := other_settings(run, named[0]):
                raise No(f"{this} has a run with another {differ} than the rows it builds on: it is left as it is")
    # read as strictly as argparse could: --m and --c begin no other option of sim.py than --mode and --config
    mode = max((place for place, word in enumerate(command) if word.startswith("--m")), default=len(command))
    if command[mode:mode + 2] != ["--mode", "controlled"] or any(word.startswith("--c") for word in command):
        raise No("it has `builds_on` and its command does not ask for `--mode controlled` (as its last `--mode`, with no `--config`): "
                 "a top-up runs in the controlled mode only, for in no other does sim.py stop rows of other settings from being mixed")
    out.parent.mkdir(parents=True, exist_ok=True)
    for path, data in ((beside, settings), (out, rows)):
        if not path.exists():
            part = path.with_name(f"{path.name}.part")  # moved into place whole: a copy that was cut off leaves no half a file
            part.unlink(missing_ok=True)
            with open(part, "xb") as file:
                file.write(data)
            os.replace(part, path)


def probe_of(job: dict) -> Path:
    """The file record_can_be_kept() makes, and takes away again, beside the place of this try's record."""
    return folder_of(job) / f"record-try{job['tries'] + 1}.json.part"


def remove_left_probe(job: dict) -> None:
    """Takes away what a run of this try that was cut off in record_can_be_kept() left, so that whole_checkout() does
    not refuse the job for it: that one file, and only a plain one, no link and reached through none, that git shows as
    new and as nothing else."""
    probe = probe_of(job)
    name = probe.relative_to(REPO).as_posix()
    if linked(probe) or not probe.is_file():
        return
    if git("status", "--porcelain", "--untracked-files=all", "--", name).stdout.splitlines() == [f"?? {name}"]:
        with contextlib.suppress(OSError):  # what stays, whole_checkout() names
            probe.unlink()


def record_can_be_kept(job: dict) -> None:
    """No, unless the record of this try can be written where it goes: without it the same line would run the command
    again. A file is made and written beside the record's place and taken away, so that nothing is left behind."""
    record = folder_of(job) / f"record-try{job['tries'] + 1}.json"
    this = f"its record {record.relative_to(REPO)}"
    if record.is_symlink():
        raise No(f"{this} is a link, so it cannot be kept")
    probe = probe_of(job)
    name = probe.relative_to(REPO).as_posix()
    tracked = git("ls-files", "--", name)
    if tracked.returncode or tracked.stdout:  # it would be taken away below
        raise No(f"{this} cannot be kept: git tracks a file at {name}, or does not say")
    try:
        record.parent.mkdir(parents=True, exist_ok=True)
        probe.unlink(missing_ok=True)  # what a run that was cut off left
        try:
            with open(probe, "x") as file:
                file.write("{}\n")  # a full disk lets a file be made and not written
        finally:
            probe.unlink(missing_ok=True)
    except OSError as why:
        raise No(f"{this} cannot be kept: {why}") from None


@contextlib.contextmanager
def only_run(job: dict):
    """No, when a run of the job is under way on this machine; otherwise none other starts until this one is left. A run
    holds a file's lock from before it writes anything, also while it waits for the job's locks. The holders of those
    locks say what a run that was killed left behind; past its limit that is for the locks to stop and take over."""
    running = No("it already runs on this machine")
    folder = locks.folder()
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"job-{job['id']}.lock", "w") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise running from None
        held = locks.Locks(REPO)
        try:
            with held.guarded():
                holders = held.read()
        except locks.LocksDamaged as damaged:
            raise No(f"no locks: {damaged}") from None
        for h in holders:
            over = locks.started(h["pid"]) != h["started"] and h.get("until") is not None and time.time() > h["until"]
            if h["job"] == job["id"] and locks.alive(h) and not over:
                raise running
        yield


def results_of(job: dict) -> list[dict] | None:
    """The record's `results`: path, size and sha1 of each file the command names after --out and --summary, and of the
    settings file beside sim.py's --out. Only a plain file of the job's own folder is read, no link and reached through
    none; one that is not there or cannot be read is left out. None for a command that names no file."""
    command = job["command"]
    named = [word for option, word in zip(command, command[1:]) if option in scheduler.WRITES]
    if not named:
        return None
    if any(os.path.normpath(word) == SIM for word in command):
        named += [os.path.splitext(word)[0] + ".json" for option, word in zip(command, command[1:]) if option == "--out"]
    found = []
    for word in dict.fromkeys(named):
        path = REPO / word
        with contextlib.suppress(OSError, ValueError):  # the command has ended: nothing here may cost its record
            if path.parent == folder_of(job) and not linked(path) and path.is_file():
                data = path.read_bytes()
                found.append({"path": word, "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()})
    return found


@contextlib.contextmanager
def noting_starts():
    """A list that gets an entry when locks.run has started a command: it binds the session of a command it has
    started to the job's locks, and binds nothing where it started none."""
    began, bind = [], locks.Locks.bind

    def noted(held, job: str, session: int, until: float | None = None) -> None:
        began.append(session)
        bind(held, job, session, until)

    locks.Locks.bind = noted
    try:
        yield began
    finally:
        locks.Locks.bind = bind


def run(job: dict, slot: int | None, clock=scheduler.now_text) -> dict:
    """Runs the checked job and returns its record, which is also written."""
    folder, attempt = folder_of(job), job["tries"] + 1
    record_file, alive_file = folder / f"record-try{attempt}.json", folder / "still-running.json"
    if record_file.exists():
        raise No(f"try {attempt} of it already has a record here ({record_file.relative_to(REPO)})")
    folder.mkdir(parents=True, exist_ok=True)
    record = {"job": job["id"], "kind": job["kind"], "try": attempt, "slot": slot if slot is not None else "here", "commit": job["commit"],
              "rom_sha1": job["rom_sha1"], "command": job["command"], "started": clock()}
    if "builds_on" in job:  # its --out file holds rows of earlier runs: these files'
        record["builds_on"] = job["builds_on"]
    ended = threading.Event()

    def still_running() -> None:
        while True:
            with contextlib.suppress(OSError):  # a folder that cannot be written is told by the record, at the end
                alive_file.write_text(json.dumps({"job": job["id"], "try": attempt, "started": record["started"], "at": clock()}) + "\n")
            if ended.wait(STILL_RUNNING_SECONDS):
                return

    beat = threading.Thread(target=still_running, daemon=True)
    beat.start()
    try:
        with noting_starts() as began:
            code = locks.run(job["id"], job["kind"], job["command"], root=REPO)
    finally:
        ended.set()
        beat.join()
        with contextlib.suppress(OSError):  # it must not take the place of the record's own line
            alive_file.unlink(missing_ok=True)
    record.update(ended=clock(), exit_code=code, state=STATES.get(code, "failed"))
    record["minutes"] = round(scheduler.minutes(record["ended"], record["started"]), 1)
    if record["state"] == "done" and (left := results_of(job)) is not None:
        record["results"] = left
    try:
        record_file.write_text(json.dumps(record, indent=1) + "\n")
    except OSError as why:  # a command may end with one of locks.run's own codes: then it was started
        raise Unwritten(record, record_file.relative_to(REPO), why, bool(began) or code not in (locks.LOCK_TIMEOUT, 2, 127)) from None
    return record


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("job")
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--slot", type=int)
    where.add_argument("--here", action="store_true")
    args = parser.parse_args(arguments)
    now, local = scheduler.now_text(), REPO / QUEUE
    record = None
    try:
        settings = conf.load(REPO / "agents/config/resources.yaml")
        with contextlib.ExitStack() as claim:  # the job is this run's from before its first file to its last word
            if args.here:  # one writer of the queue at a time, from the read to the write: a second run of the job finds it running
                with scheduler.locked(local):
                    queue = scheduler.Queue(scheduler.load(local), settings)
                    job = dict(checked(queue, args.job, None, now))
                    if (folder_of(job) / f"record-try{job['tries'] + 1}.json").exists():
                        raise No(f"try {job['tries'] + 1} of it already has a record here")
                    claim.enter_context(only_run(job))
                    earlier = earlier_rows(job)  # read before the queue says it runs, written only once it may
                    queue.event("started", job["id"], now)
                    put_earlier(job, earlier)
                    record_can_be_kept(job)
                    local.write_text(json.dumps(queue.data, indent=1) + "\n")
            else:
                data, devs, dev = on_dev()
                job = checked(scheduler.Queue(data, {**settings, **devs}), args.job, args.slot, now)
                on_reviewed_commit(job, devs["job_kinds"][job["kind"]], dev)
                kinds = settings.get("job_kinds")  # the locks and the time limit are read here
                same_limits(job["kind"], kinds.get(job["kind"]) if isinstance(kinds, dict) else None, devs["job_kinds"][job["kind"]])
                if (folder_of(job) / f"record-try{job['tries'] + 1}.json").exists():
                    raise No(f"try {job['tries'] + 1} of it already has a record here")
                claim.enter_context(only_run(job))
                put_earlier(job, earlier_rows(job))
                record_can_be_kept(job)
            record = run(job, None if args.here else args.slot)
            if args.here:  # read again: the queue may have had other changes while the command ran
                with scheduler.locked(local):
                    queue = scheduler.Queue(scheduler.load(local), settings)
                    if record["state"] == "done":
                        queue.event("done", job["id"], record["ended"])
                    else:
                        queue.event("failed", job["id"], record["ended"], reason=f"{record['state']}, exit code {record['exit_code']}")
                    local.write_text(json.dumps(queue.data, indent=1) + "\n")
    except Unwritten as lost:
        ran, path, why, started = lost.args
        how = f"({ran['state']}, exit code {ran['exit_code']})"
        said = f"ran {how}, but its record" if started else f"did not run its command {how}, and its record"
        print(f"job {args.job!r} {said} {path} could not be written: {why}"
              + ("; the queue still has it as running" if args.here else ""), file=sys.stderr)
        return 1
    except (No, scheduler.No, conf.ConfError, OSError, ValueError, KeyError, TypeError) as why:
        if record is None:
            print(f"job {args.job!r} does not run: {why}", file=sys.stderr)
            return REFUSED
        print(f"job {args.job!r} ran ({record['state']}, exit code {record['exit_code']}) and its record is "
              f"{(folder_of(job) / ('record-try%d.json' % record['try'])).relative_to(REPO)}, but the queue did not take that it ended: {why}",
              file=sys.stderr)
        return 1
    print(f"{record['job']}: {record['state']} after {record['minutes']} minutes, exit code {record['exit_code']}; the record is "
          f"{(folder_of(job) / ('record-try%d.json' % record['try'])).relative_to(REPO)}")
    return 0 if record["state"] == "done" else 1


if __name__ == "__main__":
    sys.exit(main())
