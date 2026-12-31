"""The parts of one check on several machines: the queue's jobs for them, a machine's records, and the way back.

    python3 agents/orchestrator/gate_parts.py plan NAME N --commit SHA --base SHA --yes-date DAY --yes-words "..."
                                      [--first-slot S] [--built FOLDER] [--out FILE]     a plan of N jobs for scheduler.py add
    python3 agents/orchestrator/gate_parts.py publish --branch claude/check-slot-N [--job ID] [--remote NAME]     on a check machine, after its job
    python3 agents/orchestrator/gate_parts.py collect NAME --from REF ... [--base REF] [--parts N] [--round ROUND]     on the orchestrator's machine

The order of events is in docs/WORKFLOWS.md, "Which checks for which change"; a check machine's brief is
agents/orchestrator/CHECKER.md. Nothing here runs a check, starts a machine or a session, or writes the queue.

`plan` writes a file and nothing else: N jobs of the kind `gate-part`, for the pool slots S to S+N-1, each with the
commit, the ROM, the one command that runs its part, a key and the owner's yes as it is given here (the script cannot
know who said it). FOLDER is the checkout the commit was built in (default: this one): the ROM there must be the one
that the build's newest record for the commit names, there. It refuses what would only fail on the machines: a check
the change does not need, a set of parts the gate would not count, a commit that lacks sources the base has, a job the
queue of this checkout would not take. A job that the queue would take and hold is written, and the reason printed.

A record that the branch's history holds is never written over: a later one of the same name is NAME.run-2.json, then
run-3 and so on. All three words read the highest number, by pre_push.py's own rule, of part records and of the
build's record.

`publish` puts the records of the job that ended last on this machine on the machine's own branch: the part's newest
record and the job's record, in one commit whose parents are the checked commit and the branch's last commit. Only a
branch named claude/check-slot-N is taken, N being the slot the job ran on: the commit would drop the work that another
branch holds. The commit is
built beside the checkout (an index of its own): HEAD, the index and the files stay as they are. It holds the
checked commit's files, those two records and, when the branch already has records of other parts of the same
commit, those too; nothing else, or it is refused. It refuses when a job still runs, when the part has no record,
and when that record is not of this commit and this job. Records that an earlier run left on the branch stay in its
history and leave its tip. Run again, it says that the records are there already.

`collect` copies the part records of the commit that is checked out here from the fetched branches into this
checkout, never over a file that differs, and says which parts are here and which are missing. Run the other checks
here first: a part counts only on the ROM that the build's record here names. Before a record is copied the gate is
asked about it alone, beside the newest build record here: one that cannot count (another commit, ROM or share, or a
passed one of another command) is not copied, and a line says why. (Of a failed record the gate does not compare the
command, so it is copied.) With --parts only records of that N are taken; without it all of them must be of one N. The record of a failed part is
copied, a true result; nothing here deletes a file or writes over one that differs. A failed part is not run again
on a check machine for the same merge commit: the orchestrator takes that one file out by hand (the output names it)
and runs the part on its own machine (pre_push.py --base BASE --only NAME --part K/N), or fixes the candidate: a new
commit, a new plan, new jobs. The file is not taken out where an older passing record of the part lies below it: that
record would be the newest again, and the failure gone without a new run. There the failed record is committed, and
then the part is run, which writes the next number beside it. The queue stops a failed part at once and does not offer
it again; to have it run on a check machine after all takes a new plan with new jobs, a new merge commit and every
check again. Whether the set counts is asked of the gate itself (pre_push.py, `gate`): it judges a commit that no
branch holds, made of HEAD and the records that lie here now. With --round (after the push, because a commit that holds more than check records
starts the checks anew; or when the candidate is given up, before it is left) it also copies the jobs' own records
into the round's folder and prints the queue's events for them, only of the jobs that wrote a part record of this
commit: a branch may still hold an earlier run's. The events are those of each job's last try: the queue gives a
later try only after it has the earlier one's end. After the push --base must be the commit the runs had; origin/dev,
the default, holds the change by then.
Each of the gate's reasons says beside its text what it is (pre_push.py, `Problem`: the check, the part, a kind), and
`collect` sorts them by that, not by the wording. Its last line names every record that it did not copy though it was
asked for, and why. A record of another file mode than `publish` writes (100644) is not read at all: a line of its own
names it, and the last line does not.
Exit code 0: the gate counts the set, and every record that is asked for was copied or is here already. A record that
--parts leaves out, or one of another file mode, is not copied either, and changes neither code. 1: the gate does not
count the set, or a record that is asked for was not copied. 2: refused.
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import pre_push  # noqa: E402
import run_job  # noqa: E402
import scheduler  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KIND = "gate-part"
COMMAND = re.compile(r"python3 agents/orchestrator/pre_push\.py --base ([0-9a-f]{40}) --only ([a-z][a-z0-9-]*) --part ([1-9][0-9]?)/([1-9][0-9]?)")
JOBS = "agents/runs/jobs"  # where run_job.py writes the record of a job without a round
# a part's record; group 1 is its name without the number that a later record of it has (pre_push.py's own pattern)
PART_FILE = re.compile(rf"([a-z][a-z0-9-]*\.part-[1-9][0-9]*-of-[1-9][0-9]*)(?:{pre_push.AGAIN})?\.json")
BRANCH = re.compile(r"claude/check-slot-([1-9][0-9]?)")  # what publishing may write over: a branch that holds records only
NOBODY = {f"GIT_{role}_{what}": "gate_parts" for role in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}  # for commits no branch holds
JOB_FILE = re.compile(rf"{JOBS}/({scheduler.NAME})/(record-try[0-9]+\.json)")


class No(Exception):
    """Why nothing is written, published or judged."""


def git(*words: str, root: Path = REPO, **env: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *words], capture_output=True, env={**os.environ, **env})


def said(*words: str, **env: str) -> str:
    """What a git command prints, or No with what it says is wrong."""
    done = git(*words, **env)
    if done.returncode:
        raise No(f"git {words[0]} failed: {done.stderr.decode(errors='replace').strip()[-300:]}")
    return done.stdout.decode(errors="replace").strip()


def commit_of(name: str) -> str:
    found = git("rev-parse", "--verify", "--quiet", "--end-of-options", f"{name}^{{commit}}")
    if found.returncode:
        raise No(f"this checkout has no commit {name}")
    return found.stdout.decode().strip()


def ancestor(old: str, new: str) -> bool:
    return not git("merge-base", "--is-ancestor", old, new).returncode


def read(text: bytes | str) -> dict:
    """A record, or an empty one when the text is none."""
    try:
        record = json.loads(text)
    except (ValueError, RecursionError):
        return {}
    return record if isinstance(record, dict) else {}


def records_here(commit: str, stem: str) -> list[str]:
    """The files of the records called `stem` in this checkout's folder, committed or not, the newest last."""
    return pre_push.numbered([file.name for file in (REPO / pre_push.RECORDS / commit).glob("*.json")], stem)


