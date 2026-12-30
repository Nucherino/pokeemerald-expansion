"""The planner's sim.py lines as a plan of jobs for the queue.

    python3 agents/sim/calibration/plan.py … | python3 agents/orchestrator/sim_jobs.py - --round ROUND --commit SHA --rate N
    python3 agents/orchestrator/sim_jobs.py FILE… --round ROUND --commit SHA --rate N [--minutes M] [--where pool|here]
                                            [--built FOLDER] [--yes-date DAY --yes-words "..." --yes-until DAY]
                                            [--out FILE] [--queue FILE] [--builds-on RESULT…]

It writes the plan's file for `scheduler.py add` and nothing else: it starts no fight, no machine and no session,
and it reads the queue without writing it. FILE holds the lines agents/sim/calibration/plan.py prints (`-`: they
are piped in); comments and empty lines are passed over, any other line refuses the run.

One line is one job of the kind `sim-share`, because a job runs one command. The words are put in the order the
kind's pattern wants (--out and --summary right after -j), and the two result files are in the job's own folder of
its round, agents/results/rounds/ROUND/jobs/ID/, their names in small letters. So a job that names no earlier files
finds no earlier fights there and fights all of its line. The job's key is its line's words without -j and the result
files, with the commit, the ROM and the sha1 of each earlier file, so the queue takes the same line, cut the same way,
once (for the same earlier files): with another --rate or --minutes the parts of a cut line can get other keys, and
two lines that share some fights are two jobs.

A top-up names them with --builds-on: result files of earlier jobs of the same round, .csv or .csv.gz, under
agents/results/rounds/ROUND/ in the --built checkout. A file goes, with its sha1, to every job of the lines whose
--out has its name (sim_ctl_FIRE.csv and a stored sim_ctl_fire.csv.gz are one name); a file whose name no line writes
into refuses the run. run_job.py puts their rows where the job writes before it starts, and sim.py then fights only
what they lack of the same game, simulator and switches. The commit must hold the files: run_job.py refuses the job
otherwise. The fights and minutes this script prints are of the whole lines.

A line with more fights than fit the kind's minutes at --rate is cut into several jobs, by its types, then its
bosses, advice and levels. sim.py draws a team from its type, boss and number alone, so the parts fight the line's
own fights, each once. -n cannot be cut: sim.py counts the teams from the first.

--rate is the fights a second of one machine. No stored run says how long it took, so there is no default: plan.py
reckons with 2.5 (BAL-026: 130 to 220 a minute on four cores). A part is cut to --minutes (default: the kind's) at
that rate, the emulators' start included, so give a slower rate or fewer minutes than the kind's to leave room.

A simulator job needs the owner's dated yes, and a yes names its last day. The script writes the one it is given (it
cannot know who said it): --yes-date, --yes-words and --yes-until, all three or none, and no day of its own. Without
them it writes no yes, and the queue then holds the job. It refuses what the queue of this checkout would not take,
and a yes the queue would hold a job for (its last day over). `scheduler.py add` ties the yes to the job it stands in.
"""
import argparse
import hashlib
import json
import math
import re
import shlex
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import gate_parts  # noqa: E402
import run_job  # noqa: E402
import scheduler  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KIND = "sim-share"
START = ["uv", "run", "agents/sim/sim.py"]
SPLIT = ("--types", "--bosses", "--advice", "--delta")  # in the order a long line is cut
ONE = ("-j", "-n", "--mode", "--out", "--summary")  # the options with one word
WORDS = {*SPLIT, *ONE, "--lever", "--profile"}  # what plan.py writes


class No(Exception):
    """Why no plan is written."""


def read_line(line: str) -> dict[str, list[str]]:
    """A planner's line as {option: its words}, in the line's order."""
    words, found, option = line.split(), {}, None
    if words[:len(START)] != START:
        raise No(f"not a line of the planner: {line[:120]}")
    for word in words[len(START):]:
        if re.fullmatch(r"--?[a-z][a-z-]*", word):
            option = word
            if option not in WORDS or option in found:
                raise No(f"{option}: not an option the planner writes, or written twice: {line[:120]}")
            found[option] = []
        elif option is None:
            raise No(f"'{word}' stands before the first option: {line[:120]}")
        else:
            found[option].append(word)
    if missing := [name for name in (*SPLIT, *ONE) if not found.get(name)]:
        raise No(f"the line has no {', '.join(missing)}: {line[:120]}")
    if long := [name for name in ONE if len(found[name]) > 1]:
        raise No(f"{long[0]} takes one word: {line[:120]}")
    if found["--mode"] != ["controlled"] or not re.fullmatch(r"[1-9][0-9]*", found["-n"][0]) or not found["--out"][0].endswith(".csv"):
        raise No(f"the planner's lines are of --mode controlled, with a number of teams after -n and a .csv after --out: {line[:120]}")
    return found


