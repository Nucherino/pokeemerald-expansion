"""Runs one job of the queue on this machine: checks it, takes its locks, runs its command, writes its record.

    python3 agents/orchestrator/run_job.py ID --slot N     on a pool machine: the queue as the branch `dev` has it on GitHub
    python3 agents/orchestrator/run_job.py ID --here       on the orchestrator's machine: this checkout's own queue

On a pool machine `dev` alone decides what may run: the queue, and from agents/config/resources.yaml the sections
`spending` (the approval), `pool`, `job_kinds` (the kinds with their command patterns) and `retired_profiles` (DEVS),
all as one fetch holds them; a `dev` with no `retired_profiles` retires nothing, and one where it is anything but a
list of names runs nothing. `priorities`, the machine's own sections, and the locks a job takes with its time limit,
are this checkout's. With --here all of it is.

A kind of job says on which commit a slot may run it (`commit` in `job_kinds`, read from `dev`). `any`: every commit,
also one on its way to `dev`, as the checks need. `on dev`, and a kind without the setting or with another word: only a
commit that `dev`, as that same fetch brought it, holds, so that no result of a round is of a commit that did not reach
`dev`. A `dev` that cannot be fetched runs nothing of either sort. --here does not ask this.

Nothing runs (exit 3, one line that says why) unless all of this holds:
- the queue has the job, and its entry is whole (scheduler.py, `fault`: its kind, where it runs, its state, its
  tries, its commit and ROM, and a command that is one its kind may run, to the last word);
- for a slot, it is assigned to that slot; here, it is a job for here that waits, and no other queued job runs here;
- for a slot, unless its kind says `commit: any`, `dev` holds its commit;
- it is not held: it has the owner's dated yes where it needs one, and the spending approval is recorded where it
  costs tokens (scheduler.py, `held`);
- the folders a game is made of, played with and checked with (SOURCES) are in this checkout exactly those of the
  job's commit, with nothing changed and nothing new in them, and the built ROM has the job's sha1; a file of the
  stored results that the command names (a simulator job's levels, shapes or options) is the commit's as well;
- for a kind of job that says `reads: everything` in `job_kinds`, every tracked file is the job's commit's and nothing
  in the whole checkout is changed or new (whole_checkout says what is left out); another word there runs nothing;
- this try of the job has no record here yet;
- no run of the job is already under way on this machine. Such a second run writes nothing in the job's folder.

Then the command runs through locks.py (the kind's locks, its limit on waiting and on running). A job whose command
leaves programs running (the players: `detached` in its kind) lasts until those have ended; it is not recorded as
done before. Beside the record there is a file `still-running.json`, written again every minute while the job
lasts and removed when it ends. The record says how the job ended: its exit code and one of the states done,
failed, lock-timeout, timed-out. An exit code of 0 says the tool ended, not that its result is good: the
collection reads the tool's own files.

A players job (`fleet.sh play JOB=ID`) is also checked by job_auth.py, against the list of authorized jobs and the
spending approval on `dev`. None has been run through this script on a real machine: a full game lasts longer than
the two hours a cloud session's background command may last, and how a machine keeps this script alive that long
is not settled.

Where the record goes: agents/results/rounds/ROUND/jobs/ID/ when the job names its round, else agents/runs/jobs/ID/
(not in git). With --here the job's start and end are also written into this checkout's queue. With --slot the
queue is not written: the orchestrator records what happened (scheduler.py event) from the record a machine pushes.
When a job ran here and the queue does not take its end, one line says so and names the record (exit 1).
"""
import argparse
import contextlib
import fcntl
import hashlib
import json
import re
import subprocess
import sys
import threading
import time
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
REFUSED = 3
STATES = {0: "done", locks.LOCK_TIMEOUT: "lock-timeout", locks.TIMED_OUT: "timed-out"}


class No(Exception):
    """Why the job does not run."""


