"""The queue of jobs for this machine and the pool of cloud slots. It decides and records. It starts nothing.

    python3 agents/orchestrator/scheduler.py status
    python3 agents/orchestrator/scheduler.py add PLAN.json            jobs into the queue; a job that may not be queued refuses the whole file
    python3 agents/orchestrator/scheduler.py plan --dry-run [--now T] which waiting job would go where now, what is held and why; writes nothing
    python3 agents/orchestrator/scheduler.py plan [--now T]           the same, and records each job it gives a slot as assigned
    python3 agents/orchestrator/scheduler.py event started|heartbeat|done|failed|slot-lost --job ID [--at T] [--reason WHY] [--session-ended]
    python3 agents/orchestrator/scheduler.py replay FILE              a made-up queue and a made-up day, with a made-up clock: prints every decision, writes nothing
    python3 agents/orchestrator/scheduler.py authorize ID --branch B --date D --words "..." --expires E NAME=value ...
                                                                      a play job for `fleet.sh play JOB=ID`, written into authorized_jobs.json

Nothing here starts a session, a machine or a tool, and nothing here runs by itself: `plan` prints orders, and the
orchestrator's session carries them out and records what happened with `event`. While no session of the
orchestrator is awake, nothing is planned and nothing is noticed. The queue is agents/orchestrator/queue.json; a
machine reads it as the branch `dev` has it on GitHub (run_job.py), so an order reaches a machine only once the
orchestrator has pushed it there.

What the queue keeps to (agents/config/resources.yaml has the numbers):
- the order of priorities, the owner's seven and then the idle simulator work; inside one priority, first come;
- no job is taken from a slot once it has one, and simulation never takes the first `test_slots` slots;
- a job for the pool, a job that needs model sessions and every simulator job needs the owner's dated yes, and a
  job for the pool or with model sessions also the recorded spending approval; without them it is held, with
  the reason, and never planned;
- idle simulator work: only when `idle_simulator_allowed` is true, on at most `idle_simulator_slots` slots, after
  everything else that waits has been placed;
- a job is queued once: the same key (for the simulator: its experiment hash and its lines) is refused unless the
  job says it is a repeat on purpose; a retired tuning profile is refused;
- every job names its commit and its ROM by their full sha1, and its command starts, word for word, as one of its
  kind's commands;
- a running job that misses two "still running" files, or runs longer than its kind's minutes, is reported, not
  touched; a failed or lost job goes back in the queue once per retry, and after that it is stopped and the
  plan asks for a ticket; a lost slot gives its job back only when its old session has been ended.
"""
import argparse
import copy
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import job_auth  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
QUEUE = REPO / "agents/orchestrator/queue.json"
HEARTBEAT_MINUTES = 15  # a machine writes its "still running" file at least this often; two missed: look
SHA = r"[0-9a-f]{40}"
WORD = r"[A-Za-z0-9_./=,:+@%-]+"  # what a word of a job's command may be made of
OPEN = ("waiting", "assigned", "running")


class No(Exception):
    """The reason something is refused."""


def moment(text: str) -> datetime.datetime:
    try:
        return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(datetime.timezone.utc)
    except (ValueError, AttributeError):
        raise No(f"'{text}' is not a time like 2026-12-30T10:00:00Z") from None


