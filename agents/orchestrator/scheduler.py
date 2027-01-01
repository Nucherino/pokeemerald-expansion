"""The queue of jobs for this machine and the pool of cloud slots. It decides and records. It starts nothing.

    python3 agents/orchestrator/scheduler.py status
    python3 agents/orchestrator/scheduler.py add PLAN.json            jobs into the queue; a job that may not be queued refuses the whole file
    python3 agents/orchestrator/scheduler.py plan --dry-run [--now T] which waiting job would go where now, what is held and why; writes nothing
    python3 agents/orchestrator/scheduler.py plan [--now T]           the same, and records each job it gives a slot as assigned
    python3 agents/orchestrator/scheduler.py event started|heartbeat|done|failed|slot-lost --job ID [--at T] [--reason WHY] [--session-ended] [--record FILE]
    python3 agents/orchestrator/scheduler.py event withdrawn --job ID --reason TEXT [--at T] [--session-ended]   takes a job out of the queue for good
    python3 agents/orchestrator/scheduler.py replay FILE              a made-up queue and a made-up day, with a made-up clock: prints every decision, writes nothing
    python3 agents/orchestrator/scheduler.py authorize ID --branch B --date D --words "..." --expires E [--round ROUND] NAME=value ...
                                                                      a play job for `fleet.sh play JOB=ID`, written into authorized_jobs.json
                                                                      with a digest of it: a change afterwards asks for a new yes (job_auth.py)

Nothing here starts a session, a machine or a tool, and nothing here runs by itself: `plan` prints orders, and the
orchestrator's session carries them out and records what happened with `event`. While no session of the
orchestrator is awake, nothing is planned and nothing is noticed. The queue is agents/orchestrator/queue.json; a
machine reads it as the branch `dev` has it on GitHub (run_job.py), so an order reaches a machine only once the
orchestrator has pushed it there.

What the queue keeps to (agents/config/resources.yaml has the numbers). Every rule is checked when a job is added
AND again each time the queue is planned or a job is started. An entry changed by hand is judged like a new one;
what the script cannot see is a hand that sets a running job's state to done or withdrawn:
- `retired_profiles` in the settings is a list of names, or left out; anything else is a fault of the settings, and
  the queue is not read with them (status, add, plan, event, replay);
- a kind of job has only the keys that a script reads (KIND_KEYS), its `commit` is `any` or `on dev` and its `reads`
  is `everything`, each where it has one; anything else is a fault of the settings (settings_fault), and the queue is
  not read with them (the same words of this command line). run_job.py does not ask it this: a machine goes by what
  it reads itself. `authorize` reads no queue and asks only what the play line asks (job_auth.py);
- a job whose history is not a list is held, and no event of it is recorded (`started`, `heartbeat`, `done`,
  `failed`, `slot-lost`, `withdrawn`): it is put right by hand;
- the reason of `failed`, `slot-lost` and `withdrawn` is one line of printable text; in one that was written into the
  file by hand, `status` and a plan print what does not print as its escape;
- a job's commit is a commit's own id: a job whose id names another object this repository has, such as an
  annotated tag, is held, for a slot or for this machine, whatever its kind says of commits. run_job.py refuses it
  on any machine;
- an entry that is not whole (its kind, where it runs, its state, its tries, its commit and ROM, its command), two
  entries with one id, and two entries that hold one slot are reported as INVALID and never planned; and while
  such an entry says it is assigned or running, or its state cannot be read, it may hold a slot or this machine,
  so nothing else is given one until it is put right;
- the order of priorities, the owner's seven and then the idle simulator work; inside one priority, first come;
- no job is taken from a slot once it has one, and simulation never takes the first `test_slots` slots; on this
  machine one queued job runs at a time, in the same order, so a test is not ordered beside a simulation;
- every job that does not run here, every job with model sessions and every simulator job needs the owner's dated
  yes, and one that does not run here or has model sessions also the recorded spending approval; without them it
  is held, with the reason, and never planned;
- `add` writes into the entry's `owner_yes` a `digest` of the job the yes was given for: the sha256, in hex, of
  the JSON text of its kind, where, command, commit, rom_sha1, round, builds_on (an absent one as null) and the
  yes's `until`, keys sorted, with no space, in ASCII (digest_of). `add` refuses a yes that already holds another
  digest. A job whose digest is not the entry's is held. Some kinds need the owner's own yes for each job
  (job_auth.needs_own_yes: a simulator's job, a job that starts players, a job with model sessions but for a builder's
  machine): a yes of such a job without a digest is held too. A yes of any other kind, a script-only check or a
  builder's machine, without one is taken as it is;
- a yes has a last day, `until`: of an own-yes kind it must be given, of the others it may be. It is a day from
  the yes's own date to job_auth.MOST_DAYS after it, and from the first moment after it (UTC) the job is held;
- a yes in the queue is the orchestrator's record of the owner's words: the script cannot know who said them. The
  digest catches an entry that was changed afterwards; a hand that writes a new digest as well, or takes the
  digest of a script-only check away, is not stopped by it;
- the spending approval has two parts (job_auth.py, `spending_fault`). `covers` names kinds of job, a number of pool
  slots at once and a last moment, or the words `no end day`, which are a fault of the settings unless every kind it
  names is a script-only check (job_auth.endless). `rounds` is a list with one entry for each paid round: its name,
  kinds that `covers` does not name, its own number of slots, its own last moment, and the owner's dated yes. A job
  of a kind in `covers` falls under `covers`, whatever its round; any other falls under the entry that names its round
  and its kind, and without one it is held. So is one slot more than its part allows, and a job planned or started
  after its part's last moment, with the limit. An entry that is not whole is a fault of the settings. An approval
  without `covers` covers nothing. A job that runs already is not stopped by it;
- beside the two stands `builders`: the owner's standing yes for builders' machines (job_auth.builds: the kind
  `ticket-build`, a session's own work), with its kinds, its number of slots, its last moment or `no end day`, and the
  owner's dated yes. Such a job runs on a slot alone, and no entry of `rounds` may name its kind;
- a part's slots in use are those held by jobs that fall under it: a round's do not count for the checks, nor theirs
  for a round. The checks' and the builders' are one pool: each job of either counts the slots of both, against the
  smaller of the two numbers. A slot whose job falls under no part, or whose entry is not whole, counts for every part;
- a job for a slot whose kind does not say `commit: any` is held unless `dev` holds its commit: an ancestor of
  refs/remotes/origin/dev, GitHub's `dev` as this checkout last fetched or pushed it (that ref by its whole name: no
  branch or tag of the name stands in for it. The local branch may hold merges that no machine can see; this script
  runs no fetch, though in a partial clone git itself fetches a commit
  it lacks when asked about it). Without that ref, without the commit, or in a shallow
  clone that does not show it, the job is held too, and the line says which. `add` takes such a job, held, and it
  is planned once `dev` holds the commit. run_job.py asks again on the machine. A job for this machine is not
  asked, as `run_job.py --here` does not ask. `replay` has no repository to ask: it plans every job as if `dev`
  held its commit;
- idle simulator work: only when `idle_simulator_allowed` is true, on at most `idle_simulator_slots` slots, after
  everything else that waits has been placed;
- the same work is queued once: a job with the key of another (compared without case and spaces), or with the
  kind, command, commit and ROM of another, is refused unless it says it is a repeat on purpose. The key is what
  the planner names the work by (a simulator share's is made by sim_jobs.py from the planner's line, without -j and
  the result files, with the commit and the ROM); the script does not compute it. A retired tuning profile is refused;
- a command must start, word for word, as one of its kind's commands, and all its other words must match that
  command's pattern as a whole: a goal, an option or a path the pattern does not name is refused. What the pattern
  does name is allowed, so a pattern is as safe as it is narrow. A simulator job writes its two result files into
  its own folder of its round (agents/results/rounds/ROUND/jobs/ID/) and nowhere else, and reads levels, shapes
  and an earlier run's options only from CSV and JSON files under agents/results and agents/sim. A players job's
  `JOB=` is its entry's own id, and where this checkout's list of authorized jobs has a job of that id, both name the
  same round (job_auth.round_fault; the play line asks the same of `dev`'s queue and list);
- a top-up names the earlier result files it builds on: `builds_on`, a list of pairs, each a file and its sha1 (of the
  file as it is stored, packed or not). Only a simulator job has it, and only .csv and .csv.gz files under its own
  round's folder, outside the job's own, each named once. run_job.py checks the files themselves and puts their rows
  under the job's --out before the start. Two jobs that build on other contents are not the same work, and the same
  rows stored packed (.gz) and plain are the same contents: a packed file is read as the job's commit has it, and
  counts by its stored sha1 alone where this repository cannot show it;
- `add` reads each named file from the job's commit in this repository and refuses the job when the commit does not
  hold it with that sha1, or this repository cannot show it. `add` alone asks this: a plan and a start do not, and
  `replay` has no repository to ask;
- a pool job that misses two "still running" files, runs longer than its kind's minutes, or is not started half an
  hour after it got its slot is reported, not touched; a failed or lost job goes back in the queue once per retry,
  and after that it is stopped and the plan asks for a ticket. An own-yes kind has no retry, and settings that give
  it one are refused: a failed job of a kind that needs the owner's own yes waits for the owner;
- a job that starts players (job_auth.PLAY_KINDS) gets no pool slot while pool.players_run_measured is not true:
  no such run on a pool machine has been measured;
- a pool job's slot is free again in one of two ways. The orchestrator says its session has been ended
  (--session-ended), whether the job was done, failed or lost. Or, for done and failed, it gives the job's own record
  as run_job.py wrote it (--record FILE), which shows that the job has ended: the session is kept and can serve the
  slot's next job. The record counts only when it names this job, this try, the entry's slot (`here` for a job of this
  machine), commit, ROM and command, and an end, and says the job ended as the event does. A lost slot has no record and
  needs --session-ended;
- a job that is not wanted any more is withdrawn: one that waits, is assigned or is stopped, or whose entry is not
  whole; not one that is running or done, and not an id two entries have. An assigned pool job's slot is free only
  with --session-ended. The entry stays in the file, with its id, key and tries, and nothing is recorded on it or
  planned for it again: no other job gets its id, so no record of a try of it can count for another slot.
- an entry that is not whole and whose state is neither waiting nor stopped may still run, so withdrawing it needs
  --session-ended on this machine as well: for a job that runs here the word says that the caller has seen that it
  no longer runs (the machine's locks still count its programs until they end);
- --slot does not go with a withdrawal.
"""
import argparse
import contextlib
import copy
import datetime
import fcntl
import functools
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import job_auth  # noqa: E402
import locks  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
QUEUE = REPO / "agents/orchestrator/queue.json"
HEARTBEAT_MINUTES = 15  # a machine writes its "still running" file at least this often; two missed: look
ROUNDS = "agents/results/rounds"
DEV = f"refs/remotes/origin/{job_auth.BRANCH}"  # `dev` for the queue: GitHub's, as this checkout last fetched or pushed it
WRITES = ("--out", "--summary")  # the options of a job's command that name a file it writes
SHA = r"[0-9a-f]{40}"
NAME = r"[a-z0-9][a-z0-9._-]{0,63}"
WORD = r"[A-Za-z0-9_./=,:+@%-]+"  # what a word of a job's command may be made of
STATES = ("waiting", "assigned", "running", "done", "stopped", "withdrawn")
MOST_TRIES = 9
# the way back for work whose job is stopped or whose yes is no good any more: `add` refuses the old id and the same work
AGAIN = "a new entry with a new id, its own result folder if it writes results, `repeat_on_purpose`"
FAILED = ("failed", "lock-timeout", "timed-out")  # the states run_job.py records for a job that did not end well
LOCK_SECONDS = 30  # how long a command waits for another that is writing the queue
# every key of a kind in job_kinds that a script reads, and the words that two of them may hold
KIND_KEYS = ("priority", "emulators", "cores", "groups", "minutes", "retries", "needs_model", "commit", "reads", "detached", "commands")
KIND_WORDS = {"commit": ("any", "on dev"), "reads": ("everything",)}
KEPT = ("id", "kind", "where", "commit", "rom_sha1", "command", "key", "profile", "repeat_on_purpose", "pin_slot", "owner_yes", "round", "note", "builds_on")


