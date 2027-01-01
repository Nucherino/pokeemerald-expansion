"""Collects one round's evidence into one manifest, and says what is missing, failed or not comparable.

    python3 agents/orchestrator/aggregate.py ROUND                       writes agents/results/rounds/ROUND/manifest.json, prints the summary
    python3 agents/orchestrator/aggregate.py ROUND --check               writes nothing; exit 1 unless the round is complete and shown comparable
    python3 agents/orchestrator/aggregate.py ROUND --from-branch REF ... first copies the round's job records out of those branches (a machine
                                                                         pushes its records to its own branch), and the result files the records'
                                                                         commands name; a file that is here already is never overwritten

What a round is, is in agents/results/rounds/ROUND/round.json, written by the orchestrator:
- `games`: for each tag, which games were planned ("every type with every starter", "one game a type", or a list of
  names). Games are read where they lie, in agents/saved_runs/NAME/, with their row of
  agents/results/playthrough_runs.csv. No stored file is moved, copied or changed.
- `jobs`: the ids of the planned jobs. Their records are agents/results/rounds/ROUND/jobs/ID/record-tryN.json, as
  run_job.py writes them; the newest try counts, and the tries before it stay in the manifest.
- `machines`: the branches the round's players ran on.
- `recorded`: what is known about the round as a whole (commit, ROM, build, simulator, models), each with where it
  is recorded, or the word unknown.

The manifest never guesses. A fact that no file records is the word "unknown", for a game as for a round, and the
manifest's `gaps` say which facts those are. A planned game or job that is not there is listed as missing. A game
counts as done only when its status says `done` and its four files are there and not empty; a job only when its
newest record says `done` with exit code 0. Anything else (still playing, parked, stuck, cut short, a record that
cannot be read) is listed as failed with its state; none is left out, and none is counted as done. A round is
complete when it plans something and nothing is missing, failed or at fault. It is comparable only when its games
and jobs are shown to share one commit and one ROM, and those are the round's own where it records them. Where every
game and job names both and they differ, or are not the round's, the manifest says "no". Where one of them was not
recorded or is no hash, or a planned game or job is missing from a round that otherwise agrees, it says "unknown".
--check passes neither.
A commit or a ROM's hash is 40 hex digits (small letters, as git writes them): anything else but "unknown", in a
game, a job's newest record or round.json, is a fault and is never compared. A run that the table of games names
more than once is a fault that names the lines, and none of its rows is taken.

A job's result files are those its command names after `--out` and `--summary` (a simulator job's two CSV files),
and for a command that runs sim.py also the settings file sim.py writes beside its `--out` (the same name, ending in
.json). The rules below hold for it as for the others.
The manifest lists them for every job from its newest record: `results` with size and sha1, `missing_results` for
one that is not there, is empty, cannot be read, is not a file of the job's own folder (no other path is read or
written), or is not the file its record names. A job with a missing result file is listed as failed.
run_job.py writes into the record of a try that ended as done the size and sha1 of the files the command left
(`results`). Where the newest record has this field, a file here with other bytes than it names, or that it does not
name, is also a fault of the round, and so is a file it names that is not here. A link where a result file belongs,
or on the way to it, is a fault with the field and without it. Where a record has none (every record from before the
field), nothing else shows that a file here is the one the machine wrote: a gap names the files, and it changes neither
`complete`, `comparable` nor --check's exit code. A simulator job whose settings file is one of these faults has that
file not read, and the round is then not shown comparable. With --from-branch, a file here that differs from the
branch's is also a fault in the manifest that this run writes, where the branch has a record under the name of the
newest one here: the files that either of the two records names are looked at, so that a record here that was changed
by hand hides none (a branch's record with the same content counts only when it says done); a later run without
--from-branch finds only what the record here shows.
A branch that is named twice, however it is written, is read once while both names are at one commit.
From the branches, the records of all of them are taken
first, and a job's result files only when the newest of its records here says `done` with exit code 0, and only from a branch
that has that record as it is here. So what a try that did not end as done left behind is not taken, and does not
stand in for a later try's files, also when the tries are collected by separate commands.

A picture job whose command names `--out` and the folder `sheets` of its own folder (anim_sheet.py) has for its
results the .png and .gif files of that folder, listed as the others; without one it is listed as failed. With
--from-branch they are taken from the branch under the rules above. No record holds their size or sha1, which a gap
says. The machine's branch holds them all; the checkout that collects them keeps them out of git: a run that writes
the manifest puts a .gitignore into the folder (the one sheet a ticket cites is kept by `backup.py sheet`), and a folder that holds the .gitignore and no sheet, as in a clone, is a
gap, not a failure.

A simulator job's entry holds `sim`: for each run in its settings file the configuration's hash (`config`), the ROM's
sha1 (`rom_sha1`) and the setting, which is what the command line asked for (mode, seed, skill, healed, levers and the
like), not what it was fought with (ROM, save, shapes, emulator, scripts); or the word unknown where the file is not
there, cannot be read or does not say. A settings file that names another ROM than the job's newest record is a gap
that names the job and both ROMs, and the round is then not shown comparable. Among the jobs whose newest try is done,
those of one setting that differ in configuration or ROM are a gap, and so are those whose setting is unknown; these
two gaps change neither `comparable` nor --check's exit code. Jobs of different settings differ on purpose.

A game's own facts (commit, ROM, model, effort, temper, slot, session, start, end) are read from its status.json
when it holds them under those names. playthrough.py writes them for games started from now on; for a game started
before they are unknown.

The tokens of players and interviewers are in two tables a machine writes and pushes on its own branch:
agents/results/playthrough_runs.csv (playthrough.py: one row a game, `ktokens` in thousands) and
agents/results/interview_cost.csv (interview.py: one row a call, `tokens`), both weighted. --from-branch keeps a
branch's rows of the round in agents/results/rounds/ROUND/tokens/, and the manifest's `tokens` totals them for each
machine and model family. A game's family is that of the model its status.json records; an interviewer's row names
none. An interviewer's row names no round either: one from before the round's first recorded start is left out, and
one from more than CALL_MINUTES after the last recorded end of its machine's games (of all the round's games, for a
machine with no players' row). Where one of those games records no end, the row is counted and a gap says so. Where
no game of the round is stored, a row whose machines have no players' row of the round is left out, and a gap says so:
nothing shows that it is this round's.
A row of either table that is not whole (cut short: no newline after it, or not the header's number of fields) is in no
total and is named. A game no machine has a row for is counted from this
checkout's table, under the machine `unknown`. One row on several machines is counted under them together, once, or as
often as the one of them that holds a call most often holds it; a run for which the machines' rows give different
`ktokens`, or that one machine names twice, is counted nowhere (rows that differ only in other columns count once).
A machine is its branch, however it is written (X, origin/X, remotes/origin/X, refs/...): a REF that names no branch (a
commit's id, X^{commit}, a tag) gives records and result files and no token rows. A REF whose token file would have a
longer name than the file system allows is refused before anything is copied. A machine without rows
and whatever is left out are gaps; none of them changes `complete`, `comparable` or --check's exit code. A round with
no `machines`, no rows from a branch and no game that records a fact of its own has no `tokens`: it was stored
before they were collected.

The tokens of caretakers (the session that looks after one cloud machine) are in caretakers.json in the round's folder,
which the orchestrator writes by hand when it ends each machine's session; --from-branch takes none. It is a list of
rows, one a session: `machine`, `family` (haiku, sonnet, opus or fable), the session's usage in whole tokens
(`input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `output_tokens`), `dollars` and `day` (the
session's own estimate, not a bill, which is in no total, and the day it was read). A row is to hold no session's id,
title or name, and is weighed as agent_cost.py weighs. `machine` is a branch that round.json names or that sent a token
row of the round, a pool slot (3 or "slot-3"), or one of the pool's branches for a slot (claude/pool-slot-3,
claude/check-slot-3); a row with any other word is in no total, and the word is not copied into the manifest. A slot's
number stands for the one branch of the round that ends in -slot-3; a slot that only a job's record names may be
written as one of the pool's branches too.
`caretakers` is the rows' sum, and `total_with_caretakers` the total with it, only where the file is a list of whole
rows, every machine of the round that the stored files name (round.json's, one that sent token rows, the slot of each
try of a job) has a row, and no machine is left that cannot be named (a job with no record or a try with no slot, games
in a round with no `machines`, a token file that cannot be read). Otherwise both are `unknown`, and a gap says why. The
total is `unknown` too where the round plans games and no token of a player or an interviewer is counted. Like the other
token gaps, these change no verdict and no exit code. A round without the file has `caretakers` `unknown`, and no
`total_with_caretakers`.
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # tests/tools_check.py loads this script by its path
import agent_cost  # noqa: E402  (the weights of the four counts, and nothing runs on import)

REPO = Path(__file__).resolve().parents[2]
ROUNDS = "agents/results/rounds"
TYPES = ("NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK FAIRY").split()
NEEDED = ("status.json", "game.sav", "journal.md", "battles.csv")  # without these a game's folder is not a game
ALSO = ("interview.md", "bugs.md", "hints.md", "stops.log")
PER_GAME = ("commit", "rom_sha1", "model", "effort", "temper", "slot", "session_title", "started", "ended")  # the facts playthrough.py writes into a game's status.json
FROM_REPORT = ("play_hours", "sessions", "calls", "ktokens", "dollars", "bugs", "hints", "trainer_losses")
WRITES = ("--out", "--summary")  # the options of a job's command that name a file it writes, as in scheduler.py
SIM = "agents/sim/sim.py"  # its command also writes a settings file beside its --out, which the command does not name
ANIM = "tests/play/anim_sheet.py"  # its --out is a folder: the sheets it draws there are a picture job's results
SHEETS = "sheets"  # that folder's name in the job's own folder (agents/config/resources.yaml, the kind picture-sheets)
PICTURES = (".png", ".gif")
UNKEPT = "# A job's sheets stay out of git: only the one a ticket cites is kept (backup.py sheet).\n*\n!.gitignore\n"
ASKED = ("mode", "seed", "skill", "healed", "teams", "replay", "after_loss", "levels", "levers")  # of a settings file: the setting; the rest is what it was fought with
UNKNOWN = "unknown"
NOT_ITS = "not the file its record names"
GONE = "not here as a file, and its record names it"
LINKED = "a link or is reached through one"
HASHES = ("commit", "rom_sha1")  # the facts that say which game was played
SHA = r"[0-9a-f]{40}"
TOKENS = {"players": "agents/results/playthrough_runs.csv", "interviewers": "agents/results/interview_cost.csv"}  # as a machine's branch holds them
INTERVIEW = ("time", "runs", "tokens", "dollars")  # the columns interview.py writes
FAMILIES = ("haiku", "sonnet", "opus", "fable")
CARETAKERS = "caretakers.json"  # in the round's folder
CALL_MINUTES = 10  # interview.py writes a call's row once it has answered, and gives it this long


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


def is_hash(value) -> bool:
    return isinstance(value, str) and re.fullmatch(SHA, value) is not None


def game(folder: Path, name: str, report: dict[str, list]) -> dict:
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
    entry.update({fact: status.get(fact, UNKNOWN) for fact in HASHES})  # as written, so that what is no hash is seen and named
    rows = report.get(name, [])  # (line, row) for every row of the table that names this run
    entry["report"] = {key: rows[0][1][key] for key in FROM_REPORT if key in rows[0][1]} if len(rows) == 1 else UNKNOWN
    if len(rows) > 1:
        entry["report_lines"] = [line for line, _ in rows]  # none of them is taken for the others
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
        with open(root / "agents/results/playthrough_runs.csv", newline="") as table:
            rows = csv.DictReader(table)
            for row in rows:
                report.setdefault(row["run"], []).append((rows.line_num, row))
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


def records_of(folder: Path) -> list[Path]:
    """The record files of one job, oldest try first."""
    return sorted(folder.glob("record-try*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0))


def command_in(text: str | bytes) -> list:
    """The command of a job's record, from the record's text; [] where it cannot be read."""
    try:
        command = json.loads(text)["command"]
        return command if isinstance(command, list) else []
    except (ValueError, KeyError, TypeError, RecursionError):
        return []


def command_of(record: Path) -> list:
    try:
        return command_in(record.read_text())
    except (OSError, ValueError):
        return []


def plain_name(word: str, own: str) -> bool:
    """The path reads as a file's plain name in the folder `own`."""
    return word.startswith(f"{own}/") and re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", word[len(own) + 1:]) is not None


