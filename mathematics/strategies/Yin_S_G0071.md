---
author: Yin
---

# Differential equations for reciprocal polynomials and integer power sums

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a differential equation for a reciprocal polynomial, with the integer traces of its own roots, forces a positive gap above zero. Defer the general input test until a supply of approximations or interval coverings, or an opposing denominator bound, becomes available. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a usable approximation on actual records, a full opposing estimate for denominators or a forced interval covering. |

<a id="mechanism"></a>
## Comparing the two expansions of a logarithmic derivative

On 30 December 2026 UTC I selected this question under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [finite free addition test](Yin_S_G0070.md#decision) excludes its two-input construction.
The earlier cost bounds for [integral completions](Yin_S_G0048.md#signed-subsets) still require an upper estimate or another way of producing a partner.
I asked separate strategy delegates to look for a new global mechanism, a counterexample family and an arithmetic test of multiplicative composition.
The counterexample search proposed using the differential equation of a sum of two products with few distinct factors.
I selected the equation itself as an independent proof test.
It can apply without specifying a factorization, a sign change, or a decomposition into two stable parts.

For a polynomial \(P\) of degree \(N\) let \(\theta=z\,d/dz\) and \(T=\theta P/P\).
For a reciprocal polynomial with nonzero constant term the expansions satisfy \(T(z)+T(1/z)=N\).
For a monic integer input with constant term \(1\) or \(-1\), the coefficients at zero are integers.
An equation
\[
           A\theta^2P+B\theta P+C P=0
\]
gives \(A(\theta T+T^2)+BT+C=0\).
The degrees of the three coefficients and their sizes after a common normalization matter separately.
A first test asks whether the two expansions yield enough small column combinations to make a determinant of integer traces vanish.
A second asks whether the resulting recurrence has to continue beyond the tested initial segment.

<a id="extent"></a>
## What an argument for general records would need

Any polynomial admits a first order equation if its own degree is allowed in the coefficients.
Linear algebra also gives equations with a tradeoff between order and coefficient degree.
I will compare that tradeoff with the number of usable traces and the dimension of the resulting recurrence.
Special families with few distinct factors or bounded order can calibrate this comparison.
A general proof requires a compatible equation or another constraint on the same integral data for every putative shrinking sequence, possibly after passing to a justified subsequence.
The [unrestricted joint contract](../tasks/Yin_T_G0002_v1.md#contract) permits no assumption of bounded complexity.

<a id="ends"></a>
## What information is available at the two ends?

The [order two gap](../claims/Yin_C_G1004_v1.md#statement) and [order three gap](../claims/Yin_C_G1004_v7.md#statement) allow any degree of the input at a fixed bound on the degrees of the coefficients in the equation.
The latter removes two comparison solutions and obtains the contradiction from [many distinct zeros after differentiation](../claims/Yin_C_G1004_v6.md#statement).
The [finite recurrence test](../claims/Yin_C_G1004_v2.md#statement) identifies a rational solution through its first few power sums.
The comparison of [boundary logarithms](../claims/Yin_C_G1004_v4.md#statement) controls the residual function by separating its torsion points from the remaining zeros.
For the conclusion from a proportional initial agreement, the earlier [quotient estimate](../claims/Yin_C_G0345_v961.md#statement) already suffices with the two integral inputs obtained by clearing the signed product.
The [substitution of these inputs](../claims/Yin_C_G1004_v8.md#agreement) gives a shorter way of using that step without requiring an extra rational approximation.

The [prime field test](../claims/Yin_C_G1004_v3.md#statement) bounds the discriminant contributions at primes where the reduced equation has a one-dimensional solution space.
The coefficient matrix of an individual solution can have rank greater than the differential order even in this case.
The degree eight example and the guaranteed width in order two make the obstruction concrete.
I defer the modular test pending a way of forcing enough prime contributions at the actual width.

At any finite order the [linear coefficient test](../claims/Yin_C_G1004_v5.md#statement) recovers a prefix when the normalized coefficient is large enough.
Two delegates independently investigated the next difference.
One obtained the [arbitrary order gap](../claims/Yin_C_G1004_v8.md#statement) with a fixed positive lower bound on that coefficient and fixed bounds on coefficient degrees and root multiplicities.
The other obtained the [bound in terms of the Gram determinant](../claims/Yin_C_G1004_v9.md#statement) after power substitution and cyclotomic padding.
A very large substitution can attain the first numerical threshold while leaving only the constant solution over the tested length.
A [six-term family](../claims/Yin_C_G1004_v9.md#family) has a fixed order equation and preserves degrees at all powers, but every normalized equation of a given bounded width has a very small linear coefficient.
Its measure stays away from zero.

I therefore test each successive [moving initial index](../claims/Yin_C_G1004_v10.md#statement) using a [minimal initial equation](../claims/Yin_C_G1004_v11.md#statement).
This allows the largest coefficient after rescaling to occur at a different derivative order at each step.
The question is whether the factorizations starting at opposite ends impose simultaneous support restrictions on actual integer polynomials and preserve smaller equations on the separated parts.
The [estimate on separated rational functions](../claims/Yin_C_G1007_v1.md#statement) gives a different comparison in which the number of terms is fixed and multiplicities and distinct points enter separately.

<a id="arbitrary-order"></a>
## Gap at every fixed order

On 31 December 2026 UTC I adopted the [fixed order gap](../claims/Yin_C_G1004_v13.md#statement) after two independent reviews.
The [two decompositions](../claims/Yin_C_G1004_v12.md#statement) give the same list of limiting positions with multiplicity.
The operator spaces at the two ends intersect in dimensions that add up to the whole order.
Every retained interval therefore satisfies a smaller equation.
The [product formula for the multiplier](../claims/Yin_C_G1004_v13.md#places) and the [identification of the first interval](../claims/Yin_C_G1004_v13.md#first) preserve the full positive measure on descending the order.
This gives a gap for arbitrary nonzero integer polynomials satisfying the equation, including [sums of rational functions](../claims/Yin_C_G1004_v13.md#ordinary) with a fixed number of summands and a fixed bound on the number of distinct finite nonzero zeros and poles in their union.

Allowing a multiple of bounded total measure with an equation of fixed complexity still requires a [bounded length multiple](../claims/Yin_C_G1004_v14.md#statement) of the entire nontorsion part.
For [separated rational functions](../claims/Yin_C_G1007_v2.md#statement) a different argument covers growing degrees when the separation is at least a fixed positive multiple of their square.
I will test the cost of the same denominator by averaging the evaluations of all the integral numerators at its roots.
The other two tests concern one long initial interval of the equation and integral minors of the divided derivatives through growing order.
The first asks whether the last interval can be dispensed with.
The second tests the actual widths available from dimension counting.

Two earlier proposals identified arithmetic conditions whose supply is still missing.
The [single composition estimate](../claims/Yin_C_G0999_v12.md#statement) restricts how many coefficients can be occupied in a short interval for a specified integral output.
It does not give that output on a record.
For [divided differences of powers](../claims/Yin_C_G1005_v1.md#statement) the signed inverse identity gives no upper estimate for the weighted absolute sum.
I have kept both earlier directions paused pending a construction or estimate addressing those conditions.

<a id="classification"></a>
## Which families admit equations of fixed complexity?

The [least order classification](../claims/Yin_C_G1004_v16.md#statement) identifies precisely what a global equation supplies at bounded measure.
Remove all roots of unity of orders dividing a fixed integer \(L\) with their multiplicities.
After multiplication by a fixed power of \(1-z^L\), the least possible number of intervals of bounded width and coefficient length equals the least possible order of the equations, allowing a fixed bound on the degrees of their coefficients.
The proof keeps the sum of orders through the successive decompositions and [compares cyclotomic multiplicities](../claims/Yin_C_G1004_v16.md#comparison) across intervals.
I therefore stop searching for another fixed order representation without new evidence that the representation can be forced.

The [simultaneous derivative estimate](../claims/Yin_C_G1004_v15.md#statement) also applies when the order grows.
In the comparison of the full volume \(V\) with the first derivative volume \(V_1\) on records, the upper bound for \(d^{-1}\log(V/V_1)\) is \(B-G+2\mu+O(\log(2+G))\), in the notation of that result.
A lower bound \(B-(1-\eta)G\) for any fixed \(\eta>0\) on a subsequence would suffice.
The [dense example](../claims/Yin_C_G1004_v15.md#family) has full rank despite decay of the weighted volume at its tested width.
It is reducible and has fixed positive measure.
I defer further minor estimates until there is an arithmetic way to control the weights of the actual nonzero minors or to supply the [small combinations and divisibility](../claims/Yin_C_G1004_v15.md#dependence) together.

<a id="prefix"></a>
## Initial equations and growing widths

The [quantitative width bound](../claims/Yin_C_G1004_v18.md#statement) makes the multiplier uniform across measures for a fixed equation order and coefficient degree.
At measure \(H\) both the degree and the logarithmic length of each of the at most \(r\) short polynomials are at most \(\exp(C(1+H))\).
The constants are existential.
A different [joint evaluation at the denominator roots](../claims/Yin_C_G1007_v3.md#places) reduces the sufficient separation of rational functions of degree at most \(b\) from a quadratic bound to [a bound of order](../claims/Yin_C_G1007_v3.md#statement) \(b\log^2(3b)/(\log\log(3b))^{3/2}\).
Bounded multiplicities in the nontorsion part of the denominator permit a bound of order \(b\sqrt{\log(2b)}\).
I defer further reductions of that separation until there is a way to control the energy in (10) at the actual denominator or a construction on an unrestricted input.

A [single initial equation](../claims/Yin_C_G1004_v17.md#statement) covering a fixed positive fraction of the coefficients already gives, on a subsequence, a rational function of sublinear degree satisfying the original equation exactly.
Here the input has bounded measure, nonzero constant term and bounded root multiplicities.
The denominator has measure zero and a bounded number of distinct poles.
The [separate arc criterion](../claims/Yin_C_G1004_v17.md#arc) uses analytic approximation to force integer minors to vanish even when no equation is given.
The original comparison of ranks leaves a logarithmic loss.
I am testing the size of the numerator directly by comparing its interior roots with a variable Jensen region.
The general approximation problem also needs a bound for the denominator when its pole set is unrestricted.

The [variable radius estimate](../claims/Yin_C_G1004_v19.md#statement) bounds the numerator using any polynomial containing its interior roots, with multiplicity.
The cost can be expressed in terms of a boundary majorant or in terms of separate shifted rows of small width.
I assigned the test of several radii at once to separate the cost of the numerator from the remaining denominator problem.
The decisive inputs for records are still the supply of a long initial relation or of a sufficiently accurate analytic approximation and, in the latter case, the cost of the denominator.

<a id="one-end"></a>
## A gap from one end and the remaining denominator

On 31 December 2026 UTC I adopted the [classification from an initial equation](../claims/Yin_C_G1004_v21.md#statement).
For an irreducible integer input with nonzero constant term, a fixed differential order and coefficient degree on any fixed positive proportion of the initial interval suffice for a uniform Mahler gap.
At bounded measure and root multiplicity the least possible order is exactly the least number of initial intervals of bounded width and coefficient length after multiplication by a fixed power of a fixed binomial \(1-z^L\), allowing any fixed positive proportion.
The [product of two growing primes](../claims/Yin_C_G1004_v21.md#example) gives a family of cyclotomic polynomials with multiples of length two and no such initial equation.

There are now two ways to control the numerator in this application.
I used [sublogarithmic measure and then small widths](../claims/Yin_C_G1004_v21.md#approximation).
A delegate proved the stronger [general initial block estimate](../claims/Yin_C_G1004_v20.md#statement) by averaging the [upper envelopes at different scales](../claims/Yin_C_G1004_v20.md#envelopes).
Indeed in (5) of the classification take \(X=PD\) with \(m(D)=0\), initial degree \(o(\deg X)\) and fixed relative order.
The new bound gives \(m(A)\le m(P)+o(1)\) for bounded \(m(P)\), so (7) follows directly.
For a rational approximation with a general denominator one must still control \(m(D)\).
There is a [necessary lower bound on the volume](../claims/Yin_C_G1004_v20.md#absorb) of shifts of any factor carrying most of its measure.
A bound for freely chosen low degree denominators need not apply to the ones forced by the coefficient equations.

I assigned independent proof and counterexample tests for that denominator, and a separate test for larger initial blocks with a proportional intervening gap.
Those inquiries must use the actual joint polynomial relation.
A route to the full contract still requires the source of a low complexity approximation or an argument that works without one.

<a id="selected"></a>
## Which factor of the denominator is expensive?

In the [comparison at the degree of the selected factor](../claims/Yin_C_G1004_v23.md#statement), even the short determinant must be expensive when the factor carries most of an unbounded denominator measure.
At fixed order and coefficient degree a differential equation for the denominator or for its full positive measure part gives a complementary upper bound.
This forces the denominator to have measure zero once the degree ratios are sufficiently small at bounded input measure.
The input and the first row need no differential equation.
The test still requires an approximation with that restriction on the denominator.

The counterexample test gave an [exclusion for inputs with boundedly many cyclotomic orders](../claims/Yin_C_G1004_v22.md#statement), with no bound on multiplicities and allowing a residual polynomial with few distinct roots.
An explicit family whose power sums vanish on many prime progressions fails the [volume test](../claims/Yin_C_G1004_v22.md#volume).
I assigned a test on squarefree divisors of binomials at primorial orders, where the number of different orders can grow.

Using an [inward dilation](../claims/Yin_C_G1004_v24.md#statement), the compression to a chosen factor retains a resultant at the same scale and the difference of two cofactor volumes.
The [repeated root example](../claims/Yin_C_G1004_v24.md#boundary) shows that the freedom to choose a factor matters.
I assigned a test of the opposing estimate on the positive measure factors and a separate search for control of the exact integer minors.

<a id="concavity"></a>
## Separation between intervals of coefficients

The [concavity theorem](../claims/Yin_C_G1004_v25.md#statement) compares two penalties for a majorant of a logarithmic potential.
It works for every finite positive circle measure and the constant is [sharp for one point mass](../claims/Yin_C_G1004_v25.md#atom).
Using the last few increments of the shift determinant before the supports overlap, I obtained a [quantitative arithmetic gap](../claims/Yin_C_G1004_v26.md#statement) for coprime rows with no bound on their number.
For two rows, a separation ratio bounded strictly above \(\sqrt{\exp(1)}-1\) suffices.
The extra conclusion for individual divisors uses the additional [bounded length theorem](../claims/Yin_C_G0345_v1004.md#source) at its stated verification depth.
For a shrinking record, this argument restricts all such interval coverings.
A dense support need not admit a useful covering.
I assigned a test of which integrality inputs a rational construction with circle roots can satisfy.

<a id="counterexamples"></a>
## Arithmetic tests of the denominator and the two rows

The [exact gcd of coefficient minors](../claims/Yin_C_G1004_v27.md#minors) recovers the volume of shifts of any selected denominator factor after division by this gcd.
The [full denominator](../claims/Yin_C_G1004_v27.md#primes) can have unbounded excess per shift for a single irreducible cyclotomic polynomial, even when the denominator degree is sublinear.
The [positive measure part](../claims/Yin_C_G1004_v27.md#lengths) is still a possible choice for the volume comparison.

The [squarefree period argument](../claims/Yin_C_G1004_v28.md#statement) determines the exact surviving orders after projection for weights in a bounded integer alphabet.
I selected a direct translation test on the full period to address unbounded weights and prime powers simultaneously.

The [rational family](../claims/Yin_C_G1004_v29.md#statement) has circle roots and first block measure growing linearly in its width.
At [one third separation](../claims/Yin_C_G1004_v29.md#examples) even the three indicated resultants are nonzero integers.
The [least clearing cost](../claims/Yin_C_G1004_v29.md#clearing) grows linearly too.
This rules out a proof for these smaller gap ratios that uses just the sign of the logarithms of those resultants and the circle root condition.

<a id="periods"></a>
## Which observations need a common period?

The [translation and support argument](../claims/Yin_C_G1004_v31.md#statement) removes the restriction to squarefree periods and to a bounded alphabet.
It also treats an observation interval much shorter than the common period.
In particular, for a period bounded by a fixed power of the observation length, any fixed power saving in the rank suffices to recover the remaining orders.
An input of degree \(d\) can have a much larger common period.

The [simultaneous prime calculation](../claims/Yin_C_G1004_v32.md#statement) works without a period bound.
On the first fixed fraction of \(d\) indices, a representation of cyclotomic sums using even one nontorsion frequency needs rank at least a constant times \(d/\log(2d)\).
This also holds for complex polynomial weights with recurrence multiplicities.
The [two prime bound](../claims/Yin_C_G1009_v1.md#statement) gives a strict saving over counting four translates, and the [multiplier examples](../claims/Yin_C_G1009_v2.md#statement) explain why a uniform saving from bounded rank multiplication alone is unavailable.
The two prime saving does not automatically iterate.
I defer further work on that interpolation problem pending an application requiring arbitrary complex weights.

For a rational approximation the logarithmic derivative has integer multiplicities.
One equality on a prime power layer then forces [divisibility of an entire initial interval](../claims/Yin_C_G1004_v33.md#reduction), with a short loss at the end even for nonintegral bases.
Counting all visible Euler exponents costs a sum of divisors, which can exceed the total cyclotomic degree by an unbounded factor.
I selected the opposite completion of the observations, lifting the part that is invisible modulo the prime.
A strategy delegate and I arrived at the same method of splitting by prime valuations.
I sent the complete linear rank argument for two independent checks.

<a id="opposing"></a>
## The surviving arithmetic estimates

For an actual denominator of growing measure the [dilation comparison](../claims/Yin_C_G1004_v30.md#statement) leaves two possibilities after passing to a subsequence.
The denominator may have high angular density at the indicated scale.
In the dispersed case a large pairing remains after subtracting the resultant.
For unit constant coefficient this requires a large total [logarithmic proximity](../claims/Yin_C_G1004_v30.md#pairs) between numerator and denominator roots.
No opposing estimate for this quantity has been obtained.

During the review of the common obstruction I assigned two alternative tests.
The [simultaneous order example](../claims/Yin_C_G1005_v2.md#statement) gives equality of the orders generated by many powers and unit divided differences while their optimized mean squares diverge.
The example stays at positive measure bounded away from zero.
The [adjugate construction](../claims/Yin_C_G1008_v1.md#statement) attains the optimal limiting fraction of expanding eigenvalues even under an irreducibility condition, but uses a prescribed input.
It supplies no family of inputs with measures tending to zero.
I assigned a direct test of the [signed determinant proposal](../claims/Yin_C_G1008_v1.md#limits) and a separate search for a different global argument using the actual finite and infinite places.

<a id="defer"></a>
## Linear rank and the limit of the initial coefficient argument

On 31 December 2026 UTC I adopted the [linear rank theorem](../claims/Yin_C_G1004_v34.md#statement) after both [R3027](../audits/reviews/Yin_R_G3027_v1.md#confirmation-of-the-two-revisions) and [R3028](../audits/reviews/Yin_R_G3028_v1.md#confirmation-of-the-clarified-version).
The crucial new step is the [integral lift](../claims/Yin_C_G1004_v34.md#lift) with a bound on the total sum of absolute values even before cancellation.
It treats prime powers simultaneously and the bound is independent of the period.
For a cyclotomic input of degree \(d\), an integral reduced pair matching through a fixed positive fraction of \(d\) has numerator and denominator of measure zero when the sum of their degrees is at most a sufficiently small fixed fraction of \(d\).
Arbitrarily many cyclotomic orders and arbitrary multiplicities are allowed.
The direct comparison even retains a factor with few distinct nontorsion roots, with exact multiplicities.

The initial plan was to use the differential equation to obtain a rational approximation and to look for one on an unrestricted record.
The [full equation](../claims/Yin_C_G1004_v13.md#statement) and [one end](../claims/Yin_C_G1004_v21.md#statement) exclusions succeed at fixed order and coefficient degree.
There is no reason an unrestricted record should admit such an equation.
For a shrinking irreducible record the root count of its nontorsion part in the new theorem is \(d\) itself.
The improvement over the divisor sum estimate therefore settles a question about the cyclotomic inputs while leaving the common obstruction intact.

I pause this route and give priority to the [direct multiplicity test](Yin_S_G0073.md#mechanism).
Resume for a supply of an equation or approximation on the unrestricted records together with control of the actual denominator, for a proof excluding both possibilities in the [dilation test](#opposing), or for an argument forcing the [width condition](../claims/Yin_C_G1004_v26.md#statement) on the records.
Further changes to the period or the number of torsion orders alone would not meet these conditions.