def on_dev() -> tuple[dict, dict]:
    """The queue as `dev` has it on GitHub now, and the sections DEVS of its settings, from the same fetch."""
    try:
        fetched = job_auth.git("fetch", "--quiet", "--no-tags", "origin", f"+refs/heads/{job_auth.BRANCH}:{job_auth.REF}")
    except subprocess.TimeoutExpired:
        raise No(f"`{job_auth.BRANCH}` could not be fetched in time, so nothing says what this machine is to run") from None
    shown = job_auth.git("show", f"{job_auth.REF}:{QUEUE}") if not fetched.returncode else fetched
    if fetched.returncode or shown.returncode:
        raise No(f"`{job_auth.BRANCH}` could not be fetched or has no {QUEUE}, so nothing says what this machine is to run")
    try:
        data = json.loads(shown.stdout)
        assert isinstance(data["jobs"], list) and all(isinstance(job, dict) for job in data["jobs"])
    except (ValueError, KeyError, TypeError, AssertionError, RecursionError):
        raise No(f"{QUEUE} on `{job_auth.BRANCH}` cannot be read as a queue") from None
    unread = f"{job_auth.RESOURCES} on `{job_auth.BRANCH}` cannot be read, so nothing says what may run here"
    try:
        shown = job_auth.git("show", f"{job_auth.REF}:{job_auth.RESOURCES}")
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
    return data, {**{name: settings.get(name) for name in DEVS}, "retired_profiles": retired}


def whole_checkout(commit: str, reads) -> None:
    """For a kind of job with the setting `reads`: No, unless every tracked file of the last commit here is as the job's
    commit has it and nothing is changed or new. Left out: the queue, the list of authorized jobs, and in the record
    folders the committed files that the job's commit does not have (the records of earlier jobs on this branch)."""
    if reads != "everything":
        raise No(f"its kind's setting `reads` is {reads!r}, and only `everything` is defined")
    paths = [".", f":(exclude){QUEUE}", f":(exclude){job_auth.FILE}"]
    differ = job_auth.git("diff", "--name-status", "--no-renames", commit, "HEAD", "--", *paths)
    first = next((path for how, path in (line.split("\t", 1) for line in differ.stdout.splitlines())
                  if how != "A" or not RECORDS.match(path)), None)
    if differ.returncode or first:
        raise No(f"the sources here are not those of the job's commit {commit[:10]} ({first or 'git diff failed'})")
    changed = job_auth.git("status", "--porcelain", "--untracked-files=all", "--", *paths)
    if changed.returncode or changed.stdout.strip():
        first = changed.stdout.splitlines()[0][3:] if changed.stdout.strip() else "git status failed"
        raise No(f"the sources here have changes that are not committed ({first})")


def this_checkout(job: dict, kind: dict) -> None:
    commit = job["commit"]
    if job_auth.git("cat-file", "-e", f"{commit}^{{commit}}").returncode:
        raise No(f"this checkout does not have the job's commit {commit[:10]}")
    if "reads" in kind:  # more than the comparison of SOURCES below, which every kind still passes
        whole_checkout(commit, kind["reads"])
    if job_auth.git("diff", "--quiet", commit, "HEAD", "--", *SOURCES).returncode:
        raise No(f"the sources here are not those of the job's commit {commit[:10]}")
    changed = job_auth.git("status", "--porcelain", "--untracked-files=normal", "--", *SOURCES)
    if changed.returncode or changed.stdout.strip():
        first = changed.stdout.splitlines()[0][3:] if changed.stdout.strip() else "git status failed"
        raise No(f"the sources here have changes that are not committed ({first})")
    command = job.get("command") or []
    for place, word in enumerate(command):  # what the command reads from the stored results (levels, shapes, options) is the commit's too
        if word.startswith("agents/results/") and (not place or command[place - 1] not in scheduler.WRITES) and (
                job_auth.git("ls-files", "--error-unmatch", "--", word).returncode or job_auth.git("diff", "--quiet", commit, "--", word).returncode):
            raise No(f"its command reads {word}, which is not here as the job's commit {commit[:10]} has it")
    rom = REPO / "app/pokeemerald.gba"
    if not rom.is_file():
        raise No("there is no built ROM here")
    if hashlib.sha1(rom.read_bytes()).hexdigest() != job["rom_sha1"]:
        raise No("the ROM built here is not the job's ROM")


