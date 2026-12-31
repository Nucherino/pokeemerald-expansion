"""The players' boss fights as they stand: who won, with which Pokémon at which levels, and what a loss cost in training.
    python3 agents/players/bosses.py TAG          (the round's tag must be given, such as r4e,r4f,r4s; --no-fetch to read only what is here)
Reads the runs named *-TAG from the saved games of this checkout and of every machine's branch (origin/claude/TAG-*,
fetched first), so it works while a fleet plays. Writes agents/results/bosses_TAG.csv (every try) and bosses_TAG.md,
which also has the scores out of 10 from the players' reviews, and teams_TAG.md: the species the players' teams were
made of, for the teams that look at what the player has in front of them all game (sprites, animation, balance)."""
import collections, csv, io, json, os, re, statistics as st, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOSS = re.compile(r"(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE_AND_LIZA|JUAN|SIDNEY|PHOEBE|GLACIA|DRAKE|WALLACE|"
                  r"MAY|BRENDAN|WALLY|ARCHIE|MAXIE|TABITHA|SHELLY|MATT|COURTNEY)(_|$)")
git = lambda *a: subprocess.run(("git", "-C", str(ROOT)) + a, capture_output=True, text=True).stdout
levels = lambda team: [int(m.rpartition(":")[2]) for m in (team or "").split() if m.rpartition(":")[2].isdigit()]
mean = lambda values: f"{st.mean(values):.1f}" if values else "-"
median = lambda values: f"{st.median(values):.0f}" if values else "-"
# The words of agents/mcp/play/notes.py's REPORT_TEAMS, copied so that this script does not load the game's tools for them.
# interview.py has its own copy of these lines; agents/orchestrator/tests/test_bug_lines.py holds the three alike.
REPORT_TEAMS = ("balance", "story", "text", "maps", "sprites", "ui", "bugs")
TEAM_ANSWER = re.compile(rf"\[(?:{'|'.join(REPORT_TEAMS)})\] ")


def players_review(line: str) -> str:
    """The text of a bugs.md line that is the player's own review, or "": another report, or an answer to a team's question,
    which is filed as a review that begins with the team's word."""
    said = line.partition("] (review) ")[2]
    return "" if TEAM_ANSWER.match(said) else said


def boss_name(opponent: str) -> str:
    """ROXANNE_1 is the Gym fight, ROXANNE_5 a rematch; a rival's name carries the place and loses the starter."""
    name = re.sub(r"_(TREECKO|TORCHIC|MUDKIP)$", "", opponent)
    if re.search(r"_[2-9]$", name):
        return re.sub(r"_[2-9]$", "", name) + " rematch"
    return re.sub(r"_1$", "", name)


def runs(tag: str) -> dict:
    """{run: (battle rows, journal, status)} from every place the run is saved; the longest record wins."""
    tags = tag.split(",")  # a round with several start lines (r4e,r4f,r4s) is read as one
    refs = ["HEAD"] + [r for t in tags for r in git("for-each-ref", "--format=%(refname:short)", f"refs/remotes/origin/claude/{t}-*").split()]
    found = {}
    for ref in refs:
        for folder in git("ls-tree", "--name-only", ref, "agents/saved_runs/").split():
            name = folder.rsplit("/", 1)[-1]
            if not name.endswith(tuple(f"-{t}" for t in tags)):
                continue
            rows = list(csv.DictReader(io.StringIO(git("show", f"{ref}:{folder}/battles.csv"))))
            if name not in found or len(rows) > len(found[name][0]):
                try:
                    status = json.loads(git("show", f"{ref}:{folder}/status.json") or "{}")
                except ValueError:
                    status = {}
                found[name] = (rows, git("show", f"{ref}:{folder}/journal.md"), status, git("show", f"{ref}:{folder}/bugs.md"))
    return found


