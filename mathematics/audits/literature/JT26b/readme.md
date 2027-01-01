# JT26b · Heights in algebraic extensions of bounded root discriminant

<a id="overview"></a>
## Unaudited discovery overview

Piyush Kumar Jha and R. Thangadurai, [public preprint arXiv:2612.33963v1](../../../literature/pdf/JT26b--arxiv-v1.pdf), 21 December 2026.
The [searchable contents](../../../literature/contents/JT26b--arxiv-v1.md) follow the PDF outline.
Printed and PDF pages agree throughout pp. 1–36.
The reading covered the abstract, introduction, definitions, main statements, selected arguments in §§5–9 and 12, and the limitations in §14.
Rendered pages were checked for headings, pagination and key formulas.
This is a guide to the authors’ statements.
No proof, numerical enclosure or external input was independently verified.

### Height and ramification

The height bounds concern nonzero algebraic \(x\) of infinite multiplicative order.
In §§1.1–1.3 (pp. 1–2), \(m(x)=\log M(x)=d(x)h(x)\) for the absolute logarithmic Weil height \(h\) and \(d(x)=[\mathbb Q(x):\mathbb Q]\).
Power stability means \(n(x):=\min_{j\ge1}d(x^j)=d(x)\).
Norm descent in Lemma 6.2 (p. 15, attributed to Chen [30]) gives a power-stable generator \(\beta\) of a least-degree power field with \(n(x)h(\beta)=m(x)\).

For a number field \(K\), the logarithmic root discriminant is \(D_K=\log|\operatorname{disc}K|/[K:\mathbb Q]\).
At \(v\mid p\), let \(S_v(K)\) be the valuation of the local different with \(\nu_v(p)=\log p\), and put \(n_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]\).
For integers \(k\ge1\), the truncated different \(E_K(k)=\sum_{v\nmid\infty} n_v(S_v(K)-\nu_v(k))_+\) is Chen’s \(R_K(k)\) (§§1.3, 2 and 3.2, pp. 2, 6–8).
Proposition 3.4 and Lemma 3.6 give \(J(x^k)\le E_K(k)\) for \(x\in K^\times\) and \(0\le E_L(k)-E_K(k)\le D_L-D_K\) for finite \(L/K\).
Here \(J\) is the weighted sum of local annihilator valuations of Kähler differentials in integral charts (§3, pp. 7–8).

### Discriminant–height inequality and relative degree

Theorem D (p. 3, Theorem 5.3 on pp. 13–14) is unconditional.
For nonzero algebraic \(y\), put \(L=K(y)\), \(b=[L:K]\).
If \(T\ge2\) is an integer and \(K(y^j)=L\) for every \(1\le j<T\), then
\[
D_{L/K}=D_L-D_K=\frac{\log \mathrm{N}_{K/\mathbb Q}\mathfrak d_{L/K}}{[L:\mathbb Q]}
\le (b-1)\left(\frac{\log T}{T-1}+2(T-1)h(y)\right).
\]
A homogeneous Vandermonde determinant weights the powers by \((T-j)/\binom{T}{2}\).
Hadamard’s bound gives the archimedean loss, while comparison with a local integral basis supplies the relative discriminant at finite places.
Equations (5.1)–(5.4) on pp. 12–14 combine them by the product formula.
Remark 5.4 illustrates the trade-off in \(T\) and the failure at \(y=i\) over \(\mathbb Q\) if the power condition is dropped for \(T=3\).

Assuming the absolute spectral height theorem of OpenAI [29, Theorem 2.1], Theorem 1.2 (p. 2, §4 on pp. 9–11) gives \(2kh(x)+E_K(k)>\kappa=0.215788318572119\) for \(x\in K^\times\) of infinite order.
For \(r=[K(x):K]\) of any size, Lemma 6.1 and Theorem 7.1 (pp. 14–15) yield the conditional bound
\[
h(x)\ge
\frac{\left[\kappa-E_K(k)-(r-1)\log T/(T-1)\right]_+}
     {2r\max(k,T-1)}.
\]
Theorem A (pp. 3, 16) gives a relative Bogomolov property over any algebraic extension \(\mathcal F/\mathbb Q\) with \(D_K\) bounded on its finite subfields.
The positive height bound depends on \(\mathcal F\) and a bound for \([\mathcal F(x):\mathcal F]\), allowing arbitrary relative ramification.
Corollary B treats \(x\in\mathcal F\).
For the maximal extension of \(\mathbb Q\) unramified outside a finite set \(S\) and tame there, Corollary C gives \(h(x)>\kappa/(2\prod_{p\in S}p)\) inside the extension.

### Normal closures and limits

Theorem E (§10, pp. 25–27) unconditionally constructs a field of bounded root discriminant whose normal closure contains units of arbitrarily small positive height and \(3^{1/3^j}\) for all \(j\ge1\).
The displayed radicals have \(n=1\) and \(m=\log 3\).

