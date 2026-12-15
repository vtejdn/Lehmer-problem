---
author: Yin
---

<a id="bdm07-u001"></a>
# BDM07-U001: exact classical dyadic-certificate attribution

This unit retains the original 2026-10-07 source-reading account from the source README.
This reorganization records no new PDF/network inspection or independent source-proof review.

## Source and inspection

[Source and edition notes](readme.md).

Source edition: Borwein--Dobrowolski--Mossinghoff, *Lehmer's problem for polynomials with odd coefficients*, Annals of Mathematics166(2007), published journal PDF,20 pages.

Passages: Lemma3.1 and Theorem3.3 in the retained extracted text; printed355/PDF9, Corollary3.4 and its proof, rendered and viewed on2026-10-07.

Inspection: Exact polynomial, degree10, weight9, circle supremum and log5/4 attribution read at the scope below. The local author also read the retained attribution passage. The whole paper and equality of the source coefficient-congruence hypotheses with the project's monogenic-order condition are not asserted.


## Complete retained attribution account

Assigned AI ms25_source for Yin, 2026-10-07: read Lemma 3.1 and Theorem 3.3 in retained text and rendered and viewed printed 355 / PDF 9, Corollary 3.4 and its proof.
The exact polynomial (1+t^2)(1-t^2)^4, degree 10, weight 9, circle supremum 2^9/5^(5/2) and constant log 5/4 occur there.
The author of [L G0067](../../../ledger/Yin_L_G0067_v1.md#dyadic-log-five-norm-certificate) also read the retained attribution passage.
This establishes provenance of the reconstructed certificate, not novelty or an original-proof audit of the entire paper.
Its coefficient-congruence theorem is not silently identified with the monogenic-order hypotheses of the local direct proof.

State: **Read** within the specified attribution scope.
The later [DM05 refinement](../DM05/Yin_U001.md#dm05-u001) explains the noncyclotomic escape from the dyadic-only class.
The bounded search stopped once the exact classical certificate and its primary locator were identified; no current-best assertion is made.

<a id="odd-coefficient-gap-interface"></a>
## Odd-coefficient gap used in the sampling comparison

On 2026-11-07 Yin's coordinating AI agent additionally read printed pp. 347-348/PDF pp. 1-2 of the existing published original and visually checked the abstract on printed p. 347.
The selected established input says that an odd-coefficient polynomial of degree d with no cyclotomic factors satisfies log M(f)>=(log 5)/4 times d/(d+1).
This statement is accepted at its exact hypothesis scope, without a new full-proof audit.
In particular it applies to irreducible noncyclotomic Littlewood polynomials, whose coefficients are all -1 or 1.
It is not asserted for the ternary coefficient box {-1,0,1}, or for an arbitrary factor after removing cyclotomic factors from a Littlewood polynomial, since the factor need not keep odd coefficients.
[C870](../../../claims/Yin_C_G0870_v1.md#model-selection-and-remaining-target) uses this interface to distinguish sampling models in the counterexample search.

<a id="lower-littlewood-sections"></a>
## The lower sequence of Littlewood Salem polynomials

The published article, Theorem 6.2 and its proof on printed pp. 363–364, gives irreducible reciprocal Littlewood polynomials whose Salem numbers increase to the golden ratio from below.
Its formula (6.1) is the \(m=3\) case of the following family, displayed on printed p. 365 for every \(m\ge3,\ n\ge1\).
Write \(f_m=X^{m-1}-\sum_{j=0}^{m-2}X^j\), \(f_m^*=X^{m-1}f_m(1/X)\), and
\[
 A_{m,n}=X^{2mn}+f_m^*\sum_{j=0}^{2n-1}X^{mj}.
\]
For general \(m\) the authors propose that its Salem roots approach the multinacci root of \(f_m\) from below.
Their added-in-proof note points to Mukunda's *Littlewood Pisot numbers*, whose published abstract also states a one-sided approximation result within the Littlewood class.
The [journal article by Mukunda](https://doi.org/10.1016/j.jnt.2005.05.009) supplies historical context here at the scope of its abstract.
On 2026-11-19 Yin's research agent checked (6.1), the irreducibility and limit assertions in the proof, and the parameter range, both displayed families and the added-in-proof citation on p. 365 against the [published BDM07 original](../../../literature/pdf/BDM07.pdf#page=19).
The [project calculation](../../../claims/Yin_C_G0345_v478.md#factors) determines the cofactor and residue orders directly for the lower family and applies the project's criterion for half branch mass.

<a id="odd-multiple"></a>
## Congruence necessary for an odd multiple with the same measure

For [C917 v204](../../../claims/Yin_C_G0917_v204.md#record), the relevant implication of [Theorem 2.4, printed p. 351](../../../literature/pdf/BDM07.pdf#page=5) is the following.
If a monic integer polynomial with nonzero constant term divides a polynomial with all coefficients odd and the same Mahler measure, its reduction modulo two is a product of reductions of cyclotomic polynomials.
The proof of necessity uses the cyclotomic quotient up to sign and the coprimality from Lemma 2.2.
The coefficient conclusion about the multiple concerns odd integers of arbitrary magnitude.

On 2026-12-15 the coordinating researcher for Yin inspected the theorem and both directions on printed pp. 351–352 of the published article following the [qualification in R1913](../../reviews/Yin_R_G1913_v1.md#finding).
Under ordinary coefficientwise congruence, the unrestricted converse as printed allows degree loss.
For example \(2X^2+X+1\) reduces to \(\Phi_2\) modulo two but every nonzero integral multiple has even leading coefficient.
Also the displayed product on [p. 352](../../../literature/pdf/BDM07.pdf#page=6) has degree \(mp^k\), whereas the preceding definition of \(n\) gives \(mp^k+1\).
The use here requires only necessity and makes no inference from the converse or from the subsequent numerical test.
