"""The locks of one machine: no two jobs on one group of run folders, and a count of the machine's emulators.

    python3 agents/orchestrator/locks.py status                       what holds what on this machine
    python3 agents/orchestrator/locks.py busy                         one line if something plays this checkout's ROM (app/Makefile asks)
    python3 agents/orchestrator/locks.py run --job ID --kind KIND [--wait MINUTES] -- COMMAND ...
                                                                      takes the kind's locks, runs the command, frees them

What a kind takes is in agents/config/resources.yaml: its groups of run folders (held per checkout, since every
checkout has its own agents/runs/) and its emulators (counted for the whole machine, every checkout and worktree
together, against machine.emulators). A kind is counted with the emulators its settings say; `run` does not look at
what the command really starts (the queue holds a tool's -j to its kind's number, scheduler.py). The locks are one
file, in a folder outside every checkout: ~/.cache/monotype-locks, or the folder MONOTYPE_LOCKS names.

A job that cannot have its locks waits, and not without end: after locks.wait_minutes (or --wait) it fails with
the state `lock-timeout`, exit code 74, and one line in failures.jsonl beside the locks that says what held them.
The wait is measured on a clock that only runs forward, so a clock of the machine that is set back does not stretch
it. A job asked for from inside a job that holds locks (its environment names that job) fails in the same way at
once, and is told why, when what that job holds is by itself in the way: it ends only after what it started.
A `run` that cannot read or write the locks before its command is started (a damaged holders file, a full disk, a
folder it may not write) says so in one line that begins "no locks:", starts nothing and ends with 2. A line of
failures.jsonl that cannot be written is said, and changes nothing else.
A command that runs longer than its kind's `minutes` is stopped with the state `timed-out`, exit code 76: the job's
programs in the command's own session are ended, whatever process group they are in, and so are those in the session
of every program its kind names as `detached` that this job started and that still runs. A program the command started in yet another
session, which the settings do not name, is not seen (for a kind with `detached` programs, one case below is).

What proves that a session is the job's: `run` still holds its own command's process, or a live program of the session
carries the job's mark (below). Then every program of it is the job's, also one started with an environment of its own:
a program comes into a session only by being started in it. A session with no such proof is not stopped, whatever its
number: another's program stopped is worse than the job's own left. Each signal goes to the process that was looked
at and to no later one with its number. What is still alive afterwards is counted and said, and the job's locks stay
held while a program of the command's session is, or, for a kind with `detached` programs, one of those programs or
what has outlived the first program of its session (below).

A kind with `detached` programs (the players: their launcher returns at once and the games go on): the job lasts,
with its locks and its limit, until none of those programs that it started still runs. A program of the job that is
still a shell, `setsid` or `nohup` is on its way to be one: it is waited for too, for at most STARTING_SECONDS after
the command has returned or the last such program was seen, and stopped with them at the end. "It started" is read from
the mark `run` puts in its command's environment (MONOTYPE_JOB, the job's id, and beside it MONOTYPE_JOB_LOCKS, the
folder of its locks), which every program the command starts inherits; and only an interpreter (python, uv, a shell)
with the program among its first words counts. So a players line started by hand, an editor or a `tail` on one of
those files is neither waited for nor stopped; and a program that empties its environment before it starts another would not be seen (none of the players' tools does).
A shell, `setsid` or `nohup` with the job's id counts only when its environment also names this lock folder
(MONOTYPE_JOB_LOCKS, or MONOTYPE_LOCKS: a `run` of an older version passes only that on, and inside another job that
one's MONOTYPE_JOB_LOCKS stays beside it); one that names no folder counts when this script uses the default one. No
checkout is looked at for these three: with one folder, a mark set by hand counts as this job's, is waited for and is
stopped with its session. A program of the kind's list is known by its file in this checkout and the job's id alone.
A `detached` program leads a session of its own, and what it started there is in no list once it has ended. So, for
a kind with `detached` programs, a session whose first program has ended holds the job's locks while a live program
in it has the job's id and names this lock folder, whoever opened that session. It is named, and it is not stopped
for that alone: the locks are held until it ends, also past the job's limit. Without such a program, a session whose
first program has ended is not counted, unless it has the number of the job's command: that one is counted by its
number, with the mark or without (below).

A holder is the `run` process, the command it started and the kind's detached programs. Its record names the boot of
the machine and when the `run` process and the first program of the command's session started: after a restart, or
when a number was given out again, what has the number now is not the holder. One case is left: a session that has
been given the command's number and whose own first program has already ended (as after a daemon's double fork)
cannot be told from what the command left, so it holds the locks; without the job's mark it is not stopped. Where the
boot or a start cannot be read, or an older version of this script wrote the record, the number alone says who holds
(what is stopped still needs the proof above). When all are gone the lock is taken over, and the taker says so. When the `run` process is
gone (killed) and the rest still runs, the lock stays held until the job's limit; after that the next job that asks
stops what is left, says so, and takes over. What it may not stop, or could not, it names, and the lock stays held
while it is counted as above.
A `run` that is asked to stop (SIGTERM, SIGHUP, Ctrl-C) stops its command and frees its locks first. When the locks
cannot be freed (a full disk, a damaged holders file) `run` says so and still returns the command's exit code; when
they cannot be written right after the command was started, it stops the command and says that, and what is still
alive. Programs of the command's session that it could not stop then are written down, without a limit, and hold the
locks until they end; where that cannot be written either, it says so.

Emulators that no lock accounts for (a script started by hand, a player) are counted too, from /proc, so a job
waits for them as well (one outside a job's sessions that carries a job's mark, as a player's does, is taken as
one of that job's, if it started no earlier than the job's `run` and as far as its number has room beside those in
its sessions; the rest are counted too); the tools
themselves are not changed and take no lock when run by hand. That is the limit of this file: it keeps jobs started
through `run` apart from each other and from what it can see running; it does not stop a person or an agent from starting a tool beside them. `busy` errs on the side of no
build: any script of agents/sim, tests/play or agents/players that runs in the checkout counts, also one that plays
no ROM. A holders file that cannot be read stops every `run`
until it is put right; one that was deleted reads as "nothing is held".
"""
import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
LOCK_TIMEOUT, TIMED_OUT = 74, 76  # exit codes of `run`: the locks were not had in time; the command ran too long
GUARD_SECONDS = 30  # how long anything waits for the guard of the holders file
PROC = Path("/proc")
RUNS_A_SCRIPT = re.compile(r"python[0-9.]*|uv|sh|bash|dash")
MARK = "MONOTYPE_JOB"  # in the environment of a job's command, and so of all it starts: the job's id
FOLDER_MARK = "MONOTYPE_JOB_LOCKS"  # beside it: the lock folder of the `run` that set the mark, links followed
ON_THE_WAY = ("sh", "bash", "dash", "setsid", "nohup")  # a job's program that is still one of these is being started
# How long such a program is waited for after the command returned. From fork to the program itself takes milliseconds,
# on a machine with too much to do seconds; a shell the job leaves for good must not hold the job much longer than that.
STARTING_SECONDS = 10
# A look at /proc is not one moment: a program forked during it, by a parent that ends during it, is in neither place.
# So the job is over only after this many looks in a row, so far apart, found nothing.
QUIET_LOOKS, LOOK_SECONDS = 4, 0.05
TOOLS = ("agents/sim", "tests/play", "agents/players")  # a script from here, run in a checkout, plays that checkout's ROM
# for a reader whose holders file is damaged: the processes of jobs, by their mark (a job's command and all it starts) or
# as what runs one. The [x] keeps the grep from listing itself. grep and /proc are on every machine this runs on.
JOB_PROCESSES = r"grep -Elas 'MONOTYPE_JO[B]=|locks\.py.ru[n]|run_job\.py|pre_push\.py' /proc/[0-9]*/environ /proc/[0-9]*/cmdline"


