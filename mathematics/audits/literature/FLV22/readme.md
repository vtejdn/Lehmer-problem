# Forsström, Lenells and Viklund on Wilson loops in finite Abelian lattice gauge theories

<a id="overview"></a>
## Unaudited discovery overview

The [retained preprint](../../../literature/pdf/FLV22--arxiv-v4.pdf) is [arXiv:2001.07453v4](https://arxiv.org/abs/2001.07453v4) of 11 November 2021.
All page numbers below agree with PDF positions in this 38-page edition.
The [journal article](https://doi.org/10.1214/21-AIHP1227) appeared in 2022.

The abstract and §§1.2–1.4 (pp. 1–4) describe the Wilson action on \(\mathbb Z^4\) for the cyclic group \(\mathbb Z_n\), \(n\ge2\), with a faithful one-dimensional representation.
For sufficiently large inverse temperature \(\beta\), Theorem 1.1 (p. 3, (7)) approximates the expectation of a generalized Wilson loop of length \(\ell\) by \(\exp[-\ell(1-\theta(\beta))]\), with \(\theta\) defined in (5) on p. 2.
The error bound is small at weak coupling when the proportion of corner edges is small.
The proof outline uses plaquettes on a spanning surface, estimates on vortices and resampling near the loop.
In §4, Theorem 4.1 (p. 14) states existence and translation invariance of the infinite-volume limit for local observables.
The authors use [Ginibre's inequality](#ginibre) to obtain monotonicity as they turn on additional plaquette interactions.

<a id="ginibre"></a>
## Yin's source note on Ginibre's inequality for torus characters

On 26 December 2026 I inspected the rendered [§4, pp. 14–15](../../../literature/pdf/FLV22--arxiv-v4.pdf#page=14), including Lemma 4.2 and (15)–(16) on p. 15.
The authors identify the lemma as Proposition 3 of J. Ginibre, *General formulation of Griffiths' inequalities*, their [reference 6 on p. 37](../../../literature/pdf/FLV22--arxiv-v4.pdf#page=37).
I checked that attribution in the preprint and did not directly consult Ginibre's original article.

Lemma 4.2 takes a compact space \(K\), a probability measure \(\mu\) and a conjugation-invariant family \(S\subset C(K,\mathbb C)\).
Condition (15) requires
\[
  \iint\prod_{i=1}^{m}\bigl(f_i(x)+s_i f_i(y)\bigr)\,d\mu(x)\,d\mu(y)\ge0
\]
for every finite list \(f_i\in S\) and every choice \(s_i\in\{-1,1\}\).
The cone is the uniform closure of polynomials in \(S\cup\{1\}\) with positive coefficients.
For \(f,g,-h\) in this cone, (16) gives \(\langle fg\rangle_h\ge\langle f\rangle_h\langle g\rangle_h\), where the expectation uses \(e^{-h}d\mu/\int e^{-h}\,d\mu\).

For the torus specialization take Haar probability on \(K=(\mathbb R/\mathbb Z)^d\) and the real family \(S=\{c_k(x)=\cos(2\pi k\cdot x):k\in\mathbb Z^d\}\).
In (15) write \(f_i=c_{k_i}\) and put \(x=u+v,\ y=u-v\).
This map preserves product Haar probability since it is a surjective torus homomorphism.
If \(q\) signs are negative, the cosine addition formulas give the left side of (15) as
\[
  2^m(-1)^q
  \left(\int_K
     \prod_{s_i=1}c_{k_i}(u)
     \prod_{s_i=-1}\sin(2\pi k_i\cdot u)\,du\right)^2.
\]
For odd \(q\) the integral vanishes under \(u\mapsto -u\), and for even \(q\) the prefactor is positive.
Thus (15) holds.

Take \(f=c_a,\ g=c_b\) and \(-h=\sum_{j=1}^N t_jc_{v_j}\) for arbitrary \(a,b,v_j\in\mathbb Z^d\) and nonnegative real \(t_j\).
All three functions belong to the cone, including the zero interaction by closure.
Hence (16) gives \(\operatorname{Cov}_h(c_a,c_b)\ge0\) without any graph or zero-sum condition on the frequencies.
This identifies the inequality proved directly in the [cosine covariance calculation preceding (14)](../../../claims/Yin_C_G0933_v126.md#fields).