def scores(found: dict) -> list[str]:
    """The players' scores out of 10 from their reviews, one after each Badge and one at the end; 7 is not allowed."""
    by_badge, by_type, low = collections.defaultdict(list), collections.defaultdict(list), []
    for name, (_, _, _, filed) in sorted(found.items()):
        for line in filed.splitlines():
            m = re.match(r"- \[[^,]+, (\d+) badges, .*?\] \(review\) \D{0,20}?(\d+)\s*/\s*10\b(.*)", line)
            if m and players_review(line):
                by_badge[int(m[1])].append(int(m[2]))
                by_type[name.split("-")[0]].append(int(m[2]))
                if int(m[2]) <= 5:
                    low.append(f"- {name}, {m[1]} badges, {m[2]}/10:{m[3][:400]}")
    if not by_badge:
        return ["## The players' scores", "", "No review with a score out of 10 yet.", ""]
    everything = [v for vs in by_badge.values() for v in vs]
    lines = ["## The players' scores", "", f"{len(everything)} reviews with a score out of 10 (7 is not allowed), mean {st.mean(everything):.1f}.", "",
             "| after Badge | reviews | mean | lowest | highest |", "|---|---|---|---|---|"]
    lines += [f"| {b} | {len(v)} | {st.mean(v):.1f} | {min(v)} | {max(v)} |" for b, v in sorted(by_badge.items())]
    lines += ["", "| type | reviews | mean | lowest |", "|---|---|---|---|"]
    lines += [f"| {t} | {len(v)} | {st.mean(v):.1f} | {min(v)} |" for t, v in sorted(by_type.items(), key=lambda kv: st.mean(kv[1]))]
    return lines + ["", "### Scores of 5 or less", ""] + (low or ["None."]) + [""]


def tries(name: str, rows: list[dict], journal: str, status: dict) -> list[dict]:
    """Every try at a boss: both teams, the result, and the training since the boss before or since the last try."""
    kind, _, starter = name.split("-")[:3]
    out, count, lost, last_top, since, wild, fought = [], {}, {}, {}, 0, 0, 0
    for r in rows:
        if r["kind"] == "wild":
            wild += 1
        elif r["kind"] == "trainer" and BOSS.match(r["opponent"] or ""):
            who = boss_name(r["opponent"])
            count[who] = count.get(who, 0) + 1
            mine, theirs = levels(r["party"]), levels(r["foe"])
            result = r["outcome"]
            if result == "won" and lost.get(who, 0) >= 5:
                result = "won with help"  # after five losses the game sets the boss's Pokémon to 1 HP
            if who == "WALLACE" and result not in ("won", "lost", "drew", "won with help"):
                # The game goes from the Champion's last Pokémon to the credits, so the battle that won has no result.
                result = "won" if "EverGrandeCity_HallOfFame]" in journal or status.get("state") == "done" else "unfinished"
            lost[who] = lost.get(who, 0) + (result in ("lost", "drew"))  # a draw whites you out too
            top = max(mine, default=0)
            out.append({"run": name, "type": kind.upper(), "starter": starter, "boss": who, "try": count[who], "result": result, "travel": status.get("travel", ""),
                        "party": r["party"], "boss_team": r["foe"], "top": top, "average": round(sum(mine) / max(1, len(mine)), 1),
                        "boss_ace": max(theirs, default=0), "above_ace": top - max(theirs, default=0),
                        "levels_since_last_try": top - last_top[who] if who in last_top else "",
                        "wild_before": wild, "trainers_before": fought, "minutes_before": (int(r["start"]) - since) // 60,
                        "at": int(r["start"])})
            last_top[who] = top
            since, wild, fought = int(r["end"]), 0, 0
        else:
            fought += r["kind"] == "trainer"
    # A run that ended in the Hall of Fame beat the Champion, though its record may stop before that fight.
    reached = re.findall(r"\(auto\) Reached WALLACE, try \d+\. Party: (.+?)\. Theirs: (.+?)\.$", journal, re.M)
    if reached and "EverGrandeCity_HallOfFame]" in journal and not any(t["boss"] == "WALLACE" and t["result"] == "won" for t in out):
        mine, theirs = levels(reached[-1][0]), levels(reached[-1][1])
        top = max(mine, default=0)
        out.append({"run": name, "type": kind.upper(), "starter": starter, "boss": "WALLACE", "try": count.get("WALLACE", 0) + 1, "travel": status.get("travel", ""),
                    "result": "won", "party": reached[-1][0], "boss_team": reached[-1][1], "top": top,
                    "average": round(sum(mine) / max(1, len(mine)), 1), "boss_ace": max(theirs, default=0),
                    "above_ace": top - max(theirs, default=0), "levels_since_last_try": top - last_top["WALLACE"] if "WALLACE" in last_top else "",
                    "wild_before": wild, "trainers_before": fought, "minutes_before": 0, "at": since})
    return out


