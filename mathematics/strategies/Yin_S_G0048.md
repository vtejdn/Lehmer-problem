---
author: Yin
---

# Joint height and sums of the exponents after cancellation

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Defer the supply of partners on selected factors and blocks after the dimension and completion tests until the integral upper estimate has a new source. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reconsider with control of the integral completion at its actual length or a new source of a partner on the record orbit. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [High multiplicity at a nontorsion zero of a rational function with cyclotomic poles](Yin_S_G0049.md#transfer) | Absorbed on 2026-12-30 UTC together with the cyclotomic-pole half-moment criterion, modular false-candidate exclusions, and polynomial contact-order bounds in C963v1 to v8. |

<a id="selected-poles"></a>
## Which subset of the original orbit needs a partner?

On 30 December 2026 UTC I resume the supply test at the [selection in C904 v310](../claims/Yin_C_G0904_v310.md#statement).
The reduction there uses earlier degrees and preserves one exact class of orders.
Write \(P\) for the record of degree \(d\), \(\Omega\) for its roots and \(\mu=m(P)>0\).
On a subsequence of every shrinking sequence satisfying (1) there, it would suffice to find a quotient with bounded joint height whose nonzero nontorsion poles are confined to \(\Omega\) and meet a growing number of inverse pairs.
The quotient may have coefficients in any number field.
The example with just one moving pole attains bounded height.
For a wider class of rational denominators, [C904 v311](../claims/Yin_C_G0904_v311.md#statement) only requires a specified proportion \(\rho\) of one orbit to be present.
It bounds the measure of the union of rational orbits that meet the poles, using \(e^{12H}+e^{8H}\log(1/\rho)\) at joint height \(H\).
This permits a quantitative test even when the height or the fraction of omitted points grows, provided the other surviving orbits also have small total measure.

Here is the arithmetic source I selected for the next test.
Let \(S\subseteq\Omega\) be nonempty and take a number field containing the roots.
For any integer \(a\ge2\), choose \(M\ge1\) such that \(\beta^M\equiv1\bmod a\) in the ring of integers for every \(\beta\in S\).
This is possible since all roots are units and the residue ring is finite.
For choices \(\epsilon_\beta=\pm1\), put
\[
  f_J=\frac{J(X)+\sum_{\beta\in S}\epsilon_\beta
              (\beta^M-1)/(a(X-\beta))}{X^M-1}.
\]
For any polynomial \(J\) with algebraic integer coefficients, the numerator of \(f_J\) over \(P(X)(X^M-1)\) has integral coefficients by monic division.
The residues at \(\beta\in S\) are \(\epsilon_\beta/a\), since the denominator \(X^M-1\) is nonzero there.
Every finite maximum for this presentation is one by the monic denominator.
Its joint height is \(\mu\) plus the embedding average of the circle mean of \(\log^+|f_J|\).
A research delegate proposed this moving correction and a test by comparing disjoint three-cycles acting on the same polynomial \(J\).
I select the case of \(a\) comparable to the number of chosen points.
The test must keep the original small residues and allow extension fields of arbitrary degree.

The [comparison allowing extra poles](../claims/Yin_C_G0904_v325.md#statement) now applies on either selection by earlier degrees.
At bounded joint height and with the number of original pairs tending to infinity, the number of additional distinct nonzero nontorsion poles must be at least \(d^c\) for some \(c>0\) depending on the bound.
They are counted on the given quotient before adjoining its conjugates.
I select the test of using one moving auxiliary pole to help the simultaneous correction, keeping its order and field unrestricted.
For corrections by separate fractions, also test the product of the derivatives of the polynomial of a chosen half.
Controlling the size at individual embeddings after multiplication by units must respect the geometric mean forced by the local denominators.

A second version uses the [power trace recurrence](Yin_S_G0068.md#trace-pencils) modulo a prime comparable to \(d\).
It permits a different correction at the grid frequencies if the inverse Fourier transform is integral and has the prescribed residues at every prime above the modulus.
Test whether these conditions can hold at small mean cost, even when a representative that works at one prime does not work at the others.
The lower bound for [a complete orbit in C904 v309](../claims/Yin_C_G0904_v309.md#orders) uses the maximum pole polynomial, and [C147 v322](../claims/Yin_C_G0147_v322.md#statement) instead controls the total sum of pole heights over extensions of bounded degree over the maximal abelian extension.
The latter permits independent reciprocal scalings at the places.
Neither result supplies an upper bound for this construction.
The earlier tests of three fibers and of independent power products remain deferred under their own restart conditions.

<a id="residue-sums"></a>
## Corrections on the original poles and sums over all the poles

For a subset of \(n\) original roots, [C904 v328](../claims/Yin_C_G0904_v328.md#statement) gives a finite minimum when the residue at \(\beta\) is \(\beta^k/n\), with one common integer \(k\).
One extra simple pole gives no finite saving, irrespective of its field degree or height.
By [C904 v329](../claims/Yin_C_G0904_v329.md#statement), even the degree of an auxiliary denominator \(Q\) with bounded joint height \(T(1,Q)\) must grow on any growing subset at bounded finite cost.
For a subset of size at least \(d^\delta\) with fixed \(\delta>0\), the lower bound is of order at least \(\log d/\mu\).
The numerator degree is unrestricted.

With every original pole present and simple, [C904 v330](../claims/Yin_C_G0904_v330.md#statement) allows arbitrary phases and sizes.
When the finite cost, the mean logarithm of the sum of absolute residues at the original poles and \(T(1,Q)\) are bounded above, the required auxiliary degree is at least a constant times \(d\mu^{-4/3}\log(1/\mu)\).
This uses the [estimate at the points of cancellation](../claims/Yin_C_G0904_v330.md#sample).
For one block or one oriented half, the [order and field identity](../claims/Yin_C_G0933_v234.md#index) identifies the change in the discriminant deficit.
The necessary restrictions on the distribution of Frobenius still permit a [formal numerical assignment](../claims/Yin_C_G0933_v234.md#formal) which does not establish arithmetic realization.

For an integral reduced numerator one can instead include the additional poles in the sum of absolute residues.
The [cyclotomic product comparison](../claims/Yin_C_G0933_v235.md#statement) preserves the main contributions of both factors when the additional squarefree product has degree \(o(d\mu^{-2/3})\).
If the total denominator is monic and squarefree, its degree is \(O(d)\) and its total measure tends to zero, [one orbit of preserved power degree](../claims/Yin_C_G0933_v236.md#statement) suffices for divergence with arbitrary remaining factors.
For [arbitrary squarefree products of nontorsion units](../claims/Yin_C_G0933_v237.md#statement) the logarithm of the sum grows at least as a positive constant times the square root of the log inverse measure, up to a bounded loss.

The [logarithmic estimate](../claims/Yin_C_G0933_v238.md#statement) now applies even with arbitrary squarefree cyclotomic factors and arbitrary intersections under powering.
For a monic squarefree unit denominator of positive measure \(\lambda\le1\) and nontorsion fraction \(\rho\), the logarithm of the sum of absolute residues at its roots is at least \(\rho\log(1/\lambda)/100-O(1)\).
Here the numerator is integral and coprime to the denominator, and for algebraic integer coefficients one takes the embedding mean of this logarithm.
This uses extra divisibility between [inertia images at one place](../claims/Yin_C_G0933_v238.md#inertia).

Two sufficient conditions give the scale \(\rho u^{-1/3}\log(1/u)\) with \(u=\lambda/\rho\) and \(\rho/u^{1/3}\to\infty\) as \(u\to0\).
The first counts [identifications at each prime](../claims/Yin_C_G0933_v239.md#statement) and allows arbitrary coincidences between the images at different powers.
The second counts only [the least occupied positions](../claims/Yin_C_G0933_v242.md#statement) in each of the relevant prime coordinates.
It uses [a center for each sufficiently symmetric incomplete fiber](../claims/Yin_C_G0933_v240.md#statement).
The [all-depth estimate](../claims/Yin_C_G0933_v241.md#statement) for complete fibers leaves possible large resultants between neighboring levels.

On 30 December 2026 UTC I removed the conditions on collisions for the order of growth.
The [interval comparison](../claims/Yin_C_G0933_v243.md#statement) and [variation estimates for the layer data](../claims/Yin_C_G0933_v244.md#statement) give the lower bound \(c\lambda^{-1/3}\log(1/\lambda)-4\) for the log sum over [all poles of a unit denominator with no torsion roots](../claims/Yin_C_G0933_v245.md#statement) when the denominator is monic and squarefree.
With an [arbitrary squarefree cyclotomic factor](../claims/Yin_C_G0933_v246.md#statement) the corresponding bound is \(c' s^{-1/3}\log^+(1/s)-4\) for \(s=\lambda/\rho^4\).
The numerator is an algebraic integer Laurent polynomial coprime to this denominator, and the log sum at the roots of the denominator is averaged over embeddings.
In particular making the whole sum bounded at small measure requires \(\rho\ll\lambda^{1/4}\).
The [choice of a boundary among layer sizes](../claims/Yin_C_G0933_v247.md#statement) separates the singleton count from the large fibers up to a vanishing fraction, with controlled cross-resultant.
The [full radial coefficient](../claims/Yin_C_G0933_v248.md#statement) survives for every squarefree product of nontorsion units.
With [both degree counts in the tangent inequality](../claims/Yin_C_G0933_v249.md#statement) it also gives the [bound with arbitrary cyclotomic factors](../claims/Yin_C_G0933_v250.md#statement).
For \(s\to0\) the lower bound is \(s^{-1/3}\log(1/s)(K(r)-o(1))\), with \(r\) taken on the whole denominator.
The alternative normalization in (2) there has an additive error that can dominate the coefficient if \(\rho\to0\).
This closes the comparison using absolute residues at this scale.
I will test the signed integral on the original denominator and the effect of Fourier denominators at the additional torsion poles.
A local congruence at a single prime or an upper estimate for absolute residues with unbounded dilution would still need to supply a low-height partner on the selected records.

For the signed sum, the [overlapping group comparison](../claims/Yin_C_G0904_v331.md#statement) applies to any subset of the original orbit with algebraic integer numerator nonzero on that subset.
Write \(k\sim(2/\mu)^{1/3}\) for the even integer there.
If \(d/n\le k^{B+o(1)}\) with \(B\) fixed, the mean logarithm of the scale in (4) there is at least \((1/(2(1+B))-o(1))k\log k\).
This restricts the proposed bound for a decomposition into groups at each embedding.
The positive logarithm of the actual fraction still allows cancellation between groups and changes under addition of a polynomial.
The [Taylor coefficient test](../claims/Yin_C_G0904_v331.md#masks) allows arbitrary masks of the inverse power series.
For every shrinking sequence of strict records the [reflected values](../claims/Yin_C_G0904_v332.md#statement) already exclude low integral cost on all initial segments.
Even for complex polynomial corrections the positive log integral is bounded below by a constant times \(\mu^{-1/3}\) when the numerator span is at most \(d\).
Independent Bernoulli choices with probabilities bounded away from zero and one have the same order of lower bound in expectation, uniformly over the available length.
To choose an exceptional long mask, test the small nonzero coefficients required at both ends against the decay from the reflected interior roots.
The mean over random masks gives no control of the minimum.

<a id="weights"></a>
### Does a common weight allow different remainders?

On 30 December 2026 UTC I tested approximation of \(XP'/(dP)\) by \(F/P\), with \(F\) integral over an arbitrary number field.
The [conditional product of C904 v333](../claims/Yin_C_G0904_v333.md#statement) keeps exactly the embeddings where a given root survives.
With a common weight the second moment bound there loses \(\tfrac12\log(d/n)\) when \(n\) roots survive out of \(d\).
The [decomposition of C904 v334](../claims/Yin_C_G0904_v334.md#statement) assigns a separate probability density to each root.
Averaging the densities on the selected subsets recovers the original one, and the Gram determinant on a smaller subset supplies a second lower bound.
Use the larger of the two bounds.

For a common weight with mean logarithmic loss \(O(\mu)\), [C904 v335](../claims/Yin_C_G0904_v335.md#records) gives a necessary span at least \((1-1/r-o(1))dZ/\mu\) if the mean logarithmic cost of the weighted \(L^r\) errors is \(o(Z)\).
Here \(Z\) is the determinant parameter in that result.
At \(r=2\) it retains half the scale uniformly in the subset.
For an arbitrary polynomial correction \(F=U+PJ\) with \(\deg U<d\), the same small cost forces the coefficients of \(U\) into the field generated by \(J\).
The [field conclusion](../claims/Yin_C_G0904_v335.md#field) removes the numerical discriminant condition of C904 v333.
The alternative sufficient control in (10) of C904 v335 takes a moment over embeddings before the logarithm.
A bound on the mean of individual positive logarithms does not give that control.

<a id="signed-subsets"></a>
### How much can the signs save on a small subset?

Consider a reduced quotient \(Y/D\) with \(D\) monic on \(n\) of the original roots, \(Y\) integral and nonzero on each of them.
Use the embedding mean \(I\) of the positive logarithm integrated separately on the circle at each embedding.
For a [partial selection in the halves](../claims/Yin_C_G0904_v336.md#statement), write \(V\) for the sum of the selection variances over all positions.
Arbitrary approximations to the corresponding logarithms at the different embeddings have twice the mean Fourier energy at least \(V\log V-O(V\log\log V)\) at the stated mean error when \(V\to\infty\).

If \(n\to\infty\) and \(V/n\to1\), the [least possible cost](../claims/Yin_C_G0904_v337.md#statement) with numerator span at most \(Cn\) for fixed \(C\ge1\) is \((1+o(1))\log n\).
The derivative \(D'\) attains it to leading order.
This includes all \(n=o(b)\) for block size \(b\).
For a general subset, bounded cost at a bounded ratio of span to \(n\) forces agreement with a union of whole halves except at \(O(n/\log n)\) roots.
The variance does not obstruct a union of whole halves.

For widely separated intervals of coefficients the [determinant of C904 v338](../claims/Yin_C_G0904_v338.md#statement) counts the support after adjoining a short interval of shifts.
On the whole orbit, any cover by \(k\) intervals of length \(d\) must satisfy \(k(1+I)\gg G\) for the initial determinant \(G\) in (9) there.
For the remaining constructions I select the tests of noncentered periodic corrections with few occupied intervals and the cost of retaining almost entire halves.
A lower bound that applies only to short ratios of numerator span to degree still needs an upper bound or a way of reducing the span.

The [last prediction polynomial](../claims/Yin_C_G0933_v251.md#statement) gives an exact comparison with the obstacle.
For a subset with \(V\to\infty\), even \(V/(\log V)^2\) additional shifts rounded up suffice for the [mean log determinant](../claims/Yin_C_G0933_v251.md#variance) to reach \(V\log V-O(V\log\log V)\).
For the [separated parts of a numerator](../claims/Yin_C_G0904_v339.md#statement) the test now allows cancellations between different parts.
For each selected root at least one of the specified parts must be nonzero there.
If \(n=o(b)\) and the signed cost stays bounded, covering the support by intervals of length \(n\) requires at least a constant times \(\log n\) intervals.

In particular let \(Y=PJ\) be an integral multiple over the rational integers, let \(M'\) count the sums of occupied exponents of \(Y\) with \(0,\ldots,2d-1\), and put \(I'=\int\log^+|J|\).
If \(M'(1+I')=o(dG)\), [every corresponding part](../claims/Yin_C_G0904_v339.md#whole) is itself a multiple of \(P\).
The conclusion concerns exact vanishing of the individual parts.
A useful construction would need a way to control that cost on the same integral multiple while forcing a part to survive.

Without a span bound, consider the [field of the coefficients](../claims/Yin_C_G0904_v340.md#degree) of the numerator up to scalar, over the union of the finite solvable Galois extensions.
If the selection meets \(q\to\infty\) inverse pairs with \(q=o(b)\) and the joint height is \(o(\sqrt q)\), the logarithm of this degree is at least \((1-o(1))q\log(b/q)\).
The test allows arbitrary extra roots of unity in the denominator.
Full pairs in one block with the derivative as numerator attain the leading degree estimate.
A large degree by itself need not require many independent coefficients.
I select the dimension of their linear span over the same base as the next test at unrestricted numerator length.

The [linear dimension bound](../claims/Yin_C_G0904_v341.md#statement) now gives a separate constraint at unbounded span.
At bounded cost and with \(q=o(b)\) occupied inverse pairs, \(q\to\infty\), the numerator needs at least a constant times \((q\log^2(2q))^{1/3}\) linearly independent coefficients over the solvable base.
The assertion allows arbitrary torsion poles.
For the more general order test the variation is measured on the actual orbits of the perfect subgroup.
It vanishes for orders constant on each of them.
I end the dimension test here.

<a id="coherent"></a>
## Corrections on an entire block

On 30 December 2026 UTC I narrow the search to choices that keep the residues related as the conjugates move.
The integral numerator of \(f_J\) above is available without an estimate at infinity.
In [C904 v312](../claims/Yin_C_G0904_v312.md#statement) independent changes on disjoint triples force a height cost even in the presence of arbitrary extra poles.
For \(q\) points of one oriented half of a block of size at least \(q^{64}\), [C904 v317](../claims/Yin_C_G0904_v317.md#statement) gives a sharp lower bound \((1-o(1))\log q\) when the degree in each moving label is \(o(q\log q)\).
That degree measures the complete integral numerator over the specified denominator.
The degree in the circle variable can be arbitrary.

In the search for bounded joint height with an unbounded number of inverse pairs, [C904 v313](../claims/Yin_C_G0904_v313.md#statement) permits restriction to reciprocal quotients with poles on whole blocks.
The equivalence preserves the optional finite norm bound and simplicity on the input orbit.
I selected the following integral interpolation test on a block of traces \(t_i=x_i+x_i^{-1}\), with \(t=X+X^{-1}\) and \(B(T)=\prod_i(T-t_i)\).
Choose \(\lambda_i+\lambda_i^{-1}=t_i+1\) and try \(A(t)/B(t)\) with \(A(t_i)=\lambda_i\).
The [integral coefficient test](../claims/Yin_C_G0904_v314.md#units) is exactly that \(\lambda_i\lambda_j-1\) be a unit at every distinct pair.
At bounded height and degree below the block size the [choice of branches](../claims/Yin_C_G0904_v314.md#exchange) reduces to two assignments, even if the initial field is unrestricted.
The case with many nonreal traces still requires an estimate.
The [power difference comparison](../claims/Yin_C_G0904_v315.md#quadratic) and [cofactor matching](../claims/Yin_C_G0904_v316.md#statement) test the degree cost of this interpolation through \(A^2-(T+1)A+1\).

For an integral shift in the block field of absolute logarithmic height \(o(\log\log d)\), [C904 v318](../claims/Yin_C_G0904_v318.md#statement) now gives a lower bound even with unrestricted denominators of the interpolant.
On the selected records the degree must exceed half the block size by at least the square root of that size divided by logarithmic factors.
The [grouped estimates](../claims/Yin_C_G0904_v319.md#statement) on the cofactor now supply a stronger conclusion on the [selection through half the original degree](../claims/Yin_C_G0904_v321.md#statement).
For polynomial interpolation the excess over half the block size \(b\) is at least a constant times \(b(\log\log d)^2/(\log d)^{84}\).
For rational interpolation the degree difference and the normalized denominator enter separately.

The [quadratic identity for a pair](../claims/Yin_C_G0904_v320.md#statement) allows a polynomial denominator in the interpolation itself.
When its degree is comparable to \(b\), [sampling around its roots](../claims/Yin_C_G0904_v327.md#statement) handles equal or adjacent degrees as well.
With an exact block as the norm up to a scalar, a shift of height \(o(\log\log d)\) and the original selection through \(\lfloor\sqrt d\rfloor\), the joint height of the monic denominator in the circle variable with one must diverge.
This leaves the [negative part of its logarithm](../claims/Yin_C_G0904_v327.md#limits) to control if only the sum of the root heights is known.
A separate derivative estimate works on a [partial grid](../claims/Yin_C_G0904_v323.md#statement) for differences of powers.
When many torsion roots occur, a [large grid with constant multiplicities](../claims/Yin_C_G0904_v324.md#statement) allows omission of entire cosets, including points where no omission was needed.

For the other choice \(\lambda_i=x_i^{\pm k}\), the [finite period for integrality](../claims/Yin_C_G0904_v322.md#period) and [linear reversal equation](../claims/Yin_C_G0904_v322.md#linear) test distinct requirements.
The [power lower bound](../claims/Yin_C_G0904_v326.md#statement) applies on either selection for \(1\le k<b\), with no integrality assumption on the interpolant.
It includes the case in which its degree equals \(k\).
For a fixed record the exceptional exponents above this range still require a test that uses the finite period together with the actual coefficients.

For the [prescribed powers on an oriented block](../claims/Yin_C_G0904_v342.md#statement), bounded joint height of the canonical lift requires \(k=O(d/\mu)\).
The simultaneous denominator ideal must also be paid.
In the [Gaussian family](../claims/Yin_C_G0904_v342.md#lift) an integral lift of bounded height has a canonical remainder costing at least a constant times \(b^2\).
This holds for the same exponent.
The input measure is bounded away from zero, so it only tests the effect of replacing a lift by its remainder.

The [finite matrix test](../claims/Yin_C_G0904_v343.md#statement) leaves the initial diagonals freely integral and fixes the later ones by the remainder, including the signs and shift.
For the monomial remainder, a uniform bound on the log determinant divided by the completion length along a subsequence of every shrinking record sequence would suffice.
The [logical converse](../claims/Yin_C_G0904_v343.md#records) uses the absence of such sequences under a positive gap.
The comparison itself produces no such upper estimate.
On 30 December 2026 UTC I pause this route pending an integral construction controlling the later diagonals together with the initial choices, or a different supply of a low-cost quotient on the original orbit.

<a id="planes"></a>
## Positive trace polynomials

For the part of the problem with a trace polynomial positive on the whole real axis, [C1002 v1](../claims/Yin_C_G1002_v1.md#statement) gives a separate arithmetic construction.
Test whether one totally isotropic plane over the residue algebra of the trace polynomial can be chosen with simultaneous cost \(o(\log(1/\mu))\) for the [four leading classes](../claims/Yin_C_G1002_v1.md#module).
This supplies a nonzero row with poles on at least half the orbit and contradicts the quantitative height estimate there.
A separate plane for each prime leaves the common denominator uncontrolled.
The [modified Motzkin family](../claims/Yin_C_G1002_v1.md#family) has positive measure bounded away from zero and preserves the degrees of positive powers.
It forces the scalar cost to diverge even over arbitrary totally real extensions, while a polynomial multiplier of bounded integral cost works.
For this same family the [geometric sum multiplier](../claims/Yin_C_G1002_v2.md#statement) still costs at least \(\log\log d-O(1)\) at all frequencies.
The two-square multiplier there works at precisely the two indicated frequencies \(k,k^2\) if bounded cost is required as \(k\) grows.
The test requires additional information on the shrinking inputs and leaves the case of circle roots open.

<a id="sumsets"></a>
## Can the degree of the partner be left free?

2026-12-30 UTC: Reparented under [S4](Yin_S_G0004.md#route) and consolidated with [S49](Yin_S_G0049.md#poles) ([C963v1](../claims/Yin_C_G0963_v1.md#criterion) through [C963v8](../claims/Yin_C_G0963_v8.md#jets)), keeping joint-height partner bounds, three-fiber degree bounds, and high-order cyclotomic-pole contact obstructions in a single paused record.

On 28 December 2026 UTC I chose this question under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
For an irreducible reciprocal input \(P\) of positive logarithmic measure \(\mu\), take a nonzero integral polynomial \(Q\) avoiding \(P\).
The logarithmic height of this pair is
\[
           h=\int\log\max(|P|,|Q|)=\mu+\int\log^+|Q/P|
\]
with probability arclength.
The [least weight in S47](../claims/Yin_C_G0933_v212.md#records) controls the supremum problem at a degree tied to the input.
The [signed comparison](../claims/Yin_C_G0933_v210.md#growth) still charges the total degree when comparing logarithms in mean.
I want a lower bound against all \(Q\), even after large cyclotomic corrections.
The [joint completion argument in Ringer's preprint](../audits/literature/Rin26/readme.md#completion) suggested revisiting the quantitative loss in passing to a short presentation.

The [integer presentation](../claims/Yin_C_G0147_v285.md#box) constrains all exponents to a box mapped to the line by integer generators.
The [multiplicity argument](../claims/Yin_C_G0147_v289.md#count) bounds the number of terms after cancellation.
Its proof also places the exponents in a translated polytope before the last specialization.
I will apply the [iterated sumset estimate](../claims/Yin_C_G0345_v196.md#statement) there, aiming at \(h\gg\log(1/\mu)\) as \(\mu\to0^+\).
This would improve the [previous pole bound](../claims/Yin_C_G0147_v288.md#poles) by one exponential.
It would also make a partner of cost \(o(\log(1/\mu))\) on a subsequence of every hypothetical shrinking record sequence sufficient for the gap.

One delegate tests how the geometry of the presentation depends on height, including whether the numerator alone can force many generators.
Another searches for a partner or integer series carrying the small pole mass at sufficiently low cost.
I will check whether choosing the order classes before estimating the sumset can avoid losses from irrelevant factors.
The [square construction in S44](Yin_S_G0044.md#denominator) still needs a multiple in a prescribed square class.
Here an arbitrary coprime partner will do, and one may use a quotient with cancellation if a positive mass of known size remains detectable.

<a id="comparison"></a>
## Which partners remain possible?

The [joint estimate](../claims/Yin_C_G0147_v290.md#partners) now gives the proposed lower bound against all integral partners.
The [meromorphic version](../claims/Yin_C_G0147_v290.md#poles) replaces the double exponential by a single exponential.
The bound persists with [complex coefficients](../claims/Yin_C_G0147_v291.md#box) and for the [image of the entire reduced denominator](../claims/Yin_C_G0147_v292.md#statement) when the last substitution need not preserve coprimality.
Balancing the pair over the complex numbers has a [sharp generator cost](../claims/Yin_C_G0147_v293.md#sharp).
It also gives a [power bound for integer moments](../claims/Yin_C_G0147_v295.md#moments), with applications to [expansive indices](../claims/Yin_C_G0147_v295.md#indices) and [reflection normals](../claims/Yin_C_G0147_v295.md#mirrors).
There is still no upper bound for the cost on hypothetical shrinking records.

I tested four sources of possible partners.
The [weighted approximation of powers](../claims/Yin_C_G0933_v213.md#finite) leaves a finite error depending on degree.
The [cost of shifted corrections](../claims/Yin_C_G0933_v214.md#statement) in a quadratic norm can grow even for a fixed denominator.
The [characteristic two example](../claims/Yin_C_G0147_v294.md#statement) rules out a cheap integral lift of the given residues in any degree.
The [finite data test](../claims/Yin_C_G0934_v23.md#statement) requires attention to the factor lost near twice the fit degree.
A delegate excluded [two isolated final terms](../claims/Yin_C_G0934_v24.md#statement) as a source of low cost with small positive measure of the entire denominator image even in that range.

<a id="powers"></a>
## Can the low cost occur after taking powers?

The order vector does not distinguish an irreducible factor of small measure among other factors of the same orders.
I asked for a comparison of ways around this obstruction.
The selected test uses two possibly unrelated representations at two powers of the same number.
The other factors need not be shared.
Taking roots of both equations can produce extra common zeros.
Counting how many roots in each finite rotation orbit can participate should control their contribution.
I assigned the test of the two equations to the delegate who proposed it and a separate investigation of whether one can instead isolate an individual factor quantitatively.
I will test the strength of the selection method for rational maps taking a power to smaller powers, allowing the degrees of the maps to be arbitrarily large.
A sufficient construction must supply the small costs for the actual inputs while keeping track of degree loss.

<a id="selection-result"></a>
## Costs after allowing additional factors

On 28 December 2026 UTC I paused the whole route at the construction step.
The [two power test](../claims/Yin_C_G0147_v296.md#records) allows an arbitrary extra factor in either equation and tracks the degree at the least common multiple.
It needs two inexpensive rows with sufficiently separated reduced exponents.
A different comparison [classifies all rational maps](../claims/Yin_C_G0147_v297.md#statement) at a height cutoff as soon as one reduced exponent has large denominator.
The [attainment example](../claims/Yin_C_G0147_v297.md#example) forces the distinction between a real root approaching one and a minimum of small total measure.

The [individual factor estimate](../claims/Yin_C_G0944_v28.md#statement) gives a quantitative result even when a single additional equation is unavailable.
For an actual pole of a rational quotient a cost of smaller order than the [iterated logarithm](../claims/Yin_C_G0944_v28.md#applications) would now suffice on a subsequence of every shrinking record sequence.
That argument retains the [arithmetic and geometric evidence limits](../audits/reviews/Yin_R_G2532_v1.md#finding) of its sources.
No such presentation is known here.
Resume with a mechanism supplying one of these costs on the records or an arithmetic way to control the full final measure of the selected images.
I transferred the search for examples with large multiplicity to [S49](Yin_S_G0049.md#poles).

<a id="bases"></a>
## A test of the construction using periodic digits

On 29 December 2026 UTC I kept this route paused after a test on the actual inputs.
For an integral partner one can prescribe its value at a root by [evaluating at an integer base](../claims/Yin_C_G0147_v298.md#comparison).
The [balanced representative](../claims/Yin_C_G0147_v298.md#digits) minimizes a weighted squared norm.
Additional periods can increase that minimum without forcing growth of the required logarithmic cost.
Even with arbitrary periods and representatives, the [count of possible bases](../claims/Yin_C_G0147_v299.md#bases) at bounded cost and controlled error is uniform below the golden ratio, including for Salem inputs.
At [the threshold](../claims/Yin_C_G0147_v299.md#sharp) infinitely many bases are possible.
The count for a fixed input supplies no low cost base as the input varies.
Resume this test with a way of choosing such a base and controlling the logarithmic cost of the same representative or of excluding every remaining choice at the required scale.

<a id="transfer"></a>
## Preserving the measure of a whole class

On 29 December 2026 UTC I restarted the substitution part of this route after the [change of frequencies in S49](Yin_S_G0049.md#compression).
The [comparison for a divisor of a multiple](../claims/Yin_C_G0147_v302.md#statement) permits an integral resultant in two variables to control the small values on a curve.
Together with the [surviving nontorsion roots](../claims/Yin_C_G0147_v301.md#strip) and the [exclusion of new intersections](../claims/Yin_C_G0147_v303.md#contact), it gives a [common substitution](../claims/Yin_C_G0147_v303.md#statement) preserving the measure of each realized class up to any prescribed relative error.
This supplies the arithmetic comparison missing for selection by orders.
The choice of a partner on a sequence of strict records remains open.

I chose two tests of its scope.
First use the [presentation of the poles](../claims/Yin_C_G0147_v293.md#sharp) to determine the cost of preserving the same pole orders on an explicit degree range.
Second, test a given map on the exponents instead of choosing a favorable substitute.
The question is whether short relations already account for the complete loss of measure and the additional intersections at low cost, even for many variables.
Such a result could lift a shrinking example to a parent of positive support dimension where the [directional estimate](../claims/Yin_C_G0955_v1.md#statement) is stronger.
The test with periodic digits remains deferred.

The [model for the poles](../claims/Yin_C_G0147_v304.md#models) bounds the degree needed to retain every class measure to prescribed relative error.
For [integral moments](../claims/Yin_C_G0147_v304.md#moments) this gives a lower bound with exponent twelve in the total variation.
A proof of the gap by this test would still need representations with sufficiently little variation on actual shrinking inputs.
I assigned the two extensions with independent torus coordinates, one for measures of divisors and the other for multiplicities and intersections.
The next comparison is on the character lattice of a prescribed substitution.

<a id="fibers"></a>
## Can a denominator be retained while the height stays small?

On 29 December 2026 UTC I obtained a [comparison for the prescribed map](../claims/Yin_C_G0147_v307.md#statement) using the separate results on [cyclic measures](../claims/Yin_C_G0147_v305.md#statement) and [excess intersections](../claims/Yin_C_G0147_v306.md#orders).
The [finite test](../claims/Yin_C_G0147_v308.md#statement) accounts for all short relations in the original coordinates.
A [compatible finite cover](../claims/Yin_C_G0147_v309.md#statement) detects additional splitting.
If a shrinking record in the range of [the individual test](../claims/Yin_C_G0147_v309.md#records) has measure much smaller than its group, the other factors in that group must have identical orders in every allowed auxiliary equation.
A construction by splitting would have to survive these tests.

The [Gaussian choice of shifts](../claims/Yin_C_G0147_v310.md#rounding) reduces the cost of the presentation.
Preserving [short differences and joint height](../claims/Yin_C_G0147_v311.md#statement) together gives a [finite approximation](../claims/Yin_C_G0147_v312.md#optimization) to the infimum with an arbitrary cyclotomic part of the denominator.
The [record inequality](../claims/Yin_C_G0147_v312.md#records) still requires an upper construction on the actual inputs.
I will test the cost of removing the allowed cyclotomic part and whether taking powers in the argument of a prescribed denominator can reduce the joint height.
The relevant comparison must keep positive measure after cancellation.
I am deferring further refinements of the degree cutoff alone.

On 29 December 2026 UTC I found that [removing the cyclotomic part](../claims/Yin_C_G0147_v313.md#statement) is possible at bounded cost for bounded joint height.
The degree of the replacement grows at most linearly in the larger reduced degree at that height.
For [powers of the argument](../claims/Yin_C_G0147_v314.md#costs) a bounded divisor of the exponent suffices up to any fixed loss, independently of the original degree.
These comparisons still need a numerator of low cost for the given denominator.

A [single occurrence of a degree minimum](../claims/Yin_C_G0147_v315.md#statement) also rules out rational splitting of its irreducible parent on arbitrary further monomial covers after the compatible partition.
Splitting upon substitution remains open.
I paused this route pending an upper construction on the actual records or a way of controlling that last kind of splitting.
I moved the construction test to [S50](Yin_S_G0050.md#trace).

<a id="third"></a>
## Can a substitution hide most of the degree?

On 29 December 2026 UTC I resumed the test for splitting under substitution.
The [specialization back to one variable](../claims/Yin_C_G0147_v316.md#orders) in the ramification argument preserves a factor with all its orders once the factor occurs over an additional variable.
Its [width estimate](../claims/Yin_C_G0147_v316.md#additional) also charges for a factor that genuinely depends on that variable.
These statements use the [unique parent comparison](../claims/Yin_C_G0147_v308.md#statement) for the two maps from the same quotient.
The height and coefficient bounds apply to all the integral linear combinations with a prescribed measure ceiling.

I chose to test this on three different values of a rational function.
The question is whether adding cyclotomic factors can raise its degree arbitrarily relative to the number of nontorsion points above those values, even if at least one such point is present.
A positive factor depending on an additional variable could be detected by the new width estimate.
If only torsion factors depend on it, the three values may force any dependence to disappear.
I will test the resulting obstruction to constructing low-cost partners and whether the construction of the three fibers from a general record permits the required control of height.
A restriction at bounded height alone would still require an arithmetic mechanism for the original input.

<a id="degree"></a>
## What a degree bound can exclude

The [degree of the map above three values](../claims/Yin_C_G0147_v317.md#statement) is at most a constant times the number of distinct nontorsion points above them if at least one exists and the joint height and three measures are bounded.
The [simultaneous substitution](../claims/Yin_C_G0147_v318.md#statement) also keeps prescribed nontorsion multiplicities on several fibers.
With separate bounds only, the [order and degree estimates](../claims/Yin_C_G0933_v221.md#statement) still give polynomial control for the sum of two coprime polynomials and its two summands.
Even a [cyclotomic relation at a reciprocal unit](../claims/Yin_C_G0933_v222.md#statement) requires large total degree in distinct cyclotomic factors.

The [prefix count](../claims/Yin_C_G0147_v319.md#statement) and [matching at a finite radius](../claims/Yin_C_G0147_v320.md#statement) constrain constructions on [independent power products](../claims/Yin_C_G0147_v321.md#records) without requiring an upper bound on the auxiliary degrees.
An identity for an individual record could still be composed with any common power.
I paused this degree and supply test on 29 December 2026 UTC, pending an arithmetic construction on single records or a way of forcing relations on independent products from the existence of those records.
The separately allocated [successive scale test](Yin_S_G0054.md#scales) proved the rational three-line gap and was absorbed into paused [S57](Yin_S_G0057.md#relative), with single-record third-line supply staged in proposed [S68](Yin_S_G0068.md#route).
