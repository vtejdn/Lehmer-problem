---
author: Yin
---

# Integral corrections with cyclotomic poles and a fixed reduction

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after the bounds for prescribed leading coefficients. Resume with simultaneous low cost representatives of the required simple poles on arbitrary shrinking records. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a way of forcing a small integral representative or a large rational leading coefficient on arbitrary shrinking records. |

<a id="mechanism"></a>
## Prescribe the reduction of a rational function

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed a test under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I selected this route after comparing the eligible strategies again.
The [two end constructions](Yin_S_G0091.md#completion) give no bounded logarithmic determinant with nonzero remainder.
The earlier [correction at a period](../claims/Yin_C_G0992_v10.md#statement) controlled discrete values or absolute residues in one presentation.
Here the denominator can have arbitrary cyclotomic factors and multiplicities, with an exact reduction at the chosen prime.

For a shrinking reciprocal record \(P\) of degree \(d\), take a prime \(p>d\), put \(R=dP-XP'\), and seek an integer Laurent polynomial \(E\) and a cyclotomic product \(C\) such that \(E/C\) reduces to \(R/P\) in \(\mathbb F_p(X)\).
The polynomial \((PE-CR)/p\) retains the required poles over the original orbit when divided by \(PC\).
An upper estimate for the positive logarithmic integral of \(E/(pC)\) of order \(o(\log(1/m(P)))\) on a suitable subsequence would suffice by the [whole pole bound](../claims/Yin_C_G0904_v309.md#orders) and the [circle estimate](../claims/Yin_C_G0992_v1.md#circle).

Test the minimum support required by the actual reduction and the cost of the same powers with their actual signs.
In particular, two different binomial denominators allow two groups of orders.
A large number of terms by itself gives no lower bound for the signed logarithmic integral.
Curtail the support test if this distinction persists, unless an additional restriction uses the small total measure of the original polynomial.

<a id="degree"></a>
## Dependence on the original degree

On 1 January 2027 UTC I adopted the [primitive order test](../claims/Yin_C_G1028_v1.md#statement) for arbitrary auxiliary multiplicities.
The [boundary family](../claims/Yin_C_G1028_v1.md#example) permits a bounded signed cost and requires growing support at large measure.
The [separate section bounds](../claims/Yin_C_G1028_v2.md#statement) exclude a small centered Euclidean norm for any fixed number of binomial denominators on shrinking records.
They do not justify adding the logarithmic integrals of the sections to estimate the full integral.
I curtail that use of the support count.

The [compression preserving the residue at every original root](../claims/Yin_C_G1028_v3.md#statement) gives a sparse denominator with a bound on its span before common division.
On the other hand [a minimal subsum and a determinant at the same prime](../claims/Yin_C_G1028_v4.md#statement) restrict the multiplicity of the reduced roots and the number that can occupy a coset.
I combined these tests using the same denominator for both purposes.
The [resulting estimate for the actual signed integral](../claims/Yin_C_G1028_v5.md#statement) gives a lower bound of \(\tfrac18\log\log\log d-O(1)\) throughout the prime range in (3) there.
For larger primes (4) retains a quantitative restriction.
This leaves open the existence of an opposing upper bound under the hypotheses on the original orbit.

I assigned a test of the remaining primes using the two conjugates in the equation obtained by eliminating the rational scalar.
The [fixed support theorem](../claims/Yin_C_G0933_v58.md#statement) charges a fixed positive power of the field degree.
Before proceeding further, check both the varying support and that field cost on the same pair.
The [radical construction](Yin_S_G0095.md#mechanism) tests a different source of integral expansions on the same orbit.

<a id="moduli"></a>
## Which restrictions on the field and the modulus matter?

On 1 January 2027 UTC the [test at two conjugates](../claims/Yin_C_G1028_v6.md#statement) bounded the prime and constrained any relation mixing the two rows.
The restriction to a fixed number of groups in that test requires both an extra growth hypothesis and the stated relative Jacobian input.
I used [two applications of an asymmetric estimate](../claims/Yin_C_G1028_v7.md#statement) to obtain the signed lower bound for all primes above the degree, without that group restriction.
The [leading coefficient estimate](../claims/Yin_C_G1028_v8.md#statement) isolates the part of this argument which also works over arbitrary fields with no constraint on the other poles.
These uses retain the [reported verification assumptions for two Witt steps](../claims/Yin_C_G1028_v7.md#sources).

I then tested arbitrary integer moduli, with all prime powers and ramification included, and allowed the field of the correcting coefficients to vary.
The [geometric comparison](../claims/Yin_C_G1028_v9.md#statement) bounds repetitions of the whole radical after projection.
This restricts the additional factors of a denominator to binomials in few directions at the required scale.
A [finite quotient estimate](../claims/Yin_C_G1028_v11.md#statement) retains multiplicities at every prime divisor of the modulus.
The [simultaneous estimate for translated binomials](../claims/Yin_C_G1028_v10.md#statement) charges one rational subsum for each direction, even when many constants coincide after reduction.
I used a single rational relation which stays short during the projection.
Its derivative already accounts for all factors dividing that relation.

Together these estimates give a [lower bound for simple poles with a prescribed leading coefficient](../claims/Yin_C_G1028_v12.md#statement), even with a small height contribution from other nontorsion poles.
For the [integral congruence](../claims/Yin_C_G1028_v12.md#correction) the mean signed cost over the coefficient field is at least \(\tfrac18\log\log\log d-O(1)\) for every \(M\ge d\) under the small measure and power degree hypotheses.
This is the actual cost after summation.
An upper construction on a subsequence of every shrinking sequence of strict records with cost \(o(\log\log\log d)\) would contradict its existence.
The lower bound itself supplies no such construction.

<a id="rotation"></a>
## Differences of trace representatives

A strategy delegate proposed subtracting a trace representative from its substitution at \(X^p\), so that the trace congruence could cancel many overlapping coefficients.
The [grid calculation](../claims/Yin_C_G1028_v13.md#statement) transfers a small cost to an ordinary correction if the actual remainder is short.
This covers the centered choice at every period.
The two tests of literal truncation there show why one needs another argument for unrestricted changes of the representative.

I used the [difference under rotation by a primitive root of unity](../claims/Yin_C_G1028_v15.md#statement) to remove a function of \(X^p\) outright.
The two orbits coincide modulo the maximal ideal.
The [full ring modulo the prime](../claims/Yin_C_G1028_v15.md#rotation) retains enough information to control the second orbit with its multiplicities.
This gives the same lower bound of \(\tfrac18\log\log\log d-O(1)\) for the [trace difference with arbitrary integral changes](../claims/Yin_C_G1028_v15.md#trace), even over varying number fields.
It also gives a bound with coefficient \(1/16\) for the more general [congruence with an invariant summand](../claims/Yin_C_G1028_v15.md#invariant).
For a prescribed denominator the congruence still requires clearing every nonzero finite pole of the sum after reduction.
I stop the search for an improvement by widening the support of a trace lift alone.

<a id="weights"></a>
## Which residues can occur at the auxiliary poles?

The [integer weight test](../claims/Yin_C_G1028_v14.md#statement) is stronger in a different range.
Consider simple fractions with residues \(a_x x/M\), integer \(a_x\), and \(a_x=1\) along the original orbit.
If \(\sum a_x^2\le M(\log M)^A\) for fixed \(A\), under the height and Laurent correction hypotheses of (4) there the finite cost divided by \(\log\log M\) tends to infinity.
A signed sum on the circle cannot compensate for this finite contribution to the joint height.
The proof uses the integrality of a first power sum divided by its index.
The [phase example](../claims/Yin_C_G1028_v14.md#limits) shows why the same argument leaves open noninteger weights.

I asked a strategy delegate to test roots of unity as weights on moving unit poles.
The upper target is simultaneous integrality of the divided power sums, small total height of the extra poles and a small enough number of weights to keep the circle cost low.
This question requires an actual construction or a separate obstruction even when the first-coefficient method fails.
A second search concerns new counterexample families outside the exclusions for a bounded number of terms.
I also requested a check of the actual combined gain and loss at overlapping frequencies in the [arithmetic tensor strategy](Yin_S_G0012.md#tensor-witt-rigidity).
The [differential comparison](Yin_S_G0095.md#comparison) is paused pending a direct signed estimate.

<a id="mean"></a>
## Arithmetic restrictions on phases and on individual coefficients

The [derivative rounding and removal argument](../claims/Yin_C_G1028_v16.md#statement) initially needed a large least prime divisor in one of the exclusions.
A [single rotation](../claims/Yin_C_G1028_v17.md#subgroup) works on all the relevant cosets at once.
The [occupied coset bound](../claims/Yin_C_G1028_v18.md#statement) then covers every modulus, with growth in terms of the modulus.
The [comparison of local evaluations with quotient lengths](../claims/Yin_C_G1028_v19.md#comparison) gives a different estimate in terms of the orbit size.
Together these prove the [phase moment bound](../claims/Yin_C_G1028_v21.md#phases) without the asymmetric estimate.
At bounded total measure and with the stated small budget on extra poles, the number of distinct units required is at least a constant times \(M(\log\log d)^{1/8}\) when \(\log M\ge(\log d)^\delta\) for a fixed \(0<\delta\le1\).
Consequently the indicated upper target using simultaneous integral moments and \(O(M)\) phases fails even when small primes divide the modulus.

The [single point bound](../claims/Yin_C_G1028_v20.md#statement) allows any order and a multiplier in a varying extension.
It also gives the remaining range for a [truncated average of heights at a full orbit](../claims/Yin_C_G1028_v21.md#statement).
These uses of the asymmetric estimate retain the [reported verification conditions](../claims/Yin_C_G1028_v20.md#input).
An integer and its reciprocal each have a large logarithm of the absolute value at infinity when their height is large.
A rational scalar can have comparable numerator and denominator.
Test that case by comparing the retained leading terms across different embeddings before charging the discarded coefficients.
This distinguishes a new option for a rational residue from a change of the phase alone.
It remains essential to find an upper construction on arbitrary shrinking records, or to curtail this route if the additional freedom still offers none.

The [spectral comparison of power intervals](../claims/Yin_C_G1031_v1.md#statement) tests the new arithmetic tensor input under [two rational hypotheses](../claims/Yin_C_G1031_v1.md#input).
The positive difference for aligned first order tests leaves mismatched overlaps to be checked together.
The [higher order conditions](../claims/Yin_C_G1031_v1.md#orders) require additional arithmetic information.
I requested a bounded test on overlapping slots, without changing the status of [S12](Yin_S_G0012.md#tensor-witt-rigidity).
After comparing the eligible strategies again, I selected the [signed cyclic family](Yin_S_G0096.md#mechanism) and a separate test of the branch sets of integral algebraic functions.
The central obstruction for arbitrary shrinking records remains.

<a id="rational"></a>
## Rational coefficients and overlapping frequencies

I adopted [the single point estimate for rational scalars](../claims/Yin_C_G1028_v22.md#statement) after both independent reviews.
The argument deals with comparable numerator and denominator by comparing terms at different embeddings and, in the second case, subtracting a rational quotient after [proving its rationality](../claims/Yin_C_G1028_v22.md#rational).
The evidence limits for the asymmetric estimate and both Witt steps remain in force.
This closes the scalar test without an upper construction on the original records.

The comparison requested for the arithmetic tensor input led to a [simultaneous estimate for value readings](../claims/Yin_C_G1031_v2.md#statement).
It includes a dyadic example with unbounded mismatched contact, proved independently of the global comparison.
I then used [two signed tests](../claims/Yin_C_G1031_v3.md#statement) to obtain a uniform positive difference when the explicit arithmetic error is sufficiently small.
In particular the test covers bounded width ratios tending to one and \(Nh\to0\), with \(h\) the height of the unit and \(N\) the largest index.
This conclusion assumes the rational comparison on the two coordinate lines.
The algebraic powers being tested have order one, zero finite weights and identity metric.
The global proof of the spectral theorem remains unverified here.
There is no reason from these results to reactivate [the earlier arithmetic tensor program](Yin_S_G0012.md#tensor-witt-rigidity).

I pause the simple pole construction.
The bounds on the cost apply to prescribed data, while the central implication that a shrinking sequence would provide those data at low cost remains open.
A further test needs such an arithmetic construction or a different way of producing a large value with limited finite support from the original records.
