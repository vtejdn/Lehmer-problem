"""Receiver's independent relaxed finite displacement check; Python 3.12 standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, prod

CAP={23:1626863758,7:5593318}
LIMIT=isqrt(max(CAP.values())+49)+5

def make_primes(N):
    a=bytearray(b'\1')*(N+1);a[0:2]=b'\0\0'
    for d in range(2,isqrt(N)+1):
        if a[d]:a[d*d::d]=b'\0'*((N-d*d)//d+1)
    return tuple(i for i in range(2,N+1) if a[i])

PRIMES=make_primes(LIMIT)

def factor(n):
    r=[]
    for p in PRIMES:
        if p*p>n:break
        if n%p==0:
            k=0
            while n%p==0:n//=p;k+=1
            r.append((p,k))
    if n>1:r.append((n,1))
    return r


def prime(n):
    if n<2:return False
    return all(n%p for p in PRIMES if p*p<=n) if n<LIMIT else test_large(n)


def test_large(n):
    for p in PRIMES:
        if p*p>n:return True
        if n%p==0:return False
    assert n<=LIMIT**2
    return True


def all_divisor_phi(n):
    rows=[(1,1)]
    for p,a in factor(n):
        rows=[(d*p**i,h*((p-1)*p**(i-1) if i else 1)) for d,h in rows for i in range(a+1)]
    return rows


@cache
def signed_order(p,m,phi):
    assert gcd(p,m)==1
    n=phi
    for l,_ in factor(phi):
        while n%l==0 and pow(p,n//l,m)==1:n//=l
    assert pow(p,n,m)==1
    if n%2==0 and pow(p,n//2,m)==m-1:return n//2,1
    return n,0


def subset(period,p,D,parity,forbid=()):
    sizes=Counter()
    for m,phi in all_divisor_phi(period):
        if m<=2 or m in forbid:continue
        f,b=signed_order(p,m,phi)
        if f<=D:
            assert phi%(2*f)==0
            sizes[f,b]+=phi//(2*f)
    g=gcd(*[x for x,b in sizes]);
    if not g or D%g:return False
    D//=g; a,b=1,0
    keep=(1<<(D+1))-1
    for (x,sgn),n in sorted(sizes.items(),reverse=True):
        x//=g;n=min(n,D//x);k=1
        while n:
            m=min(n,k);s=m*x
            if m*sgn%2:a,b=(a|(b<<s))&keep,(b|(a<<s))&keep
            else:a,b=(a|a<<s)&keep,(b|b<<s)&keep
            if ((b if parity else a)>>D)&1:return True
            n-=m;k*=2
    return False


def ceil(x):return -(-x.numerator//x.denominator)

def floor(x):return x.numerator//x.denominator

@cache
def log0(y):
    assert 1<=y<=2
    a=(y-1)/(y+1); p=a; r=F(0)
    for i in range(22):
        r+=2*p/(2*i+1);p*=a*a
    return r,r+2*p/(45*(1-a*a))

@cache
def logs(y):
    q=0;y=F(y)
    while y>=2:y/=2;q+=1
    a,b=log0(y);c,d=log0(F(2))
    return a+q*c,b+q*d


def vrange(q,d):
    # Upper bound from C0901 v327, see receiver proof: e<10^-10, v*e/(b/q-e)<1.
    b=q+1;c=2*q+1
    x,y=logs(F(b,q)); ub=logs(b)[1]
    U=d*(logs(d+b)[1]+F(1,2)+2*(y+F(1,10**10)))
    # Ceil sqrt after scaling by 10**12; the bounds preceding this operation remain rational.
    scale=10**12
    w=(isqrt(floor(U*ub*scale*scale))+1)*F(1,scale)+4*ub+2*logs(4)[1]+logs(c)[1]+1
    low=d*logs(b)[0]-w
    return (ceil(low/y) if low>0 else 0),floor((d*ub+w)/x)


def run(q):
    bound=CAP[q];c=2*q+1;step=5448240 if q==23 else 32760
    powers=set()
    for p in PRIMES:
        n=p**3
        if n>bound:break
        if p<=c:continue
        while n<=bound:
            powers.add(n);n*=p*p
    spacing=720 if q==23 else 360
    first_fails=Counter();left=[];total=0
    for j in range(1,(bound+c)//step+1):
        d=step*j;lo,hi=vrange(q,d)
        lo=max(c+1,d+2-c,lo-c);hi=min(bound,hi-c)
        for n in range(lo+(-1-lo)%spacing,hi+1,spacing):
            if q==23 and n%7 not in (3,5,6):continue
            if n not in powers and not prime(n):continue
            total+=1
            for p in ((2,23,47,3) if q==23 else (2,7,3,5)):
                period=n+c+(-1 if p==q else 1 if (q+1)%p==0 else 0)
                bit=int(p!=2 and pow(-n,(p-1)//2,p)==p-1)
                if not subset(period,p,d//2,bit):
                    first_fails[p]+=1;break
            else:left.append((j,n))
    print(q,total,dict(first_fails),left,flush=True)
    return left

if __name__=='__main__':
    assert not run(23)
    assert run(7)==[(7,3569759)]
    assert signed_order(2,4327,4326)[0]==2163 and 114660%2163==21
    assert [(t,f) for t,h in all_divisor_phi(825) if t>2 and t not in (3,5) for f in [signed_order(2,t,h)[0]] if f%5]==[(15,4)]
    assert not subset(825*4327,2,114660,0,(3,5))
