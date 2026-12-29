---
author: Yin
---

# An order-independent coefficient bound counting odd multiplicities in the third fiber

<a id="question"></a>
## Can the third polynomial have an unrestricted square factor?

On 29 December 2026 UTC in draft D160 I investigated this question as a strategy delegate for Sheng Yin in [S54](../strategies/Yin_S_G0054.md#scales) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [gap for triples](Yin_C_G0345_v1031.md#statement) needs the entire measure after cancellation.
Here a large first coefficient will be automatic for two distinct sufficiently late dyadic powers.
This allows us to use just one scale, count zeros of the difference only at odd orders and ignore all leading coefficients in the cost.
This mechanism is pursued separately in [S55](../strategies/Yin_S_G0055.md#odd).
The construction for arbitrary shrinking records is open.

<a id="bound"></a>
## A derivative bound with three different counting rules

For a nonconstant complex rational function \(R\) with
\[
           R(z)=1+c z^b+O(z^{b+1}),\qquad b\ge1,\quad c\ne0,
\]
let \(\sigma(R)\) be the sum of \(\log(1/|a|)\) over the following points in \(0<|a|<1\), counting each point once.

* Include every zero and pole of \(R\).
* Include every zero of \(1-R\) of odd multiplicity.

Along any sequence,
\[
   \sigma(R)\longrightarrow0
      \quad\Longrightarrow\quad
      \limsup |c|\le L_0^2<81/4,\qquad
          L_0=\frac{\Gamma(1/4)^4}{4\pi^2}.                         \tag{1}
\]
The bound does not require integrality, reciprocity or a degree bound.
In particular we may have very high orders at the points in the first rule.
The power substitution \(R(z^k)\) preserves the cost and \(c\), by summing the weights of the \(k\) distinct preimages and preserving all their orders.
Thus we may arrange \(b\to\infty\).

Put \(F(z)=R(z^2)\).
Remove from the disk the points counted in \(\sigma(F)\), obtaining \(\Omega\), and let \(\mathcal B\) be the Blaschke product with one factor per removed point and positive constant term.
Use the density \(\lambda_{\mathbb D}(u)=2/(1-|u|^2)\) and its quotient on \(\Omega\).
By [the integrated metric estimate of C345 v915](Yin_C_G0345_v915.md#metric) and [the embedded disk comparison](Yin_C_G0345_v915.md#derivatives),
\[
 \begin{aligned}
 \Delta_\theta&=\int_0^1(\lambda_\Omega-\lambda_{\mathbb D})(r e^{i\theta})\,dr\ge0,
       &\int\Delta_\theta\,d\nu&\ll\sigma(F),\\
 |\mathcal B|\lambda_\Omega&\le\lambda_{\mathbb D},
       &\mathcal B(0)&=e^{-\sigma(F)} .
 \end{aligned}                                                       \tag{2}
\]
Here \(\nu\) is probability arclength and rays through missing points are discarded.
The cited estimates use just the finite set of removed points and their weights, with each point near the boundary as the cost tends to zero.
With no removed points take the identity covering and \(\mathcal B=1\).

Take a universal covering \(p:\mathbb D\to\Omega\) based at zero.
On this disk \(1-F\circ p\) has only even orders of vanishing, including order \(2b\) at zero.
It has a holomorphic square root, since continuation of the root around any closed path avoiding the zeros changes its sign by the parity of the sum of the enclosed orders weighted by winding numbers, and the root extends at every zero.
The root omits \(1,-1\), as \(F\) has no zeros on \(\Omega\).
Take the normalized universal covering \(\pi:\mathbb D\to\mathbb C\setminus\{1,-1\}\) with \(\pi(0)=0\), \(\pi'(0)>0\).
The change of variable \(t=(\pi-1)/(\pi+1)\) gives the [cover of the twice punctured plane](../audits/literature/KRS11/Yin_U001.md#cover) based at \(-1\).
Thus \(\pi'(0)=L_0\) by [Hempel's estimate and the equality case](../audits/literature/KRS11/Yin_U001.md#hempel), with \(L_0<9/2\) by [the beta integral bound](Yin_C_G0965_v4.md#three).
I use the covering, lifting and disk contraction facts at the scope of [C345 v915](Yin_C_G0345_v915.md#metric).

Lift the square root to a holomorphic disk self-map \(g\) with \(g(0)=0\).
For \(H=1-\pi^2=-4t/(1-t)^2\) we have
\[
    F\circ p=H\circ g,\qquad
    |g(u)|\le s^b,\qquad
    |g'(u)|\le b s^{b-1}+s^b/(1-s^2),\qquad s=|u|.                  \tag{3}
\]
Indeed \(g\) vanishes to order \(b\) and dividing by \(u^b\) gives a contraction by Schwarz's lemma.
Apply the disk derivative bound to that contraction.
Near zero, \(|H'(v)/H(v)|\le (2L_0^2+O(|v|))|v|\).
On the whole disk we have
\[
          |d\log H(v)|\ll e^{d_{\mathbb D}(0,v)}\,ds_{\mathbb D}(v).  \tag{4}
\]
In fact apply Hempel after centering at \(v\) to \(T=t,1-t\).
For each we obtain \(|d\log T|\le (L_0+|\log|T||)\,ds_{\mathbb D}\).
The logarithm of the parenthesis has derivative in absolute value at most one with respect to radial hyperbolic length wherever differentiable, so integrating gives (4).

<a id="mean"></a>
## Removing the dependence on the order of contact

For fixed \(L\ge1\) set \(r=e^{-L/b}\) and \(z=r e^{i\theta}\).
Let \(u\) be the endpoint of the lifted radial segment from zero to \(z\).
Then \(s=|u|\ge r\) by Schwarz's lemma on \(p\), and (2) gives
\[
   \log\frac{1+s}{1-s}\le \log\frac{1+r}{1-r}+\Delta_\theta,
   \qquad 1-s\ge(1-r)e^{-\Delta_\theta}.                             \tag{5}
\]
The key single-valued function is
\[
                J(z)=\frac{\mathcal B(z)F'(z)}{2b z^{2b-1}F(z)}.
\]
It is holomorphic throughout the disk since the logarithmic derivative has at worst simple poles.
Its constant term is \(c e^{-\sigma(F)}\).
By (3), (4), metric decrease and (2),
\[
   |J(z)|\ll \frac{\lambda_{\mathbb D}(z)}{2b r^{2b-1}}\,
                       \frac{1+s^b}{1-s^b},\qquad
   \log^+|J(z)|\ll_L 1+\Delta_\theta .                              \tag{6}
\]
For the second inequality use \(s^b\le \exp(-b(1-r)e^{-\Delta_\theta})\) and \(b(1-r)\to L\).

Choose \(\eta\downarrow0\) with \(\sigma(F)/\eta\to0\).
By (2) and (6) the integral of \(\log^+|J|\) on \(\Delta_\theta>\eta\) tends to zero at fixed \(L\).
On the remaining rays (5) gives \(b(s-r)=o(1)\) uniformly, so \(s^b=e^{-L+o(1)}\).
Take \(L\) sufficiently large for the estimate near zero just after (3).
Using \(1/|p'(u)|=\lambda_\Omega(z)/\lambda_{\mathbb D}(u)\), we obtain
\[
 |J(z)|\le
 (L_0^2+O(s^b))
 \left(\frac{s}{r}\right)^{2b-1}
 \frac{1-s^2}{1-r^2}
 \left(1+\frac{s}{b(1-s^2)}\right).
\]
The middle fraction is at most one, the power tends to one and \(b(1-s^2)\to2L\) uniformly there.
Apply the [mean inequality for the logarithm](../audits/literature/Hay59/Yin_U001.md#hay59-u001) to \(J\).
First taking the upper limit on the sequence gives
\[
        \limsup |c|\le (L_0^2+O(e^{-L}))(1+1/(2L)).
\]
Taking \(L\to\infty\) now proves (1).
Direct use of only the derivative of \(p\) at zero would raise that derivative to a growing power.

<a id="powers"></a>
## A sufficient construction using two levels

Take [strict records](Yin_C_G0933_v35.md#records) of positive total logarithmic measure \(\mu\to0\).
Eventually these are monic irreducible reciprocal polynomials \(P\) of even degree with constant one, and their powers preserve degree.
Write
\[
     U_t(z)=\prod_{P(\alpha)=0}(1-\alpha^{2^t} z).
\]
By [the full power formula](Yin_C_G0933_v8.md#powers) and [the dyadic congruence](Yin_C_G0858_v4.md#construction),
\[
      m(U_t)=2^t\mu,\qquad U_{t+1}\equiv U_t\pmod{2^{t+1}} .
\]
For \(t\ge4\) with \(2^t\mu\to0\), the nonconstant ratio \(R=U_{t+1}/U_t\) therefore has \(|c|\ge32\).
The zeros and poles cost at most \(3\cdot2^t\mu\) by Jensen's formula.
Consequently the distinct odd-order nonzero interior zeros of \(U_{t+1}-U_t\) have weight bounded below by an absolute positive constant eventually.

One may also take \(R=U_{t+1}Y/(U_t X)\) for any polynomials \(X,Y\) with constant one whose distinct interior zeros have total weight tending to zero.
Require that \(R\) be nonconstant and that its first differing coefficient have modulus at least 21.
For instance constant-one cyclotomic products congruent modulo 32 preserve these conditions by coprimality with the two different nontorsion orbits.
It suffices for the unrestricted gap to construct such \(t,X,Y\) on a subsequence of every shrinking record sequence with
\[
              U_t X-U_{t+1}Y=D Z^2                                  \tag{7}
\]
where the distinct nonzero interior roots of \(D\) have weight tending to zero.
Here the factors may have complex coefficients.
The square \(Z^2\) and the scalar in \(D\) are free, even if the degree or the logarithmic measure grows without bound.
Cancellation in the quotient cannot hurt, since it affects the parity test only at roots already counted in the two products.
This is a different cost from [the square remainder of S53](Yin_C_G0966_v1.md#statement), which charges the multiplier and the roots of the remainder with multiplicity.
The construction remains conjectural.

<a id="obstruction"></a>
## A local obstruction for every later dyadic pair

Consider the stronger question whether (7) holds with \(X,Y,D\) products of cyclotomic polynomials, monomials and nonzero rational scalars, and \(Z\in\mathbb Q[z]\).
No such identity exists at **any** \(t\ge4\) for [Lehmer's degree-ten example](Yin_C_G0933_v16.md#arithmetic)
\[
                 P=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1.
\]
There are no restrictions on the degrees, multiplicities or congruences of the auxiliary factors here.
This example tests the proposed construction on a fixed input of positive measure.
It does not refute an assertion restricted to a shrinking sequence.

Here are finite calculations for the obstruction at the prime \(p=863\).
All can be checked by polynomial multiplication and reduction modulo \(p^2\).
Starting with \(U_0=P\), use \(U_{j+1}(z^2)=U_j(z)U_j(-z)\) four times.
Then
\[
  U_4(z)=z^5 Q(z+z^{-1}),\qquad Q(T)=T^5-17T^4+51T^3-53T^2+18T-1,
\]
and modulo \(p\),
\[
 \begin{split}
 U_4(z)={}&(z-204)(z-55)(z^2-279z+41)(z^2-91z+421)\\
          &{}\cdot(z^2-611z+1)(z^2-503z+1).
 \end{split}                                                         \tag{8}
\]
All four quadratic discriminants raised to power 431 give \(-1\) modulo \(p\).
For \(a=503,611\) respectively, \(Q(a)/p\bmod p\) is \(375,103\) and \(Q'(a)\bmod p\) is \(100,425\).
Let \(T_1,T_2\) be the respective \(p\)-adic roots of \(Q\).
Thus \(T_1=183459,\ T_2=186156\bmod p^2\).

For clarity, these computations may all be made in the ring
\(\mathcal O=\mathbb Z_p[w]/(w^2-611w+1)\), with residue field of order \(p^2\).
A nonzero residue gives a unit by lifting its inverse with a geometric series.
Every nonzero element is \(p^j\) times a unit by its two coordinates, giving an additive valuation \(v(p)=1\) on the fraction field.
Each simple residual root lifts uniquely, since at step \(k\ge1\) replacing \(x\) by \(x+p^k h\) changes the polynomial value modulo \(p^{k+1}\) by \(p^k h\) times the derivative.
The two coordinates are complete, so these recursive lifts converge.
The quadratics in (8) split in the residue field, since any two nonsquares modulo \(p\) differ by a square factor.
Consequently all ten roots of \(U_4\) lift separately in \(\mathcal O\).

Choose \(x_i\) with \(x_i+x_i^{-1}=T_i\).
Reduction of powers by \(x_i^2=T_i x_i-1\) gives
\[
\begin{array}{c|c|c}
 i & x_i^9 \bmod p & x_i^{27}\bmod p^2\\ \hline
 1 &316+311x_1&1+p(321+160x_1)\\
 2 &857+702x_2&1+p(222+536x_2)
\end{array}
\]
so the two residue orders are 27 and \(v(x_i^{27}-1)=1\).
Set \(h=2^{t-4}\), \(y_i=x_i^h\), both roots of \(U_t\).
For any positive integer \(m\),
\[
 v(1-y_i^m)=
  \begin{cases}
  0&27\nmid m,\\
  1+v_p(m)&27\mid m .
  \end{cases}                                                       \tag{9}
\]
Indeed raising a unit congruent to one modulo \(p\) to a power prime to \(p\) preserves the valuation of its difference from one, and raising to \(p\) increases it by one, by the binomial theorem.
In particular \(y_i\) is not torsion.
By [cyclotomic factorization](../audits/literature/Bel17/Yin_U001.md#bel17-u001), induction over the divisors of \(m\) makes the two valuations identical for every cyclotomic polynomial, and hence for \(Y,D\).

On the other hand
\[
                   v(U_{t+1}(y_1))=1,\qquad v(U_{t+1}(y_2))=0.      \tag{10}
\]
To see this, the roots of \(U_{t+1}\) are \(u^{2h}\) with \(u\) running over the roots in (8) after lifting.
The residues 204 and 55 do not have a power of order 27 since 3 does not divide \(p-1\).
The roots of the first two quadratics have residual norms 41 and 421, neither of order a power of two in the group of order \(862=2\cdot431\).
Their \(2h\)-th powers therefore cannot have residual norm one as the \(y_i\) do.
For the remaining four residues the squaring map on the traces sends \(611\) to \(503\) and \(503\) to \(148\) modulo \(p\), by \(T\mapsto T^2-2\).
Raising to \(h\) permutes the group of 27th roots.
Thus only \(y_1\) matches a residual root, with one choice between \(x_2^{2h}\) and \(x_2^{-2h}\).
Replace \(x_2\) by its inverse if necessary so that \(x_1\equiv x_2^2\bmod p\).
Now
\[
               T_2^2-2-T_1\equiv 598p\pmod{p^2}.
\]
This trace difference is \((x_2^2-x_1)(1-1/(x_2^2x_1))\), whose second factor is a unit.
Raising the matching roots to the common power \(h\) preserves the valuation one, proving (10).

At \(y_i\) equation (7) gives \(-U_{t+1}(y_i)Y(y_i)=D(y_i)Z(y_i)^2\).
All these factors are nonzero.
The two valuations must agree modulo two after subtracting the equal contributions of \(Y,D\), contrary to (10).
The proof would still work if the exponent of \(U_{t+1}\) on the left were any positive odd integer.

<a id="test"></a>
## A next test beyond cyclotomic corrections

The distinct interior cost in (1) charges nothing for a nonmonic factor with all roots on the unit circle.
For example at \(t=4\) the factor
\[
                       D_0(z)=864(z^2+1)-503z
\]
has both roots on the circle, yet \(v(D_0(x_1))=1\) and \(v(D_0(x_2))=0\) by \(D_0(x_i)/x_i=864 T_i-503\).
Indeed \(864T_1-503\equiv715p\bmod p^2\).
It cancels the obstruction from (10) at these two tests.
This does not assert a global solution of (7).

In fact both tests at the roots can be met simultaneously on Salem inputs if we permit arbitrary rational polynomials whose roots are on the circle.
Write \(U_t=z^g A(z+z^{-1})\) and \(U_{t+1}=z^g B(z+z^{-1})\).
Suppose \(A,B\) are coprime monic polynomials in \(\mathbb Q[T]\) of degree \(g\) with simple roots, all in \((-2,2)\) except one root each at \(2<\beta<\gamma\) respectively.
These conditions hold for the positive powers of a Salem number with distinct power conjugates by the power formula and the unique exterior root.
Consider the more restrictive equation \(A U^2-B V^2=D_1 W^2\) in \(\mathbb Q[T]\), with \(W\) invertible modulo \(AB\).
It requires the residue conditions
\[
             D_1=-B H^2\bmod A,\qquad D_1=A K^2\bmod B.             \tag{11}
\]
Here \(H,K\) represent \(V/W,U/W\) in the respective quotients.
They suffice for the corresponding residue conditions after lifting to \(z\), with a monomial square adjustment whenever \(\deg D_1\equiv g\bmod2\).

Take a monic polynomial \(D_*\) with distinct roots inside \((-2,2)\) and signs \(-\operatorname{sgn} B\) at the roots of \(A\) and \(\operatorname{sgn} A\) at the roots of \(B\).
The two exterior signs are positive.
Reading the remaining nodes from right to left, insert a root in the interval before each sign change, using the portion below 2 for the first interval.
Additional distinct roots to the left of every node allow any sufficiently large degree, so take degree at least \(2g\) of the desired parity.
We can even put every root where \(AB>0\).
Indeed on an interval where \(AB<0\), the two prescribed signs at its ends are both the sign of \(A\) in that interval.

Interpolate real square roots of \(D_*/(-B)\) on the roots of \(A\) and of \(D_*/A\) on the roots of \(B\).
Approximate the two interpolating polynomials in coefficients by rational polynomials \(H,K\).
By the Chinese remainder identity for the coprime pair, the unique correction of degree below \(2g\) to \(D_*\) making (11) hold tends to zero as the approximation errors tend to zero.
Indeed the inverse of reduction on this finite-dimensional space is linear, and \(D_*\) may be chosen rational initially by using rational roots.
The corrected \(D_1\) is rational, has the required nonzero residues, and retains simple real roots in the chosen intervals by opposite signs at the ends of small disjoint neighborhoods of the old roots.
Thus the lifted \(D_1\) costs nothing in (1), even though the same test with cyclotomic products failed at 863.

A further condition to test is \(AB\) square modulo \(D_1\) for the actual pair \(U_4,U_5\) of the degree-ten input.
This is necessary in the trace equation after common cancellation when \(D_1\) is coprime to \(AB\) and squarefree.
At each root of \(D_1\), the first two coordinates must then be nonzero since otherwise the left side vanishes to order at least two while the right side has order one.
The sign choice above meets its real constraint.
Rational interpolation of \(H,K\) leaves this third square condition uncontrolled.
Even all three residue conditions would leave the location of the roots of the two multipliers and the large first coefficient to be achieved together.
The sign construction covers only the indicated Salem class.
The analytic implication applies to every strict record.

One tempting shortcut is the even and odd decomposition \(P(z)=E(z^2)+zO(z^2)\).
It gives \(U_1(z)=E(z)^2-zO(z)^2\) with two square factors of uncontrolled cost.
In (1) the zeros of the denominator \(E^2\) in \(U_1/E^2\) still count.
Allowing even poles for free as well would make (1) false.
For any integer \(n\ge1\) take
\[
               R(z)=\frac{(1+z)^{2n}(1-z)^{2n}}
                           {\big((1+z)^{2n}+(1-z)^{2n}\big)^2/4}.
\]
Its zeros are on the circle, all poles have even order, and \(1-R\) is the square of the ratio of the difference of the two powers to their sum.
The first coefficient of \(R-1\) is \(-4n^2\) at order two.
This excludes the relaxation that would make the elementary parity identity sufficient.

## Assessment history

### Decision odd

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:56 |
| status | proved |
| reason | I accept the order-independent bound and its applications because the lifted estimate controls the discarded angles and the two residue branches have different parities for every indicated power. The real-root interpolation is limited to the first two congruences. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#question) | Single-scale aim, distinct counting rules and open construction. |
| statement | [Coefficient](#bound) | Bound (1) with its consequences in the powers, obstruction and tests below. All rational functions and sequences in (1), substitutions, punctures, covering lifts and (2)–(4). |
| argument | [Mean](#mean) | Holomorphy, (5)–(6), exceptional rays, sharp central estimate and order of limits. |
| argument | [Powers](#powers) | Strict records, arbitrary varying admissible levels, corrections, odd-order weight and conditional implication (7). |
| argument | [Obstruction](#obstruction) | All finite arithmetic and every dyadic level from four onward, unrestricted corrections of the specified form and odd exponents. |
| argument | [Tests](#test) | Local correction, both congruences (11), sign construction, remaining necessary condition and even-pole counterexample. |
| dependency | [Punctures](Yin_C_G0345_v915.md#metric) | Disk normalization, covering inputs, slit estimate and integrated excess for arbitrary finite puncture sets of vanishing cost. |
| dependency | [Embedded disk](Yin_C_G0345_v915.md#derivatives) | Blaschke compensation of the density ratio only. |
| dependency | [Cover](../audits/literature/KRS11/Yin_U001.md#cover) | Ideal triangle for three omitted values. |
| dependency | [Hempel](../audits/literature/KRS11/Yin_U001.md#hempel) | Derivative, absolute logarithm and equality at minus one. |
| dependency | [Constant](Yin_C_G0965_v4.md#three) | Beta integral, series and strict rational bound on the covering constant. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros for the logarithmic mean and polynomial costs. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict minima, all-power preservation and equivalence of shrinking records to failure of the unrestricted gap. |
| dependency | [Full powers](Yin_C_G0933_v8.md#powers) | Reciprocal reversal, trace convention, irreducibility, degree and measure scaling. |
| dependency | [Dyadic congruence](Yin_C_G0858_v4.md#construction) | Digit gain, initial congruence and distinct orbits. |
| dependency | [Example](Yin_C_G0933_v16.md#arithmetic) | Polynomial, reciprocity, exterior root, positivity and preservation of degree. |
| dependency | [Cyclotomic factors](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Factorization over divisors for every positive exponent. |
| review | [R2620](../audits/reviews/Yin_R_G2620_v1.md#finding) | Isolated independent review including the dyadic application, complete recalculation at 863 and the scope of both residue conditions. |

## Current assessment

[Selected decision](#decision-odd)
