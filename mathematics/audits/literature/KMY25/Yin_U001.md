---
author: Yin
---

<a id="kmy25-u001"></a>
# Zero-mass vertices and estimates over the positive support

<a id="defect"></a>
## The restriction needed in Lemma 10.1

On 15 December 2026 I checked the [August author version](readme.md#author-version) used in [C345 v934](../../../claims/Yin_C_G0345_v934.md#kmy) and [arXiv:2404.14628v2](readme.md#arxiv-version) used in [C917 v103](../../../claims/Yin_C_G0917_v103.md#sources).
[Minhao Liu, ELVIA, report 1, Problem 1](https://elvia-atlas.org/atlas/cases/math2025-0161.html#problem-1) identifies the defect and suggests restricting the graph to vertices of positive weight.
The [retained report](../../../literature/pdf/Liu26/math2025-0161.html#problem-1) describes its own status as pending independent review.
I checked the finite example and the application below directly.

In [arXiv v2, Definitions 1–4, pp. 13–14](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=13), a GCD graph has finite vertex sets \(V,W\subset\mathbb N\), a measure \(m\) with finite singleton masses, and an edge set \(E\subseteq V\times W\) with product measure.
There are also divisibility conditions specified by prime data, which may be empty.
For positive edge mass the density is \(\delta=m(E)/(m(V)m(W))\).
At fixed prime data the quality is a fixed positive multiple of
\(\delta^{2+\tau}m(V)m(W)\), where \(0<\tau<1/100\).
Zero edge mass gives zero quality.
Subgraphs use the same measure.

[Lemma 10.1, pp. 22–23](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=22) requires either a lower bound for the neighborhood mass of every vertex or a strict quality increase with the same prime data.
For a vertex in \(V\) the bound is \(\delta m(W)(1+\tau)/(2+\tau)\), and on the other side the roles reverse.
Take trivial prime data, \(m(1)=1,\ m(2)=0\), \(V=\{1,2\}, W=\{1\}, E=\{(1,1)\}\).
The isolated vertex violates the lower bound while every subgraph has quality at most one, the original quality.
Deleting that vertex cannot give the strict inequality on p. 23.
This failure also applies to the [author version at the same lemma](../../../literature/pdf/KMY25--author-2024.pdf#page=22).

Keep only positive-mass vertices on both sides before passing to the maximal subgraph of [Lemma 8.6](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=16).
The vertex masses of the two sets, the product edge mass and all the remaining divisibility conditions are preserved.
The fixed [positive-support calculation](../../../claims/Yin_C_G0345_v934.md#positive-support) verifies the strict inequality for a failing vertex of positive mass.
In particular the deletion has relative mass \(x>0\) on its side, a necessary hypothesis for the strict step.
Subsequent restrictions of these vertex sets cannot reintroduce a zero-mass vertex.
A zero weighted sum can be treated separately before using a graph of positive edge mass.

<a id="application"></a>
## Effect on the earlier finite sum

In [arXiv v2, Proposition 7.2, p. 10](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=10) take the [weights of C917 v103, (2)–(4)](../../../claims/Yin_C_G0917_v103.md#sources).
Specifically \(Q=H\), \(N\ge2H\) and \(\psi(q)=q/N\) on the occupied orders \(\mathcal E\subseteq[1,H]\), with zero elsewhere through \(H\).
The graph on [p. 19](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=19) has weights \(m(q)=\varphi(q)\psi(q)/q\), positive precisely on \(\mathcal E\).
The restriction keeps the sum over \(\mathcal E^2\) and \(\Psi(H)=2\sum_{q\in\mathcal E}\varphi(q)/N\) unchanged.
For \(0<\varepsilon<1,\ C\ge1,\ y,t,s\ge1\) the conditions \(D(q,r)\le y\) and \(L_t(q,r)\ge1/s\) for retained pairs involve only the selected orders and their own values of \(\psi\).
Their definitions are on [p. 7](../../../literature/pdf/KMY25--arxiv-v2.pdf#page=7).
Equivalently, one can retain only the occupied pairs on the left of the nonnegative estimate for strictly positive weights, let the other finitely many weights tend to zero and keep the same implicit constant, which depends only on \(\varepsilon,C\).
Thus the zero-mass issue requires no change to the stated estimate used by v103.

This inspection supplements [R1667](../../reviews/Yin_R_G1667_v1.md#finding) for this dependency and does not change the earlier review's scope.
It verifies the restriction and the matching of hypotheses, without auditing the entire proof of Proposition 7.2, Theorem 2 or the journal version.
The [larger-radius variance argument](../../../claims/Yin_C_G0345_v934.md#large-radii) is a project deduction.
