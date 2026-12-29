---
author: Yin
---

# High multiplicity in sums of rational functions with cyclotomic poles

<a id="origin"></a>
## Which zeros can have high order at low cost?

I proposed this construction and developed the following tests in draft D111 as a strategy delegate for Sheng Yin on 28 December 2026 UTC for [S49](../strategies/Yin_S_G0049.md#poles) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coefficient bound for the logarithmic measure after clearing denominators is independent of the frequencies.
On the same intervals of prime frequencies one can obtain arbitrarily high multiplicity both at one and at \((3+\sqrt5)/2\).
The logarithmic coefficient cost per copy can tend to zero in the first case and must grow in the second.
What remains is to obtain a cost per copy tending to zero at varying nontorsion points.

<a id="criterion"></a>
## A sufficient condition involving one zero

For positive integers \(n\), put
\[
 W_n(z)=\frac{z^n+1}{z^n-1},\qquad
 H(z)=\sum_n b_n W_n(z),\qquad
 B=\sum_n|b_n|,
\]
where the integers \(b_n\) have finite nonempty support.
The largest index \(n\) gives a pole at a primitive \(n\)-th root of unity absent from all earlier terms.
In particular \(H\ne0\).
Let \(D\) be the monic least common multiple of the \(z^n-1\) for the occupied indices.
Then \(F=DH\) is a nonzero integer polynomial and \(D\) is a product of cyclotomic polynomials.

Write \(d\nu=d\theta/(2\pi)\) on the unit circle, and use natural logarithms and the [circle formula and measure-one characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) for the total logarithmic Mahler measure \(m\).
If \(H\) has a zero of order at least \(k\ge1\) at a nonzero \(\alpha\) of infinite multiplicative order, the primitive integer minimal polynomial \(P\) of \(\alpha\) with positive leading coefficient satisfies
\[
  0<m(P)\le \frac{m(F)}k
   \le \frac2k\log\left(\sqrt2\sum_n\sqrt{|b_n|}\right)
   \le \frac2k\log(\sqrt2 B).                                      \tag{1}
\]
Consequently it suffices to find such zeros with \(k\to\infty\) and \(\log B=o(k)\).
The division in (1) counts copies of one factor as in [the positive factor criterion](../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge).

Indeed \(D(\alpha)\ne0\), so separability and [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) give \(P^k\mid F\) in \(\mathbb Z[z]\).
Every nonzero integral cofactor has nonnegative logarithmic measure.
For every \(n\), the map \(z\mapsto z^n\) preserves \(\nu\), and hence
\[
 \int |W_n|^{1/2}\,d\nu
 =\frac2\pi\int_0^{\pi/2}(\cot v)^{1/2}\,dv
 =\frac2\pi\int_0^\infty\frac{2\,du}{1+u^4}=\sqrt2 .
\]
Here \(\tan v=u^2\), and averaging the last integral with its transform under \(u\mapsto1/u\) replaces the numerator \(2\) by \(1+u^2\).
The substitution \(y=u-1/u\) then gives the integral of \(1/(y^2+2)\) over the real line.
Since \(m(D)=0\), concavity of the logarithm and subadditivity of the square root give
\[
 m(F)=\int\log|H|\,d\nu
      \le 2\log\int|H|^{1/2}\,d\nu
      \le 2\log\left(\sqrt2\sum_n\sqrt{|b_n|}\right).
\]
The same calculation applies to any clearing by monic products of cyclotomic polynomials.

<a id="double"></a>
## A double zero off the circle

Set \(t=z+z^{-1}\), \(P_0(t)=t^2-t-3\) and \(D_0(t)=t(t^2-4)(t^2-1)\).
Then
\[
       -2W_1+4W_3+9W_4-9W_6
       =2(z-z^{-1})\,\frac{P_0(t)^2}{D_0(t)}.                      \tag{2}
\]
To see this, define \(C_n(t)\) by \(C_n(z+z^{-1})=z^n+z^{-n}\), using the initial polynomials \(2,t\) and the recurrence \(C_{n+1}=tC_n-C_{n-1}\).
Differentiation gives
\[
 \frac{W_n(z)}{z-z^{-1}}=\frac{C_n'(t)}{n(C_n(t)-2)} .
\]
For \(n=1,3,4,6\) respectively these quotients are
\[
 \frac1{t-2},\qquad
 \frac{t-1}{(t-2)(t+1)},\qquad
 \frac{t^2-2}{t(t^2-4)},\qquad
 \frac{t^3-3t}{(t^2-4)(t^2-1)} .
\]
With the coefficients of (2) and denominator \(D_0\) the numerator is \(2t^4-4t^3-10t^2+12t+18=2P_0^2\).
The simple root \(t_0=(1+\sqrt{13})/2>2\) of \(P_0\) avoids \(D_0\).
At the solution \(z>1\) of \(z+z^{-1}=t_0\), the trace map has nonzero derivative, so the zero in (2) has order exactly two.
The reciprocal polynomial \(z^2 P_0(z+z^{-1})=z^4-z^3-z^2-z+1\) is fixed in this example.
Replacing \(z\) by \(z^a\) for any positive integer \(a\) preserves the order at every preimage of that zero.

<a id="torsion"></a>
## High order at one with small integral coefficients

Take
\[
 T_n(z)=2W_{2n}(z)-W_n(z)=\frac{z^n-1}{z^n+1}.
\]
For all sufficiently large integers \(r\) there is a nonempty set \(S\) of odd integers in \((N,2N]\), with \(N=\lceil 16r^2\log(2r)\rceil\), and signs \(c_n\) on \(S\) such that
\[
 H_S(z)=\sum_{n\in S}c_n T_n(z),\qquad
 \operatorname{ord}_1 H_S\ge 2r+1,\qquad
 B=3|S|\le 3N.                                                       \tag{3}
\]
Indeed, for each subset of the odd integers in \((N,2N]\), form the vector of sums of \(n^{2j+1}\) for \(0\le j<r\).
Each sum takes at most \((2N)^{2j+2}\) values, so there are at most \((2N)^{r(r+1)}\) vectors.
There are at least \(2^{N/2-1}\) subsets, which exceeds this bound eventually since \(8\log 2>2\) after dividing the logarithms by \(r^2\log r\).
Subtracting two distinct subsets with the same vector gives signs on their symmetric difference \(S\) satisfying \(\sum_{n\in S}c_n n^{2j+1}=0\) for \(0\le j<r\).
The first equality implies \(|S|\) is even.
Since \(T_n(e^x)=\tanh(nx/2)\) is odd in \(x\), all Taylor coefficients of \(H_S(e^x)\) through degree \(2r\) vanish.
The change of variable is unramified at zero, and the odd and doubled indices in the \(W_n\) expansion are disjoint.
This proves (3), where the zero contributes no positive measure.

<a id="units"></a>
## Units at primitive roots for the odd indices

Let \(S\) be any nonempty finite set of odd positive integers with no two distinct members dividing one another, as in (3).
Take arbitrary signs \(c_n\) and put
\[
   D_S=\operatorname{lcm}_{n\in S}(z^n+1),\qquad E_S=D_S H_S .
\]
This is a monic least common multiple and \(E_S\in\mathbb Z[z]\).
Modulo two, \(E_S\equiv |S|D_S\).
If \(L\) is the least common multiple of the indices, then \(D_S\mid z^L+1\) since all \(L/n\) are odd.
As \(L\) is odd, \(z^L+1\) is squarefree modulo two by its derivative.
Consequently when \(|S|\) is odd no monic nonconstant \(P\in\mathbb Z[z]\) can have \(P^2\mid E_S\).
Every primitive minimal polynomial with \(m(P)<\log 2\) and positive leading coefficient is monic by the root formula.

Suppose now that \(|S|\) is even.
Then \(E_S/2\) has integer coefficients.
For every \(n\in S\) and every primitive \(2n\)-th root \(\xi\),
\[
       (E_S/2)(\xi)=-c_n\left(\frac{D_S}{z^n+1}\right)(\xi)
                      \in\mathbb Z[\xi]^\times.                      \tag{4}
\]
Indeed, \(z^m+1\) does not vanish at \(\xi\) for any other \(m\in S\), so only the \(n\)-th summand survives.
For \(g=\gcd(m,n)\) the common roots of \(z^m+1\) and \(z^n+1\) are exactly the roots of \(z^g+1\).
To see this, the order of a common root divides \(2g\) and does not divide \(g\), and the reverse inclusion uses the odd quotients \(m/g,n/g\).
All factors are simple, so \(D_S/(z^n+1)\) divides the product over \(m\ne n\) of
\[
                  \frac{z^m+1}{z^g+1}.
\]
Each quotient evaluates at \(\xi\) to \((1+x^a)/(1+x)\) with \(x=\xi^g\) of order \(2n/g>2\) and \(a=m/g\) prime to \(2n/g\).
The inverse is \((1+(x^a)^b)/(1+x^a)\) for any positive inverse \(b\) of \(a\) modulo \(2n/g\).
Both \(a\) and \(b\) are odd, so both quotients belong to \(\mathbb Z[\xi]\).
This proves (4).

If \(P\) is a primitive integer factor of \(E_S\) with multiplicity at least \(k\), then \(P^k\mid E_S/2\) by Gauss's lemma.
Thus \(P(\xi)\) must be a unit at every point in (4).
Requiring all these values to have modulus one would be too restrictive in the following range.
Write \(\varphi(n)\) for the number of residues prime to \(n\) modulo \(n\).
If \(d=\deg P>0,\ P(0)\ne0\) and
\[
                      k\sum_{n\in S}\varphi(n)>2\deg D_S,             \tag{5}
\]
at least one such value has modulus different from one.
Otherwise the polynomial \(P(z)z^dP(1/z)-z^d\), of degree \(2d\) since \(P(0)\ne0\), would vanish at all the indicated primitive points.
Their number is \(\sum_{n\in S}\varphi(2n)=\sum_{n\in S}\varphi(n)\), while \(kd\le\deg E_S\le\deg D_S\).
For a set of at least two distinct odd primes, (5) holds whenever \(k\ge3\), since \(\deg D_S=1+\sum_{n\in S}(n-1)\).
A unit in (4) need not have modulus one.

<a id="alternation"></a>
## Alternation around the circle

The logarithmic derivatives used to prove (2) give an additional restriction on attempts to arrange zeros by alternating entire orbits of poles.
Choose integers \(a_n\) of greatest common divisor one and a positive rational \(\lambda\) such that \(b_n=\lambda n a_n\) for all \(n\).
This is possible by clearing the denominators of \(b_n/n\) and removing the common factor.
Define
\[
 f(z)=\prod_n(1-z^n)^{a_n},\qquad
 s=\sum_n n a_n,\qquad
 w(\xi)=\sum_{n:\,\xi^n=1}a_n .
\]
The signed order \(w(\xi)\) is zero except at finitely many roots of unity and \(\sum_\xi w(\xi)=s\).
The rational identity
\[
                   H/\lambda=2zf'/f-s                              \tag{6}
\]
shows that the residue of \(H\) at \(\xi\) is \(2\lambda \xi w(\xi)\) whenever \(w(\xi)\ne0\).
It is the signed orders \(w(\xi)\) that will be compared around the circle.

For \(0\le u<v\le2\pi\) define the discrepancy
\[
 A=\sup_{u,v}
      \left|\sum_{u<\arg\xi\le v} w(\xi)-\frac{s(v-u)}{2\pi}\right|,
 \qquad 0<\arg\xi\le2\pi .
\]
There is an absolute \(C\) such that every zero of \(H\) at a nonzero finite point has order
\[
                         k\le\exp\exp(C(1+A)).                        \tag{7}
\]
In particular, suppose the nonzero orders all have equal absolute value and their signs alternate in increasing argument.
That absolute value is one, since the order at a primitive \(n\)-th root equals \(\sum_{m:\,n\mid m}a_m\), and descending induction expresses every \(a_n\) as an integer combination of such orders.
In this case \(|s|\le1\) and every interval sum has absolute value at most one, so \(A\le2\).
The multiplicities are then uniformly bounded, including at nonreal points.

To prove (7) take the analytic logarithm
\[
                 J(z)=\sum_n a_n\log(1-z^n),\qquad J(0)=0
\]
on the open unit disk.
At angles avoiding all the roots of the factors, its boundary imaginary part \(V(\theta)\) is the sum with weights \(a_n\) of \((x-\pi)/2\), where \(0<x<2\pi\) represents \(n\theta\) modulo \(2\pi\).
This follows from \(1-e^{ix}=2\sin(x/2)e^{i(x-\pi)/2}\).
Thus \(V\) has slope \(s/2\) between jumps and jump \(-\pi w(\xi)\) at each \(\arg\xi\).
Any two regular values differ by at most \(\pi A\).
Each summand has mean zero, giving \(|V|\le\pi A\) almost everywhere.

On each circle of radius \(0<r<1\), the mean of \(J^2\) is zero by its power series.
Taking the real part shows that the mean squares of the real and imaginary parts coincide.
As \(\operatorname{Re}(1-z^n)>0\) in the disk, the imaginary part of \(J\) is bounded by \((\pi/2)\sum_n|a_n|\) there.
For each fixed list, dominated convergence on the imaginary part and Fatou's lemma on the real part therefore give
\[
                  \int(\log|f|)^2\,d\nu\le \int V^2\,d\nu\le\pi^2 A^2 .
\]
Write \(f=G/Q\) using the positive and negative exponents separately.
Both polynomials have logarithmic measure zero, hence their joint height satisfies
\[
 h=\int\log\max(|G|,|Q|)\,d\nu
    =\frac12\int\big|\log|f|\big|\,d\nu\le\frac{\pi A}{2}.
\]
By the [integer presentation theorem, C147 v203 (1)](Yin_C_G0147_v203.md#estimate) there exist nonzero integer polynomials \(U,V_0\) with \(f=U/V_0\) and at most \(\exp\exp(C_0(1+h))\) terms each for an absolute \(C_0\).
Equation (6) gives
\[
       (H/\lambda)UV_0=2z(U'V_0-UV_0')-sUV_0 .
\]
This nonzero polynomial has at most the product of the two term counts, since each pair of exponents contributes only at their sum.
A nonzero polynomial with \(j\) terms cannot vanish to order \(j\) at a nonzero point \(\alpha\).
Indeed applying the operators \((z\,d/dz)^i\), \(0\le i<j\), at \(\alpha\) gives a Vandermonde system on its distinct exponents with unknowns the nonzero coefficients multiplied by the corresponding powers of \(\alpha\).
This proves (7) even when the presentation has common factors.

Alternation of the coefficients in increasing frequency is a different condition.
For example \(T_n(x)\) is positive and strictly increasing with \(n\) at each real \(x>1\).
With alternating signs, pairing terms backwards from the largest index gives a sum of the sign of the last term, including an unpaired term if present.
For odd indices \(T_n(-x)=1/T_n(x)\), so pairing forwards also excludes real zeros below \(-1\).
These two sign tests alone give no restriction at nonreal points.

<a id="resultants"></a>
## The coefficient at a maximal index

Take the original \(H,D,F\) of (1) and a primitive integer \(P\) of degree \(d\ge1\) having no roots of unity as zeros, with \(P^k\mid F\) in \(\mathbb Z[z]\).
Fix an index \(n\) with \(b_n\ne0\) such that no other occupied index is a multiple of \(n\).
Write
\[
 R_n=\left|\prod_{\operatorname{ord}(\xi)=n}P(\xi)\right|
\]
and let \(R_n^{(n)}\) be its largest divisor coprime to \(n\).
Then
\[
                 \left(R_n^{(n)}\right)^k\mid (2b_n)^d .              \tag{8}
\]

There is a second restriction independent of \(d\).
For a prime \(\ell\) let \(e_\ell=\varphi(\ell^{v_\ell(n)})\), with \(\varphi(1)=1\) and \(v_\ell\) denoting the exponent of \(\ell\).
Every prime \(\ell\mid R_n\) satisfies
\[
                        k\le e_\ell v_\ell(2b_n).                     \tag{9}
\]
In particular \(2B<2^k\) forces \(R_n^{(n)}=1\) at every maximal index, irrespective of the degree of \(P\).
When also \(\gcd(2b_n,n)=1\), this forces \(R_n=1\).

Put \(D_n=D/(z^n-1)\) in \(\mathbb Z[z]\).
The additive group of \(A_n=\mathbb Z[z]/(\Phi_n)\) is free of rank \(h=\varphi(n)\).
In this ring we have
\[
                 F=2b_n D_n,\qquad D_n\in A_n^\times .
\]
Indeed every term other than the one indexed by \(n\) vanishes at all primitive \(n\)-th roots.
For any other occupied index \(m\), set \(g=\gcd(m,n)\).
Then \(D_n\) divides the product over these \(m\) of \((z^m-1)/(z^g-1)\), by the common root calculation for \(z^m-1,z^n-1\).
Each quotient is a unit modulo \(\Phi_n\).
In fact put \(x=z^g,\ a=m/g\) and choose a positive \(b\) inverse to \(a\) modulo \(n/g>1\).
The product of \(1+x+\cdots+x^{a-1}\) and \(1+x^a+\cdots+x^{a(b-1)}\) equals one whenever \(z\) is a primitive \(n\)-th root of unity, since \(x^{ab}=x\ne1\) there.
The congruence follows by monic division, proving the unit assertion.

Multiplication by \(P^k\) on \(A_n\) has an integer matrix \(M\) with \(|\det M|=R_n^k\), by evaluating over \(\mathbb C\) at the \(h\) distinct roots of \(\Phi_n\).
The same argument for \(P\) gives \(R_n\in\mathbb Z_{>0}\).
Since \(P^k\) divides \(2b_n\) in \(A_n\), the image of \(M\) contains \((2b_n)\mathbb Z^h\).
Fix any prime \(\ell\).
The nullity \(j\) of \(M\) modulo \(\ell\) equals the degree of the greatest common divisor of \(P^k\) and \(\Phi_n\) modulo \(\ell\).
Indeed the kernel consists of the multiples of \(\Phi_n\) divided by that common divisor, taken modulo \(\Phi_n\).
Select an \((h-j)\)-rowed minor \(\Delta\) nonzero modulo \(\ell\), with the empty minor equal to one.
Retain its columns of \(M\) and complete them to a square matrix with \(2b_n\) times the coordinate vectors in the omitted rows.
All these columns lie in the image of \(M\), so \(\det M\) divides the new determinant \(\pm(2b_n)^j\Delta\).
Consequently
\[
                     k v_\ell(R_n)\le j v_\ell(2b_n).                \tag{10}
\]
For \(\ell\nmid n\), reduction of \(\Phi_n\) modulo \(\ell\) is squarefree as a divisor of \(z^n-1\).
Then \(j=\deg\gcd(P,\Phi_n)\le d\) in this reduction, proving (8).

For general \(\ell\) write \(n=\ell^a u\) with \(\ell\nmid u\).
Modulo \(\ell\) one has \(\Phi_n=\Phi_u^{e_\ell}\).
For \(a>0\) compare the orders of the roots to get \(\Phi_u(z^{\ell^a})=\Phi_n(z)\Phi_u(z^{\ell^{a-1}})\), then reduce and use Frobenius.
The case \(a=0\) is immediate.
Since \(\Phi_u\) is squarefree in this reduction, \(j\le e_\ell j_1\) where \(j_1=\deg\gcd(P,\Phi_n)\) modulo \(\ell\).
Indeed each common irreducible divisor contributes at least its degree to \(j_1\) and at most \(e_\ell\) times that degree to \(j\).
The multiplication matrix for \(P\) has nullity \(j_1\) modulo \(\ell\), so \(v_\ell(R_n)\ge j_1\).
To see this, subtract integer combinations of a maximal set of columns independent modulo \(\ell\) from each remaining column to make all \(j_1\) remaining columns divisible by \(\ell\).
If \(\ell\mid R_n\) then \(j_1>0\), and (10) gives (9).

<a id="band"></a>
## Arbitrary multiplicity at a fixed nontorsion point

Fix \(\alpha=(3+\sqrt5)/2\), with minimal polynomial \(P=z^2-3z+1\).
Let \(N\ge2,\ k\ge1\) be integers such that \((N,2N]\) contains at least \(2k\) odd primes.
Among all \(H\) supported on these primes with \(\operatorname{ord}_\alpha H\ge k\), the minimum of \(\log(2B)\) lies between \((kN/2)\log\alpha\) and \(CkN\) for an absolute \(C\).
This gives actual nontorsion zeros of arbitrarily high multiplicity and explains the cost of this particular choice of point.

For the lower bound take any occupied prime \(p\).
Modulo \(p\) we have \(\Phi_p=(z-1)^{p-1}\) and \(P(1)=-1\), so multiplication by \(P\) in \(A_p\) is invertible modulo \(p\).
In particular \(p\nmid R_p\).
Factoring \(P\) and multiplying over the primitive roots gives
\[
 R_p=\Phi_p(\alpha)\Phi_p(\alpha^{-1})
    =\alpha^{p-1}\left(\frac{1-\alpha^{-p}}{1-\alpha^{-1}}\right)^2
    \ge\alpha^{p-1}.
\]
All occupied primes are maximal under divisibility, and (8) gives \(2\log(2B)\ge k(p-1)\log\alpha\).

For the upper bound select \(2k\) of the primes.
The functions \(C_p'(t)/(p(C_p(t)-2))\) are regular at \(t=3\) since \(C_p(3)=\alpha^p+\alpha^{-p}>2\).
Use \(X=t-3\) and put
\[
 u_p=C_p(3)-2,\qquad V_p=C_p(3+X)-C_p(3),\qquad q_p=p u_p^k .
\]
The first \(k\) coefficients after multiplication by \(q_p\) are integers, from the identity modulo \(X^k\)
\[
 q_p\frac{C_p'(3+X)}{p(C_p(3+X)-2)}
       \equiv C_p'(3+X)\sum_{j=0}^{k-1}(-V_p)^j u_p^{k-1-j}.
\]
The recurrence for \(C_p\) bounds the sum of absolute coefficients of \(C_p(3+X)\) by \(5^p\), by induction from \(2,3+X\).
Thus \(u_p\) and the coefficient sum in absolute value of \(V_p\) are at most \(5^p\), and the corresponding sum for the derivative is at most \(p5^p\).
Every entry of the \(k\)-rowed integer matrix with these \(2k\) columns, and every \(q_p\), is bounded in absolute value by \(L=2Nk5^{2Nk}\).

Take \(M=4kL+1\).
The \((M+1)^{2k}\) vectors with coordinates in \(\{0,\ldots,M\}\) have at most \((4kLM+1)^k\) distinct images, strictly fewer than their number.
Subtract two with equal images to get a nonzero kernel vector \((v_p)\) with \(|v_p|\le M\).
Then \(b_p=q_pv_p\) gives a zero of order at least \(k\) at \(\alpha\) by the derivative formula used in (2), since \(t=3\) there and \(z-z^{-1}\ne0\).
The largest occupied index still supplies a pole, and \(B\le 2kLM\) proves the upper bound.

For completeness, arbitrarily large dyadic \(N\) have at least \(\sqrt N\) primes in \((N,2N]\).
Otherwise the sum of the reciprocals of the primes would converge by summing \(N^{-1/2}\) over dyadic intervals.
This is impossible because the finite products \(\prod_{p\le x}(1-1/p)^{-1}\) dominate \(\sum_{1\le j\le x}1/j\), whereas their logarithms are at most \(2\sum_{p\le x}1/p\).

The same prime intervals allow a direct comparison at one.
For such \(N\) put \(r=\lfloor N^{1/6}\rfloor\) and compare the vectors of subset sums of \(p^{2j}\) for \(0\le j\le r\).
There are at most \((2N)^{(r+1)(r+2)}\) vectors, which is less than \(2^{\sqrt N}\) for large \(N\).
As in (3) obtain signs \(c_p\) on a nonempty subset with all these signed moments zero.
Taking \(b_p=p c_p\) now gives \(B\le2N^2\) and \(\operatorname{ord}_1 H\ge2r+1\).
Indeed \(W_p(e^x)=\coth(px/2)\) and \(y\coth(y/2)\) is even and analytic at zero after removing the singularity.
The moments cancel the coefficients of \(xH(e^x)\) through degree \(2r+1\).
Thus the same choice of allowed frequencies permits a cost per copy tending to zero at one and forces it to grow at \(\alpha\).

<a id="substitution"></a>
## The cost of moving a torsion zero

Let a nonzero rational function over \(\mathbb Q\) in lowest terms have a zero of order \(k\) at one.
Write it as \((Y-1)^k U(Y)/V(Y)\) with integral \(U,V\) and \(U(1)V(1)\ne0\).
For a nonconstant rational substitution \(Y=A/B_0\) with coprime integer polynomials over \(\mathbb Q\), every zero \(\alpha\) of \(A-B_0\) has \(B_0(\alpha)\ne0\).
The substituted function has order exactly \(k\operatorname{ord}_\alpha(A-B_0)\) there.
In particular its reduced primitive integral numerator is divisible by the \(k\)-th power of the primitive part of \(A-B_0\).
A bound \(o(k)\) on that numerator's logarithmic measure would already give \(o(1)\) for the primitive part of this fiber.
At a ramification point of order \(e\), any saving per copy obtained by dividing the numerator's measure by \(ke\) would also follow by dividing the measure of the primitive fiber by \(e\).
Thus the substitution places the needed factor in the fiber before one uses (3).
For the trace substitution \(t\mapsto C_a(t)\) with \(a\ge1\), the lift \(z\mapsto z^a\) is unramified away from zero and infinity.
Each preimage of a root of unity is itself a root of unity.

The derivative in (6) has cyclotomic poles.
In the [rational fixed-point test](Yin_C_G0345_v418.md#circle) and its [squarefree form](Yin_C_G0345_v441.md#radical) the reduced rational map satisfies \(f(Y)f(1/Y)=1\) and has no zeros or poles on the unit circle.
There the fixed-point equation at a power recovers the original point and introduces the power exponent in the measure estimate.
The [simultaneous rows](Yin_C_G0345_v419.md#seeds) and [fixed-width construction](Yin_C_G0901_v1.md#width) start with prescribed factors.
Here the proposed search starts with the indices and coefficients of \(H\), and (1) uses only the multiplicity at the resulting zero.
The open question is whether unbounded signed discrepancies and genuinely nontorsion zeros can occur together at the cost in (1).

## Assessment history

### Decision cost-per-copy

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:32 |
| status | proved |
| reason | I accept the criterion and tests after R2533. The same allowed frequencies give sharply different costs at the two points. The rank estimate at a conductor prime accounts for inseparability in the reduction. These tests leave varying nontorsion points open. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Construction question](#origin) | The two costs on the same intervals and the remaining existence question. |
| statement | [Sufficient condition](#criterion) | The estimate (1), the examples and the further restrictions (2) through (10) at the scopes below. |
| argument | [Double zero](#double) | A trace calculation and the preimages under powers. |
| argument | [Signs](#torsion) | Equal odd moments and the order at one. |
| argument | [Units](#units) | Reduction modulo two, primitive poles and the restriction on equal moduli. |
| argument | [Alternation](#alternation) | Logarithmic derivative, discrepancy, joint height and the two real sign tests. |
| argument | [Maximal indices](#resultants) | Divisibility away from the conductor and the bound at every rational prime. |
| argument | [Prime frequencies](#band) | Both costs at the quadratic input and on the same prime intervals at one. |
| argument | [Substitution](#substitution) | Exact order on the fiber and the loss of the measure advantage. |
| dependency | [Logarithmic measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Arclength, factorization and the measure-one characterization. |
| dependency | [Primitive products](../audits/literature/Hun74/readme.md#primitive-products) | Integral divisibility by the primitive power. |
| dependency | [Counting factors](../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) | Comparison with positive factor counting with multiplicity. |
| dependency | [Integral presentation](Yin_C_G0147_v203.md#estimate) | The length bound used to limit multiplicities under alternating signed orders. |
| dependency | [Fixed points](Yin_C_G0345_v418.md#circle) | Comparison with recovery at a power. |
| dependency | [Squarefree case](Yin_C_G0345_v441.md#radical) | Reflection and circle exclusions in the earlier test. |
| dependency | [Simultaneous rows](Yin_C_G0345_v419.md#seeds) | Comparison with a prescribed list of factors. |
| dependency | [Fixed width](Yin_C_G0901_v1.md#width) | Comparison with a prescribed factor. |
| review | [R2533](../audits/reviews/Yin_R_G2533_v1.md#finding) | Isolated independent review of the full construction and restrictions with the cited comparisons at their used scope. |

## Current assessment

[Selected decision](#decision-cost-per-copy)
