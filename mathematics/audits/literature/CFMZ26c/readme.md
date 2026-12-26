# CFMZ26c — Algebraic Bernoulli convolutions outside the Salem case

<a id="overview"></a>
## Unaudited discovery overview

Cheng, Fang, Ma and Zhang's public preprint [arXiv:2612.39357v1](https://arxiv.org/abs/2612.39357v1) (math.PR, 23 December 2026) has [106 pages](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=1).
The [searchable contents](../../../literature/contents/CFMZ26c--arxiv-v1.md) and [term index](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=103) use the same printed and PDF page numbers.
The reading covered the abstract, introduction and proof outline, §§2–4 and selected statements and arguments in §§5–19.
The printed contents, criteria and selected formulas were checked against rendered pp. 1–4, 12–15, 18, 25–27, 29, 35–36, 39, 41–42, 48, 54–57, 75, 79 and 98–99.
The proofs and cited inputs have not been independently checked.
The quartic Salem papers CFMZ26 and CFMZ26b are separate works.

### Entropy of distinct values

In [§§1.1–1.2, (1.1)–(1.4), pp. 3–4](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=3), independent binary digits \(X_j\) have probability \(v\in(0,1)\) of one.
For algebraic \(1<\beta<2\), put \(\lambda=\beta^{-1}\), \(\chi=\log\beta\) and \(\mu_{\lambda,v}=\operatorname{law}(\sum_{j\ge0}\lambda^j X_j)\).
The law \(p_{n,v}\) of \(\sum_{j=0}^{n-1}\beta^{n-1-j}X_j\) combines the masses of words with equal values (exact overlaps).
The rates \(h_r(\beta,v)=\lim_n H_r(p_{n,v})/n\) use natural logarithms without division by \(\chi\).
These include Shannon entropy at \(r=1\) (Garsia entropy for fair digits), Rényi entropy at \(1<r<\infty\), collision entropy at \(r=2\) and min-entropy at infinity.

[Theorems A and B and Corollary C, p. 4](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=4) exclude Salem bases but allow unit-circle conjugates.
They state that absolute continuity is equivalent to \(h_1>\chi\), with singularity for \(h_1\le\chi\), and that an \(L^r\) density for \(1<r<\infty\) is equivalent to \(h_r>\chi\).
A density belongs to every finite \(L^r\), \(r\ge1\), exactly when \(h_1>\chi\) and \(h_\infty\ge\chi\).
This leaves boundedness undecided at \(h_\infty=\chi\).

[Lemma 2.1 and (2.1), pp. 11–13](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=12) include Salem bases.
At a cut after \(n\) digits a total admits at most \(B_n\) pairs of block values, independently of the remaining length.
Thus \(0\le H_r(p_{n,v})-nh_r\le\log B_n\) uniformly in \(v,r\) at fixed base.
With exact overlaps one may take
\[
B_n=1+\left\lfloor n^{u_*}\prod_{|\alpha|\ne1}\bigl||\alpha|-1\bigr|^{-1}\right\rfloor,
\]
where \(u_*\) counts unit-circle roots of the primitive minimal polynomial \(P=\sum_{a=0}^d u_a X^a\), \(u_d>0\), and the product runs over its other roots.
Without exact overlaps \(B_n=1\) suffices.

### Where Salem exclusion enters

[Equation (2.3), p. 14](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=14) separates the total logarithmic Mahler measure into
\[
m(P)=\chi+\Lambda,\qquad
\Lambda=\log u_d+\sum_{\alpha\ne\beta,\,|\alpha|>1}\log|\alpha|.
\]
If \(\Lambda=0\), counting distinct values gives \(h_r\le\chi\) for all orders, including for Salem numbers.
This count leaves the density question at equality open.
For necessity, exact overlap forces a unit and §3.2 handles Pisot singularity separately.
Excluding Salem then gives another expanding conjugate \(\gamma\).
[Lemma 3.2, pp. 18–19](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=18) finds two words with overlapping real cylinders whose values at \(\gamma\) differ by more than \(1/(|\gamma|-1)\), precluding equality after any equal-length continuations.
Proposition 3.3 uses the resulting conditional entropy, while Lemma 3.4 and Proposition 3.5 use boxes in both embeddings and disjoint cylinders to obtain strictness for higher orders (pp. 20–24).

