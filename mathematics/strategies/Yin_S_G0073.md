---
author: Yin
---

# Repeated nontorsion factors of signed monomial determinants

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | The [fixed rank criterion](#equivalent) is equivalent to the full gap. I paused this use after the [mixed rank test](#defer) and assigned the two new constructions. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a quantitative arithmetic bound on simultaneous orders or contractions, or an example independent of a small prescribed factor. |

<a id="mechanism"></a>
## Comparing multiplicity with the row norm bound

On 31 December 2026 UTC I chose a construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [adjugate calculation](../claims/Yin_C_G1008_v1.md#statement) gives a sharp expanding fraction for a prescribed polynomial.
Its limit depends on the very measure the construction would need to make small.
A strategy delegate proposed the [signed determinant test](../claims/Yin_C_G1008_v1.md#limits).
It starts with two lists of nonnegative integers and signs and asks for high multiplicity among the factors that emerge.
For
\[
           D_n(z)=\det(\epsilon_{ij}z^{a_i b_j})_{1\le i,j\le n}\ne0
           \qquad(\epsilon_{ij}\in\{-1,1\}),
\]
a zero of infinite multiplicative order with multiplicity \(k\) supplies a positive logarithmic measure at most \(n\log n/(2k)\).
Thus \(k/(n\log n)\to\infty\) suffices for the counterexample alternative of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
There is no requirement that the growing order be concentrated at a prescribed algebraic number.
An upper bound of order \(n\log n\) would exclude this construction by that estimate.
It would leave the full objective open.

The earlier [group determinant comparison](Yin_S_G0003.md#route) starts with an input and needs a uniform gain after normalization.
The [integral pencil construction](Yin_S_G0041.md#route) requires control of all exterior contributions of a moving spectrum.
Here one nontorsion factor of an integral scalar determinant suffices if its order is large enough.
The cost of all other factors has already been included in the row norm bound.
I manage this multiplicity question separately.

<a id="first"></a>
## Separating the exponent scales

I asked for a direct test of the largest multiplicity permitted by the [short relations of the exponent matrix](../claims/Yin_C_G0147_v308.md#statement), including examples with coincidences of permutation exponents.
A reason to test this first is that an exposed integral direction of small width limits the exponent of an actual factor before specialization.
An expansion in well separated digits might supply many such directions.
With dependent digits they may all collapse to the same direction.
The second test concerns the local orders of all the invariant factors of the matrix at once.
A single large order may still give too small a total.
I will compare an upper estimate on the number of large orders with explicit families and also test whether signs and repeated exponents can force many large orders together.

<a id="orders"></a>
## Which families can have large multiplicity?

The first tests on 31 December 2026 UTC gave quite different restrictions.
[Separated digits](../claims/Yin_C_G1008_v2.md#statement) allow a bound from an actual direction in the space of exponent arrays.
The examples there also show why this approach can leave just the original direction.
The estimate on the number of large local orders proposed in (11) fails.
In the [sign matrices at 2](../claims/Yin_C_G1008_v3.md#statement), all orders from zero to \(s\) occur with equal multiplicity, even for the corresponding constant vectors.
The total order there is of size \(n\sqrt{\log n}\).
For the exact translated Vandermonde identity a corner determinant [bounds the translation](../claims/Yin_C_G1008_v3.md#corner).
The [count of equal columns after triangularization](../claims/Yin_C_G1008_v5.md#statement) bounds the entire order for diagonal entries with the specified power relation.
A [scalar example](../claims/Yin_C_G1008_v5.md#limits) shows why equality of columns need not detect other cancellations.

I also tested whether a tensor product could magnify the normalized order, or a Wronskian could accumulate the orders of many derivatives.
[The tensor identity](../claims/Yin_C_G1008_v4.md#tensor) already holds up to monomial scalings when the assumed equality holds at just one point of infinite order.
The normalized order cannot increase beyond the largest factor ratio.
[The four groups of minors](../claims/Yin_C_G1008_v4.md#minors) restrict the cost of realizing the Wronskian itself with small coefficients.
This left the [asymmetric interval](../claims/Yin_C_G1008_v4.md#limits) when one works with a short ternary factorization of the matrix polynomial.
I asked for an exact cost comparison there and for a test of whether each weighted kernel separately has enough ternary relations.
A separate possibility is to realize the determinant by a larger linear system with auxiliary variables.
This changes which entries have to be small and requires counting all the additional variables.

<a id="equivalent"></a>
## The multiplicity question has the same scope as the full gap

On 31 December 2026 UTC I found that controlling the determinant after adding auxiliary variables requires the full scalar inequality.
For fixed primitive \(P\) of positive total logarithmic measure \(\mu\) with \(P(0)\ne0\), the [largest exponent of that factor](../claims/Yin_C_G1008_v7.md#statement) is asymptotic to \(n\log n/(2\mu)\).
This is true already with row exponents in \(\{0,1\}\).
The construction uses a small integral multiple of \(P^u\) and its first Hankel determinants.
It imposes [simultaneous equations for the powers of the digit base](../claims/Yin_C_G1008_v7.md#digits).
The binary equations cost little enough to reach the upper estimate with its leading constant.
The [two new rows and columns](../claims/Yin_C_G1008_v7.md#signs) allow the remaining zeros to be filled at negligible cost.

For the first test I expected that many high orders would force a more expensive representation than the elementary determinant bound detects.
This does happen for particular realizations.
[The exact cost in two weighted kernels](../claims/Yin_C_G1008_v6.md#statement) distinguishes bounds on maximal minors from actual bases for a prescribed split.
[Random weights](../claims/Yin_C_G1008_v8.md#statement) at the indicated scale allow separate ternary bases, but the paired polynomial has small order.
The probability estimate for enlarged independent boxes concerns the joint event of both bases and sufficiently high multiplicity.
These restrictions on direct realizations leave room for the construction with extra equations.

I then fixed the degree \(d\) first.
[One pair of exponent lists](../claims/Yin_C_G1008_v9.md#statement) now works uniformly for irreducibles of that degree with \(0<\mu\le1\).
Put \(n=\lceil d^2(\log d)^{18}\rceil\), \(h=\log\log d\), \(r=\lfloor\sqrt n/h\rfloor\).
At exact corank \(r\), the largest common exponent of \(P\) in all minors of size \(n-r+1\) is asymptotic to \(n\log n/(2r\mu)\).
The proof uses the [shift volume for powers](../claims/Yin_C_G1008_v9.md#volume) and the [transposed equations](../claims/Yin_C_G1008_v9.md#transpose).
Thus a bound \(O(\sqrt n\,h\log n)\) at a single rank and the prescribed lists would settle even the unrestricted gap.

I selected a test of what the common vanishing conditions impose across the conjugates.
The null spaces on both sides satisfy simultaneous linear conditions for a long initial interval of Taylor coefficients.
I asked whether ranks of their mixed exterior powers or positivity of their pairings could supply the missing uniform estimate.
The decisive test is whether these quantities distinguish long vanishing with small positive measure from the same analytic behavior without that arithmetic hypothesis.

<a id="defer"></a>
## Ranks and the missing arithmetic estimate

I paused this use on 31 December 2026 UTC after the [mixed exterior rank test](../claims/Yin_C_G1008_v10.md#statement).
I expected the common orders at every conjugate to force many independent conditions whose cost might add.
The [rank formula](../claims/Yin_C_G1008_v10.md#rank) depends on the number of distinct points and permits both large losses at low exterior powers and full independence at high powers.
The [reciprocal example](../claims/Yin_C_G1008_v10.md#example) permits vanishing of the specified mixed Hermitian pairings at each individual conjugate, even though the required off-diagonal directions span the whole coefficient space.
The [conditional construction](../claims/Yin_C_G1008_v10.md#conditional) also has full coefficient support.
It presupposes shrinking records and gives no general same-point vanishing at nonreal roots off the circle.

These dimensions do not give a lower estimate for the size of the surviving contractions.
The equivalent multiplicity question remains open.
Resume with an arithmetic lower bound of the required size on a shared collection of nonzero contractions, a different bound for the common order, or a construction that does not start with a prescribed small input.
The [multiplicative convolution](Yin_S_G0075.md#mechanism) and [rational parametrization](Yin_S_G0076.md#mechanism) tests now seek independent inputs.
