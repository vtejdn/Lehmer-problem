---
author: Yin
---
# OpenAI: four-corner rectangle tensor prices of finite Fourier character tables

<a id="ope26o-u001"></a>
## Rectangle placement, character-table maximality and Toeplitz contrast

This unit inspects the [24 November 2026 preprint edition](readme.md#edition), Section 1 Theorems 1.1--1.2 (printed/PDF pp. 1--2), Section 2 Theorems 2.1--2.2, Lemma 2.3 and Proposition 2.4 (printed/PDF pp. 6--10), Section 3 Lemmas 3.1--3.2 (printed/PDF pp. 11--13), Section 7 Corollary 7.5 (printed/PDF p. 36), and Section 8 Theorem 8.1 and Corollary 8.2 (printed/PDF pp. 36--39).

All logarithms in `Ope26o` are to base two.
Over an algebraically closed field \(k\) of arbitrary characteristic, Section 2 associates to every nonzero \(N\times N\) matrix \(M\) over \(k\) the four-legged diagonal-operator tensor
\[
C_M(e_x\otimes e_y)=M_{xy}\,e_x\otimes e_y,
\]
placing the two copies of the row label \(x\) at the left corners \(A=(-W/2,L/2)\), \(A'=(-W/2,-L/2)\) and the two copies of the column label \(y\) at the right corners \(B=(W/2,L/2)\), \(B'=(W/2,-L/2)\) of an \(L\times W\) rectangle (\(L,W\ge 0\)).
Write \(P_M(L,W)=H(C_M;A,B,A',B')\) for the planar spectral price of Theorem 2.1 (imported from [Ope26i](../Ope26i/readme.md), Theorem 1.1 and Propositions 3.3 and 5.2).
Collapsing height or width recovers matrix rank and entry support simultaneously:
\[
P_M(0,W)=W\log_2\operatorname{rank} M,
\qquad
P_M(L,0)=L\log_2|\operatorname{supp} M|.
\]

Theorem 2.2 proves that every nonzero \(N\times N\) matrix over \(k\) satisfies \(P_M(L,W)\le\bigl(L+\sqrt{L^2+W^2}\bigr)\log_2 N\), while for the character table \(F_G\) of any finite abelian group \(G\) of order \(N\ge 1\) invertible in \(k\),
\[
P_{F_G}(L,W)=\bigl(L+\sqrt{L^2+W^2}\bigr)\log_2 N.
\]
By contrast, any \(N\times N\) permutation or invertible diagonal matrix uses a single shared \(N\)-valued label across all four corners and has price \((L+W)\log_2 N\), so at unit width \(W=1\) and aspect height \(L=3/\sqrt{\log_2 N}\) the character table already exceeds every diagonal or permutation matrix by a positive constant independent of \(N\) and of \(\operatorname{char} k\nmid N\).

The proof of Theorem 2.2 (checked directly on pp. 8--10) is purely algebraic given Theorem 2.1: Lemma 2.3 realizes a weighted register swap from a two-phase composition of \(C_{F_G}\) with local single-register basis changes, and Proposition 2.4 lifts supporting dual force vectors across the two-phase contraction using compactness and strict disk convexity to force \(P_{F_G}(A,B,A',B')\ge\frac{\log_2 N}{2}(|A-A'|+|B-B'|+|A-B'|+|B-A'|)\).
In Section 3, Lemma 3.1 (proof checked on pp. 11--12) forms the three-site list tensor \(D(U)=\sum_j u_j\otimes e_j\otimes e_j\) of \(U=[I_N\;\;H]\) (\(H=F_G\) in symmetric coordinates) at \(L=3/\sqrt{\log_2 N}\) and proves that every linear projection \(Q\) of rank at least \((1-2^{-100})N\) retains triangle spectral value \(V_-(Q U)\ge 1.8 N\) for \(N\ge N_0\).
Combining Lemma 3.1 with Lemma 3.2 and time-step state nilpotency yields Theorem 1.2: there exist absolute constants \(c,\beta,\eta>0\) such that if \(T=\bigoplus_{j=1}^J F_{G_j}\) (\(h=J N\), \(N\) invertible in \(K\) with \(\exp(G_j)\)-th roots of unity in \(K\)) lies in the Zariski closure of sums \(M+B+Z\) with \(M\in\mathcal C_s(h)\), \(\operatorname{rank} B\le\beta h\) and \(|\operatorname{supp} Z|\le \eta h\,2^{\sqrt{\log_2 N}/8}\), then \(s\ge c h\sqrt{\log_2 N}\).

<a id="convolution-and-applicability"></a>
## Fixed-operand Toeplitz upper bound versus Fourier-intertwined polynomial convolution

Part II and Part III construct matching upper-bound circuits over arbitrary fields \(K\): Theorem 8.1 gives binary linear circuits of size \(O_\alpha(N(1+\log_2 N)^\alpha)\) for every fixed \(\alpha>1/2\), and Corollary 7.5 (proof checked on p. 36) shows that any fixed-operand polynomial convolution—and hence any \(n\times n\) Toeplitz matrix—already admits a binary linear circuit over \(K\) of size \(O_\alpha(n(1+\log_2 n)^\alpha)\).
Conversely, Corollary 8.2 (proof checked on pp. 38--39) uses Bluestein's chirp specialization \(b(k)=k(k-1)/2\) and gate-by-gate homogeneous linearization to embed \(J\) independent cyclic Fourier transforms of order \(m\asymp n/2\) (coprime to \(\operatorname{char} K\)) into \(J\) formal degree-\(<n\) polynomial products, establishing \(c J n\sqrt{\log_2 n}\le S_K(J,n)\le C_\alpha J n(1+\log_2 n)^\alpha\) over every field \(K\).

Corollary 7.5 gives a circuit upper bound for a fixed operand.
The Fourier change of coordinates diagonalizes cyclic multiplication over a splitting field in characteristic prime to the order.
Such a change on the matrix alone need not act separately on the four legs of \(C_M\).
Consequently diagonalization by itself gives no comparison of the two rectangle prices.

For the application in [S18](../../../strategies/Yin_S_G0018.md#rectangle-fourier-bridge), the unweighted character table of order \(2n\) is invertible in any characteristic prime to \(2n\).
For a weighted matrix \(\operatorname{diag}(Q(\zeta))F_G\) the row scaling is invertible only if every weight is nonzero in the chosen field.
This is an additional condition at a prime of reduction.
For example \(Q(X^p)-Q(X)^p\) for \(Q\in\mathbb Z[X]\) vanishes identically in characteristic \(p\), even when \(p\nmid 2n\).
The [four-leg comparison](../../../claims/Yin_C_G0931_v1.md#prices) identifies the conditions for transferring Theorem 2.2 by individual row and column scalings.
The list in Lemma 3.1 has its own two specified blocks.

Inspection scope (2026-12-15, for author Yin): direct reading of Theorems 1.1, 1.2, 2.1 and 8.1, and direct proof checks of Theorem 2.2, Lemma 2.3, Proposition 2.4, Lemma 3.1, Corollary 7.5 and Corollary 8.2.
Theorem 2.1 relies on [Ope26i](../Ope26i/readme.md), whose internal spectral-point existence proof was not audited here; associated Lean files are excluded under default audit scope.
