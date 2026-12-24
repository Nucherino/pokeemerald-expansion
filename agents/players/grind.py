"""What a loss costs in the fleet's games: party level on arrival, tries, and the fights and levels between the first loss and the win.
    [TAG=sonnet3,sonnet2] python3 agents/players/grind.py [average novice expert]      (git fetch the machines' branches first)"""
import collections, csv, io, os, re, statistics as st, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
REFS = [f"origin/claude/playtest-fleet-{i}" for i in (1, 2, 5, 6)] + ["HEAD"]
OWN = {"origin/claude/playtest-fleet-1": "normal fire water", "origin/claude/playtest-fleet-2": "grass electric ice",
       "origin/claude/playtest-fleet-5": "rock ghost dragon", "origin/claude/playtest-fleet-6": "dark steel fairy",
       "HEAD": "flying psychic bug fighting poison ground"}
tags, skill = os.environ.get("TAG", "sonnet3").split(","), sys.argv[1:] or ["average"]
BOSS = re.compile(r"(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE_AND_LIZA|JUAN)_1$|SIDNEY$|PHOEBE$|GLACIA$|DRAKE$|WALLACE$|MAY_|WALLY_")
git = lambda *a: subprocess.run(("git",) + a, capture_output=True, text=True).stdout
def levels(s): return sorted((int(x) for x in re.findall(r":(\d+)", s)), reverse=True)
data = collections.OrderedDict()
for ref in REFS:
    for d in git("ls-tree", "--name-only", ref, "agents/saved_runs/").split():
        n = d.split("/")[-1]; p = n.split("-")
        if p[-1] not in tags or p[1] not in skill or p[0] not in OWN[ref].split(): continue
        rows = list(csv.DictReader(io.StringIO(git("show", f"{ref}:{d}/battles.csv"))))
        tries = collections.OrderedDict()
        for i, r in enumerate(rows):
            if r["kind"] == "trainer" and BOSS.match(r["opponent"]):
                tries.setdefault(re.sub("_(TORCHIC|MUDKIP|TREECKO)$", "", r["opponent"]), []).append(i)
        for b, at in tries.items():
            won = next((i for i in at if rows[i]["outcome"] == "won"), None)
            first = rows[at[0]]; lv = levels(first["party"]); foe = levels(first["foe"])
            out = data.setdefault(b, [])
            hall = any(rows[at[-1]]["outcome"] == "?" for _ in [0]) and b == "WALLACE"
            lost = first["outcome"] == "lost"
            cost = None
            if lost and won is not None:
                between = [r for r in rows[at[0] + 1:won] if not (r["kind"] == "trainer" and r["opponent"].startswith(b))]
                cost = (len(between), levels(rows[won]["party"])[0] - lv[0] if lv else 0, round((int(rows[won]["start"]) - int(first["end"])) / 60),
                        sum(i <= won for i in at))
            out.append((p[0], lv[0] if lv else 0, sum(lv) / max(1, len(lv)), foe[0] if foe else 0, lost, cost, hall))
print(f"{'boss':20}{'games':>6}{'lost 1st':>9}{'top':>6}{'avg':>6}{'ace':>6} | after a loss (median): tries, fights between, levels, minutes; types that lost")
for b, o in sorted(data.items(), key=lambda x: st.mean(v[3] for v in x[1])):
    if len(o) < 4: continue
    c = [v[5] for v in o if v[5]]
    m = [f"{st.median(v[k] for v in c):.0f}" for k in (3, 0, 1, 2)] if c else ["-"] * 4
    print(f"{b:20}{len(o):6}{sum(v[4] for v in o):9}{st.mean(v[1] for v in o):6.1f}{st.mean(v[2] for v in o):6.1f}{st.mean(v[3] for v in o):6.1f} |", *[f"{x:>4}" for x in m], " ",
          " ".join(f"{t}{n if n > 1 else ''}" for t, n in collections.Counter(v[0] for v in o if v[4]).items()))