def text_of(when: datetime.datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def now_text() -> str:
    return text_of(datetime.datetime.now(datetime.timezone.utc))


def minutes(later: str, earlier: str) -> float:
    return (moment(later) - moment(earlier)).total_seconds() / 60


def dated_yes(yes, today: str) -> bool:
    """A day up to today and the owner's words."""
    return (isinstance(yes, dict) and job_auth.day(yes.get("date")) is not None and yes["date"] <= today[:10]
            and isinstance(yes.get("words"), str) and bool(yes["words"].strip()))


def spending_ok(settings: dict, today: str) -> str:
    """'' when the owner's spending approval is recorded in full; otherwise what is missing."""
    s = settings.get("spending", {})
    if s.get("approved") is not True:
        return "no spending approval is recorded in agents/config/resources.yaml (spending.approved is not true)"
    if not dated_yes({"date": s.get("approved_on"), "words": s.get("owner_words")}, today):
        return "the spending approval has no day and no words of the owner (spending.approved_on, spending.owner_words)"
    if not isinstance(s.get("allowance_checked"), str) or not s["allowance_checked"].strip():
        return "the spending approval does not say how the allowance was checked (spending.allowance_checked)"
    if not s.get("marks") or not all(type(mark) is int and mark > 0 for mark in s["marks"]):
        return "the spending approval has no marks at which to stop and ask (spending.marks)"
    return ""


class Queue:
    """The queue as a dict ({"jobs": [...]}) with the settings it is judged by. Every time is given, never taken
    from the machine's clock, so a made-up day plays the same every time."""

    def __init__(self, data: dict, settings: dict) -> None:
        self.data, self.settings = data, settings
        self.data.setdefault("jobs", [])

    # -- reading ---------------------------------------------------------------------------------------------------
    def kind(self, job: dict) -> dict:
        return self.settings["job_kinds"][job["kind"]]

    def job(self, job_id: str) -> dict:
        for job in self.data["jobs"]:
            if job["id"] == job_id:
                return job
        raise No(f"the queue has no job {job_id}")

    def rank(self, job: dict) -> int:
        return self.settings["priorities"].index(self.kind(job)["priority"])

    def is_sim(self, job: dict) -> bool:
        return "sim" in self.kind(job)["groups"]

    def is_idle(self, job: dict) -> bool:
        return self.kind(job)["priority"] == "idle-simulator"

    def busy_slots(self) -> dict[int, str]:
        return {job["slot"]: job["id"] for job in self.data["jobs"] if job["state"] in ("assigned", "running") and job.get("slot")}

    def held(self, job: dict, now: str) -> str:
        """Why a waiting job may not be planned at all; '' when it may."""
        kind, yes = self.kind(job), dated_yes(job.get("owner_yes"), now)
        paid = job["where"] == "pool" or kind["needs_model"]
        if self.is_idle(job) and self.settings["pool"].get("idle_simulator_allowed") is not True:
            return "idle simulator work is not allowed yet (pool.idle_simulator_allowed): the owner has approved no list of it"
        if self.is_sim(job) and not yes:
            return "no simulator work without the owner's approval: the job has no dated yes of the owner"
        if paid and not yes:
            return "it costs tokens (a cloud slot or model sessions) and has no dated yes of the owner"
        if paid and spending_ok(self.settings, now):
            return spending_ok(self.settings, now)
        return ""

    # -- adding ----------------------------------------------------------------------------------------------------
    def command_fault(self, job: dict) -> str:
        """'' when the job's command is one its kind may run: it starts as one of the kind's commands, word for word."""
        starts, command = self.settings["job_kinds"][job["kind"]].get("commands"), job.get("command")
        if starts is None:
            return f"the kind {job['kind']} has no commands in agents/config/resources.yaml"
        if not isinstance(command, list) or not all(isinstance(word, str) and re.fullmatch(WORD, word) for word in command):
            return "its command is not a list of plain words"
        if not starts and command:
            return f"a {job['kind']} job is a session's own work and has no command"
        if starts and not any(command[:len(start)] == start for start in starts):
            return f"its command does not start as a {job['kind']} may: " + " | ".join(" ".join(start) for start in starts)
        return ""

    def refusal(self, job: dict) -> str:
        """Why a job may not be queued; '' when it may."""
        kinds = self.settings["job_kinds"]
        if not isinstance(job, dict) or not isinstance(job.get("id"), str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,63}", job["id"]):
            return "a job has an id of small letters, digits, dots and dashes"
        if any(other["id"] == job["id"] for other in self.data["jobs"]):
            return f"the queue already has a job {job['id']}"
        if job.get("kind") not in kinds:
            return f"'{job.get('kind')}' is not a kind of job in agents/config/resources.yaml"
        if job.get("where") not in ("here", "pool"):
            return "a job says where it runs: here (the orchestrator's machine) or pool (a cloud slot)"
        if not re.fullmatch(SHA, str(job.get("commit"))) or not re.fullmatch(SHA, str(job.get("rom_sha1"))):
            return "a job names its commit and its ROM by their full sha1"
        why = self.command_fault(job)
        if why:
            return why
        command = job["command"]
        retired = [profile for profile in self.settings.get("retired_profiles", []) if profile == job.get("profile") or any(profile in word for word in command)]
        if retired:
            return f"it uses the tuning profile {retired[0]}, which was made for an earlier game and is retired"
        if not isinstance(job.get("key"), str) or not job["key"].strip():
            return "a job has a key that says what it measures or checks, so that nothing is asked twice"
        same = [other["id"] for other in self.data["jobs"] if other.get("key") == job["key"]]
        if same and job.get("repeat_on_purpose") is not True:
            return f"the job {same[0]} already has its key ({job['key']}): the same work is not queued twice unless the job says repeat_on_purpose"
        slot = job.get("pin_slot")
        if slot is not None and (type(slot) is not int or not 1 <= slot <= self.settings["pool"]["slots"] or job["where"] != "pool"):
            return "pin_slot is the number of one of the pool's slots, for a pool job"
        if job.get("owner_yes") is not None and not dated_yes(job["owner_yes"], "9999-12-31"):
            return "its owner_yes is not a day and the owner's words"
        return ""

    def add(self, jobs: list, now: str) -> None:
        """All of them or none."""
        before = copy.deepcopy(self.data["jobs"])
        for job in jobs:
            why = self.refusal(job)
            if why:
                self.data["jobs"] = before
                raise No(f"{job.get('id', 'a job') if isinstance(job, dict) else 'a job'}: {why}")
            kept = {name: job[name] for name in ("id", "kind", "where", "commit", "rom_sha1", "command", "key", "profile", "repeat_on_purpose",
                                                 "pin_slot", "owner_yes", "round", "note") if name in job}
            self.data["jobs"].append({**kept, "state": "waiting", "tries": 0, "slot": None, "added": now, "history": [f"{now} queued"]})

    # -- planning --------------------------------------------------------------------------------------------------
    def plan(self, now: str, record: bool = False) -> list[str]:
        """The orders for this moment, most urgent first. With `record`, a job given a slot becomes `assigned`."""
        orders, pool = [], self.settings["pool"]
        for job in self.data["jobs"]:
            if job["state"] != "running":
                continue
            where = f"slot {job['slot']}" if job.get("slot") else "this machine"
            silent, ran = minutes(now, job.get("heartbeat", job["started"])), minutes(now, job["started"])
            if job.get("slot") and silent > 2 * HEARTBEAT_MINUTES:
                orders.append(f"LOOK: {job['id']} on {where} has sent no 'still running' file for {round(silent)} minutes (two are missed after "
                              f"{2 * HEARTBEAT_MINUTES}): look at that session. If it is gone: end it, then `event slot-lost --job {job['id']} --session-ended`.")
            if ran > self.kind(job)["minutes"]:
                orders.append(f"STOP: {job['id']} on {where} has run {round(ran)} minutes, and a {job['kind']} may take {self.kind(job)['minutes']}: "
                              f"stop it, then `event failed --job {job['id']} --reason timed-out`.")
        for job in self.data["jobs"]:
            if job["state"] == "stopped" and not job.get("ticket_asked"):
                orders.append(f"TICKET: {job['id']} failed {job['tries']} times ({job.get('reason', 'no reason given')}) and is stopped: open a ticket for it.")
                if record:
                    job["ticket_asked"] = True
        busy = self.busy_slots()
        free = [slot for slot in range(1, pool["slots"] + 1) if slot not in busy]
        idle_now = sum(1 for job in self.data["jobs"] if job["state"] in ("assigned", "running") and self.is_idle(job))
        waiting = sorted((job for job in self.data["jobs"] if job["state"] == "waiting"), key=lambda job: (self.rank(job), self.data["jobs"].index(job)))
        for job in waiting:
            why = self.held(job, now)
            if why:
                orders.append(f"HELD: {job['id']} ({job['kind']}): {why}.")
                continue
            if job["where"] == "here":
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
            idle_now += self.is_idle(job)
            orders.append(f"START: slot {slot} takes {job['id']} ({job['kind']}) at commit {job['commit'][:10]}: a session with the brief "
                          f"agents/orchestrator/WORKER.md and the line `python3 agents/orchestrator/run_job.py {job['id']} --slot {slot}`.")
            if record:
                job.update(state="assigned", slot=slot, assigned=now)
                job["history"].append(f"{now} assigned to slot {slot}")
        return orders

    # -- what happened ---------------------------------------------------------------------------------------------
    def event(self, what: str, job_id: str, at: str, reason: str = "", session_ended: bool = False, slot: int | None = None) -> str:
        """Records one thing that happened to a job. Returns what became of the job."""
        job = self.job(job_id)
        moment(at)
        if what == "started":
            if job["state"] not in ("assigned", "waiting") or (job["state"] == "waiting" and job["where"] != "here"):
                raise No(f"{job_id} is {job['state']}: only a job that has a slot, or one that runs here, is started")
            if job["state"] == "waiting" and self.held(job, at):
                raise No(f"{job_id} may not start: {self.held(job, at)}")
            if slot is not None and job.get("slot") not in (None, slot):
                raise No(f"{job_id} was given slot {job['slot']}, not slot {slot}")
            job.update(state="running", started=at, heartbeat=at)
            said = f"started{'' if not job.get('slot') else f' on slot {job["slot"]}'}"
        elif what == "heartbeat":
            if job["state"] != "running":
                raise No(f"{job_id} is {job['state']}, not running")
            job["heartbeat"] = at
            return "still running"
        elif what == "done":
            if job["state"] != "running":
                raise No(f"{job_id} is {job['state']}, not running")
            job.update(state="done", ended=at, slot=None)
            said = "done"
        elif what in ("failed", "slot-lost"):
            if job["state"] not in ("running", "assigned"):
                raise No(f"{job_id} is {job['state']}: only a job with a slot, or one that runs, fails or loses its slot")
            if what == "slot-lost" and not session_ended:
                raise No(f"{job_id}: end the old session of slot {job.get('slot')} first (a failed push looks the same as a dead machine), then say --session-ended")
            job["tries"] += 1
            job["reason"] = reason or ("the slot was lost" if what == "slot-lost" else "no reason given")
            again = job["tries"] <= self.kind(job)["retries"]
            job.update(state="waiting" if again else "stopped", slot=None)
            said = (f"{what} ({job['reason']}), try {job['tries']}: " + ("back in the queue" if again else "stopped, a ticket is asked for"))
        else:
            raise No(f"'{what}' is not something that happens to a job")
        job["history"].append(f"{at} {said}")
        return said

    def status(self) -> list[str]:
        out = []
        for job in self.data["jobs"]:
            where = "here" if job["where"] == "here" else f"slot {job['slot']}" if job.get("slot") else "pool"
            out.append(f"{job['id']}: {job['state']}, {job['kind']}, {where}, try {job['tries']}" + (f", {job['reason']}" if job.get("reason") else ""))
        counts = ", ".join(f"{sum(job['state'] == state for job in self.data['jobs'])} {state}" for state in ("waiting", "assigned", "running", "done", "stopped"))
        return out + [f"{len(self.data['jobs'])} jobs: {counts}"]


def replay(script: dict, settings: dict) -> list[str]:
    """Plays a made-up day: the script's queue, its changes to the settings (in memory only), and its steps, each at
    its own time: `add` jobs, an `event`, or `plan`. Returns every line; a refusal is a line too."""
    settings = copy.deepcopy(settings)
    for section, values in script.get("settings", {}).items():
        settings[section] = {**settings.get(section, {}), **values} if isinstance(values, dict) else values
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


def authorize(job_id: str, branch: str, date: str, words: str, expires: str, pairs: list[str], settings: dict, today: str, root: Path = REPO) -> dict:
    """A play job for `fleet.sh play JOB=ID`, of this checkout's commit and ROM, checked as job_auth.py will check
    it, and written into this checkout's authorized_jobs.json. It reaches a machine only when the orchestrator
    pushes that file to `dev`. The tool cannot know that the owner said the words: the orchestrator answers for that."""
    if spending_ok(settings, today):
        raise No(spending_ok(settings, today))
    rom = root / "app/pokeemerald.gba"
    if not rom.is_file():
        raise No("there is no built ROM here")
    commit = job_auth.git("rev-parse", "HEAD").stdout.strip()
    values = dict(pair.split("=", 1) for pair in pairs if "=" in pair)
    if len(values) != len(pairs):
        raise No("a setting is given as NAME=value")
    job = {"id": job_id, "kind": "play", "state": "authorized", "owner_yes": {"date": date, "words": words}, "expires": expires, "branch": branch,
           "commit": commit, "rom_sha1": hashlib.sha1(rom.read_bytes()).hexdigest(), "settings": values}
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,63}", job_id):
        raise No("a job has an id of small letters, digits, dots and dashes")
    try:
        job["games"] = job_auth.games(values)
        job_auth.settings_of(job, today)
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


