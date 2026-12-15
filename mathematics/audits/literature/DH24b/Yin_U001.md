---
author: Yin
---
# Repulsion from the unit circle and logarithmic torsion averages in Dimitrov and Habegger

<a id="dh24b-u001"></a>
## Root repulsion and the signed univariate average

We use the [arXiv v2 edition](readme.md#edition) throughout.
We write \(m\) for the total logarithmic Mahler measure, \(h(z)\) for absolute logarithmic Weil height and \(h(Q)\) for the projective height of a polynomial's coefficient vector (p. 18).
In particular, for a primitive integer polynomial \(h(Q)\) is the logarithm of its largest absolute coefficient.

For a polynomial \(Q\in\mathbb Z[X]\setminus\mathbb Z\) of degree \(D\ge 1\) factored as \(Q(X)=a_0\prod_{j=1}^D(X-z_j)\), Theorem 4.1 and Corollary 4.2 (proofs checked directly on pp. 15--17) modify Mahler's Vandermonde-column difference argument to prove that for any \(2k\) pairwise distinct roots \(z_1,\ldots,z_k,z'_1,\ldots,z'_k\) of \(Q\),
\[
\sum_{j=1}^k -\log|z_j-z'_j| \le \frac{D+2k}{2}\log D-\frac{k}{2}\log 3+(D-1)m(Q).
\]
In the proof of Lemma 4.3 (pp. 17–18), the authors reduce to an irreducible factor with nonzero constant term.
They use \(Q\) itself for \(X^D Q(1/X)=\pm Q(X)\) and \(Q(X)X^D Q(1/X)\) otherwise.
For \(\varphi=(1+\sqrt5)/2\), the points \(w_j\) with \(\varphi^{-1}\le |w_j|<1\) among the distinct roots of this polynomial are paired with \(1/\overline{w_j}\).
Conjugation matters because \(|w-1/\bar w|=(1+1/|w|)\big||w|-1\big|\).
Applying (4.4) to these pairs and bounding the cost outside the annulus gives the estimate for general integral \(Q\)
\[
\sum_{\substack{1\le j\le D\\ |z_j|\ne 1}} \log^+\frac{1}{\bigl||z_j|-1\bigr|}
\le D\log\frac{3+\sqrt 5}{2}+2D\log(2D)+4D\,m(Q),
\]
where the proof following (4.7) gives \(2Dm(Q)\) in place of \(4Dm(Q)\) and \(2D\log D\) in place of \(2D\log(2D)\) for irreducible reciprocal \(Q\) with \(Q(0)\ne0\).

Combining Lemma 4.3 with Gauss-sum discrepancy bounds on subgroups \(G\subset(\mathbb Z/N\mathbb Z)^\times\) of conductor \(f_G\), Proposition 4.5 (proof checked directly on pp. 19--20) proves that if \(Q\in F[X]\setminus\{0\}\) (\([F:\mathbb Q]<\infty\)) has degree at most \(D\), **no roots in \(S^1\setminus\mu_\infty\)**, and \(Q(\zeta^\sigma)\ne 0\) for all \(\sigma\in G\) (\(\operatorname{ord}(\zeta)=N\)), then
\[
\frac{1}{\# G}\sum_{\sigma\in G}\log|Q(\zeta^\sigma)|
= m(Q) + O\Bigl([F:\mathbb Q]^2\,[(\mathbb Z/N\mathbb Z)^\times:G]\,f_G^{1/2}\,D\bigl(\log(2D)+h(Q)\bigr)\frac{(\log 2N)^3 d_0(N)}{N}\Bigr).
\]

Here \(d_0\) counts the positive divisors.
In the [critical dyadic comparison](../../../claims/Yin_C_G0147_v202.md#equivalence) with \(F=\mathbb Q\), \(G=(\mathbb Z/N\mathbb Z)^\times\), \(f_G=1\) and \(N=2n\asymp D\), the displayed error becomes
\[
 O\big((\log(2D)+h(Q))(\log(2D))^3d_0(2n)\big).
\]
Replacing \(h(Q)\) by \(O(\log(2D))\) here would need a separate bound on the coefficients.
The hypothesis on \(m(Q)\) controls a different height, summed over the roots.
Moreover, this formula averages the signed logarithm, whereas \(h(Q(\zeta))\) for integral \(Q\) averages its positive part.
The signed average can stay small when both positive and negative parts have large integrals.

The Salem case has \(D-2\) nontorsion circle roots outside the scope of Proposition 4.5.
For such roots the reverse triangle inequality used in (4.11) has zero lower bound.
On pp. 6–7 the authors discuss the degree dependence in linear forms in two logarithms.
Conjecture 1.5 (p. 7) predicts for \(B\ge1,\epsilon>0\), \(z\) algebraic of degree \(D\) on the unit circle with \(h(z)\le B/D\), and \(\zeta\ne z\) of order \(N\),
\[
                \log|\zeta-z|\ge -c(B,\epsilon)D^{1+\epsilon}N^\epsilon .
\]
This concerns an individual distance.
It supplies no asserted positive-part estimate, and remains conjectural in this source.

<a id="atoral-multivariate-equidistribution"></a>
## Essentially atoral Laurent polynomials on higher-dimensional tori

On \(\mathbb G_m^r\) over \(\mathbb C\), \(r\ge1\) (denoted \(d\) in the source), a torsion coset is a translate of a connected algebraic subgroup by a point of finite order.
It is proper if it differs from the whole torus.
A nonzero complex Laurent polynomial \(P\) is *essentially atoral* if the Zariski closure of its zero set on \((S^1)^r\) is a finite union of proper torsion cosets and irreducible algebraic sets of codimension at least two (p. 2).
The source calls an irreducible integer Laurent polynomial asymmetric if \(P(X^{-1})\ne\pm X^aP(X)\) for every \(a\in\mathbb Z^r\), and states that such a polynomial is essentially atoral (p. 5).
For a torsion point \(\boldsymbol\zeta\) put \(\delta(\boldsymbol\zeta)=\min\{\|a\|_\infty:a\in\mathbb Z^r\setminus\{0\},\ \boldsymbol\zeta^a=1\}\), where \(\boldsymbol\zeta^a=\prod_i\zeta_i^{a_i}\).
Theorem 1.1 (p. 3) and Corollary 8.9 (pp. 43–44) give the following conclusion for fixed essentially atoral \(P\) with algebraic coefficients and at most \(k\) terms, \(k\ge2\).
For sufficiently large \(\delta(\boldsymbol\zeta)\) the whole orbit avoids the zero set and, with some \(\kappa=\kappa(r,k)>0\),
\[
\frac{1}{[\mathbb Q(\boldsymbol\zeta):\mathbb Q]}\sum_{\sigma\in\operatorname{Gal}(\mathbb Q(\boldsymbol\zeta)/\mathbb Q)}\log|P(\boldsymbol\zeta^\sigma)|
= m(P) + O_{r,P}\bigl(\delta(\boldsymbol\zeta)^{-\kappa}\bigr),
\]
where \(m(P)\) integrates \(\log|P|\) against Haar probability on \((S^1)^r\).
The threshold for this fixed-polynomial assertion can depend on \(P\).

<a id="admissibility"></a>
## The additional conditions for a varying polynomial

With the maximum norm on vectors and matrices, Definition 6.1 (p. 24) sets
\[
 \rho(u)=\inf\{\|v\|_\infty:0\ne v\in\mathbb Z^s,\ u\cdot v=0\}
 \qquad(u\in\mathbb Z^s).
\]
For a Laurent polynomial \(R\) in \(s\) variables over \(\overline{\mathbb Q}\), let \(B(R)\) be the infimum of positive integers \(B\) for which \(\rho(u)\le B\) whenever \(R(\eta z^u)=0\), with \(\eta\) any torsion point, \(z\) algebraic in \(S^1\setminus\mu_\infty\), \(u\in\mathbb Z^s\), and \(\eta z^u=(\eta_i z^{u_i})_i\).
Both infima use \(\inf\varnothing=\infty\).
In one variable \(B(R)\) is infinite as soon as there is such a nontorsion circle zero.

For a nonzero Laurent polynomial \(P\) over \(\overline{\mathbb Q}\), \(V\in\mathrm{GL}_r(\mathbb Z)\) and \(0\le l<r\), set \(\eta\) equal to the first \(l\) coordinates of \(\boldsymbol\zeta^V\), using columns for exponents.
Multiply \(P(X^{V^{-1}})\) by the unique monomial that makes it a polynomial coprime to \(X_1\cdots X_r\) and substitute \(\eta\) for its first \(l\) variables to obtain \(P_{V,\eta}\).
By (8.1) and Definition 8.2 (pp. 36–37), \((P,\boldsymbol\zeta)\) is \(c\)-admissible, \(c\ge1\), if **every** such specialization is nonzero and \(B(P_{V,\eta})\le c\|V^{-1}\|_\infty\).
Lemma 8.1 provides a \(c\) depending on \(P,r\) for essentially atoral \(P\) at \(\delta(\boldsymbol\zeta)\ge c\).

Theorem 8.8 (p. 39) concerns a nonzero polynomial \(P\) with at most \(k\) terms over a number field \(K\subset\mathbb C\), \(k\ge2\).
For a point of order \(N\) and a subgroup \(G\le(\mathbb Z/N\mathbb Z)^\times\) of index \(I\) and conductor \(f_G\), require \(P(\boldsymbol\zeta^\sigma)\ne0\) and \(c\)-admissibility for each \(\sigma\in G\).
If \(\delta(\boldsymbol\zeta)\ge C\max\{c,\deg P\}^C\), with \(C=C(r,k)\ge1\), then
\[
 \frac1{\#G}\sum_{\sigma\in G}\log|P(\boldsymbol\zeta^\sigma)|
 =m(P)+O_{r,k}\left(
   \frac{[K:\mathbb Q]^{2^r} I^2 f_G\,(\deg P)^{16 r^2}(1+h(P))}
        {\delta(\boldsymbol\zeta)^{\kappa(r,k)}}\right)
\]
for some \(\kappa(r,k)>0\).
For a varying auxiliary, the slice conditions, nonvanishing and (8.4) must be verified along with the size of the displayed error.
No uniform control for growing term count or transfer to nontorsion Galois orbits follows from this statement.

The 2026-12-15 inspection for Yin covered the statements of Theorems 1.1–1.2, Corollary 1.4, Conjectures 1.3 and 1.5 and Theorem 8.8, and the proofs of Theorem 4.1, Corollaries 4.2 and 4.4, Lemma 4.3 and Proposition 4.5 (pp. 1–12, 15–21 and 38–42).
For use in [S4](../../../strategies/Yin_S_G0004.md#arithmetic-resultant-route) and [S8](../../../strategies/Yin_S_G0008.md#signed-frobenius) the coordinating agent also checked Definitions 6.1 and 8.2, (8.1), the statement of Lemma 8.1 and the deduction of Corollary 8.9, and rechecked (4.6)–(4.8) and the parameters in Theorem 8.8 directly in that edition.
The geometry of numbers in Section 5, the unlikely-intersection argument, the induction proving Theorem 8.8 and the quantitative Lawton appendix have no full proof audit here.
