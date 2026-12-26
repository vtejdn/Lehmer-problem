---
author: Yin
---

# Signing discrepancy with a dimension-independent bound

<a id="signing"></a>
## Statement and applicability

For Sheng Yin on 2026-12-26 UTC, a research delegate located the [first arXiv version](readme.md#edition) during a search for Komlós discrepancy, linear rounding and convolution columns.
I checked the title, version, Euclidean normalization, strict constant and quantifiers of [Theorem 1.1, p. 1](../../../literature/pdf/GFL26--arxiv-v1.pdf#page=1) in the original.
I also checked the incidence specialization on page 2, the proof outline on page 3, the transform on page 4 and the reduction to the symmetric target in Section 2.

**Definition.**
For an \(m\)-by-\(n\) real matrix \(V\) with columns \(v_j\), its signing discrepancy is
\[
 \operatorname{disc}(V)
 =\min_{\sigma\in\{-1,1\}^n}\left\|\sum_{j=1}^n\sigma_j v_j\right\|_\infty .
\]
The norm is the maximum absolute coordinate in \(\mathbb R^m\).
For all positive integers \(m,n\), the theorem gives \(\operatorname{disc}(V)<3\sqrt{2\pi}\) whenever each \(\|v_j\|_2\le1\).
No bound on row lengths or relation between the dimensions is required.

I accept this external theorem at statement and applicability depth for finite real columns, including truncations of any real square-summable sequence and its shifts after scaling by the common norm when nonzero.
The result applies to any subset of the columns.
The theorem chooses one sign per column, with no prescriptions on individual signs.
Rounding a general fractional input and passing to all rows require separate arguments.
The theorem alone does not give a strict bound below one after a unit diagonal is restored.
I found no concrete objection to this use in the inspected sources and have not audited the complete proof.