def part_of(record: dict) -> tuple[str, str, int, int] | None:
    """(base, check, K, N) of a gate-part job's record, read from its command; None for any other record."""
    command = record.get("command")
    found = COMMAND.fullmatch(" ".join(map(str, command))) if record.get("kind") == KIND and isinstance(command, list) else None
    return (found[1], found[2], int(found[3]), int(found[4])) if found else None


def wrote(job: dict, part: dict) -> bool:
    """Whether this job's record is of the run that wrote this part's record: its check and part, ROM, end and times."""
    which = part_of(job)
    return (which is not None and isinstance(part.get("part"), dict) and which[1:] == (part.get("check"), part["part"].get("k"), part["part"].get("n"))
            and part.get("rom_sha1") == job.get("rom_sha1") and (part.get("state") == "passed") == (job.get("state") == "done")
            and str(job.get("started")) <= str(part.get("started")) <= str(part.get("ended")) <= str(job.get("ended")))


def jobs_on(files: dict[str, str], commit: str, name: str | None = None) -> dict[str, tuple[dict, bytes]]:
    """Of a branch's files, the records (every try) of the jobs that wrote its part records for this commit. The
    branches are used again: what an earlier run left there is not among them."""
    folder = f"{pre_push.RECORDS}/{commit}/"
    parts = [read(blob(files[path])) for path in files if path.startswith(folder) and PART_FILE.fullmatch(path[len(folder):])]
    parts = [part for part in parts if part.get("commit") == commit and name in (None, part.get("check"))]
    found = {path: blob(files[path]) for path in files if JOB_FILE.fullmatch(path)}
    found = {path: (read(content), content) for path, content in found.items()}
    ids = {JOB_FILE.fullmatch(path)[1] for path, (job, _) in found.items() if ancestor(str(job.get("commit")), commit) and any(wrote(job, part) for part in parts)}
    return {path: one for path, one in found.items() if JOB_FILE.fullmatch(path)[1] in ids}


