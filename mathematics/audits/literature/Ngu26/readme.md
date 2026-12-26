# Ngu26 · Small height generators of ideals in number fields

<a id="overview"></a>
## Unaudited discovery overview

Trung Nguyen’s [public preprint, arXiv:2612.21063v1](../../../literature/pdf/Ngu26--arxiv-v1.pdf) is dated 13 December 2026.
The [searchable contents](../../../literature/contents/Ngu26--arxiv-v1.md) follow the PDF outline.
Printed pages 1–29 agree with the PDF sequence.
The rendered pages were checked for headings and pagination.
This summary reports the author’s statements from the abstract, introduction, definitions and theorems, with selected passages from §§4–9 for the methods.
The proofs and cited inputs have not been audited.

For a number field \(k\) of degree \(d\ge2\), Nguyen studies the heights of elements generating a nonzero ideal \(I\subseteq\mathcal O_k\) over the ring of integers \(\mathcal O_k\).
Write \(D_k\) for the field discriminant, \(r_1,r_2\) for the numbers of real and complex places, \(r=r_1+r_2-1\) for the unit rank and \(N(I)=[\mathcal O_k:I]\).
Section 2 (p. 4, (2.1)–(2.4)) defines the absolute affine Weil height \(H\) of a tuple by local factors \(\max(1,|\alpha_1|_v,\ldots,|\alpha_n|_v)^{d_v/d}\), where \(d_v\) is the local degree, and sets \(h=\log H\).
Every nonzero element of \(I\) has height at least \(N(I)^{1/d}\) (p. 3).
The generator bounds have this order for fixed \(k\).

### Principal ideals and the unit lattice

Definitions 3.1–3.2 (p. 5) give distance functions, successive minima and the inhomogeneous minimum (covering radius for a norm).
For \(r\ge1\), (4.1)–(4.5) on p. 6 use the weighted logarithmic embedding \(\ell(\alpha)=(d_v\log|\alpha|_v)_{v\mid\infty}\).
The unit lattice in the zero-sum hyperplane has \(\ell^1\) covering radius \(\rho\), and \(\eta_k\) denotes the least logarithmic height of a nontorsion unit.
Lemma 4.2 (p. 7) identifies the first minimum as \(2d\eta_k\).

For principal \(I\), Theorem 4.3 (p. 7, (4.6)–(4.9)) sharpens Theorem 1.1 (pp. 1–2) by giving a generator with
\[
 h(\alpha)\le\max\left\{\frac{\log N(I)}d,\,
 \frac{r\log N(I)}{(r+1)d}+\frac{\rho}{2d}\right\}.
\]
Multiplication by a unit brings the logarithms near the vector with all coordinates \(\log N(I)/(r+1)\).
The radius estimate uses successive minima, the regulator and a lower bound for \(\eta_k\), taking \(2/(d(\log(3d))^3)\) from Voutier in (4.12), p. 9.
With \(C_1=\frac{r(r!)^3}{(2r)!\,d}(\log(3d))^{3(r-1)}\operatorname{Reg}(k)\) from (4.8), the minimum height is \(N(I)^{1/d}\) once \(N(I)\ge \exp((r+1)dC_1)\).
The rank-zero case is on p. 7.
Corollary 4.5 (p. 9) treats totally real, CM and abelian fields.
Propositions 4.7–4.8 (pp. 10–11) bound the best additive constant in the logarithmic estimate and exhibit equality in (4.6) at the prime above \(2\) in \(\mathbb Q(\sqrt p)\) for primes \(p\equiv3\pmod4\).

### Congruences and pairs of generators

Theorem 1.3 (pp. 2–3, (1.5)–(1.7)) gives a quantitative Chinese remainder theorem for pairwise coprime nonzero ideals of product \(I\).
If zero fails the prescribed congruences, some integral solution has every archimedean absolute value and its height at most \(\frac{\sqrt d}{2}(|D_k|N(I))^{1/d}\).
In (5.4)–(5.8), p. 13, the Minkowski embedding \(j\) counts both embeddings of each complex pair.
Theorem 5.2 quotes Banaszczyk’s Euclidean transference bound \(\mu_2(L)\lambda_1(L^*)\le d/2\) in dimension \(d\).
Lemma 5.3 (pp. 13–14) identifies \(j(I)^*=\overline{j(I^\vee)}\) using the trace dual \(I^\vee=I^{-1}\mathfrak d_k^{-1}\), where \(\mathfrak d_k^{-1}\) is the codifferent.
The lower bound \(\sqrt d\,(|D_k|N(I))^{-1/d}\) for the dual first minimum gives the covering bound for \(j(I)\).

For any nonzero integral ideal \(I\), the Minkowski estimate in Lemma 6.1 (p. 16) gives \(0\ne\alpha\in I\) with
\[
 H(\alpha)\le\max_\sigma|\sigma(\alpha)|\le B_I,\qquad
 B_I=(2/\pi)^{r_2/d}|D_k|^{1/(2d)}N(I)^{1/d}.
\]
For nonprincipal \(I\), Lemma 6.2 (pp. 16–18) prescribes congruences to correct the prime ideal valuations where \((\alpha)\) has excess multiplicity.
The resulting pair \((\alpha,\beta)\) generates \(I\) and satisfies \(H(\alpha,\beta)\le(\sqrt d/2)|D_k|^{1/d}B_I\) (Theorem 1.2, p. 2).

For totally real \(k\), Theorem 5.4 (p. 15) shifts the target to obtain a totally positive solution even for the zero class, with archimedean bound \(2\sqrt d\,(|D_k|N(I))^{1/d}\).
Theorem 1.4 (p. 3, §7 on pp. 18–20) obtains a totally positive pair for every nonzero \(I\), with joint height at most \(4d|D_k|^{2/d}N(I)^{1/d}\).

### Counting at bounded height

Theorem 1.5 (p. 3) counts single generators of a principal ideal for \(r\ge1\) as the height bound \(X\to\infty\).
The leading term is \(w_k(2r)!(d\log X)^r/((r!)^3\operatorname{Reg}(k))\), where \(w_k\) counts roots of unity.
Section 8 counts a translate of the unit lattice using Lipschitz boundary estimates (Definition 8.1 and Theorem 8.2, p. 20).
See (8.7) and Proposition 8.4 on p. 23 for the error in ranks at least two and the rank-one count, respectively.

For \(n\ge2\) and any nonzero ideal, Theorem 1.6 (p. 4) counts generating \(n\)-tuples of joint height at most \(X\) as \(X\to\infty\).
Equations (9.1)–(9.5) and (9.8) on pp. 24–25 pass from all nonzero tuples to generators by Möbius inversion on ideals.
The main term contains \(X^{nd}\) times a degree-\(r\) polynomial in \(\log(X^{nd})\) and the factor \(1/\zeta_k(n)\).
Theorem 9.1 (p. 25, (9.6)–(9.7)) gives an error bound for \(X>N(I)^{1/d}\) with constants depending on the field and the tuple length.
