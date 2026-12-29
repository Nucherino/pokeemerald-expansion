"""Collects one round's evidence into one manifest, and says what is missing, failed or not comparable.

    python3 agents/orchestrator/aggregate.py ROUND                       writes agents/results/rounds/ROUND/manifest.json, prints the summary
    python3 agents/orchestrator/aggregate.py ROUND --check               writes nothing; exit 1 unless the round is complete and shown comparable
    python3 agents/orchestrator/aggregate.py ROUND --from-branch REF ... first copies the round's job records out of those branches (a machine
                                                                         pushes its records to its own branch); a record is never overwritten

What a round is, is in agents/results/rounds/ROUND/round.json, written by the orchestrator:
- `games`: for each tag, which games were planned ("every type with every starter", "one game a type", or a list of
  names). Games are read where they lie, in agents/saved_runs/NAME/, with their row of
  agents/results/playthrough_runs.csv. No stored file is moved, copied or changed.
- `jobs`: the ids of the planned jobs. Their records are agents/results/rounds/ROUND/jobs/ID/record-tryN.json, as
  run_job.py writes them; the newest try counts, and the tries before it stay in the manifest.
- `recorded`: what is known about the round as a whole (commit, ROM, build, simulator, models), each with where it
  is recorded, or the word unknown.

The manifest never guesses. A fact that no file records is the word "unknown", for a game as for a round, and the
manifest's `gaps` say which facts those are. A planned game or job that is not there is listed as missing. A game
counts as done only when its status says `done` and its four files are there and not empty; a job only when its
newest record says `done` with exit code 0. Anything else (still playing, parked, stuck, cut short, a record that
cannot be read) is listed as failed with its state; none is left out, and none is counted as done. A round is
complete when it plans something and nothing is missing or failed. It is comparable only when its games and jobs
are shown to share one commit and one ROM, and those are the round's own where it records them: where that was
never recorded, the manifest says "unknown", and --check does not pass.

A game's own facts (commit, ROM, model, effort, temper, slot, session, start, end) are read from its status.json
when it holds them under those names. No launcher writes them yet, so for every game so far they are unknown.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROUNDS = "agents/results/rounds"
TYPES = ("NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK FAIRY").split()
NEEDED = ("status.json", "game.sav", "journal.md", "battles.csv")  # without these a game's folder is not a game
ALSO = ("interview.md", "bugs.md", "hints.md", "stops.log")
PER_GAME = ("commit", "rom_sha1", "model", "effort", "temper", "slot", "session_title", "started", "ended")  # what a launcher must write, and none did until now
FROM_REPORT = ("play_hours", "sessions", "calls", "ktokens", "dollars", "bugs", "hints", "trainer_losses")
UNKNOWN = "unknown"


class No(Exception):
    """Why the round cannot be collected."""


def planned_names(tag: str, plan) -> tuple[list[str], str]:
    """(names that must exist, '' or a rule that cannot be turned into names)."""
    if isinstance(plan, list):
        return list(plan), ""
    if plan == "every type with every starter":
        return [f"{kind.lower()}-average-{starter}-{tag}" for kind in TYPES for starter in (0, 1, 2)], ""
    if plan == "one game a type":
        return [], plan
    raise No(f"the plan of the tag {tag} is not one this script knows: {plan!r}")


def game(folder: Path, name: str, report: dict[str, dict]) -> dict:
    """What the stored files of one game say, and nothing else."""
    found = re.fullmatch(r"([a-z]+)-([a-z]+)-([0-2])-([a-z0-9_]+)", name)
    entry = {"name": name, "type": found.group(1).upper() if found else UNKNOWN, "skill": found.group(2) if found else UNKNOWN,
             "starter": int(found.group(3)) if found else UNKNOWN, "tag": found.group(4) if found else UNKNOWN}
    missing = [file if not (folder / file).is_file() else f"{file} (empty)" for file in NEEDED if not (folder / file).is_file() or not (folder / file).stat().st_size]
    status = {}
    try:
        status = json.loads((folder / "status.json").read_text())
        assert isinstance(status, dict)
    except (OSError, ValueError, AssertionError):
        status = {}
        if "status.json" not in missing:
            missing.append("status.json (cannot be read)")
    entry.update(state=status.get("state", UNKNOWN), why=status.get("why", ""), badges=status.get("badges", UNKNOWN), travel=status.get("travel", UNKNOWN))
    if status.get("type") not in (None, entry["type"]):
        entry["type_in_status"] = status["type"]  # said, not put right
    said = lambda fact: status.get(fact) if type(status.get(fact)) in (str, int) and status.get(fact) != "" else UNKNOWN  # noqa: E731
    entry.update({fact: said(fact) for fact in PER_GAME})  # the game's own word, where it has one; nothing is filled in for it
    row = report.get(name)
    entry["report"] = {key: row[key] for key in FROM_REPORT if key in row} if row else UNKNOWN
    entry["files"] = {"missing": missing, "also": [file for file in ALSO if (folder / file).is_file()],
                      "pictures": sum(1 for _ in (folder / "shots").rglob("*.png")) if (folder / "shots").is_dir() else 0,
                      "answers": sum(1 for line in (folder / "interview.md").read_text(errors="replace").splitlines() if line.startswith("- ["))
                      if (folder / "interview.md").is_file() else 0}
    return entry


def games_of(description: dict, root: Path) -> tuple[list[dict], list[str], list[str]]:
    """(the games found, the planned ones that are missing, other faults)."""
    plans = description.get("games", {})
    saved = root / "agents/saved_runs"
    report = {}
    if (root / "agents/results/playthrough_runs.csv").is_file():
        with open(root / "agents/results/playthrough_runs.csv", newline="") as rows:
            report = {row["run"]: row for row in csv.DictReader(rows)}
    games, missing, faults = [], [], []
    for tag, plan in plans.items():
        names, rule = planned_names(tag, plan)
        there = sorted(folder.name for folder in saved.glob(f"*-{tag}") if folder.is_dir()) if saved.is_dir() else []
        if rule == "one game a type":
            types = [name.split("-")[0].upper() for name in there]
            missing += [f"{kind.lower()}-average-?-{tag}" for kind in TYPES if kind not in types]
            faults += [f"{tag}: {kind} has {types.count(kind)} games, and the plan is one game a type" for kind in TYPES if types.count(kind) > 1]
        else:
            missing += [name for name in names if name not in there]
            faults += [f"{name}: stored, and not in the plan of the tag {tag}" for name in there if name not in names]
        games += [game(saved / name, name, report) for name in there]
    return games, missing, faults


def tries_of(folder: Path) -> list[dict]:
    """Every record of one job, oldest try first; a record that cannot be read is a try that failed to be recorded."""
    tries = []
    for path in sorted(folder.glob("record-try*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0)):
        try:
            record = json.loads(path.read_text())
            assert isinstance(record, dict)
        except (OSError, ValueError, AssertionError):
            record = {"state": "unreadable record"}
        tries.append({"try": int(re.sub(r"\D", "", path.stem) or 0), **{key: record.get(key, UNKNOWN) for key in
                                                                        ("state", "exit_code", "commit", "rom_sha1", "kind", "slot", "started", "ended", "minutes")}})
    return tries


def jobs_of(description: dict, folder: Path) -> tuple[list[dict], list[str], list[str]]:
    """(the planned jobs with their tries, the ids with no record, the ids whose newest try did not end as done)."""
    jobs, missing, failed = [], [], []
    planned = description.get("jobs", [])
    for job_id in planned:
        tries = tries_of(folder / "jobs" / job_id)
        if not tries:
            missing.append(job_id)
            jobs.append({"id": job_id, "state": "missing", "tries": []})
            continue
        newest = tries[-1]
        if newest["state"] != "done" or newest["exit_code"] != 0 or type(newest["exit_code"]) is not int:
            failed.append(job_id)
        jobs.append({"id": job_id, "state": newest["state"], "tries": tries})
    extra = sorted(p.name for p in (folder / "jobs").iterdir() if p.is_dir() and p.name not in planned) if (folder / "jobs").is_dir() else []
    return jobs + [{"id": job_id, "state": "not planned", "tries": tries_of(folder / "jobs" / job_id)} for job_id in extra], missing, failed


def collect(round_id: str, root: Path = REPO) -> dict:
    folder = root / ROUNDS / round_id
    try:
        description = json.loads((folder / "round.json").read_text())
        assert isinstance(description, dict) and description.get("round") == round_id
    except (OSError, ValueError, AssertionError):
        raise No(f"{ROUNDS}/{round_id}/round.json is missing or does not describe the round {round_id}") from None
    games, missing_games, faults = games_of(description, root)
    jobs, missing_jobs, failed_jobs = jobs_of(description, folder)
    failed_games = [g["name"] for g in games if g["files"]["missing"] or g["state"] != "done"]  # playing, parked, new, stuck: none of them is a finished game
    faults += [f"{g['name']}: its status.json says type {g['type_in_status']}, and its folder's name says {g['type']}" for g in games if "type_in_status" in g]
    if not games and not missing_games and not description.get("jobs"):
        faults.append("the round plans no game and no job: there is nothing to be complete")
    recorded = {key: description.get("recorded", {}).get(key, UNKNOWN) for key in ("commit", "rom_sha1", "build", "simulator", "models", "dates", "machines")}
    gaps = []
    never = [fact for fact in PER_GAME if games and all(g[fact] == UNKNOWN for g in games)]
    if never:
        gaps.append(f"no game of the round records its {', '.join(never)}: each is unknown")
    gaps += [f"the round's {key} is unknown" for key, value in recorded.items() if value == UNKNOWN]
    no_report = [g["name"] for g in games if g["report"] == UNKNOWN]
    if no_report:
        gaps.append(f"{len(no_report)} games have no row in agents/results/playthrough_runs.csv: {', '.join(no_report[:5])}")
    commits = {t["commit"] for j in jobs for t in j["tries"][-1:]} | {g["commit"] for g in games}
    roms = {t["rom_sha1"] for j in jobs for t in j["tries"][-1:]} | {g["rom_sha1"] for g in games}
    if not commits:
        comparable = UNKNOWN
    elif UNKNOWN in commits or UNKNOWN in roms:
        comparable = UNKNOWN
    else:
        comparable = "yes" if len(commits) == 1 and len(roms) == 1 and recorded["commit"] in (UNKNOWN, *commits) and recorded["rom_sha1"] in (UNKNOWN, *roms) else "no"
    if comparable == "no":
        gaps.append(f"not comparable: {len(commits)} commits and {len(roms)} ROMs among the round's games and jobs"
                    + ("" if recorded["commit"] in (UNKNOWN, *commits) else f"; none is the commit the round records ({str(recorded['commit'])[:10]})")
                    + ("" if recorded["rom_sha1"] in (UNKNOWN, *roms) else f"; none is the ROM the round records ({str(recorded['rom_sha1'])[:10]})"))
    elif comparable == UNKNOWN:
        gaps.append("not shown comparable: whether every game and job ran on one commit and one ROM is not recorded")
    return {"round": round_id, "about": description.get("about", ""), "written_by": "agents/orchestrator/aggregate.py, from the stored files; nothing here is a guess",
            "recorded": recorded,
            "complete": "yes" if not (missing_games or missing_jobs or failed_games or failed_jobs or faults) else "no", "comparable": comparable,
            "counts": {"games_planned": len(games) + len(missing_games) - len([f for f in faults if "not in the plan" in f]), "games_found": len(games),
                       "games_missing": len(missing_games), "games_failed": len(failed_games), "jobs_planned": len(description.get("jobs", [])),
                       "jobs_missing": len(missing_jobs), "jobs_failed": len(failed_jobs),
                       "answers": sum(g["files"]["answers"] for g in games), "pictures": sum(g["files"]["pictures"] for g in games),
                       "states": {state: sum(1 for g in games if g["state"] == state) for state in sorted({str(g["state"]) for g in games})}},
            "missing": {"games": missing_games, "jobs": missing_jobs}, "failed": {"games": failed_games, "jobs": failed_jobs}, "faults": faults, "gaps": gaps,
            "games": games, "jobs": jobs}


def from_branch(round_id: str, ref: str, root: Path = REPO) -> list[str]:
    """Copies the round's job records out of one branch. Returns what it did, line by line; a record that is already
    here with other content is kept as it is and reported."""
    base = f"{ROUNDS}/{round_id}/jobs"
    listed = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", ref, "--", base], capture_output=True, text=True)
    if listed.returncode:
        return [f"{ref}: cannot be read ({listed.stderr.strip()[:120]})"]
    lines, same = [], 0
    for path in listed.stdout.splitlines():
        if not re.fullmatch(rf"{re.escape(base)}/[a-z0-9][a-z0-9._-]*/record-try[0-9]+\.json", path):
            continue
        text = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{path}"], capture_output=True, text=True).stdout
        target = root / path
        if target.exists():
            if target.read_text() != text:
                lines.append(f"{ref}: {path} is here already with other content: kept as it is, not overwritten")
            same += target.read_text() == text
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
        lines.append(f"{ref}: took {path}")
    return lines or [f"{ref}: nothing new ({same} records that are here already)" if same else f"{ref}: no record of the round {round_id}"]


def summary(manifest: dict) -> list[str]:
    counts = manifest["counts"]
    lines = [f"round {manifest['round']}: complete: {manifest['complete']}; comparable: {manifest['comparable']}",
             f"games: {counts['games_found']} of {counts['games_planned']} planned found, {counts['games_missing']} missing, {counts['games_failed']} failed or without their files"
             f"; {counts['answers']} interview answers, {counts['pictures']} pictures",
             f"jobs: {counts['jobs_planned']} planned, {counts['jobs_missing']} missing, {counts['jobs_failed']} failed"]
    lines += [f"MISSING game: {name}" for name in manifest["missing"]["games"]] + [f"MISSING job: {name} has no record" for name in manifest["missing"]["jobs"]]
    lines += [f"FAILED game: {g['name']}: " + (f"without {', '.join(g['files']['missing'])}" if g["files"]["missing"] else f"its state is {g['state']}, not done")
              for g in manifest["games"] if g["name"] in manifest["failed"]["games"]]
    lines += [f"FAILED job: {job['id']}: {job['state']} with exit code {job['tries'][-1]['exit_code']} at try {job['tries'][-1]['try']}"
              for job in manifest["jobs"] if job["id"] in manifest["failed"]["jobs"]]
    lines += [f"FAULT: {fault}" for fault in manifest["faults"]] + [f"GAP: {gap}" for gap in manifest["gaps"]]
    return lines


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("round")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--from-branch", action="append", default=[], metavar="REF")
    args = parser.parse_args(arguments)
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", args.round):
        print("a round's name is small letters, digits, dots and dashes", file=sys.stderr)
        return 2
    try:
        if args.check and args.from_branch:
            raise No("--check writes nothing, so it takes no --from-branch")
        for ref in args.from_branch:
            print("\n".join(from_branch(args.round, ref)))
        manifest = collect(args.round)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    print("\n".join(summary(manifest)))
    proven = manifest["complete"] == "yes" and manifest["comparable"] == "yes"
    if args.check:
        return 0 if proven else 1
    (REPO / ROUNDS / args.round / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"wrote {ROUNDS}/{args.round}/manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