def commit_with(files: dict[str, str], commit: str, parents: list[str], message: str, **env: str) -> str:
    """A commit with the files of `commit` and these blobs at these paths. No ref, index or file of the checkout changes."""
    with tempfile.TemporaryDirectory() as folder:
        index = {"GIT_INDEX_FILE": str(Path(folder) / "index")}
        said("read-tree", commit, **index)
        for path, blob in files.items():
            said("update-index", "--add", "--cacheinfo", f"100644,{blob},{path}", **index)
        tree = said("write-tree", **index)
    # useConfigOnly: git makes no name out of the machine's own
    return said("-c", "user.useConfigOnly=true", "commit-tree", tree, *(word for parent in parents for word in ("-p", parent)), "-m", message, **env)


def said_in(*words: str, text: bytes) -> str:
    done = subprocess.run(["git", "-C", str(REPO), *words], input=text, capture_output=True)
    if done.returncode:
        raise No(f"git {words[0]} failed: {done.stderr.decode(errors='replace').strip()[-300:]}")
    return done.stdout.decode().strip()


def blob_of(path: Path) -> str:
    return said("hash-object", "-w", "--no-filters", "--", str(path))


def blob(name: str) -> bytes:
    return git("cat-file", "blob", name).stdout


def tree(ref: str, *folders: str) -> dict[str, list[str]]:
    """Every file a commit holds in these folders, with its [mode, type, blob]."""
    lines = said("ls-tree", "-r", "-z", ref, "--", *folders).split("\0")
    return {path: words.split() for words, path in (line.split("\t", 1) for line in lines if line)}


def listed(ref: str, *folders: str) -> dict[str, str]:
    """The plain files a commit holds in these folders, with their blobs."""
    return {path: words[2] for path, words in tree(ref, *folders).items() if words[:2] == ["100644", "blob"]}


# -- plan ----------------------------------------------------------------------------------------------------------
def plan(args) -> int:
    commit, base = pre_push.covered(commit_of(args.commit), REPO), commit_of(args.base)
    table, older = pre_push.table_at(commit, REPO), pre_push.table_at(base, REPO)
    if table is None or args.name not in table["checks"]:
        raise No(f"the routing table of {commit[:10]} has no check {args.name}")
    pre_push.the_part(f"1/{args.n}", args.name, table["checks"][args.name])
    start = said("merge-base", base, commit)
    if git("diff", "--quiet", start, base, "--", *run_job.SOURCES).returncode:
        raise No(f"{base[:10]} has sources that {commit[:10]} does not: after the merge the machines would refuse the job. Merge it into the candidate and build that")
    if args.name not in pre_push.both(pre_push.changed(start, commit, REPO), table, older)[0]:
        raise No(f"the change from {base[:10]} to {commit[:10]} does not need {args.name}")
    if not pre_push.same_parts(args.name, table, older):
        raise No(f"part records of {args.name} would not count: {base[:10]} does not name the same parts for it")

    built = args.built.resolve()
    record = pre_push.newest_here(commit, "build", built)
    if record.get("state") != "passed" or record.get("check") != "build" or record.get("commit") != commit or pre_push.vouches(record, table["checks"]["build"]):
        raise No(f"no passing build record for {commit[:10]} where it was built (the newest build record in {pre_push.RECORDS}/{commit}/): run pre_push.py --only build there")
    rom = pre_push.rom_sha1(built)
    if rom != record.get("rom_sha1") or not re.fullmatch(scheduler.SHA, rom):
        raise No(f"the ROM that is built there ({rom[:12]}) is not the one the build's record for {commit[:10]} names ({str(record.get('rom_sha1'))[:12]})")

    now = scheduler.now_text()
    if not scheduler.dated_yes({"date": args.yes_date, "words": args.yes_words}, now):
        raise No("the owner's yes is a day up to today (like 2026-12-30) and the owner's words")
    jobs = [{"id": f"{args.name}-{k}-of-{args.n}-{commit[:8]}-{base[:8]}", "kind": KIND, "where": "pool", "pin_slot": args.first_slot + k - 1, "commit": commit,
             "rom_sha1": rom, "command": ["python3", "agents/orchestrator/pre_push.py", "--base", base, "--only", args.name, "--part", f"{k}/{args.n}"],
             "key": f"{KIND} {args.name} {k}/{args.n} of {commit} from {base}", "owner_yes": {"date": args.yes_date, "words": args.yes_words}}
            for k in range(1, args.n + 1)]  # no round: its folder would hold files that are not committed while the check runs, and the check refuses that
    queue = scheduler.Queue(scheduler.load(REPO / run_job.QUEUE), conf.load(REPO / pre_push.RESOURCES))
    queue.add(jobs, now)  # in memory: what the queue would refuse is refused here
    out = args.out or REPO / f"agents/runs/gate-parts/{args.name}-{args.n}-{commit[:8]}-{base[:8]}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(out, "x") as file:
            file.write(json.dumps({"jobs": jobs}, indent=1) + "\n")
    except FileExistsError:
        raise No(f"{out} is there already: take it away, or name another file with --out") from None
    for job in jobs:
        print(f"{job['id']}: slot {job['pin_slot']}: {' '.join(job['command'])}")
        if queue.held(job, now):
            print(f"  the queue would hold it now: {queue.held(job, now)}")
    print(f"{len(jobs)} jobs for {commit[:10]} with the ROM {rom}, written to {out}. Nothing is queued: python3 agents/orchestrator/scheduler.py add {shlex.quote(str(out))}")
    return 0