class LocksDamaged(Exception):
    """The holders file or its guard cannot be used: nothing is taken or freed."""


class Stopped(Exception):
    """`run` was asked to stop, by this signal."""


class LockTimeout(Exception):
    """The locks were not had within the limit. `held_by` says what was in the way."""

    def __init__(self, message: str, held_by: list[str]) -> None:
        super().__init__(message)
        self.held_by = held_by


def default_folder() -> Path:
    return Path.home() / ".cache/monotype-locks"


def folder() -> Path:
    return Path(os.environ.get("MONOTYPE_LOCKS") or default_folder())


def resources(root: Path = REPO) -> dict:
    return conf.load(root / "agents/config/resources.yaml")


def checkout_id(checkout: Path) -> str:
    return hashlib.sha1(str(checkout.resolve()).encode()).hexdigest()[:10]


def stamp(seconds: float) -> str:
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def started(pid: int) -> str | None:
    """When a process started, as /proc counts it: a pid that was given out again has another value. None: gone."""
    try:
        return (PROC / str(pid) / "stat").read_text().rsplit(") ", 1)[1].split()[19]
    except (OSError, IndexError):
        return None


def boot_id() -> str | None:
    """This boot of the machine, as the kernel names it. None: it cannot be read, and nothing is judged by it."""
    try:
        return (PROC / "sys/kernel/random/boot_id").read_text().strip() or None
    except OSError:
        return None


def session_alive(session: int) -> list[int]:
    """The processes still in a session: the command a `run` started, and whatever that started."""
    found = []
    for stat in PROC.glob("[0-9]*/stat"):
        try:
            fields = stat.read_text().rsplit(") ", 1)[1].split()
            if int(fields[3]) == session and fields[0] != "Z":
                found.append(int(stat.parent.name))
        except (OSError, IndexError, ValueError):
            pass
    return found


def programs() -> list[tuple[int, int, list[str]]]:
    """(pid, session, command line) of every live process on this machine that has a command line."""
    found = []
    for path in PROC.glob("[0-9]*/cmdline"):
        try:
            words = [word.decode(errors="replace") for word in path.read_bytes().split(b"\0") if word]
            fields = (path.parent / "stat").read_text().rsplit(") ", 1)[1].split()
        except (OSError, IndexError):
            continue
        if words and fields[0] != "Z":
            found.append((int(path.parent.name), int(fields[3]), words))
    return found


