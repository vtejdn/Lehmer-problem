---
author: Yin
---

# Angular variation of products of conjugate factors across embeddings

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Compare the fluctuation forced by a growing selection of conjugate roots with the cost of making a rational function on a single shrinking record. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with an upper bound on the same divisor or an arithmetic use of the high-degree zeros on a single record. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="selection"></a>
## Which choices of conjugate factors can have low cost?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy comparison for [S58](Yin_S_G0058.md#intervals) suggested permuting the chosen roots on large alternating blocks and measuring the first Fourier coefficient of the logarithm.
The [joint height for the disk factor](../claims/Yin_C_G0980_v14.md#height) already accounts for all embeddings.
For the [single-pair minimum](../claims/Yin_C_G0904_v287.md#inverse) the limit is finite and positive.
The [sparse presentation test](../claims/Yin_C_G0904_v287.md#pairing) excludes bounded height for many disjoint pairs when their total absolute height is sufficiently small.

I will vary which conjugates enter the product, including for a polynomial with just one pair of roots off the circle.
For example choose representatives \(x_i\) of \(k\) different inverse pairs from the same polynomial and form
\[
           R(z)=\prod_{i=1}^k\frac{z-x_i}{1-x_i z}.
\]
Randomizing the embedding permutes the labels and can invert many of them.
The expected absolute logarithm of the modulus on the circle should be of order at least \(\sqrt k\) when the selected set is small relative to a block.
This test uses the distribution of the boundary logarithm across the full orbit.
[S26](Yin_S_G0026.md#mechanism) uses an evaluation on one pair of weighted products, and the [separated sums in S37](Yin_S_G0037.md#separated-sums) use finite divisibility.
Here any construction with growing support in the tested range and joint height \(o(\sqrt k)\) on every shrinking record would give a contradiction if the proposed lower bound holds.

I assigned a test of possible arithmetic upper bounds and a separate test of [the oriented alternative](../claims/Yin_C_G0345_v274.md#statement) when most positions of a full block make the same choice.
In the latter case the signs need not be freely permutable and pure permutations may contribute little variation.
I will test the fluctuation estimate and look for a normalization that retains the distinction between shrinking inputs and fixed positive measure.
If the lower bound is common to both and no such construction or distinction is available, a sharper limiting constant alone would leave the main obstruction in place.

<a id="comparison"></a>
## How the zeros affect the cost

On 29 December 2026 UTC I compared two ways to place a divisor on the selected roots.
For products of inverse factors the [independent angular integral](../claims/Yin_C_G0981_v1.md#statement) has sharp bounds in terms of the Euclidean length of the exponent vector.
The [comparison with actual embeddings](../claims/Yin_C_G0981_v2.md#statement) uses sorted arguments and even permutations.
With unit powers and \(k\to\infty\), \(k\log(2b)/b\to0\), the minimum joint height on \(k\) pairs with exponents of absolute value one, divided by \(\sqrt k\), tends to
\[
                        \frac{\pi^{3/2}}{8\sqrt 2}.
\]
The [estimate with arbitrary weights](../claims/Yin_C_G0981_v3.md#bounds) also covers large supports with zero average on each oriented block.
It gives [the same limit for the disk quotient](../claims/Yin_C_G0981_v3.md#disk) when the disk degree tends to infinity and every block has a circle root.
A block with almost all signs equal in one half can escape this comparison.
A delegate found [the necessary denominators of normalized power sums](../claims/Yin_C_G0982_v1.md#denominator) in the imbalanced case and [examples with two such blocks](../claims/Yin_C_G0982_v1.md#example) at bounded positive measure.

I allowed different positive rational powers on the individual roots, arbitrary integral multiplicities and arbitrary algebraic scalars.
When the sum of the heights of the selected points without multiplicities tends to zero, [bounded joint height forces bounded total multiplicity](../claims/Yin_C_G0981_v4.md#support).
This covers even the full set of original roots on shrinking records.
The [first two sharp limits](../claims/Yin_C_G0981_v4.md#statement) correspond to a single simple factor and a simple zero paired with a simple pole.
A delegate then determined [the minimum for two simple zeros](../claims/Yin_C_G0981_v5.md#statement).
The optimal logarithmic modulus of the scalar uses a conditional quantile depending on the ratio of their phases.
It can be approximated by [roots of algebraic units](../claims/Yin_C_G0981_v5.md#attainment), and the height of the scalar tends to a strictly positive constant.
A [third factor](../claims/Yin_C_G0981_v5.md#third) costs a further absolute amount.

The contrast with a logarithmic derivative depends on its new zeros.
A delegate showed that [mixed differences](../claims/Yin_C_G0983_v1.md#degree) still force a square root bound when the degrees of the zeros and poles grow at most polynomially in the degree of the input, over the indicated extensions.
For the [logarithmic derivative of a partial product](../claims/Yin_C_G0983_v1.md#derivative) the cost at unit weights is only \(\log k+o(1)\) on shrinking records.
Its [nonzero critical points](../claims/Yin_C_G0983_v1.md#zeros) determine the chosen set of labels.
I assigned the test of primitive integer weights of either sign.
[The logarithm of their total absolute weight](../claims/Yin_C_G0983_v2.md#bounds) still gives the leading cost on the original roots, with a possible loss up to half the logarithm of \(\log b\) plus a bounded term.
The [model with clustered points](../claims/Yin_C_G0983_v3.md#statement) realizes that loss under averaged product inequalities.
It allows the complete resultants to vary from one list to another.

I am pausing this strategy.
Choosing conjugate roots has a cost that we can also see on fixed positive measures, and changing the divisor to lower that cost breaks the argument based on the original roots.
I have no opposing arithmetic construction for general records.
I will test the strength of the comparisons on [one fixed list with many simultaneous constraints](Yin_S_G0060.md#tests) before investing further in the angular bounds.
