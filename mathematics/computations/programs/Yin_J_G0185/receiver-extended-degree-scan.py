"""Independent two-character scan, derived from receiver-height23-cutoff.py.

Run with -B and argument 7 or 23 to print the exact counts and surviving pairs.
No external inputs or submitted programs are used.
"""
from collections import Counter
from functools import cache
import importlib.util
import json
from math import gcd, isqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('receiver_cutoff', ROOT/'receiver-height23-cutoff.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
CAPS = {23:10**10, 7:10**8}
base.LIMIT = isqrt(max(CAPS.values()) + 49) + 1
base.PRIMES = base.make_primes(base.LIMIT)

@cache
def counts(period,p,prohibited,required):
    multiply=Counter(); mandatory_degree=mandatory_bits=0
    assert gcd(period,p)==1
    assert not (set(prohibited)&set(required))
    assert all(period%m==0 for m in required)
    for t,h in base.all_divisor_phi(period):
        if t<=2 or t in prohibited:continue
        f,swap=base.signed_order(p,t,h)
        assert h%(2*f)==0
        amount=h//(2*f)
        neg=int(p!=2 and t%2==0 and pow(p,f,2*t)!=((1-2*swap)%(2*t)))
        tag=swap+2*neg
        if t in required:
            mandatory_degree+=amount*f
            mandatory_bits^=tag if amount%2 else 0
        else:
            multiply[f,tag]+=amount
    return tuple(sorted(multiply.items(),reverse=True)),mandatory_degree,mandatory_bits


def reach(D,target,sizes):
    if D<=0:return D==0 and target==0
    sizes=[(f,tag,num) for (f,tag),num in sizes if f<=D]
    scale=gcd(*(f for f,tag,num in sizes))
    if not scale or D%scale:return False
    # Test the achievable range before allocating dense bitsets.
    if sum(f*n for f,tag,n in sizes)<D:return False
    D//=scale
    masks=4 if target>=2 or any(tag>=2 for f,tag,n in sizes) else 2
    states=[1]+[0]*(masks-1)
    bound=(1<<(D+1))-1
    for f,tag,n in sizes:
        f//=scale
        remain=min(n,D//f);piece=1
        while remain:
            k=min(piece,remain);remain-=k;piece*=2
            flip=tag if k&1 else 0
            states=[x | ((states[r^flip]<<(k*f))&bound) for r,x in enumerate(states)]
            if (states[target]>>D)&1:return True
    return False


def test(Q,n,D,p):
    v=n+2*Q+1
    period=v+(-1 if p==Q else 1 if (Q+1)%p==0 else 0)
    if Q==7:
        exclude=(3,4,5,6,7,9,10,14,27)
        require=()
    else:
        assert n%5==4
        exclude=(3,4,5,6,7,8,9,10,12,14,15,22,30)
        if p==2:exclude+=(11,19)
        require=(27,) if p==23 and n%27==8 else ()
    target=int(p!=2 and pow(-n,(p-1)//2,p)==p-1)
    sizes,degree,bits=counts(period,p,exclude,require)
    return reach(D-degree,target^bits,sizes)


def scan(q):
    high=CAPS[q]; c=2*q+1
    step=5448240 if q==23 else 32760
    spacing=720 if q==23 else 360
    hi_powers=set()
    for l in base.PRIMES:
        n=l*l*l
        if n>high:break
        if l<=c:continue
        while n<=high:
            hi_powers.add(n);n*=l*l
    t=Counter(); live=[]
    for j in range(1,(high+c)//step+1):
        d=step*j; lo,hi=base.vrange(q,d)
        lo=max(c+1,d+2-c,lo-c);hi=min(high,hi-c)
        if lo>hi:continue
        for n in range(lo+(-1-lo)%spacing,hi+1,spacing):
            if q==23 and n%7 not in (3,5,6):continue
            if n not in hi_powers and not base.prime(n):continue
            for p in ((2,23,47,3) if q==23 else (2,7,3,5)):
                if not test(q,n,d//2,p):
                    t[str(p)]+=1;break
            else:
                t['survive']+=1;live.append([j,n])
        if j%10==0:print(q,j,dict(t),flush=True)
    ans=dict(q=q,bound=high,step=step,counts=dict(t),survivors=sorted(live,key=lambda p:p[1]))
    print(json.dumps(ans,separators=(',',':')),flush=True)
    return ans


if __name__=='__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('7', '23'):
        raise SystemExit('Usage: python -B receiver-extended-degree-scan.py {7|23}')
    scan(int(sys.argv[1]))
