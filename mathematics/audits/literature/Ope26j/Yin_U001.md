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

Inspection scope (2026-12-13, for author Yin): direct reading of the exact statements of Theorem 1.1 and Corollary 1.2, the deduction of Corollary 1.2 from equation (1.2), and the three-point equilateral-triangle cut-rank comparison on printed/PDF pp. 1--4.
The internal proof of the modular and Euclidean stability estimate in later sections (`Theorem modular:thm:modular-hyper`) and the external planar spectral existence proof in [Ope26i](../Ope26i/readme.md) were not audited here; associated Lean files are excluded under default audit scope.
Any formal Claim relying on Theorem 1.1 must first audit those uninspected proof sections.

Applicability and limits for Lehmer's problem:
- Because \(Z+G\) has entries in \(2^{-b}\mathbb Z\), an arbitrary rational entry with an odd prime denominator \(q_0\ge 3\) lies at Euclidean distance at least \((q_0 2^b)^{-1}\) from \(2^{-b}\mathbb Z\); thus a fixed dyadic scale \(b\) detects bounded odd denominators when \(\|L\|_F<(q_0 2^b)^{-1}\), whereas arbitrarily large prime denominators \(q_0\gg (2^b\|L\|_F)^{-1}\) require all-place adelic comparison ([Ope26k-U001](../Ope26k/Yin_U001.md#ope26k-u001), [Ope26l-U001](../Ope26l/Yin_U001.md#ope26l-u001)).
- The error term \((\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y\) scales linearly in \(\log_2 D_Y\), so applying equation (1.2) to integer-polynomial or Frobenius tensors of unbounded degree \(d\) requires either \(\alpha+\beta=o(1/\log D_Y)\) or packet/trace compression keeping the tensor format \(D_Y\) controlled at the measure scale \(1/m(P)\).