def runs_sim(command: list) -> bool:
    """The command names sim.py, however its path is spelled (./agents/sim/sim.py is the same file)."""
    return any(isinstance(word, str) and os.path.normpath(word) == SIM for word in command)


def settings_files(command: list, own: str) -> list[str]:
    """The settings file sim.py writes beside its --out; none for another command, or an --out that is not in `own`."""
    return [os.path.splitext(word)[0] + ".json" for option, word in zip(command, command[1:])
            if runs_sim(command) and option == "--out" and isinstance(word, str) and plain_name(word, own)]


def sheets_folder(command: list, own: str) -> str:
    """The folder a picture job of the folder `own` draws its sheets into, where its command names it; else ""."""
    folder = f"{own}/{SHEETS}"
    draws = any(isinstance(word, str) and os.path.normpath(word) == ANIM for word in command)
    return folder if draws and ("--out", folder) in zip(command, command[1:]) else ""


def is_sheet(word: str, folder: str) -> bool:
    return plain_name(word, folder) and word.endswith(PICTURES)


def named_results(command: list, own: str) -> list[str]:
    """The paths a record's command names after --out and --summary, as they are written there, and the settings file
    that goes with them. A picture job's folder of sheets is none of them: sheets_of() reads it."""
    sheets = sheets_folder(command, own)
    named = [word for option, word in zip(command, command[1:]) if option in WRITES and isinstance(word, str) and word != sheets]
    return list(dict.fromkeys(named + settings_files(command, own)))


def own_file(word: str, root: Path, own: str) -> bool:
    """The path is a file's plain name in the job's own folder `own`, and no symlink lies on the way to it."""
    return plain_name(word, own) and not (root / word).is_symlink() and (root / word).resolve() == root.resolve() / word  # resolve() keeps a loop as it is