def on_reviewed_commit(job: dict, kind: dict) -> None:
    """No, unless the job's kind says `commit: any` or `dev`, as on_dev() has just fetched it, holds the job's commit."""
    if kind.get("commit") == "any" or not job_auth.git("merge-base", "--is-ancestor", job["commit"], job_auth.REF).returncode:
        return
    only = f"and a {job['kind']} job runs only on one that it holds"
    if job_auth.git("rev-parse", "--is-shallow-repository").stdout.strip() == "true":  # git's no may be for want of history
        raise No(f"this checkout is shallow and does not show that `{job_auth.BRANCH}` holds its commit {job['commit'][:10]}, "
                 f"{only}: run `git fetch --unshallow origin`, then this again")
    raise No(f"`{job_auth.BRANCH}` does not hold its commit {job['commit'][:10]}, {only}")


def checked(queue: scheduler.Queue, job_id: str, slot: int | None, now: str) -> dict:
    """The job, or No with the first thing that is not as it must be."""
    try:
        job = queue.job(job_id)
    except scheduler.No as why:
        raise No(str(why)) from None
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


def run(job: dict, slot: int | None, clock=scheduler.now_text) -> dict:
    """Runs the checked job and returns its record, which is also written."""
    folder, attempt = folder_of(job), job["tries"] + 1
    record_file, alive_file = folder / f"record-try{attempt}.json", folder / "still-running.json"
    if record_file.exists():
        raise No(f"try {attempt} of it already has a record here ({record_file.relative_to(REPO)})")
    folder.mkdir(parents=True, exist_ok=True)
    record = {"job": job["id"], "kind": job["kind"], "try": attempt, "slot": slot if slot is not None else "here", "commit": job["commit"],
              "rom_sha1": job["rom_sha1"], "command": job["command"], "started": clock()}
    ended = threading.Event()

    def still_running() -> None:
        while True:
            alive_file.write_text(json.dumps({"job": job["id"], "try": attempt, "started": record["started"], "at": clock()}) + "\n")
            if ended.wait(STILL_RUNNING_SECONDS):
                return

    beat = threading.Thread(target=still_running, daemon=True)
    beat.start()
    try:
        code = locks.run(job["id"], job["kind"], job["command"], root=REPO)
    finally:
        ended.set()
        beat.join()
        alive_file.unlink(missing_ok=True)
    record.update(ended=clock(), exit_code=code, state=STATES.get(code, "failed"))
    record["minutes"] = round(scheduler.minutes(record["ended"], record["started"]), 1)
    record_file.write_text(json.dumps(record, indent=1) + "\n")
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
                    queue.event("started", job["id"], now)
                    local.write_text(json.dumps(queue.data, indent=1) + "\n")
            else:
                data, devs = on_dev()
                job = checked(scheduler.Queue(data, {**settings, **devs}), args.job, args.slot, now)
                on_reviewed_commit(job, devs["job_kinds"][job["kind"]])
                if job["kind"] not in (settings.get("job_kinds") or {}):  # the locks and the time limit are read here
                    raise No(f"this checkout's {job_auth.RESOURCES} has no kind {job['kind']}, so its locks cannot be taken")
                if (folder_of(job) / f"record-try{job['tries'] + 1}.json").exists():
                    raise No(f"try {job['tries'] + 1} of it already has a record here")
                claim.enter_context(only_run(job))
            record = run(job, None if args.here else args.slot)
            if args.here:  # read again: the queue may have had other changes while the command ran
                with scheduler.locked(local):
                    queue = scheduler.Queue(scheduler.load(local), settings)
                    if record["state"] == "done":
                        queue.event("done", job["id"], record["ended"])
                    else:
                        queue.event("failed", job["id"], record["ended"], reason=f"{record['state']}, exit code {record['exit_code']}")
                    local.write_text(json.dumps(queue.data, indent=1) + "\n")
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