def emulators() -> list[tuple[int, int, list[str]]]:
    """Every live emulator on this machine: a program named mgba* (the game's emulator and the unit tests' headless
    one; not the program that only hands tests out to those)."""
    return [(pid, session, words) for pid, session, words in programs()
            if any(Path(word).name.startswith("mgba") and "hydra" not in Path(word).name for word in words[:2])]


def path_of(word: str, pid: int) -> Path | None:
    """The file a word of a process's command line names, read from that process's own folder, links followed."""
    try:
        return Path(os.path.realpath(os.path.join(os.readlink(PROC / str(pid) / "cwd"), word)))
    except (OSError, ValueError):
        return None


def in_environment(pid: int, name: str) -> str | None:
    """A variable in a process's environment. None: it has none, or its environment is not ours to read."""
    try:
        for entry in (PROC / str(pid) / "environ").read_bytes().split(b"\0"):
            if entry.startswith(name.encode() + b"="):
                return entry[len(name) + 1:].decode(errors="replace")
    except OSError:
        pass
    return None


def job_of(pid: int) -> str | None:
    """The job a process was started for: the mark in its environment."""
    return in_environment(pid, MARK)


def of_this_folder(pid: int) -> bool:
    """Whether a process's environment names the lock folder this script uses, in MONOTYPE_LOCKS or in the mark of a
    `run`. The job's own MONOTYPE_LOCKS is not outranked by the mark: a `run` of an older version passes only that on,
    and inside a job it leaves the outer job's mark in place. One that names none is of the default folder."""
    named = [value for value in (in_environment(pid, "MONOTYPE_LOCKS"), in_environment(pid, FOLDER_MARK)) if value]
    there = [path_of(value, pid) for value in named] or [Path(os.path.realpath(default_folder()))]
    return Path(os.path.realpath(folder())) in there


def detached(checkout: Path, entries: list[str], job: str) -> list[int]:
    """The processes this job started that run one of these programs of this checkout (a kind's `detached` list): an
    interpreter with the program among its first words, and the job's mark in its environment."""
    wanted = {Path(os.path.realpath(checkout / entry)) for entry in entries}
    names = {path.name for path in wanted}
    return [pid for pid, _, words in (programs() if wanted else []) if pid != os.getpid() and RUNS_A_SCRIPT.fullmatch(Path(words[0]).name)
            and any(Path(word).name in names and path_of(word, pid) in wanted for word in words[1:6]) and job_of(pid) == job]


def starting(job: str) -> list[int]:
    """The processes of this job that are still the shell, `setsid` or `nohup` which will become a program of it. By
    the mark and the lock folder: what such a process will become, and of which checkout, is not to be read from it yet."""
    return [pid for pid, _, words in programs()
            if pid != os.getpid() and Path(words[0]).name in ON_THE_WAY and job_of(pid) == job and of_this_folder(pid)]


def outlived(job: str) -> list[int]:
    """The processes of the sessions whose first program has ended and in which a live program has this job's mark and
    names this lock folder: what a `detached` program of the job may have left behind. For a kind with such programs
    they are counted, and not stopped for that alone."""
    found = programs()
    led = {pid for pid, _, _ in found}
    sessions = {session for pid, session, _ in found
                if session > 1 and session not in led and pid != os.getpid() and job_of(pid) == job and of_this_folder(pid)}
    return [pid for session in sessions for pid in session_alive(session) if pid != os.getpid()]


def session_held(holder: dict) -> int | None:
    """The session of a holder's command; None when it has none, or its number belongs to a program that started at
    another time. (The kernel gives a number out again only when nothing is left in the session of that number.)"""
    session, since = holder.get("session"), holder.get("session_started")
    now = started(session) if session and since else None
    return None if now and now != since else session


def alive(holder: dict) -> str:
    """'' when a holder is gone; otherwise what is left of it."""
    then, now = holder.get("boot"), boot_id()
    if then and now and then != now:
        return ""  # the machine was started again since: the numbers of the record name nothing of this job
    if started(holder["pid"]) == holder["started"]:
        return "running"
    session = session_held(holder)
    rest = session_alive(session) if session else []
    if rest:
        return f"its `run` is gone and its command still runs (process {', '.join(map(str, rest))})"
    entries = holder.get("detached") or []
    left = sorted({*detached(Path(holder["checkout"]), entries, holder["job"]), *(outlived(holder["job"]) if entries else [])})
    return f"its `run` is gone and what its command left behind still runs (process {', '.join(map(str, left))})" if left else ""


def whole(holder) -> bool:
    return (isinstance(holder, dict) and all(isinstance(holder.get(name), str) for name in ("job", "kind", "checkout", "since"))
            and type(holder.get("pid")) is int and isinstance(holder.get("started"), (str, type(None)))
            and isinstance(holder.get("groups"), list) and all(isinstance(group, str) for group in holder["groups"])
            and all(isinstance(holder.get(name), (str, type(None))) for name in ("boot", "session_started"))
            and type(holder.get("emulators")) is int and isinstance(holder.get("session"), (int, type(None)))
            and isinstance(holder.get("until"), (int, float, type(None))) and type(holder.get("until")) is not bool
            and isinstance(holder.get("detached", []), list) and all(isinstance(entry, str) for entry in holder.get("detached", [])))


