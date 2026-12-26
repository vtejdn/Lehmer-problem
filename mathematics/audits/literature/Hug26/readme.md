# Hug26 — Hughes on sparse polynomials, Salem congruences and continuous linear programming

<a id="overview"></a>
## Unaudited discovery overview

Tyler B. Hughes's [Math Discoveries preprint](https://mathdiscoveries.org/results/lehmer-mahler-measure.html), edition 6 of 12 December 2026, is public in [AMS](https://mathdiscoveries.org/static/papers/lehmer-mahler-measure/2026-12-12-v6/lehmer-mahler-measure-2026-12-12-v6-paper-ams.pdf) and [illustrated](https://mathdiscoveries.org/static/papers/lehmer-mahler-measure/2026-12-12-v6/lehmer-mahler-measure-2026-12-12-v6-paper.pdf) layouts.
I checked the text and rendered pages of the retained [AMS paper](../../../literature/pdf/Hug26--20261212-v6-ams.pdf) (pp. 1–13) and [illustrated paper](../../../literature/pdf/Hug26--20261212-v6.pdf) (pp. 1–8) for definitions, statements, proof ideas and limitations.
Printed pages match PDF positions in each layout.
Both have bookmarks and neither has a printed table of contents.
Page references below use the AMS layout unless otherwise indicated.

### Trace polynomials and sparse families

[Sections 1–2, pp. 1–3](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=1) use \(M(P)=|a_d|\prod_i\max(1,|\alpha_i|)\) for \(P=a_d\prod_i(x-\alpha_i)\) and \(P^*(x)=x^dP(1/x)\).
The circle mean of \(\log|P|\) is the total logarithmic Mahler measure \(\log M(P)\) with natural logarithms.
Proposition 2 and Corollary 3 give \(M(P(x^g))=M(P)\) for integers \(g\ge1\).
This substitution takes all \(g\)th roots of each root of \(P\).
In [§2, p. 2](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=2) a normalized Salem polynomial is \(P=x^m Q(x+x^{-1})\) with \(Q\in\mathbb Z[u]\) monic of degree \(m\ge2\), one root \(\gamma>2\) and the other \(m-1\) roots in \((-2,2)\).
Then \(\gamma=M(P)+M(P)^{-1}\).
The definition imposes no irreducibility condition.
The cyclotomic traces are \(\Psi_1=u-2,\ \Psi_2=u+2\) and \(\Psi_n=\operatorname{trace}(\Phi_n)\) for \(n\ge3\).

[Section 3.1, pp. 3–4](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=3) combines Smyth's bound on non-self-inversive irreducible factors with factorizations of \(P\) or \(\pm P-P^*\).
Theorems 15 and 21 give \(M=1\) or \(M\ge\theta_0=M(x^3-x-1)\) for integer trinomials and monic height-one quadrinomials with nonzero constant term.
Theorem 20 gives \(M\ge\theta_0\) for non-self-inversive \(x^d\pm cx^b+cx^a\pm1\), \(0<a<b<d\), \(0\ne c\in\mathbb Z\).
For monic integer \(P\) with \(P(0)=\pm1\), Theorem 23 forces \(P^*=P(0)P\) below \(\theta_0\).
Theorem 27 factors four height-one pentanomials of degrees 12 and 14, including the Newman polynomial \(x^{14}+x^{11}+x^7+x^3+1\), as cyclotomic multiples of Lehmer's polynomial \(L_{10}\) or its reflection.
All four attain \(\Omega_0=M(L_{10})\).
For the two-block family \((x^{2m-a}+\varepsilon)(x^a+\varepsilon)+cx^m\), \(1\le a<m,\ \varepsilon=\pm1,\ c\in\mathbb Z,\ |c|\ge4\), [Theorem 35, pp. 5–6](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=5) uses two squared binomial moduli and Jensen averaging to give \(M\ge(|c|+\sqrt{c^2-16})/2\).

### What the endpoint congruences add

