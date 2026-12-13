---
author: Yin
---

# What an eventually periodic replacement has to preserve

<a id="vg24-u001"></a>
## The limit after conjugation

Yin's coordinating agent and research delegate directly examined selected passages of the [recorded edition](readme.md#edition) on 13 December 2026 UTC.
This is a selected proof inspection of the use of representations in §4, especially [pp. 21–25](../../../literature/pdf/VG24--arxiv-v1.pdf#page=21), against the statement, zero construction and references of the paper.
The observations do not constitute a full proof audit or a determination of the truth of the announced Salem bound.
No author confirmation or erratum is assumed.
The [field question in VG19](../VG19/Yin_U001.md#real-case-proof-obligations) concerns a different argument.

Write \(x_s=\gamma_s^{-1}\in(0,1)\) for the positive zero of the finite section and \(P_\beta\) for the minimal polynomial in the paper.
Grant the existence of embeddings carrying \(x_s\) to \(r_s\) with \(r_s\to\omega\) and \(|r_s|\le\rho<1\).
In (4.26) the small positive quantity has a greedy expansion with a late first digit.
For a finite or eventually periodic expansion the conjugation in cases (i) and (ii-1) has a direct justification.
A periodic tail of period \(q>0\) is a rational expression with denominator \(1-x_s^q\), and its image has nonzero denominator \(1-r_s^q\).
In case (ii-2) the original expansion need not be eventually periodic.
A field embedding alone need not preserve a limit taken in the original absolute value.

Suppose the replacement in (4.29) gives
\[
 -P_\beta(x_s)=\sum_{j\ge u_s} a_{s,j} x_s^j,\qquad
 |a_{s,j}|\le m_s ,
\]
where the sequence is eventually periodic and \(u_s\) may initially be any integer.
After conjugation, for \(u_s\ge0\),
\[
 |P_\beta(r_s)|\le m_s\rho^{u_s}/(1-\rho).
\]
Thus (4.33) needs joint control of the two parameters of **the same representation**.
It suffices that \(m_s\) stay bounded and \(u_s\to+\infty\), or more generally that \(m_s\rho^{u_s}\to0\) along a subsequence.
The conclusion \(P_\beta(\omega)=0\) would then follow by continuity.

<a id="height"></a>
## The height comparison in (4.30)

On [p. 23](../../../literature/pdf/VG24--arxiv-v1.pdf#page=23) Theorem 4.11, applied for each \(s\) separately, supplies a finite alphabet for that base, assuming the exclusion of unit-modulus conjugates.
The cited [Kala and Vávra, KV19, arXiv:1709.04143v1, Theorem 1.1, p. 1](https://arxiv.org/pdf/1709.04143v1#page=1) has that order of quantifiers.
We checked the statement here and use no part of its proof.
The theorem supplies neither a common alphabet across the bases nor a late start in a prescribed alphabet.

On [p. 24](../../../literature/pdf/VG24--arxiv-v1.pdf#page=24) the identity (4.30) is stated after specialization at \(X=x_s\).
Clearing a nonzero denominator at that value only identifies two polynomials modulo the minimal polynomial of \(x_s\).
Reducing a numerator by the section relation can change the digits.
Even a polynomial identity would give only two upper bounds on a common height, of the form \(H_*\le 2((2^d-1)H+2^d)\) and \(H_*\le3m\).
They do not give the asserted upper bound on \(m\).
This is a failed inference, independently of any proposed correction to the indexing in the displayed representations.
The switch between \(P_\beta(\gamma_s)\) and \(P_\beta(x_s)\) can be treated by a fixed digit shift using reciprocity and leaves this issue intact.

<a id="start"></a>
## The leading position in (4.31)

Even if a common alphabet is granted, a lower bound depending on \(\gamma_s\) need not stay positive merely because \(\gamma_s\to\beta>1\).
For a signed alphabet the leading digit can be partly cancelled by later digits.
The proof would have to exhibit eventually periodic representations for which the leading-position estimate is uniform.
A separate representation satisfying just one of these requirements does not suffice.

Reference [42] in the [printed list](../../../literature/pdf/VG24--arxiv-v1.pdf#page=27) is Frougny, Pelantová and Svobodová.
The checked [FPS11, arXiv:1102.5683v2, §4, Theorem 4.3, p. 12](https://arxiv.org/pdf/1102.5683v2#page=12) concerns parallel addition.
The theorem and remark numbers used in the text instead match [5], Baker, Masáková, Pelantová and Vávra, [BMPV17, Theorem 4 and Remarks 5–7](https://pure-oai.bham.ac.uk/ws/files/77660048/Baker_et_al_On_periodic_representations_in_non_Pisot_bases_Monatshefte_fur_Mathematik_2017.pdf#page=5).
That covering construction addresses the leading position of an expansion.
It supplies no simultaneous eventual periodicity assertion for the present family in that construction.
[Theorem 18](https://pure-oai.bham.ac.uk/ws/files/77660048/Baker_et_al_On_periodic_representations_in_non_Pisot_bases_Monatshefte_fur_Mathematik_2017.pdf#page=13) gives a necessary condition.
For a real base \(\gamma>1\), if **every** element of \(\mathbb Q(\gamma)\) admits an eventually periodic representation with a common weak greedy constant and a fixed finite alphabet in the field, then \(\gamma\) must be Pisot or Salem.
That quantifier does not decide the behavior of the single prescribed value at each base.
These statements incorporate the typography and implication checks from [R1760](../../reviews/Yin_R_G1760_v1.md#finding), with the superscripts on p. 24 and the printed p. 12 of BMPV17 checked again.
These comparisons concern the cited statements and construction, without auditing their full proofs.

The related assertion in [DVG21, arXiv:2012.15135v3, Theorem 1.4, pp. 3–4](https://arxiv.org/pdf/2012.15135v3#page=3) does not independently justify this step by the argument on [p. 10 following (3.1.3)](https://arxiv.org/pdf/2012.15135v3#page=10) and [pp. 12–13 before Proposition 3.5](https://arxiv.org/pdf/2012.15135v3#page=12).
The same height and representation issues arise there.
The reversal argument in [DVG18, arXiv:1902.09814v1, §5.2, Lemma 4 and Proposition 6, printed pp. 19–20](https://arxiv.org/pdf/1902.09814v1#page=20) concerns polynomial factors at a finite stage.
It does not by itself identify a limiting conjugate.
We use no collective irreducibility assertion from that discussion.

<a id="radius"></a>
## A separate constant in Lemma 4.7

On [p. 15](../../../literature/pdf/VG24--arxiv-v1.pdf#page=15) set \(Y=e^{\pi/a}\).
The derivative of \((Y-1)/(Y(2Y-1))\) has numerator \(1-2(Y-1)^2\) over a positive square.
The maximum at \(Y=1+1/\sqrt2\) therefore equals \(3-2\sqrt2\), approximately \(0.171573\), differing from the printed \(0.171784\ldots\).
The maximizer used for the disk is unaffected.
The [independent check of the local analytic proof](../../reviews/Yin_R_G1758_v1.md#finding) also verifies this computation.
Its scope excludes the representation and limit argument.