class Locks:
    """The holders file, read and written under one guard. `clock` and `sleep` can be stand-ins in a test."""

    def __init__(self, root: Path = REPO, clock=time.time, sleep=time.sleep) -> None:
        self.root, self.clock, self.sleep = root, clock, sleep
        # what a wait is measured on: it only runs forward. A stand-in `clock` stands for it too. `clock` itself is the
        # wall clock, for what is written down and read again by other processes.
        self.timer = time.monotonic if clock is time.time else clock
        self.settings = resources(root)
        self.where = folder()
        self.told: set[str] = set()  # the jobs of which this one has said that they could not be stopped

    def guarded(self):
        """The guard of the holders file, held until the returned file is closed. Not waited for without end."""
        self.where.mkdir(parents=True, exist_ok=True)
        guard, deadline = open(self.where / "guard.lock", "a"), time.monotonic() + GUARD_SECONDS
        while True:
            try:
                fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return guard
            except BlockingIOError:
                if time.monotonic() > deadline:
                    guard.close()
                    raise LocksDamaged(f"the guard of the locks ({self.where / 'guard.lock'}) was not free for {GUARD_SECONDS} s: a process holds it and does not let go") from None
                time.sleep(0.05)

    def read(self) -> list[dict]:
        """The holders. No file: nothing is held. A file that is not a list of whole holders: LocksDamaged."""
        path = self.where / "holders.json"
        try:
            holders = json.loads(path.read_text())
        except FileNotFoundError:
            return []
        except (OSError, ValueError, RecursionError):
            holders = None
        if not isinstance(holders, list) or not all(whole(h) for h in holders):
            raise LocksDamaged(f"{path} cannot be read as the list of what holds the locks. Nothing is taken or freed until it is put right; "
                               f"delete it only when nothing that `locks.py status` could not show you is running, and never while "
                               f"`{JOB_PROCESSES}` lists a process (the processes of jobs). That command only reads. An empty list alone is "
                               f"not enough: a program started by hand or by another user may not be in it")
        return holders

    def write(self, holders: list[dict]) -> None:
        scratch = self.where / f"holders.json.{os.getpid()}.tmp"
        try:
            scratch.write_text(json.dumps(holders, indent=1))
            os.replace(scratch, self.where / "holders.json")
        except OSError:  # what was written halfway is taken away; the holders file is as it was
            with contextlib.suppress(OSError):
                scratch.unlink()
            raise

    def living(self, holders: list[dict], say=None) -> tuple[list[dict], list[dict]]:
        """(the holders that still hold, those that are gone). With `say` (a job is asking for locks): a holder whose
        `run` is gone and whose limit is past is stopped first, with what its command left behind, and said so."""
        for h in holders if say else []:
            was = alive(h) if started(h["pid"]) != h["started"] and h.get("until") is not None and self.clock() > h["until"] else ""
            if was:
                session, checkout, entries = session_held(h), Path(h["checkout"]), h.get("detached") or []
                tried = bool(session and session_alive(session) or detached(checkout, entries, h["job"]))
                if tried:
                    left = stop_all(session, checkout, entries, h["job"])
                else:  # held by nothing but what outlived a session: counted, and nothing is signalled for it, a shell there neither
                    left = outlived(h["job"]) if entries else []
                if left and h["job"] in self.told:
                    continue
                self.note(say, h["job"], h["kind"], "timed-out", self.clock() - h["until"], [was])
                if left and not tried:
                    self.told.add(h["job"])
                    say(f"nothing was tried to stop what is left of the job {h['job']} ({h['kind']}): {was}, and its limit was {stamp(h['until'])}; "
                        f"{still_run(left)}. What outlived the first program of its session is not stopped for that alone, and holds the locks until it ends")
                elif left:
                    self.told.add(h["job"])
                    say(f"could not stop all that was left of the job {h['job']} ({h['kind']}): {was}, and its limit was {stamp(h['until'])}; "
                        f"{still_run(left)}. A session without a program that carries the job's mark is not touched"
                        + ("; what outlived the first program of its session is not stopped for that alone, and holds the locks until it ends" if h.get("detached") else ""))
                else:
                    say(f"stopped what was left of the job {h['job']} ({h['kind']}): {was}, and its limit was {stamp(h['until'])}")
        gone = [h for h in holders if not alive(h)]
        return [h for h in holders if h not in gone], gone

    def in_the_way(self, holders: list[dict], kind: dict, checkout: str) -> list[str]:
        """Why a job of this kind cannot start in this checkout now; empty when it can."""
        out = []
        for h in holders:
            shared = sorted(set(h["groups"]) & set(kind["groups"]))
            if h["checkout"] == checkout and shared:
                out.append(f"the job {h['job']} ({h['kind']}, process {h['pid']}, since {h['since']}) holds the run folders of {', '.join(shared)} in this checkout")
        loose = [pid for pid, _ in unaccounted([(h, {h.get("session")} | ({session_of(h["pid"])} if started(h["pid"]) == h["started"] else set()))
                                                for h in holders])]
        used = sum(h["emulators"] for h in holders) + len(loose)
        cap = self.settings["machine"]["emulators"]
        if kind["emulators"] and used + kind["emulators"] > cap:
            held = ", ".join(f"{h['job']} {h['emulators']}" for h in holders if h["emulators"]) or "no job"
            out.append(f"{used} of this machine's {cap} emulators are in use ({held}" + (f"; {len(loose)} started outside the locks: process {', '.join(map(str, loose))}" if loose else "")
                       + f"), and this job needs {kind['emulators']}")
        return out

    def acquire(self, job: str, kind_name: str, checkout: Path | None = None, wait_seconds: float | None = None, pid: int | None = None,
                session: int | None = None, say=print) -> dict:
        """Takes the kind's locks for `job`, waiting up to the limit. Returns the holder; raises LockTimeout."""
        kinds = self.settings["job_kinds"]
        if kind_name not in kinds:
            raise KeyError(f"'{kind_name}' is not a kind of job in agents/config/resources.yaml: {', '.join(kinds)}")
        kind, checkout = kinds[kind_name], str((checkout or self.root).resolve())
        limit = self.settings["locks"]["wait_minutes"] * 60 if wait_seconds is None else wait_seconds
        began, pid = self.timer(), pid or os.getpid()
        while True:
            with self.guarded():
                holders, gone = self.living(self.read(), say)
                for h in gone:
                    say(f"took over from the job {h['job']} ({h['kind']}), whose holder (process {h['pid']}, since {h['since']}) is gone")
                if any(h["job"] == job for h in holders):
                    raise LockTimeout(f"the job {job} already holds locks on this machine: a job runs once", [job])
                blocked = self.in_the_way(holders, kind, checkout)
                if not blocked:
                    holder = {"job": job, "kind": kind_name, "pid": pid, "started": started(pid), "session": session, "checkout": checkout,
                              "boot": boot_id(), "session_started": started(session) if session else None,
                              "groups": list(kind["groups"]), "emulators": kind["emulators"], "since": stamp(self.clock()),
                              "until": None, "detached": list(kind.get("detached") or [])}
                    self.write([*holders, holder])
                    return holder
                if gone:
                    self.write(holders)
            waited, parent = self.timer() - began, self.own_job(holders)
            if parent and self.never_beside(parent, kind, checkout):
                self.note(say, job, kind_name, "lock-timeout", waited, blocked)
                raise LockTimeout(f"the job {job} is run from inside the job {parent['job']}, which holds what it needs and ends only after it: "
                                  "waiting cannot help, so it is refused at once: " + "; ".join(blocked), blocked)
            if waited >= limit:
                self.note(say, job, kind_name, "lock-timeout", waited, blocked)
                raise LockTimeout(f"the job {job} waited {round(waited)} s for its locks (the limit is {round(limit)} s) and gives up: " + "; ".join(blocked), blocked)
            self.sleep(min(self.settings["locks"]["poll_seconds"], max(limit - waited, 0.01)))

    def own_job(self, holders: list[dict]) -> dict | None:
        """The holder that this process was started for: the job its environment names, in this lock folder."""
        job, named = os.environ.get(MARK), os.environ.get(FOLDER_MARK)
        if named and os.path.realpath(named) != os.path.realpath(self.where):
            return None
        return next((h for h in holders if h["job"] == job), None)

    def never_beside(self, holder: dict, kind: dict, checkout: str) -> bool:
        """Whether this holder alone is in the way of a job of this kind, whatever else is freed."""
        same_folders = holder["checkout"] == checkout and set(holder["groups"]) & set(kind["groups"])
        too_many = kind["emulators"] and holder["emulators"] + kind["emulators"] > self.settings["machine"]["emulators"]
        return bool(same_folders or too_many)

    def bind(self, job: str, session: int, until: float | None = None) -> None:
        """Records the session of the command a holder started and the time by which it must have ended, so the lock
        outlives a `run` that was killed, and not without end."""
        with self.guarded():
            holders = self.read()
            for h in holders:
                if h["job"] == job:
                    h.update(session=session, session_started=started(session), until=until)
            self.write(holders)

    def release(self, job: str) -> None:
        with self.guarded():
            self.write([h for h in self.read() if h["job"] != job])

    def leave(self, job: str, session: int | None = None, since: str | None = None) -> None:
        """In place of release(), when programs of the job could not be stopped or are not to be: the holder counts as
        one whose `run` is gone, also while this process goes on, so the lock is held until those programs have ended.
        `session` and `since`: the command's, while programs are left in it; also where bind() never wrote them. Without
        a `session` the record keeps the one it has."""
        given = {"session": session, "session_started": since} if session else {}
        with self.guarded():
            self.write([{**h, "started": "ended", **given} if h["job"] == job else h for h in self.read()])

    def note(self, say, job: str, kind: str, state: str, seconds: float, held_by: list[str]) -> None:
        """failure(), where a log that cannot be written must not take the place of what happened."""
        try:
            self.failure(job, kind, state, seconds, held_by)
        except OSError as error:
            say(f"failures.jsonl does not have that: {error}")

    def failure(self, job: str, kind: str, state: str, seconds: float, held_by: list[str]) -> None:
        self.where.mkdir(parents=True, exist_ok=True)
        with open(self.where / "failures.jsonl", "a") as log:
            log.write(json.dumps({"job": job, "kind": kind, "state": state, "seconds": round(seconds), "held_by": held_by, "at": stamp(self.clock())}) + "\n")

    def status(self) -> list[str]:
        with self.guarded():
            holders = self.read()
        out = []
        for h in holders:
            what = ", ".join(filter(None, [f"the run folders of {', '.join(h['groups'])}" if h["groups"] else "", f"{h['emulators']} emulators" if h["emulators"] else ""]))
            out.append(f"{h['job']} ({h['kind']}): {what or 'nothing'}, in {h['checkout']}, since {h['since']}, process {h['pid']}: {alive(h) or 'gone (the next job takes over)'}")
        living = [h for h in holders if alive(h)]
        loose = unaccounted([(h, {h.get("session")}) for h in living])
        out += [f"an emulator outside the locks: process {pid}, {' '.join(words)[:160]}" for pid, words in loose]
        cap = self.settings["machine"]["emulators"]
        used = sum(h["emulators"] for h in living) + len(loose)
        return out + [f"{len(holders)} jobs hold locks; {used} of {cap} emulators in use; the locks are in {self.where}"]


