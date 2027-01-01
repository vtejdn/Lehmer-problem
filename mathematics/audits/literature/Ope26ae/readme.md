---
author: Yin
---

# The arithmetic tensor curve. A guide to Papers I–XXIX

<a id="overview"></a>
## Unaudited discovery overview

This reading uses OpenAI's [30 December 2026 guide](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf), published in family 389 at commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
On 1 January 2027 UTC I checked the [retained 36-page PDF](../../../literature/pdf/Ope26ae--atc-2026-12-30.pdf), SHA-256 `4e03a23c246925a13d7eea46c098f607282eefc59ad1be32da501afff854cb45`.
I read the opening overview, §1.1 on p. 2, the comparison in §7.2 on p. 29 and the paper inventory.
The [published table of papers](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md) lists 29 numbered papers and ten lettered companions.
The guide describes a stack attached to a number field, a real flow, sections and degrees.
The intended analogy is with Frobenius orbits on a curve over a finite field.
On marked positions a finite place has period equal to the natural logarithm of its norm and an infinite place gives a fixed point.
The guide also describes comparisons involving Euler products, Galois representations, automorphic forms, periods and heights.

The construction starts with a Euclidean tensor price satisfying a condition on centered residues.
[Section 1.1](../../../literature/pdf/Ope26ae--atc-2026-12-30.pdf#page=2) directs the reader to [Paper I, Theorem 2.2](../Ope26af/readme.md#price).
[Section 7.2](../../../literature/pdf/Ope26ae--atc-2026-12-30.pdf#page=29) leaves equivalence of the resulting curves with all their additional structures for different choices of price open.
The two tests of independent positions and specialization in this project concern [VII.A](../Ope26ag/readme.md#sections) and [VII.B](../Ope26ah/readme.md#specialization).

<a id="version"></a>
## Comparison with the earlier tensor papers

I compared the following upstream paths through the GitHub connector, using the [31 December merge](https://github.com/openai/math/pull/12).
For each row the Git blob identifier of `build/main.tex` is the same at the cited earlier revision and at `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
The current upstream PDF identifier also agrees with the Git blob identifier computed from the bytes of the earlier retained PDF.
No inference about other files or all revisions between the two commits is required.

| Earlier work | Previous revision | Main TeX blob | PDF blob |
| --- | --- | --- | --- |
| [Ope26j](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026) | `0a7d702b` | `0a77d073455e0aad605714aed0fc009598b633a6` | `cb65493f4f15f8bfd72137a14c37a96dae2e2c3e` |
| [Ope26k](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) | `0a7d702b` | `c9f3e651efefe398c041b98ee0825b394d040f81` | `f0c06d5cc92f3feba11e4b48a36d86a559be1d62` |
| [Ope26v](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) | `25d68c07` | `440a38e44279db31aef0cc1d03dd94debf1e7a81` | `5dcc41feb6cfc201c1fe3c93bf2bb8a5de74cfbf` |
| [Ope26w](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026) | `25d68c07` | `35e2df39e877a246ec713b755ec3d49077cfd6c3` | `45f394bf58f3f027c66693ba81d364f7a7e49c59` |

The [family verification catalogue](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) lists eleven comparator statements.
Its list does not identify a separate comparison for Paper I, Theorem 2.2 or for the two Theorems 1.1 in VII.A and VII.B.
I read the catalogue for scope and did not inspect, build or check Lean code for this family.
None of the claims of the guide are accepted here solely on the basis of the catalogue.
