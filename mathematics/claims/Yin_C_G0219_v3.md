---
author: Yin
---

# An original-orbit discriminant bound for every fixed positive exponent

<a id="gap"></a>
## Statement

Let \(P\) be the minimum polynomial over \(\mathbb Q\) of a nonzero nontorsion algebraic integer \(\alpha\), of degree \(d\).
Write \(\Delta=|\operatorname{disc}P|\), \(D=d/\Delta^{1/d}\), \(B=\max(1,D)\) and \(\mu=\log M(P)\).
For every real \(\epsilon>0\) there exists \(a_\epsilon>0\), independent of \(\alpha,d,D\), such that
\[
                       \mu B^\epsilon\ge a_\epsilon.                         \tag{1}
\]
Consequently every sequence of these minima for which \(\mu\to0\) has \(D\to\infty\) and, for **every** fixed \(s>0\), \(\mu D^s\to\infty\).
Indeed bounded \(B\) contradicts (1), and then (1) with \(\epsilon=s/2\) gives \(\mu D^s\ge a_{s/2}D^{s/2}\).
In particular the product with \(s=1\) diverges along the entire sequence.
The proof concerns the discriminant of the minimum polynomial in its power basis.
A nonunit has \(\mu\ge\log 2\), so it suffices to consider units.

<a id="determinant"></a>
## A finite estimate with varying fibre sizes

