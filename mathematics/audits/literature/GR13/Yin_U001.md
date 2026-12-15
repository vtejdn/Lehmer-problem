---
author: Yin
---
# Gaudron and Rémond: absolute minima, maximal Arakelov slopes and tensor products of adelic Hermitian bundles

<a id="gr13-u001"></a>
## Absolute Siegel lemma, tensor-product slope inequalities and equivariant semistability

This unit inspects the [arXiv v1 edition](readme.md#edition), Section 1 Theorems 1.1--1.5 and Corollary 1.4 (printed/PDF pp. 2--3), Section 2 definitions and Lemma 2.2 (printed/PDF pp. 3--6), Section 3 Theorem 3.1, Lemma 3.2 and Theorem 3.3 (printed/PDF pp. 6--7), Section 5 Proposition 5.1, Lemma 5.2 and Corollaries 5.4--5.5 (printed/PDF pp. 9--11), and Section 6 Theorem 6.1 and Proposition 6.3 (printed/PDF pp. 11--13).

For an \(n\)-dimensional adelic Hermitian vector bundle \(\overline E=(E,(\|\cdot\|_{\overline E,v})_{v\in V(k)})\) over a number field \(k\) (Euclidean norm at \(v\mid\infty\) and max norm in local orthonormal coordinates at \(v\nmid\infty\), coinciding over \(k=\mathbb Q\) with a classical Euclidean \(\mathbb Z\)-lattice \(\Omega\subset\mathbb R^n\)), let
\[
\widehat\mu(\overline E)=-\frac{1}{\dim E}\sum_{v\in V(k)}\frac{[k_v:\mathbb Q_v]}{[k:\mathbb Q]}\log|\det a_v|_v,
\qquad
\widehat\mu_{\max}(\overline E)=\max_{0\ne F\subset E}\widehat\mu(\overline F),
\]
and let \(\Lambda(\overline E,\overline{\mathbb Q})=\inf\{H_{\overline E}(x):x\in(E\otimes_k\overline{\mathbb Q})\setminus\{0\}\}\) be the absolute first minimum, where \(H_{\overline E}(x)=\prod_{v\in V(K')}\|x\|_{\overline E,v}^{[K'_v:\mathbb Q_v]/[K':\mathbb Q]}\).
Using Zhang's successive-minima theorem \((Z_1(\overline E)\cdots Z_n(\overline E))^{1/n}\le e^{(H_n-1)/2-\widehat\mu(\overline E)}\le Z_n(\overline E)\) (Theorem 3.1, \(H_n=\sum_{j=1}^n 1/j\)), Lemma 3.2 and Theorem 1.1 (proof checked on p. 6) give
\[
1 \le \Lambda(\overline E,\overline{\mathbb Q})\,e^{\widehat\mu_{\max}(\overline E)} \le e^{(H_n-1)/2} \le \sqrt n,
\]
and Theorem 3.3 (proof checked on p. 7) constructs explicit bundles achieving \(\Lambda(\overline E,\overline{\mathbb Q})e^{\widehat\mu(\overline E)}\ge\sqrt{n/e}\), showing that the \(\frac{1}{2}\log n\) logarithmic gap between \(-\log\Lambda(\overline E,\overline{\mathbb Q})\) and \(\widehat\mu_{\max}(\overline E)\) is sharp in general.

For tensor products \(\overline E\otimes\overline F\), Theorem 1.3 (proof checked directly on p. 10 via minimal-rank tensor decompositions \(x=\sum_{i=1}^\ell e_i\otimes f_i\) and the arithmetic-geometric mean bound \(|\det X_v|^{1/\ell}|\det Y_v|^{1/\ell}\le \ell^{-1/2}\|x\|_{\overline E\otimes\overline F,v}\) at \(v\mid\infty\)) proves
\[
\Lambda(\overline E,\overline{\mathbb Q})\,e^{-\widehat\mu_{\max}(\overline F)} \le \Lambda(\overline E\otimes\overline F,\overline{\mathbb Q}),
\]
yielding Corollary 1.4 / Corollary 5.4 for \(\overline E_1,\ldots,\overline E_N\) of dimensions \(n_1,\ldots,n_N\):
\[
0 \le \widehat\mu_{\max}\Bigl(\bigotimes_{i=1}^N \overline E_i\Bigr)-\sum_{i=1}^N\widehat\mu_{\max}(\overline E_i)
\le \frac{1}{2}(H_{n_1\cdots n_N}-1) \le \frac{1}{2}\sum_{i=1}^N\log n_i,
\]
while Proposition 5.1 (proof checked via Schur's lemma on pp. 9--10) proves exact additivity \(\widehat\mu_{\max}(\overline E\otimes\overline F)=\widehat\mu_{\max}(\overline E)+\widehat\mu_{\max}(\overline F)\) and semistability of \(\overline E\) whenever a group \(G\) acts isometrically at every place on \(\overline E\) and geometrically irreducibly on \(E\otimes_k\overline k\).
For symmetric powers \(S^\ell(\overline E)\), Theorem 6.1 and Proposition 6.3 (proofs checked on pp. 11--12) show \(\frac{\ell}{2}\log n+o(\ell)\le \sup_{\dim E=n}(\widehat\mu_{\max}(S^\ell(\overline E))-\ell\widehat\mu_{\max}(\overline E))\le \ell H_{n-1}+o(\ell)\) as \(\ell\to\infty\).

Direct calibration for `S16` and `S12`: `GR13` is the vector-bundle precursor cited on p. 1 of [Ope26k-U001](../Ope26k/Yin_U001.md#ope26k-u001).
On a rank-\(d\) lattice glued across Frobenius powers over \(\mathbb Q\) as \(d\to\infty\), passing between maximal Harder--Narasimhan slope \(\widehat\mu_{\max}(\overline E)\) and minimal vector height \(-\log\Lambda(\overline E,\overline{\mathbb Q})\) or forming unstructured tensor/symmetric powers incurs up to \(\frac{1}{2}\log d\) per tensor factor (Theorem 3.3 and Proposition 6.3), matching the exact \(\frac{1}{2}\log d\) graph-extraction loss diagnosed in `S16` ([C926v3](../../../claims/Yin_C_G0926_v3.md#instability)) unless either an isometric geometrically irreducible symmetry (Proposition 5.1) or placed-tensor leg separation ([Ope26k-U001](../Ope26k/Yin_U001.md#bridge-inequality), Proposition A.12) eliminates that dimension term.

Inspection scope (2026-12-15, for author Yin): direct reading of Theorem 3.1 (accepted from Zhang `Zha95`) and direct proof checks of Lemma 2.2, Lemma 3.2, Theorem 3.3, Theorem 4.2, Proposition 5.1, Theorem 1.3, Corollary 5.4, Theorem 6.1 and Proposition 6.3 (printed/PDF pp. 1--13).
