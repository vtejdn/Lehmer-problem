---
author: Yin
---

# The arithmetic tensor curve and the zeros of Euler products

<a id="overview"></a>
## Unaudited discovery overview

This reading uses OpenAI's [30 December 2026 Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.pdf), published in family 389 at commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
On 1 January 2027 UTC I checked the [retained 410-page PDF](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf), SHA-256 `a9bdcb8adadabfbbba014d8e8885e8e4bfc5081287930192ec37509689773239`.
I examined the abstract, the tensor definitions and the comparison argument in §§2–3, the start of Theorem 4.1 on p. 41, the interpolation statement on p. 151 and selected references on p. 409.
The paper builds arithmetic sections from prices of arrays with legs at specified sites.
The abstract relates the flow at finite places and the action of a compact symmetry group to incomplete Euler products.
The consequences for zeros and their multiplicities are outside this inspection.
The [series guide](../Ope26ae/readme.md#overview) records the release and the comparison with earlier works.

<a id="price"></a>
## Prescribing a Euclidean price

A price is additive on tensor products and nonincreasing under separate linear restrictions at the sites.
The convention in [§2.1, pp. 13–14](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) uses natural logarithms.
The shared-index width is Gaussian mean width, normalized to equal distance on two points and half perimeter for a triangle.
The spectral convention cites [Ope26j](../Ope26j/Yin_U001.md#ope26j-u001) with a change of logarithm.
A Euclidean price is homogeneous under positive dilation of all locations in a real Hilbert space.
The planar comparison is with [Ope26v](../Ope26v/readme.md#overview).

[Definition 2.1 and Theorem 2.2, pp. 14–15](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) state the following test.
For an integral array \(D\) let \(R_aD\) be its centered residues modulo \(2^a\).
For a rational Euclidean price \(\tau\) at positive width \(w\) put \(\varphi=\exp(\tau/w)\).
Admissibility requires \(\varphi(R_aD)\le4a\varphi(D)\) for \(a\ge2\) and \(0<\|R_aD\|_2<2^{a-1}\), using the Euclidean norm of the entire array.
The example on p. 13 illustrates that the precision of a single congruence need not increase under powering.

The theorem asserts existence of an admissible price.
It also asserts that the ordinary extensions of a prescribed rational Euclidean price to algebraic entries are homogeneous and form one Galois orbit.
For an extension \(H\) of an admissible price take a fixed number field \(F\), placement, nonzero \(F\)-tensor \(T\), finite set \(V\) of places and positive \(\delta,a_v\).
Use \(n_v=[F_v:\mathbb Q_{v|\mathbb Q}]/[F:\mathbb Q]\) and the projective height \(h(T)=\sum n_v\ell_v(T)\), where the local log norm uses the maximum entry at finite places and the Euclidean norm at infinite places.
Assume that for arbitrarily large common powers \(k\) there are \(F\)-tensors \(D_{v,k}\), allowed to vary with the place, in the formats of \(T^{\otimes k}\) satisfying
\[
  H(D_{v,k})\le k(H(T)-\delta),\qquad
  \ell_v(T^{\otimes k}-D_{v,k})\le k(\ell_v(T)-a_v).
\]
Then \(\sum_{v\in V} n_va_v\le h(T)\).
For rational tensors and the single place two the implication conversely yields the centered residue criterion.
The constants can depend on the input tensor but must stay positive and fixed as the power grows.

[Section 2.5, pp. 16–19](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=16) fixes one sufficiently large power, rebuilds approximants by selecting words and combines them across places by approximation and congruences.
An ideal multiplier controls the archimedean sizes before taking traces.
Dilation of the sites of an auxiliary tensor separates conjugate prices without changing the array entries.
The final reduction replaces an integer modulus by a power of two.
Pages 14 and 18 credit Rodgers, reference 64, for the fixed prime test and the auxiliary tensor idea.
I checked the cited [fixed prime criterion](../Rod26/readme.md#criterion) and [conjugate separation](../Rod26/readme.md#trace) in the original.
The [inspection of the two implications](Yin_U001.md#ope26af-u001) checks the proof for a given homogeneous extension assuming the dyadic test and records the converse.

<a id="local"></a>
## Local laws and the arithmetic system

[Theorem 3.1, p. 25](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) supplies a common geometric price \(H^*\) on an enlarged space and a probability law of places and local prices for each rational prime.
It requires the extension of an admissible price above and agrees with it on the Euclidean apartments.
The laws are chosen before the tensor, number field, placement and positive scale.
They satisfy
\[
  g_{v,\lambda}(T)=H^*(T)+\lambda\ell_v(T)-P_\lambda(T)\ge0,\qquad
          \sum_p\mathbb E_p g_{v,\lambda}(T)\le\lambda h(T).
\]
The lower bound holds on the support.
A full direct sum has the logarithmic sum law of the specified width.
The local restriction maps must be integral at the chosen place, and nonzero scalars add \(\lambda\log |c|_v\).
Example 3.2 computes the local price of a matrix from its elementary divisors.
[Theorem 4.1](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=41) gives a rank inequality on prescribed generic arrows, including arrows on subquotients.
[Proposition 8.6](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=151) uses disjoint regular conditions of total mass at most the available width for its joint surjectivity consequence.

The existence argument on p. 15 uses reference 61, Theorem 3.5, from [the earlier construction](../Ope26y/Yin_U001.md#euclidean-product-formula).
[That paper on p. 141](../../../literature/pdf/Ope26y.pdf#page=141) starts with the modular construction of [Ope26j, Theorem 5.8](../Ope26j/Yin_U001.md#ope26j-u001).
This dependence matters when assessing a purported new proof of a previous tensor inequality.
The present comparison identifies the statements and selected arguments only.
It supplies no verification of the full existence argument or of the later claims about arithmetic sections.

<a id="zeros"></a>
## Finite Galois labels and the explicit formula

I also inspected [Theorem 8.8(1) on p. 152](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=152) and [the notation in §8.4 on p. 154](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=154).
The theorem asserts compatible markings for finite Galois extensions, retaining unramified primes, with arithmetic Frobenius at the indicated place.
The local factor for a primitive Artin function uses a lift of arithmetic Frobenius acting on inertia invariants.
The mass at an ordinate is the signed order on the critical line.
The transform uses the inverse of the representation of the label and normalized counting on its finite group.

On 1 January 2027 UTC I also inspected [Lemma 8.10 and Proposition 8.11 on pp. 155–156](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=155) and [Lemma 8.12 with (8.6) on pp. 156–157](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=156).
The claim about finite Artin orders uses the Dedekind critical line input in reference 60 for the location and the holomorphy input in reference 52 for positivity.
The argument restricts a virtual character of orders to cyclic subgroups.
The estimate for the total local zero count retains the degrees of the representations and the field discriminant.
For bounded variation profiles with strict width margin, (8.5) gives a degree formula with a sum of Hilbert–Schmidt squares against the individual measures.

In (8.6) the time transform uses \(\exp(itx)\), and a test at zero receives the logarithm of the Artin conductor with positive sign.
For \(x=j\log p>0\) the prime term has coefficient \(-p^{-j/2}\log p\) times the trace of the \(j\)-th power of arithmetic Frobenius on inertia invariants.
The coefficient at \(-x\) uses the conjugate trace.
The archimedean term uses both eigenspace dimensions of complex conjugation and retains the full real gamma derivative at zero.
The authors use the completed functional equation, contour shifts and the partial fractions of the digamma function.
Linear combinations of these formulas are possible, but nonnegativity for each actual representation gives no corresponding assertion for a difference of representations.
The inspection records the claimed inputs for conditional tests and supplies no independent proof of the underlying critical line or holomorphy statements.
