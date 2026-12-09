"""Independent arithmetic for the height-23 eleventh and opposite return tests."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import runpy

shared=runpy.run_path(str(Path(__file__).with_name('receiver-height23-finite.py')))
for name in ('M','A','prime','norm','centered','reduced','mul','power','ev','lucas','associates','factors_of'):
    globals()[name]=shared[name]
J=(1,3,-3,-4,1,1); one=(1,0,0,0,0); t=(0,1,0,0,0)
U=[(-1,0,0,0,0)]+[reduced(lucas(i),J) for i in (2,3,4,5)]

def dot(x,y):return sum(a*b for a,b in zip(x,y))

def lll(mat):
    def orth():
        scal=[];mu=[];r=[]
        for a in mat:
            m=[F(dot(a,b),c) for b,c in zip(r,scal)]
            q=[v-sum(i*b[k] for i,b in zip(m,r)) for k,v in enumerate(a)]
            r.append(q);scal.append(dot(q,q));mu.append(m)
        return mu,scal
    k=1
    while k<len(mat):
        for j in range(k-1,-1,-1):
            mu,d=orth();r=round(mu[k][j]);
            if r:mat[k]=[a-r*b for a,b in zip(mat[k],mat[j])]
        mu,d=orth()
        if d[k]>=(F(3,4)-mu[k][k-1]**2)*d[k-1]:k+=1
        else:
            mat[k],mat[k-1]=mat[k-1],mat[k];k=max(1,k-1)
    return mat

def gen(p,x):
    mat=[[p,0,0,0,0]]
    for i in range(1,5):
        row=[-pow(x,i,p)]+[int(i==j) for j in range(1,5)];mat.append(row)
    mat=lll(mat)
    for a in mat:
        if abs(norm(tuple(a),J))==p:return tuple(a)
    for r in (1,2,3):
        for ks in product(range(-r,r+1),repeat=5):
            if max(map(abs,ks))!=r:continue
            a=tuple(sum(k*b[i] for k,b in zip(ks,mat)) for i in range(5))
            if abs(norm(a,J))==p:return a
    raise ArithmeticError((p,x))

def norm_candidates(H,primes):
    assert abs(norm(H,J))==prod(primes) and all(prime(p) for p in primes)
    if len(primes)==1:return [one,H],[H]
    g=[]
    for p in primes:
        xs=[x for x in range(p) if ev(J,x,p)==0 and ev(H,x,p)==0]
        assert len(xs)==1
        g.append(gen(p,xs[0]))
    vals=factors_of(g,J)
    assert abs(norm(associates(H,vals[-1],J),J))==1
    return vals,g


def make_projections(marks):
    def image(a):
        return tuple(pow(ev(a,x,p),(p-1)//e,p) for p,x,e in marks)
    def qpow(a,n):return power(a,n,J,8)
    records=[((1,)*len(marks),one)]
    for i,b in enumerate(U):
        arr=[]
        for k in range(2 if i==0 else 8):
            pos=tuple(pow(y,k,p) for y,(p,x,e) in zip(image(b),marks)); z=qpow(b,31*k)
            arr.append((pos,z))
        records=[(tuple(a*b%p for a,b,(p,x,e) in zip(r,s,marks)),mul(v,w,J,8)) for r,v in records for s,w in arr]
    table=defaultdict(set)
    for a,b in records:table[a].add(b)
    return image,table


def projected(H,C,complement,n,side,marks,proj):
    image,table=proj
    val=image(C)
    if 0 in val:return set()
    demand=(1,)*(len(marks)-1)+(pow(-n if side==1 else 1,5,11),)
    key=tuple(w*pow(z,-1,p)%p for w,z,(p,x,e) in zip(demand,val,marks))
    base=power(associates(H,C,J) if complement else C,31,J,8)
    data={mul(base,power(x,3,J,8) if complement else x,J,8) for x in table[key]}
    if side<0:return data
    r=[]
    for a in data:
        f=reduced((0,),J)
        for c in reversed(a):
            m=mul((-2,0,1,0,0),f,J,8); f=tuple((v+c*(not i))%8 for i,v in enumerate(m))
        r.append(mul(f,power(a,3,J,8),J,8))
    return set(r)


def main():
    assert all(abs(norm(u,J))==1 for u in U)
    masks=[sum(2**i*(pow(ev(u,x,23),11,23)==22) for i,u in enumerate(U)) for x in (4,6,10,11,14)]
    assert masks==[13,9,15,31,23]
    s={0}
    for r in masks:s|={x^r for x in s}
    assert len(s)==32
    pp=(89,6391813317473); mm=(52648742576233,)
    marks=lambda ps,side:[(p,side*A*pow(M,-1,p)%p,gcd(8,p-1)) for p in ps]+[(11,2,2)]
    plus,minus=marks(pp,1),marks(mm,-1)
    assert all(prime(p) and ev(J,x,p)==0 for p,x,e in plus+minus)
    P,Q=make_projections(plus),make_projections(minus)
    for p in (2,3,47):assert power(t,p**5,J,p)==t and power(t,p,J,p)!=t
    fs=[([419,13883],[89,96953]),([1297,2663],[43,207307]),([11074823],[5562457]),([8555999],[131,40283]),([5963761],[131,40283]),([6928151],[43,207307]),(None,None),(None,None),(None,[16656793]),([67,109,991],[5562457])]
    for n,(fl,fr) in enumerate(fs,1):
        v=next(v for v in range(6,94,8) if (v-47)%11==n)
        hp,hm=centered(23,v,J),centered(23,v,J,-1)
        if n==7:
            assert abs(norm(hp,J))==24**5 and abs(norm(hm,J))==2**5*5653
            cp=[reduced((x,),J) for x in (1,3,8,24)]
            cm=[one,tuple(x//2 for x in hm)]
            assert abs(norm(cm[1],J))==5653
        elif n==8:
            assert abs(norm(hp,J))==abs(norm(hm,J))==47**5
            cp=cm=[one,reduced((47,),J)]
        else:
            cm,gm=norm_candidates(hm,fr)
            if n==9:
                assert abs(norm(hp,J))==23**5
                marked=[x for x in range(23) if ev(J,x,23)==0]; assert len(marked)==5
                gp=[gen(23,x) for x in marked]; cp=factors_of(gp,J)
                assert abs(norm(associates(hp,cp[-1],J),J))==1
            else:
                cp,gp=norm_candidates(hp,fl)
            print('Scalar generators',n,gp,gm,flush=True)
        hit=set()
        for c in cp:
            k=abs(norm(c,J)); comp=not k%2
            X=projected(hp,c,comp,n,1,plus,P)
            for d0 in cm:
                d=tuple(2*x for x in d0) if comp else d0
                k2=abs(norm(d,J)); odd=k2//(k2&-k2)
                if odd%44 not in (1,43):continue
                if X&projected(hm,d,comp,n,-1,minus,Q):hit.add((k,k2))
        print('Eleventh/twenty-second survivors',n,sorted(hit),flush=True)
        assert all(b in ((1,89) if n==1 else (1,)) for a,b in hit)

if __name__=='__main__':main()
