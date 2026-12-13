---
author: Yin
---

# Independent review of logarithmic growth in the disk for integral products

<a id="finding"></a>
## Whole-proof finding

**I recommend mathematical acceptance of [C925 v2](../../claims/Yin_C_G0925_v2.md#statement) at its stated scope.**
I found no gap in positivity, (2), (3), (10) or the stated applications.
The common conclusion in the two cases leading to (8) is the lower bound on \(\|V\|_{H^1}\).
There are attribution points below, separate from mathematical validity.
This finding makes no adoption or Task decision.

At 2026-12-12T21:53 UTC I completed the mathematical check as a separate Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and review scope without proposer discussion, defenses or prior verdicts.
I checked the entire 261-line file with SHA-256 `F81B3DB48A1CD8DFBAD0234EE31C589DE79F1CBD0D151ED86E5DAA6200A3CC54`.
I also read and reconstructed the [initial-list argument](../../claims/Yin_C_G0147_v212.md#statement) at SHA-256 `71E368DF0DAA9E643FD10BE597FE2A4E0773A83CDF9C632CCF7490153EAC2849`.
After forming my findings on the proof and its inputs I compared the relevant parts of [R1472](Yin_R_G1472_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding), [R1387](Yin_R_G1387_v1.md#finding), [R1479](Yin_R_G1479_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) and then [R1538](Yin_R_G1538_v1.md#finding).
The checks below do not assume any verdict or selected assessment of v212.

### The germ, the disk and inversion

The normalized factors define analytic germs for every complex weight.
After division by the previously determined binomials the coefficient at index \(n\) uniquely gives \(-a_n\), since all inverses of constant-one integer series are integral.
This uses every coefficient of \(F\) as needed, without assuming integer weights or integer logarithm coefficients.
Taking the formal negative logarithm yields \([z^n]\ell=\sum_{d\mid n}a_{n/d}/d\).
If the expansion stops, its rational logarithmic derivative has poles only at roots of unity.
Equality of germs implies equality of rational functions, whereas \(F'/F=\sum_\lambda w_\lambda/(z-1/\lambda)\) has each listed pole because the bases are distinct and the weights nonzero.
Thus one nontorsion base suffices and the empty product is excluded by infinite support.

On the circle \(|1-\lambda z|=|\lambda||1-z/\bar\lambda|\) for an exterior base.
Every copy of \(D_0\) contributes \(e^\mu\), including a copy composed with any power, with no factor of \(k_j\) in the logarithm.
All denominators are zero-free on the closed disk.
The boundary modulus and \(D(0)=1\) give \(\|D\|_\infty\le e^s\) by the maximum principle and \(\|D-1\|_2^2=e^{2s}-1\) by Parseval.
The remaining estimate in (5) follows from
\[
 \|D-1\|_4^4\le(1+e)^2(e^{2s}-1)\le(1+e)^2(e^2-1)s
 \qquad(0\le s\le1).
\]
Here and below analytic norms are radial Hardy norms with probability arclength.

The chain rule gives \(z(\mathcal T\ell)'=-\mathcal L F+\sum_j c_j(\mathcal L F)(z^{k_j})\).
The \(1/k_j\) cancels exactly.
All poles are nonzero and the power maps are locally invertible at their preimages.
Coincident poles add residues and remain at most simple.
A single zero of \(D\) there suffices in the open disk, regardless of weights, repeated dilations or zero coefficients.
This proves existence and uniqueness in (4) by simple connectivity.
Even at the boundary, \(1/|z-z_0|\) is locally area integrable.
Radial integration of \(V'\) bounds each mean of \(|V|\) by \(\int_0^1m_1(a)\,da\).
Monotonicity of the means of the subharmonic modulus bounds this by twice the outer half integral.
Since \(2a^2\ge1/2\) there and \(dA\) has radial density \(2a\), (6) gives \(\|V\|_1\le4e^s\) times the area in (3).

A dilation takes a radial mean at \(\rho\) to one at \(\rho^k\) and a squared coefficient sum through \(m\) to one through \(\lfloor m/k\rfloor\).
Thus the Neumann inverse costs at most \((1-q)^{-1}\) both on \(H^1\) and on each truncated coefficient space.
On series vanishing at zero the \(h\)-th iterate of \(I-\mathcal T\) starts at order at least \(2^h\).
The finite coefficient inversions therefore agree with the analytic inverse by continuity of coefficient evaluation.
In particular \(W(0)=0\), and no estimate requires \(k_j\le m\) or any spacing of indices.

### Hardy input and all prefixes

I accept the upper estimate in [C147 v210, (8)](../../claims/Yin_C_G0147_v210.md#hardy).
I checked [Pau16, arXiv:1312.0727v1, (1.1) and Theorem 1.3, pp. 1–3](https://arxiv.org/pdf/1312.0727#page=1), [Theorems A and B, pp. 5–6](https://arxiv.org/pdf/1312.0727#page=5) and [§5.1, pp. 12–13](https://arxiv.org/pdf/1312.0727#page=12).
In dimension one \(Rh(tz)\,dt/t=z h'(tz)\,dt\) and the sphere measure is probability arclength.
The primitive vanishes at zero and its area function is bounded by the maximal function of \(U\) times the area function of \(h\).
For both triples \((p,s_{\rm Hardy},q_{\rm Hardy})=(4,4,2),(2,2,1)\), Hölder on the output power uses \(2,2\).
This gives absolute operator constants for these two uses.
The differentiated symbols are centered, so no reverse estimate for constants is needed.

At every \(m\le N\), the logarithm remainder has order at least \(m+1\), also after \(\mathcal T\).
Differentiating loses one order, multiplication by \(D\) loses none and taking the centered primitive restores it.
Thus \(V-\mathcal T E_m\) through \(m\) equals the corresponding part of \(I(D-1,\mathcal T E_m)\).
The argument of \(1-\rho e(x)\) is bounded and its squared modulus is \((1-\rho)^2+4\rho\sin^2(\pi x)\).
For \(\rho\ge1/2\) the logarithm is bounded in modulus by \(C+|\log\|x\|_{\mathbb T}|\), with integrable fourth power, and smaller radii pose no singularity.
Rotations and dilations preserve this uniform bound.
Writing \(A_m=\|a\|_{\ell^2[1,m]}\), the triangle inequality gives \(\|\mathcal T E_m\|_4\ll(1+q)\sqrt t\,A_m\).
Pau's first triple, (5), Parseval and the inverse **on this prefix** give (7) with \(1+q\le2\).
This also holds before the first occupied index, where both sides vanish.
No bound on the untruncated norm of \(\ell\) or on the later exponents has entered.

### Independent check of C147 v212

Write \(L_*=\log(2+t)\), \(Q=\lceil L_*\rceil\ge2\) and \(y=10^7Q\) in that argument.
The dilation product costs at most \(\prod_{p\le y}(1+1/p)\ll\log(2y)\ll\log(2L_*)\) on \(H^1\) and on each initial quadratic coefficient space.
I accept [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at modulus one, \(A=3,\epsilon=1\).
Partial summation integrates the error against \(dx/x^2\) with bounded cost and gives \(\log\log y+O(1)\) for the reciprocal prime sum.
For each harmonic divisor \(d\), the multiplier on \(a_{n/d}\) is \(d^{-1}\sum_{h\mid\gcd(d,\prod_{p\le y}p)}\mu_{\rm M}(h)\).
This retains \(d=1\) and the tail with every prime factor above \(y\), even if \(n/d\) has small factors.

At each \(m\), projecting \(AB\) in v212 onto the monomials \(X(n)\) through \(m\) gives the tail exactly by orthogonality with conjugation.
Hölder and \(\|A\|_\infty\le\sqrt t\,\|A\|_2\) give the factor \(t^{1/(2Q)}\le\sqrt e\) in (5), without independence between \(A\) and \(B\).
Labeling the \(jQ\) prime occurrences in each product bounds the number of ordered representations in \(B_j^Q\) by \(Q^{jQ}\), including repeated primes.
Cauchy–Schwarz per product and summing squared tuple weights give
\[
 \|B_j\|_{2Q}\le Q^{j/2}\|B_j\|_2
 \le (Q\sum_{p>y}p^{-2})^{j/2}\le(2Q/y)^{j/2}.
\]
Ordering the primes covers every integer in the layer, and \(1/\lfloor y\rfloor\le2/y\).
Summing with ratio at most \(1/2\) gives \(2\sqrt{2eQ/y}<1/100\) after interpolation.
If the cutoff norm is at most \(C_K\log(2L_*)\), then \(c_0\le1/(64C_K)\) suffices for relative error below \(1/32\) at every prefix.

The complete blocks have \(b_j=32^{2j}\), \(D_j\ge1\).
The chosen normalization gives \(\|P_j\|_\infty\le1\), \(\|P_j\|_2=b_j^{-1/2}\) and pairing against the exact coefficients gives \(D_j\), also for complex phases.
Doubling negative modes of \(|P_j|\) and keeping the mean gives real part \(|P_j|\) and squared norm at most \(2/b_j\).
Poisson smoothing preserves nonnegative real parts and gives absolutely convergent series.
Exponentiation with a minus sign preserves the nonpositive spectrum, also in the limit by the Lipschitz constant one on the right half-plane.
Telescoping \(1-e^{-|P_j|}\) with the later damping factors bounds the test by \((1-e^{-1})^{-1}\).
The correction has norm at most \(\sqrt{2/b_j}\sum_{h\ge1}32^{-h}=\sqrt{2/b_j}/31\).

Only frequencies \(1\) through \(m_j=\max I_j\) enter each radial pairing, so its limit is a finite sum.
The substitution and correction together cost at most
\[
 \left(\frac1{32}+\frac{33\sqrt2}{32\cdot31}\right)
 \frac{A_{m_j}}{\sqrt{b_j}}
 \le\frac18\sum_{i\le j}32^{i-j}D_i .
\]
This includes the error at unoccupied indices.
Summation costs at most \(4/31\) of the main sum.
For \(d\) complete blocks, \(d\ge1\) and \(t<\sum_{j=0}^d1024^j\), whence \(L_*\le d\log2048\) and \(d\le\sum_jD_j\).
This checks v212 (3) and (2) with absolute constants.
For a shorter initial list with positive occupancy the divisor sums restrict exactly and \(\log(2L_*)\) can only decrease.
There is no hypothesis on higher coefficients or license to discard arbitrary intermediate entries.

### Positivity and the two parameter ranges

If \(\mu=0\), taking \(r=0\) gives \(D=1\) and exact agreement for every \(t\).
The unbounded lower bounds from v212 contradict (6) for the same \(V\).
For \(s>0\) put \(L=\log(1/s)\).
When \(1-q>1/L\) the choice \(t=\lfloor e^{L/4}\rfloor\) gives \(L/4\le L_*\le L/2\) for large \(L\).
The relative error in (7) is at most \(CL e^{-L/8}\le c_0/\log(2L_*)\) eventually with an absolute threshold.
Applying v212 to \(W\) gives \(\|W\|_1\gg L/\log L\), and \(\|V\|_1\ge(1-q)\|W\|_1\).
For \(1-q\le1/L\) the first occupied coefficient survives both \(\mathcal T\) and (4), since every dilation raises its order and \(D(0)=1\).
Cauchy's inequality gives \(\|V\|_1\ge1\ge(1-q)H(s)\).
Thus line 171 holds for the resulting bound on \(V\).
The latter case neither needs nor establishes the intermediate lower bound \(\|W\|_1\gg H(s)\) from (7).
Division by \(4e^s\le4e\) proves (3) uniformly in all the parameters, including \(r=0\).

### The reflected logarithm

For (9) the nonzero \(h\) has at most countably many forbidden radii.
After rescaling along the other radii, removal of the finite Blaschke product with multiplicities leaves an analytic function zero-free on a neighborhood of the closed disk, hence with a square root on a slightly larger disk.
Both factors have squared boundary modulus \(|h(\xi z)|\) on the circle.
For \(Ua\,b'\) use \(Ua,b-b(0)\) in Pau's second triple and reverse \(a,b\) for the other term.
Centering cannot increase the quadratic norm, giving a total bound \(2C_{2,1}\|U\|_\infty\|h\|_1\).
Compact convergence of derivatives and primitives on each smaller disk suffices before taking the supremum.
For \(h=0\) the bound is immediate.
The quadratic identity follows termwise by angular Parseval and nonnegative integration, since \(4n^2\int_0^1 a^{2n-1}\log(1/a)\,da=1\).
Applying it to the primitive and bounding \(U\) gives the constant one in (9).

With \(r=0\), \(\ell=g-\sum_{\rm ext}w_\lambda\log D_\lambda\) near zero, fixing the sign in \(V'\).
Reflections may coincide without affecting this identity.
For any exterior subset \(S\) of logarithmic mass \(\mu_S\), the product rule gives \(\sum_{\lambda\in S}(D/D_\lambda)D_\lambda'=(D/D_S)D_S'\).
Thus (9) and the subproduct version of (5) give
\[
 \left\| I(D/D_S,D_S)\right\|_2
 \le e^{\mu-\mu_S}\sqrt{e^{2\mu_S}-1}
 \le e\sqrt{(e^2-1)\mu}\quad(\mu\le1).
\]
The empty subset gives zero.
The four nonnegative parts of the real and imaginary weights each integrate indicators over \([0,B]\), with only finitely many distinct sums.
The triangle inequality thus costs at most four times \(B\) times this bound, independently of cardinality and phases.
Since \(g\in H^4\) by the individual logarithm bounds, (9) on \(I(D,g)\), \(H^2\subset H^1\) and (8) prove (2).
No weighted estimate is used in (3).

### Corrections, optimization and the full dyadic lists

For constant-one polynomials the contribution per factor \(1-\lambda z\) is \(\log^+|\lambda|\), counted with multiplicity.
I checked the probability convention in [Den09, p. 1](../../literature/pdf/Den09.pdf#page=1) and the centered formula in [Hay59, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8), including boundary zeros.
A monic unit minimum is separable and the product of the root moduli is one, so reversal leaves its total logarithmic measure unchanged.
There is no division by degree.

The constant-one cyclotomic products and their inverses are integer series units.
Collecting orders preserves the surviving nontorsion divisor and gives \(0<\mu\le M\) since cancellation can only remove exterior bases.
For example \(\sqrt{1-4z}=1-2Y\) with \(Y=z+Y^2\) and \(Y(0)=0\) is integral by recursion and nonrational by the simple zero of the radicand.
As \(F^b=PC^b/(QD^b)\), both logarithmic expressions scale by \(b\).
For \(p\ge2\), \(1-1/p\ge1/2\) and \(H(2\mu)\ge H(2M)\asymp H(M)\) by monotonicity of \(x/\log x\) for \(x>e\) and a fixed shift of \(x=\log(1/M)\).
This proves (10) before taking the infimum, and \(r=0\) gives the plain logarithmic derivative version.

In [v1](../../claims/Yin_C_G0925_v1.md#test) the fractional power of the squared coefficient is exactly \(|F_p|\).
For its integral minima all factors at zero have unit constant up to sign, so neither the factors nor their pullbacks vanish inside any finite-place unit disk, even at the chosen prime.
There is no finite pole cost.
Signs disappear under \(\mathcal L\), and multiplying the allowed quotient by the appended torsion product permutes the allowed quotients.
The same lower bound therefore survives every nonempty finite prime average and independent optimization, without requiring attainment or any upper estimate.

For \(b=2^t\) the full \(P_j\) is \(\det(I-zA^j)\) for the integral companion matrix of \(P_0\).
The [C917 v22 passage](../../claims/Yin_C_G0917_v22.md#power) uses \(a=b\) in the present notation and compares exponents \(b,2b\).
I checked [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with prime two and exponent \(t+1\).
Reversing the full characteristic polynomials gives \(P_b\equiv P_{2b}\pmod{2b}\) with multiplicities.
Equivalently, the integral coefficient map for squaring is \(x_i^2+2Q_i(x)\) in coordinate \(i\) by symmetric functions modulo two.
It fixes the initial integer vector modulo two and gains one digit in each of \(t\) iterations on the adjacent pair.
Consequently \(P_b/P_{2b}=1+2bzD_*\) with \(D_*\in\mathbb Z[[z]]\).
For \(b>1\), \((2b)^m\binom{1/b}{m}\) has valuation \(m-v_2(m!)\ge1\) at two for \(m\ge1\).
Odd-prime integrality follows by unique coefficient recursion dividing by \(b\), a local unit.
For \(b=1\) division suffices.
For \(b>1\) I checked the same specialization in [PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1), since retaining coefficients at multiples of \(b\) and dividing their indices by \(b\) still gives a series congruent to one modulo \(2b\).
Only the congruence and root argument from v22 are needed, independently of its determinant hypotheses.

Positivity already proved applies to \(P_1\), so \(u>0\).
The full measures are \(bu,2bu\) even with collisions, forcing a surviving nontorsion divisor and giving \(M=3bu\).
Thus the lower bound divided by \(b\) diverges if \(bu\to0\).
When degree is preserved at both powers the two lists are individually simple, hence the collected exterior weights have modulus at most \(1/b\).
Raising to \(b\) scales \(g\) by \(b\), giving \(\|bg\|_1\ge c b H(3bu)-\sqrt{3bu}\gg bH(3bu)\) for small \(bu\).
The area application does not need simplicity.

For real weights the boundary log modulus is \(\sum_{\rm ext}w_\lambda\log|\lambda|-\Re g\) almost everywhere.
There is no general \(L^1\) recovery estimate of the required kind.
For instance \(2\rho z/(1-\rho z)\) has real part on the circle equal to the Poisson kernel minus one, of norm at most two, while its analytic norm grows at least logarithmically by integration over \(1-\rho\le|\theta|\le1\) as \(\rho\uparrow1\).
This concerns general projection only.
The proof produces necessary growth, with no upper bound giving a contradiction and no resolution of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and limits

I found no unresolved external proof premise.
I checked the specific statements and calculations above, without a full audit of the source papers, the proofs of Pau's area and maximal theorems, or proof-assistant verification.
[LR17b, §3 and §7, pp. 6 and 10–11](../../literature/pdf/LR17b--arxiv.pdf#page=6) supplies the model and a largest-prime comparison.
[JKS24, Notation 2.7 and Lemmas 2.8–2.11, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11) supplies the damping construction with the opposite spectral direction.
I checked those passages against v212, which derives its own bounds with every prime factor large and uses \(2\pi\) consistently.

The fixed text proves (9) locally and cites Pau for the bilinear input.
Its source account should also identify the established companion operator estimate itself.
I checked [Aleman, Cascante, Fàbrega, Pascuas and Peláez, arXiv:2311.05972v1, pp. 2–4, Theorem 1.1(a)](https://arxiv.org/pdf/2311.05972#page=4) with \(\alpha=-1,p=1,(\ell,m,n)=(0,1,0)\), so \(S_U h=I(U,h)\) and the upper cost is \(O(\|U\|_\infty)\).
The quadratic calculation is the normalized [Littlewood–Paley identity, Qian v1, (1.2), p. 4](https://arxiv.org/pdf/1912.09655#page=4).
For the projection caveat see also [Melentijević and Marković v4, p. 1](https://arxiv.org/pdf/1912.08944#page=1).
These references identify locally verified facts.
The attribution of (9) in C925 v2 and the corresponding bibliography maintenance remain for the responsible author.

At 2026-12-12T21:58 UTC I also checked the revised v212 with SHA-256 `E28442B79F943A0F4A8E2C01F005E389AFABFAC4943545C779A79BED908CE890`.
Omitting only its new lines 95–96 in memory reproduced the original digest above.
These lines address the [R1538 attribution finding](Yin_R_G1538_v1.md#finding) on homogeneous layers.
I checked [Defant and Mastyło, (12) and Theorem 2.1(ii)](https://link.springer.com/article/10.1007/s00365-015-9319-x) and [the preprint, pp. 3–4](https://arxiv.org/pdf/1508.05556#page=3) with exponents \(2,2Q\) and degree \(j\), giving precisely \(Q^{j/2}\).
Their account credits the upper estimate to Bayart.
The citation supplies attribution and leaves the counting proof intact.
The v212 bindings apply to both inspected texts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C925 v2 statement](../../claims/Yin_C_G0925_v2.md#statement) | All assumptions, distinct bases with arbitrary nonzero complex weights, positivity, (1)–(3), absolute thresholds and arbitrary dilations at the specified hash. |
| [Finding](#finding) | [Pole removal](../../claims/Yin_C_G0925_v2.md#analytic) | Formal expansion, nontorsion, (4)–(6), simple poles, integrability and compatible inversions. |
| [Finding](#finding) | [All prefixes](../../claims/Yin_C_G0925_v2.md#prefix) | (7), zero mass, both regimes in (8) at the scope above and the uniform area conclusion. |
| [Finding](#finding) | [Analytic logarithm](../../claims/Yin_C_G0925_v2.md#outer) | Both estimates in (9), subproducts, complex weights and (2). |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0925_v2.md#applications) | Entire section including (10), plain derivative, optimized test, dyadic roots, degree qualification and real-part limitation. |
| [Finding](#finding) | [C147 v212 statement](../../claims/Yin_C_G0147_v212.md#statement) | Exact initial-list hypothesis and both bounds, shorter lists and unrestricted higher coefficients at the identified input. |
| [Finding](#finding) | [C147 v212 moments](../../claims/Yin_C_G0147_v212.md#rough) | Cutoff, orthogonality, prime layers and constants in (4)–(7) for every prefix. |
| [Finding](#finding) | [C147 v212 pairing](../../claims/Yin_C_G0147_v212.md#test) | Block tests, spectral support, (8), summed errors and deduction of (3) and (2). |
| [Finding](#finding) | [C147 v198](../../claims/Yin_C_G0147_v198.md#gap) | Formal integer recursion and sign only. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Factorwise reflection only. |
| [Finding](#finding) | [C147 v210 reflection](../../claims/Yin_C_G0147_v210.md#analytic) | Individual factors, boundary modulus and Hardy norms in (4). |
| [Finding](#finding) | [C147 v210 Hardy input](../../claims/Yin_C_G0147_v210.md#hardy) | Single logarithm and Pau upper estimate (8) at the two triples needed in v2. |
| [Finding](#finding) | [C147 v210 damping](../../claims/Yin_C_G0147_v210.md#occupancy) | Reversal of the one-sided test as used in v212. |
| [Finding](#finding) | [C147 v210 cutoff](../../claims/Yin_C_G0147_v210.md#witnesses) | Product norm and harmonic cancellation in (13). |
| [Finding](#finding) | [C147 v209](../../claims/Yin_C_G0147_v209.md#sieve) | Divisor identity (5) alone, without any real Fourier normalization. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal prime sum by partial summation. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, prime count only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, constant-one root formula and boundary zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, radius one for polynomials. |
| [Finding](#finding) | [C925 v1 test](../../claims/Yin_C_G0925_v1.md#test) | Differential, area exponent, input class, optimization and averaging only. |
| [Finding](#finding) | [C925 v1 finite costs](../../claims/Yin_C_G0925_v1.md#finite) | Integral case of (2) and torsion invariance only. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#power) | Adjacent dyadic congruence and extraction with full multiplicities only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) at two, full lists and coefficient lifting. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence for the integral companion matrix. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for dyadic orders greater than one. |
