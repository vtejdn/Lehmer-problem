---
author: Yin
---

# Sha23: disk Rouché theorem from the Princeton lecture notes

The existing bibliography entry Sha23 identifies Jacob Shapiro's *Complex Analysis with Applications*, Princeton MAT330, Spring 2023.
The [pre-existing local PDF](../../../literature/pdf/Sha23.pdf) has the actual title-page dates “Created: January 27 2023” and “Last Typeset: May 14, 2023.”
It was reused for this reading; no new acquisition or earlier acquisition date is claimed.
The [existing complete contents transcription](../../../literature/contents/Sha23.md) supplies the section navigation and keeps its own scope.
The selected printed and PDF page numbers agree.

[Yin_U001](Yin_U001.md#sha23-u001) retains Corollary 7.44 on page 83, its short proof continuing on page 84, and the multiplicity convention of Theorem 7.43 on page 81.
This supplies the ordinary disk form of Rouché's theorem, without a whole-course proof audit or any new project polynomial application.

<a id="fourier-scope"></a>
## Fourier conventions on the circle

For [C926 v36](../../../claims/Yin_C_G0926_v36.md#sources), use the full-circle definition at the top of [p. 97](../../../literature/pdf/Sha23.pdf#page=97).
The two upper limits below (8.1) would give incorrect coefficients even on a constant.
[The source check in R1835](../../reviews/Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) records the normalization, the open-annulus issue in Lemma 8.4 and the limitation of the delta substitution on p. 100.
The [multiplier argument](../../../claims/Yin_C_G0926_v36.md#multiplier) uses absolute convergence and full-circle orthogonality.

<a id="polynomials"></a>
## Polynomial zeros and the disk maximum principle

On 31 December 2026 UTC I checked the statements in the retained May 14, 2023 Princeton notes for attribution in arguments that also prove the needed polynomial cases directly.
[Theorem 6.33 and Corollary 6.34, p. 54](../../../literature/pdf/Sha23.pdf#page=54) give existence of a complex zero for a nonconstant complex polynomial and the factorization by its roots with multiplicities.
[Corollary 7.52, p. 88](../../../literature/pdf/Sha23.pdf#page=88) excludes an interior maximum of the modulus of a nonconstant holomorphic function.
For a polynomial on a closed disk use continuity and compactness to obtain a maximum, then apply the corollary on the open disk.
A constant polynomial has the same modulus on the boundary.
This is a check of the statements and their use on disks, without an audit of the analytic proofs.