In [§3.2, p. 5](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=5) ([illustrated p. 3](../../../literature/pdf/Hug26--20261212-v6.pdf#page=3)), Lemmas 28–29 separate odd and even powers of any \(Q\in\mathbb Z[u]\) to obtain the mod-4 and mod-8 congruences
\[
4\mid\bigl(Q(2)-Q(-2)\bigr),\qquad 8\mid\bigl(Q(2)+Q(-2)-2Q(0)\bigr).
\]
For normalized Salem \(P\) of degree \(4s\), Theorems 30–32 combine these with \(Q(2)<0<Q(-2)\) to give \(|P(1)P(-1)|\ge3\).
If both endpoint magnitudes equal 2 and \(P(i)\ne0\), then \(4\mid Q(0)\), so \(|P(i)|=|Q(0)|\ge4\) and \(|P(1)P(-1)P(i)^2|\ge64\).
Lemmas 33–34 give degree-eight examples attaining the respective bounds.

[Lemma 53 and Theorems 54–55, p. 8](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=8) use the lower bound 3 and the sum-of-squares bound \((2-u)^3(2+u)\le27\) on \([-2,2]\) to obtain \(M>6/5>\Omega_0\) for normalized degree-eight Salem polynomials, including signs and reflections.
Each of the three interior roots contributes a factor at most 27 to the upper bound for \(|Q(2)^3Q(-2)|\).
Theorem 55 also covers integer polynomials with leading coefficient of magnitude at least two in every degree.

For comparison with the [power-order index, formula (5)](../../../claims/Yin_C_G0243_v1.md#reciprocal-trace-order-index), suppose the normalized Salem polynomial \(P\) is irreducible and a root \(\alpha\) retains its degree on squaring.
With \(t=\alpha+\alpha^{-1}\), the factor \(|Q(0)|\) accounts for the inverse pairs in \([\mathbb Z[\alpha]:\mathbb Z[\alpha^2]]=|Q(0)|[\mathbb Z[t]:\mathbb Z[t^2-2]]^2\).
The paper gives no lower bound for the growth of the trace-order index.

### Continuous linear programming (LP) and resultant inequalities

[Section 3.3, pp. 6–7](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=6) starts with nonnegative arcsine averages of \(\log|\Psi|\) for nonconstant integer polynomials (Lemmas 38–39).
For each fixed finite nonempty family, excising neighborhoods of the endpoints and zeros in the angle variable \(\theta\), where \(u=2\cos\theta\), gives a common set with strictly positive averages (Theorem 40).
For any \(\eta>0\), Theorem 42 chooses \(2<\gamma<1+\eta+(1+\eta)^{-1}\) and a degree threshold.
For every trace degree \(m\) above that threshold and each nonzero nonnegative weight vector, some interior \(u\) makes the weighted logarithmic sum at \(\gamma\) plus \(m-1\) copies at \(u\) nonnegative.
Both evaluation points avoid all the zeros.
The point \(u\) may depend on the weights.

For cyclotomic tests [Theorems 45–46, pp. 7–8](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=7) ([illustrated pp. 4–5](../../../literature/pdf/Hug26--20261212-v6.pdf#page=4)) fix \(2m=12\).
For every finite nonempty set \(S\) of positive orders they give a rational \(\gamma\in(2,\Omega_0+\Omega_0^{-1})\), rational nodes \(u_k\in(-2,2)\) and positive integers \(N,p_k\) with \(\sum_k p_k=5N\) such that
\[
|\Psi_n(\gamma)|^N\prod_k|\Psi_n(u_k)|^{p_k}\ge1\qquad(n\in S).
\]
The proof uses the nonzero integral resultants of the Lehmer trace (Lemmas 43–44), perturbs its five roots and adds one unit of interior mass from the excision argument.
Thus any weighted product \(W=\prod_{n\in S}|\Psi_n|^{w_n}\), \(w_n\ge0\), satisfies \(W(\gamma)(\sup_{[-2,2]}W)^5\ge1\).
Lemmas 47–49 and Theorem 50 give a 16-node example at \(\gamma=2.026417\) for \(\varphi(n)\le8\).

The same weighted nodes work throughout each chosen \(S\), with no single choice of nodes and \(\gamma\) asserted for all orders.
When \(1\in S\), taking \(W(u)=|u-2|\) in Theorem 46 gives \((\gamma-2)4^5\ge1\).
An actual irreducible degree-12 Salem polynomial requires five interior roots conjugate to the exterior trace in a single monic integral polynomial.
The rational \(\gamma\) in Theorem 45 lies strictly between 2 and 3 and cannot be an algebraic integer.
These LP results leave the existence of integer polynomials with arbitrarily small positive total logarithmic measure open.

[Sections 4–5, pp. 9–11](../../../literature/pdf/Hug26--20261212-v6-ams.pdf#page=9) describe finite censuses (Tables 1–2, pp. 2, 6) and identify Proposition 60 as certificate-only in Table 3.
The preprint reports Lean checks and records no independent kernel replay or human refereeing (pp. 1, 9, 12).
The proofs, cited inputs and computations remain unaudited here.
I did not inspect the verification dossier or code.
