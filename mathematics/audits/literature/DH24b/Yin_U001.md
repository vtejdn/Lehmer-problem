---
author: Yin
---
# Dimitrov and Habegger: unit-circle root repulsion and quantitative torsion-orbit averages on tori

<a id="dh24b-u001"></a>
## Off-circle root repulsion, univariate cyclotomic averages and the small-height circle-root barrier

This unit inspects the [24 March 2022 arXiv v2 edition](readme.md#edition), Section 1 Theorems 1.1--1.2, Corollary 1.4 and Conjectures 1.3 and 1.5 (printed/PDF pp. 2--8), Section 4 Theorem 4.1, Corollaries 4.2 and 4.4, Lemma 4.3 and Proposition 4.5 (printed/PDF pp. 15--21), and Section 8 Theorem 8.8 (printed/PDF pp. 38--42).

For a polynomial \(Q\in\mathbb Z[X]\setminus\mathbb Z\) of degree \(D\ge 1\) factored as \(Q(X)=a_0\prod_{j=1}^D(X-z_j)\), Theorem 4.1 and Corollary 4.2 (proofs checked directly on pp. 15--17) modify Mahler's Vandermonde-column difference argument to prove that for any \(2k\) pairwise distinct roots \(z_1,\ldots,z_k,z'_1,\ldots,z'_k\) of \(Q\),
\[
\sum_{j=1}^k -\log|z_j-z'_j| \le \frac{D+2k}{2}\log D-\frac{k}{2}\log 3+(D-1)m(Q).
\]
Pairing off-circle roots \(w_j\) in the golden-ratio annulus \(\varphi^{-1}\le|w_j|<1\) (\(\varphi=(1+\sqrt 5)/2\)) with their reciprocals \(1/w_j\) in \(Q(X)Q(1/X)X^D\) (or in \(Q\) itself when \(Q\) is reciprocal, where \(\delta=1\) sharpens the constant by a factor of \(2\)), Lemma 4.3 (proof checked directly on pp. 17--18) proves the unit-circle repulsion bound
\[
\sum_{\substack{1\le j\le D\\ |z_j|\ne 1}} \log^+\frac{1}{\bigl||z_j|-1\bigr|}
\le D\log\frac{3+\sqrt 5}{2}+2D\log(2D)+4D\,m(Q),
\]
with \(4D\,m(Q)\) sharpening to \(2D\,m(Q)\) and \(2D\log(2D)\) to \(2D\log D\) when \(Q\) is irreducible and reciprocal (\(\delta=1\), equation (4.6) and line 953).

Combining Lemma 4.3 with Gauss-sum discrepancy bounds on subgroups \(G\subset(\mathbb Z/N\mathbb Z)^\times\) of conductor \(f_G\), Proposition 4.5 (proof checked directly on pp. 19--20) proves that if \(Q\in F[X]\setminus\{0\}\) (\([F:\mathbb Q]<\infty\)) has degree at most \(D\), **no roots in \(S^1\setminus\mu_\infty\)**, and \(Q(\zeta^\sigma)\ne 0\) for all \(\sigma\in G\) (\(\operatorname{ord}(\zeta)=N\)), then
\[
\frac{1}{\# G}\sum_{\sigma\in G}\log|Q(\zeta^\sigma)|
= m(Q) + O\Bigl([F:\mathbb Q]^2\,[(\mathbb Z/N\mathbb Z)^\times:G]\,f_G^{1/2}\,D\bigl(\log(2D)+h(Q)\bigr)\frac{(\log 2N)^3 d_0(N)}{N}\Bigr).
\]

Direct calibration of Lehmer's critical dyadic grid \(h(Q(\zeta_{2n}))\) at \(n\asymp D\) ([C147v202](../../../claims/Yin_C_G0147_v202.md#equivalence)):
1. Even on hyperbolic integer polynomials without unit-circle roots (\(F=\mathbb Q\), \(G=(\mathbb Z/2n\mathbb Z)^\times\), \(f_G=1\), \(m(Q)=O(1)\)), setting \(N=2n\asymp D\) leaves an error bound of order \(O\bigl((\log D)^4 d_0(2n)\bigr)\) in Proposition 4.5 rather than \(O(1)\), because Hadamard's bound on the Vandermonde columns in Theorem 4.1 contributes \(\frac{D}{2}\log D\).
2. When \(Q\in\mathbb Z[X]\) is a Salem polynomial (having \(D-2\) nontorsion roots on \(S^1\setminus\mu_\infty\)), the reverse triangle inequality \(|\zeta^\sigma-z_j|\ge\bigl||z_j|-1\bigr|\) vanishes identically on the \(D-2\) circle roots, and Baker-type linear forms in two logarithms lose \(D^2\log N\) per exceptional root (printed/PDF pp. 6--7).
   Dimitrov and Habegger explicitly isolate the missing Lehmer-regime diophantine input as **Conjecture 1.5** (printed/PDF p. 7): for \(z\in S^1\cap\overline{\mathbb Q}\) of degree \(D=[\mathbb Q(z):\mathbb Q]\) with \(h(z)\le B/D\) (that is, \(m(Q)=D h(z)\le B\)) and \(\zeta\in\mu_N\setminus\{z\}\), \(\log|\zeta-z|\ge -c(B,\varepsilon)D^{1+\varepsilon}N^\varepsilon\).

<a id="atoral-multivariate-equidistribution"></a>
## Essentially atoral Laurent polynomials on higher-dimensional tori

On an \(r\)-dimensional torus \(\mathbb G_m^r\) (\(r\ge 2\), denoted \(d\) in `DH24b`), a Laurent polynomial \(P\in\overline{\mathbb Q}[X_1^{\pm 1},\ldots,X_r^{\pm 1}]\setminus\{0\}\) is *essentially atoral* if the Zariski closure in \(\mathbb G_m^r\) of \(\{z\in(S^1)^r:P(z)=0\}\) is a finite union of proper torsion cosets and irreducible algebraic sets of codimension at least \(2\) (in particular, every irreducible asymmetric integer Laurent polynomial with \(P(X_1^{-1},\ldots,X_r^{-1})\ne\pm X^a P(X_1,\ldots,X_r)\) is atoral, printed/PDF p. 5).
For a torsion point \(\boldsymbol\zeta\in\mathbb G_m^r\) of order \(N\), define \(\delta(\boldsymbol\zeta)=\inf\{|a|_\infty:a\in\mathbb Z^r\setminus\{0\},\ \boldsymbol\zeta^a=1\}\).
Theorem 1.1 and its explicit quantitative form Theorem 8.8 (printed/PDF pp. 3, 40--42) use geometry-of-numbers lattice-slope factorizations \(\boldsymbol\zeta=\boldsymbol\eta\boldsymbol\xi\) together with Bombieri--Masser--Zannier unlikely-intersection projections to univariate slices avoiding \(S^1\setminus\mu_\infty\), proving that for essentially atoral \(P\in K[X_1^{\pm 1},\ldots,X_r^{\pm 1}]\setminus\{0\}\) with at most \(k\) nonzero terms, there exists an effective \(\kappa=\kappa(r,k)>0\) depending only on \(r\) and the sparsity \(k\) such that for \(\delta(\boldsymbol\zeta)\) sufficiently large, \(P(\boldsymbol\zeta^\sigma)\ne 0\) across the Galois orbit and
\[
\frac{1}{[\mathbb Q(\boldsymbol\zeta):\mathbb Q]}\sum_{\sigma\in\operatorname{Gal}(\mathbb Q(\boldsymbol\zeta)/\mathbb Q)}\log|P(\boldsymbol\zeta^\sigma)|
= m(P) + O_{r,P}\bigl(\delta(\boldsymbol\zeta)^{-\kappa}\bigr),
\]
with explicit polynomial dependence on \(\deg P\) and \(1+h(P)\) recorded in Section 8 (lines 2190--2200).
For fixed-\(r\) torus auxiliary constructions over \(\mathbb Q\) (\(r\ge 2\)), passing to an asymmetric or codimension-\(\ge 2\) unit-torus zero locus bypasses the one-dimensional \(S^1\setminus\mu_\infty\) singularity barrier, provided the auxiliary sparsity \(k\) and degree growth relative to \(\delta(\boldsymbol\zeta)\) stay within Theorem 8.8's power-saving exponent.

Inspection scope (2026-12-15, for author Yin): direct reading of Theorems 1.1--1.2, Corollary 1.4, Conjectures 1.3 and 1.5, and Section 8 Theorem 8.8, and direct proof checks of Theorem 4.1, Corollaries 4.2 and 4.4, Lemma 4.3 and Proposition 4.5 (printed/PDF pp. 1--12, 15--21, 38--42).
The geometry-of-numbers factorization in Section 5, Bombieri--Masser--Zannier slice selection in Section 6, and quantitative Lawton appendix were not audited line by line.