def load(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {"about": "The queue of jobs. Written by agents/orchestrator/scheduler.py only.", "jobs": []}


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
    e.add_argument("what", choices=["started", "heartbeat", "done", "failed", "slot-lost"])
    e.add_argument("--job", required=True)
    e.add_argument("--slot", type=int)
    e.add_argument("--reason", default="")
    e.add_argument("--session-ended", action="store_true")
    r = words.add_parser("replay")
    r.add_argument("file", type=Path)
    z = words.add_parser("authorize")
    z.add_argument("id")
    for name in ("--branch", "--date", "--words", "--expires"):
        z.add_argument(name, required=True)
    z.add_argument("settings", nargs="*")
    for command in (a, p, e, z):
        command.add_argument("--now" if command is not e else "--at", dest="now", default=None, help="the time, like 2026-12-30T10:00:00Z (default: now)")
    args = parser.parse_args(arguments)
    try:
        settings = conf.load(REPO / "agents/config/resources.yaml")
        if args.word == "replay":
            print("\n".join(replay(json.loads(args.file.read_text()), settings)))
            return 0
        now = text_of(moment(args.now)) if getattr(args, "now", None) else now_text()
        if args.word == "authorize":
            job = authorize(args.id, args.branch, args.date, args.words, args.expires, args.settings, settings, now[:10])
            print(f"{job['id']}: {job['games']} games on the branch {job['branch']} until {job['expires']}, written into {job_auth.FILE}. "
                  f"It can start only once that file is on `dev`.")
            return 0
        queue = Queue(load(args.queue), settings)
        if args.word == "status":
            print("\n".join(queue.status()))
            return 0
        if args.word == "add":
            queue.add(json.loads(args.file.read_text())["jobs"], now)
            print("\n".join(queue.status()[-1:]))
        elif args.word == "plan":
            orders = queue.plan(now, record=not args.dry_run)
            print("\n".join(orders) if orders else "nothing to do")
            if args.dry_run:
                print("dry run: nothing was recorded, and nothing was started")
                return 0
        elif args.word == "event":
            print(f"{args.job}: {queue.event(args.what, args.job, now, args.reason, args.session_ended, args.slot)}")
        args.queue.write_text(json.dumps(queue.data, indent=1) + "\n")
    except (No, conf.ConfError, ValueError, KeyError, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
