---
author: Yin
---

# Integer-valued polynomials on the coefficients of a monic trace polynomial

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test a new source of nonvanishing without a prescribed threshold using simultaneous integrality on full conjugate lists. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a uniform collision or nonvanishing mechanism independent of the separation, or for a vanishing rate bound on the class of distinct powers. |

<a id="mechanism"></a>
## Nonvanishing on a single input

On 31 December 2026 UTC I selected this alternative under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [differential equation and approximation route](Yin_S_G0071.md#defer) still needs a source of long agreement with a controlled denominator on a shrinking irreducible input.
The [signed determinant test](Yin_S_G0073.md#mechanism) seeks a counterexample by high multiplicity.
I assigned a separate search for a proof mechanism that could use the integer coefficients of the given input directly.
A strategy delegate proposed the following test.

For a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records) of degree \(2g\) use the monic trace polynomial \(F(Y)=Y^g+c_1Y^{g-1}+\cdots+c_g\) with \(P(z)=z^g F(z+1/z)\).
Write \(K_g\) for the real coefficient vectors of such monic trace polynomials with every root in \([-2,2]\).
Test rational polynomials \(H\) of ordinary degree \(L\) taking integer values on \(\mathbb Z^g\).
The question is whether, on a subsequence of every shrinking sequence, some \(H\) has \(H(c)\ne0\) while its supremum on \(K_g\) is at most \(\exp(-\eta L)\) with an absolute \(\eta>0\).
The maximum principle in each inverse pair would then contradict integrality.
The [linear trace congruences](../claims/Yin_C_G0904_v306.md#statement) concern a narrower class.
Here the denominators are allowed to depend on an entire nonlinear expression in the coefficients.

<a id="separation"></a>
## What a successful choice must distinguish

A small norm alone can result from a binomial polynomial that vanishes on all relevant inputs.
I asked for a comparison with an extremal problem keeping the value at the specified point nonzero, including a bound on the degree at which separation is possible.
The first concrete test uses the [irreducible family with many equal power orders](../claims/Yin_C_G1005_v2.md#statement).
This family has a positive lower bound on its measure.
If all tests of degree at most a fixed multiple of \(g\) miss even these examples, a proof by tests of that degree must distinguish strict minimality or some additional property.
Conversely an explicit separating test on the family must be checked for its dependence on the lower bound for the input measure.
The main question allows arbitrary degrees.
The [common objective](../tasks/Yin_T_G0002_v1.md#contract) remains unchanged.

<a id="rate"></a>
## Optimal rates and the cost of using many frequencies

On 31 December 2026 UTC the first construction gave a [positive rate for an individual input](../claims/Yin_C_G1010_v1.md#statement), with a loss compared to the upper bound.
[The optimal rate](../claims/Yin_C_G1010_v2.md#statement) is exactly the total logarithmic measure.
One test works on the whole set above a prescribed positive threshold.
The sum of squares in that construction uses a single powered coefficient norm whose [range on the compact set](../claims/Yin_C_G1010_v2.md#powers) already forces high degree if the outer polynomial takes integer values on all integers.
The proof of nonvanishing requires the threshold it is meant to detect.
The optimum alone therefore gives no positive bound on shrinking records.

I retained two separate tests of the mixed algebra.
[The denominator and the number of occupied coordinates](../claims/Yin_C_G1010_v3.md#statement) both have lower bounds on the calibration family.
I asked how many distinct absolute frequencies are needed and whether the integral conditions can force vanishing without any restriction on their number.
I also asked whether one test can separate all inputs above a fixed positive threshold with polynomial degree by combining many coefficient variables.
For the gap question such a construction would still need a means of recognizing the input without assuming that threshold.

<a id="projection"></a>
## Projection can change integer values

The [bound in terms of the number of frequencies](../claims/Yin_C_G1010_v4.md#statement) on 31 December 2026 UTC excludes all sets of fewer than \(g^{1/2-\delta}\) absolute frequencies for any fixed \(\delta>0\) on the calibration family at linear degree and fixed positive rate.
This holds with arbitrary mixing inside the set.
In the [projection example](../claims/Yin_C_G1010_v4.md#projection) the discarded terms cancel an exponentially large value at the specified input.
Keeping two frequencies can preserve a small norm while losing the integer values.
The [rational span test](../claims/Yin_C_G1010_v4.md#limits) asks about short vectors modulo the span of evaluations on integral points of the whole compact set.
I requested a test of that span including every frequency.

<a id="mixed"></a>
## Separation at a given threshold

For the calibration family [one large difference of powered coefficients](../claims/Yin_C_G1010_v5.md#statement) forces a large sum of absolute coefficients in a decomposition by short vectors.
For each fixed number of steps with the corresponding allowance in degree, a summand has many mixed frequency patterns after every allowed real translation.
The [prime shifts](../claims/Yin_C_G1010_v5.md#shift) retain the original integral congruences since the functionals vanish on the translating subspace.
They do not control the norm of the resulting vector with arbitrary mixing.

The direct construction in many coefficient variables changed the degree estimate.
Fix \(0<\sigma\le1\) and count each root at most \(J\) times in the logarithmic measure.
[One integer-valued polynomial](../claims/Yin_C_G1010_v6.md#statement) works simultaneously on all integral inputs where this truncated measure is at least \(\sigma\).
Its rate is at least \(\sigma/16000\) with degree at most \(\sigma^{-1}\exp(CJ\log(2g))\).
This gives polynomial degree for fixed \(J,\sigma\).
The [height bound on individual factors](../claims/Yin_C_G1010_v6.md#cutoff) allows an increasing cutoff and gives quasipolynomial degree at every fixed positive threshold with no restriction on multiplicities.
This improves the degree cost of the powered sum of squares at the expense of the fraction of the rate.
The [projection count](../claims/Yin_C_G1010_v6.md#fibres) and the [rank argument on translates](../claims/Yin_C_G1010_v6.md#rank) supply nonvanishing after a large enough power.

For a fixed cutoff and hypothetical shrinking records repeated to reach a fixed threshold, [the same interpolation rank argument fails](../claims/Yin_C_G1010_v6.md#repetitions).
Increasing the derivative order raises the boundary cost.
I tested whether a different perturbation could remove arbitrarily many copies of a repeated factor at logarithmic cost.
In the [range of C1010 v7](../claims/Yin_C_G1010_v7.md#statement), even nonlinear perturbations with integral polynomial coefficients can remove at most a bounded number of copies.
For integer-valued coefficients the upper bound can grow as \(1+\log\log(3g)\).
The proof uses the [whole fibre of the power map](../claims/Yin_C_G1010_v7.md#fibre) and [the leading coefficient after identifying many arguments](../claims/Yin_C_G1010_v7.md#coefficient).
These estimates do not settle polynomial degree for a general test on repeated inputs.

<a id="defer"></a>
## What is needed without a supplied lower bound

On 31 December 2026 UTC I paused this route for the individual Task.
I expected arithmetic restrictions on many simultaneous evaluations to detect a nontorsion input without an initial positive threshold.
The new degree estimate still requires such a threshold before choosing the powers.
On shrinking strict records the achieved rate tends to zero and the [strict upper estimate](../claims/Yin_C_G1010_v2.md#statement) applies at every degree.
Further work on the multiplicity cutoff alone would leave this obstruction in place.
Resume with a test that forces nonvanishing from a property of the actual integral input independent of a positive measure threshold, or a mechanism to construct a nontorsion point in the common zero set of all tests above a rate tending to zero.
I assigned a fresh comparison of global mechanisms and an independent search for a construction on the refutation side.

<a id="independence"></a>
## Nonvanishing and simultaneous finite divisibility

The comparison assigned after the [threshold test](#defer) returned a different way of asking for nonvanishing.
On 31 December 2026 UTC I resumed the test with rational Laurent polynomials in representatives of the inverse pairs.
They must take integral values on every labeling of the conjugates of reciprocal units with full signed permutation group.
A test that has no multiplicatively independent algebraic zero would be nonzero on any independent representatives, without an initial positive threshold.
I do not assume that the full signed group or independence holds for all strict records.
The related test of nonvanishing on all nontorsion units with distinct powered inverse pairs would apply to [the actual records](../claims/Yin_C_G0933_v35.md#records).
I first assigned a check of the strongest possible rate under the independence condition, allowing common divisibility at every prime in the entire expression.
This uses the [single rational orbit comparison](Yin_S_G0060.md#tests) as calibration.
The simultaneous finite divisors were absent from the real inequalities of that comparison.

<a id="universal"></a>
## Which inputs have to be avoided?

The [independence condition](../claims/Yin_C_G1010_v8.md#statement) now gives an obstruction at every Laurent degree.
The test can take integral values on every labeling of each full signed reciprocal orbit, even after simultaneous division at many primes.
If it never vanishes at a multiplicatively independent algebraic tuple, the best possible exponential rate tends to zero.
[One distribution per prime](../claims/Yin_C_G1010_v8.md#local) controls the entire denominator, and [sampling without replacement](../claims/Yin_C_G1010_v8.md#sampling) compares it with a single distribution for the complex values in each dimension.
This addresses the joint divisibility of different factors in the same expression.
It uses different models at distinct places.

The [independent zero](../claims/Yin_C_G1010_v8.md#specialization) can have a nonzero finite valuation.
I therefore assigned a further test restricted to unit tuples, including whether the finite condition on an entire expression can still pay for an archimedean gain there.

<a id="threshold"></a>
## Nonvanishing on unit tuples

The [exact rate on unit tuples](../claims/Yin_C_G1010_v9.md#statement) changes the conclusion of the preceding test.
If nonvanishing is required on units with distinct signed coordinates under every common power, the best rate equals the least total measure in the corresponding integral class.
The same equality holds under multiplicative independence on units, with the corresponding class changed in both places.
The [congruence construction](../claims/Yin_C_G1010_v9.md#divisor) and the [extra prime](../claims/Yin_C_G1010_v9.md#units) attain every smaller positive rate once the separation is given.
Thus simultaneous finite divisibility can be arranged in that range.

The [power test (15)](../claims/Yin_C_G1010_v9.md#limits) still needs a collision of signed coordinates whenever the powered coefficients satisfy the specified bound.
In the class of distinct powers, [uniformly positive rates](../claims/Yin_C_G1010_v9.md#records) would already give the unrestricted gap.
The construction requires the threshold to decide which relations can be used, leaving this step circular as a proof of a uniform bound.
I pause this route.
Resume with a threshold independent way to force such a collision, a construction with uniform nonvanishing independent of the least measure, or an upper bound on the attainable rates tending to zero for the class of distinct powers.
