"""Runs one job of the queue on this machine: checks it, takes its locks, runs its command, writes its record.

    python3 agents/orchestrator/run_job.py ID --slot N     on a pool machine: the queue as the branch `dev` has it on GitHub
    python3 agents/orchestrator/run_job.py ID --here       on the orchestrator's machine: this checkout's own queue

Nothing runs (exit 3, one line that says why) unless all of this holds:
- the queue has the job, and its entry is whole (scheduler.py, `fault`: its kind, where it runs, its state, its
  tries, its commit and ROM, and a command that is one its kind may run, to the last word);
- for a slot, it is assigned to that slot; here, it is a job for here that waits, and no other queued job runs here;
- it is not held: it has the owner's dated yes where it needs one, and the spending approval is recorded where it
  costs tokens (scheduler.py, `held`);
- the folders a game is made of, played with and checked with (SOURCES) are in this checkout exactly those of the
  job's commit, with nothing changed and nothing new in them, and the built ROM has the job's sha1; a file of the
  stored results that the command names (a simulator job's levels, shapes or options) is the commit's as well;
- this try of the job has no record here yet.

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
"""
import argparse
import hashlib
import json
import subprocess
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import job_auth  # noqa: E402
import locks  # noqa: E402
import scheduler  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
QUEUE = "agents/orchestrator/queue.json"
SOURCES = ["Makefile", "app", "tests", "agents/mcp", "agents/players", "agents/sim", "agents/config", "agents/orchestrator",
           "agents/tickets/ticket.py",  # every folder and file a job's command can run or read as a setting
           f":(exclude){QUEUE}", f":(exclude){job_auth.FILE}"]  # the two lists change while jobs run; they are read, not run
STILL_RUNNING_SECONDS = 60
REFUSED = 3
STATES = {0: "done", locks.LOCK_TIMEOUT: "lock-timeout", locks.TIMED_OUT: "timed-out"}


class No(Exception):
    """Why the job does not run."""


def queue_on_dev() -> dict:
    """The queue as `dev` has it on GitHub now."""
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
    return data


def this_checkout(job: dict) -> None:
    commit = job["commit"]
    if job_auth.git("cat-file", "-e", f"{commit}^{{commit}}").returncode:
        raise No(f"this checkout does not have the job's commit {commit[:10]}")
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
    this_checkout(job)
    return job


def folder_of(job: dict) -> Path:
    return REPO / (f"agents/results/rounds/{job['round']}/jobs/{job['id']}" if job.get("round") else f"agents/runs/jobs/{job['id']}")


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
    try:
        settings = conf.load(REPO / "agents/config/resources.yaml")
        if args.here:  # one writer of the queue at a time, from the read to the write: a second run of the job finds it running
            with scheduler.locked(local):
                queue = scheduler.Queue(scheduler.load(local), settings)
                job = dict(checked(queue, args.job, None, now))
                if (folder_of(job) / f"record-try{job['tries'] + 1}.json").exists():
                    raise No(f"try {job['tries'] + 1} of it already has a record here")
                queue.event("started", job["id"], now)
                local.write_text(json.dumps(queue.data, indent=1) + "\n")
        else:
            job = checked(scheduler.Queue(queue_on_dev(), settings), args.job, args.slot, now)
            if (folder_of(job) / f"record-try{job['tries'] + 1}.json").exists():
                raise No(f"try {job['tries'] + 1} of it already has a record here")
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
        print(f"job {args.job!r} does not run: {why}", file=sys.stderr)
        return REFUSED
    print(f"{record['job']}: {record['state']} after {record['minutes']} minutes, exit code {record['exit_code']}; the record is "
          f"{(folder_of(job) / ('record-try%d.json' % record['try'])).relative_to(REPO)}")
    return 0 if record["state"] == "done" else 1


if __name__ == "__main__":
    sys.exit(main())