def planner_lines(text: str) -> list[dict]:
    return [read_line(line.strip()) for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]


def fights(line: dict) -> int:
    """-n teams for each boss, type, advice and level."""
    return int(line["-n"][0]) * math.prod(len(line[name]) for name in SPLIT)


def cut(line: dict, most: int) -> list[dict]:
    """The line, or its parts of at most `most` fights each: no fight is left out and none is in two."""
    if fights(line) <= most:
        return [line]
    for option in SPLIT:
        values = line[option]
        if len(values) > 1:
            each = max(1, most // (fights(line) // len(values)))
            return [part for at in range(0, len(values), each) for part in cut({**line, option: values[at:at + each]}, most)]
    raise No(f"{fights(line):,} fights of one boss, type, advice and level do not fit one job ({most:,}), and -n cannot be cut")


def file_name(path: str) -> str:
    """A result file's name as a job's folder has it, without .csv or .csv.gz: what joins an earlier file to a line."""
    return re.sub(r"[^a-z0-9_-]", "_", re.sub(r"[.]csv([.]gz)?$", "", Path(path).name).lower())


def earlier_files(files: list[Path], built: Path, round_id: str) -> dict[str, list[list[str]]]:
    """{a name: [[a file of the round in the built checkout, its sha1], ...]} of the files given with --builds-on."""
    root, found = built.resolve(), defaultdict(dict)
    for file in files:
        if file.is_symlink():
            raise No(f"--builds-on {file} is a link: name the file itself")
        if not file.is_file():
            raise No(f"--builds-on {file} is no file here")
        path = file.resolve()
        if not path.is_relative_to(root / scheduler.ROUNDS / round_id):
            raise No(f"--builds-on {file} is not a file of the round {round_id} ({scheduler.ROUNDS}/{round_id}/ in {root})")
        if not path.name.endswith((".csv", ".csv.gz")):
            raise No(f"--builds-on {file} is no .csv or .csv.gz file")
        found[file_name(path.name)][path.relative_to(root).as_posix()] = hashlib.sha1(path.read_bytes()).hexdigest()
    return {name: [[path, sha1] for path, sha1 in sorted(files_of.items())] for name, files_of in found.items()}


def job(line: dict, round_id: str, where: str, commit: str, rom: str, rate: float, yes: dict | None, earlier: list) -> dict:
    work = [word for option, values in line.items() if option not in ("-j", *scheduler.WRITES) for word in (option, *values)]
    key = f"{KIND} {' '.join(work)} at {commit} rom {rom}"
    if earlier:
        key += f" on {' '.join(sorted({sha1 for _, sha1 in earlier}))}"
    types = f"{line['--types'][0].lower()}-" if len(line["--types"]) == 1 else ""
    name = f"{round_id}-{types}{hashlib.sha1(key.encode()).hexdigest()[:10]}"
    stem = file_name(line["--out"][0])
    folder = f"{scheduler.ROUNDS}/{round_id}/jobs/{name}"
    command = [*START, "-j", *line["-j"], "--out", f"{folder}/{stem}.csv", "--summary", f"{folder}/summary_{stem}.csv", *work]
    made = {"id": name, "kind": KIND, "where": where, "commit": commit, "rom_sha1": rom, "command": command, "key": key, "round": round_id,
            "note": f"{fights(line)} fights, about {math.ceil(fights(line) / rate / 60)} minutes at {rate:g} a second"}
    if earlier:
        made["builds_on"] = earlier
        made["note"] += f"; that is the whole line, and it builds on {len(earlier)} earlier files"
    return {**made, "owner_yes": yes} if yes else made


def plan(args) -> int:
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", args.round):
        raise No("a round's name is of small letters, digits, dots and dashes")
    settings = conf.load(REPO / "agents/config/resources.yaml")
    queue = scheduler.Queue(scheduler.load(args.queue), settings)
    limit = settings["job_kinds"][KIND]["minutes"]
    minutes = limit if args.minutes is None else args.minutes
    if not args.rate > 0 or not math.isfinite(args.rate * limit * 60):  # a job's share of fights is rate x minutes x 60
        raise No(f"--rate is a number of fights a second above 0, and {args.rate:g} is none or too large to reckon with")
    if not 0 < minutes <= limit:
        raise No(f"--minutes is above 0 and at most the {limit} a {KIND} job may take")
    now = scheduler.now_text()
    yes, given = None, (args.yes_date, args.yes_words, args.yes_until)
    if any(word is not None for word in given):
        yes = {"date": args.yes_date, "words": args.yes_words, "until": args.yes_until}
        if None in given or not scheduler.dated_yes(yes, now):
            raise No("the owner's yes is a day up to today (like 2026-12-30), the owner's words and the last day it is good for "
                     "(--yes-date, --yes-words, --yes-until): all three, or none")
    commit = gate_parts.commit_of(args.commit)
    rom_file = args.built / "app/pokeemerald.gba"
    if not rom_file.is_file():
        raise No(f"there is no built ROM in {args.built} (--built: the checkout the commit was built in)")
    rom = hashlib.sha1(rom_file.read_bytes()).hexdigest()

    lines = [line for name in args.files for line in planner_lines(sys.stdin.read() if name == "-" else Path(name).read_text())]
    if not lines:
        raise No("no sim.py line was given: the planner prints none when nothing is needed")
    earlier = earlier_files(args.builds_on, args.built, args.round)
    written = {file_name(line["--out"][0]) for line in lines}
    if unused := [pairs[0][0] for name, pairs in earlier.items() if name not in written]:
        raise No(f"--builds-on {unused[0]}: no line writes into a file of its name (the lines write into {', '.join(sorted(written))[:200]})")
    most = int(args.rate * minutes * 60)
    parts = [cut(line, most) for line in lines]
    jobs = [job(part, args.round, args.where, commit, rom, args.rate, yes, earlier.get(file_name(part["--out"][0]), []))
            for own in parts for part in own]
    queue.add(jobs, now)  # in memory: what the queue would refuse is refused here
    added = queue.data["jobs"][-len(jobs):]  # the entries as `add` will write them, each yes naming its job
    # the yes is asked about by itself: held() gives one reason, and one about the spending approval would hide it
    for one in added:
        if why := queue.yes_fault(one, now):
            raise No(f"{one['id']}: {why}")

    text = json.dumps({"jobs": jobs}, indent=1) + "\n"
    out = args.out or REPO / f"agents/runs/sim-jobs/{args.round}-{hashlib.sha1(text.encode()).hexdigest()[:8]}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(out, "x") as file:
            file.write(text)
    except FileExistsError:
        raise No(f"{out} is there already: take it away, or name another file with --out") from None
    total = sum(fights(line) for line in lines)
    longest = max(fights(part) for own in parts for part in own)
    print(f"{len(lines):,} lines, {total:,} fights: {len(jobs):,} jobs in the round {args.round} ({sum(len(own) > 1 for own in parts):,} lines cut). "
          f"At {args.rate:g} fights a second about {total / args.rate / 3600:,.1f} machine-hours, the longest job {math.ceil(longest / args.rate / 60)} minutes.")
    if topped := sum("builds_on" in one for one in jobs):
        print(f"{topped:,} of the jobs build on earlier files: their rows are put into the job's folder before it starts, and sim.py fights only what "
              "they lack (of the same game, simulator and switches). Any other job fights all of its line. The fights and times above are of the whole lines.")
    else:
        print("Each job writes into a folder of its own, so it fights all of its line: a top-up's earlier fights are fought again, unless it names their files (--builds-on).")
    for why, count in Counter(filter(None, (queue.held(one, now) for one in added))).items():
        print(f"the queue would hold {count:,} of them now: {why}")
    print(f"Written to {out}. Nothing is queued: python3 agents/orchestrator/scheduler.py add {shlex.quote(str(out))}")
    return 0


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", metavar="FILE", help="the planner's printed lines; -: piped in")
    parser.add_argument("--round", required=True, help="the round the jobs and their results belong to")
    parser.add_argument("--commit", required=True, help="the commit the machines check out")
    parser.add_argument("--rate", type=float, required=True, help="fights a second of one machine; no default, since no stored run measured it")
    parser.add_argument("--minutes", type=float, help="the minutes a job is cut to (default: the kind's)")
    parser.add_argument("--where", choices=("pool", "here"), default="pool")
    parser.add_argument("--builds-on", type=Path, nargs="+", action="extend", default=[], metavar="RESULT",
                        help="a top-up's earlier result files of the round (.csv, .csv.gz): each goes to the lines that write into a file of its name")
    parser.add_argument("--built", type=Path, default=REPO, help="the checkout the commit was built in (default: this one)")
    parser.add_argument("--yes-date", help="the day of the owner's yes, with --yes-words and --yes-until")
    parser.add_argument("--yes-words", help="the owner's words")
    parser.add_argument("--yes-until", metavar="DAY", help="the last day (UTC) the yes is good for, as the owner gave it; there is no default")
    parser.add_argument("--out", type=Path, help="the plan's file (default: in agents/runs/sim-jobs/, which is not in git)")
    parser.add_argument("--queue", type=Path, default=REPO / run_job.QUEUE, help="the queue the jobs are judged against; only read")
    args = parser.parse_args(arguments)
    try:
        return plan(args)
    except (No, gate_parts.No, scheduler.No, conf.ConfError, OSError, UnicodeDecodeError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
