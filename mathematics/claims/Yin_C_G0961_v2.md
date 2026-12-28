---
author: Yin
---

# Bounded sets and unbounded integer families of delayed Salem inverses

<a id="threshold"></a>
## The cost of enlarging the free coefficients

I investigated the inverse problem in working draft D83 for Sheng Yin on 28 December 2026 UTC under [Yin's individual Task](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed varying both the delay and the cyclotomic factor.
The [two integral half-degree inverses](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) and the [open simplex at delay one](Yin_C_G0345_v4.md#simplex) give two starting points.
Here we allow any number of free coefficients.

Fix a Salem minimal polynomial \(P\) of degree \(d=2m\) with exterior root \(\lambda>1\), a monic cyclotomic product \(C\), and an integer \(n\ge1\).
Write
\[
   D=CP=z^nQ+\epsilon Q^*,\qquad \epsilon=D(0),\qquad
   N=\deg D,\quad r=N-n,\quad Q^*(z)=z^r Q(1/z).                    \tag{1}
\]
Consider real monic \(Q\) of degree \(r\ge0\), counting its strictly exterior roots with multiplicity as \(k(Q)\).
Optionally prescribe \(h\) coefficients \(q_0,\ldots,q_{h-1}\) of \(Q=\sum q_i z^i\), where \(0\le h\le r\), and put \(p=n+h\).

The solutions with \(k(Q)<p\) form a bounded set of coefficient vectors.
In particular there are only finitely many integral ones at fixed \(D,n\) and fixed prescribed coefficients.
For \(C=z+1\), any \(1\le p\le m\) and integral prescriptions with \(q_0\ne0\) if prescribed, there are infinitely many irreducible monic integral solutions with exactly \(p\) exterior roots.
Thus the least exterior count admitting an unbounded family is \(n\) with free constant term and \(n+1\) with a prescribed unit constant term, whenever the indicated range holds.

For the boundedness assertion, subtract two solutions.
Their difference \(H\) satisfies \(H+\epsilon z^{N-2n}H(1/z)=0\), so
\[
          H=z^h U,\qquad
          U(z)=-\epsilon z^{N-2p}U(1/z),\qquad \deg H\le r-p.        \tag{2}
\]
A negative degree bound forces \(H=0\).
Thus the highest \(p\) coefficients are fixed whenever those slots exist.
If a sequence is unbounded, divide by the largest coefficient modulus and extract a convergent subsequence of normalized coefficient vectors with nonzero limit.
The limit polynomial has degree at most \(r-p\).
On any sufficiently large fixed circle avoiding its zeros the normalized polynomials converge uniformly, so Rouché's theorem places at most \(r-p\) roots inside eventually.
At least \(p\) roots escape to infinity along this subsequence, as claimed.

<a id="vertices"></a>
## Computing the bounded regions by deleting circle roots

For the moment require that \(Q\) have no unit-circle root.
We allow repetitions in \(C\).
At each distinct circle root \(\xi\) of \(D\), the equation
\[
                 \xi^n Q(\xi)+\epsilon \xi^r\overline{Q(\xi)}=0
\]
restricts \(Q(\xi)\) to a real line in \(\mathbb C\).
At a real endpoint where this equation would force \(Q(\xi)=0\) there is no such solution.
Choose one point from each conjugation orbit and specify a strict sign along that line.
The solutions with those signs form a relatively open convex polyhedron in the real affine space of (1) with the prescriptions.
Call a nonempty region of this kind a chamber.
Within a chamber \(k(Q)\) is constant by continuity of roots and absence of circle zeros.
It can also be found by the [signed crossings](Yin_C_G0961_v1.md#crossings), including at multiple roots.
The crossing calculation needs only real coefficients once \(Q\) has no circle zeros.

Let \(u\) be the number of endpoints \(e\in\{1,-1\}\) with \(\epsilon e^N=-1\).
By \(D^*=\epsilon D\) they are forced roots.
In a nonempty chamber these are exactly the roots at the endpoints, since any other endpoint zero of \(D\) forces \(Q(e)=0\).
The dimension is
\[
                      t=\max\{0,(N+u)/2-p\},                        \tag{3}
\]
by pairing the coefficients of \(U\) in (2), retaining the central slot only for \(\epsilon=-1\).
Indeed \(u=1\) for odd \(N\), and \(u=0,2\) for even \(N\) according as \(\epsilon=1,-1\).

If \(k(Q)<p\), the closure of a chamber is a compact polytope cut out by the weak versions of its signs.
Every point satisfying the weak inequalities is a limit of strict points by taking segments to a strict point.
For \(t>0\), a vertex must have at least \(t\) active inequalities, since otherwise a nonzero line direction preserving all active equalities allows small displacements of both signs.
Select \(t\) of their orbits, including \(s\) real endpoints, and let \(R\) be the monic product of their linear factors, including both members of each nonreal orbit once.
Then \(R\mid Q,D\), and
\[
 Q=R Q_1,\qquad D=R D_1,\qquad
 \deg D_1=N-2t+s=2p-u+s\le2p,\qquad
 D_1=z^n Q_1+\epsilon R(0)Q_1^*.                                  \tag{4}
\]
The remaining prescription on \(Q_1\) is obtained by dividing the given low coefficients by \(R\) modulo \(z^h\), since \(R(0)=\pm1\).

There is at most one solution of (1) vanishing on any specified \(t\) of these orbits.
Otherwise \(U\) in (2) for the nonzero difference would vanish at those orbits.
At each of the \(2-u\) other endpoints, meaning those with \(\epsilon e^N=1\), it has a forced zero.
At any selected real endpoint it has a zero of order at least two, since (2) has positive reversal sign there and inversion reverses the local coordinate to first order.
Thus \(U\) has at least \(2t+2-u>N-2p\) zeros counted with multiplicity.
This proves uniqueness.
Every vertex can therefore be obtained by solving linear equations indexed by \(t\) orbits and checking the weak signs.
When \(t=0\) there is at most one solution and \(N\le2p\), so no deletion is needed.

For clarity, the closure is the convex hull of these vertices.
If a point has active constraints of rank less than \(t\), move in a nonzero direction preserving them until reaching an additional constraint at each end of the resulting bounded segment.
These two endpoints have higher active rank and their segment contains the point.
Iterating proves the assertion.
To include integral solutions with circle zeros, first remove their common cyclotomic part as in the [reduction of (1)](Yin_C_G0961_v1.md#crossings), enumerating the divisors of \(C\) and transforming the low coefficients accordingly.
If \(P\mid Q\) one must remove that factor as well, subtracting one from \(k(Q)\).
The polytope argument itself works for the resulting purely cyclotomic \(D\) too.
If fewer than \(h\) low slots remain after division, the quotient is already determined by the prescribed coefficients, which must be checked for compatibility.
For integral prescriptions and fixed \(D\) these operations give a finite test at \(k(Q)<p\), using real algebraic root evaluations, linear equations and bounded integer enumeration.
The choices of \(C\) in the original problem are unrestricted.

<a id="uniform"></a>
## Coefficient bounds independent of the degree of the padding

Suppose \(h=0\), \(k(Q)<n\) and \(Q\) has no circle root.
By (4) and the convex hull description, \(Q/D\) is a convex combination of quotients \(Q_1/D_1\) having \(\deg D_1\le2n\).
The polynomials at these vertices are real and need not be integral.
For \(\deg D_1<2n\) the terms of \(z^nQ_1\) and \(\epsilon R(0)Q_1^*\) have disjoint support.
For \(\deg D_1=2n\), (3) and (4) give \(s=u\) when \(t>0\), so \(\epsilon R(0)=1\) since precisely the forced root at \(1\) changes the reversal sign.
When \(t=0\) and \(N=2n\), one has \(u=0\) and the sign is also positive.
Thus in the overlapping case the central coefficient is twice \(Q_1(0)\).
With \(\|\cdot\|_1\) the sum of absolute coefficients, in either case
\[
       2\|Q_1\|_1=\|D_1\|_1\le2^{2n}\lambda .
\]
The last bound follows by multiplying \(1+|\alpha|\) over the roots \(\alpha\) of \(D_1\).
Since \(|D_1(0)|=1\) and \(|\alpha^{-1}|\le\lambda\), the geometric series for each reciprocal linear factor gives
\[
 \left|[z^j]\frac{Q}{D}\right|
       \le 2^{2n-1}\lambda^{j+1}\binom{j+2n-1}{2n-1}
       \qquad(j\ge0).                                                \tag{5}
\]
This bound survives the removal of any common cyclotomic factors because they cancel in the quotient.
For rational coefficients of bounded common denominator and bounded \(\lambda,n\), each fixed number of initial coefficients of \(Q/D\) therefore ranges over a finite set even with unbounded cyclotomic padding.
This does not bound the degree of the full quotient.

<a id="sharp"></a>
## Attaining the threshold by irreducible integer seeds

Take \(D=(z+1)P\), write \(P=z^m S(z+1/z)\), and let
\[
      -2=y_0<y_1<\cdots<y_{m-1}<2
\]
be the left endpoint and the \(m-1\) compact roots of \(S\).
Assume \(p=n+h\le m\).
An integral base solution \(Q_0\) always exists.
Choose the coefficients of indices \(0,\ldots,m-n\) subject to the given prescription.
The equations \(q_{r-j}=[z^j]D-q_{j-n}\) for \(0\le j\le m\), with negative indices read as zero, then determine the remaining coefficients.
The other half of the equations follows by reciprocity.
By (2) all variations have the form
\[
      H(z)=(z-1)z^{m-n} V(z+z^{-1}),\qquad \deg V\le m-p.             \tag{6}
\]
Indeed these independent variations satisfy (2) and span its \(m-p+1\) dimensions.
Every integral \(V\) gives integral \(H\).

For a solution \(Q\), write
\[
  e^{i(n-r)t/2} Q(e^{it})=F(t)+iG(t),\qquad
  F(t)=\cos(t/2) S(2\cos t).
\]
Adding \(H\) changes \(G\) by \(2\sin(t/2)V(2\cos t)\).
At the upper semicircle angle of \(y_i\), including \(\pi\) at \(i=0\), \(F\) vanishes simply.
For \(G\ne0\) there, the argument derivative of \(W=(F+iG)/(F-iG)\) is \(-2F'/G\).
Consequently the sign of \(G\) giving a positive crossing is
\[
       a_0=\operatorname{sgn} S(-2),\qquad
       a_i=\operatorname{sgn} S'(y_i)\quad(1\le i<m).
\]
These signs alternate, since \(S\) has simple real roots with the remaining root greater than two.
If \(g_i\) is the actual sign of \(G\) at each such angle, (3) of the [signed count](Yin_C_G0961_v1.md#crossings) reads
\[
                k(Q)=1+\mathbf 1_{g_0\ne a_0}
                          +2\sum_{i=1}^{m-1}\mathbf 1_{g_i\ne a_i}.   \tag{7}
\]

In fact a sign vector \(g\) has an unbounded chamber exactly when the number of sign changes in \(g_0,\ldots,g_{m-1}\) is at most \(m-p\).
For necessity, normalize an unbounded sequence of differences from \(Q_0\) and pass to a nonzero limiting direction (6).
It has \(g_i V(y_i)\ge0\) for every \(i\).
At its at most \(m-p\) vanishing nodes one can prescribe the signs strictly by adding a sufficiently small multiple of an interpolating polynomial, leaving the other signs unchanged.
The resulting polynomial needs one root between every pair of successive nodes with opposite prescribed signs.
For sufficiency, take a rational root in each such gap and enough additional distinct rational roots in \((y_{m-1},2)\) to give degree exactly \(m-p\).
Form \(V\) with these simple roots, choosing an overall sign and clearing denominators so that \(g_i V(y_i)>0\) at every node.
Then \(Q_T=Q_0+T H\) lies in the desired chamber for every sufficiently large positive integer \(T\).

To attain the threshold, choose \(g_i=a_{p-1}\) for \(0\le i<p\) and \(g_i=a_i\) thereafter.
This has exactly \(m-p\) changes.
For odd \(p\) the mismatches are \(i=1,3,\ldots,p-2\), and for even \(p\) they are \(i=0,2,\ldots,p-2\).
The weighted count in (7) gives exactly \(p\) exterior roots in both cases.
In particular the increasing heights do not require any additional exterior roots.
At \(n=2\) this gives irreducible integral inverses with \(k=2\) and unbounded constant coefficient for every Salem minimum, at the boundary of [the uniform restrictions](Yin_C_G0961_v1.md#statement).

<a id="irreducibility"></a>
## Why no proper integral factor survives

The integral ray just constructed for any admissible \(g\) gives irreducible polynomials for all sufficiently large \(T\).
The direction \(H\) has degree \(r-p\), a zero of exact order \(h\) at zero if \(h>0\), a single simple zero at one, and two unit-circle roots above each root of \(V\).
It has no root in common with \(D\).
In particular \(Q_0\) and \(H\) are coprime, since a common root on the circle would also be a root of \(D\), and \(Q_0(0)\ne0\) whenever \(h>0\).
At \(h=0\) the constant coefficient of \(H\) is nonzero.
Thus \(Q_T(0)\ne0\) for all sufficiently large \(T\).

The convergence \(Q_T/T\to H\) on bounded sets leaves \(r-p\) bounded roots converging to the roots of \(H\) with multiplicity and exactly \(p\) roots escaping to infinity.
A nonconstant monic integral factor involving only the bounded roots has bounded degree and coefficients, so only finitely many such factors can occur.
None can occur for two distinct \(T\), since it would divide \(Q_0\) and \(H\).
Thus eventually every nonconstant monic integral factor contains an escaping root.

Now apply the [fixed value at one argument](Yin_C_G0345_v35.md#irreducible).
Only one root of \(Q_T\) approaches one and it is simple for large \(T\).
Every factor omitting this root has absolute value at one tending uniformly to infinity if nonconstant, since at least one of its roots escapes and the other distances to one are bounded below.
Yet that value must divide \(Q_T(1)=P(1)\ne0\).
Two nonconstant factors cannot both contain the unique simple root approaching one.
This proves irreducibility by Gauss's lemma.
The polynomials are nonreciprocal as well, since otherwise \(Q_T\) would divide \(D\), whereas their escaping roots eventually have modulus greater than \(\lambda\).

The sharpness result concerns a fixed padded polynomial while the free coefficients vary.
For the desired \(n/k^2\to\infty\), eventually \(k<n\), so any successful integral inverse at its chosen padding must come from the bounded regions.
Neither the finite enumeration at each fixed padding nor (5) rules out such points when the Salem polynomial, the padding and the delay vary together.

## Assessment history

### Decision unbounded-chambers

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:23 |
| status | proved |
| reason | I accept the proof and isolated review of the threshold. Finiteness for fixed data places no bound on the choice of padding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Threshold](#threshold) | Bounded coefficient regions and the attainable threshold for the specified padding. |
| argument | [Vertices](#vertices) | Dimension, root deletion, enumeration and removal of common factors. |
| argument | [Uniform estimates](#uniform) | Power series bound independent of the degree of the padding. |
| argument | [Sharpness](#sharp) | Signs of the unbounded chambers and the threshold example. |
| argument | [Irreducibility](#irreducibility) | Fixed value at one and all large members of the rays. |
| dependency | [C961 v1](Yin_C_G0961_v1.md#crossings) | Reduction and signed multiplicity count, including the version with real coefficients. |
| support | [C961 v1](Yin_C_G0961_v1.md#statement) | The two exterior roots at delay two. |
| support | [C345 v1](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Comparison with canonical seeds. |
| support | [C345 v4](Yin_C_G0345_v4.md#simplex) | Fixed positive constant at delay one. |
| dependency | [C345 v35](Yin_C_G0345_v35.md#irreducible) | The argument by fixed value at one, repeated for these polynomials. |
| review | [R2481](../audits/reviews/Yin_R_G2481_v1.md#finding) | Isolated independent review of v2 including its use of v1, all endpoints and the irreducibility argument. |

## Current assessment

[Selected decision](#decision-unbounded-chambers)
