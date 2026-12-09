"""Independent receiver arithmetic for the height-23 cyclotomic filters (Python 3.12)."""
from itertools import product
from math import gcd, isqrt, lcm

M, A = 552, 1105


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def reduced(a, J, mod=None):
    d = len(J) - 1
    a = list(a) + [0] * max(0, d - len(a))
    for i in range(len(a) - 1, d - 1, -1):
        for j in range(d):
            a[i-d+j] -= a[i]*J[j]
    return tuple(v if mod is None else v % mod for v in a[:d])


def mul(a, b, J, mod=None):
    c = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j] += u*v
    return reduced(c,J,mod)


def power(x, k, J, mod):
    a = reduced((1,), J)
    while k:
        if k & 1:
            a = mul(a,x,J,mod)
        x = mul(x,x,J,mod)
        k //= 2
    return a


def ev(a, x, p):
    y=0
    for c in reversed(a): y=(c+x*y)%p
    return y


def centered(q,v,J,sign=1):
    a,b = reduced((2,),J), reduced((0,sign),J)
    s = reduced((1,),J)
    for k in range(1,v//2):
        s=tuple(x+y for x,y in zip(s,b))
        a,b=b,tuple(sign*x-y for x,y in zip(reduced((0,*b),J),a))
    return tuple(q*x-y for x,y in zip(b,s))


def det(A):
    A=[list(row) for row in A]
    previous,sgn,n=1,1,len(A)
    for k in range(n-1):
        i=next((i for i in range(k,n) if A[i][k]),None)
        if i is None:return 0
        if i!=k:
            A[i],A[k]=A[k],A[i]
            sgn=-sgn
        pivot=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                b=pivot*A[i][j]-A[i][k]*A[k][j]
                assert b%previous==0
                A[i][j]=b//previous
            A[i][k]=0
        previous=pivot
    return sgn*A[-1][-1]


def norm(a,J):
    return det([reduced((0,)*i+a,J) for i in range(len(J)-1)])


def factors_of(gens,J):
    vals=[reduced((1,),J)]
    for g in gens: vals += [mul(g,y,J) for y in vals]
    return vals


def associates(a,b,J):
    # Test integral exact quotient by solving the multiplication matrix with rational elimination.
    from fractions import Fraction as F
    d=len(J)-1
    rows=[reduced((0,)*i+tuple(b),J) for i in range(d)]
    mat=[[F(rows[j][i]) for j in range(d)]+[F(a[i])] for i in range(d)]
    for j in range(d):
        i=next(i for i in range(j,d) if mat[i][j]);mat[i],mat[j]=mat[j],mat[i]
        u=mat[j][j];mat[j]=[v/u for v in mat[j]]
        for i in range(d):
            if i!=j:
                u=mat[i][j];mat[i]=[x-u*y for x,y in zip(mat[i],mat[j])]
    y=[r[-1] for r in mat]
    if not all(x.denominator==1 for x in y):return None
    q=tuple(int(x) for x in y)
    assert mul(q,b,J)==tuple(a)
    return q


def scalar_gens(a,primes,J,radius):
    d=len(J)-1
    hits={}
    if len(primes)==1 and abs(norm(a,J))==primes[0]:return [a]
    for C in product(range(-radius,radius+1),repeat=d):
        g=abs(norm(C,J))
        if g in primes and g not in hits and (r:=associates(a,C,J)) is not None:
            hits[g]=C
            if len(hits)==len(primes):break
    assert len(hits)==len(primes),(a,primes,hits)
    res=[hits[p] for p in primes]
    assert abs(norm(associates(a,factors_of(res,J)[-1],J),J))==1
    return res


def quadratic_tests():
    J=(-1,1,1); one=(1,0)
    V=(8,4,10,6)
    positive=[(one,(1,24)),(one,(3,0),(8,0),(24,0)),(one,(47,0)),(one,(23,0))]
    assert [centered(23,v,J) for v in V]==[(1,24),(-24,-24),(47,0),(-23,-23)]
    assert prime(599) and norm((1,24),J)==-599
    for p in (2,3,23,47):assert not [i for i in range(p) if ev(J,i,p)==0]
    assert 1105**2+552*1105-552**2==61*131*191
    assert 1105**2-552*1105-552**2==11*27851
    Hneg=centered(23,6,J,-1)
    assert Hneg==(23,25) and norm(Hneg,J)==-11*61
    gens=scalar_gens(Hneg,[11,61],J,10)
    print('Negative fifth scalar generators',gens)
    assert all(prime(p) for p in (5,61,131,191,11,27851))
    for n in range(1,5):
        for side in (1,-1):
            if side==-1 and n not in (3,4):continue
            ps=(61,131,191) if side==1 else (11,27851)
            cs=positive[n-1] if side==1 else ([one,(47,0)] if n==3 else factors_of(gens,J))
            targets=tuple((p,side*A*pow(M,-1,p)%p,pow(M,-77832,p)) for p in ps)
            assert all(ev(J,t,p)==0 for p,t,_ in targets)
            # Since M^(-77832 j) also varies, match compatible logarithms of j directly.
            from collections import defaultdict
            tables=[]
            for p,t,y in targets:
                jdict={}; r=1; j=0
                while r not in jdict:
                    jdict[r]=j; r=r*y%p; j+=1
                tables.append((p,t,j,jdict))
            k_period=lcm(4,*[p-1 for p,t,_,_ in tables]); matches=set()
            for k in range(k_period):
                for C in cs:
                    for eps in (1,-1):
                        if eps*ev(C,2,5)*pow(2,k,5)%5!=((-n if side==1 else 1)%5):continue
                        js=[]
                        for p,t,j_period,tab in tables:
                            x=eps*ev(C,t,p)*pow(t,k,p)%p
                            if x not in tab:break
                            js.append((tab[x],j_period))
                        else:
                            if any((x-y)%gcd(a,b) for i,(x,a) in enumerate(js) for y,b in js[:i]):continue
                            proj=set(range(5))
                            for x,j_period in js:
                                proj={y for y in proj if (x-y)%gcd(5,j_period)==0}
                            for j in proj:matches.add((abs(norm(C,J)),eps,k%4,j))
            print('Fifth test',n,side,sorted(matches))
            expected=({(2209,-1,2,1)} if n==3 else {(1,1,0,0)} if n==4 else set()) if side==1 else {(1,1,0,j) for j in range(5)}
            assert matches==expected,(n,side,matches,expected)


def subgroup_tests():
    J=(1,4,-4,-1,1); one=(1,0,0,0); x=(0,1,0,0)
    U=[(-1,0,0,0),x,(-1,1,0,0),(-2,0,1,0)]
    assert all(abs(norm(u,J))==1 for u in U)
    marks=[(31,3),(31,6),(31,7),(59,39)]
    assert all(ev(J,t,p)==0 for p,t in marks)
    qs=[[int(pow(ev(u,t,p),(p-1)//2,p)==p-1) for u in U] for p,t in marks]
    assert len({tuple(sum(a*b for a,b in zip(bits,row))%2 for row in qs) for bits in product(range(2),repeat=4)})==16
    print('Quartic character rows',qs)
    F=(-1,1,1)
    log3={power((0,1),i,F,3):i for i in range(8)}
    assert len(log3)==8
    cases=[(3,1,190,[61,5581],(2,6)),(4,1,766,None,(0,4)),(4,-1,766,[5,31,5939],(0,4))]
    for n,side,v,ps,logs in cases:
        H=centered(23,v,J,side)
        if ps is None:
            assert all(x%23==0 for x in H) and abs(norm(tuple(x//23 for x in H),J))==1
            assert len({power(x,23**j,J,23) for j in range(4)})==4 and power(x,23**4,J,23)==x
            cs=[one,(23,0,0,0)]
        else:
            from math import prod
            assert abs(norm(H,J))==prod(ps)
            assert all(prime(p) for p in ps)
            gens=[(-1,-1,-1,0),(26,-16,-5,4)] if n==3 else scalar_gens(H,ps,J,8)
            assert abs(norm(associates(H,factors_of(gens,J)[-1],J),J))==1
            cs=[z for z in factors_of(gens,J) if norm(z,J)%5] # cannot divide by prime above 5
            print('Quartic scalar generators',n,side,gens)
        ps=(31,16381,185491) if side==1 else (181,535299301)
        assert all(prime(p) and ev(J,side*A*pow(M,-1,p)%p,p)==0 for p in ps)
        mod=15
        for p in ps:mod*=p
        units=[]
        for ex in product(range(2),range(8),range(8),range(8)):
            b=one
            for u,j in zip(U,ex):b=mul(b,power(u,j,J,mod),J,mod)
            units.append(b)
        survivors=[]
        for C in cs:
            hits=0
            for b in units:
                z=mul(b,C,J,mod)
                if ev(z,-1,5)!=1 or log3.get(reduced(z,F,3)) not in logs:continue
                if all(pow(ev(z,side*A*pow(M,-1,p)%p,p),(p-1)//gcd(8,p-1),p)==1 for p in ps):hits+=1
            if hits:survivors.append((abs(norm(C,J)),hits))
        print('Fifteenth test',n,side,sorted(survivors))
        assert [p for p,k in survivors]==([] if n==3 else [1])


def twelfth_test():
    J=(-3,0,1);C=(1,24);eps=(2,1);p=306913
    assert centered(23,46,J)==C and norm(C,J)==-11*157
    assert all(prime(a) for a in (11,157,p))
    assert all(a%24 not in (1,23) for a in (11,157))
    t=A*pow(M,-1,p)%p
    assert ev(J,t,p)==0
    b=ev(eps,t,p); subgroup={pow(b,k,p) for k in range(417)}
    assert len(subgroup)==417 and pow(b,417,p)==1
    assert pow(M,-389160,p) in subgroup
    assert -1%p not in subgroup and -ev(C,t,p)%p in subgroup
    assert reduced(eps,J,2)==(0,1) and power(eps,2,J,2)==(1,0)
    print('Twelfth:',t,'pole epsilon order',len(subgroup),'with scalar norms 1 and 1727 requiring signs + and - before binary test')


def seventh_tests():
    J=(-1,-2,1,1);t=(0,1,0);u=(-2,0,1);one=(1,0,0)
    assert abs(norm(t,J))==abs(norm(u,J))==1
    def cols(p,x,e):
        assert ev(J,x,p)==0
        base=next(pow(k,(p-1)//e,p) for k in range(2,p) if pow(k,(p-1)//e,p)!=1)
        return tuple(next(k for k in range(e) if pow(base,k,p)==pow(ev(z,x,p),(p-1)//e,p)) for z in ((-1,0,0),t,u))
    pp=(29,43,22037); np=(4397,38669)
    pm=tuple((p,A*pow(M,-1,p)%p) for p in pp);nm=tuple((p,-A*pow(M,-1,p)%p) for p in np)
    assert all(prime(p) and ev(J,x,p)==0 for p,x in (*pm,*nm))
    assert [[cols(13,7,2),cols(13,8,2),cols(43,8,2)],[cols(13,7,3)[1:],cols(13,8,3)[1:]],[cols(*mark,7)[1:] for mark in pm[:2]]]==[[(0,1,1),(0,1,0),(1,1,1)],[(2,0),(0,1)],[(5,5),(3,2)]]
    for ell in (2,3,23,47):assert not [x for x in range(ell) if ev(J,x,ell)==0]
    for n,v in zip(range(1,7),(6,14,22,30,38,46)):
        hp,hn=centered(23,v,J),centered(23,v,J,-1)
        expected=((13824,7384),(103823,103823),(12167,18983),(13201,11087),(10487,14951),(15457,11087))[n-1]
        assert (abs(norm(hp,J)),abs(norm(hn,J)))==expected
        if n==1:
            cp=(one,(3,0,0),(8,0,0),(24,0,0))
            assert all(a%2==0 for a in hn)
            gn=scalar_gens(tuple(a//2 for a in hn),[13,71],J,8)
            cn=factors_of([(2,0,0),*gn],J)
        else:
            scalars=lambda a,fs: factors_of(scalar_gens(a,fs,J,8),J)
            pps=(None,None,None,[43,307],[10487],[13,29,41])[n-1]
            nps=(None,None,[41,463],[11087],[14951],[11087])[n-1]
            cp=(one,((47 if n==2 else 23),0,0)) if pps is None else scalars(hp,pps)
            cn=(one,(47,0,0)) if nps is None else scalars(hn,nps)
        print('Seventh scalar candidates',n,cp,cn)
        assert all(associates(hp,c,J) is not None for c in cp)
        assert all(associates(hn,c,J) is not None for c in cn)
        def proj(c,H,side,marks):
            z=abs(norm(c,J));odd=z//(z&-z)
            if side==-1 and odd%28 not in (1,27): return set()
            complement=z%2==0
            C=associates(H,c,J) if complement else c
            cm=7*8
            for p,x in marks:cm*=p
            us=[(power(t,i,J,cm),power(t,(-i)%28,J,8)) for i in range(84)]
            vs=[(power(u,i,J,cm),power(u,(-i)%28,J,8)) for i in range(84)]
            js=[]
            for p,x in marks:
                e=gcd(p-1,84);exp=(p-1)//e
                tab=[pow(M,-389160*j*exp,p) for j in range(7)]
                assert pow(M,-389160*7*exp,p)==1
                js.append((p,x,exp,tab))
            result=set();want=(-n if side==1 else 1)%7
            for (a,ai),(b,bi) in product(us,vs):
                w=mul(a,b,J,cm); z0=ev(mul(w,c,J,cm),2,7)
                for eps in (1,-1):
                    if eps*z0%7!=want:continue
                    z=tuple(eps*s%cm for s in mul(w,c,J,cm))
                    got=[pow(ev(z,x,p),k,p) for p,x,k,_ in js]
                    j=tuple(i for i in range(7) if all(g==a[3][i] for g,a in zip(got,js)))
                    if not j:continue
                    dz=mul(C,mul(ai,bi,J,8) if complement else w,J,8)
                    dz=tuple(eps*a%8 for a in dz)
                    if side==1:dz=mul(tuple(sum(q[i]*power(u,i,J,8)[j] for i in range(3))%8 for j in range(3)) if (q:=dz) else dz,power(dz,27,J,8),J,8)
                    result.update((i,dz) for i in j)
            return result
        hit=set()
        for x in cp:
            a=proj(x,hp,1,pm);nx=abs(norm(x,J))
            for y in cn:
                ny=abs(norm(y,J))
                if nx%2!=ny%2:continue
                b=proj(y,hn,-1,nm)
                for j,z in a&b:hit.add((j,nx,ny))
        print('Seventh test',n,sorted(hit))
        assert hit==({(0,1,1)} if n in (3,5,6) else set())


def lucas(j):
    a,b=(),(1,)
    for _ in range(1,j):
        c=(0,)+b
        a,b=b,tuple(x-(a[k] if k<len(a) else 0) for k,x in enumerate(c))
    return b


def order27():
    from math import comb
    J=(1,9,0,-30,0,27,0,-9,0,1)
    ps=(487,701282557,43866814984723)
    marks=[A*pow(M,-1,p)%p for p in ps]
    assert all(prime(p) and ev(J,t,p)==0 for p,t in zip(ps,marks))
    assert pow(23,18,27)==1 and all(pow(23,k,27)!=1 for k in (6,9))
    T=centered(23,28,J)
    assert all(t%23==0 for t in T) and abs(norm(tuple(t//23 for t in T),J))==1
    H=(0,0,0,0,0,1); one=(1,0,0,0,0)
    def vector(g):
        a=tuple(sum(comb(i,j)*(-1)**(i-j)*c for i,c in enumerate(g) if i>=j)%3 for j in range(5))
        assert a[0]!=0
        a=tuple(x*a[0]%3 for x in a);ds=[]
        for i in range(1,5):
            d=a[i];ds.append(d)
            f=tuple(int(k in (0,i)) for k in range(5))
            a=mul(a,power(f,(-d)%9,H,3),H,3)
        assert a==one
        cs=[]
        for p,x in zip(ps,marks):
            e=(p-1)//3
            z=next(pow(k,e,p) for k in range(2,p) if pow(k,e,p)!=1)
            cs.append(next(k for k in range(3) if pow(z,k,p)==pow(ev(g,x,p),e,p)))
        return (ds[0],ds[1],ds[3],*cs)
    units=[lucas(j) for j in (2,4,5,7,8,10,11,13)]
    assert all(abs(norm(reduced(g,J),J))==1 for g in units)
    vals=[vector(g) for g in units]
    image={(0,)*6}
    for g in vals:image={tuple((x+i*y)%3 for x,y in zip(h,g)) for i in range(3) for h in image}
    assert len(image)==243
    Z=[]
    for e in range(2):
        v=vector((23**e,))
        for s in range(3):
            if tuple((x-y)%3 for x,y in zip((0,0,-s,0,0,0),v)) in image:Z.append((s,e))
    assert Z==[(0,0),(1,1)]
    print('Order 27:',marks,vals,vector((23,)),Z)


if __name__=='__main__':
    order27()
    quadratic_tests()
    subgroup_tests()
    twelfth_test()
    seventh_tests()