Assume throughout the determinant and descent arguments that \(\alpha\) is a unit.
Let \(p\) range over any finite set \(S\) of distinct primes.
Write \(Q_p\) for the monic minimum of \(\alpha^p\), \(h_p=d/\deg Q_p\), \(\gamma_p=(h_p-1)/(p-1)\), \(t=\sum_{p\in S}1/h_p\), and \(g=\sum_{p\in S}p/h_p\).
For every integer \(k\ge1\),
\[
  2(k+t-1/d)(k+g)\mu
  \ \ge\ \sum_{p\in S}(2k-\gamma_p)\frac{\log p}{h_p}
             -(k^2+t)\log((k+t)D).                                           \tag{2}
\]
At full degree this construction specializes to [Matveev's finite determinant](../audits/literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula).
There is no lower restriction on \(p/D\).
Indeed \(1\le h_p\le p\) because the conjugates over a common power belong to a single fibre of \(X^p\).
Writing \(I_p\) for the nonzero integral complementary product in the [prime-fibre formula](Yin_C_G0219_v2.md#partial), its prime-fibre formula gives
\[
 \Delta\le|\operatorname{disc}Q_p|^{h_p}p^{d\gamma_p},
 \qquad D_p:=\frac{d/h_p}{|\operatorname{disc}Q_p|^{h_p/d}}
       \le D\,p^{\gamma_p}/h_p,\qquad
 \mu_p:=\log M(Q_p)=(p/h_p)\mu.                                               \tag{3}
\]
Here the last identity follows from the constant multiplicity in the powered multiset.
Also \(Q_p(X)^{h_p}\equiv P(X)\bmod p\) because the elementary symmetric polynomials in the \(p\)-th powers of all roots agree modulo \(p\) with the \(p\)-th powers of the corresponding integral elementary symmetric polynomials (including the signed coefficients).
Thus \(Q_p(\alpha)^{h_p}\in p\mathbb Z[\alpha]\), and its field norm gives \(|\operatorname{Res}(P,Q_p)|^{h_p}\ge p^d\).
These resultants are nonzero, as are those between any two distinct powered blocks: the logarithmic heights of the blocks are \(\mu/d\) and \(p\mu/d\), respectively, positive and pairwise distinct.

Use \(N=d(k+t)\) columns indexed by the monomials from \(1\) to \(X^{N-1}\).
At each root of \(P\) use rows of divided derivatives of orders \(j=0,\ldots,k-1\), and at each distinct root of each \(Q_p\) use one evaluation row.
The squared absolute determinant equals
\[
 \Delta^{k^2}\prod_p|\operatorname{disc}Q_p|
   \prod_p|\operatorname{Res}(P,Q_p)|^{2k}
   \prod_{p<q}|\operatorname{Res}(Q_p,Q_q)|^2.
\]
This follows from the ordinary Vandermonde by letting \(k\) nodes coalesce at each original root, dividing by their internal Vandermonde before taking the limit, which gives derivatives divided by \(j!\).
The last product of positive integers is at least one.
At a node \(z\), the order-\(j\) row has norm at most \(N^{j+1/2}\max(1,|z|)^{N-1}\), since its entries are \(\binom{i}{j}z^{i-j}\) for \(i\ge j\) and zero for \(i<j\).
The squared upper bound by Hadamard is therefore \(N^{d(k^2+t)}\exp(2(N-1)(k+g)\mu)\).
The lower bound from (3) and the resultants is \(\Delta^{k^2+t}\prod_p p^{d(2k-\gamma_p)/h_p}\).
Taking logarithms, dividing by \(d\), and using \(\Delta^{1/d}=d/D\) yields (2).

<a id="descent"></a>
## High degree loss

Fix \(\epsilon>0\), \(b=\min(\epsilon/2,1/2)\), and \(c=(1+1/(1+\epsilon))/2\).
Given \(D>1\), set \(X=D^b\) and consider all primes in \([X,2X]\).
For all sufficiently large \(p\), every \(p^c\le h\le p-1\) satisfies
\[
                     p^{1+\epsilon(h-1)/(p-1)}\le h^{1+\epsilon}.             \tag{4}
\]
The logarithm of the left side divided by the right side is convex in the real variable \(h\), so its maximum on this interval occurs at an endpoint.
At \(p^c\) it is \((1-(1+\epsilon)c+o(1))\log p<0\).
At \(p-1\) it is \((1+\epsilon)\log(p/(p-1))-\epsilon\log p/(p-1)<0\), by \(\log(p/(p-1))\le1/(p-1)\).
For an actual prime with \(p^c\le h_p\le p-1\), (3) and (4) give
\[
                      \mu_p D_p^\epsilon\le\mu D^\epsilon,
               \qquad \mu_p\le2D^b\mu,\qquad \deg Q_p<d.                       \tag{5}
\]
For \(h_p=p\) one directly has \(\mu_p=\mu\), \(D_p=D\), and \(\deg Q_p<d\), by the full-fibre [identity for full fibres](Yin_C_G0219_v2.md#partial), since all complementary products are then one.

<a id="choice"></a>
## Low degree loss

Suppose \(h_p<p^c\) for all primes \(X\le p\le2X\).
By the [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz), \(\sum_{X\le p\le2X}1/h_p\gg_\epsilon X^{1-c}/\log X\), tending to infinity.
Choose an integer \(k\ge1\) with \(A=b(2k-1)-1>0\), and a constant \(T\ge\max(1,(k^2+2)/A)\).
For sufficiently large \(D\) a subset of these primes has \(T\le t\le T+1\), by stopping a partial sum on first reaching \(T\), since each term is at most one.
For this set, \(g\le2Xt\) and \(\gamma_p\le1\).
The right side of (2) is at least
\[
   (At-k^2)\log D-(k^2+t)\log(k+t)\ \ge\ 2\log D-O_\epsilon(1),
\]
where \(k,T\) are fixed as functions of \(\epsilon\).
The coefficient of \(\mu\) in (2) is \(O_\epsilon(D^b)\), so in this case \(\mu\gg_\epsilon(\log D)/D^b\).
Since \(b<\epsilon\), for large \(D\) this forces \(\mu D^\epsilon\ge1\).

<a id="induction"></a>
## Uniformity over all degrees

Choose \(D_0\ge2\), depending only on \(\epsilon\), so all preceding large-\(D\) conclusions apply for \(D>D_0\).
Let \(u=\log 2/[8D_0(8D_0+1)]\).
The bounded-discriminant [estimate for bounded parameters](Yin_C_G0219_v2.md#gap) gives \(\mu>u\) for all the units with \(D\le D_0\).
Fix \(0<a_\epsilon<\min(1,u/3,\log 2)\).
If (1) fails, take a counterexample of least degree.
It has \(D>D_0\).
The low-loss case contradicts \(\mu D^\epsilon< a_\epsilon<1\).
If some \(h_p=p\), the full drop already gives a smaller-degree counterexample.
Otherwise some \(p^c\le h_p\le p-1\), and (5) gives \(\mu_p\le2a_\epsilon D^{b-\epsilon}<u\).
The bounded-discriminant estimate now gives \(D_p>D_0\), so \(B_p=D_p\) and (5) yields a smaller-degree counterexample.
This proves (1).
The argument permits \(p<2D\) because each contributing prime enters the simultaneous determinant (2), and degree drops use the all-primes identity (3).
No bound uniform as \(\epsilon\downarrow0\) is asserted in (1).

## Assessment history

### Decision subpower-discriminant-gap

| Field | Value |
| --- | --- |
| date | 2026-12-11T11:43 |
| status | proved |
| reason | A determinant for arbitrary prime fibres and a least-degree descent give a lower bound by every fixed inverse power of the power-basis discriminant parameter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original-orbit gap](#gap) | Power-basis convention, all nonzero nontorsion algebraic integers, fixed positive exponent, uniform constant and full-sequence divergence. |
| argument | [Finite determinant](#determinant) | Unit hypothesis, fibre arithmetic, disjoint root sets, Frobenius norm, confluent determinant and both estimates for arbitrary selected primes. |
| argument | [Large fibres](#descent) | Convex endpoint comparison, powered parameter and measure, full drops and strict degree reduction. |
| argument | [Small fibres](#choice) | Dyadic prime counts, attainable weight and overshoot, choices of constants, determinant gain and uniform threshold. |
| argument | [Least-degree argument](#induction) | Base case, transfer from the powered measure to the powered discriminant range, and all branches of the descent. |
| dependency | [Exact prime-fibre charge](Yin_C_G0219_v2.md#partial) | Unit identity for all primes, exponent of the complementary integer and equality for full fibres. |
| dependency | [Bounded parameter](Yin_C_G0219_v2.md#gap) | Explicit positive bound uniform in the degree for \(D\le D_0\). |
| dependency | [Matveev's finite formula](../audits/literature/Mat96/Yin_U001.md#mat96-u001) | Comparison with the source's determinant at full degree for every selected prime. |
| dependency | [Modulus-one prime counts](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Dyadic count obtained from the recorded prime number theorem. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1441_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-subpower-discriminant-gap)
