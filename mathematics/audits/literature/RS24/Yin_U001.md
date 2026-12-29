---
author: Yin
---

# A Gaussian mass bound from every sublattice volume

<a id="rs24-u001"></a>
<a id="mass"></a>
## Theorem 1.2 at reciprocal logarithmic width

On 29 December 2026 UTC I checked the statement of [Theorem 1.2, p. 2](../../../literature/pdf/RS24--arxiv-v6.pdf#page=2) and the conventions on [pp. 9–10](../../../literature/pdf/RS24--arxiv-v6.pdf#page=9) in [Regev and Stephens-Davidowitz, v6](readme.md#edition).
Use natural logarithms and identify the span of a rank-\(n\) lattice \(L\) with \(\mathbb R^n\), \(n\ge1\).
The determinant of a sublattice with basis matrix \(B\) is \(\sqrt{\det(B^\top B)}\).
The hypothesis covers all additive subgroups, including those of smaller rank.
If every such determinant is at least one, setting \(t=10(\log n+2)\) gives
\[
  \rho_{1/t}(L)=\sum_{y\in L}e^{-\pi t^2\|y\|^2}\le3/2.
\]
This includes the origin.
On [p. 26](../../../literature/pdf/RS24--arxiv-v6.pdf#page=26) the proof passes from Proposition 4.14 for stable lattices to the general result by projecting onto successive quotients in the canonical filtration.
The lower bound on covolumes allows contraction of those quotient lattices to determinant one.
The sum of their normalized factors is an orthogonal direct sum of stable lattices.
I checked the statement and this reduction, and read parts of the preceding discussion.
I accept Theorem 1.2 as an established input in this scope without auditing the entire proof of Proposition 4.14 or its convex geometry inputs.

For a lattice \(J\) with [least slope](../../../claims/Yin_C_G0926_v5.md#slope) at least \(\log\gamma\), \(\gamma>0\), apply the theorem to \(L=J/\gamma\) since all rank-\(k\) volumes scale by \(\gamma^{-k}\).
In particular for \(a\gamma\ge t\),
\[
 \sum_{0\ne y\in J}e^{-\pi a^2\|y\|^2}
       \le \tfrac12\exp\big(-\pi(a^2\gamma^2-t^2)\big).
\]
Indeed the bound at equality follows by removing the origin, and the rank-one condition gives \(\|y\|\ge\gamma\) for the extra factor.
This supplies an input for estimating the nonzero dual terms in [Gaussian summation on the recurrence lattice](../../../claims/Yin_C_G0986_v7.md#gaussian).
No statement about signed sums on a specified coset follows without accounting for the translation phases.