# -- publish -------------------------------------------------------------------------------------------------------
def last_job(wanted: str | None) -> tuple[str, dict]:
    """(the path, the record) of the job that ended last here."""
    folder = REPO / JOBS
    running = sorted(file.parent.name for file in folder.glob("*/still-running.json"))
    if running:
        raise No(f"the job {running[0]} has not ended here, or was cut off (its still-running.json is there)")
    found = [(str(file.relative_to(REPO)), read(file.read_bytes())) for file in folder.glob("*/record-try*.json")]
    if not found:
        raise No(f"no job has ended here: {JOBS} holds no record")
    path, record = max(found, key=lambda one: str(one[1].get("ended")))
    if not JOB_FILE.fullmatch(path) or path != f"{JOBS}/{record.get('job')}/record-try{record.get('try')}.json" or part_of(record) is None:
        raise No(f"the job that ended last here is not a whole {KIND} job ({path})")
    if wanted and record["job"] != wanted:
        raise No(f"the job that ended last here is {record['job']}, not {wanted}")
    return path, record


def publish(args) -> int:
    slot = BRANCH.fullmatch(args.branch)
    if not slot:  # the new commit has the checked commit's files: work on any other branch would be gone from its tip
        raise No(f"{args.branch} is not a check machine's own branch (claude/check-slot-N)")
    if pre_push.dirty(REPO):
        raise No(f"the checkout is not the checked commit: {pre_push.dirty(REPO)[0]} is changed or new")
    commit = pre_push.covered(pre_push.head(REPO), REPO)
    job_path, job = last_job(args.job)
    _, name, k, n = part_of(job)
    if str(job.get("slot")) != slot[1]:
        raise No(f"the job {job['job']} ran on slot {job.get('slot')}, and {args.branch} is the branch of slot {slot[1]}")
    if not ancestor(str(job.get("commit")), commit):
        raise No(f"the job {job['job']} is of the commit {str(job.get('commit'))[:10]}, which {commit[:10]} does not contain")
    folder, stem = f"{pre_push.RECORDS}/{commit}", f"{name}.part-{k}-of-{n}"
    written = records_here(commit, stem)
    if not written:
        raise No(f"the part has no record for {commit[:10]} ({folder}/{stem}.json): the check did not run to its end")
    path = f"{folder}/{written[-1]}"
    part = read((REPO / path).read_bytes())
    if part.get("commit") != commit or part.get("check") != name or not isinstance(part.get("part"), dict) or (part["part"].get("k"), part["part"].get("n")) != (k, n):
        raise No(f"{path} names another commit, check or part than its own path")
    if not wrote(job, part):
        raise No(f"{path} is not the record the job {job['job']} wrote: its ROM, its end or its times are not the job's")

    target = f"refs/heads/{args.branch}"
    there = said("ls-remote", args.remote, target).split()
    tip = there[0] if there else None
    files = {}
    if tip:
        said("fetch", "--quiet", "--no-tags", args.remote, target)
        old = listed(tip, folder, JOBS)  # records of this machine's other parts of the same commit stay on the branch's tip
        jobs = jobs_on(old, commit)
        files = {file: name_of for file, name_of in old.items() if file in jobs or (file.startswith(f"{folder}/") and PART_FILE.fullmatch(file[len(folder) + 1:]))}
    files |= {path: blob_of(REPO / path), job_path: blob_of(REPO / job_path)}
    parents = [commit] + ([tip] if tip and not ancestor(tip, commit) else [])
    made = commit_with(files, commit, parents, f"Records: {name} part {k}/{n} for {commit[:10]}: {part['state']} (the job {job['job']}, try {job['try']})")
    added = set(filter(None, said("diff", "--name-status", "--no-renames", commit, made).splitlines()))
    only = {f"A\t{file}" for file in files}
    if added != only:
        raise No(f"the commit would do something else than add these records: {', '.join(sorted(added ^ only))[:300]}")
    if tip and said("rev-parse", f"{tip}^{{tree}}") == said("rev-parse", f"{made}^{{tree}}") and ancestor(commit, tip):
        made = tip
        print(f"already published: {args.branch} holds these records")
    else:
        said("push", "--quiet", args.remote, f"{made}:{target}")
    print(f"{job['job']}: {job['state']}, exit code {job['exit_code']}, {job['minutes']} minutes; {name} part {k}/{n} {part['state']}; published on {args.branch} as {made}")
    return 0