def unaccounted(holders: list[tuple[dict, set]]) -> list[tuple[int, list[str]]]:
    """(pid, command line) of every emulator that no holder's number accounts for. `holders`: each one that holds now,
    with its sessions. An emulator in one of those sessions is accounted for. One outside them all that carries a
    holder's mark is too, as long as that holder's number has room beside those that run in its sessions, and only if
    it started no earlier than the holder's `run`: an older one is left from an earlier try of the same id. A record
    that `leave` wrote names no start, and there the mark alone says."""
    found, sessions, room, since = emulators(), set(), {}, {}
    for h, own in holders:
        sessions |= own
        since[h["job"]] = int(h["started"]) if str(h["started"]).isdigit() else None
        room[h["job"]] = h["emulators"] - sum(session in own for _, session, _ in found)
    out = []
    for pid, session, words in found:
        if session in sessions:
            continue
        job = job_of(pid)
        if room.get(job, 0) > 0 and of_this_folder(pid) and (since[job] is None or int(started(pid) or -1) >= since[job]):
            room[job] -= 1
        else:
            out.append((pid, words))
    return out


def session_of(pid: int) -> int | None:
    try:
        return os.getsid(pid)
    except OSError:
        return None


def busy(checkout: Path = REPO) -> str:
    """One line when something plays a ROM of this checkout; '' otherwise. Looked at: an emulator with a game in the
    checkout's run folders or with the built ROM itself (whatever way its command line names the file); a tool
    that plays the ROM and runs from this checkout, also between two of its emulators; a job that holds emulators
    for this checkout."""
    root = Path(os.path.realpath(checkout))
    for pid, _, words in emulators():
        for word in words:
            game = path_of(word, pid)
            if game and (root / "agents/runs" in game.parents or (game.suffix == ".gba" and game.parent == root / "app")):
                return f"no build now: an emulator (process {pid}) plays {game}. A rebuild would change the game under it. Wait for its job, or stop that job."
    for pid, _, words in programs():
        if pid == os.getpid() or not RUNS_A_SCRIPT.fullmatch(Path(words[0]).name):
            continue
        for word in words[1:4]:
            tool = path_of(word, pid) if word.endswith((".py", ".sh")) else None
            if tool and any(root / folder in tool.parents for folder in TOOLS):
                return (f"no build now: {tool.relative_to(root)} runs in this checkout (process {pid}) and plays its ROM, also between two of its "
                        f"emulators. Wait for it, or stop it.")
    try:
        locks = Locks(checkout if (checkout / "agents/config/resources.yaml").is_file() else REPO)
        with locks.guarded():
            holders = locks.read()
    except (OSError, conf.ConfError, KeyError, LocksDamaged) as error:  # the build is not stopped by a fault of the locks: what /proc shows is what is known
        print(f"locks.py busy: the locks could not be read ({error}); only the running programs were looked at", file=sys.stderr)
        return ""
    for h in holders:
        if Path(os.path.realpath(h["checkout"])) == root and h["emulators"] and alive(h):
            return (f"no build now: the job {h['job']} ({h['kind']}, process {h['pid']}, since {h['since']}) plays this checkout's ROM, "
                    f"also between two of its emulators. Wait for it, or stop it.")
    return ""


