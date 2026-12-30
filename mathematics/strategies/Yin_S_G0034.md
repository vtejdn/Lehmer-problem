---
author: Yin
---

# Finite Gram determinants and real prediction on strict records

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an upper bound on the determinant of shifts on a subsequence of every hypothetical shrinking record sequence. Use the original polynomial or jointly estimate its determinants and the determinants of its prime powers. Deferred pending an estimate for actual cancellation or a construction in a selected class. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reconsider after resumption with control of cancellation on actual records or a way of selecting an exceptional integral class. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Integral forcing on the line and a finite quadratic form](Yin_S_G0033.md#arithmetic) | Absorbed on 2026-12-30 UTC together with the arbitrary-degree finite inverse-Gram criterion, signed-tail span lower bound ((1-o(1))(2^(1/3)/3)*d*B^(4/3)*log B), and cyclic/quadratic nonmultiple barriers in C933v167 to v179. |

<a id="volumes"></a>
## The finite determinant test

2026-12-30 UTC: This route now absorbs [S33](Yin_S_G0033.md#forcing) ([C933v167](../claims/Yin_C_G0933_v167.md#statement) through [C933v179](../claims/Yin_C_G0933_v179.md#statement)), consolidating the finite inverse-Gram line forcing criterion and the shift-Gram determinant / prime-power prediction comparisons under one paused upper-bound subroute of [S37](Yin_S_G0037.md#route).

2026-12-27T11:34 UTC.
In [S33](Yin_S_G0033.md#arithmetic) a delegate used powers to increase the necessary length of the interval between two signed tails.
The same [arithmetic comparison](../claims/Yin_C_G0933_v178.md#statement) gives a separate route to the original contradiction.
For a shrinking strict record \(P\) of degree \(d\) and positive total logarithmic measure \(\mu\), let
\[
  \gamma_s(P)=d^{-1}\log D_s(P)-2(s/d-1)\mu,
\]
where \(D_s(P)\) is the determinant of the Gram matrix of \(s-d\) consecutive shifts.
Choose an even \(k\sim(2/\mu)^{1/3}\), set \(S=k^2/2,\ N=d(k+S),\ H=Np_S,\ \tau=k\log k\), with \(p_S\) the \(S\)-th prime.
Write \(P_q\) for the minimal polynomial of the \(q\)-th power of a root of \(P\).
The [record reduction](../claims/Yin_C_G0933_v35.md#records) retains degree \(d\).
Then
\[
      \gamma_H(P)\ge(1-o(1))\tau,\qquad
      \gamma_{d+dk/2}(P)+\frac1{2S}\sum_{q\le p_S,\ q\ {\rm prime}}\gamma_N(P_q)
                  \ge(3/2-o(1))\tau.
\]
It would suffice to save a fixed proportion in either bound on a subsequence.
The [terms in a single determinant](../claims/Yin_C_G0933_v178.md#inputs) are logarithms of prediction minima after subtracting \(2\mu\).
An upper construction for them may use real coefficients.
The power comparison must charge the measure of each power and use the same record throughout.
It gives no independent resumption of [the integral cofactor problem](Yin_S_G0022.md#mechanism-and-duality).

<a id="arithmetic"></a>
## The arithmetic comparison at a shorter cutoff

2026-12-27T18:57 UTC.
The [comparison for all exterior roots](../claims/Yin_C_G0933_v196.md#statement) separates the linear term in their depths.
The odd test retains cancellation among arbitrarily deep roots, and a separate list of weights may be used for the degree bound.
The [independent review](../audits/reviews/Yin_R_G2354_v1.md#finding) checks both layer choices and the transition at half integers.
For ordinary powers a linear degree budget now forces large odd exterior integrals.
There is still no degree bound for arbitrary records or matching control of the odd test.
I pause this route at those two simultaneous conditions.

2026-12-27T17:17 UTC.
The [two-choice comparison](../claims/Yin_C_G0933_v195.md#statement) allows the degree budget for the rounded integers to be tested at one choice and the rounding error at a different choice on the same shallow set.
The underlying Fourier divisor bound has an exponential gain above a fixed threshold.
The comparison retains the early divisors and applies even to exact rounding ties.
It leaves the weighted degree of the late coefficients and the residual fractional parts of the deeper exterior roots uncontrolled.
Test whether the linear term in the change of power sums can carry all the large Möbius divisor losses.
This could replace the individual depth cutoff by a constraint on the total contribution of different depths.
Defer the [order discriminant test](../ledger/Yin_L_G0494_v1.md#radicals) unless a new argument controls primes in the differences.

2026-12-27T15:23 UTC.
For the [folded comparison after deleting many progressions](../claims/Yin_C_G0933_v194.md#statement) the signed weights can be combined before charging the degree.
The [finite construction](../claims/Yin_C_G0933_v194.md#transform) already meets the degree budget for two choices but gives no sufficiently small error.
The [trace comparison at large primes](../claims/Yin_C_G0933_v194.md#large) uses separate house bounds.
The [selection of many primes](../claims/Yin_C_G0933_v194.md#selection) depends on the record.
For the later reflected Euler coefficients, test how the fractional parts change when contributions of the shallow exterior points are restored.
Retain the full contribution from earlier divisors in that test.

The [support obstruction by continuation](../claims/Yin_C_G0917_v244.md#statement) rules out a common unrestricted denominator with two very sparse numerators at the indicated lengths and depths.
On the [Salem example](../claims/Yin_C_G0917_v244.md#family) a correction fitting the original polynomial is available.
The [near integrality of weights](../claims/Yin_C_G0917_v244.md#weights) uses ordinary sums on a full interval and the charge for distinct depths.
Defer this sparse construction under those hypotheses.

2026-12-27T14:27 UTC.
On the [two-order family](../claims/Yin_C_G0933_v193.md#statement) all signed weights at orders up to \(d^{1-\delta}\), for each fixed \(\delta>0\), fail the proposed upper estimate even without a degree charge.
The [error after averaging within each primitive orbit](../claims/Yin_C_G0933_v193.md#farey) can be large despite a good preliminary interpolation.
The two large primes in the construction each support a fixed fraction of the required reflected energy on their multiples.
On the actual shrinking records [preservation of degree](../claims/Yin_C_G0933_v193.md#powers) excludes this concentration.
Investigate simultaneous bounds for many primes and the cost of signed binomial weights from the later reflected sums.
For ordinary sums check the restriction from continuation around the deepest interior zeros before using fractional powers.
Keep the permutation test deferred.

2026-12-27T14:14 UTC.
The [shift comparison](../claims/Yin_C_G0933_v191.md#statement) bounds the number of shifts needed to reach the periodic subgroup by the number of cycles of the indicated commutator.
The population hypothesis there follows for the same shrinking inputs from [the determinant average and the rank estimate](../claims/Yin_C_G0933_v190.md#statement).
After one shift the [large order](../claims/Yin_C_G0933_v191.md#records) therefore requires either a large additive index or a large integral of \(\log^+|P|\) on a set of small measure.
The cyclic rotations lose a fixed part of the leading determinant coefficient.
Defer this approach until there is an estimate on the additive index, a joint estimate on both costs, or a new bound for a sufficiently large family of permutations on which the matching is more rigid.

2026-12-27T14:11 UTC.
For a rational approximation \(A/B\) agreeing with the Taylor series of \(P\) through \(N\) coefficients, write \(p,q\) for the respective support sizes below \(N\) and \(s=\max(2,p,q)\).
The [product estimate](../claims/Yin_C_G0917_v243.md#records) gives
\[
                 p q\log(2s)\gg NG/d \qquad(1\le N\le d).
\]
It allows arbitrary complex coefficients and does not ask for a bound on either height.
The proof uses an additive gap in the denominator after a possible interchange of the entries.
Defer further improvement of the logarithm until there is an arithmetic construction in the relevant range of support sizes.

The [signed comparison](../claims/Yin_C_G0933_v192.md#statement) now applies without a net resultant condition on the cyclotomic weights.
It keeps the degree charge with absolute weights.
It also gives the [ordinary sum bound](../claims/Yin_C_G0933_v192.md#cutoff) without identifying the reflected sums with integral traces.
Use the folded sums to test whether one can discard multiples of several large primes at once.
The [discriminant estimate](../claims/Yin_C_G0345_v987.md#layers) for each powered list requires control of all multiplicities.
Test this requirement with a squarefree integer example containing two high order factors and a single nontorsion factor of relative degree tending to one.
The point is to decide whether averaging on primitive orbits can ignore power collisions beyond a fixed range.
For an upper estimate, the unresolved step is to bound the actual deviations within each orbit, or to construct different signed weights that achieve the required approximation.
The two tests of growth in [S4](Yin_S_G0004.md#route) give no such approximation.

2026-12-27T13:51 UTC.
The [two-block argument](../claims/Yin_C_G0933_v190.md#records) forces
\[
             \log E_\Pi \ge (G/32-1/8)\log d
\]
for the exponent of the finite group defined by a recurrence block and its permuted successor, on a proportion at least \(e^{-5d}\) of the permutations.
The same permutations have \(p\)-rank at most \(16d/\log d\) for every prime.
The [adjacent swaps](../claims/Yin_C_G0933_v190.md#adjacent) can give a trivial invariant subgroup inside an exponentially large group.
Test how much of the order is lost after imposing the same condition at later starts.
An upper bound must pay for that loss, including on permutations without any prescribed order of the indices.

In parallel test signed combinations of the logarithms of cyclotomic polynomials, with the sum of absolute weights times degrees bounded by a fixed multiple of \(d\).
The mechanism uses negation, squaring and negated squaring to retain a positive comparison.
For an upper estimate, use the [barycentric projection](../claims/Yin_C_G0147_v44.md#compression) and [centering before averaging](../claims/Yin_C_G0147_v47.md#centered).
Averaging the projected masses on each primitive order gives admissible weights.
The remaining deviations within each orbit would need to have a logarithmic potential of norm \(o(G)\) on a subsequence of every shrinking record sequence.
The [pairs with common initial traces](../claims/Yin_C_G0147_v48.md#pair) retain torsion factors and do not test this on the original records.

The [ray variation bound](../claims/Yin_C_G0917_v241.md#factor) and the [supremum of exceptional depths](../claims/Yin_C_G0917_v242.md#statement) permit a test with growing support sizes.
Do not infer a sparse rational presentation from the integrality of a Taylor series.

<a id="short"></a>
## The cost at twice the degree

2026-12-27T12:59 UTC.
Write \(G=\gamma_{2d}(P)\) and \(q=\log(D_{2d+1}/D_{2d})-2\mu\).
The [comparison of lengths](../claims/Yin_C_G0933_v181.md#linear) yields
\[
  \gamma_{d+dk/2}(P)\ge(1/2-o(1))\tau,\qquad
  G+(512+o(1))q\log k\ge(1-o(1))\tau,\qquad
  G\ge (1/512-o(1))k.
\]
Thus one cannot use a subsequence on which the first of these costs is negligible relative to \(\tau\).
The [comparison with displaced roots](../claims/Yin_C_G0933_v183.md#length) works in both directions up to absolute constants and an additive constant.
The [low frequencies](../claims/Yin_C_G0933_v186.md#statement) through a constant times \(d/G\) retain a lower bound even on removing the multiples of any one integer greater than one.
These are tests for a prospective approximation by integer polynomials.
The [small positive exponents](../claims/Yin_C_G0933_v182.md#records) still detect a large cost after a growing number of the closest distances have been discarded within the stated range.

A real derivative gives a [small perturbation](../claims/Yin_C_G0933_v184.md#derivative).
Scaling and correcting it requires integrality of all the resulting coefficients.
The [successive corrections](../claims/Yin_C_G0933_v189.md#statement) test a specific bound at every occupied exponent.
The bound suffices analytically but precludes any nonzero integral choice on the shrinking inputs.
Defer this choice unless there is a source of joint integer solutions or a new estimate for cancellation beyond the individual bounds.
The [residue class comparison](../claims/Yin_C_G0933_v185.md#test) gives a different arithmetic test when \(q=o(k)\).
It still needs an upper bound on the disjoint minors relative to the index.

The [rational example](../claims/Yin_C_G0933_v187.md#statement) retains all the numerical record comparisons against integer polynomials with just one fractional coefficient.
Its [small resultant](../claims/Yin_C_G0933_v187.md#resultants) prevents using the integral lower bound.
The [ordinary integer traces](../claims/Yin_C_G0933_v188.md#records) retain a lower bound through a constant times \(d/G\) for integral nonmultiples of degree \(O(d)\) and bounded measure.
The proof keeps distinct interior poles, which affects the length when the measure grows.
The [regularized minimum](../claims/Yin_C_G0933_v188.md#limits) would need simultaneous upper estimates on both terms.
Test arithmetic constructions at this cutoff.
For the [actual Taylor coefficients](../claims/Yin_C_G0917_v240.md#records) of the polynomial or its indicated power quotients, any fixed positive fraction of the initial interval has at least a constant times \(G\) occupied positions.
An [independently chosen denominator](../claims/Yin_C_G0917_v97.md#statement) changes the problem.
Check whether a bound useful at growing support size survives without a coefficient height assumption.
Separately compare consecutive blocks of a recurrence modulo one under all permutations.
The proposal is to bound the number or orders of the resulting finite groups using the original polynomial.
A large determinant alone gives no such upper estimate.
Continue this test only if it can distinguish the joint arithmetic restriction from the growth already forced by the determinant.

<a id="tests"></a>
## How early does the cost arise?

Compare growth at different lengths using the [occupied arcs and divided differences](../claims/Yin_C_G0917_v80.md#grid) on the radial projections.
Keep the cost of changing the radii and allow coincident projections.
A second comparison uses [displaced roots](../claims/Yin_C_G0933_v176.md#statement) and [the finite projection](../claims/Yin_C_G0933_v177.md#product).
Test whether the logarithmic energy at the displaced list controls a determinant at the same length in both directions.
For a prospective upper bound, check what the proof does on [consecutive cyclotomic orders](../claims/Yin_C_G0917_v81.md#block).
They can force unbounded prediction costs even for small relative degrees.
They do not supply the irreducible nontorsion inputs required here.
In particular an upper construction must explain which hypothesis rules out a comparable cost for the actual inputs.

<a id="density"></a>
## One measure for all the inputs

2026-12-27T11:41 UTC.
By the [displacement comparison](../claims/Yin_C_G0933_v180.md#transfer), one probability density tests any weighted geometric mean of quotients.
The degree charge uses only their mean span.
For fixed \(0<\epsilon<1\), if that span is at most \((1-\epsilon)H\) and every numerator is an integral nonmultiple, the [circle norm](../claims/Yin_C_G0933_v180.md#records) at \(pk\to\infty\) is at least \(\exp((\epsilon-o(1))\tau)\).
The proof uses the same determinant and allows circle roots.
At sufficiently small positive exponents, rounding a real numerator after scaling suggests testing the inequality with the full resultant term retained, since this term changes by exactly the logarithm of the scale.
Control of the determinant at a shorter length would sharpen this test independently of the separate conditional estimate for powers.

<a id="common"></a>
## Can adding cyclotomic factors reduce the cost of the quotient?

On 30 December 2026 UTC I resumed the [determinant test](#volumes) for Sheng Yin under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [signed comparison](../claims/Yin_C_G0933_v192.md#statement) controls corrections to the logarithm with bounded total weighted degree.
For the [estimate with arbitrary poles](../claims/Yin_C_G0986_v39.md#statement) the degree of the denominator is free, but the control of a weighted second moment is weaker than what the finite determinant gives at the original degree.

A strategy delegate proposed retaining additional cyclotomic poles in the determinant and projecting away the rows of common factors as each new prime is added.
I asked the delegate to develop the finite comparison and the application when the total degree of the cyclotomic factors is at most a fixed multiple of the remaining degree.
The next test is to allow a growing degree or an unrestricted numerator while still forcing an exponential cost.
This could also give a way to test an upper construction on the actual records.

<a id="extra"></a>
## Which extra factors can cancel the resultant contribution?

On 30 December 2026 UTC I assessed the [common factor calculation](../claims/Yin_C_G0933_v223.md#statement) for Sheng Yin.
There is no bound on the number of cyclotomic factors.
At comparable degrees the logarithm of the weighted second moment is still at least of order \(\mu^{-1/3}\log(1/\mu)\) when the irreducible factor has measure \(\mu\), the numerator has comparable span and the loss of the weight is \(O(\mu)\).
If other nontorsion factors are allowed, they may supply previous copies of a new prime image or a new copy of the original factor.
I will count the possible losses by comparing the heights of the roots.
A useful test is the [denominator of a rational unitary comparison](../claims/Yin_C_G0933_v198.md#comparison), where the earlier argument had to retain the cost of the extra factors.
I asked for a separate attempt to construct an upper bound from the actual records, including a comparison with the [least joint height for powers](../claims/Yin_C_G0933_v213.md#statement).

<a id="substitution"></a>
## Which denominator changes preserve the cost?

On 30 December 2026 UTC I assessed the bounds for Sheng Yin.
The [prime comparison](../claims/Yin_C_G0933_v224.md#statement) now charges other factors only for the powers they can actually supply.
In particular the [comparison by arc counts](../claims/Yin_C_G0933_v225.md#statement) applies at bounded degree ratio regardless of the number of unselected factors.
For a single irreducible denominator the [estimate at a prescribed budget](../claims/Yin_C_G0933_v226.md#statement) identifies a critical degree from a finite determinant.
The [density estimates](../claims/Yin_C_G0933_v227.md#statement) give the variation of the obstacle with the penalty.
The [interaction at the roots](../claims/Yin_C_G0933_v228.md#statement) determines the first coefficient in the degree asymptotic for fixed input, and the [bounds at a fixed power](../claims/Yin_C_G0933_v229.md#statement) give the transition at exponent one as the budget shrinks.

The [cost of integral lifts](../claims/Yin_C_G0933_v230.md#records) rules out one simple upper estimate at the critical degree.
Nearly every class in the indicated ball with a small real lift costs exponentially more for integer coefficients.
The minimum over classes is still open.
A strategy delegate proposed coupling a polynomial to its substitutions by changing the indices in the integer recurrence.
This can increase the degree without increasing the measure of each factor.
Before choosing the coefficients I will test whether even the sum of absolute residues of a proper fraction can be small for these denominators.
The delegate will check which collisions of roots survive when several different bases are used.

<a id="cancellation"></a>
## Which upper estimates remain possible?

On 30 December 2026 UTC I assessed the substitution test for Sheng Yin.
The [discriminant and residue estimate](../claims/Yin_C_G0933_v231.md#statement) applies to any product of distinct substitutions of a single strict record, even after reduction to a nonempty denominator.
It also covers the indicated products from bases of different degrees.
For example, adjoining the factor \(P(X^p)\) to the record \(P(X)\) leaves the logarithm of the sum of absolute residues at least of order \(\mu^{-1/3}\log(1/\mu)\) for every reduced integral numerator as \(\mu=m(P)\to0\), uniformly in \(p\ge2\).
Increasing the substitution exponent therefore cannot give the desired small sum even when it makes the degree arbitrarily large.

Two separate arguments address coincidences among conjugates.
The [comparison by layers](../claims/Yin_C_G0933_v232.md#statement) keeps all roots of a squarefree unit polynomial when the sizes of the fibers vary.
The [descent for irreducible units](../claims/Yin_C_G0933_v233.md#statement) gives a discriminant deficit of order at least \(\mu^{-1/3}\log(1/\mu)\) without any assumption on power degrees.
Both results allow the degree to grow.

I pause this route without subroutes at the end of the authorized round.
The residue estimate still allows extensive cancellation between terms on the circle, and the counting argument for integral lifts still allows exceptional classes.
Reconsider after resumption with an arithmetic way to select such a class or to bound the signed sum on actual records at the required weight budget.
A proposed estimate should reach the [unrestricted comparison](../claims/Yin_C_G0986_v39.md#statement) or specify how it keeps the degree within the stronger determinant bounds.
