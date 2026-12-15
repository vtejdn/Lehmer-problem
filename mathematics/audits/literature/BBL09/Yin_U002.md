---
author: Yin
---

# Determinant stability in the preprint of Borcea, Brändén and Liggett

<a id="determinant"></a>
## The statement used for positive semidefinite coefficients

On 2026-12-15 UTC the coordinating researcher for Yin checked the [retained preprint](readme.md#edition), arXiv:0707.2340v2, at [Proposition 3.2 and (6), p. 15](../../../literature/pdf/BBL09--arxiv-v2.pdf#page=15) after the independent check reported in [R1972](../../reviews/Yin_R_G1972_v1.md#finding).
With Hermitian positive semidefinite \(A_j\) of the same size and Hermitian \(B\), the proposition asserts real stability of
\(\det(B+\sum_j z_j A_j)\) unless it vanishes identically.
It also asserts coefficient nonnegativity when \(B\) is positive semidefinite.
The [stability convention](../../../literature/pdf/BBL09--arxiv-v2.pdf#page=9) here uses the open upper half-plane in every variable.

<a id="proof-issues"></a>
## Two defects in the proof on page 15

In the line calculation let \(P=\sum_j\lambda_j A_j\) be positive definite and \(H=B+\sum_j\mu_j A_j\) Hermitian.
The preprint takes a square root \(Q\) of \(P\) and uses \(\det(P)\det(tI+QHQ^*)\) for \(\det(tP+H)\).
For \(P=4,\ H=1\) these give \(4t+16\) and \(4t+1\), respectively.
Factoring the positive square roots on the left and right would instead put \(P^{-1/2} H P^{-1/2}\) in the inner determinant.

The last sentence of the proof identifies coefficients with products of principal minors of the given matrices.
With \(m=1,\ A_1=B=I_2\), the polynomial is \((1+z_1)^2\).
Every principal minor of the given matrices is one.
Their products cannot give the linear coefficient two.

<a id="specialization"></a>
## Scope of the accepted input

The two failures affect the displayed argument in this edition.
[R1972](../../reviews/Yin_R_G1972_v1.md#finding) verified the entire needed specialization at the [matrices of C934 v21](../../../claims/Yin_C_G0934_v21.md#proof) directly.
For \(Z=\operatorname{diag}(z_j)\) and rectangular complex \(V\), a kernel vector \(h\) of \(I+V^* ZV\) would satisfy
\[
                        \sum_j \Im(z_j)|(Vh)_j|^2=0
\]
by taking the imaginary part of the quadratic form.
If each \(\Im(z_j)>0\), this gives \(Vh=0\) and then \(h=0\).
The expansion of \(\det(I+VV^*Z)\) in the same argument gives the coefficients as the principal minors of the single matrix \(VV^*\).
They are nonnegative since this matrix and its principal submatrices are positive semidefinite.
These facts verify exactly the use of (6) in that claim.

This check covers the stated source passage and this specialization.
It makes no assessment of the whole stability theory, the correctness of a different edition, or the authors' position on these observations.
The [Newton inequality in U001](Yin_U001.md#bbl09-u001) concerns a separate result.
