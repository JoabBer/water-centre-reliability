import numpy as np
from math import comb
H=8760; YEARS=100_000; RATE=.0059/H; REPAIR=297.4; SEED=42
q=REPAIR/(1/RATE+REPAIR)
rng=np.random.default_rng(SEED)
# Stationary initial states; independent alternating exponential up/down periods.
# Reuse four component histories for paired comparison.
events=[]; initial=[]
for i in range(4):
    down=rng.random()<q; initial.append(down); t=0
    while True:
        t+=rng.exponential(REPAIR if down else 1/RATE)
        if t>=H*YEARS: break
        down=not down; events.append((t,i,down))
events.sort(); states=initial.copy(); last=0.; downtime=np.zeros((3,YEARS)); energy=np.zeros(3)
def accumulate(a,b):
    counts=[2-sum(states[:2]),3-sum(states[:3]),4-sum(states)]
    # Capacity-only comparison: all available units can serve the load.
    # Four units are not a complete system-level 2N topology.
    served=[min(2,k) for k in counts]
    for j,k in enumerate(served):
        if k>=2: continue
        energy[j]+=(b-a)*10*(2-k)/2
        x=a
        while x<b:
            y=min(int(x/H),YEARS-1); z=min(b,(y+1)*H)
            downtime[j,y]+=z-x; x=z
for t,i,d in events:
    accumulate(last,t); states[i]=d; last=t
accumulate(last,H*YEARS)
for j,n in enumerate([2,3,4]):
    d=downtime[j]; p=sum(comb(n,k)*(1-q)**k*q**(n-k) for k in range(2))
    print(n, 'outage years',np.count_nonzero(d),'hours/year',d.mean(),'availability',100*(1-d.mean()/H),'EENS',energy[j]/YEARS,'analytic hours',p*H)