def signalled(pid: int, since: str | None, session: int, sign: int) -> None:
    """Sends the signal if the process that started at `since` still has this number and is in this session. The handle
    is taken before the look and stays with its process: if that one ends and the number is given out again, before the
    look or after it, nothing is signalled. Without such handles (a kernel before 5.3) nothing is signalled at all."""
    if pid in (1, os.getpid()):
        return
    try:
        handle = os.pidfd_open(pid)
    except OSError:
        return
    try:
        if since is not None and started(pid) == since and session_of(pid) == session:
            signal.pidfd_send_signal(handle, sign)
    except OSError:  # it has ended, or it is another user's
        pass
    finally:
        os.close(handle)


def stop(session: int, job: str, ours: bool = False) -> list[int]:
    """Ends a session of this job, in whatever process groups its programs are: asked first, then made to. Returns what is
    still alive in it. `ours`: the caller knows the session is the job's. Otherwise a live program with the job's mark
    must be in it, or one that was seen beside such a program: while one of them lives, the number is no other session's.
    Refused: what is no session's number, process 1's, and this process's own session and group."""
    if type(session) is not int or session <= 1:
        return []
    if session in (os.getsid(0), os.getpgrp()):
        return session_alive(session)
    known: set[tuple[int, str | None]] = set()
    for sign, pause in ((signal.SIGTERM, 5.0), (signal.SIGKILL, 2.0)):
        until, asked, quiet = time.monotonic() + pause, set(), 0
        while time.monotonic() < until:  # again and again: what a program starts meanwhile is asked as well
            rest = {(pid, started(pid)) for pid in session_alive(session)}
            if not rest:
                return []
            if ours or any(started(pid) == since and ((pid, since) in known or job_of(pid) == job) for pid, since in rest):  # after the list was read
                known |= rest
                for pid, since in sorted(rest - asked, key=lambda one: (one[0] != session, one[0])):  # the first program first: it starts no more
                    signalled(pid, since, session, sign)
                asked, quiet = asked | rest, 0
            else:
                quiet += 1  # a program that is just being started has no environment to read for a moment
                if quiet == QUIET_LOOKS:
                    return session_alive(session)
            time.sleep(0.1)
    return session_alive(session)


