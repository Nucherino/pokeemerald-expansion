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
A command that runs longer than its kind's `minutes` is stopped with the state `timed-out`, exit code 76: the
command's own session is ended, and so is the session of every program its kind names as `detached` that this job
started. A program the command started in yet another session, which the settings do not name, is not seen.

A kind with `detached` programs (the players: their launcher returns at once and the games go on): the job lasts,
with its locks and its limit, until none of those programs that it started still runs. "It started" is read from
the mark `run` puts in its command's environment (MONOTYPE_JOB, the job's id), which every program the command
starts inherits; and only an interpreter (python, uv, a shell) with the program among its first words counts. So a
players line started by hand, an editor or a `tail` on one of those files is neither waited for nor stopped; and a
program that empties its environment before it starts another would not be seen (none of the players' tools does).

A holder is the `run` process, the command it started and the kind's detached programs. When all are gone the lock
is taken over, and the taker says so. When the `run` process is gone (killed) and the rest still runs, the lock
stays held until the job's limit; after that the next job that asks stops what is left, says so, and takes over.
A `run` that is asked to stop (SIGTERM, SIGHUP, Ctrl-C) stops its command and frees its locks first.

Emulators that no lock accounts for (a script started by hand, a player) are counted too, from /proc, so a job
waits for them as well; the tools themselves are not changed and take no lock when run by hand. That is the limit of
this file: it keeps jobs started through `run` apart from each other and from what it can see running; it does not
stop a person or an agent from starting a tool beside them. `busy` errs on the side of no build: any script of
agents/sim, tests/play or agents/players that runs in the checkout counts, also one that plays no ROM. A holders file that cannot be read stops every `run`
until it is put right; one that was deleted reads as "nothing is held".
"""
import argparse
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


def folder() -> Path:
    return Path(os.environ.get("MONOTYPE_LOCKS") or Path.home() / ".cache/monotype-locks")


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


def job_of(pid: int) -> str | None:
    """The job a process was started for: the mark in its environment. None: no mark, or its environment is not ours to read."""
    try:
        for entry in (PROC / str(pid) / "environ").read_bytes().split(b"\0"):
            if entry.startswith(MARK.encode() + b"="):
                return entry[len(MARK) + 1:].decode(errors="replace")
    except OSError:
        pass
    return None


def detached(checkout: Path, entries: list[str], job: str) -> list[int]:
    """The processes this job started that run one of these programs of this checkout (a kind's `detached` list): an
    interpreter with the program among its first words, and the job's mark in its environment."""
    wanted = {Path(os.path.realpath(checkout / entry)) for entry in entries}
    names = {path.name for path in wanted}
    return [pid for pid, _, words in (programs() if wanted else []) if pid != os.getpid() and RUNS_A_SCRIPT.fullmatch(Path(words[0]).name)
            and any(Path(word).name in names and path_of(word, pid) in wanted for word in words[1:6]) and job_of(pid) == job]


def alive(holder: dict) -> str:
    """'' when a holder is gone; otherwise what is left of it."""
    if started(holder["pid"]) == holder["started"]:
        return "running"
    rest = session_alive(holder["session"]) if holder.get("session") else []
    if rest:
        return f"its `run` is gone and its command still runs (process {', '.join(map(str, rest))})"
    left = detached(Path(holder["checkout"]), holder.get("detached") or [], holder["job"])
    return f"its `run` is gone and what its command left behind still runs (process {', '.join(map(str, left))})" if left else ""


def whole(holder) -> bool:
    return (isinstance(holder, dict) and all(isinstance(holder.get(name), str) for name in ("job", "kind", "checkout", "since"))
            and type(holder.get("pid")) is int and isinstance(holder.get("started"), (str, type(None)))
            and isinstance(holder.get("groups"), list) and all(isinstance(group, str) for group in holder["groups"])
            and type(holder.get("emulators")) is int and isinstance(holder.get("session"), (int, type(None)))
            and isinstance(holder.get("until"), (int, float, type(None))) and type(holder.get("until")) is not bool
            and isinstance(holder.get("detached", []), list) and all(isinstance(entry, str) for entry in holder.get("detached", [])))


class Locks:
    """The holders file, read and written under one guard. `clock` and `sleep` can be stand-ins in a test."""

    def __init__(self, root: Path = REPO, clock=time.time, sleep=time.sleep) -> None:
        self.root, self.clock, self.sleep = root, clock, sleep
        self.settings = resources(root)
        self.where = folder()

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
        scratch.write_text(json.dumps(holders, indent=1))
        os.replace(scratch, self.where / "holders.json")

    def living(self, holders: list[dict], say=None) -> tuple[list[dict], list[dict]]:
        """(the holders that still hold, those that are gone). With `say` (a job is asking for locks): a holder whose
        `run` is gone and whose limit is past is stopped first, with what its command left behind, and said so."""
        for h in holders if say else []:
            if started(h["pid"]) != h["started"] and h.get("until") is not None and self.clock() > h["until"] and alive(h):
                say(f"stopped what was left of the job {h['job']} ({h['kind']}): {alive(h)}, and its limit was {stamp(h['until'])}")
                self.failure(h["job"], h["kind"], "timed-out", self.clock() - h["until"], [alive(h)])
                if h.get("session"):
                    stop(h["session"])
                stop_detached(Path(h["checkout"]), h.get("detached") or [], h["job"])
        gone = [h for h in holders if not alive(h)]
        return [h for h in holders if h not in gone], gone

    def in_the_way(self, holders: list[dict], kind: dict, checkout: str) -> list[str]:
        """Why a job of this kind cannot start in this checkout now; empty when it can."""
        out = []
        for h in holders:
            shared = sorted(set(h["groups"]) & set(kind["groups"]))
            if h["checkout"] == checkout and shared:
                out.append(f"the job {h['job']} ({h['kind']}, process {h['pid']}, since {h['since']}) holds the run folders of {', '.join(shared)} in this checkout")
        sessions = {h.get("session") for h in holders} | {session_of(h["pid"]) for h in holders if started(h["pid"]) == h["started"]}
        loose = [pid for pid, session, _ in emulators() if session not in sessions]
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
        began, pid = self.clock(), pid or os.getpid()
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
                              "groups": list(kind["groups"]), "emulators": kind["emulators"], "since": stamp(self.clock()),
                              "until": None, "detached": list(kind.get("detached") or [])}
                    self.write([*holders, holder])
                    return holder
                if gone:
                    self.write(holders)
            waited = self.clock() - began
            if waited >= limit:
                self.failure(job, kind_name, "lock-timeout", waited, blocked)
                raise LockTimeout(f"the job {job} waited {round(waited)} s for its locks (the limit is {round(limit)} s) and gives up: " + "; ".join(blocked), blocked)
            self.sleep(min(self.settings["locks"]["poll_seconds"], max(limit - waited, 0.01)))

    def bind(self, job: str, session: int, until: float | None = None) -> None:
        """Records the session of the command a holder started and the time by which it must have ended, so the lock
        outlives a `run` that was killed, and not without end."""
        with self.guarded():
            holders = self.read()
            for h in holders:
                if h["job"] == job:
                    h.update(session=session, until=until)
            self.write(holders)

    def release(self, job: str) -> None:
        with self.guarded():
            self.write([h for h in self.read() if h["job"] != job])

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
        sessions = {h.get("session") for h in holders}
        for pid, session, words in emulators():
            if session not in sessions:
                out.append(f"an emulator outside the locks: process {pid}, {' '.join(words)[:160]}")
        cap = self.settings["machine"]["emulators"]
        used = sum(h["emulators"] for h in holders if alive(h)) + sum(session not in sessions for _, session, _ in emulators())
        return out + [f"{len(holders)} jobs hold locks; {used} of {cap} emulators in use; the locks are in {self.where}"]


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


def stop_detached(checkout: Path, entries: list[str], job: str) -> None:
    """Ends the sessions of what this job left running. Each was started under the job's command (the mark says so), in
    a session the command or one of its programs opened: nothing that was there before the job is in one of them."""
    for session in {session_of(pid) for pid in detached(checkout, entries, job)} - {None, os.getsid(0)}:
        stop(session)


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
    kind = locks.settings["job_kinds"][kind_name]
    limit, leaves, poll = kind["minutes"] * 60, list(kind.get("detached") or []), locks.settings["locks"]["poll_seconds"]
    child, handlers, began = None, {}, time.monotonic()

    def asked_to_stop(number, frame) -> None:
        raise Stopped(number)

    if threading.current_thread() is threading.main_thread():
        handlers = {number: signal.signal(number, asked_to_stop) for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT)}
    try:
        child = subprocess.Popen(command, cwd=root, start_new_session=True, stdout=output, stderr=subprocess.STDOUT if output else None, env={**os.environ, MARK: job})
        locks.bind(job, child.pid, time.time() + limit)
        try:
            code = child.wait(timeout=limit)
            while detached(root, leaves, job):  # the players' launcher has returned and the games go on: the job is not over
                if time.monotonic() - began > limit:
                    raise subprocess.TimeoutExpired(command, limit)
                time.sleep(poll)
            return code
        except subprocess.TimeoutExpired:
            print(f"timed-out: the job {job} ran longer than the {kind['minutes']} minutes a {kind_name} may take; it is stopped", file=sys.stderr)
            locks.failure(job, kind_name, "timed-out", limit, [])
            return TIMED_OUT
    except Stopped as asked:
        print(f"stopped: the job {job} was asked to stop ({signal.Signals(asked.args[0]).name}); its command is stopped with it", file=sys.stderr)
        return 128 + asked.args[0]
    except OSError as error:
        print(f"the command could not be started: {error}", file=sys.stderr)
        return 127
    finally:
        for number in handlers:  # nothing interrupts the clearing up
            signal.signal(number, signal.SIG_IGN)
        if child is not None and session_alive(child.pid):
            stop(child.pid)
        stop_detached(root, leaves, job)  # none is left after a job that ended by itself
        try:
            locks.release(job)
        except LocksDamaged as damaged:
            print(f"the locks of the job {job} could not be freed: {damaged}", file=sys.stderr)
        for number, before in handlers.items():
            signal.signal(number, before)


def stop(session: int) -> None:
    """Ends a command and everything it started: asked first, then made to."""
    for sign, pause in ((signal.SIGTERM, 5.0), (signal.SIGKILL, 2.0)):
        try:
            os.killpg(session, sign)
        except (ProcessLookupError, PermissionError):
            return
        until = time.monotonic() + pause
        while session_alive(session) and time.monotonic() < until:
            time.sleep(0.1)
        if not session_alive(session):
            return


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
