---
author: Yin
---

<a id="ked24-u002"></a>
# Common zeros in the recurrence of Lemma 5.1

On 15 December 2026 I compared [the journal and preprint editions](readme.md#editions), including [journal p. 50](../../../literature/pdf/Ked24.pdf#page=9) and [arXiv v3, p. 6](../../../literature/pdf/Ked24--arxiv-v3.pdf#page=6).
In both, Lemma 5.1 asserts that any nonzero common zero of two different terms of a monic integral polynomial sequence satisfying
\[
            P_n=(X^2-4X+1)P_{n-1}-X^2P_{n-2}
\]
must be an algebraic unit.
The displayed hypotheses permit a fixed factor.

For example, set \(P_0=X-2\), \(P_1=(X-2)(X^2+1)\), and continue by the recurrence.
The leading term comes from the first product at each step, giving a monic polynomial of degree \(2n+1\).
Every term is integral and divisible by \(X-2\).
The common root \(2\) is nonzero and is not a unit.
In the source argument, vanishing of both specialized coefficients in the two-term expansion prevents the inference that the corresponding powers agree.

[Ked26, printed p. 6, footnote 2](../../../literature/pdf/Ked26.pdf#page=7) explicitly flags the missing exclusion of roots common to every term in Ked24.
The adjacent Lemma 3.10 in Ked26 treats a different recurrence.
For a use of either expansion one must check the common-zero case and any specialization where the two characteristic roots coincide.
The [next implication in Ked26](../Ked26/Yin_U002.md#ked26-u002) has a separate issue involving unit roots.

For the ring appearing in [Ked24 (2.2)](../../../literature/pdf/Ked24.pdf#page=5), [Ked26, printed p. 5, footnote 1](../../../literature/pdf/Ked26.pdf#page=6) also specifies the left-hand presentation and qualifies the comparison of the two presentations by inversion of two.
This records the author's qualification, without using that ring isomorphism as an input.
The inspection concerns the common-root inference and these two notices.
It does not decide the subsequent applications to specific polynomial sequences or the main theorem.
