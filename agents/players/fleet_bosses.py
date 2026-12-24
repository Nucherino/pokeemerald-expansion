# Every boss in the fleet's games: first tries, tries, levels. Reads saved_runs on the machines' branches (git fetch them first).
#   python3 agents/players/fleet_bosses.py [average novice expert]
import csv,io,os,subprocess,collections,sys
refs={'origin/claude/playtest-fleet-1':'normal fire water','origin/claude/playtest-fleet-2':'grass electric ice','origin/claude/playtest-fleet-5':'rock ghost dragon','origin/claude/playtest-fleet-6':'dark steel fairy','HEAD':'flying psychic bug fighting poison ground'}
TAG=os.environ.get('TAG','sonnet3')  # the first fleet's games: TAG=sonnet
levels=sys.argv[1:] or ['average']
rows=[]
for ref,types in refs.items():
    for d in subprocess.run(['git','ls-tree','--name-only',ref,'agents/saved_runs/'],capture_output=True,text=True).stdout.split():
        n=d.split('/')[-1]; p=n.split('-')
        if p[-1]!=TAG or p[1] not in levels or p[0] not in types.split(): continue
        t=subprocess.run(['git','show',f'{ref}:{d}/battles.csv'],capture_output=True,text=True).stdout
        for r in csv.DictReader(io.StringIO(t)): r['run']=n; rows.append(r)
top=lambda s:max([int(x.rsplit(':',1)[1]) for x in s.split() if ':' in x and x.rsplit(':',1)[1].isdigit()] or [0])
seen=collections.OrderedDict()
for r in rows:
    if r['kind']!='trainer': continue
    k=r['opponent']
    for s in ('_TORCHIC','_MUDKIP','_TREECKO'): k=k.replace(s,'')
    seen.setdefault(k,{}).setdefault(r['run'],[]).append(r)
key=('MAY','WALLY','_1','_5','SIDNEY','PHOEBE','GLACIA','DRAKE','WALLACE','STEVEN','ARCHIE','MAXIE','TABITHA','MATT','SHELLY','COURTNEY')
gyms=('ROXANNE','BRAWLY','WATTSON','FLANNERY','NORMAN','WINONA','TATE','JUAN')
out=[]
for k,g in seen.items():
    if len(g)<4 or not (k.startswith(('MAY','WALLY','SIDNEY','PHOEBE','GLACIA','DRAKE','WALLACE','STEVEN','ARCHIE','MAXIE','TABITHA','MATT','SHELLY','COURTNEY')) or k.startswith(gyms)): continue
    f=[v[0] for v in g.values()]; won=sum(x['outcome']=='won' for x in f)
    me=sum(top(x['party']) for x in f)/len(f); foe=sum(top(x['foe']) for x in f)/len(f)
    b=sum(int(x['badges']) for x in f)/len(f)
    out.append((b,sum(int(x['start']) for x in f)/len(f),k,len(g),won,sum(len(v) for v in g.values()),me,foe))
print(f"{'boss':26}{'games':>6}{'1st try':>8}{'tries':>6}{'player':>8}{'boss lv':>8}{'gap':>6}")
for b,s,k,n,w,t,me,foe in sorted(out,key=lambda o:o[1]): print(f"{k:26}{n:6}{w:5} {w*100//n:2}%{t:5}{me:8.1f}{foe:8.1f}{me-foe:+6.1f}")