For sufficiency the authors round \(\beta^j x\) to \(a_j=\lfloor\beta^j x+1/2\rfloor\) and set \(z_j=\beta^j x-a_j\) in [§4, (4.4)–(4.14), pp. 25–28](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=26).
The integer \(e_j=\sum_a u_a a_{j+a}=-\sum_a u_a z_{j+a}\) detects failures of the recurrence.
The cost \(\mathcal A(I,x)\) adds to the count of \(e_j\ne0\) the sum over \(j\in I\) of \(\sum_{|\alpha|=1}|w_j(\alpha)|^2\), where (4.8) gives the coefficients of the homogeneous continuation from the current \(d\) integers.
Lemma 4.1 compares this cost with \(\sum_{j\in I}|z_j|^2\) up to base-dependent additive and multiplicative constants.
The estimates use \(1/|P'(\alpha)|\) in (4.10) and geometric decay away from the unit circle on p. 28.
[Proposition 4.3, p. 29](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=29) exhibits zero failures with squared error of order \(Nh^2\) for \(0<h\le1/10\) at the degree-eight base below.

[Definition 6.1 and Lemma 6.2, pp. 35–36](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=36) bound a run of zeros by \(D_i\), testing integrality of the continuation and growth at the other expanding roots.
For a Salem base these tests allow the full remaining length.
[Theorem 6.5, pp. 39–42](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=39) fixes \(\Lambda>0\) and an integer \(H\ge2\) with \((H-1)\Lambda>\chi\).
For fixed \(0<c<C\), \(M_0\ge0\) and positive integer \(A\), all sufficiently large \(m\) force at least \(A\) failures on \([m,Hm)\) whenever integers approximate \(y\beta^j\) within \(M_0\) for \(m\le j<Hm+d\), uniformly for \(c\le|y|\le C\).
The norm and Subspace Theorem arguments use the saving \((H-1)\Lambda-\chi\), with exponent divided by \(d\) in the product of linear forms on p. 41.
The threshold \(m_{\mathrm{ann}}\) is for fixed \(\beta,H\).

### Fourier estimates and limits

For \(T>(1-\lambda)^{-1}\) and \(h\in\mathbb Z\), [(4.1)–(4.3), p. 25](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=25) give
\[
|b_h|^2=|\widehat\mu_{\lambda,v}(h/T)|^2\le e^{-4v(1-v)C(h)},\qquad C(h)=\sum_{j\ge0}\sin^2(\pi\lambda^jh/T).
\]
For a finite set of frequencies and sufficiently large \(N\), Lemma 4.2 groups the reversed starts \(x=\beta^{1-N}h/T\) into rows with common \(a_0\) and distinct \(a_N\).
The authors encode failures by ranks and \(D_i\), then add randomly shifted signed paths.
Under (5.4) with \(L\mid N\), this replaces a length loss \(e^{\epsilon N}\) by \(C_{\epsilon,L}e^{\epsilon k}\) in a weighted row sum for paths of cost at most \(k\) (§7, Theorem 8.1 and (9.3), pp. 42–55).

[Theorem 9.1 and §§9.2–9.3, pp. 54–57](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=54) give \(\sum_{h\in\mathbb Z} e^{2\sigma C(h)}|b_h|^2<\infty\) for some \(\sigma>0\) if \(h_2>\chi\).
The proof chooses \(b\) with \(B_b\beta^b\sum_z p_{b,v}(z)^2<1\), then \(\eta>0\) small enough for (5.3) to stay below one.
Lemmas 9.2–9.3 with \(\delta_0=1\) allow \(0<\sigma\le4\eta v(1-v)/(b\pi^2)\).
For \(1<r\le2\) the authors use a conditional Fourier square sum with moment \(1-1/r\) (Lemma 10.1, Proposition 12.1 and §12.1).
For \(r>2\) they choose \(s>r\) with \(h_s>\chi\) and combine restriction on \(C(h)\le K\) with convolution by the multiplier \(e^{-tC(h)}\) ([Theorem 13.1 and Proposition 13.3, pp. 75–78](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=75), §18.2).
Theorem 14.1 (p. 79) gives uniformity over compact bias sets inside \(h_s>\chi\) at fixed base.

[Theorem D, pp. 4–5](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=4) prescribes any finite upper endpoint \(r>2\) of the density range \([1,r)\) by varying the bias at \(\beta=\sqrt\theta\), where \(\theta>1\) solves \(X^4-X^3-X^2-X+1=0\).
The density statement concerns \(\sqrt\theta\), with expanding conjugate \(-\sqrt\theta\).
In [(2.5), p. 15](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=15), and [§19, pp. 98–99](../../../literature/pdf/CFMZ26c--arxiv-v1.pdf#page=98), splitting powers modulo \(m=2^j\), \(j\ge1\), preserves all \(h_r\) at \(\theta^{1/m}\) and divides \(\log\theta\) by \(m\).
The displayed minimal polynomials have constant Mahler measure by the root product.

**Limit for Lehmer's problem.**
Along a hypothetical sequence with \(m(P)\to0^+\) and \(0<\Lambda=o(m(P))\), even \(h_r=m(P)+o(m(P))\) would leave the sign of \(h_r-\chi\) undetermined.
The required \(H>1+\chi/\Lambda\) would diverge.
The fixed-base Fourier bounds supply no uniform estimate along such a sequence and no nonzero periodic point of small squared distance to the integers.