def bytes_of(path: Path) -> bytes | None:
    """The file's bytes; None when it cannot be read."""
    try:
        return path.read_bytes()
    except OSError:
        return None


def recorded_results(record: Path) -> list | None:
    """The `results` of a job's record, as run_job.py writes them: path, size and sha1 of each file its command left.
    None for a record without the field; [] for one that holds no list there, and so names no file."""
    try:
        said = json.loads(record.read_text())["results"]
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        return None
    return said if isinstance(said, list) else []


def sheets_of(folder: str, root: Path) -> tuple[list[dict], list[str], dict[str, str]]:
    """As results_of, for a picture job's folder of sheets: every .png and .gif in it. A folder with none is missing
    them, unless a run that wrote the manifest had found some there and left its .gitignore."""
    there, missing, wrong, place = [], [], {}, root / folder
    if place.is_symlink() or place.resolve() != root.resolve() / folder:
        return [], [f"{folder} (not a folder of the job's own folder)"], {folder: LINKED}
    for path in sorted(place.iterdir()) if place.is_dir() else []:
        word = f"{folder}/{path.name}"
        if not path.name.endswith(PICTURES):
            continue
        if path.is_symlink():
            wrong[word] = LINKED
            missing.append(f"{word} ({LINKED})")
        elif not own_file(word, root, folder) or not path.is_file():
            missing.append(f"{word} (not a file of the job's own folder)")
        elif (data := bytes_of(path)) is None:
            missing.append(f"{word} (cannot be read)")
        elif not data:
            missing.append(f"{word} (empty)")
        else:
            there.append({"path": word, "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()})
    if not there and not missing and not (place / ".gitignore").is_file():
        missing.append(f"{folder} (no sheet)")
    return there, missing, wrong


def results_of(folder: Path, root: Path) -> tuple[list[dict], list[str], dict[str, str], bool]:
    """(the result files of a job's newest record that are there, with size and sha1; those that are not; what is wrong
    with each that was swapped or deleted, by its path, which the second list holds too; whether that record has
    `results`)."""
    there, missing, wrong, records = [], [], {}, records_of(folder)
    said = recorded_results(records[-1]) if records else None
    own = folder.relative_to(root).as_posix()
    for word in named_results(command_of(records[-1]), own) if records else []:
        named = [one for one in said or [] if isinstance(one, dict) and one.get("path") == word]
        if not own_file(word, root, own):
            if plain_name(word, own):  # a link lies on the way: something was put in the file's place
                wrong[word] = LINKED
            missing.append(f"{word} (not a file of the job's own folder)")
        elif not (root / word).is_file():
            if named:
                wrong[word] = GONE
            missing.append(word)
        elif (data := bytes_of(root / word)) is None:
            missing.append(f"{word} (cannot be read)")
        else:
            found = {"path": word, "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()}
            if said is not None and (not named or any(one != found for one in named)):  # also a file emptied since
                wrong[word] = NOT_ITS
                missing.append(f"{word} ({NOT_ITS})")
            elif not data:
                missing.append(f"{word} (empty)")
            else:
                there.append(found)
    if records and (sheets := sheets_folder(command_of(records[-1]), own)):
        drawn, without, swapped = sheets_of(sheets, root)
        there, missing, wrong = there + drawn, missing + without, {**wrong, **swapped}
    return there, missing, wrong, said is not None


def runs_in(settings_file: Path) -> list[dict] | str:
    """Each run of a sim.py settings file: its configuration's hash, its ROM's sha1 and its setting; the word unknown
    when the file does not say all three of every run."""
    try:
        runs = [{"config": run["config"], "rom_sha1": run["settings"]["rom"], "setting": {key: run["settings"][key] for key in ASKED if key in run["settings"]}}
                for run in json.loads(settings_file.read_text())["runs"]]
        assert runs and all(re.fullmatch(r"[0-9a-f]{12}", run["config"]) and is_hash(run["rom_sha1"]) and "mode" in run["setting"] for run in runs)
        json.dumps([[[[runs]]]], indent=1)  # as deep as the manifest holds it: what is too deep to write there is unknown too
    except (OSError, ValueError, KeyError, TypeError, AssertionError, RecursionError):
        return UNKNOWN
    return runs


def roms_in(settings_file: Path) -> set[str]:
    """Every ROM a settings file's runs name, also where another run of the file does not say all it should."""
    try:
        return {rom for run in json.loads(settings_file.read_text())["runs"]
                if isinstance(run, dict) and isinstance(run.get("settings"), dict) and is_hash(rom := run["settings"].get("rom"))}
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        return set()


def says_done(record: dict) -> bool:
    """The one end of a try that counts as done: the state `done` with exit code 0."""
    return record["state"] == "done" and type(record["exit_code"]) is int and record["exit_code"] == 0


def tries_of(folder: Path) -> list[dict]:
    """Every record of one job, oldest try first; a record that cannot be read is a try that failed to be recorded."""
    tries = []
    for path in records_of(folder):
        try:
            record = json.loads(path.read_text())
            assert isinstance(record, dict)
            json.dumps([[[[record]]]], indent=1)  # as runs_in: what is too deep to write into the manifest is not read
        except (OSError, ValueError, AssertionError, RecursionError):
            record = {"state": "unreadable record"}
        tries.append({"try": int(re.sub(r"\D", "", path.stem) or 0), **{key: record.get(key, UNKNOWN) for key in
                                                                        ("state", "exit_code", "commit", "rom_sha1", "kind", "slot", "started", "ended", "minutes")}})
    return tries


def jobs_of(description: dict, folder: Path, root: Path) -> tuple[list[dict], list[str], list[str], dict[str, set[str]], list[str], list[str], list[str]]:
    """(the planned jobs with their tries and result files, the ids with no record, the ids whose newest try did not
    end as done or whose result files are not all there, the ROMs each simulator job's settings file names, the faults
    of files that were swapped or deleted, the gaps for files whose record names none, the ids of the simulator jobs
    whose settings file is one of those faults)."""
    jobs, missing, failed, roms, faults, gaps, untrusted = [], [], [], {}, [], [], []
    planned = description.get("jobs", [])
    extra = sorted(p.name for p in (folder / "jobs").iterdir() if p.is_dir() and p.name not in planned) if (folder / "jobs").is_dir() else []
    for job_id in [*planned, *extra]:
        tries = tries_of(folder / "jobs" / job_id)
        there, without, wrong, says = results_of(folder / "jobs" / job_id, root)
        faults += [f"job {job_id}: {word} is {why}" for word, why in wrong.items()]
        records = records_of(folder / "jobs" / job_id)
        command = command_of(records[-1]) if records else []
        sheets = sheets_folder(command, (folder / "jobs" / job_id).relative_to(root).as_posix())
        if sheets and there:
            gaps.append(f"job {job_id}: no record holds the size or sha1 of a sheet, so its sheets are not shown to be the machine's")
        elif sheets and not without:
            gaps.append(f"job {job_id}: its sheets are not kept in git, and none is here")
        elif there and not says:
            gaps.append(f"job {job_id}: its record names no `results`, so these files are not shown to be the machine's: "
                        + ", ".join(Path(result["path"]).name for result in there))
        if job_id not in planned:
            state = "not planned"
        elif not tries:
            state = "missing"
            missing.append(job_id)
        else:
            state = tries[-1]["state"]
            if not says_done(tries[-1]) or without:
                failed.append(job_id)
        entry = {"id": job_id, "state": state, "tries": tries, "results": there, "missing_results": without}
        if runs_sim(command):
            beside = settings_files(command, (folder / "jobs" / job_id).relative_to(root).as_posix())
            read = [result["path"] for result in there if result["path"] in beside]  # only a file that passed as a result file is read
            entry["sim"] = runs_in(root / read[-1]) if read else UNKNOWN
            roms[job_id] = roms_in(root / read[-1]) if read else set()
            if any(word in wrong for word in beside):
                untrusted.append(job_id)
        jobs.append(entry)
    return jobs, missing, failed, roms, faults, gaps, untrusted


def shown(setting: str) -> str:
    """A setting for a GAP line: a long one is cut, and ends in a hash of the whole, so that two never read alike."""
    return setting if len(setting) <= 200 else f"{setting[:200]}... (cut; sha1 of the whole {hashlib.sha1(setting.encode()).hexdigest()[:12]})"


def other_roms(jobs: list[dict], roms: dict[str, set[str]]) -> list[str]:
    """One line for each simulator job whose settings file names another ROM than its newest record."""
    lines = []
    for job in jobs:
        if not roms.get(job["id"]) or not is_hash(record := job["tries"][-1]["rom_sha1"]):  # one of the two names no ROM
            continue
        if others := sorted(roms[job["id"]] - {record}):
            lines.append(f"simulator job {job['id']}: its record says ROM {record[:10]} and its settings file says ROM {', '.join(rom[:10] for rom in others)}")
    return lines


def setting_gaps(jobs: list[dict]) -> list[str]:
    """The simulator jobs of one setting that differ in configuration or ROM, and those whose setting cannot be told.
    Only a job whose newest try is done is looked at: any other is listed as failed."""
    settings, unknown = {}, []  # setting -> (config, ROM) -> the jobs, each once
    for job in jobs:
        if "sim" not in job or not says_done(job["tries"][-1]):
            continue
        if job["sim"] == UNKNOWN:
            unknown.append(job["id"])
            continue
        for run in job["sim"]:
            settings.setdefault(json.dumps(run["setting"], sort_keys=True), {}).setdefault((run["config"], run["rom_sha1"]), {})[job["id"]] = None
    gaps = ["simulator jobs of one setting differ in configuration or ROM: "
            + "; ".join(f"config {config} on ROM {rom[:10]}: {len(ids)} ({', '.join(list(ids)[:5])})" for (config, rom), ids in found.items())
            + f"; the setting is {shown(setting)}" for setting, found in settings.items() if len(found) > 1]
    if unknown:
        gaps.append(f"{len(unknown)} simulator jobs have no settings file that says their setting, configuration and ROM, and are compared with no other: "
                    + ", ".join(unknown[:5]))
    return gaps


def machine_name(ref: str) -> str:
    """A machine is its branch: the same name whether it is read here or as it was fetched."""
    return re.sub(r"^(refs/)?((heads|remotes)/)?(origin/)?", "", ref)


def branch_of(root: Path, ref: str) -> str:
    """The machine of a REF that names a branch, however it is written; "" for one that names none."""
    full = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", "--symbolic-full-name", "--end-of-options", ref],
                          capture_output=True, text=True).stdout.strip()
    return machine_name(full) if full.startswith(("refs/heads/", "refs/remotes/")) else ""


def token_file(machine: str) -> str:
    """The name of the file a machine's token rows are kept in."""
    return re.sub(r"[^A-Za-z0-9._-]", "_", machine.replace("/", "__")) + ".json"


def of_round(run, description: dict) -> bool:
    return any(str(run).endswith(f"-{tag}") for tag in description.get("games", {}))


def table_rows(data: bytes) -> tuple[list[dict], list[str]] | None:
    """(the whole rows of a CSV file's bytes, those that are not whole, each by its line and how it starts); None when
    the bytes are no table. A row is whole with as many fields as the header and a newline after it: the writers end
    every row so, and a number that was cut short still reads as a number."""
    text = data.decode(errors="replace")
    reader = csv.reader(io.StringIO(text, newline=""))
    try:
        records = [(reader.line_num, fields) for fields in reader if fields]
    except csv.Error:
        return None
    header, rows, broken = records[0][1] if records else [], [], []
    for at, (line, fields) in enumerate(records):
        if len(fields) != len(header) or at == len(records) - 1 and not text.endswith("\n"):
            broken.append(f"line {line} (starts {fields[0][:60]!r})")
        elif at:
            rows.append(dict(zip(header, fields)))
    return rows, broken


def number(value) -> int | None:
    return int(value) if re.fullmatch(r"[0-9]{1,15}", str(value)) else None


def minute_of(said, later: int = 0) -> str:
    """A game's recorded time as interview.py writes one, `later` minutes on; "" where it records none."""
    try:
        when = datetime.datetime.strptime(str(said), "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return ""
    return f"{when + datetime.timedelta(minutes=later):%Y-%m-%d %H:%M}"


def family(model) -> str:
    return next((name for name in FAMILIES if name in str(model).lower()), UNKNOWN)


def slot_in(name: str) -> int | None:
    """The slot a machine's name says: 3 for "3", "slot-3" and a branch that ends in -slot-3; None for another name."""
    found = re.fullmatch(r"(?:(?:.*[/_-])?slot[ -]?)?([1-9][0-9]{0,2})", name)
    return int(found.group(1)) if found else None


def caretaker_machine(said, branches: list[str]) -> str | None:
    """The machine a caretaker's row names, under the name the round knows it by; None where it names none. Only a
    branch of the round, a slot's number and the pool's branch of a slot are taken: the word goes into a public file."""
    said = str(said) if type(said) is int and 0 < said < 1000 else said
    if not isinstance(said, str):
        return None
    name = machine_name(said)
    if name in branches:  # whatever a branch's name holds
        return name
    found = re.fullmatch(r"(claude/(?:pool|check)-slot-|(?:slot[ -]?)?)([1-9][0-9]{0,2})", name)
    if not found:
        return None
    slot = int(found.group(2))
    of_slot = [branch for branch in branches if slot_in(branch) == slot]
    if not of_slot:
        return f"slot-{slot}"  # as the slot of a job's record is named
    return of_slot[0] if len(of_slot) == 1 and not found.group(1).startswith("claude/") else name  # another branch is another machine


def caretaker_rows(path: Path, branches: list[str]) -> tuple[list[tuple[str, str, int]] | None, list[str], set[str | None]]:
    """((machine, family, weighted tokens) of each whole row of the caretakers' file, the gaps about the file and its
    rows, the machines of the rows that are in no total; None among them for one whose machine cannot be told). The
    first is None where the file is no list of rows."""
    try:
        assert path.is_file()
        rows = json.loads(path.read_bytes())
        assert isinstance(rows, list)
    except (OSError, ValueError, AssertionError, RecursionError):
        return None, [f"{CARETAKERS} cannot be read as a list of rows: the caretakers' tokens are unknown"], {None}
    counted, gaps, spoiled, seen = [], [], set(), {}
    for place, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            gaps.append(f"{CARETAKERS}, row {place} is no object: it is in no total")
            spoiled.add(None)
            continue
        machine = caretaker_machine(row.get("machine"), branches)
        where = f"{CARETAKERS}, row {place}" + (f" ({machine})" if machine else "")
        counts = {kind: row.get(kind) for kind in agent_cost.KINDS}
        why = [] if machine else ["names no machine"]
        if wrong := [kind for kind, value in counts.items() if type(value) is not int or not 0 <= value < 10 ** 15]:
            why.append(f"holds no whole number of tokens as {', '.join(wrong)}")
        elif not any(counts.values()):
            why.append("holds 0 tokens of every kind, and a session that ran used some")
        if why:
            gaps.append(f"{where} {' and '.join(why)}: it is in no total")
            spoiled.add(machine)
            continue
        model = row.get("family") if row.get("family") in FAMILIES else UNKNOWN
        key = (machine, model, *counts.values())
        if key in seen:
            gaps.append(f"{where} is row {seen[key]} again (the same machine, family and counts): counted once")
            continue
        seen[key] = place
        if model == UNKNOWN:
            gaps.append(f"{where} names none of the families {', '.join(FAMILIES)}: counted under unknown")
        counted.append((machine, model, agent_cost.weighted(counts)))
    return counted, gaps, spoiled


def tokens_of(description: dict, folder: Path, root: Path, games: list[dict], jobs: list[dict]) -> tuple[dict | None, list[str]]:
    """(the round's tokens for each machine and model family, the gaps about them), from the rows kept in the round's
    folder; (None, []) for a round that was stored before they were collected (see above)."""
    files = sorted((folder / "tokens").glob("*.json"))
    theirs = os.path.lexists(folder / CARETAKERS)  # the round has a caretakers' file, whole or not
    if "machines" not in description and not files and not theirs and all(game[fact] == UNKNOWN for game in games for fact in PER_GAME):
        return None, []
    held, broken, gaps = {}, {}, []  # machine -> kind -> its rows; machine -> its rows that are not whole
    lost = False  # a token file cannot be read: its machine may be named nowhere else
    for path in files:
        try:
            data = json.loads(path.read_text())
            assert isinstance(data, dict)  # valid JSON need not be an object: `[]` has no `get`
            unreadable = data.get("unreadable", [])
            assert isinstance(data["branch"], str) and isinstance(unreadable, list)  # a file that is not whole is in no total
            held[data["branch"]] = {kind: [dict(row) for row in data[kind]] for kind in TOKENS}
            broken[data["branch"]] = [str(where) for where in unreadable]
        except (OSError, ValueError, KeyError, TypeError, AssertionError, RecursionError):
            gaps.append(f"tokens/{path.name} cannot be read: its rows are in no total")
            lost = True
    if "machines" not in description:
        gaps.append("round.json names no `machines`, the branches the round's players ran on: a machine that sent no rows cannot be named")
    counted, shared, repeated = [], {}, {}  # (kind, machine, family, tokens); machines -> rows they all hold, once or more often
    unread, unread_rows = [], 0  # the games and calls with a row that holds no number, and how many rows hold none
    sent = {kind: set() for kind in TOKENS}

    def count(kind: str, of, model: str, tokens: int, most: int = 1) -> None:
        owner = " and ".join(sorted(of))
        if len(of) > 1:
            found = repeated if most > 1 else shared
            found[owner] = found.get(owner, 0) + 1
        counted.append((kind, owner, model, tokens))

    runs = {}  # run -> machine -> its rows of the run
    for machine, kinds in held.items():
        for row in kinds["players"]:
            if of_round(row.get("run"), description):
                runs.setdefault(str(row["run"]), {}).setdefault(machine, []).append(row)
                sent["players"].add(machine)
    local, broken["this checkout"] = {}, []  # kind -> the whole rows of the table here
    for kind, path in TOKENS.items():
        found = table_rows(bytes_of(root / path) or b"") if (root / path).is_file() else None
        local[kind], not_whole = found or ([], [])
        broken["this checkout"] += [f"{path}, {where}" for where in not_whole]
    models = {game["name"]: game["model"] for game in games}
    for run, of in sorted(runs.items()):
        if any(len(rows) > 1 for rows in of.values()):
            gaps.append(f"a machine names {run} more than once ({', '.join(sorted(of))}): its players' tokens are counted nowhere")
            continue
        said = {machine: number(rows[0].get("ktokens")) for machine, rows in of.items()}
        if None in said.values():
            unread.append(run)
            unread_rows += list(said.values()).count(None)
        elif len(set(said.values())) > 1:
            gaps.append(f"the players' rows of {run} differ between machines, and are counted nowhere: "
                        + ", ".join(f"{machine} says {said[machine]} thousand" for machine in sorted(said)))
        else:
            count("players", of, family(models.get(run)), 1000 * next(iter(said.values())))
    here, without = [], []  # games no machine has a row for: counted from this checkout's table, or from nowhere
    whole = {row.get("run") for row in local["players"]}
    for game in games:
        if game["name"] not in runs:
            value = None if game["report"] == UNKNOWN or game["name"] not in whole else number(game["report"].get("ktokens"))
            if value is None:
                without.append(game["name"])
            else:
                here.append(game["name"])
                counted.append(("players", UNKNOWN, family(game["model"]), 1000 * value))

    calls = {}  # an interviewer's row -> machine -> how often it has it
    for machine, kinds in held.items():
        for row in kinds["interviewers"]:
            seen = calls.setdefault(tuple(str(row.get(column)) for column in INTERVIEW), {})
            seen[machine] = seen.get(machine, 0) + 1
    first = min(filter(None, (minute_of(game["started"]) for game in games)), default="")
    ends = {game["name"]: minute_of(game["ended"], CALL_MINUTES) for game in games}

    def last_end(machine: str) -> str | None:
        """After this no call of the machine is about the round; "" where a game it could be about records no end, None
        where there is no game it could be about."""
        its = [ends.get(run, "") for run, of in runs.items() if machine in of] or list(ends.values())
        if not its:
            return None
        return max(its) if all(its) else ""

    earlier, later, unbounded, gameless = 0, 0, 0, 0
    for (time, _, tokens, _), of in sorted(calls.items()):
        until = [last_end(machine) for machine in of]
        if all(end is None for end in until):
            gameless += 1
            continue
        if time < first:
            earlier += 1
            continue
        if all(until) and time > max(until):
            later += 1
            continue
        sent["interviewers"].update(of)
        if number(tokens) is None:
            unread.append(f"the interviewer's call of {time}")
            unread_rows += sum(of.values())
        else:
            unbounded += not all(until)
            count("interviewers", of, UNKNOWN, number(tokens) * max(of.values()), max(of.values()))

    # A branch that holds only rows of an earlier round (a job's machine, say) is no machine of this one.
    machines = sorted({*map(machine_name, description.get("machines", [])), *sent["players"], *sent["interviewers"]})
    for kind, whose in (("players", "players'"), ("interviewers", "interviewers'")):
        if silent := [machine for machine in machines if machine not in sent[kind]]:
            gaps.append(f"machines with no {whose} token row of the round: {', '.join(silent)}")
    if without:
        gaps.append(f"{len(without)} games have no players' token row, on a machine or here, and are in no total: {', '.join(without[:5])}")
    if here:
        gaps.append(f"{len(here)} games have a players' token row only in this checkout's table: counted under the machine unknown")
    gaps += [f"{number_of} token rows are the same on {owner}: each is counted once, under them together" for owner, number_of in shared.items()]
    gaps += [f"{number_of} interviewers' calls are on {owner}, more than once on one of them: each is counted under them together, as often as the one "
             "that holds it most often holds it" for owner, number_of in repeated.items()]
    gaps += [f"{len(rows)} token rows of {where} are not whole (cut short, or not the header's number of fields) and are in no total: {', '.join(rows[:5])}"
             for where, rows in sorted(broken.items()) if rows]
    if unread:
        gaps.append(f"{unread_rows} token rows hold no whole number of tokens and are in no total: {', '.join(unread[:5])}")
    if any(kind == "interviewers" for kind, *_ in counted):
        gaps.append("the interviewers' rows name no model: their model family is unknown")
    if gameless:
        gaps.append(f"{gameless} interviewers' rows are left out: no game of the round is stored and their machines have no players' row of it, "
                    "so nothing shows that they are this round's")
    if calls and not first and not gameless:
        gaps.append("no game records its start: an interviewer's row of another round cannot be told from this one's, and every one is counted")
    if earlier:
        gaps.append(f"{earlier} interviewers' rows are from before the round's first recorded start ({first}) and are left out")
    if later:
        gaps.append(f"{later} interviewers' rows are from more than {CALL_MINUTES} minutes after the last recorded end of their machine's games and are left out")
    if unbounded:
        gaps.append(f"{unbounded} interviewers' rows are counted though a game they could be about records no end: a later round's call cannot be told from this one's")
    if loose := [row for row in local["interviewers"] if tuple(str(row.get(c)) for c in INTERVIEW) not in calls and str(row.get("time")) >= first]:
        gaps.append(f"{len(loose)} rows of {TOKENS['interviewers']} here are on no collected branch: they name no machine, and are not counted")
    caretakers, spoiled = UNKNOWN, set()
    if not theirs:
        gaps.append("the caretakers' tokens are recorded in no file: they are unknown, and in no total")
    else:
        rows, said, spoiled = caretaker_rows(folder / CARETAKERS, machines)
        gaps += said
        counted += [("caretakers", *row) for row in rows or []]
        tries = [(job["id"], one["slot"]) for job in jobs for one in job["tries"]]
        slots = {slot for _, slot in tries if type(slot) is int and slot > 0}
        needed = {*machines, *(f"slot-{slot}" for slot in slots if not any(slot_in(machine) == slot for machine in machines))}
        named = {machine for machine, *_ in rows or []}
        nameless = dict.fromkeys([job["id"] for job in jobs if job["state"] == "missing"]
                                 + [job for job, slot in tries if slot != "here" and not (type(slot) is int and slot > 0)])
        why = []  # why the rows' sum is not the round's
        if rows is not None and (silent := sorted(needed - named - spoiled)):
            why.append(f"{CARETAKERS} has no row for these machines of the round: {', '.join(silent)}")
        if nameless:
            why.append(f"{len(nameless)} jobs have no record that says on which machine each try ran: {', '.join(list(nameless)[:5])}")
        if description.get("games") and "machines" not in description:
            why.append("round.json names no `machines`, so it cannot be told that every machine has a row")
        if lost:
            why.append("a token file cannot be read, so it cannot be told that every machine has a row")
        if rows == [] and not (why or spoiled):
            why.append(f"{CARETAKERS} holds no row")
        gaps += [f"the caretakers' tokens are unknown: {reason}" for reason in why]
        if unnamed := sorted(named - needed):
            gaps.append(f"{CARETAKERS} has rows for machines the round's files do not name, counted with the others: {', '.join(unnamed)}")

    def by_family(kind: str, machine: str | None = None) -> dict | str:
        total = {}
        for found_kind, owner, model, tokens in counted:
            if found_kind == kind and machine in (None, owner):
                total[model] = total.get(model, 0) + tokens
        return dict(sorted(total.items())) or UNKNOWN

    kinds = [*TOKENS, *(["caretakers"] if theirs else [])]
    without_them = [tokens for kind, *_, tokens in counted if kind != "caretakers"]
    total = sum(without_them) if without_them else UNKNOWN
    with_them = {}
    if theirs:
        if not (why or spoiled):
            caretakers = by_family("caretakers")
        short = caretakers == UNKNOWN or total == UNKNOWN and bool(description.get("games"))  # a round of jobs has no players
        with_them = {"total_with_caretakers": UNKNOWN if short else sum(caretakers.values()) + (0 if total == UNKNOWN else total)}

    def share(kind: str, machine: str) -> dict | str:
        """One machine's; a caretaker's is unknown where a row that is in no total is, or may be, its own."""
        return UNKNOWN if kind == "caretakers" and spoiled & {machine, None} else by_family(kind, machine)

    return {"unit": "weighted tokens (input 1, cache writes 1.25, cache reads 0.1, output 5), by model family; a players' row holds thousands",
            "players": by_family("players"), "interviewers": by_family("interviewers"), "caretakers": caretakers,
            "total_without_caretakers": total, **with_them,
            "machines": {machine: {kind: share(kind, machine) for kind in kinds}
                         for machine in sorted({*machines, *(owner for _, owner, *_ in counted)})}}, gaps


def collect(round_id: str, root: Path = REPO, *, differs: list[str] = ()) -> dict:
    """The round's manifest. `differs`: what the --from-branch of this run found to differ (from_branches), each a fault."""
    folder = root / ROUNDS / round_id
    try:
        description = json.loads((folder / "round.json").read_text())
        assert isinstance(description, dict) and description.get("round") == round_id
        machines = description.get("machines", [])
        assert isinstance(machines, list) and all(isinstance(machine, str) for machine in machines)
    except (OSError, ValueError, AssertionError, RecursionError):
        raise No(f"{ROUNDS}/{round_id}/round.json is missing or does not describe the round {round_id}") from None
    games, missing_games, faults = games_of(description, root)
    jobs, missing_jobs, failed_jobs, job_roms, job_faults, unshown, untrusted = jobs_of(description, folder, root)
    failed_games = [g["name"] for g in games if g["files"]["missing"] or g["state"] != "done"]  # playing, parked, new, stuck: none of them is a finished game
    faults += [*job_faults, *differs]
    faults += [f"{g['name']}: its status.json says type {g['type_in_status']}, and its folder's name says {g['type']}" for g in games if "type_in_status" in g]
    if not games and not missing_games and not description.get("jobs"):
        faults.append("the round plans no game and no job: there is nothing to be complete")
    faults += [f"{g['name']}: agents/results/playthrough_runs.csv names it more than once, at lines {' and '.join(map(str, g['report_lines']))}: no row is taken"
               for g in games if "report_lines" in g]
    recorded = {key: description.get("recorded", {}).get(key, UNKNOWN) for key in ("commit", "rom_sha1", "build", "simulator", "models", "dates", "machines")}
    compared = [(g["name"], g) for g in games] + [(f"job {j['id']}", j["tries"][-1]) for j in jobs if j["tries"]]
    junk = [f"{who}: its {fact} is {str(row[fact])[:60]!r}, not 40 hex digits: not compared" for who, row in [*compared, ("round.json", recorded)]
            for fact in HASHES if row[fact] != UNKNOWN and not is_hash(row[fact])]
    faults += junk
    gaps = []
    never = [fact for fact in PER_GAME if games and all(g[fact] == UNKNOWN for g in games)]
    if never:
        gaps.append(f"no game of the round records its {', '.join(never)}: each is unknown")
    gaps += [f"the round's {key} is unknown" for key, value in recorded.items() if value == UNKNOWN]
    no_report = [g["name"] for g in games if g["report"] == UNKNOWN and "report_lines" not in g]
    if no_report:
        gaps.append(f"{len(no_report)} games have no row in agents/results/playthrough_runs.csv: {', '.join(no_report[:5])}")
    another_rom = other_roms(jobs, job_roms)
    gaps += another_rom + setting_gaps(jobs) + unshown
    tokens, token_gaps = tokens_of(description, folder, root, games, jobs)
    gaps += token_gaps
    commits, roms = ({row[fact] if is_hash(row[fact]) else UNKNOWN for _, row in compared} for fact in HASHES)
    own = {fact: recorded[fact] if is_hash(recorded[fact]) else UNKNOWN for fact in HASHES}  # the round's, as far as it can be compared
    if not commits:
        comparable = UNKNOWN
    elif UNKNOWN in commits or UNKNOWN in roms:
        comparable = UNKNOWN
    else:
        comparable = "yes" if len(commits) == 1 and len(roms) == 1 and own["commit"] in (UNKNOWN, *commits) and own["rom_sha1"] in (UNKNOWN, *roms) else "no"
    why_unknown = "whether every game and job ran on one commit and one ROM is not recorded"
    if junk:
        why_unknown = "whether every game and job ran on one commit and one ROM cannot be told: not every commit and ROM hash is 40 hex digits (see the faults)"
    if comparable == "yes" and (missing_games or missing_jobs):  # what is not here has not been compared
        comparable, why_unknown = UNKNOWN, f"{len(missing_games)} planned games and {len(missing_jobs)} planned jobs are missing"
    elif comparable == "yes" and junk:
        comparable = UNKNOWN
    elif comparable == "yes" and another_rom:
        comparable, why_unknown = UNKNOWN, f"{len(another_rom)} simulator jobs have a settings file that names another ROM than their record"
    elif comparable == "yes" and untrusted:  # it is not read, so what it names is not known
        comparable, why_unknown = UNKNOWN, f"{len(untrusted)} simulator jobs have a settings file that was swapped or deleted (see the faults), and it is not read"
    if comparable == "no":
        gaps.append(f"not comparable: {len(commits)} commits and {len(roms)} ROMs among the round's games and jobs"
                    + ("" if own["commit"] in (UNKNOWN, *commits) else f"; none is the commit the round records ({own['commit'][:10]})")
                    + ("" if own["rom_sha1"] in (UNKNOWN, *roms) else f"; none is the ROM the round records ({own['rom_sha1'][:10]})"))
    elif comparable == UNKNOWN:
        gaps.append(f"not shown comparable: {why_unknown}")
    return {"round": round_id, "about": description.get("about", ""), "written_by": "agents/orchestrator/aggregate.py, from the stored files; nothing here is a guess",
            "recorded": recorded,
            "complete": "yes" if not (missing_games or missing_jobs or failed_games or failed_jobs or faults) else "no", "comparable": comparable,
            "counts": {"games_planned": len(games) + len(missing_games) - len([f for f in faults if "not in the plan" in f]), "games_found": len(games),
                       "games_missing": len(missing_games), "games_failed": len(failed_games), "jobs_planned": len(description.get("jobs", [])),
                       "jobs_missing": len(missing_jobs), "jobs_failed": len(failed_jobs),
                       "answers": sum(g["files"]["answers"] for g in games), "pictures": sum(g["files"]["pictures"] for g in games),
                       "states": {state: sum(1 for g in games if g["state"] == state) for state in sorted({str(g["state"]) for g in games})}},
            "missing": {"games": missing_games, "jobs": missing_jobs}, "failed": {"games": failed_games, "jobs": failed_jobs}, "faults": faults, "gaps": gaps,
            **({} if tokens is None else {"tokens": tokens}), "games": games, "jobs": jobs}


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


def on_branch(root: Path, ref: str, path: str) -> bytes | None:
    """The bytes of a plain file of the branch; None for what is not there, a link or a folder."""
    entry = subprocess.run(["git", "-C", str(root), "ls-tree", "-z", ref, "--", path], capture_output=True).stdout
    if not entry.startswith((b"100644 blob ", b"100755 blob ")):
        return None
    return subprocess.run(["git", "-C", str(root), "cat-file", "blob", entry.split()[2].decode()], capture_output=True, check=True).stdout


def files_on_branch(root: Path, ref: str, folder: str) -> list[str]:
    """What the branch has in one folder, each by its path."""
    listed = subprocess.run(["git", "-C", str(root), "ls-tree", "-z", "--name-only", ref, "--", f"{folder}/"], capture_output=True).stdout
    return [os.fsdecode(name) for name in listed.split(b"\0") if name]


def results_from_branch(round_id: str, ref: str, root: Path = REPO, *, differs: list[str] | None = None) -> list[str]:
    """Copies out of one branch the result files of the newest record here of each job (named_results), when that record
    says done and the branch has it as it is here. Returns what it did, line by line; a file that is here with other
    bytes is kept, and its line is also added to `differs`, also where the branch's record of that try has other
    content than the one here: then the files that only the branch's record names are looked at too."""
    base = f"{ROUNDS}/{round_id}/jobs"

    lines = []
    for folder in sorted((root / base).glob("*")):
        records = records_of(folder)
        if not records:
            continue
        own, newest, done = f"{base}/{folder.name}", records[-1], says_done(tries_of(folder)[-1])
        theirs = on_branch(root, ref, f"{own}/{newest.name}")  # the branch's record of that try
        same_run = theirs == newest.read_bytes()
        named = named_results(command_of(newest), own) + ([] if theirs is None else named_results(command_in(theirs), own))
        sheets = sheets_folder(command_of(newest), own)
        if sheets:
            named += [word for word in files_on_branch(root, ref, sheets) if is_sheet(word, sheets)]
        for word in dict.fromkeys(named):
            if not own_file(word, root, sheets if sheets and is_sheet(word, sheets) else own):
                if same_run:
                    lines.append(f"{ref}: {own}/{newest.name} names {word}, which is not a file of the job's own folder: not taken")
                continue
            data, target = on_branch(root, ref, word), root / word
            if data is None or target.is_file() and bytes_of(target) == data:
                continue
            if not same_run and (theirs is None or not target.exists()):
                lines.append(f"{ref}: {word} not taken: the branch does not have the job's newest record here ({newest.name})")
            elif same_run and not done:
                lines.append(f"{ref}: {word} not taken: the job's newest record here ({newest.name}) does not say done with exit code 0")
            elif target.exists():
                lines.append(f"{ref}: {word} is here already with other content: kept as it is, not overwritten")
                if differs is not None:
                    differs.append(lines[-1])
            else:
                target.parent.mkdir(exist_ok=True)  # a folder of sheets is not there before the first of them
                target.write_bytes(data)
                lines.append(f"{ref}: took {word}")
    return lines


def tokens_from_branch(round_id: str, ref: str, root: Path = REPO) -> list[str]:
    """Keeps one branch's token rows of the round in the round's folder, in a file of its own. Returns what it did; a
    file that is here already with other rows is kept. Delete it to take the newer ones, and only before it is
    committed: once `dev` holds it, it is a stored result that the evidence check holds to its bytes, and it stays."""
    try:
        description = json.loads((root / ROUNDS / round_id / "round.json").read_text())
        planned = [machine_name(machine) for machine in description.get("machines", [])]
        tags = description.get("games", {})
    except (OSError, ValueError, AttributeError, TypeError, RecursionError):
        return []  # collect() says what is wrong with round.json
    name, lines, rows, broken = branch_of(root, ref), [], {}, []
    for kind, path in TOKENS.items():
        data = on_branch(root, ref, path)
        found = ([], []) if data is None else table_rows(data)
        if found is None:
            lines.append(f"{ref}: {path} cannot be read as a table: not taken")
            found = ([], [])
        rows[kind] = [row for row in found[0] if kind != "players" or of_round(row.get("run"), {"games": tags})]
        broken += [f"{path}, {where}" for where in found[1]]
    if broken:
        lines.append(f"{ref}: rows that are not whole, and in no total: {', '.join(broken[:5])}")
    if not any(rows.values()) and not broken:
        return lines + ([f"{ref}: no token row of the round {round_id}"] if (name or machine_name(ref)) in planned else [])
    if not name:
        return lines + [f"{ref}: its token rows are not taken: it names no branch, and a machine is its branch (name the branch, or make one here)"]
    kept = f"{ROUNDS}/{round_id}/tokens/{token_file(name)}"
    target, text = root / kept, json.dumps({"branch": name, **rows, "unreadable": broken}, indent=1) + "\n"
    if target.exists():
        if bytes_of(target) == text.encode():
            return lines
        try:  # two branches can have one file name: a/b and a__b
            here = json.loads(target.read_text())
            other, same = here.pop("branch"), here == {**rows, "unreadable": broken}
        except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError):
            other, same = name, False
        if other == name:
            return lines + [f"{ref}: {kept} is here already with other rows: kept as it is, not overwritten"]
        return lines + [f"{ref}: {kept} is here already as the file of the branch {other!r}, with {'the same' if same else 'other'} rows: kept as it is, "
                        f"and the rows of {name!r} are not kept beside it"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    return lines + [f"{ref}: took {len(rows['players'])} players' and {len(rows['interviewers'])} interviewers' token rows into {kept}"]


def each_branch_once(root: Path, refs: list[str]) -> list[str]:
    """The REFs in their order, without one that names the same branch at the same commit as an earlier one."""
    found = {}
    for ref in refs:
        commit = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", "--end-of-options", f"{ref}^{{commit}}"],
                                capture_output=True, text=True).stdout.strip()
        found.setdefault((branch_of(root, ref), commit) if commit else ref, ref)  # what git cannot read is told apart by its words
    return list(found.values())


def from_branches(round_id: str, refs: list[str], root: Path = REPO, *, differs: list[str] | None = None) -> list[str]:
    """The records of every branch first, then the result files: these are judged by the newest record of all. Then each
    branch's token rows. No, before anything is copied, for a branch whose token file the file system cannot name.
    `differs` gets the line of each result file here that differs from a branch's."""
    longest = os.pathconf(root, "PC_NAME_MAX")
    for ref in refs:
        if (length := len(token_file(branch_of(root, ref)))) > longest:
            raise No(f"{ref}: the file for its token rows would have a name of {length} characters, and this file system allows {longest}: nothing is copied")
    refs = each_branch_once(root, refs)
    lines = [line for ref in refs for line in from_branch(round_id, ref, root)]
    lines += [line for ref in refs for line in results_from_branch(round_id, ref, root, differs=differs)]
    return lines + [line for ref in refs for line in tokens_from_branch(round_id, ref, root)]


def summary(manifest: dict) -> list[str]:
    counts = manifest["counts"]
    lines = [f"round {manifest['round']}: complete: {manifest['complete']}; comparable: {manifest['comparable']}",
             f"games: {counts['games_found']} of {counts['games_planned']} planned found, {counts['games_missing']} missing, {counts['games_failed']} failed or without their files"
             f"; {counts['answers']} interview answers, {counts['pictures']} pictures",
             f"jobs: {counts['jobs_planned']} planned, {counts['jobs_missing']} missing, {counts['jobs_failed']} failed"]
    if "tokens" in manifest:
        said = lambda part: part if part == UNKNOWN else f"{sum(part.values())} ({', '.join(f'{name} {n}' for name, n in part.items())})"  # noqa: E731
        tokens = manifest["tokens"]
        lines.append(f"tokens (weighted): players {said(tokens['players'])}; interviewers {said(tokens['interviewers'])}; caretakers {said(tokens['caretakers'])}")
    lines += [f"MISSING game: {name}" for name in manifest["missing"]["games"]] + [f"MISSING job: {name} has no record" for name in manifest["missing"]["jobs"]]
    lines += [f"FAILED game: {g['name']}: " + (f"without {', '.join(g['files']['missing'])}" if g["files"]["missing"] else f"its state is {g['state']}, not done")
              for g in manifest["games"] if g["name"] in manifest["failed"]["games"]]
    lines += [f"FAILED job: {job['id']}: {job['state']} with exit code {job['tries'][-1]['exit_code']} at try {job['tries'][-1]['try']}"
              + (f", without its result files: {', '.join(job['missing_results'])}" if job["missing_results"] else "")
              for job in manifest["jobs"] if job["id"] in manifest["failed"]["jobs"]]
    lines += [f"FAULT: {fault}" for fault in manifest["faults"]] + [f"GAP: {gap}" for gap in manifest["gaps"]]
    return lines


def keep_sheets_out(manifest: dict, root: Path = REPO) -> None:
    """A .gitignore in every folder of sheets the manifest lists one of, so that no commit takes them all."""
    for job in manifest["jobs"]:
        folder = f"{ROUNDS}/{manifest['round']}/jobs/{job['id']}/{SHEETS}"  # not the parent's name: a job can be called sheets
        if any(result["path"].startswith(f"{folder}/") for result in job["results"]) and not os.path.lexists(root / folder / ".gitignore"):
            (root / folder / ".gitignore").write_text(UNKEPT)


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
        differs = []
        if args.from_branch:
            print("\n".join(from_branches(args.round, args.from_branch, differs=differs)))
        manifest = collect(args.round, differs=differs)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    print("\n".join(summary(manifest)))
    proven = manifest["complete"] == "yes" and manifest["comparable"] == "yes"
    if args.check:
        return 0 if proven else 1
    keep_sheets_out(manifest)
    (REPO / ROUNDS / args.round / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"wrote {ROUNDS}/{args.round}/manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