# -- collect -------------------------------------------------------------------------------------------------------
def copied(path: str, content: bytes) -> str:
    """'copied', 'already here', or 'kept' when another file is there, which stays."""
    target = REPO / path
    if target.exists():
        return "already here" if target.is_file() and target.read_bytes() == content else "kept"
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "xb") as file:
        file.write(content)
    return "copied"


def judged(name: str, base: str, probe: str) -> tuple[list[str], list[str]]:
    """What the gate says against the check, and against the rest, if this commit were pushed."""
    needs = pre_push.both(pre_push.changed(base, probe, REPO), pre_push.routing(REPO), pre_push.table_at(base, REPO))[0]
    if name not in needs:
        return [pre_push.Problem(f"the change from {base[:10]} to here does not need {name}, so the gate does not ask for it", "not-needed", name)], []
    problems = pre_push.gate(base, probe, "refs/heads/dev", root=REPO)
    others = [one for one in problems if one.kind == "guard" or one.check not in (None, name)]
    return [one for one in problems if one not in others], others  # what names no check (not a fast-forward) is against every check


def cannot_count(name: str, base: str, commit: str, file: str, content: bytes) -> str:
    """Why the gate could never count this part record, or ''. The gate is asked about a commit that holds this record
    and the build's record from here, and nothing else. That the part failed is no reason: it is a result."""
    record, which = read(content), "{}/{}".format(*re.search(r"part-([0-9]+)-of-([0-9]+)", file).groups())
    folder = f"{pre_push.RECORDS}/{commit}"
    build = records_here(commit, "build")[-1:]

    def against(text: bytes) -> list[str]:
        files = {f"{folder}/{file}": said_in("hash-object", "-w", "--stdin", text=text)} | {f"{folder}/{one}": blob_of(REPO / folder / one) for one in build}
        problems = judged(name, base, commit_with(files, commit, [commit], "one part's record, for the gate to judge", **NOBODY))[0]
        return [one for one in problems if one.part in (None, which)]  # the other parts are not there

    problems = against(content)
    if record.get("state") == "failed" and [(one.kind, one.part) for one in problems] == [("failed", which)]:
        # the gate looks at the ROM of a passed record only, so it is asked again as if this one had passed
        problems = [one for one in against(json.dumps({**record, "state": "passed"}).encode()) if one.kind == "another-rom"]
    return "; ".join(problems)