class No(Exception):
    """The reason something is refused."""


def moment(text: str) -> datetime.datetime:
    try:
        return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(datetime.timezone.utc)
    except (ValueError, AttributeError, TypeError):
        raise No(f"'{text}' is not a time like 2026-12-30T10:00:00Z") from None


def text_of(when: datetime.datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def now_text() -> str:
    return text_of(datetime.datetime.now(datetime.timezone.utc))


def minutes(later: str, earlier: str) -> float:
    return (moment(later) - moment(earlier)).total_seconds() / 60


def dated_yes(yes, today: str) -> bool:
    """A day up to today and the owner's words."""
    return job_auth.dated_yes(yes, today)


def spending_ok(settings: dict, kind: str, now: str, round_id=None) -> str:
    """'' when the owner's spending approval is recorded in full and covers a job of this kind and round at this moment."""
    return job_auth.spending_fault(settings, kind, moment(now), round_id)


NAMED = ("kind", "where", "command", "commit", "rom_sha1", "round", "builds_on")  # what of a job its yes names


def digest_of(job: dict) -> str:
    """The job as a yes is given for it: the NAMED keys (an absent one as null) and the yes's `until`."""
    named = {name: job.get(name) for name in NAMED}
    named["until"] = job["owner_yes"].get("until")
    return hashlib.sha256(json.dumps(named, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def plain(text) -> str:
    return re.sub(r"\s+", "", str(text)).casefold()


def reason_fault(reason: str) -> str:
    """'' when the reason is empty or one line of printable text: `status` prints it as it is."""
    if reason and reason.splitlines() != [reason]:
        return "the reason holds a line break: give it as one line"
    if not reason.isprintable():
        return "the reason holds a character that does not print, such as a tab or a terminal's escape: give it as plain text"
    return ""


def shown(reason) -> str:
    """A stored reason as a line may print it: one written into the file by hand may hold anything."""
    return "".join(char if char.isprintable() else char.encode("unicode_escape").decode("ascii") for char in str(reason))


def not_a_commit(commit: str) -> str:
    """'' unless this repository has an object of this id that is no commit: git peels an annotated tag's id to the
    commit it names, and a job's commit is a commit's own id."""
    try:
        what = job_auth.git("--no-replace-objects", "cat-file", "-t", commit).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""  # what git cannot be asked, not_on_dev says
    return "" if what in ("", "commit") else f"its commit {commit[:10]} is the id of a {what}, not of a commit: a job names the commit itself"


def stored_in(repo: Path, commit: str, path: str) -> bytes | None:
    """The file's bytes as the commit has them; None where this repository cannot show them. May raise OSError or
    subprocess.TimeoutExpired."""
    shown = subprocess.run(["git", "-C", str(repo), "--no-replace-objects", "cat-file", "blob", f"{commit}:{path}"], capture_output=True,
                           timeout=120, env={name: value for name, value in os.environ.items() if not name.startswith("GIT_")})
    return None if shown.returncode else shown.stdout


@functools.lru_cache(maxsize=None)  # a packed result is large, and a plan compares each top-up with every other
def rows_sha1(repo: Path, commit: str, path: str, stored: str) -> str:
    """The sha1 of an earlier file's rows, unpacked: of a plain file the stored one. A packed file is read as the job's
    commit has it; `stored` stays where this repository cannot show the file the job names, or it cannot be unpacked."""
    if not path.endswith(".gz"):
        return stored
    try:
        data = stored_in(repo, commit, path)
        if data is None or hashlib.sha1(data).hexdigest() != stored:
            return stored
        return hashlib.sha1(gzip.decompress(data)).hexdigest()
    except (OSError, EOFError, ValueError, zlib.error, subprocess.TimeoutExpired):
        return stored


def history_fault(job: dict) -> str:
    """'' unless the entry has a history that nothing can be added to."""
    return "" if isinstance(job.get("history", []), list) else "its history is not a list, so what happens to it cannot be written into it"


def not_on_dev(commit: str) -> str:
    """'' when this repository shows that `dev`, as DEV has it, holds the commit; else what stands in the way.
    No fetch is run here; in a partial clone git itself fetches a commit it lacks when asked about it."""
    short = commit[:10]
    try:
        # asked first, by the whole name: where the ref is missing, git reads a branch or a tag of that name in its place
        if job_auth.git("show-ref", "--verify", "--quiet", DEV).returncode:
            return (f"this checkout has no origin/{job_auth.BRANCH} to show that it holds its commit {short} "
                    f"(`git fetch origin +refs/heads/{job_auth.BRANCH}:{DEV}` brings it)")
        if not job_auth.git("merge-base", "--is-ancestor", commit, DEV).returncode:
            return ""
        if job_auth.git("cat-file", "-e", f"{commit}^{{commit}}").returncode:
            return f"this repository does not have its commit {short}"
        if job_auth.git("rev-parse", "--is-shallow-repository").stdout.strip() == "true":  # git's no may be for want of history
            return (f"this checkout is shallow and does not show that origin/{job_auth.BRANCH} holds its commit {short} "
                    "(`git fetch --unshallow origin` brings the history)")
    except (OSError, subprocess.TimeoutExpired):
        return f"git could not be asked about its commit {short}"
    return f"origin/{job_auth.BRANCH} does not hold its commit {short}"


@contextlib.contextmanager
def locked(path: Path, seconds: float | None = None):
    """One writer of a queue file at a time on this machine: held from the read to the write."""
    seconds = LOCK_SECONDS if seconds is None else seconds
    folder = locks.folder()
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"queue-{hashlib.sha1(str(path.resolve()).encode()).hexdigest()[:12]}.lock", "w") as handle:
        deadline = time.monotonic() + seconds
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise No(f"another process has been writing the queue for {seconds:.0f} seconds") from None
                time.sleep(0.05)
        yield


def settings_fault(settings, words: bool = True) -> str:
    """'' when agents/config/resources.yaml has what this script reads from it, in the shape it reads it. With `words`,
    also no key of a kind that no script reads, and no word of `commit` or `reads` that the scripts do not know: a
    Queue that run_job.py makes is not asked that, and run_job.py refuses what it cannot go by itself."""
    where = "agents/config/resources.yaml"
    if not isinstance(settings, dict):
        return f"{where} is not a list of settings"
    pool, priorities, kinds = settings.get("pool"), settings.get("priorities"), settings.get("job_kinds")
    if not isinstance(priorities, list) or not priorities or not all(isinstance(name, str) for name in priorities):
        return f"{where}: priorities is not a list of names"
    if not isinstance(pool, dict) or any(type(pool.get(name)) is not int or pool[name] < 0 for name in ("slots", "test_slots", "idle_simulator_slots")):
        return f"{where}: pool does not have its slots, test_slots and idle_simulator_slots as numbers"
    if not isinstance(kinds, dict) or not kinds:
        return f"{where}: job_kinds is not a list of kinds"
    for name, kind in kinds.items():
        if not isinstance(kind, dict) or kind.get("priority") not in priorities or not isinstance(kind.get("groups"), list) \
                or type(kind.get("minutes")) not in (int, float) or type(kind.get("needs_model")) is not bool:
            return f"{where}: the kind {name} does not have its priority (one of the priorities), groups, minutes and needs_model"
        if words:
            if unknown := [key for key in kind if key not in KIND_KEYS]:
                return f"{where}: the kind {name} has a key that no script reads: {repr(unknown[0])[:60]}"
            for key, known in KIND_WORDS.items():
                if key in kind and kind[key] not in known:
                    return f"{where}: the kind {name} has `{key}` {repr(kind[key])[:60]}, and the scripts know only {' and '.join(f'`{word}`' for word in known)}"
        for entry in kind.get("commands") if isinstance(kind.get("commands"), list) else [None]:
            if not isinstance(entry, dict) or not isinstance(entry.get("start"), list) or not entry["start"] or not all(isinstance(word, str) for word in entry["start"]) \
                    or not isinstance(entry.get("rest"), str):
                return f"{where}: the kind {name} has commands that are not each a start (a list of words) and a rest (a pattern)"
            try:
                re.compile(entry["rest"])
            except (re.error, RecursionError, OverflowError):
                return f"{where}: the kind {name} has a rest that is not a pattern: {entry['rest'][:60]}"
        if job_auth.needs_own_yes(name, kind) and (type(kind.get("retries")) is not int or kind["retries"] != 0):
            return (f"{where}: the kind {name} has retries {kind.get('retries')!r}, and a kind whose every job needs the "
                    "owner's own yes has 0: a failed job of a kind that needs the owner's own yes waits for the owner")
        if name in job_auth.BUILD_KINDS and (type(kind.get("retries")) is not int or kind["retries"] != 0):
            return f"{where}: the kind {name} has retries {kind.get('retries')!r}, and a builder's machine has 0: a failed build is started again on the orchestrator's word alone"
    retired = settings.get("retired_profiles", [])  # left out: nothing is retired. A text or a mapping would retire nothing too
    if not isinstance(retired, list) or not all(isinstance(name, str) for name in retired):
        return f"{where}: retired_profiles is not a list of names"
    spending = settings.get("spending")
    if isinstance(spending, dict):
        why = job_auth.covers_fault(spending["covers"], kinds) if spending.get("covers") is not None else ""  # without covers it is no fault: it covers nothing
        if why := why or job_auth.rounds_fault(spending, kinds, pool["slots"]) or job_auth.builders_fault(spending, kinds):
            return f"{where}: {why}"
    return ""


def read_record(path: Path) -> dict:
    """A job's record from a file. Only that it is one: whether it is the job's is record_fault's."""
    try:
        record = json.loads(path.read_text())
    except (OSError, ValueError, RecursionError):
        raise No(f"the record {path.name} cannot be read as JSON") from None
    if not isinstance(record, dict):
        raise No(f"the record {path.name} is not a JSON object")
    return record


def record_fault(job: dict, what: str, record: dict) -> str:
    """'' when the record is of this job's present try, made on its slot, and says that it ended as the event `what` says."""
    if what not in ("done", "failed"):
        return f"a record goes with done or failed, not with {what}"
    slot = job.get("slot") if job["where"] == "pool" else "here"  # as run_job.py writes it
    for name, ours in (("job", job["id"]), ("try", job["tries"] + 1), ("slot", slot), ("commit", job["commit"]), ("rom_sha1", job["rom_sha1"]), ("command", job["command"])):
        if type(record.get(name)) is not type(ours) or record[name] != ours:  # by type too: true is not try 1
            return f"the record does not count: its {name} is not that of the queue's entry" + (f" ({name} {ours})" if name in ("try", "slot") else "")
    try:
        moment(record.get("ended"))
    except (No, OverflowError):
        return "the record does not count: it has no end (ended, a time)"
    if what == "done" and (record.get("state") != "done" or type(record.get("exit_code")) is not int or record["exit_code"] != 0):
        return "the record does not count for done: its state is not done with exit code 0"
    if what == "failed" and record.get("state") not in FAILED:
        return f"the record does not count for failed: its state is not one of {', '.join(FAILED)}"
    return ""


class Queue:
    """The queue as a dict ({"jobs": [...]}) with the settings it is judged by. Every time is given, never taken
    from the machine's clock, so a made-up day plays the same every time. With `ask_dev`, a job for a slot is also
    held by what this repository says of its commit (not_on_dev), and `add` asks it for the files a job builds on
    (files_fault). `listed`: the authorized players' jobs, whose rounds the queue's entries of their ids must name."""

    def __init__(self, data: dict, settings: dict, ask_dev: bool = False, listed: tuple | list = ()) -> None:
        if not isinstance(data, dict) or not isinstance(data.setdefault("jobs", []), list):
            raise No("the queue is not a list of jobs")
        if why := settings_fault(settings, words=False):  # the command line asks for the words as well (main)
            raise No(why)
        self.data, self.settings, self.ask_dev, self.listed = data, settings, ask_dev, listed

    # -- reading ---------------------------------------------------------------------------------------------------
    def kind(self, job: dict) -> dict:
        return self.settings["job_kinds"][job["kind"]]

    def job(self, job_id: str) -> dict:
        for job in self.data["jobs"]:
            if isinstance(job, dict) and job.get("id") == job_id:
                return job
        raise No(f"the queue has no job {job_id}")

    @staticmethod
    def name(job) -> str:
        """What to call an entry that may not even be a job."""
        return str(job.get("id")) if isinstance(job, dict) else repr(job)[:40]

    @staticmethod
    def withdrawn(job) -> bool:
        """Out of the queue for good, whole entry or not."""
        return isinstance(job, dict) and job.get("state") == "withdrawn"

    def rank(self, job: dict) -> int:
        return self.settings["priorities"].index(self.kind(job)["priority"])

    def is_sim(self, job: dict) -> bool:
        return "sim" in self.kind(job)["groups"]

    def is_idle(self, job: dict) -> bool:
        return self.kind(job)["priority"] == "idle-simulator"

    def busy_slots(self) -> dict[int, str]:
        """Every slot an entry in state assigned or running names, whole entry or not: a slot is never given twice."""
        return {job["slot"]: str(job.get("id")) for job in self.data["jobs"]
                if isinstance(job, dict) and job.get("state") in ("assigned", "running") and type(job.get("slot")) is int}

    def holders(self) -> dict[int, dict | None]:
        """The entry behind each of the busy_slots; None for one that is not whole or not alone, whose word on what it
        runs is not taken."""
        together = self.not_alone()
        return {job["slot"]: None if place in together or self.fault(job) else job for place, job in enumerate(self.data["jobs"])
                if isinstance(job, dict) and job.get("state") in ("assigned", "running") and type(job.get("slot")) is int}

    def command_fault(self, job: dict) -> str:
        """'' when the job's command is one its kind may run: one of the kind's starts, word for word, and the words
        after it matching that start's pattern as a whole."""
        allowed, command = self.settings["job_kinds"][job["kind"]].get("commands"), job.get("command")
        if not isinstance(allowed, list):
            return f"the kind {job['kind']} has no commands in agents/config/resources.yaml"
        if not isinstance(command, list) or not all(isinstance(word, str) and re.fullmatch(WORD, word) for word in command):
            return "its command is not a list of plain words"
        if not allowed:
            return f"a {job['kind']} job is a session's own work and has no command" if command else ""
        starts = [entry for entry in allowed if command[:len(entry["start"])] == entry["start"]]
        if not starts:
            return f"its command does not start as a {job['kind']} may: " + " | ".join(" ".join(entry["start"]) for entry in allowed)
        rest = "".join(f" {word}" for word in command[len(starts[0]["start"]):])
        if not re.fullmatch(starts[0]["rest"], rest):
            return f"after `{' '.join(starts[0]['start'])}` its command may only go on as /{starts[0]['rest'][:80]}/, and it goes on:{rest[:80] or ' with nothing'}"
        # the play line's JOB= names an authorized job with its own games and yes: another entry's is not this one's to start
        if other := next((word for word in command if word.startswith("JOB=") and word != f"JOB={job.get('id')}"), ""):
            return f"{other}: a queue entry starts only the job of its own name (JOB={job.get('id')})"
        if f"JOB={job.get('id')}" in command:
            if why := next((why for listed in self.listed if listed.get("id") == job.get("id") and (why := job_auth.round_fault(listed, job))), ""):
                return why
        own = f"{ROUNDS}/{job.get('round')}/jobs/{job.get('id')}/"
        for option, word in zip(command, command[1:]):
            if option in WRITES and not (isinstance(job.get("round"), str) and word.startswith(own) and "/" not in word[len(own):]):
                return (f"{option} {word}: a job writes its results into its own folder of its round and nowhere else"
                        + (f" ({own})" if isinstance(job.get("round"), str) else ", and this job names no round"))
        return ""

    def not_alone(self) -> dict[int, str]:
        """The entries that are whole one by one and not together: an id two entries have, a slot two entries hold.
        By the entry's place in the queue."""
        out, jobs = {}, self.data["jobs"]
        for place, job in enumerate(jobs):
            if not isinstance(job, dict):
                continue
            if sum(1 for other in jobs if isinstance(other, dict) and other.get("id") == job.get("id")) > 1:
                out[place] = "the queue has more than one entry with its id"
            elif job.get("state") in ("assigned", "running") and type(job.get("slot")) is int and any(
                    other is not job and isinstance(other, dict) and other.get("state") in ("assigned", "running") and other.get("slot") == job["slot"] for other in jobs):
                out[place] = f"another entry holds its slot {job['slot']} too"
        return out

    def fault(self, job) -> str:
        """'' when the entry is whole: one this script could have written. Checked at every plan and every start."""
        kinds, pool = self.settings["job_kinds"], self.settings["pool"]
        if not isinstance(job, dict) or not isinstance(job.get("id"), str) or not re.fullmatch(NAME, job["id"]):
            return "a job has an id of small letters, digits, dots and dashes"
        if not isinstance(job.get("kind"), str) or job["kind"] not in kinds:
            return f"'{job.get('kind')}' is not a kind of job in agents/config/resources.yaml"
        if job.get("where") not in ("here", "pool"):
            return "a job says where it runs: here (the orchestrator's machine) or pool (a cloud slot)"
        if job.get("state") not in STATES:
            return f"'{job.get('state')}' is not a state of a job"
        if type(job.get("tries")) is not int or not 0 <= job["tries"] <= MOST_TRIES:
            return f"its tries are not a number from 0 to {MOST_TRIES}"
        if job["kind"] in job_auth.BUILD_KINDS and job["where"] != "pool":
            return f"a {job['kind']} job is a machine of its own (where: pool): a builder on the orchestrator's machine is no job of the queue"
        slot = job.get("slot")
        if slot is not None and (type(slot) is not int or not 1 <= slot <= pool["slots"] or job["where"] != "pool"):
            return "its slot is not one of the pool's slots, or it has a slot and runs here"
        if job["where"] == "pool" and job["state"] in ("assigned", "running") and slot is None:
            return f"it is {job['state']} and has no slot"
        if not isinstance(job.get("commit"), str) or not re.fullmatch(SHA, job["commit"]) or not isinstance(job.get("rom_sha1"), str) or not re.fullmatch(SHA, job["rom_sha1"]):
            return "a job names its commit and its ROM by their full sha1"
        why = self.command_fault(job)
        if why:
            return why
        retired = [profile for profile in self.settings.get("retired_profiles", [])
                   if plain(profile) == plain(job.get("profile", "")) or any(plain(profile) in plain(word) for word in job["command"])]
        if retired:
            return f"it uses the tuning profile {retired[0]}, which was made for an earlier game and is retired"
        if not isinstance(job.get("key"), str) or not job["key"].strip():
            return "a job has a key that says what it measures or checks, so that nothing is asked twice"
        if job.get("round") is not None and (not isinstance(job["round"], str) or not re.fullmatch(job_auth.ROUND, job["round"])):
            return "its round is not a round's name (small letters, digits, dots and dashes)"
        pin = job.get("pin_slot")
        if pin is not None and (type(pin) is not int or not 1 <= pin <= pool["slots"] or job["where"] != "pool"):
            return "pin_slot is the number of one of the pool's slots, for a pool job"
        if job.get("owner_yes") is not None and not dated_yes(job["owner_yes"], "9999-12-31"):
            return "its owner_yes is not a day and the owner's words"
        if job.get("repeat_on_purpose") not in (None, True, False):
            return "repeat_on_purpose is true or false"
        return self.builds_on_fault(job)

    def builds_on_fault(self, job: dict) -> str:
        """'' unless the entry has a `builds_on` that is not a simulator job's list of earlier result files of its own
        round, each with its sha1. The files themselves are not read here: files_fault() reads them from the job's
        commit when it is added, and run_job.py checks them in the checkout that runs it."""
        if "builds_on" not in job:
            return ""
        named, round_id, command = job["builds_on"], job.get("round"), job["command"]
        if not self.is_sim(job):
            return f"a {job['kind']} job has no builds_on: only a simulator job builds on earlier result files"
        if not round_id or "--out" not in command[:-1]:
            return "builds_on needs a round and a --out: the earlier files are the round's, and their rows go under the --out name"
        if not isinstance(named, list) or not named or not all(
                isinstance(pair, list) and len(pair) == 2 and all(isinstance(word, str) for word in pair) for pair in named):
            return "its builds_on is not a list of pairs, each a file and its sha1"
        folder, own = f"{ROUNDS}/{round_id}/", f"{ROUNDS}/{round_id}/jobs/{job['id']}/"
        for path, sha1 in named:
            if not re.fullmatch(WORD, path) or not path.startswith(folder) or {"", ".", ".."} & set(path.split("/")) \
                    or not path.endswith((".csv", ".csv.gz")) or path.startswith(own):
                return f"its builds_on names {path[:120]!r}: not a .csv or .csv.gz file under {folder}, not one of the job's own folder"
            if not re.fullmatch(SHA, sha1):
                return f"its builds_on does not give {path[:120]} a sha1 of 40 hex digits (small letters)"
        if len({path for path, _ in named}) != len(named):
            return "its builds_on names a file twice"
        return ""

    def files_fault(self, job: dict) -> str:
        """'' unless this repository does not show that the job's commit holds each file of its `builds_on` with the
        sha1 the job gives. Asked of a job being added, whose entry fault() has passed."""
        commit = job["commit"]
        for path, sha1 in job.get("builds_on", []):
            this = f"its builds_on names {path[:120]}"
            try:
                data = stored_in(REPO, commit, path)
            except (OSError, subprocess.TimeoutExpired):
                return f"{this}, and git could not be asked about it"
            if data is None:
                return (f"{this}, which this repository does not show in the job's commit {commit[:10]}: the commit has no "
                        "such file, or it is not here")
            if (found := hashlib.sha1(data).hexdigest()) != sha1:
                return f"{this} with the sha1 {sha1[:10]}, and in the job's commit {commit[:10]} its sha1 is {found[:10]}"
        return ""

    def held(self, job: dict, now: str, taken: dict | None = None) -> str:
        """Why a whole entry may not be planned or started; '' when it may. Anything that does not run here costs.
        `taken`: the pool slots in use, each with its entry, where the plan has given some it did not record; else the
        queue's holders()."""
        kind, yes = self.kind(job), dated_yes(job.get("owner_yes"), now)
        paid = job.get("where") != "here" or kind["needs_model"] is not False
        own_yes = job_auth.needs_own_yes(job["kind"], kind)
        if self.is_idle(job) and self.settings["pool"].get("idle_simulator_allowed") is not True:
            return "idle simulator work is not allowed yet (pool.idle_simulator_allowed): the owner has approved no list of it"
        if self.is_sim(job) and not yes:
            return "no simulator work without the owner's approval: the job has no dated yes of the owner"
        if (paid or own_yes) and not yes:
            return "it costs tokens (a cloud slot or model sessions) and has no dated yes of the owner"
        if paid and (why := spending_ok(self.settings, job["kind"], now, job.get("round"))):
            return why
        if why := self.yes_fault(job, now):
            return why
        if job["where"] == "pool" and job["kind"] in job_auth.PLAY_KINDS and self.settings["pool"].get("players_run_measured") is not True:
            return ("no players job gets a pool slot before one such run on a pool machine was measured "
                    "(pool.players_run_measured in agents/config/resources.yaml is not true)")
        if job["where"] == "pool":
            own_slot = job.get("slot") if job.get("state") in ("assigned", "running") else None
            others = [other for slot, other in (self.holders() if taken is None else taken).items() if slot != own_slot]
            part = self.part(job)
            spending = self.settings["spending"]
            pool = job_auth.one_pool(spending)
            together = pool if any(one is part for one in pool) else [part]  # the checks' machines and the builders' are one pool
            counted = [other for other in others if other is None or (its := self.part(other)) is None or any(one is its for one in together)]
            if len(counted) >= (most := min(one["machines"] for one in together)):
                whose, where = (("", "spending.covers.machines") if part is spending["covers"] else (f" for the round {job['round']}", "spending.rounds") if part is not spending.get("builders")
                                else (" for builders and checks together", "spending.builders.machines"))
                count = f"{len(counted)} pool slots are in use" + (" that count for it" if len(counted) < len(others) else "")
                return f"the spending approval covers {most} machines at once{whose}, and {count} ({where})"
        if self.ask_dev and (other := not_a_commit(job["commit"])):  # here too: run_job.py refuses it on any machine
            return other
        if job["where"] == "pool" and self.ask_dev and kind.get("commit") != "any":  # as run_job.py asks on the machine
            if lacks := not_on_dev(job["commit"]):
                return f"a {job['kind']} job runs on a slot only on a commit that `{job_auth.BRANCH}` holds, and {lacks}"
        return ""

    def part(self, job: dict) -> dict | None:
        """The part of a recorded spending approval that a whole entry falls under (job_auth.part_of)."""
        return job_auth.part_of(self.settings["spending"], job["kind"], job.get("round"))

    def yes_fault(self, job: dict, now: str) -> str:
        """'' unless the entry's yes is not one for this job, or has ended. A job with no yes is held()'s other rules'."""
        yes = job.get("owner_yes")
        if not isinstance(yes, dict):
            return ""
        own = job_auth.needs_own_yes(job["kind"], self.kind(job))
        again = f"withdraw it if it is in the queue, and add {AGAIN} and the owner's new yes; a plan that was never added is made again with a yes that is good"
        if "digest" in yes:
            if yes["digest"] != digest_of(job):
                return f"the owner's yes was given for another job than this entry now is: {again}"
        elif own:
            return f"its yes names no job (it has no digest): {again}"
        if why := job_auth.until_fault(yes, own):
            return f"{why}: {again}"
        if yes.get("until") is not None and moment(now).date() > job_auth.day(yes["until"]):
            return f"the owner's yes for it was good until {yes['until']} (UTC), and that day is over: {again}"
        return ""

    # -- adding ----------------------------------------------------------------------------------------------------
    def same_work(self, job: dict, unpacked: bool = False) -> tuple:
        """What a job does, without where it writes its results: two jobs that differ only in that are the same work.
        A top-up does what the files it builds on lack, so their contents (not their names) are part of it: by the sha1
        of each file as stored, or `unpacked`, by the sha1 of its rows."""
        command = job.get("command")
        command = command if isinstance(command, list) else []  # written by hand: no command, so the same work as nothing
        named = {place + 1 for place, word in enumerate(command) if word in WRITES}
        files = job.get("builds_on")
        earlier = {rows_sha1(REPO, str(job.get("commit")), str(pair[0]), str(pair[1])) if unpacked else str(pair[1])
                   for pair in files if isinstance(pair, list) and len(pair) == 2} if isinstance(files, list) else set()
        return (job.get("kind"), tuple(word for place, word in enumerate(command) if place not in named), job.get("commit"), job.get("rom_sha1"),
                tuple(sorted(earlier)))

    def refusal(self, job) -> str:
        """Why a job may not be queued; '' when it may."""
        made = {**job, "state": "waiting", "tries": 0, "slot": None} if isinstance(job, dict) else job
        why = self.fault(made) or (self.files_fault(made) if self.ask_dev else "")
        if why:
            return why
        others = [other for other in self.data["jobs"] if isinstance(other, dict)]
        if any(other.get("id") == job["id"] for other in others):
            return f"the queue already has a job {job['id']}"
        if job.get("repeat_on_purpose") is not True:
            same = [other for other in others if plain(other.get("key")) == plain(job["key"])]
            if same:
                return f"the job {same[0].get('id')} already has its key ({job['key']}): the same work is not queued twice unless the job says repeat_on_purpose"
            same = [other for other in others if job["command"]  # either way: the same stored files, or the same rows in them
                    and any(self.same_work(other, how) == self.same_work(job, how) for how in (False, True))]
            if same:
                return f"the job {same[0].get('id')} already has its kind, command, commit and ROM: the same work is not queued twice unless the job says repeat_on_purpose"
        yes = job.get("owner_yes")
        if isinstance(yes, dict):
            if why := job_auth.until_fault(yes, job_auth.needs_own_yes(job["kind"], self.kind(job))):
                return why
            if "digest" in yes and yes["digest"] != digest_of(job):
                return "its owner_yes holds a digest that is not this job's: the queue writes it itself when the job is added"
        return ""

    def add(self, jobs: list, now: str) -> None:
        """All of them or none."""
        moment(now)
        before = copy.deepcopy(self.data["jobs"])
        if not isinstance(jobs, list):
            raise No("a plan is a list of jobs")
        for job in jobs:
            why = self.refusal(job)
            if why:
                self.data["jobs"] = before
                raise No(f"{job.get('id', 'a job') if isinstance(job, dict) else 'a job'}: {why}")
            kept = {name: job[name] for name in KEPT if name in job}
            if isinstance(kept.get("owner_yes"), dict):
                kept["owner_yes"] = {**kept["owner_yes"], "digest": digest_of(kept)}  # a copy: the caller's yes stays its own
            self.data["jobs"].append({**kept, "state": "waiting", "tries": 0, "slot": None, "added": now, "history": [f"{now} queued"]})

    # -- planning --------------------------------------------------------------------------------------------------
    def plan(self, now: str, record: bool = False) -> list[str]:
        """The orders for this moment, most urgent first. With `record`, a job given a slot becomes `assigned`."""
        moment(now)
        orders, pool = [], self.settings["pool"]
        whole, unread, together = [], self.unread(), self.not_alone()
        for place, job in enumerate(self.data["jobs"]):
            if self.withdrawn(job):
                continue
            why = self.fault(job) or together.get(place, "")
            if why:
                orders.append(f"INVALID: {self.name(job)}: {why}. It is not planned: put the queue's entry right.")
            else:
                whole.append(job)
        for job in whole:
            where = f"slot {job['slot']}" if job.get("slot") else "this machine"
            if job["state"] == "assigned" and job.get("assigned") and minutes(now, job["assigned"]) > 2 * HEARTBEAT_MINUTES:
                orders.append(f"LOOK: {job['id']} got slot {job['slot']} {round(minutes(now, job['assigned']))} minutes ago and has not started: look at that session. "
                              f"If it is gone: end it, then `event slot-lost --job {job['id']} --session-ended`.")
            if job["state"] != "running":
                continue
            silent, ran = minutes(now, job.get("heartbeat", job.get("started", now))), minutes(now, job.get("started", now))
            if job.get("slot") and silent > 2 * HEARTBEAT_MINUTES:
                orders.append(f"LOOK: {job['id']} on {where} has sent no 'still running' file for {round(silent)} minutes (two are missed after "
                              f"{2 * HEARTBEAT_MINUTES}): look at that session. If it is gone: end it, then `event slot-lost --job {job['id']} --session-ended`.")
            if ran > self.kind(job)["minutes"]:
                ways = (" with --session-ended once its session is ended, or with --record FILE, the job's own record, if its machine pushed one: "
                        "the session is then kept." if job.get("slot") else ".")
                orders.append(f"STOP: {job['id']} on {where} has run {round(ran)} minutes, and a {job['kind']} may take {self.kind(job)['minutes']}: "
                              f"stop it, then `event failed --job {job['id']} --reason timed-out`{ways}")
        for job in whole:
            if job["state"] == "stopped" and not job.get("ticket_asked"):
                orders.append(f"TICKET: {job['id']} failed {job['tries']} times ({shown(job.get('reason', 'no reason given'))}) and is stopped: open a ticket for it. "
                              f"To run the work again: {AGAIN} and, where the job needs one, the owner's yes for it.")
                if record:
                    job["ticket_asked"] = True
        busy = self.busy_slots()
        taken = self.holders()
        free = [slot for slot in range(1, pool["slots"] + 1) if slot not in busy]
        idle_now = sum(1 for job in whole if job["state"] in ("assigned", "running") and self.is_idle(job))
        here_now = [job["id"] for job in whole if job["where"] == "here" and job["state"] == "running"]
        here_next = ""
        waiting = sorted((job for job in whole if job["state"] == "waiting"), key=lambda job: (self.rank(job), self.data["jobs"].index(job)))
        for job in waiting:
            why = self.held(job, now, taken) or history_fault(job)
            if why:
                orders.append(f"HELD: {job['id']} ({job['kind']}): {why}.")
                continue
            if unread:
                orders.append(f"WAITS: {job['id']} ({job['kind']}): the queue's entry {unread[0]} cannot be read and may be running: nothing starts until it is put right.")
                continue
            if job["where"] == "here":
                if here_now:
                    orders.append(f"WAITS: {job['id']} ({job['kind']}): {here_now[0]} runs on this machine, and one queued job runs here at a time.")
                elif here_next:
                    orders.append(f"WAITS: {job['id']} ({job['kind']}): one queued job runs here at a time, and {here_next} goes first.")
                else:
                    here_next = job["id"]
                    orders.append(f"RUN HERE: {job['id']} ({job['kind']}): `python3 agents/orchestrator/run_job.py {job['id']} --here`.")
                continue
            if self.is_idle(job) and idle_now >= pool["idle_simulator_slots"]:
                orders.append(f"WAITS: {job['id']} ({job['kind']}): idle simulator work has its {pool['idle_simulator_slots']} slots in use.")
                continue
            fits = [slot for slot in free if (not self.is_sim(job) or slot > pool["test_slots"]) and job.get("pin_slot") in (None, slot)]
            if not fits:
                what = f"slot {job['pin_slot']} is in use" if job.get("pin_slot") else f"no slot is free for it ({len(busy)} of {pool['slots']} in use)"
                orders.append(f"WAITS: {job['id']} ({job['kind']}): {what}.")
                continue
            slot = fits[0]
            free.remove(slot)
            taken[slot] = job
            idle_now += self.is_idle(job)
            brief = "CHECKER.md" if job["kind"] == "gate-part" else "WORKER.md"  # a check machine is kept, and publishes in its own way
            line = f"the line `python3 agents/orchestrator/run_job.py {job['id']} --slot {slot}`"
            if job["kind"] in job_auth.BUILD_KINDS:  # a session's own work: no line to run, and its branch holds its report
                brief, line = "BUILDER.md", f"its words (TICKET, FROM, COMMIT {job['commit']}, SLOT {slot}, BRANCH claude/build-slot-{slot})"
            orders.append(f"START: slot {slot} takes {job['id']} ({job['kind']}) at commit {job['commit'][:10]}: a session with the brief "
                          f"agents/orchestrator/{brief} and {line}.")
            if record:
                job.update(state="assigned", slot=slot, assigned=now)
                job.setdefault("history", []).append(f"{now} assigned to slot {slot}")
        return orders

    def unread(self) -> list[str]:
        """The entries that are not whole and, by their own word, may be running, on a slot or here: what they hold
        cannot be counted, so nothing starts beside them, neither by the plan nor by a start typed by hand."""
        together = self.not_alone()
        return [self.name(job) for place, job in enumerate(self.data["jobs"])
                if (self.fault(job) or together.get(place)) and (not isinstance(job, dict) or job.get("state") not in ("waiting", "done", "stopped", "withdrawn"))]

    # -- what happened ---------------------------------------------------------------------------------------------
    def event(self, what: str, job_id: str, at: str, reason: str = "", session_ended: bool = False, slot: int | None = None,
              record: dict | None = None) -> str:
        """Records one thing that happened to a job. Returns what became of the job."""
        job = self.job(job_id)
        moment(at)
        if what == "withdrawn":
            if slot is not None:
                raise No(f"{job_id}: --slot does not go with withdrawn: the queue's entry says what the job holds")
            return self.withdraw(job, at, reason, session_ended, record)
        if self.withdrawn(job):
            raise No(f"{job_id} is withdrawn: nothing more is recorded on it")
        why = self.fault(job)
        if why:
            raise No(f"{job_id}: the queue's entry is not whole ({why}); nothing is recorded on it")
        if history_fault(job):
            raise No(f"{job_id}: {history_fault(job)}: put the queue's file right by hand")
        pool = job["where"] == "pool"
        if what == "started":
            if job["state"] not in ("assigned", "waiting") or (job["state"] == "waiting" and pool):
                raise No(f"{job_id} is {job['state']}: only a job that has a slot, or one that runs here, is started")
            if self.held(job, at):
                raise No(f"{job_id} may not start: {self.held(job, at)}")
            if not pool and self.unread():  # a pool job got its slot from the plan, which is held by the same rule; its start is only recorded here
                raise No(f"{job_id} may not start: the queue's entry {self.unread()[0]} cannot be read and may be running: nothing starts until it is put right")
            if slot is not None and job.get("slot") not in (None, slot):
                raise No(f"{job_id} was given slot {job['slot']}, not slot {slot}")
            if not pool and any(other is not job and isinstance(other, dict) and other.get("where") == "here" and other.get("state") == "running" for other in self.data["jobs"]):
                raise No(f"{job_id} may not start: another queued job runs on this machine, and one runs here at a time")
            job.update(state="running", started=at, heartbeat=at)
            said = "started" + (f" on slot {job['slot']}" if job.get("slot") else "")
        elif what == "heartbeat":
            if job["state"] != "running":
                raise No(f"{job_id} is {job['state']}, not running")
            job["heartbeat"] = at
            return "still running"
        elif what in ("done", "failed", "slot-lost"):
            if what != "done" and (unfit := reason_fault(reason)):
                raise No(f"{job_id}: {unfit}")
            if what == "done" and job["state"] != "running":
                raise No(f"{job_id} is {job['state']}, not running")
            if job["state"] not in ("running", "assigned"):
                raise No(f"{job_id} is {job['state']}: only a job with a slot, or one that runs, fails or loses its slot")
            if what == "slot-lost" and not pool:
                raise No(f"{job_id} runs here and has no slot to lose")
            if pool and not session_ended and (record is None or what == "slot-lost"):
                first = f"{job_id}: end the session of slot {job.get('slot')} first"
                if what == "slot-lost":
                    raise No(f"{first} (a slot is free only when its session has been ended; a failed push looks the same as a dead machine), then say --session-ended")
                raise No(f"{first}, then say --session-ended (a failed push looks the same as a dead machine), or give the job's own record, as run_job.py "
                         f"wrote it, with --record FILE: the session is then kept")
            if record is not None and record_fault(job, what, record):
                raise No(f"{job_id}: {record_fault(job, what, record)}")
            kept = f"; its record frees slot {job['slot']}, and the session was kept" if pool and not session_ended else ""
            if what == "done":
                job.update(state="done", ended=at, slot=None)
                said = "done" + kept
            else:
                job["tries"] += 1
                job["reason"] = (reason or ("the slot was lost" if what == "slot-lost" else "no reason given"))[:200]
                again = job["tries"] <= self.kind(job)["retries"]
                job.update(state="waiting" if again else "stopped", slot=None)
                said = f"{what} ({job['reason']}), try {job['tries']}: " + ("back in the queue" if again else "stopped, a ticket is asked for") + kept
        else:
            raise No(f"'{what}' is not something that happens to a job")
        job.setdefault("history", []).append(f"{at} {said}")
        return said

    def withdraw(self, job: dict, at: str, reason: str, session_ended: bool, record: dict | None) -> str:
        """`withdrawn`: the entry stays and is never planned or started again. An entry that is not whole may be
        withdrawn: that is the way out of one."""
        job_id, state, slot = job["id"], job.get("state"), job.get("slot")
        if sum(isinstance(other, dict) and other.get("id") == job_id for other in self.data["jobs"]) > 1:
            raise No(f"{job_id}: the queue has more than one entry with its id, and which one is meant cannot be told: put the queue's file right by hand")
        if state == "running":
            raise No(f"{job_id} is running and is not withdrawn: a running job ends as `failed` or `slot-lost`"
                     + (f"; its entry is not whole either ({self.fault(job)}), so put it right by hand first" if self.fault(job) else ""))
        if state in ("done", "withdrawn"):
            raise No(f"{job_id} is {state}: there is nothing to withdraw")
        if not isinstance(job.get("history", []), list):
            raise No(f"{job_id}: its history is not a list, so the withdrawal cannot be written into it: put the queue's file right by hand")
        if not reason.strip():
            raise No(f"{job_id}: say why with --reason: the queue's history keeps it")
        if unfit := reason_fault(reason):
            raise No(f"{job_id}: {unfit}")
        if record is not None:
            raise No(f"{job_id}: {record_fault(job, 'withdrawn', record)}")
        # a slot's session may be alive unless the job waits or is stopped, or it surely runs here and names no slot
        held_a_slot = state not in ("waiting", "stopped") and (job.get("where") != "here" or slot is not None)
        # and a job of this machine may run unless it waits or is stopped; a whole entry's state is taken at its word
        may_run_here = state not in ("waiting", "stopped") and job.get("where") != "pool" and bool(self.fault(job))
        if (held_a_slot or may_run_here) and not session_ended:
            first = []
            if held_a_slot:
                first.append("end " + (f"the session of slot {slot}" if slot is not None else "any session it has")
                             + " first (a slot is free only when its session has been ended)")
            if may_run_here:
                first.append("see that it no longer runs on this machine (its entry is not whole, so it may be running here; "
                             "the machine's locks still count its programs until they end)")
            raise No(f"{job_id}: " + ", and ".join(first) + ", then say --session-ended")
        job.update(state="withdrawn", slot=None, reason=reason.strip()[:200])
        said = f"withdrawn by the orchestrator ({job['reason']})"
        if held_a_slot and slot is not None:
            said += f"; it had slot {slot}, and its session was ended"
        job.setdefault("history", []).append(f"{at} {said}")
        return said

    def status(self) -> list[str]:
        out, gone = [], []
        for job in self.data["jobs"]:
            if self.withdrawn(job):
                gone.append(f"  {self.name(job)}: {job.get('kind')}, {job.get('where')}, try {job.get('tries')}, {shown(job.get('reason', 'no reason given'))}")
                continue
            if self.fault(job):
                out.append(f"{self.name(job)}: INVALID: {self.fault(job)}")
                continue
            where = "here" if job["where"] == "here" else f"slot {job['slot']}" if job.get("slot") else "pool"
            out.append(f"{job['id']}: {job['state']}, {job['kind']}, {where}, try {job['tries']}" + (f", {shown(job['reason'])}" if job.get("reason") else ""))
        if gone:
            out += ["withdrawn, never planned again:", *gone]
        counts = ", ".join(f"{sum(isinstance(job, dict) and job.get('state') == state for job in self.data['jobs'])} {state}"
                           for state in STATES if state != "withdrawn" or gone)
        return out + [f"{len(self.data['jobs'])} jobs: {counts}"]


def replay(script: dict, settings: dict) -> list[str]:
    """Plays a made-up day: the script's queue, its changes to the settings (in memory only), and its steps, each at
    its own time: `add` jobs, an `event`, or `plan`. Returns every line; a refusal is a line too."""
    settings = copy.deepcopy(settings)
    for section, values in script.get("settings", {}).items():
        settings[section] = {**settings.get(section, {}), **values} if isinstance(values, dict) else values
        if section == "spending" and isinstance(values, dict) and "covers" in values and "rounds" not in values:
            settings[section].pop("rounds", None)  # the day has an approval of its own: the real one's rounds are no part of it
    queue, lines = Queue(copy.deepcopy(script.get("queue", {"jobs": []})), settings), []
    for step in script["steps"]:
        at = step["at"]
        try:
            if "add" in step:
                queue.add(step["add"], at)
                lines.append(f"{at} added {', '.join(job['id'] for job in step['add'])}")
            elif "event" in step:
                e = step["event"]
                said = queue.event(e["what"], e["job"], at, e.get("reason", ""), e.get("session_ended", False), e.get("slot"))
                lines.append(f"{at} {e['job']}: {said}")
            else:
                orders = queue.plan(at, record=True)
                lines += [f"{at} {order}" for order in orders] or [f"{at} nothing to do"]
        except No as why:
            lines.append(f"{at} REFUSED: {why}")
    return lines + [f"end: {line}" for line in queue.status()]


def authorize(job_id: str, branch: str, date: str, words: str, expires: str, pairs: list[str], settings: dict, now: str, root: Path = REPO,
              round_id: str | None = None) -> dict:
    """A play job for `fleet.sh play JOB=ID`, of this checkout's commit and ROM, checked as job_auth.py will check
    it, and written into this checkout's authorized_jobs.json. It reaches a machine only when the orchestrator
    pushes that file to `dev`, and it starts players there only while `dev` also records a spending approval that
    covers players. Asked here of this checkout's settings: with a `round_id`, which the job then names, only that
    round's entry of spending.rounds covers it (job_auth.play_fault). The tool cannot know that the owner said the
    words: the orchestrator answers for that."""
    when = moment(now)
    if why := job_auth.play_fault(settings, when, round_id):
        raise No(why)
    today = when.strftime("%Y-%m-%d")
    rom = root / "app/pokeemerald.gba"
    if not rom.is_file():
        raise No("there is no built ROM here")
    commit = job_auth.git("rev-parse", "HEAD").stdout.strip()
    values = dict(pair.split("=", 1) for pair in pairs if "=" in pair)
    if len(values) != len(pairs):
        raise No("a setting is given as NAME=value, each name once")
    job = {"id": job_id, "kind": "play", "state": "authorized", "owner_yes": {"date": date, "words": words}, "expires": expires, "branch": branch,
           "commit": commit, "rom_sha1": hashlib.sha1(rom.read_bytes()).hexdigest(), "settings": values}
    if round_id is not None:
        job["round"] = round_id
    if not re.fullmatch(NAME, job_id):
        raise No("a job has an id of small letters, digits, dots and dashes")
    try:
        job["games"] = job_auth.games(values)
        job["owner_yes"]["digest"] = job_auth.digest_of(job)  # of the job as written: nothing of it is changed after this
        job_auth.settings_of(job, today, settings)
    except job_auth.No as why:
        raise No(str(why)) from None
    except KeyError as missing:
        raise No(f"it leaves open what decides the cost of its games: {missing.args[0]}") from None
    path = root / job_auth.FILE
    listed = json.loads(path.read_text())
    if any(other.get("id") == job_id for other in listed["jobs"]):
        raise No(f"{job_auth.FILE} already has a job {job_id}")
    listed["jobs"].append(job)
    path.write_text(json.dumps(listed, indent=1) + "\n")
    return job


def listed_here() -> list:
    """The authorized jobs of this checkout, for their rounds. A list that cannot be read has none here: the play line
    reads `dev`'s and refuses one it cannot read."""
    try:
        return [job for job in json.loads((REPO / job_auth.FILE).read_text())["jobs"] if isinstance(job, dict)]
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        return []


def load(path: Path) -> dict:
    if not path.exists():
        return {"about": "The queue of jobs. Written by agents/orchestrator/scheduler.py only.", "jobs": []}
    try:
        return json.loads(path.read_text())
    except (ValueError, RecursionError):
        raise No(f"{path.name} cannot be read as a queue") from None


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--queue", type=Path, default=QUEUE)
    words = parser.add_subparsers(dest="word", required=True)
    words.add_parser("status")
    a = words.add_parser("add")
    a.add_argument("file", type=Path)
    p = words.add_parser("plan")
    p.add_argument("--dry-run", action="store_true")
    e = words.add_parser("event")
    e.add_argument("what", choices=["started", "heartbeat", "done", "failed", "slot-lost", "withdrawn"])
    e.add_argument("--job", required=True)
    e.add_argument("--slot", type=int)
    e.add_argument("--reason", default="")
    e.add_argument("--session-ended", action="store_true")
    e.add_argument("--record", type=Path, help="the job's own record (run_job.py): with done or failed it frees the slot without the session being ended")
    r = words.add_parser("replay")
    r.add_argument("file", type=Path)
    z = words.add_parser("authorize")
    z.add_argument("id")
    for name in ("--branch", "--date", "--words", "--expires"):
        z.add_argument(name, required=True)
    z.add_argument("--round", help="the paid round of spending.rounds that the job belongs to")
    z.add_argument("settings", nargs="*")
    for command in (a, p, e, z):
        command.add_argument("--now" if command is not e else "--at", dest="now", default=None, help="the time, like 2026-12-30T10:00:00Z (default: now)")
    args = parser.parse_args(arguments)
    try:
        settings = conf.load(REPO / "agents/config/resources.yaml")
        # authorize reads no queue: it asks of the settings what the play line will ask of `dev`'s, and no more
        if args.word != "authorize" and (why := settings_fault(settings)):
            raise No(why)
        if args.word == "replay":
            print("\n".join(replay(json.loads(args.file.read_text()), settings)))
            return 0
        now = text_of(moment(args.now)) if getattr(args, "now", None) else now_text()
        if args.word == "authorize":
            job = authorize(args.id, args.branch, args.date, args.words, args.expires, args.settings, settings, now, round_id=args.round)
            print(f"{job['id']}: {job['games']} games on the branch {job['branch']} until {job['expires']}, written into {job_auth.FILE}. "
                  f"It can start only once that file is on `dev`, and only while `dev` records a spending approval that covers players.")
            return 0
        if args.word == "status" or (args.word == "plan" and args.dry_run):
            queue = Queue(load(args.queue), settings, ask_dev=True, listed=listed_here())
            if args.word == "status":
                print("\n".join(queue.status()))
                return 0
            orders = queue.plan(now)
            print("\n".join(orders) if orders else "nothing to do")
            print("dry run: nothing was recorded, and nothing was started")
            return 0
        with locked(args.queue):
            queue = Queue(load(args.queue), settings, ask_dev=True, listed=listed_here())
            if args.word == "add":
                plan = json.loads(args.file.read_text())
                queue.add(plan.get("jobs") if isinstance(plan, dict) else None, now)
                print("\n".join(queue.status()[-1:]))
            elif args.word == "plan":
                orders = queue.plan(now, record=True)
                print("\n".join(orders) if orders else "nothing to do")
            elif args.word == "event":
                record = None if args.record is None else read_record(args.record)
                print(f"{args.job}: {queue.event(args.what, args.job, now, args.reason, args.session_ended, args.slot, record)}")
            args.queue.write_text(json.dumps(queue.data, indent=1) + "\n")
    except (No, conf.ConfError, ValueError, KeyError, TypeError, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
