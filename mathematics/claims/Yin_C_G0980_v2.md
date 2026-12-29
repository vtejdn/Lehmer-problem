---
author: Yin
---

# The least Mahler measure of a summand in a reciprocal polynomial

<a id="minimum"></a>
## The inverse problem

For a polynomial \(T\) of degree at most \(j\) write \(R_jT=z^jT(1/z)\).
Call a real polynomial stable here if it has no zero in the closed unit disk.
Let \(P\) be a real monic polynomial of degree \(N\ge1\) satisfying \(R_NP=P\).
In particular \(P(0)=1\).
Use the [total Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(M\), its natural logarithm \(m\) and cost \(\operatorname{arcosh} M(Q)\) for a summand \(Q\).
The inverse problem has the exact value
\[
   \min_{\substack{Q\in\mathbb R[z],\ \deg Q<N\\ Q+R_NQ=P}}
        M(Q)=\cosh m(P).                                             \tag{1}
\]
If \(m(P)>0\) the minimizing \(Q\) is unique, including when \(P\) has multiple roots on the circle.
For rational \(P\) the infimum over rational \(Q\) is the same.
If in addition \(m(P)>0\) and \(P\) has at least one circle root and no multiple circle root, a [stronger realization](#rational) prescribes any rational value strictly above the minimum.
It also factors the summand into two rational polynomials having all their roots strictly inside and strictly outside the circle, respectively.

On 29 December 2026 UTC I investigated in draft D199 the [stable polynomial construction](Yin_C_G0980_v1.md#construction) as a research delegate for Sheng Yin in [S58](../strategies/Yin_S_G0058.md#stable) under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
The [arithmetic formulation](#gap) below applies to the full Lehmer problem.

<a id="bound"></a>
## Separating the two sides of the unit circle

Take any \(Q\) as in (1), so \(Q(0)=1\).
Write \(Q=CHA\) with all three constant terms one, using all its circle roots in \(C\), all its open disk roots in \(H\) and the remaining roots in \(A\).
Write \(b=\deg C\), \(k=\deg H\), \(n=N-b-k\), and \(R_b C=\delta C\) with \(\delta=\pm1\), using conjugation on the circle.
Then \(\deg A<n\) and
\[
                P/C=HA+\delta(R_kH)(R_nA).
\]
If \(k=0\), the maximum modulus principle applied to \((R_nA)/A\), which vanishes at zero and has modulus one on the circle, excludes any disk root of \(P\).
Here \(M(Q)=1=\cosh m(P)\).

Suppose \(k>0\), put \(h=[z^k]H\), and let \(\lambda=|h|=M(Q)>1\), \(\sigma=-\operatorname{sgn} h\), \(\tau=\operatorname{arcosh}\lambda\).
The polynomial
\[
 B=\frac{H-hR_k H}{1-h^2}
 \quad\text{satisfies}\quad
 B(0)=1,\qquad \deg B<k,\qquad H=B-\sigma\lambda R_k B.              \tag{2}
\]
It is stable since \(R_kH\) is stable and \(H/(R_kH)\) has modulus at most one throughout the closed disk.
Conversely any stable \(B\) with these degree and constant term conditions gives a polynomial \(H\) with all \(k\) roots in the disk.
Indeed \((R_k H)/B=(R_kB)/B-\sigma\lambda\) has no zero on the closed disk because \(|(R_k B)/B|\le1\) there.

Set \(u=\sigma(R_kB)/B\), \(v=\sigma\delta(R_nA)/A\).
Both vanish at zero, have modulus one on the circle and are analytic on a neighborhood of the closed disk.
Then
\[
 S=\frac{P}{CBA}=1-\lambda(u+v)+uv .
\]
Expanding both squares on the circle gives
\[
 \left|e^\tau(1-e^{-\tau}u)(1-e^{-\tau}v)\right|^2-|S|^2
                         =(\lambda^2-1)|u-v|^2.                       \tag{3}
\]
The two factors in parentheses have no zeros in the closed disk and have constant term one.
Taking logarithmic means by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives \(m(P)\le\tau\), with equality exactly when \(u=v\).
Indeed a strict inequality in the squared moduli at one point gives strict inequality on an arc, and the zeros of \(S\) have integrable logarithms.
Thus \(M(Q)\ge\cosh m(P)\).

<a id="equality"></a>
## The minimizing summand

Suppose \(m(P)=\mu>0\).
Let \(C_0\) and \(G\) have constant term one and contain respectively the circle roots and open disk roots of \(P\), with multiplicity.
Write \(d=\deg G\), \(g=[z^d]G\).
By reciprocity
\[
     P=C_0G(R_dG)/g,\qquad R_{N-2d}C_0=C_0,\qquad |g|=e^\mu .
\]
Apply (2) to \(G\), with \(g\) in place of \(h\), to obtain \(B_0\).
Put \(\lambda_0=\cosh\mu\) and \(\sigma_0=-\operatorname{sgn}g\).
Since \(G=B_0+gR_d B_0\), expansion gives
\[
   Q_0=C_0B_0(B_0-\sigma_0\lambda_0 R_dB_0),\qquad
   Q_0+R_N Q_0=P,\qquad M(Q_0)=\lambda_0.                             \tag{4}
\]
The last equality uses the converse in (2) and stability of \(B_0\).

If \(M(Q)=\cosh m(P)\), evaluation of \(u=v\) at one gives \(\delta=1\).
The fractions \((R_kB)/B\) and \((R_nA)/A\) are reduced because each numerator has all its roots in the disk while each denominator is stable.
Equality therefore gives \(B=A\) by normalization and \(k=n\) by the numerator degrees.
Now \(S=(1-e^\tau u)(1-e^{-\tau}u)\) has no circle zero, whence \(C=C_0\).
Its first factor supplies all the disk roots, so \(G=B-\sigma e^\tau R_kB\), which recovers \(B=B_0\) and \(Q=Q_0\).

If \(m(P)=0\), every root \(\xi\) of \(P\) lies on the circle.
In this case \(Q=P-zP'/N\) has degree less than \(N\) and \(Q+R_NQ=P\) by differentiation of reciprocity.
The quotient \(Q/P\) is the average of \(1/(1-z/\xi)\) over the roots with multiplicity.
Its real part is positive in the disk, so \(M(Q)=1\).
This completes (1).
For rational \(P\) the affine equations in (1) have rational coefficients, so rational solutions are dense in the real solution space.
Continuity of \(M(Q)=M(R_NQ)\) follows from continuity of the multiset of roots of the monic degree \(N\) polynomial \(R_NQ\).

<a id="crossing"></a>
## Counting disk roots by signs

Use the [signed crossing argument](Yin_C_G0961_v1.md#crossings) for arbitrary real \(Q\) with \(Q+R_NQ=P\) and \(\deg Q<N\).
Suppose \(Q(\xi)\ne0\) at every circle root \(\xi\) of \(P\).
Then \(Q\) has no circle zero since a circle zero of \(Q\) also annihilates \(R_NQ\).
If \(K\) counts its disk roots, the map \(W=(R_NQ)/Q\) on the circle has winding number \(N-2K\), by counting numerator and denominator roots including the zeros at zero.
Near each circle root \(\xi\) of multiplicity \(j\), write
\[
 W(\xi e^{it})=-\exp\!\left(i(a_\xi t^j+O(t^{j+1}))\right),\qquad
 \frac1{a_\xi}=\frac{Q(\xi)}{i(i\xi)^jP^{(j)}(\xi)/j!}.             \tag{5}
\]
The second formula follows by expanding \(1+W=P/Q\), and \(a_\xi\) is real and nonzero.
Counting the signed preimages of a nearby regular value gives
\[
   N-2K=\sum_{\xi} s_\xi,\qquad
   s_\xi=\begin{cases}\operatorname{sgn}a_\xi&j\ \text{odd},\\
                      0&j\ \text{even}.
          \end{cases}                                                \tag{6}
\]
An odd crossing contributes its orientation and an even contact contributes zero.
In particular \(K\ge d\), where \(d\) counts the disk roots of \(P\).
Equality holds exactly when every circle root is simple and
\[
                   -Q(\xi)/(\xi P'(\xi))>0 .                         \tag{7}
\]
This condition, including nonvanishing at circle roots, is equivalent to the existence of a rational \(L\ge0\) with
\[
        L|P(z)|^2-\Re\!\left(zP'(z)\overline{Q(z)}\right)>0
                     \quad (|z|=1).                                 \tag{8}
\]
Indeed at a simple circle root the second term with its minus sign is the left side of (7) times \(|P'(\xi)|^2\).
A multiple root makes (8) impossible.
Under (7) the strict positivity extends to neighborhoods of the roots, and one sufficiently large \(L\) works on the compact remainder.

<a id="rational"></a>
## Prescribing the measure with rational factors

Suppose \(m(P)>0\), \(N=2d+c\), and all \(c\ge1\) circle roots of \(P\) are simple.
For every \(\lambda>\cosh m(P)\) there exist stable real polynomials \(A,B\) with constant terms one, \(\deg A<N-d\), \(\deg B<d\), and a sign \(\sigma\) such that
\[
  H=B-\sigma\lambda R_dB,\qquad Q=HA,\qquad P=Q+R_NQ,\qquad
  M(Q)=\lambda .                                                      \tag{9}
\]
They satisfy (7).
When \(P\) and \(\lambda\) are rational, both \(A\) and \(B\) can be taken rational.
If \(c\ge3\), one can also require \(\deg A=N-d-1\) and \(\deg B=d-1\).
The sign is forced by \(P(1)=2(1-\sigma\lambda)A(1)B(1)\), since both stable factors are positive at one.
The strict threshold is necessary because \(Q_0\) in (4) has circle roots.

To prove existence, consider the ray
\[
              Q_t=(1-t)Q_0+t(P-zP'/N),\qquad t>0 .
\]
Each polynomial satisfies the affine equations in (1).
At every circle root \(\xi\) the left side of (7) equals \(t/N\), so \(Q_t\) has no circle root and exactly \(d\) disk roots.
The ray is nonconstant because at least one such \(\xi\) exists and \(P'(\xi)\ne0\).
Its measure tends to infinity as \(t\to\infty\), since some coefficient is unbounded while every coefficient of \(R_NQ_t\) is at most \(2^N M(Q_t)\) in absolute value by expansion in the roots.
Continuity from \(t=0\) now gives a summand of any prescribed measure \(\lambda>\lambda_0\).
Factoring it as in (2) gives (9).

To retain the prescribed \(\lambda\) over the rationals, fix \(H(0)=1\) and its leading coefficient \(h=-\sigma\lambda\).
With \(H\) temporarily fixed, the linear map
\[
       T_H(A)=HA+(R_d H)(R_{N-d}A),\qquad \deg A<N-d,
\]
is onto the real space of polynomials fixed by \(R_N\).
In fact \(H\) and \(R_dH\) are coprime by separation of their roots.
Consequently every kernel element has the form \(A=(R_dH)U\) with \(\deg U<c\), \(R_cU=-U\), and hence \(U(0)=0\).
Conversely all these choices work.
This kernel has dimension \(\lfloor(c-1)/2\rfloor\), giving rank \(\lfloor N/2\rfloor+1\) as required.

A maximal nonsingular minor thus stays nonsingular under sufficiently small perturbations of the intermediate coefficients of \(H\).
Approximate them and the free coordinates of \(A\) by rational numbers and solve the remaining equations using the minor.
The resulting \(A\) is rational, arbitrarily close to the original one and has constant term one by \(T_H(A)(0)=1\).
All roots of \(H\) stay in the disk and \(A\) stays stable, since the original strict conditions persist under small perturbations.
Formula (2) now gives rational \(B\) with the same \(\lambda\).
Equation (6) gives (7) again.
If \(d\ge2\), the additional condition \([z^{d-1}]B\ne0\) omits only the proper hyperplane \([z^{d-1}]H=h[z]H\) in the varying coefficients, since \(|h|>1\).
For \(d=1\) it already holds.
When \(c\ge3\), the kernel element \((R_dH)(z-z^{c-1})\) has degree \(N-d-1\), so an arbitrarily small adjustment ensures the asserted degree of \(A\) as well.

<a id="gap"></a>
## A test for the full Lehmer problem

The [infimum in the common contract](../tasks/Yin_T_G0002_v1.md#contract) is one if and only if for every integer \(r\ge1\) there are integers \(d\ge1\), \(N\ge2d+3\), a sign \(\sigma\), and rational stable \(B,A\) with constant terms one and degrees \(d-1,N-d-1\), respectively, for which
\[
 \lambda=1+1/r,\qquad Q=(B-\sigma\lambda R_dB)A,\qquad
                    P=Q+R_NQ\in\mathbb Z[z]
\]
satisfy (8).
Indeed by (2) the polynomial \(Q\) has exactly \(d\) disk roots.
Condition (8) and the count (6) force \(P\) to have exactly \(d\) disk roots as well.
Hence \(0<m(P)\le\operatorname{arcosh}(1+1/r)\) by (1).

Conversely, from an arbitrarily small positive total logarithmic measure one can select an irreducible integer factor \(f\) of positive measure less than \(\tfrac12\operatorname{arcosh}(1+1/r)\) and less than \(\log 2\), by multiplicativity.
Changing sign makes \(f\) monic, and \(|f(0)|=1\) since \(f\) cannot be a multiple of \(z\) and \(M(f)\ge|f(0)|\).
Put \(j=\deg f\).
If \(R_j f=f\), take \(P_1=f\).
Otherwise take \(P_1=(f\cdot R_j f)/f(0)\).
The case \(R_j f=-f\) would give \(f(1)=0\), contrary to irreducibility and positive measure.
Thus in the second case the two irreducible factors are distinct and have no circle root, since conjugation would give a shared root.
In either case \(P_1\) is monic reciprocal with simple circle roots and \(0<m(P_1)\le2m(f)\).
Multiplication by \((1+z)(1+z+z^2)\) supplies three additional simple circle roots disjoint from \(P_1\), preserving its measure.
Apply (9) to this product at the specified rational \(\lambda\).

The arithmetic difficulty is the existence of these integral outputs with the strict inequality (8).
The [integral seed approach](../strategies/Yin_S_G0042.md#mechanism) requires integrality of a summand to apply a lower bound to that summand.
In the rational realization (9) the least common denominator of \(Q\) is the product of those of \(H\) and \(A\), since clearing each denominator separately gives primitive integral polynomials by the constant terms, and the product stays primitive by reduction modulo each prime.
In particular \(r\) divides the denominator of \(Q\).
Thus the inverse representation preserves no bounded denominator as \(r\to\infty\).
The [rational Salem inverses](Yin_C_G0961_v1.md#rational) allow growing denominators at prescribed delays.
Here the prescribed quantity is the total measure of the summand, with no bound on the number of disk roots.

<a id="binomial"></a>
## The original binomial and arbitrary delays

For the [original construction](Yin_C_G0980_v1.md#construction), fix \(k,l\ge1\), \(k+l\le N\), \(\lambda>1\), and a real monic reciprocal target \(P\) as above.
The desired representation has
\[
   Q=(1-\lambda z^k)A,\qquad \deg A=N-k-l,\qquad
   A(0)=1,\qquad P=Q+R_NQ .
\]
Stability of \(A\) forces \(P(1)=2(1-\lambda)A(1)<0\) and at most \(k\) disk roots of \(P\) by (6).
In particular no choice of \(k,l\) works for the reciprocal example \(z^4+3z^2+1\), which has positive measure but no positive real root.
Equality in the cost bound \(m(P)\le\operatorname{arcosh}\lambda\) requires \(u=v\) in (3), which gives \(A=1\) and \(l=k\).

For arbitrary multiplicities a finite test uses only linear equalities and strict linear inequalities in the coefficients of \(A\) at fixed \(\lambda\).
Impose the displayed affine equations, splitting nonvanishing of the highest coefficient into two possible signs.
At every circle root impose one of the two strict signs on the real linear expression \(1/a_\xi\) in (5), using \(Q=(1-\lambda z^k)A\).
This expression is real on the affine space, by (5) when \(Q(\xi)\ne0\) and directly when it vanishes.
Keep exactly the sign choices with sum \(N-2k\) in (6).
These conditions are necessary and sufficient for stability of \(A\).
Indeed they exclude circle roots of \(Q\) and force precisely \(k\) disk roots, all accounted for by \(1-\lambda z^k\).
For rational data \(P,\lambda\), any feasible choice has a rational solution by density in the rational affine space.

For algebraic data \(P\), the admissible real \(\lambda>1\) at fixed \(k,l\) form a finite union of intervals and points with algebraic finite endpoints.
One can eliminate a coefficient at a time, splitting cases by the signs of its multipliers.
A nonzero equality gives substitution, and otherwise every lower bound must lie strictly below every upper bound.
Clearing denominators with the imposed signs leaves polynomial conditions in \(\lambda\) after the last coefficient.
Splitting at the real roots of the nonzero polynomials gives the asserted description and hence the exact infimum of the cost for that target whenever the set is nonempty.

<a id="one"></a>
## The exact range at \(k=l=1\)

In this case \(P(1)<0\) forces a positive real root in the disk.
The count (6) therefore requires one simple positive pair \(\alpha,\alpha^{-1}\), \(\alpha>1\), and all other roots simple on the circle.
Put \(x=(\alpha+\alpha^{-1})/2=\cosh m(P)\).
If \(N=2\), the unique choice is \(\lambda=x,\ A=1\).
Otherwise every \(\lambda>x\) works, with just the following exception.
If the circle roots constitute a single conjugation orbit with real part \(y\), omit
\[
                        \lambda=x+y+\sqrt{x^2+y^2-1}.                \tag{10}
\]
The cost has infimum \(m(P)\) in every case of this root pattern.

To prove this, use the [partial fraction weights](Yin_C_G0961_v1.md#moments) in the normalization
\[
 F_t(z)=\frac{1-tz}{1-2tz+z^2},\qquad
 \frac QP=\left(1-\sum_y w_y\right)F_x+\sum_y w_yF_y .             \tag{11}
\]
Here \(y\) runs through the distinct real parts of the circle roots, using \(F_{-1}=1/(1+z)\) for a singleton.
Indeed \((Q/P)(z)+(Q/P)(1/z)=1\) pairs equal weights in the partial fractions \(1/(1-z/\xi)\) at inverse roots.
The weights sum to one by evaluation at zero, and each \(F_t\) averages the two fractions for the corresponding pair.
Conversely (11) gives a polynomial \(Q\) of degree less than \(N\) satisfying the affine constraints in (1).
The strict signs (7) are exactly \(w_y>0\), since each individual weight equals \(-Q(\xi)/(\xi P'(\xi))\).

Set \(s=1/\lambda\in(0,1)\).
The condition \(Q(s)=0\), obtained by multiplying (11) by \(P\) before evaluation, is
\[
       \sum_y\frac{w_y(x-y)}{1-2ys+s^2}
                      =\frac{1-xs}{s(1-s^2)}.                       \tag{12}
\]
This follows by subtracting \(F_y\) from \(F_x\) and remains valid at \(s=\alpha^{-1}\).
Positive solutions exist exactly when \(\lambda>x\).
Then \(Q\) has just one disk root by (6), so dividing by \(1-\lambda z\) leaves a stable factor.
To have delay one it remains to avoid
\[
                 [z^{N-1}]Q=-x+\sum_y w_y(x-y)=0,
\]
as follows by taking the leading term at infinity in (11).
If at least two distinct \(y\) occur, the denominators on the left of (12) are distinct, so the positive solutions allow this last sum to vary.
For one \(y\), vanishing is equivalent by (12) to
\(\lambda^2-2(x+y)\lambda+1+2xy=0\).
Only the root in (10) is greater than \(x\).
Thus the original degree condition removes exactly the displayed exception, and approaching \(x\) from above realizes the asserted infimum.

## Assessment history

### Decision minimum

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:56 |
| status | proved |
| reason | I accept the exact minimum and equality case, prescribed costs over the rationals, the equivalence for all positive integers and the fixed delay tests. The equivalence leaves the existence question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Minimum](#minimum) | Real monic reciprocal targets of every positive degree, uniqueness at positive measure rational infimum, the full equivalence and all other statements through (12). |
| argument | [Bound](#bound) | Both root-count cases, stability transform, identity (3) and equality of logarithmic means. |
| argument | [Equality](#equality) | Construction, uniqueness with multiplicities, zero logarithmic measure and density. |
| argument | [Crossing](#crossing) | Arbitrary contact orders, root count and strict positivity criterion (5)–(8). |
| argument | [Rational realization](#rational) | Every value above the minimum for \(m(P)>0\) with simple nonempty circle set, rational realization for rational data and exact degrees for at least three circle roots. |
| argument | [Gap test](#gap) | Both implications of the criterion quantified over all positive integers \(r\), the exact denominator product and divisibility by \(r\). |
| argument | [Binomial](#binomial) | Arbitrary positive delays, sign feasibility, equality, rational density and algebraic endpoints. |
| argument | [Delay one](#one) | Necessary root pattern, weights, exception and cost infimum, including degree two. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and root product with circle zeros. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and integrable boundary logarithms. |
| support | [Original construction](Yin_C_G0980_v1.md#construction) | Binomial reversal identity and cost convention only. |
| dependency | [Signed count](Yin_C_G0961_v1.md#crossings) | Local odd and even winding contributions adapted to a real summand. |
| dependency | [Moments](Yin_C_G0961_v1.md#moments) | Inversion symmetry and simple-pole weights. |
| support | [Salem inverses](Yin_C_G0961_v1.md#rational) | Comparison with rational constructions at every prescribed delay. |
| review | [R2683](../audits/reviews/Yin_R_G2683_v1.md#finding) | Independent review of (1)–(12), including the effect of padding, the denominator and the one exceptional parameter. |

## Current assessment

[Selected decision](#decision-minimum)