def asked(name: str, base: str, commit: str) -> tuple[list[str], list[str]]:
    """What the gate says against the check, and against the rest, if the records that lie here now were committed."""
    folder = f"{pre_push.RECORDS}/{commit}"
    files = {f"{folder}/{file.name}": blob_of(file) for file in sorted((REPO / folder).glob("*.json"))}
    head = pre_push.head(REPO)
    probe = commit_with(files, head, [head], "the records that lie here, for the gate to judge", **NOBODY) if files else head
    if said("rev-parse", f"{probe}^{{tree}}") == said("rev-parse", f"{head}^{{tree}}"):
        probe = head  # they are all committed: an empty commit would be a commit of its own
    return judged(name, base, probe)


def collect(args) -> int:
    if args.round is not None and not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", args.round):
        raise No("a round's name is of small letters, digits, dots and dashes")
    commit, base = pre_push.covered(pre_push.head(REPO), REPO), commit_of(args.base)
    if not pre_push.routing(REPO)["checks"].get(args.name, {}).get("parts"):
        raise No(f"{args.name} is no check with `parts` in {pre_push.ROUTING}")
    folder, left_out, jobs, taken = f"{pre_push.RECORDS}/{commit}", [], {}, set()
    refs = [(ref, listed(commit_of(ref), folder, JOBS)) for ref in args.refs]  # all of them, before anything is written
    of_check = {ref: [path for path in files if PART_FILE.fullmatch(path[len(folder) + 1:]) and path.startswith(f"{folder}/{args.name}.part-")] for ref, files in refs}
    size = lambda path: int(re.search(r"-of-([0-9]+)", path)[1])  # noqa: E731
    sizes = sorted({size(path) for paths in of_check.values() for path in paths})
    if args.parts is None and len(sizes) > 1:
        raise No(f"these branches hold part records of more than one N ({', '.join(map(str, sizes))}) for {commit[:10]}: say which with --parts N")
    for ref, files in refs:
        mine = of_check[ref]
        if not mine:
            print(f"{ref}: no part record of {args.name} for {commit[:10]}")
        for path in mine:
            content, file = blob(files[path]), path[len(folder) + 1:]
            if args.parts is not None and size(path) != args.parts:
                print(f"{ref}: {file}: not copied: it is not of the {args.parts} parts that are asked for")
                continue
            if not (REPO / path).exists() and (why := cannot_count(args.name, base, commit, file, content)):
                left_out.append(f"{ref}: {file} (it cannot count)")
                print(f"{ref}: {file}: NOT copied: it cannot count: {why}")
                continue
            what = copied(path, content)
            left_out += [f"{ref}: {file} (a different file is here)"] if what == "kept" else []
            print(f"{ref}: {file} ({read(content).get('state')}): " + ("NOT copied: a different file is here, and it stays" if what == "kept" else what))
            taken.add(file)
        for path, (mode, *_) in tree(commit_of(ref), folder, JOBS).items():  # what `listed` passes over is said too
            file = path.removeprefix(f"{folder}/")
            if mode != "100644" and (JOB_FILE.fullmatch(path) or (file.startswith(f"{args.name}.part-") and PART_FILE.fullmatch(file))):
                print(f"{ref}: {file}: NOT copied: its file mode is {mode}, and publish writes 100644")
        jobs |= {path: one for path, one in jobs_on(files, commit, args.name).items() if args.parts in (None, (part_of(one[0]) or (0,))[-1])}
    for file in sorted(taken):  # after every branch: a failed record that a later one stands beside is left where it is
        if file == records_here(commit, PART_FILE.fullmatch(file)[1])[-1] and read((REPO / folder / file).read_bytes()).get("state") == "failed":
            print(f"{file}: the part failed. Before its second try is collected, the orchestrator takes this file out by hand: {folder}/{file}. "
                  "Not where an older passing record of the part lies below it: taking this file out would make that record the newest again, and the "
                  "failure would be gone without a new run. There, commit this failed record and then run the part.")
    tries = sorted(jobs, key=lambda path: int(re.search(r"/record-try([0-9]+)", path)[1]))
    last = {JOB_FILE.fullmatch(path)[1]: path for path in tries}
    for path, (record, content) in sorted(jobs.items()):
        job, tried = JOB_FILE.fullmatch(path).groups()
        print(f"job {job}: {record.get('state')}, exit code {record.get('exit_code')}, {record.get('minutes')} minutes")
        if args.round is not None:
            kept = f"agents/results/rounds/{args.round}/jobs/{job}/{tried}"
            if copied(kept, content) == "kept":
                left_out.append(f"{kept} (a different file is here)")
                print(f"  {kept}: NOT copied: a different file is here, and it stays")
                continue
            if path != last[job]:
                continue  # an earlier try: the queue gave the later one only after it had this one's end
            event = "done" if record.get("state") == "done" else f"failed --reason {shlex.quote(str(record.get('state')))}"
            print(f"  python3 agents/orchestrator/scheduler.py event started --job {job} --at {shlex.quote(str(record.get('started')))}\n"
                  f"  python3 agents/orchestrator/scheduler.py event {event} --job {job} --at {shlex.quote(str(record.get('ended')))} --record {kept}")
    here = [re.fullmatch(rf"{args.name}\.part-([0-9]+)-of-([0-9]+)(?:{pre_push.AGAIN})?\.json", file.name) for file in (REPO / folder).glob("*.json")]
    for n in sorted({int(one[2]) for one in here if one}):
        there = {int(one[1]) for one in here if one and int(one[2]) == n}
        gaps = [f"{k}/{n}" for k in range(1, n + 1) if k not in there]
        print(f"parts here: {', '.join(f'{k}/{n}' for k in sorted(there))}; missing: {', '.join(gaps) or 'none'}")
    against, others = asked(args.name, base, commit)
    for one in against:
        print(f"the gate: {one}")
    if others:
        print(f"the gate still asks for other things ({len(others)}): " + "; ".join(one[:160] for one in others))
    if ancestor(commit, base):  # after the push, with the default --base
        used = {part_of(record)[0] for record, _ in jobs.values() if part_of(record)}
        print(f"{base[:10]} holds {commit[:10]} already, so nothing is left to judge: give the same --base as in the runs"
              + (f" (--base {used.pop()})" if len(used) == 1 else ""))
    print(f"{args.name}: " + (f"NOT copied: {', '.join(left_out)}; " if left_out else "")
          + ("the gate would NOT count what is here" if against else f"the gate counts what is here for {commit[:10]}, once {folder}/ is committed"))
    return 1 if against or left_out else 0


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    words = parser.add_subparsers(dest="word", required=True)
    p = words.add_parser("plan")
    p.add_argument("name", metavar="NAME", help="a check with `parts` in the routing table")
    p.add_argument("n", metavar="N", type=int, help="how many parts, and so machines")
    p.add_argument("--commit", required=True, help="the candidate commit, built and with its build record")
    p.add_argument("--base", required=True, help="the commit of dev the change starts from; every run and collect get the same one")
    p.add_argument("--yes-date", required=True)
    p.add_argument("--yes-words", required=True)
    p.add_argument("--first-slot", type=int, default=1)
    p.add_argument("--built", type=Path, default=REPO, help="the checkout the commit was built in (default: this one)")
    p.add_argument("--out", type=Path, help="the plan's file (default: in agents/runs/gate-parts/, which is not in git)")
    b = words.add_parser("publish")
    b.add_argument("--branch", required=True, help="this machine's own branch, claude/check-slot-N")
    b.add_argument("--job", help="refuse unless this is the job that ended last")
    b.add_argument("--remote", default="origin")
    c = words.add_parser("collect")
    c.add_argument("name", metavar="NAME")
    c.add_argument("--from", dest="refs", nargs="+", required=True, metavar="REF", help="the machines' branches, fetched")
    c.add_argument("--base", default="origin/dev", help="where the change starts (default: origin/dev); the same commit as in the runs")
    c.add_argument("--parts", type=int, metavar="N", help="take only records of N parts (needed when the branches hold more than one N)")
    c.add_argument("--round", help="after the push: also the jobs' records, into this round's folder, and the queue's events")
    args = parser.parse_args(arguments)
    try:
        return {"plan": plan, "publish": publish, "collect": collect}[args.word](args)
    except (No, pre_push.No, scheduler.No, conf.ConfError, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
