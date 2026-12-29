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
| disposition | active |
| priority | Determine how the joint height grows with the number of selected labels and seek an opposing arithmetic bound that also applies with one exterior pair. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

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