def stop_all(session: int | None, checkout: Path, entries: list[str], job: str, ours: bool = False) -> list[int]:
    """Ends what a job left: its command's session, then the sessions of its detached programs and of what is on the way
    to be one. The mark says that each of those was started under the job's command, in a session the command or one of its
    programs opened. It is as good as the id is one job's: see the opening text. Returns what is still alive, also
    what outlived the first program of its session and so is not stopped here."""
    left = stop(session, job, ours) if session else []
    pids = detached(checkout, entries, job) + starting(job) if entries else []
    for other in {session_of(pid) for pid in pids} - {None, session, os.getsid(0)}:
        left += stop(other, job)
    if entries:
        left += [pid for pid in outlived(job) if pid not in left]
    return left


def still_run(left: list[int]) -> str:
    return f"{len(left)} still alive (process {', '.join(map(str, left))})"


def ended(child: subprocess.Popen, seconds: float) -> bool:
    """Whether the command ends in this time. It is not cleared away: while its process is kept, the kernel gives neither
    its number nor its session's to another, so all that is in that session is the job's."""
    until, pause = time.monotonic() + seconds, 0.0005
    try:
        while os.waitid(os.P_PID, child.pid, os.WEXITED | os.WNOWAIT | os.WNOHANG) is None:
            if time.monotonic() >= until:
                return False
            time.sleep(pause)
            pause = min(pause * 2, 0.05)
    except ChildProcessError:  # this process was started with SIGCHLD ignored: the kernel clears every child away itself
        pass
    return True


def games_over(root: Path, leaves: list[str], job: str, poll: float, ends: float) -> bool:
    """Waits until none of the kind's detached programs that this job started runs or is being started. False: the time
    `ends` came first."""
    quiet, late = 0, time.monotonic() + STARTING_SECONDS
    while leaves and quiet < QUIET_LOOKS:
        on_the_way = starting(job) and time.monotonic() < late  # looked at first: what is not on the way any more is there to be seen below
        if detached(root, leaves, job):
            quiet, late, pause = 0, time.monotonic() + STARTING_SECONDS, poll
        else:
            quiet, pause = 0 if on_the_way else quiet + 1, LOOK_SECONDS
        if not quiet and time.monotonic() > ends:
            return False
        time.sleep(pause)
    return True


