import random, collections, json
random.seed(42)
# P1: 180 pipelines, 90 days
pipes=[]
for i in range(180):
    runs=90
    fail_rate=random.betavariate(1.2,18)  # mean ~6%
    fails=sum(random.random()<fail_rate for _ in range(runs))
    delays=sum(random.random()<fail_rate*0.7 for _ in range(runs))
    pipes.append((fails,delays))
total_runs=180*90; total_fails=sum(f for f,d in pipes); total_delays=sum(d for f,d in pipes)
breach=sum(1 for f,d in pipes if f/90>0.05)
# auto-retry recovers 62% transient (assume 70% transient)
recovered=int(total_fails*0.70*0.62)
residual_fails=total_fails-recovered
breach_after=sum(1 for f,d in pipes if (f*0.566)/90>0.05)
print("P1",total_runs,total_fails,round(total_fails/total_runs*100,2),total_delays,breach,round(breach/180*100,1),recovered,round(residual_fails/total_runs*100,2),breach_after,round(breach_after/180*100,1))
# P2: 240 tables onboarding checks
tables=[]
for i in range(240):
    issues=[]
    if random.random()<0.18: issues.append('schema drift')
    if random.random()<0.15: issues.append('null keys')
    if random.random()<0.11: issues.append('duplicates')
    if random.random()<0.09: issues.append('late arrival')
    tables.append(issues)
blocked=sum(1 for t in tables if t)
from collections import Counter
c=Counter(x for t in tables for x in t)
auto=sum(1 for t in tables if t and set(t)<={'duplicates','late arrival'})
print("P2",blocked,round(blocked/240*100,1),c,auto,round((blocked-auto)/240*100,1))
# P3: 150 releases
rels=[]
for i in range(150):
    issues=[]
    if random.random()<0.16: issues.append('config drift')
    if random.random()<0.12: issues.append('missing rollback')
    if random.random()<0.10: issues.append('untested schema change')
    if random.random()<0.08: issues.append('access change unreviewed')
    rels.append(issues)
flagged=sum(1 for r in rels if r); c3=Counter(x for r in rels for x in r)
fixed=sum(1 for r in rels if r and 'untested schema change' not in r)
print("P3",flagged,round(flagged/150*100,1),c3,fixed,round((flagged-fixed)/150*100,1))
