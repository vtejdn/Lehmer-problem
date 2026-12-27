# Khai-Hoan Nguyen-Dang, Schinzel's factorization conjecture

<a id="overview"></a>
## Unaudited discovery overview

This overview uses the opening, Theorem A, the proof outline and the section locators on pp. 1–5 of the [Hexagon preprint, version 1](https://hexagonmath.org/2612.05226v1).
On p. 2 the author claims the factorization conjecture for an irreducible Laurent polynomial \(F\) over a number field after excluding geometric torsion factors.
For a vector \(a\) whose shortest nonzero orthogonal integer vector is sufficiently long, a matrix \(U\) from a fixed finite set and an integer vector \(b\) give \(a=Ub\).
The proposed irreducible factors after specialization come from factoring \(F(X^U)\) before substituting \(X=T^b\) and then removing all torsion factors.
The claim includes reciprocal polynomials and gives a lattice using the second Smith invariant of the vertex differences at full affine rank at least two.

The approach combines a field-dependent height inequality and ramification of a single factor in §§2–3 with evaluation determinants and logarithmic energy on cyclic covers in §4.
The remaining steps concern toric Bertini, choice of a plane section and descent in rank in §§5–7.
The statement has no uniform cutoff as the original Laurent polynomial varies.

<a id="edition"></a>
## Yin's source and scope

The [retained preprint](../../../literature/pdf/ND26--hexagon-v1.pdf#page=1) is Hexagon 2612.05226v1 dated 21 December 2026 on the public landing page, which lists CC BY 4.0.
The PDF has 47 pages, with matching printed and PDF page numbers.
The paper describes AI assistance on p. 5.
The [two-step Witt input](../../../literature/pdf/ND26--hexagon-v1.pdf#page=8) in §2.2 refers to the editions in references [1] and [51].
A proof of the specialization claim depends on this external input as well as the subsequent arguments.
The overview makes no acceptance decision.

<a id="inspection"></a>
## Yin's inspection of the arguments

* [The asymmetric height estimate](Yin_U001.md#nd26-u001) includes the chart conditions, the auxiliary polynomial and the exact [two-step Witt input](../Ser26/Yin_U001.md#ser26-u001).
* [The ramification argument](Yin_U002.md#nd26-u002) treats an individual nontorsion factor.
* [The analytic comparison](Yin_U003.md#nd26-u003) tests the degree captured by its conjugates on the cyclic covers.
* [The geometric construction](Yin_U004.md#nd26-u004) gives the proposed polynomial bound in toric Bertini and a common plane for all required covers.
* [The rank descent and factorization statement](Yin_U005.md#nd26-u005) assemble the earlier inputs and treat nonprimitive directions.

The [common-zero input](../AAS25/Yin_U001.md#number-field) applies to fixed coprime pairs over a fixed number field.
Each inspection distinguishes its direct evidence from the hypotheses imported from other sections.

<a id="independent"></a>
## Independent reviews and limits

[The check of §2](../../reviews/Yin_R_G2337_v1.md#finding) uses [the two Witt steps](../../reviews/Yin_R_G2334_v1.md#finding) at the recorded transcription and external verification scope.
[The review of §3](../../reviews/Yin_R_G2340_v1.md#finding) uses the [closed-disc argument](../../../claims/Yin_C_G0940_v1.md#application) in view of the [critical-radius errors](../Che09b/Yin_U001.md#increment).
[The review of §4](../../reviews/Yin_R_G2338_v1.md#finding) includes the relative discriminant inequality.
[The review of §§5–6](../../reviews/Yin_R_G2339_v1.md#finding) checks the finite normal extension and numerical intersection arguments, including the lattice inequality (1.8) in LLL82.
[The review of §7](../../reviews/Yin_R_G2341_v1.md#finding) tests the assembly at the preceding statements.
The [scalar in an additional norm formula](../JP18/Yin_U001.md#scalar) is unnecessary.
These inspections concern the identified edition and supporting inputs.
No compilation or kernel verification of the full preprint is claimed.
