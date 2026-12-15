"""The hourly status: the balance sim's table so far and the agent playthroughs. python3 playtest/hourly.py"""
import collections, csv, json, pathlib, time

R = pathlib.Path(__file__).parent / "results"
rows = list(csv.DictReader(open(R / "sim.csv")))
sample = [r for r in rows if r["phase"] == "sample" and r["outcome"] in ("won", "lost", "drew")]
age = time.time() - (R / "overnight.log").stat().st_ctime
print(f"sim: {len(rows)} battles; {len({(r['boss'], r['type']) for r in sample})}/522 boss-type cells begun")
rate = lambda x: f"{100 * sum(r['outcome'] == 'won' for r in x) // len(x):3}" if x else "  -"
print(f"{'boss':26}types  weak  avg strong | even carry | lowest types (average skill, even)")
by = collections.defaultdict(list)
for r in sample:
    by[r["boss"]].append(r)
for boss, x in by.items():
    cells = collections.defaultdict(list)
    for r in x:
        if r["skill"] == "average" and r["shape"] == "even":
            cells[r["type"]].append(r)
    low = sorted((int(rate(v)), t) for t, v in cells.items() if len(v) >= 40)[:3]
    print(f"{boss:26}{len({r['type'] for r in x}):5} " + " ".join(f"{rate([r for r in x if r['skill'] == s]):>5}" for s in ("weak", "average", "strong"))
          + " | " + " ".join(f"{rate([r for r in x if r['shape'] == s]):>5}" for s in ("even", "carry")) + " | " + ", ".join(f"{t} {p}" for p, t in low))
print("\nplaythroughs:")
for f in sorted((R.parent / "runs").glob("*-average-[012]/status.json")):
    s = json.loads(f.read_text())
    if "trial" in f.parent.name or "stuck" in f.parent.name:
        continue
    print(f"  {f.parent.name:20}{s['state']:8}{s['badges']} badges  {s['playtime'] // 3600}:{s['playtime'] % 3600 // 60:02} played  {s['battles']} battles  "
          f"{sum(s['losses'].values())} losses  {s.get('why', '')}")
