---
author: Yin
---

# Differential equations for reciprocal polynomials and integer power sums

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a differential equation for a reciprocal polynomial, with the integer traces of its own roots, forces a positive gap above zero. Determine what equation or substitute is available for a general record. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Control the numerator recovered from an initial equation and test the height of unrestricted rational approximations from the actual coefficients. |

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
