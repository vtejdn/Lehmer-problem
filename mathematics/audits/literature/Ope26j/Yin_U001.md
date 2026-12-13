---
author: Yin
---
# OpenAI: planar spectral functionals and two-error tensor stability

<a id="ope26j-u001"></a>
## Two-error half-perimeter lower bound beyond bipartite cut ranks

This unit inspects the [9 December 2026 preprint edition](readme.md), Section 1, Theorem 1.1 and Corollary 1.2, printed/PDF pp. 2--4 (`build/main.tex` lines 125--335 at upstream commit `0a7d702ba75db81ba09de7600adeefcd637588c1`).

Let \(S\subset\mathbb R^2\) be a nonempty finite set of points in the Euclidean plane.
A placed complex tensor on \(S\) assigns a finite-dimensional complex vector space with a specified basis to each point of \(S\), grouping multiple legs at the same point together.
A tensor restriction applies a separate linear map at each point of \(S\).
In a direct sum on \(S\), each summand occupies disjoint coordinate blocks at every point of \(S\).
For any nonempty subset \(I\subseteq S\), let \(\Delta(I)\) denote half the perimeter of the convex hull of \(I\), equal to the segment length when \(|I|=2\) and zero when \(|I|=1\), and let
\[
D_I(d)=\sum_{j=1}^d\bigotimes_{x\in I} e_j
\]
be the shared-index diagonal tensor (a wire when \(|I|=2\)), tensored with one-dimensional unit factors on \(S\setminus I\).
Using binary logarithms \(\log=\log_2\) (as normalized in this preprint; companion preprints [Ope26k](../Ope26k/readme.md) and [Ope26l](../Ope26l/readme.md) rescale by \(\ln 2\) to natural logarithms), put
\[
w(Y)=\sum_\nu \Delta(I_\nu)\log_2 d_\nu
\quad\text{for}\quad
Y=\bigotimes_\nu D_{I_\nu}(d_\nu).
\]

Theorem 1.1 asserts two properties:
1. There exist compatible ordinary spectral functionals \(H\) on complex placed tensors across nonempty finite subsets \(S\subset\mathbb R^2\) (derived from [Ope26i](../Ope26i/readme.md), Theorems 1.1 and 5.3) such that \(H(D_I(d))=\Delta(I)\log_2 d\), where for \(\Delta(S)>0\) one has \(H=\Delta(S)\log_2\varphi_S\) with \(\varphi_S\) equal to \(1\) on nonzero simple tensors and \(0\) on zero, monotone nonincreasing under tensor restrictions, multiplicative under tensor products, and additive on block-disjoint direct sums.
2. Writing \(\mathcal P=\mathcal P_2\) for the pointwise supremum of \(H\) over all such compatible complex systems on the plane, let \(Y\) be any tensor product of shared-index diagonals \(D_{I_\nu}(d_\nu)\) on subsets of \(S\) (so \(H(Y)=\mathcal P(Y)=w(Y)\)), and let \(D_Y\) be the total number of coordinate entries of \(Y\), including zeros.
   For any integers \(b\ge 0\) and \(q\ge 1\) and any entrywise decomposition
   \[
   Y=Z+G+L,\qquad Z\in 2^{-b}\mathbb Z,\quad G\in 2^q\mathbb Z,
   \]
   set \(\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)\) and \(\beta=b/(b+q)\), where \(\|\cdot\|_F\) is the Euclidean entry norm.
   Whenever \(\alpha+\beta<1\), Theorem 1.1 gives
   \[
   (1-\alpha-\beta)\bigl(\mathcal P(Y)-\mathcal P(Z)\bigr)
   \le (\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y+\Delta(S)\log_2 3.
   \]

Corollary 1.2 deduces from \(Y^{\otimes n}=Z_n+G_n+L_n\) (proof checked directly on printed/PDF p. 3) that if \(b_n/q_n\to 0\) and \(\|L_n\|_F/\|Y\|_F^n\to 0\), then \(\liminf_{n\to\infty}\mathcal P(Z_n)/n\ge w(Y)\); if \(Z_n\) is a sum of \(2^{o(n)}\) tensor restrictions of products of two-point wires on \(S\), at least one wire product has weighted wire length at least \(n w(Y)-o(n)\).
On a unit equilateral triangle \(S=\{x,w,y\}\), a shared \(d\)-state index \(D_S(d)\) has half-perimeter cost \(\frac{3}{2}\log_2 d\), whereas every bipartite partition of \(S\) into two nonempty subsets collapses \(D_S(d)\) to a \(d\times d\) identity matrix of rank \(d\) and cut cost \(\log_2 d\), missing the additional \(\frac{1}{2}\log_2 d\) geometric cost entirely.

For Yin on 2026-12-13 UTC the inspection covered the statements of Theorem 1.1 and Corollary 1.2, the deduction from [equation (1.1) on p. 3](../../../literature/pdf/Ope26j.pdf#page=3) and the triangle comparison on pp. 1–4.
The coordinating agent checked the displayed label directly.
For the separate matrix theorem see the independent examination of [Theorem 2.1, p. 6, in R1677](../../reviews/Yin_R_G1677_v1.md#finding), including its diagonal specialization.
The internal proof of the modular and Euclidean stability estimate in later sections (`Theorem modular:thm:modular-hyper`) and the external planar spectral existence proof in [Ope26i](../Ope26i/readme.md) were not audited here; associated Lean files are excluded under default audit scope.
Any formal Claim relying on Theorem 1.1 must first audit those uninspected proof sections.

Applicability and limits for Lehmer's problem:
- For a rational entry of reduced odd denominator \(q_0^u>1\), clearing denominators gives a distance of at least \(1/(q_0^u2^b)\) from \(2^{-b}\mathbb Z\).
  This test needs a denominator in the actual observed entry.
  It cannot distinguish an input with [the same observed trace data](../../../claims/Yin_C_G0910_v16.md#filters).
- Equation (1.1) charges \((\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y\).
  For a unit triangle with \(D_Y=d^3\) and a proposed saving \(B=\mathcal P(Y)-\mathcal P(Z)\), the [threshold calculation](../../../strategies/Yin_S_G0013.md#inputs-and-obstructions) depends on the size of \(B\) relative to \(\log_2 d\).
  For a diagonal of size \(K\), the [estimate on sums of wire products](../../../claims/Yin_C_G0928_v8.md#wires) excludes a contradiction via those upper bounds for \(K\) tending to infinity, independently of Theorem 1.1.
