from datetime import date,timedelta
from random import Random
import csv
r=Random(42)
a=[]; w=[]
for i in range(1,21):
 p=f'S{i:02}'; base=[r.randint(45,95),r.randint(20,60),r.randint(15,80),r.randint(10,50)]
 for j in range(52):
  m=date(2026,1,5)+timedelta(weeks=j);w.append([p,m,1]); factor=1+j/150 if i%2 else 1
  for k,c in enumerate(['food','transport','school supplies','other']):
   for day in range([5,5,1,2][k]):
    flag=int(k==2 and r.random()<.1); v=round(base[k]*factor*r.uniform(.7,1.3))+flag*350
    a.append([len(a)+1,p,m+timedelta(days=day),c,v,flag])
assert len(set(x[0] for x in a))==len(a) and all(x[4]>0 for x in a)
assert {(x[1],x[2]-timedelta(days=x[2].weekday())) for x in a}=={tuple(x[:2]) for x in w}
for name,h,rows in [('expenses','entry_id profile_id date category amount_php one_time',a),('weeks','profile_id week_start complete',w)]:
 with open(name+'.csv','w',newline='') as f:
  b=csv.writer(f);b.writerow(h.split());b.writerows(rows)