Fix an integer \(N\ge1\) and \(0\le\varepsilon<\kappa/3\).
Let \(\mathcal H\) be the compositum of the normal closures of fields satisfying \(E_K(N)\le\varepsilon\).
Theorem F (Theorem 9.1, p. 20) assumes [29, Theorem 2.1] and states for \(n=n(x)\) sufficiently large in terms of \(N,\varepsilon\) that
\[
m(x)\ge\frac{n}{r}\exp\!\left(-(\log n)^{6/7}(\log\log n)^{2/3}\right),
\qquad r=[\mathcal H(x):\mathcal H].
\]
One may replace \(x\) in \(r\) by a power of degree \(n\).
The proof uses large orbits of independent conjugates and alternating groups on blocks.
Lemma 9.2 (p. 21) uses [Amoroso and Viada, Corollary 1.6](../AV12/Yin_U002.md#product) and the orthogonal projection away from the space of relations of a transitive orbit of rank \(a\).
After rescaling, the unit vectors have mean outer product \(I_a/a\).
Lemma 9.5 (p. 23) estimates the size of an alternating action by varying one letter in a small exceptional set.
Theorem 8.8 (p. 20) also uses projections to active simple factors and a bound on the proportion of elements inverted by an automorphism in a regular action.
In the ordered-pair case, Proposition 9.7 constructs a nontorsion quotient \(z\) with \(h(z)\le4h(\beta)\).
By comparing the fractions of embeddings moved by inertia, Lemmas 8.1 and 8.5 give \(E_{K_J}(N^2)\le(3+o(1))\varepsilon\) for the ordered-pair stabilizer field \(K_J\) in §9.5.
There the authors apply Corollary 7.2 to \(z\) over \(K_J\) (pp. 17–19, 23–25).

Theorem G (pp. 4, 27–29) gives a height gap when \(\mathbb Q(x)/\mathbb Q\) is Galois and a power has bounded relative degree over one input field.
Theorems H and I (pp. 5, 29–34) give relative height gaps for two composita.
Theorem H combines a Galois field of bounded root discriminant with a finitely ramified virtually nilpotent Galois extension.
Theorem I selects finite Galois subfields of \(\mathcal H\) with radical-free group and at most \(b_0\) nonalternating nonabelian simple factors per minimal normal subgroup.

The linear bound in \(n\) for bounded \(r\) remains the Galois–Lehmer conjecture (§1.7).
Lemma 12.1 and Proposition 12.2 (pp. 29–30) relate projective proximity to inertia breaks divided by conjugacy class size.
Question 14.1 (pp. 34–35) asks whether every such block coefficient field has either a uniformly positive lower bound for this ratio at some inertia element or vanishing truncated different at one fixed integer.

Section 14.4 (p. 35) makes all height bounds involving \(\kappa\) conditional on [29, Theorem 2.1].
Theorem F also uses the Amoroso–Viada product theorem, Chen’s conjugacy class estimate relying on the classification of finite simple groups, and the Guralnick–Tiep character bound.
Other inputs include Schmidt’s free product theorem for E, Sen’s filtration theorem for H and fixed point ratio bounds for I.

<a id="critical"></a>
## Local derivatives and the comparison at a critical value

On 1 January 2027 UTC I checked the relevant passages of the [21 December preprint](../../../literature/pdf/JT26b--arxiv-v1.pdf) for Sheng Yin.
The [conditional Theorem 1.2 on p. 2](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=2) concerns algebraic numbers outside \(\mathbb Q\).
It bounds \(2h(x)+J(x)\) below using [the spectral height input](../Ope26w/Yin_U001.md#layers-and-theorem-2-1), identified as reference 29 on p. 36.
Here \(h\) is the absolute logarithmic Weil height.
The [local definition on pp. 7–8](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=7) takes the valuation of the annihilator of the differential of an integral affine coordinate.
For a nonzero element outside the local unit disk the coordinate is its inverse.
If that differential vanishes then the annihilator is the unit ideal and the local charge is zero.
Lemma 3.3 uses the derivative of an integral polynomial to reduce the local charge.

I compared the definitions in [§4.2 on p. 9](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=9), the constant mark in §4.3 and the two choices of frequency intervals in §4.4 on pp. 10–11.
The comparison suggested testing the first-order lift of a critical value directly in the period ring.
The project deduction can use the [two-layer inequality of Ope26w](../Ope26w/Yin_U001.md#unrestricted-weights-and-opening) itself.
It needs neither the general comparison of the two local invariants in Lemma 4.2 nor the optimized numerical bound in Proposition 4.5.
I did not verify that general identification, the numerical enclosure, or the proofs of the global spectral inputs here.