def teams(found: dict) -> list[str]:
    """Per type, each species with the trainer battles it stood in the party for and the final teams it was in."""
    stood, final = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for name, (rows, *_) in found.items():
        kind = name.split("-")[0]
        for row in rows:
            if row["kind"] != "wild":
                stood[kind].update(m.rpartition(":")[0] for m in row["party"].split())
        if rows:
            final[kind].update({m.rpartition(":")[0] for m in (rows[-1].get("party_after") or rows[-1]["party"]).split()})
    lines = ["# The players' teams", "", "Per type: each species with the number of trainer battles it stood in the party for (all the type's games"
             " together) and how many final teams it was in. Made by `agents/players/bosses.py` from the runs' `battles.csv`.", ""]
    for kind in sorted(stood):
        lines += [f"## {kind}", "", "| species | trainer battles | final teams |", "|---|---|---|"]
        lines += [f"| {species} | {n} | {final[kind][species]} |" for species, n in stood[kind].most_common(16)] + [""]
    return lines


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    tag = args[0]
    if "--no-fetch" not in sys.argv:
        for t in tag.split(","):
            subprocess.run(("git", "-C", str(ROOT), "fetch", "-q", "--depth", "1", "origin",
                            f"+refs/heads/claude/{t}-*:refs/remotes/origin/claude/{t}-*"), capture_output=True)
    found = runs(tag)
    tag = os.path.commonprefix(tag.split(","))  # the files' name: r4 for r4e,r4f,r4s
    every = [t for name in sorted(found) for t in tries(name, *found[name][:3])]
    if not every:
        sys.exit(f"no boss fight yet in the runs tagged {tag} ({len(found)} runs found)")
    results = ROOT / "agents" / "results"
    with open(results / f"bosses_{tag}.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[k for k in every[0] if k != "at"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(every)

    by_boss = collections.OrderedDict()
    for boss in sorted({t["boss"] for t in every}, key=lambda b: (st.mean(t["boss_ace"] for t in every if t["boss"] == b), b)):  # (by name where aces are level: the same order every time)
        by_run = collections.OrderedDict()
        for t in every:
            if t["boss"] == boss:
                by_run.setdefault(t["run"], []).append(t)
        by_boss[boss] = by_run
    badges = collections.Counter(run[2].get("badges", 0) for run in found.values())
    lines = [f"# Boss fights of the runs tagged `{tag}`", "",
             f"{len(found)} runs, {len(every)} tries at a boss. Badges so far: "
             + ", ".join(f"{n} runs with {b}" for b, n in sorted(badges.items())) + ". Made by `agents/players/bosses.py`; every try, "
             f"with both teams, is in `bosses_{tag}.csv`.", "",
             "**Won first try**: runs that beat the boss at the first meeting. **Fights won**: of all tries. **Top, average**: the "
             "player's highest and mean level at the first try; **ace**: the boss's highest. **After a first loss**, the median of "
             "what came before the win: tries in all, wild battles, other trainers, levels the top Pokémon gained, minutes of play. "
             "A win \"with help\" (the game weakens a boss after five losses) counts as a loss.", "",
             "| Boss | runs | won first try | fights won | top | average | ace | tries | wild | trainers | levels | minutes | lost first try (type-starter) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    table = [f"{'boss':26}{'runs':>5}{'1st try':>9}{'fights':>9}{'top':>6}{'avg':>6}{'ace':>5} | after a loss: tries wild trainers levels minutes"]
    for boss, by_run in by_boss.items():
        firsts = [ts[0] for ts in by_run.values()]
        all_tries = [t for ts in by_run.values() for t in ts if t["result"] != "unfinished"]
        won_first = sum(t["result"] == "won" for t in firsts)
        won = sum(t["result"] == "won" for t in all_tries)
        cost = []
        for ts in by_run.values():
            win = next((i for i, t in enumerate(ts) if t["result"] == "won"), None)
            if ts[0]["result"] in ("lost", "drew") and win:
                cost.append((win + 1, sum(t["wild_before"] for t in ts[1:win + 1]), sum(t["trainers_before"] for t in ts[1:win + 1]),
                             ts[win]["top"] - ts[0]["top"], sum(t["minutes_before"] for t in ts[1:win + 1])))
        med = [median([c[k] for c in cost]) for k in range(5)]
        share = lambda n, d: f"{n}/{d} ({100 * n // d}%)" if d else "-"
        losers = " ".join(f"{t['type'].lower()}-{t['starter']}" for t in firsts if t["result"] != "won")
        lines.append(f"| {boss} | {len(by_run)} | {share(won_first, len(firsts))} | {share(won, len(all_tries))} | {mean([t['top'] for t in firsts])} | "
                     f"{mean([t['average'] for t in firsts])} | {mean([t['boss_ace'] for t in firsts])} | " + " | ".join(med) + f" | {losers} |")
        table.append(f"{boss:26}{len(by_run):5}{share(won_first, len(firsts)):>14}{share(won, len(all_tries)):>14}{mean([t['top'] for t in firsts]):>6}"
                     f"{mean([t['average'] for t in firsts]):>6}{mean([t['boss_ace'] for t in firsts]):>5} | " + " ".join(f"{m:>5}" for m in med))
    kinds = sorted({t["travel"] for t in every if t["travel"]})
    if len(kinds) > 1:  # a fleet started with TRAVEL=mixed: the difficulty figure is the mean of the two kinds of player
        lines += ["", "## By kind of player", "",
                  "An explorer's `go` walks while there are trainers to beat on the way; a flyer's flies first on far trips (`TRAVEL=mixed`, "
                  "`playthrough.travel`). Won first try and the top level at that try, for each kind, and the mean of the kinds' rates.", "",
                  "| Boss | " + " | ".join(f"{k}s | top" for k in kinds) + " | mean |", "|---|" + "---|---|" * len(kinds) + "---|"]
        for boss, by_run in by_boss.items():
            cells, rates = [], []
            for k in kinds:
                firsts = [ts[0] for ts in by_run.values() if ts[0]["travel"] == k]
                won = sum(t["result"] == "won" for t in firsts)
                cells += [f"{won}/{len(firsts)} ({100 * won // len(firsts)}%)" if firsts else "-", mean([t["top"] for t in firsts]) if firsts else "-"]
                rates += [100 * won / len(firsts)] if firsts else []
            lines.append(f"| {boss} | " + " | ".join(cells) + f" | {round(sum(rates) / len(rates))}% |")
    lines += [""] + scores(found)
    lines += ["## Every loss", "", "The team that lost and the team it lost to, and what came before the next try.", ""]
    for boss, by_run in by_boss.items():
        lost = [(ts, i) for ts in by_run.values() for i, t in enumerate(ts) if t["result"] != "won" and t["result"] != "unfinished"]
        if not lost:
            continue
        lines += [f"### {boss}", ""]
        for ts, i in lost:
            t, after = ts[i], ts[i + 1] if i + 1 < len(ts) else None
            then = (f"next try after {after['wild_before']} wild, {after['trainers_before']} trainers, {after['minutes_before']} min, "
                    f"{after['levels_since_last_try']:+d} levels: {after['result']}") if after else "no next try yet"
            lines.append(f"- {t['type'].lower()}-{t['starter']}, try {t['try']} ({t['result']}): {t['party']} against {t['boss_team']}; {then}")
        lines.append("")
    (results / f"bosses_{tag}.md").write_text("\n".join(lines) + "\n")
    (results / f"teams_{tag}.md").write_text("\n".join(teams(found)) + "\n")
    print(f"{len(found)} runs; Badges: " + ", ".join(f"{n}x{b}" for b, n in sorted(badges.items())))
    print("\n".join(table))


if __name__ == "__main__":
    main()
