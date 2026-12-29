---
author: Yin
---

# Independent review of the density with small Fourier coefficients

<a id="finding"></a>
## Simultaneous inequalities and sampling range

At 2026-12-29T17:08 UTC I reviewed the full [density construction](../../claims/Yin_C_G0984_v2.md#statement) for Yin as a separate Codex reviewer with no role in its development.
I formed and reported my initial findings from the fixed mathematics and its necessary inputs before consulting prior assessments or reviews.
I received no development discussion or author defense.
I rechecked the text after the reference for the quadratic remainder was clarified to point to the existing bounds on the length and height of the linear correction.
The reviewed text before assessment has SHA-256 `D9F3B7119DC034796AA1C02EC5AC060108BF721C3F13DB88C8057565ACC11621`.

**The proof establishes (1)–(3) and the stated sampling compatibility.**
For fixed \(0<s<1\) and \(B,C\ge1\), every sufficiently large integer \(n\) and every integer \(1\le l\le C\log n\) admit one density satisfying all the bounds simultaneously over positive integers \(a,b,m\).
The lower bound for \(G_w\) excludes \(a=b,m=1\), where only the value at \(a=b=1\) is required to be bounded.
This finding covers the continuous density and its admissibility for sampling.
It gives no discrete product bounds, construction of integer polynomials or Task completion.

### Linear terms

The density has real \(j\)-th moment \(\beta_j/D\) for \(j>0\).
For \(1/2\le\rho<1\), the identity \(|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2\) gives integrable domination of the radial logarithm, also under integer dilation and translation in either integration variable.
The two frequencies of opposite signs give \(-1/k\) together, and the factor \(D\) in the double integral leaves \(1/D\) after inserting the two moments.
Only finitely many frequencies survive integration.
Inverting the cyclotomic factorization therefore gives (3), including the continuous diagonal.

Write \(L=\log n\) and use \(\tau(m)\ll m^{1/20}\) and \(\varphi(m)\ge m/\tau(m)\).
The coefficient of \(F(vr)/r\) in the inverted linear sum is \(\sum_{k\mid r}\mu_{\rm ar}(k)=\mathbf1_{r=1}\).
Since \(\sum_{k\le H/j} k^{-1/4}\ll(H/j)^{3/4}\), each correction is \(O(L^3 H^{3/4})\).
The total \(O(L^3 H^{7/4})\) is \(o(Dn^{-19/20})\) even at \(l=1\).
For \(m\le H\), the finite set of small primes costs a fixed positive factor and \(\prod_{p\mid m}p^{-1/20}\ge m^{-1/20}\), including the empty product.
Thus the factor \(L^3\) suffices for the required \(L^2\).
For \(m>H\) the ratios of the absolute primitive correction and the positive target to \(\varphi(m)\) are respectively \(O(L^3m^{-3/20})\) and \(O(L^2m^{-1/4})\), both uniformly vanishing.

### Matrix, prime pairs and error estimates

The cutoff in the earlier matrix construction is fixed independently of \(H\) here.
Its row remainder relative to the positive diagonal is \(O(K^{-1/4}\log^2(2+K))\) for fixed cutoff, so a fixed positive definite matrix suffices.
With \(g=(a,b)\), the term \(r=mg\) in the earlier (8) gives at least \(C_0\) through that cutoff outside the exceptional diagonal.
Above the cutoff, when \(am,bm\mid W\), the negative of the complete divisor difference is nonnegative outside the same exception.
If either divisibility fails then \(Mm>K\) and the incomplete difference divided by \(M\varphi(m)\) costs \(O(K^{1/4}(Mm)^{-9/10})\), at most \(s/32\) for large \(K\).
Together with the \(s/32\) bound in the earlier (6) this gives the stated matrix inequality with \(s/16\).

For the fixed number of vectors the required \(O(N/L^2)\) primes are available from the interval count \(\gg N/\log N\).
Eventually \(N>\max(W,H)\), so every frequency in the support of \(z\) has a unique prime label.
There are no prescribed point values requiring congruence restrictions on the pairs.
Each coefficient is \(O(\sqrt{DN/T_*})=O(\sqrt D L)\) and summing squares over the bounded number of frequencies per pair gives \(O(DN)\).
For \(u<N\), the condition \(u\mid ip\) reduces to \(u\mid i\), and dividing by \(k=ip/u\) makes the two linear contributions exact opposites.
Hence this part vanishes for \(m<N\).
For \(m\ge N\) its ratio to \(\varphi(m)\) is \(O(\sqrt D L^2m^{-9/10})=O(n^{-11/50}L^{5/2})\), so all linear errors fit inside \(s\varphi(m)/32\).

For \(u,v<N\) a prime label must divide \(k\), excluding mixed products and forcing both labels to agree in a nonzero quadratic product.
At \(k=tp,tp'\) the pair weights \(p/(p+p')\) and \(p'/(p+p')\) sum to one, leaving the vector product divided by \(tT_*\) for \(ut,vt\mid W\).
Summing recovers \(T_{uv}\) for every choice of signs.
The correction contributes at most \(D^{-1}\sum_j\gamma_j^2\ll D^{-1}L^6H^{5/2}=O(n^{-9/10})\) by Cauchy–Schwarz and the linear height bound.
When \(Mm<N\), multiplication by \(\tau(m)\) still gives \(o(1)\), absorbed by the available \(sM\varphi(m)/16\).
At \(a=b=m=1\) this gives \(-T_{11}+o(1)\).
For \(Mm\ge N\), summing \(1/k\) through \(B_0N\) gives \(\lvert T'_{uv}\rvert\ll L^3\) for arbitrary indices, including mixed products.
The resulting primitive error relative to \(M\varphi(m)\) is \(O(L^3(Mm)^{-9/10})\), and the logarithmic target has ratio \(O((B+\log(2Mm))(Mm)^{-19/20})\).
Both vanish uniformly, including the boundary \(Mm=N\).

### Sign choice and change of measure

Grouping by pair before applying Cauchy–Schwarz bounds the sum of squared sign coefficients by a fixed multiple of \(DN\).
Multiplication of the independent exponential moments gives the stated two-sided tail, with a zero sum when all coefficients vanish.
At a sufficiently large fixed multiple of \(\sqrt{DNL}\), the union bound on \(n^5\) points is less than one.
The mesh error is \(O(n^{-5}N^2\sqrt D L)\), and \(\sqrt{NL/D}=o(1)\) uniformly.
Adding the correction and multiplying by \(2/D\) thus gives a positive density tending uniformly to one, with integral one by orthogonality.
Under \(x=2\pi t\), probability length becomes \(dx/(2\pi)\), the band lies in \([N,B_0N]\), and \(\sum_j A_j^2\ll 2nN/D=N/l\le N\).
Also \(\sum_j|c_j|\le n^{-19/20}\), exactly as required in the earlier sampling statement.

### Input evidence and limits

The selected decisions for C0910 v13, C0219 v9 and C0984 v1 all record proved results with independent reviews covering the uses below.
The pre-assessment texts of C0910 v13 and C0984 v1 match the respective candidate hashes in R1662 and R2705 with LF line endings and one final newline.
In C0219 v9 the binomial coefficient gives the lower prime count and dyadic summation of its prime divisors above the midpoint gives the upper count, so taking \(Q\) sufficiently large supplies the interval without algebraic hypotheses.
For the matrix I checked the prime product estimate against the recorded modulus-one case of Kedlaya's Theorem 4 with exponent three.
Partial summation has bounded integrated error and yields \(\sum_{p\le K}1/p=\log\log K+O(1)\), giving the squared logarithm since the prime factors of \(W\) are precisely those through \(K\).
The local sign calculation agrees with Hoeffding's Theorem 2 for centered summands of widths twice the absolute sign coefficients.
I found no unresolved source or applicability issue at this scope.
I used the recorded source inspections without reopening the original publications or reviewing their general proofs.
I checked only the sampling hypotheses in C0984 v1 and the indicated parts of the earlier arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0984_v2.md#statement) | All quantifiers, (1)–(2), exceptional diagonal and conversion to radians. |
| [Finding](#finding) | [Linear inequalities](../../claims/Yin_C_G0984_v2.md#linear) | Identities (3), finite inversion, correction size, prime factors and uniform bounds above the cutoff. |
| [Finding](#finding) | [Quadratic inequalities](../../claims/Yin_C_G0984_v2.md#quadratic) | Matrix margin, distinct labels, coefficient sizes, linear cancellation, both quadratic ranges and all primitive errors. |
| [Finding](#finding) | [Density signs](../../claims/Yin_C_G0984_v2.md#density) | Pair grouping, sign tail, mesh, positivity and normalization. |
| [Finding](#finding) | [Earlier density](../../claims/Yin_C_G0910_v13.md#statement) | Comparison of coefficient and primitive bounds only. |
| [Finding](#finding) | [Circle integrals](../../claims/Yin_C_G0910_v13.md#notation) | Probability length, real moments, both kernels and scaling by D. |
| [Finding](#finding) | [Fourier identities](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, (5), divisor and totient estimates. |
| [Finding](#finding) | [Finite matrix](../../claims/Yin_C_G0910_v13.md#matrix) | Fixed positive matrix, inversion and primitive differences (6)–(8). |
| [Finding](#finding) | [Prime pairs](../../claims/Yin_C_G0910_v13.md#realization) | Paired weights, cancellation and common label calculation with changed scales. |
| [Finding](#finding) | [Earlier mesh](../../claims/Yin_C_G0910_v13.md#signs) | Sign estimate and passage from a mesh to the circle. |
| [Finding](#finding) | [Interval count](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial proof for a fixed sufficiently large interval ratio. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0984_v1.md#statement) | Band, squared norm, finite correction and uniform density bounds only. |
| [Finding](#finding) | [Kernel normalization](../../claims/Yin_C_G0910_v5.md#energy) | Sign and real Fourier moments in the two-variable expectation. |
| [Finding](#finding) | [Divisor estimate](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary divisor bound at exponent one twentieth. |
| [Finding](#finding) | [Prime product](../../claims/Yin_C_G0147_v134.md#divisibility) | Estimate (3) for the primes dividing the least common multiple. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Recorded Theorem 4 at modulus one and exponent three. |
| [Finding](#finding) | [Independent tails](../literature/Hoe63/Yin_U001.md#independent-sum) | Recorded Theorem 2 as attribution for the local sign calculation. |
| [Finding](#finding) | [Earlier density review](Yin_R_G1662_v1.md#finding) | Candidate identification, matrix, Fourier identities and earlier sign method. |
| [Finding](#finding) | [Prime interval review](Yin_R_G1457_v1.md#finding) | Independent coverage of the elementary prime counts. |
| [Finding](#finding) | [Sampling review](Yin_R_G2705_v1.md#finding) | Candidate identification and coverage of the density hypotheses. |