def run(job: str, kind_name: str, command: list[str], wait_minutes: float | None = None, root: Path = REPO, output=None) -> int:
    """Takes the locks, runs the command in a session of its own, waits for the programs its kind says it leaves
    running, frees the locks. Returns the command's exit code; LOCK_TIMEOUT; TIMED_OUT when the job lasted longer
    than its kind allows (what is left of it is stopped); 128 + N when this process was asked to stop by signal N
    (the command is stopped first). `output`: an open file that gets what the command prints."""
    try:
        locks = Locks(root)
        locks.acquire(job, kind_name, root, None if wait_minutes is None else wait_minutes * 60, say=lambda line: print(line, file=sys.stderr))
    except LockTimeout as gave_up:
        print(f"lock-timeout: {gave_up}", file=sys.stderr)
        return LOCK_TIMEOUT
    except KeyError as unknown:
        print(unknown.args[0], file=sys.stderr)
        return 2
    except LocksDamaged as damaged:
        print(f"no locks: {damaged}", file=sys.stderr)
        return 2
    except OSError as error:  # nothing was started, and a holders file is written whole or not at all
        print(f"no locks: the locks of the job {job} could not be taken: {error}. Its command was not started", file=sys.stderr)
        return 2
    kind = locks.settings["job_kinds"][kind_name]
    limit, leaves, poll = kind["minutes"] * 60, list(kind.get("detached") or []), locks.settings["locks"]["poll_seconds"]
    child, handlers, began, code, first, unbound = None, {}, time.monotonic(), 127, None, None  # 127: what is returned when the command cannot be started

    def asked_to_stop(number, frame) -> None:
        raise Stopped(number)

    if threading.current_thread() is threading.main_thread():
        handlers = {number: signal.signal(number, asked_to_stop) for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT)}
    try:
        try:
            child = subprocess.Popen(command, cwd=root, start_new_session=True, stdout=output, stderr=subprocess.STDOUT if output else None, env={**os.environ, MARK: job, FOLDER_MARK: os.path.realpath(locks.where)})
            first = started(child.pid)
        except OSError as error:
            print(f"the command could not be started: {error}", file=sys.stderr)
        if child is not None:
            try:
                locks.bind(job, child.pid, time.time() + limit)
            except (LocksDamaged, OSError) as error:  # a command whose lock would not outlive this process does not go on
                unbound = error
        if child is not None and not unbound:
            # the players' launcher may have returned and the games go on: then the job is not over
            if not (ended(child, limit) and games_over(root, leaves, job, poll, began + limit)):
                code = TIMED_OUT
                print(f"timed-out: the job {job} ran longer than the {kind['minutes']} minutes a {kind_name} may take; it is stopped", file=sys.stderr)
                try:
                    locks.failure(job, kind_name, "timed-out", limit, [])
                except OSError as error:
                    print(f"failures.jsonl does not have that: {error}", file=sys.stderr)
            else:
                code = None  # its own, read below
    except Stopped as asked:
        print(f"stopped: the job {job} was asked to stop ({signal.Signals(asked.args[0]).name}); its command is stopped with it", file=sys.stderr)
        code = 128 + asked.args[0]
    finally:
        for number in handlers:  # nothing interrupts the clearing up
            signal.signal(number, signal.SIG_IGN)
        by_itself = child is not None and ended(child, 0)
        left = stop_all(child.pid, root, leaves, job, ours=first is not None and started(child.pid) == first) if child is not None else []  # none is left after a job that ended by itself
        rest = child is not None and bool(session_alive(child.pid))
        held = rest or child is not None and bool(leaves and (detached(root, leaves, job) or outlived(job)))
        own = child.poll() if child is not None else None
        fate = "was not started" if child is None else f"ran and ended with exit code {own}" if by_itself else "could not be stopped" if own is None else "was stopped"
        code = own if code is None else code
        if left:
            print(f"the job {job} is over, and of its programs {still_run(left)}", file=sys.stderr)
        if unbound:
            code = own if by_itself and not leaves else 2  # a launcher's own exit code says nothing of the games that were stopped
            print(f"no locks: the command of the job {job} was started, then the locks could not be written: {unbound}. The command "
                  + ("has ended" if left and fate == "was stopped" else fate)  # "was stopped": only when nothing is left
                  + (f", and of the job's programs {still_run(left)}" if left else ", and what it left running was stopped" if leaves and by_itself else ""), file=sys.stderr)
        try:
            if held:
                locks.leave(job, child.pid if rest else None, first if rest else None)
            else:
                locks.release(job)
        except (LocksDamaged, OSError) as error:
            if not unbound:
                print(f"the locks of the job {job} could not be freed: {error}. Its command {fate}", file=sys.stderr)
            elif rest:
                print(f"the record of the job {job} could not be written either ({error}): it does not name the command's session, so the locks "
                      f"may read as free once this `run` has ended, while {still_run(left)}", file=sys.stderr)
        for number, before in handlers.items():
            signal.signal(number, before)
    return code


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    words = parser.add_subparsers(dest="word", required=True)
    words.add_parser("status")
    b = words.add_parser("busy")
    b.add_argument("--checkout", type=Path, default=REPO)
    r = words.add_parser("run")
    r.add_argument("--job", required=True)
    r.add_argument("--kind", required=True)
    r.add_argument("--wait", type=float, help="minutes to wait for the locks (default: locks.wait_minutes)")
    r.add_argument("command", nargs=argparse.REMAINDER)
    a = parser.parse_args(arguments)
    if a.word == "status":
        try:
            print("\n".join(Locks().status()))
        except LocksDamaged as damaged:
            print(f"no locks: {damaged}", file=sys.stderr)
            return 2
        return 0
    if a.word == "busy":
        try:
            line = busy(a.checkout)
        except Exception as error:  # the build's guard must not stop every build because of a fault of its own
            print(f"locks.py busy could not look ({type(error).__name__}: {error}); nothing is refused", file=sys.stderr)
            return 0
        if line:
            print(line)
        return 1 if line else 0
    command = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not command:
        parser.error("run needs a command after --")
    return run(a.job, a.kind, command, a.wait)


if __name__ == "__main__":
    sys.exit(main())
