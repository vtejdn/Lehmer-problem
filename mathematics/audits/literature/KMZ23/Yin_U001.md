---
author: Yin
---
# Kopparty, Moshkovitz and Zuiddam: geometric rank, border subrank and large-prime analytic rank of integer tensors

<a id="kmz23-u001"></a>
## Variety-codimension rank, subrank--partition-rank bounds and large-prime residue limit

This unit inspects the [published Discrete Analysis / arXiv v3 edition](readme.md#edition), Section 1 Theorems 1--6 (printed/PDF pp. 1--9), Section 2 Definition 2.1 (printed/PDF pp. 9--11), Section 3 Theorems 3.1--3.2 (printed/PDF pp. 11--12), and Section 4 Theorem 4.1 and Lemma 4.2 (printed/PDF pp. 12--13).

For a \(k\)-tensor \(T\in\mathbb F^{n_1\times\cdots\times n_k}\) (\(k\ge 2\)) over an algebraically closed field \(\mathbb F\) (extended to arbitrary base fields via embedding into an algebraic closure), Definition 2.1 and Section 2 (printed/PDF pp. 10--11) define the *geometric rank* \(\operatorname{GR}(T)\) as the affine variety codimension
\[
\operatorname{GR}(T)=\operatorname{codim}\bigl\{(x_1,\ldots,x_{k-1})\in\mathbb F^{n_1}\times\cdots\times\mathbb F^{n_{k-1}}:\forall x_k\in\mathbb F^{n_k},\ T(x_1,\ldots,x_{k-1},x_k)=0\bigr\}.
\]
For \(k=3\), Theorem 3.1 and Theorem 3.2 (proofs checked directly via fiber-dimension stratification on pp. 11--12) prove the slice-rank stratification identity
\[
\operatorname{GR}(T)=\min_{0\le j\le\min(n_2,n_3)}\Bigl(\operatorname{codim}\{x\in\mathbb F^{n_1}:\operatorname{rank} T(x,\cdot,\cdot)=j\}+j\Bigr)
\]
and full symmetry of \(\operatorname{GR}(T)\) under all permutations of the \(k\) tensor legs.
Because \(\operatorname{GR}\) is restriction-monotone (\(S\le T\implies\operatorname{GR}(S)\le\operatorname{GR}(T)\), Lemma 4.2, proof checked on p. 13), additive on direct sums, normalized by \(\operatorname{GR}(I_1)=1\), and Zariski lower-semicontinuous (\(\{T:\operatorname{GR}(T)\le m\}\) is Zariski closed), Theorems 1, 2 and 5 establish that for every \(k\)-tensor \(T\),
\[
Q(T) \le \underline Q(T) \le \operatorname{GR}(T) \le \operatorname{PR}(T) \le \operatorname{SR}(T),
\]
where \(Q(T)\), \(\underline Q(T)\), \(\operatorname{PR}(T)\) and \(\operatorname{SR}(T)\) denote Strassen subrank, border subrank, Naslund partition rank and Tao slice rank, respectively (with \(\underline Q(\langle m,m,m\rangle)=\operatorname{GR}(\langle m,m,m\rangle)=\lceil 3m^2/4\rceil\), Theorem 3).

For any \(k\)-tensor \(T\in\mathbb Z^{n_1\times\cdots\times n_k}\) with integer coefficients and mod-\(p\) reductions \(T_p\in\mathbb F_p^{n_1\times\cdots\times n_k}\) whose Gowers--Wolf analytic rank is \(\operatorname{AR}(T_p)=-\log_p\mathbb E_{x_1,\ldots,x_k}\exp(2\pi i\,T_p(x_1,\ldots,x_k)/p)=n_1+\cdots+n_{k-1}-\log_p|\{(x_1,\ldots,x_{k-1}):T_p(x_1,\ldots,x_{k-1},\cdot)=0\}|\), Theorems 4 and 6 (stated on pp. 8--9, proved in Section 8) establish
\[
\liminf_{p\to\infty}\operatorname{AR}(T_p)=\operatorname{GR}(T).
\]

Structural calibration for `S12`, `S13`, `S17` and `S18`:
1. Over \(\overline{\mathbb Q}\), the \(3\)-tensor \(T_A\) of multiplication in any separable \(d\)-dimensional commutative algebra \(A=\mathbb Q[z]/(P(z))\) or \(\mathbb Q[z]/(z^{2n}+1)\) splits via Chinese remaindering into the unit diagonal \(I_d\) (or \(I_{2n}\)), so \(Q(T_A)=\underline Q(T_A)=\operatorname{GR}(T_A)=\operatorname{SR}(T_A)=R(T_A)=d\); thus an unadorned \(3\)-site single-algebra multiplication tensor carries no gap between subrank, geometric rank and tensor rank over \(\overline{\mathbb Q}\) (confirming the standalone single-diagonal pause of `S13`).
2. Obtaining a strict multi-site spectral excess over \(\overline{\mathbb Q}\) and \(\overline{\mathbb F}_p\) (\(p\to\infty\)) therefore requires either four-corner rectangle index-copying placements \(C_M\) of character tables as in [Ope26o-U001](../Ope26o/Yin_U001.md#ope26o-u001) (Theorem 2.2) or multi-place Frobenius-difference intertwiners whose kernel codimension drops across places while remaining locked mod \(p_{\mathrm{cert}}\to\infty\).

Inspection scope (2026-12-15, for author Yin): direct reading of Theorems 1--6 and Definition 2.1, and direct proof checks of Theorems 3.1--3.2 and Lemma 4.2 (printed/PDF pp. 1--13).
The Zariski-closedness proof of Theorem 2 in Section 5, the matrix-multiplication calculation in Section 6, and the Lang--Weil / Chebotarev proof of Theorem 4 in Section 8 were not audited line by line.
