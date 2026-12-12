---
author: Yin
---

# The first detecting precision of a Salem residue class

<a id="finding"></a>
## Independent whole-proof finding

On 2026-12-12T05:34 UTC a reviewer acting for Yin outside the development of version 196 checked its three sections against the written proof and the cited results of version 194.
The reviewer read the identical draft and fixed text and consulted the independent review of version 194, with no development discussion or prior finding on version 196.
The precision bound and the nonvanishing assertion hold for each nonempty class of order \(h>2\).

The label condition excludes opposite members of an inverse pair from the same class.
On sending a chosen root to \(\tau\), the logarithm of the complex absolute value of a subset-product divided by \(\log\tau\) reads off the signed membership of that root and its inverse.
These signs determine every subset choosing at most one member of each pair, including each Galois translate of the cluster.
Consequently the \(D\) embeddings of the product field give distinct subsets among the \(2^a\binom{m}{a}\) candidates.
Transitivity gives each root the same incidence count \(aD/d\) in this orbit, and a conjugate product has positive logarithmic absolute value precisely for subsets containing \(\tau\), where it equals \(\mu\).

Inertia preserves the selected cluster, so the local product lies in the maximal unramified subfield.
On this subfield Frobenius generates the local Galois action and permutes the labels by \(p\)-th powering.
Its first \(f\) cluster products are distinct by signed membership, and its \(f\)-th iterate returns the original product.
Hence the chosen completion of the product field has residue degree \(f\) and ramification index one, even if the order of the residue of the product itself is smaller than \(h\).

The cluster is nonempty and contains no complete inverse pair, so its product has infinite order and its principal-unit logarithm is nonzero by the Salem criterion.
As \(L_\omega\in pO\) in an unramified field, \(s\) is a positive integer.
The element \(\delta^{ch}=B^{ch}\) lies in \(1+pO\) at odd \(p\), and at two the square of \(B^h\in1+2O\) lies in \(1+4O\).
At these depths the linear logarithm term has uniquely least valuation, which gives \(v_p(\delta^{ch}-1)=v_p(ch L_\omega)=s+v_p(c)\).
The absolute norm of this nonzero integer of the product field is divisible by \(p^{f(s+v_p(c))}\).
Multiplying the archimedean triangle bounds over its \(D\) embeddings gives the upper bound \(2^D\exp(ch\,aD\mu/d)\) for the same absolute norm.

Frobenius preserves \(s\), so the two summands of \(D_\omega\) have respective valuations \(s\) and \(s-1\).
Thus the individual coefficient first survives at \(b=s\).
For all \(e\ge s+2\lceil\log_p d\rceil+1\) the stable formula applies at this precision.
In that formula one may take \(n\equiv1\bmod p^s\) and independently prescribe \(n\) modulo the common multiple of the prime-to-\(p\) label orders.
At consecutive prescribed exponents, the resulting character matrix is Vandermonde with unit determinant because the nodes have distinct reductions.
Therefore an identically zero trace residue would force every coefficient to vanish, contradicting the surviving class.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Detecting precision](../../claims/Yin_C_G0147_v196.md#bound) | Full degree and precision inequalities and the stable nonvanishing quantifiers. |
| [Finding](#finding) | [Degree and height](../../claims/Yin_C_G0147_v196.md#orbit) | Injectivity on admissible subsets, exact local orbit and global conjugate average. |
| [Finding](#finding) | [Field norm](../../claims/Yin_C_G0147_v196.md#norm) | Non-torsion, logarithmic valuation at every prime and comparison of both sides of the norm. |
| [Finding](#finding) | [Stable differences](../../claims/Yin_C_G0147_v194.md#stable) | Unramified cluster logarithms, Frobenius coefficients and the stable range used here. |
| [Finding](#finding) | [Separation at the nodes](../../claims/Yin_C_G0147_v194.md#orders) | Distinct residue nodes prevent cancellation of the nonzero coefficient as a sequence in the index. |
| [Finding](#finding) | [Salem criterion](../../claims/Yin_C_G0147_v194.md#salem) | Non-self-inverse labels have nonzero logarithm by the inverse-pair test and the local logarithm kernel. |
