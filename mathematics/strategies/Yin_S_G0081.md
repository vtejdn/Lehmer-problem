---
author: Yin
---

# Integral characteristic polynomials from adjacent moves with roots of unity

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek positive total expansion tending to zero from an integral word of adjacent transformations, counting every coefficient embedding. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for control of exceptional words or the complete signed determinant, or for a construction independent of a prescribed small polynomial. |

<a id="mechanism"></a>
## The word before the spectrum

On 31 December 2026 UTC I chose a construction proposed by a strategy delegate for [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [finite precision graph tests](Yin_S_G0079.md#repetition) leave an integral output to be supplied at the size of the graph itself.
The [complete norm test](Yin_S_G0080.md#loss) leaves the task of obtaining a small equation from a given small polynomial.
I requested a different construction in which the initial data already give invertible integral matrices without a prescribed spectrum or subsequent denominator clearing.

Choose nonidentity roots of unity \(t_j\) with product one.
At two adjacent colors \(t,u\), interchange them and map their coordinates by
\[
                        (x,y)\longmapsto ((1-u)x+y,ux).
\]
Use moves and inverse moves returning the ordered colors to their initial values.
The proposed test uses the quotient of the kernel of the coordinate sum by a distinguished line.
The complete output takes the product of the characteristic polynomials over all embeddings of the cyclotomic coefficient field.
The intended gain would come from a small number of expanding directions at the embeddings carrying the expansion.
The anchoring comparison is with the [semilinear action in the Gassner representation](../audits/literature/Ven12/readme.md#moves).

<a id="test"></a>
## A test before enlarging the word length

I assigned a direct verification of the form, the signatures, the full measure estimate, a word of alternating moves and the cost of its individual factors.
In particular, test the proposal with \(N\) a product of the small primes and \(2N\) copies of the same primitive \(N\)-th root.
Each embedding is to be counted even if the resulting characteristic polynomials agree.
I singled out the [relative height bound over abelian fields](../audits/literature/AD07/Yin_U001.md#rational-base) to test whether a small spectral radius at selected embeddings can reduce this complete cost.
The rank and the conductor may grow at different rates.

<a id="relative"></a>
## Full products and individual factors

The [complete product calculation](../claims/Yin_C_G1017_v1.md#statement) uses the [Hermitian form](../claims/Yin_C_G1017_v1.md#form) to count all expanding directions with multiplicity.
In the [alternating path example](../claims/Yin_C_G1017_v1.md#path) the second embedding has positive measure tending to zero.
The individual [noncyclotomic irreducible rational factors](../claims/Yin_C_G1017_v1.md#factors) each cost at least a constant times their degree.
For any word the [relative degree bound](../claims/Yin_C_G1017_v1.md#height) excludes a shrinking positive complete product when the rank is at most polynomial in the conductor, including the proposed example with twice as many colors as the order.
The [full range proved there](../claims/Yin_C_G1017_v1.md#ranks) permits considerably faster growth.

I retained two separate tests.
For equal colors of prime order I requested an obstruction to extracting one rational factor, which need not occur with the multiplicity counted by the norm.
For fixed order six I chose alternating inverse colors and tested whether prescribed polynomials can be realized using only positive twists.
I also asked whether requiring each position to participate in boundedly many layers would restrict the possible measures.

<a id="six"></a>
## Positive words at fixed conductor

With alternating inverse sixth roots one has an [exact realization using only positive twists](../claims/Yin_C_G1017_v2.md#statement).
On the sum-zero space modulo the line, the [integral symplectic coordinates](../claims/Yin_C_G1017_v2.md#coordinates) turn the operations on two or four successive positions into elementary shears.
A [pair of inverse conjugation sequences](../claims/Yin_C_G1017_v2.md#integers) gives entries at logarithmic cost, and [the companion calculation](../claims/Yin_C_G1017_v2.md#polynomial) produces any prescribed monic reciprocal polynomial of even degree at least eight.
The complete measure is twice its measure.

Even with [boundedly many layers](../claims/Yin_C_G1017_v4.md#statement) there is an exact equivalence with the unrestricted question.
The [cyclic shift](../claims/Yin_C_G1017_v4.md#cycle) places the coefficients at given differences of indices.
The [copies along a line](../claims/Yin_C_G1017_v4.md#line) and the [parallel application of the operations](../claims/Yin_C_G1017_v4.md#parallel) give a fixed bandwidth and entry bound for both the symplectic matrix and its inverse.
On a strict record the [power substitution](../claims/Yin_C_G1017_v4.md#power) preserves irreducibility by descent of a cube under the norm.
The powered roots can merge, so no inference here treats the larger input as another record.

Both constructions begin with a polynomial already selected.
I requested a separate test of whether simultaneous locality for the matrix and its inverse can be used to bound the actual total expansion in the restricted formulation.
The positive absolute cover and a bound on the total number of transvections each have different hypotheses.

<a id="selection"></a>
## Which restrictions still allow a prescribed factor?

For equal colors of prime order, the [individual factor estimate](../claims/Yin_C_G1017_v3.md#statement) bounds the conductor times the first position of a nonrational coefficient of the relative factor.
At the ramified prime the [valuation estimate](../claims/Yin_C_G1017_v3.md#depth) requires large algebraic multiplicity of zero in the first variation after taking a power fixed by the permutation.
At fixed permutation the [count over distinct attainable reductions](../claims/Yin_C_G1017_v3.md#count) makes this condition exponentially rare in the specified range.
The [examples using powers](../claims/Yin_C_G1017_v3.md#powers) illustrate why a count of the reductions cannot exclude every word.

For the bounded layer question, the [cost of one local shear](../claims/Yin_C_G1017_v5.md#statement) can grow without bound even when the initial and final characteristic polynomials are both irreducible.
For the given placement this cost is governed by [the initial coefficients](../claims/Yin_C_G1017_v5.md#prefix).
A second [placement](../claims/Yin_C_G1017_v5.md#placement) permits large costs even with a prescribed initial polynomial.
The original transfer calculation therefore does not justify a small correction at one crossing.

I tested whether requiring a single signed cycle and a single upper shear would sharply restrict the coefficients.
The [exact minimum rank](../claims/Yin_C_G1017_v6.md#statement) in this class is attained after sufficient dilation and equals the sum of absolute coefficients minus two.
Even with at most two nonzero entries per row and per column in both directions, the [same bound on both bandwidths](../claims/Yin_C_G1017_v6.md#order) and an [arbitrarily slowly diverging rank allowance](../claims/Yin_C_G1017_v6.md#equivalence), the question is equivalent to the original gap.
One has to allow the dimension to depend on the input coefficients and on that allowance.

I pause the route.
A new test would need to control the exceptional prime-order words, prove a lower bound for the actual determinant beyond local replacement costs, or provide small expansion without choosing the desired polynomial in advance.
