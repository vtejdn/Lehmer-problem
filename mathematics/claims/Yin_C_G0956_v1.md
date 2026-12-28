---
author: Yin
---

# Sign changes on a torsion grid and small Mahler measure

<a id="origin"></a>
## Can a few changes of sign on one torsion grid produce small positive Mahler measure?

A strategy delegate for Sheng Yin investigated this construction in working draft D54 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [independent trace construction](Yin_C_G0954_v1.md#trace) pays for an excursion on the whole torus.
Here all phases are powers of the same variable, so the [rank restriction](Yin_C_G0955_v1.md#statement) and [nonparallel edge argument](Yin_C_G0954_v4.md#sum) do not apply directly.
The tests below concern the entire one-variable polynomial, including all its factors.

<a id="grid"></a>
## A proposed construction and the cost of the same exceptional samples

Let \(P\) be a real reciprocal polynomial of degree \(N\ge2\) with constant term one, and write
\[
 P(z)=1+z^N+\sum_{g\le j\le N-g}a_j z^j,\qquad
 A=\sum_{g\le j\le N-g} |a_j|,\qquad 1\le g\le N/2.
\]
Use an integer \(g\), probability Haar measure on the circle and natural logarithms, setting \(\log^+0=0\).
At \(\zeta^N=1\) every \(P(\zeta)\) is real.
Let \(k\) count the strictly negative values, and let \(2s\) count sign changes in cyclic order after deleting zeros.
The average of the values is two, so at least one is positive.

One can try to make \(P(1)<0\) while keeping \(k\) small and \(g\) large.
The sign at one then forces a real zero in the open unit interval.
The estimates are
\[
 \begin{split}
 m(P)&\le k\log(1+A)/g,\\
 \int\log^+|P/(1-z^N)|&\le \log 2+(k/g)\log^+(A/2).
 \end{split}                                                     \tag{1}
\]
In fact put \(D=1-z^N\) and follow \(D+tP\) for \(t>0\).
At a grid point \(\zeta\) the initial root velocity is \(\zeta P(\zeta)/N\).
Common roots of \(D,P\) stay fixed.
Every zero on the circle must be such a root, since after division by \(z^{N/2}\) on a local branch the two summands are purely imaginary and real, respectively.
At a common root the imaginary summand has a nonzero angular derivative, so the zero stays simple.
After those factors are removed, the number of open disk zeros is constant by the argument principle, even at a degree drop.
The velocities give the count \(k\).
Letting \(t\to\infty\) shows that \(P\) has at most \(k\) open disk zeros, by continuity on circles strictly inside the disk.
For such a zero \(\alpha\), one has \(1\le |\alpha|^g(1+A)\).

At \(t=1\) the leading term cancels, so an open disk zero of \(D+P\) satisfies \(2\le A|\alpha|^g\).
On the boundary \(|D+P|^2=|D|^2+|P|^2\).
Consequently \(\int\log^+|P/D|\le m(D+P)-m(D)=m(D+P)\), and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the second bound of (1).
The same formula applied to \(P\) gives the first bound.

<a id="signs"></a>
## Charging the changes of sign instead of all negative values

Suppose \(R\) is rational with no poles in the open disk, purely imaginary boundary values apart from finitely many simple poles \(\zeta\) on the circle, and \(R(z)=1+O(z^g)\) at zero.
Write its principal part at each pole as \(c_\zeta/(1-z/\zeta)\), where \(c_\zeta\) is real by the boundary condition.
For \(R=P/D\) these coefficients are \(P(\zeta)/N\) at the surviving poles.
For the general statement use the cyclic sign changes of the \(c_\zeta\) as the definition of \(2s\).

Take any nonzero real trigonometric polynomial \(W\) of degree below \(g\) satisfying \(|W|\le1\) and \(c_\zeta W(\zeta)\ge0\) at every pole.
Use its Laurent extension to form
\[
                       F=2+W(R-1).
\]
The agreement at zero gives analyticity in the open disk and \(F(0)=2\).
On the circle away from the poles \(\Re F=2-W\ge1\).
Subtracting \(\sum_\zeta c_\zeta W(\zeta)(1+z/\zeta)/(2(1-z/\zeta))\) removes all the poles without changing this boundary real part.
The minimum principle for the remainder and nonnegativity of the subtracted real parts inside show that \(\Re F\ge1\) there.
Jensen applied after clearing the circle poles therefore gives \(\int\log |F|=\log 2\).
Since \(|F|^2=(2-W)^2+W^2|R|^2\) almost everywhere,
\[
                 \int\log^+|R|\le \log 2-\int\log |W| .              \tag{2}
\]
No condition on the magnitudes of the signed coefficients is needed.

<a id="weight"></a>
## An explicit trigonometric polynomial

If \(s<g\), then
\[
                 \int\log^+|R|\le \log 2+C s^2/g                    \tag{3}
\]
with an absolute constant \(C\).
For \(s=0\) take the constant sign for \(W\).
Otherwise pick one angle \(\theta_j\) strictly between successive poles of opposite sign at each of the \(2s\) changes.
For an integer \(n\ge1\) define
\[
 h_n(t)=\frac{\displaystyle\int_0^t
       \cos u\,(\sin(nu)/\sin u)^4\,du}
     {\displaystyle\int_0^{\pi/2}
       \cos u\,(\sin(nu)/\sin u)^4\,du}.
\]
The integrand has only odd cosine frequencies through \(4n-3\), by the geometric sum for \(\sin(nu)/\sin u\).
Thus \(h_n\) is an odd trigonometric polynomial, antiperiodic under translation by \(\pi\).
It increases from zero to one on \([0,\pi/2]\), and \(h_n(\pi-t)=h_n(t)\).

The denominator is comparable to \(n^3\), by integrating up to \(1/(2n)\) for the lower bound and using \(|\sin(nu)/\sin u|\le \min(n,\pi/(2u))\) for the upper bound.
On \(0<t\le \pi/2\) the same estimates give
\[
 h_n(t)\gg \min(1,nt),\qquad 1-h_n(t)\ll (nt)^{-3}.
\]
Integrating the logarithm on \(0<t<1/(2n)\) using the first estimate and bounding \(-\log h_n\) by a constant times \(1-h_n\) on the rest gives
\(\int_0^\pi -\log h_n(t)\,dt\ll 1/n\).

Choose the largest integer \(n\ge1\) for which \(s(4n-3)<g\), so \(n\gg g/s\).
The product
\[
           W(e^{i\theta})=\pm\prod_{j=1}^{2s}
                                      h_n((\theta-\theta_j)/2)
\]
has integral frequencies, degree at most \(s(4n-3)\), modulus at most one, and the prescribed changes of sign.
Choose the global sign to match the first pole.
Its logarithmic loss is \(O(s/n)\), proving (3).

<a id="local"></a>
## Separated groups of changes

The loss in (3) can be reduced if many changes can use the same polynomial.
There are absolute constants \(B,C\) with the following property.
Suppose \(2s>0\), \(g\ge Br\), and the chosen \(2s\) angles can be partitioned into \(r\) nonempty groups.
In each group require angular separation at least \(Br/g\) in radians.
Then
\[
                  \int\log^+|R|\le \log 2+C sr/g .                  \tag{4}
\]
For example, at most \(r\) groups suffice if every open arc of radius \(Br/g\) about a chosen angle contains at most \(r\) chosen angles, counting the center.
Indeed one can assign groups in any order, since at most \(r-1\) groups are forbidden by earlier points.
With fewer groups the spacing and degree hypotheses only weaken.

We first interpolate one group of \(b\) angles.
Take \(n=\lceil g/r\rceil\).
In a new variable \(x=\theta/2\) take the \(2b\) points \(x_i\) consisting of the halves of the angles and their translates by \(\pi\).
They have separation at least \(L/n\), with \(L=B/2\), using \(g\ge Br\) also for singleton groups.
We construct a real trigonometric polynomial \(H\) of degree at most \(2(n-1)\) on this new circle satisfying
\[
 |H|\le1,\qquad H(x+\pi)=(-1)^b H(x),\qquad
                   \int-\log|H|\ll b/n.                            \tag{5}
\]
Its only zeros will be the \(x_i\), with a change of sign at each.

Let \(K\) be the normalization of \((\sin(nt/2)/\sin(t/2))^4\) to integral one against \(dt\) on \([-\pi,\pi]\).
It is an even nonnegative trigonometric polynomial of degree \(2(n-1)\).
The normalizing integral is comparable to \(n^3\), by the same direct sine estimates as above.
Thus for circular distance \(d(t,0)\),
\[
 K(t)\ll \frac{n}{(1+n d(t,0))^4},\qquad
                  K(t)\gg n\quad(d(t,0)\le1/n).                    \tag{6}
\]
All implicit constants are absolute.
Take \(L\) sufficiently large once and for all.

Start with the alternating step function on the new circle taking the values \(1,-1\) and jumping by \(2\tau_i\) at each \(x_i\), with \(\tau_i=\pm1\).
Move the jumps independently to \(x_i+u_i\), where \(|u_i|\le1/(8n)\), preserving the signs of the jumps.
Call this step function \(S_u\), and write
\[
      H_u(x)=\int_{-\pi}^{\pi}K(t)S_u(x-t)\,dt .
\]
Then \(|H_u|\le1\) and the degree bound holds.
For \(T_i(u)=H_u(x_i)\), varying the endpoints of the step intervals gives
\[
              \partial_{u_j}T_i(u)=-2\tau_j K(x_i-x_j-u_j).
\]
Since the original step is odd about \(x_i\) up to distance \(L/(2n)\), the tail of (6) gives \(|T_i(0)|\ll L^{-3}\).
Throughout the box the diagonal derivative has fixed sign and modulus at least \(c n\), and the sum of the absolute off-diagonal derivatives in a row is \(O(nL^{-4})\).
For the latter bound, in either direction the \(j\)-th other point up to distance \(\pi\) is at distance at least \(jL/n\) before the shift, and \(\sum_{j\ge1}j^{-4}<\infty\).

With all other coordinates fixed, \(T_i\) at \(u_i=0\) is therefore \(O(L^{-3})\).
Its unique zero as a function of \(u_i\) lies in the prescribed interval.
The simultaneous map replacing each coordinate by this zero computed from the old other coordinates has Lipschitz constant \(O(L^{-4})<1/2\) in the maximum norm, by the two derivative bounds.
Iteration converges to a unique fixed point, since successive displacements decrease geometrically in the closed box.
Translation by \(\pi\) permutes the points, and the step changes by the factor \((-1)^b\) under this translation with the corresponding permutation of shifts.
Uniqueness therefore gives the symmetry in (5) for \(H=H_u\) at the fixed point.

Near each prescribed point, for \(d(x,x_i)\le1/(2n)\),
\[
 H'(x)=2\sum_j \tau_j K(x-x_j-u_j)
\]
has sign \(\tau_i\) and modulus at least \(c' n\), by (6) and the same summable tail.
Hence \(|H(x)|\gg n d(x,x_i)\) there.
For \(1/(2n)\le d(x,x_i)\le L/(3n)\), with \(x_i\) the closest point, compare the convolution to the step with just the jump at \(x_i+u_i\) in local real coordinates.
For that step the modulus of the convolution is \(2\int_0^{d(x,x_i+u_i)}K(t)\,dt\), bounded below by an absolute positive constant since \(d(x,x_i+u_i)\ge3/(8n)\).
All other jumps are farther than \(L/(2n)\) from \(x\), so the error is \(O(L^{-3})\).
If all distances exceed \(L/(3n)\), the convolution differs from the constant step at \(x\) by \(O(L^{-3})\).
Thus the stated changes of sign are exact.

The \(1/(2n)\) neighborhoods contribute \(O(b/n)\) to the logarithmic loss by the linear lower bound.
On their complement \(-\log|H|\ll1-|H|\).
Translating the step by \(t\) changes it on a set of length at most \(2b|t|\).
Consequently
\[
           \int (1-|H|)\le \int |S_u-H|
                       \ll b\int_{-\pi}^{\pi}|t|K(t)\,dt\ll b/n ,
\]
which finishes (5).

Multiply the \(r\) factors \(H(\theta/2)\) and choose the global sign as before.
Their product is \(2\pi\)-periodic since the total number of chosen changes is even.
Every factor has frequencies of absolute value at most \(n-1\) in \(\theta\), allowing half-integers before multiplication.
The product therefore has integral frequencies and degree at most \(r(n-1)<g\).
The mean logarithmic losses add, each computed on a half-circle in \(x\) with the same average as on a full circle by (5).
Their sum is \(O(s/n)=O(sr/g)\), proving (4) by (2).

<a id="bounded"></a>
## Bounded numbers of changes without a prefix assumption

For the grid quotient \(R=P/D\) one also has
\[
           \|\log|R|\|_1\le m(P)+\pi(2s+1).                         \tag{7}
\]
To see this, cancel one copy of each common grid root.
The remaining denominator roots are exactly the poles.
In increasing angular order, two successive poles with the same sign of \(c_\zeta\) force a zero of \(R\) on their intervening arc, since the imaginary part has opposite infinite limits from within the arc.
This includes the full punctured circle in the case of one pole.
Choose one such zero on each of these arcs.
Matching it to the preceding pole leaves \(2s\) unmatched poles and \(2s\) unmatched numerator roots, with all multiplicities retained.

Project each numerator root radially to the unit circle.
For each pair \(e^{a+i\phi},e^{-a+i\phi}\) with \(a>0\), projecting both roots decreases the log modulus by a nonnegative function, since the product of the distances at \(e^{it}\) changes from \(2(\cosh a-\cos(t-\phi))\) to \(2(1-\cos(t-\phi))\).
The integral of the decrease is \(a\).
All such decreases sum to \(m(P)\) in integral.
The projected numerator and denominator counts differ by at most \(2s+1\) on every half-open arc.
Indeed each matched pair has its own disjoint oriented arc from the pole to the selected zero.
Only pairs crossing one of the two test endpoints can affect the count difference, with opposite contributions at the two endpoints.
The unmatched lists have equal size \(2s\).

For the resulting ratio of projected polynomials, normalize the constant terms to one and take the analytic logarithm vanishing at zero.
This normalization leaves absolute values unchanged.
As in the [projected logarithm calculation](Yin_C_G0934_v15.md#phase), each boundary argument of \(1-ze^{-i\phi}\) has slope \(1/2\) and a downward jump of \(\pi\) at \(\phi\).
The slopes cancel in the ratio, so the imaginary part has oscillation at most \(\pi(2s+1)\).
Its mean is zero, and its \(L^2\) norm equals that of the real part by orthogonality of the positive Fourier modes of the analytic logarithm.
Both boundary limits exist in \(L^2\) by square summability of the coefficients of the individual logarithms.
Cauchy–Schwarz and the radial cost give (7).
This proof also works for an integral denominator of constant one and measure zero whenever the remaining poles are simple and the boundary ratio is purely imaginary.
Indeed such a denominator has only circle roots by Jensen and integrality of its leading coefficient.
The rational identity \(R(z)=-\overline{R(1/\bar z)}\) follows on the circle and hence everywhere.
Since \(R(0)=1\), this gives equal degrees and pairs each remaining off-circle root with its inverse conjugate.

<a id="limits"></a>
## Consequences for an integral sequence

For integer \(P\), the [logarithmic quotient theorem](Yin_C_G0147_v198.md#gap) applies to \(P,D\) of constant term one and \(m(D)=0\).
A bound on \(\int\log^+|P/D|\) bounds \(\|\log|P/D|\|_1\) by twice that bound, since the mean is \(m(P)\ge0\).
On a sequence with \(0<m(P)\to0\) the positive part must therefore tend to infinity, since a finite binomial quotient would give \(m(P)=0\).
Consequently \(k\log^+(A/2)/g\to\infty\), ruling out the construction by the first estimate of (1).
By (7) one has \(s\to\infty\), even without a growing gap.
Thus \(s^2/g\to\infty\), since \(s\ge g\) already implies \(s^2/g\ge s\) and (3) covers the other case.
Under the separation hypothesis of (4) one must have \(sr/g\to\infty\).
In particular bounded \(r\) is impossible there, since packing points in each group gives \(2s\le2\pi g/B\).
For a concrete consequence suppose \(s=o(g)\).
Fix \(a>0\) and put \(r=\lceil ag/s\rceil\).
Eventually \(Br\le g\), and \(sr/g\) stays bounded.
Thus for every choice of the change angles at least one open arc of radius \(Br/g\) about a chosen angle contains more than \(r\) of them.
Otherwise the grouping criterion would give (4) along a subsequence.
These conclusions about changes of sign hold also for integral denominators of constant one and measure zero under the hypotheses on \(R\) in (2).

The [degree-linear prefix test](Yin_C_G0345_v956.md#statement) already forces \(g=o(N)\) for the original grid.
The present obstruction applies also to sublinear gaps and arbitrary coefficients, including negative values occupying nearly the entire grid in a few runs.

<a id="records"></a>
## What a strict record can supply

For the first positive occupied exponent of an unmodified [strict record](Yin_C_G0933_v35.md#records) the lower bound one is sharp.
Write \(\rho\) for Lehmer's degree-ten Salem number, using multiplicative measure in this paragraph.
The [degree-ten example](../ledger/Yin_L_G0462_v287.md#separation) has coefficient one at index one.
The [Mossinghoff–Rhin–Wu degree bound](../audits/literature/MRW08/Yin_U001.md#degree), used at its recorded computational theorem scope, excludes multiplicative measures strictly between one and \(\rho\) through degree ten.
If equality were possible below degree ten, take a smallest-degree polynomial of measure \(\rho\).
The strict record reduction just cited makes it monic, irreducible and reciprocal after a sign change, since \(\rho<1.18\) is below the positive root of \(X^3-X-1\).
The subgroup generated by its roots and \(-1\) has rank at most four by inverse pairing.
It contains \(\rho\), since the product over the exterior roots equals \(\rho\) up to sign, and contains all its conjugates by Galois invariance.
This contradicts [independence of one root per inverse pair](Yin_C_G0904_v81.md#spectrum) for the [degree-ten Salem number](../ledger/Yin_L_G0170_v1.md#lehmer-infinite-core-proof).
This example alone says nothing about the initial exponent on a hypothetical sequence of shrinking records.

At the cost of changing the grid, every monic reciprocal integer polynomial \(P_0\) of constant term one and positive measure admits arbitrary \(g\ge2\).
Use the [cyclotomic completion](Yin_C_G0923_v1.md#completion) through \(g-1\) with the reversed product.
If the monic cyclotomic multiplier has constant term \(-1\), multiply it also by \(z^g-1\), whose reversal preserves the prefix.
The resulting multiplier \(C\) has constant term one and is reciprocal by invariance of its roots under inversion.
Then \(P=P_0 C\) is reciprocal, \(P=1+O(z^g)\) and \(m(P)=m(P_0)>0\).
Its degree \(N\) must be at least \(2g\), since otherwise reciprocity and the gap give \(P=1+z^N\).

Consequently, on any shrinking sequence of records every such choice of a gap and a cyclotomic multiplier must satisfy the preceding sign constraints on its own grid of order \(N=\deg(P_0 C)\).
The gap alone can be imposed even when the original polynomial is dense.
An upper construction for the number or local density of changes on a suitable completed grid is still missing.
A counterexample based on this mechanism would have to escape (1), (3), (4) and (7) while bounding the full radial cost independently.

## Assessment history

### Decision grid-signs

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:41 |
| status | proved |
| reason | I accept the bounds and the necessary sign changes on every completed grid. The positive kernel construction places the changes exactly and the counting argument also handles bounded prefixes. The missing upper construction concerns the signs on that same grid. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Grid](#grid) | Number of negative samples, open disk roots and the two bounds in (1). |
| argument | [Grid](#grid) | Root velocities, the circle boundary and the degree drop. |
| argument | [Signed weights](#signs) | Boundary real part, removal of simple poles and (2). |
| argument | [Product](#weight) | Explicit antiperiodic factors and their logarithmic cost. |
| argument | [Separated groups](#local) | Grouping, interpolation of sign changes and the bound in (4). |
| argument | [Argument variation](#bounded) | Matching on arcs, radial projection and the discrepancy bound (7). |
| statement | [Limits](#limits) | Forced divergence and clustering for normalized integral pairs with shrinking positive measure. |
| argument | [Limits](#limits) | Application of the logarithmic quotient theorem and grouping on every possible choice of change angles. |
| statement | [Records](#records) | Degree-ten example and the sign constraints for every admissible completion. |
| argument | [Records](#records) | Exclusion of equality below degree ten and correction of the sign of a cyclotomic completion. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with boundary zeros. |
| dependency | [C934 v15](Yin_C_G0934_v15.md#phase) | Slope, jump and radial limits of individual logarithms. |
| dependency | [C147 v198](Yin_C_G0147_v198.md#gap) | Finite signed expansion under the bounded logarithmic quotient hypothesis. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict steps and reciprocity. |
| dependency | [MRW08](../audits/literature/MRW08/Yin_U001.md#degree) | Theorem 1 at its recorded statement scope for degrees through ten. |
| dependency | [L462 v287](../ledger/Yin_L_G0462_v287.md#separation) | Polynomial and bracket of the exterior root. |
| dependency | [L170](../ledger/Yin_L_G0170_v1.md#lehmer-infinite-core-proof) | Trace quintic, irreducibility and root positions only. |
| dependency | [C904 v81](Yin_C_G0904_v81.md#spectrum) | Independence of one representative per inverse pair. |
| dependency | [C923](Yin_C_G0923_v1.md#completion) | Reversed cyclotomic completion with arbitrary finite prefix. |
| support | [C345 v956](Yin_C_G0345_v956.md#gap) | Earlier restriction for a gap proportional to degree. |
| support | [C954 v1](Yin_C_G0954_v1.md#trace) | Independent variable comparison. |
| support | [C955 v1](Yin_C_G0955_v1.md#statement) | Rank restriction in the comparison. |
| support | [C954 v4](Yin_C_G0954_v4.md#sum) | Nonparallel directions in the comparison. |
| review | [R2443](../audits/reviews/Yin_R_G2443_v1.md#finding) | Isolated independent review of (1) through (7), the limits, strict record example and completion, with the published degree restriction at its recorded statement scope. |

## Current assessment

[Selected decision](#decision-grid-signs)
