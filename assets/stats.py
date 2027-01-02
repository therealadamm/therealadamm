"""Counts what is in Adam's public repos and writes stats.json.
Usage: python3 stats.py <folder of cloned repos> <out.json>   (needs full git history)"""
import collections, datetime as dt, glob, json, os, subprocess, sys
SRC, OUT = sys.argv[1], sys.argv[2]
SKIP = {'therealadamm', 'SECD2523-03'}          # this profile itself, and a fork
NOT_MINE = {'therealadamm.github.io'}           # started from a template, so not in the language count
LANG = {'js':'JavaScript','mjs':'JavaScript','html':'HTML','kt':'Kotlin','py':'Python','css':'CSS','java':'Java','php':'PHP'}
NAMES = {'LRT-Kelana-Jaya-Alert':'TrenOk','Finance-Hub':'FinanceHub','guitar':'Petik','Pocket-Reader':'Pocket Reader'}
env = {**os.environ, 'TZ':'Asia/Kuala_Lumpur'}
git = lambda d,*a: subprocess.run(['git','-C',d,*a],capture_output=True,text=True,env=env).stdout.splitlines()
days, lang, bots, evening, latest, repos = collections.Counter(), collections.Counter(), 0, 0, [], 0
for d in sorted(glob.glob(SRC+'/*/')):
    name = os.path.basename(d[:-1])
    if name in SKIP: continue
    repos += 1
    for line in git(d,'log','--format=%an|%ad|%s','--date=format-local:%Y-%m-%d %H:%M'):
        who, when, msg = line.split('|',2)
        if 'bot' in who.lower(): bots += 1; continue
        days[when[:10]] += 1
        h = int(when[11:13]); evening += h >= 18 or h < 4
        latest.append([when, NAMES.get(name,name), msg.replace(' [skip ci]','')])
    if name in NOT_MINE: continue
    for f in git(d,'ls-files'):
        e = f.rsplit('.',1)[-1]
        if e in LANG and 'vendor' not in f and '.min.' not in f:
            lang[LANG[e]] += sum(1 for _ in open(d+f,errors='ignore'))
best = run = 0; prev = None
for d in sorted(days):
    t = dt.date.fromisoformat(d); run = run+1 if prev and (t-prev).days == 1 else 1
    best, prev = max(best,run), t
total = sum(days.values())
busiest = max(days, key=days.get)
json.dump(dict(updated=max(days), repos=repos, commits=total, bots=bots, active=len(days), streak=best,
  evening=round(100*evening/total), busiest=[busiest,days[busiest]], days=dict(sorted(days.items())),
  languages=lang.most_common(), latest=sorted(latest,reverse=True)[:8]), open(OUT,'w'), indent=1, ensure_ascii=False)
