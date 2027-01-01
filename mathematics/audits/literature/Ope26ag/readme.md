---
author: Yin
---

# Lattice modifications and spaces of sections on the arithmetic tensor curve

<a id="overview"></a>
## Unaudited discovery overview

This reading uses OpenAI's [30 December 2026 Paper VII.A](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.pdf), published in family 389 at commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
On 1 January 2027 UTC I checked the [retained 434-page PDF](../../../literature/pdf/Ope26ag--atc-2026-12-30.pdf), SHA-256 `d35d9898c4128f64ece511df55dfd8a3a558ffea84029f49c5cb9900751ff9c9`.
I read the abstract, the opening statements and proof outline on pp. 1–6, and the indicated parts of §§12, 36 and 37.
The paper organizes successive changes of lattices at marked positions into chains called galleries.
Their lengths in time enter a polarization on a geometric cycle.
The construction produces quotients of ambient tensor objects, with ranks related to a top intersection number.
The [price and local laws of Paper I](../Ope26af/readme.md#local) enter the setup.

<a id="sections"></a>
## Independent positions and local interpolation

[Theorem 1.1 on pp. 3–4](../../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) uses balanced shrinking and expanding lists from Lemma 4.1 and the ordinary ranges and reserves of §36.
It makes simultaneous choices for a finite collection of words, subwords and prescribed variants.
The rank statement is a normalized limit, with the marking measures and component multiplicities retained.
Multiplication for disjoint subwords is surjective in the generic category.
A square of quotient maps induces the product already at finite resolution by killing the sum of the two kernels tensored with the other ambient factor.

Part (iii) estimates how much of each sample lies outside the specified section space over a valuation interval.
The discussion on p. 4 distinguishes this from exhaustion of the space at a receiving prime.
Such exhaustion needs a lower estimate there with control of the total ranks used.
[Proposition 12.5 on p. 131](../../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=131) compares arithmetic graphs for specified states and outputs with harmonic model colength.
See also [Theorem 36.2 on p. 328](../../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=328) for the common choices and [Proposition 37.3 on p. 342](../../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=342) for the folded counts on both parts, strict order margins and large enough measuring primes for a fixed inventory.
These statements by themselves identify no polynomial interpolation matrix with integral entries simultaneously realizing specified errors in a power basis.
This is a reading of the stated interfaces and selected arguments, without a proof audit of the full construction.
