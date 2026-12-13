---
author: Yin
---

# Independent whole-proof review of the covering and packing bounds in G0917 v177

<a id="finding"></a>
## Finding on the fixed candidate

**I recommend acceptance of (1) and (2) at their full stated scopes.**
I found no mathematical gap or unresolved premise.
For \(Z=B/\epsilon\ge1\) the upper bound holds on the circle and every complete grid.
For sufficiently large \(Z\) the matching lower bound holds on the circle and on every grid with \(3\nmid n\) and \(n\ge C_*Z\).
The estimates below allow \(C_*=800\).
This finding makes no adoption or Task decision.

At 2026-12-13T13:36 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed mathematics and assignment without proposer discussion, defense or a prior verdict.
I checked the entire [working candidate](../../claims/Yin_C_G0917_v177.md#statement), lines 1–202, 10,754 bytes, SHA-256 `53AC592C3FAFC1313907908CCDA4DF4B8950B94DA61FEB2F920547531176CDAB`.
The supplied integrated base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the proof and its mathematical inputs before consulting the earlier project findings listed below.

### Space, cost and divisors (lines 10–65)

The class consists of images of finite real lists under
\[
 V_u=\sum_{m\ge1}u_m\log|\Phi_m|,\qquad
 D(u)=\sum_{m\ge1}\varphi(m)|u_m|\le B.
\]
The cost is attached to the list, so equality of two sampled functions requires no uniqueness of representation.
On the probability circle all \(m\), including \(1\), are available.
Finitely many logarithmic singularities cause no problem in \(L^2\), since \(\int_0^1\log^2 x\,dx=2\).
On the grid each of the \(n\) points has mass \(1/n\), and every occupied \(m\) must satisfy \(m\nmid n\).
Indeed the zeros of \(\Phi_m\) have exact order \(m\), so order one is always excluded there.
For integral exponents disjoint primitive root sets give exactly the sum of numerator and denominator degrees after cancellation.
The grid criterion in v167 motivates this convention only.

Scaling the list and the ambient centers by \(1/\epsilon\) preserves admissibility and gives the unit-radius problem at budget \(Z\).
Probability normalization gives \(\|F\|_1\le\|F\|_2\), so every ambient \(L^2\) cover supplies an \(L^1\) cover of the same radius.
Neither metric requires centers in the class.

Möbius inversion of the factorization of \(z^m-1\) gives \(a_h=\sum_{m:\,h\mid m}\mu_{\rm ar}(m/h)u_m\) in the expansion using the binomial logs \(f_h\).
This holds almost everywhere on the circle.
At a grid point of order \(s\mid n\) the coefficient of \(\log(1-r)\) in the radial expansion of an occupied factor is
\[
 \sum_{h\mid m,\,s\mid h}\mu_{\rm ar}(m/h)=\mathbf 1_{s=m}=0.
\]
The sum is empty if \(s\nmid m\) and otherwise is the Möbius divisor sum at \(m/s\).
For \(s\mid h\), the ratio \((1-r^h)/(1-r)\) tends to \(h\), exactly explaining the finite replacement \(\log h\), even for \(h=1\).
The limit is taken in a finite sum.

The weights \(w_h=\varphi(h)^2/h\) are multiplicative, with \(w_1=1\) and \(w_{p^j}=p^{j-2}(p-1)^2\) for \(j\ge1\).
Summation from \(j=0\) to \(e\ge1\) gives \(\varphi(p^e)+1/p\).
Thus the divisor sum divided by \(\varphi(m)\) is at most \(A=\prod_p(1+1/(p(p-1)))<\infty\), also for \(m=1\).
The triangle inequality and reversal of the finite sums give \(\sum_h w_h|a_h|\le A D(u)\).
For \(v_h=(h/\varphi(h))^2\), the expansion of \(v_h^k\) over squarefree divisors \(a\) has coefficients \(\prod_{p\mid a}((1-1/p)^{-2k}-1)\ge0\).
Counting multiples by \(X/a\) gives the product in (3), convergent since its factors are \(1+O_k(p^{-2})\).
This verifies both parts of (3) and (4) without any maximum over the conductors.

### Norms and arbitrary conductor tails (lines 68–108)

Positive powers preserve Haar probability.
On the grid the \(h\)-th power map has fibers of size \(g=(h,n)\) and image of size \(b=n/g\).
The identity contributes precisely \(b^{-1}\log^2 h\), the whole answer when \(b=1\).
For the other terms, symmetry and \(4j/b\le2\sin(\pi j/b)\le2\) for \(1\le j\le b/2\) bound the normalized sum by a constant times \(\int_0^1(1+\log^2 x)\,dx\).
This proves (5).

For any allowed \(m\), the remaining chords are between \(4/n\) and \(2\) when present, and every replacement uses \(h\le m\).
Consequently
\[
 \frac{\|\log|\Phi_m|\|_{\infty,n}}{\varphi(m)}
 \le \frac{\tau(m)^2}{m}\log(2mn)
 \ll m^{-3/4}\log(2mn).
\]
Here \(m/\varphi(m)\le2^{\omega(m)}\le\tau(m)\), where \(\omega\) counts distinct primes.
For \(\tau(m)\ll m^{1/8}\), use \(e+1\le2^e\le p^{e/8}\) at \(p\ge256\) and the finite suprema of \((e+1)p^{-e/8}\) for the other primes.
The ratio is \(O(\log(2n))\) uniformly for \(m\nmid n\).
For \(n<\sqrt Z\) each coordinate therefore lies in a box of radius \(O(Z\log(2n))\).
Nearest integer rounding has \(L^\infty\), hence probability \(L^2\), error at most \(1/2\).
Its log count is \(O(n\log(2Z))=O(Z^{2/3})\) since \(\log(2Z)\ll Z^{1/6}\).

For \(n\ge\sqrt Z\) and \(m>Kn^{10}\), \(K\ge1\), the ratio is at most \(C_{\rm tail} m^{-1/2}\) since \(\log(2mn)\le2\log(2m)\ll m^{1/4}\).
Summing with weights \(\varphi(m)|u_m|\) gives total sup error
\[
 C_{\rm tail} ZK^{-1/2}n^{-5}\le C_{\rm tail} K^{-1/2}n^{-3}\le1/4
\]
for \(K\ge\max(1,16C_{\rm tail}^2)\).
This includes the boundary \(n=\sqrt Z\), even \(n=Z=1\), and retains the cutoff itself.
The argument imposes no uniform bound on the number or size of the original conductors.
The circle calculation retains all of them.

For \(M_h=\max(1,\|f_h\|_2)\), squaring (5) and using \((g/n)^2\le g/n\) gives \(M_h^4\ll1+(g/n)\log^4(2n)\) on the retained grid range, with \(K\) now fixed.
The sum of \(g\) up to \(X\) is at most \(\sum_{d\mid n}d\lfloor X/d\rfloor\le X\tau(n)\), and \(\tau(n)\log^4(2n)/n\) is bounded.
On the circle \(M_h\) is constant.
Thus (3) with \(k=4\) and Cauchy–Schwarz give \(\sum_{h\le X}(v_h M_h)^2\ll X\) in each relevant index set.
For \(\lambda_h=w_h/M_h=h/(v_hM_h)\), the count up to cost \(t>0\) is at most \(t\) from \(h\le t\), plus \(O(2^{-j}t)\) on each \(2^jt<h\le2^{j+1}t\), \(j\ge0\), since \(v_hM_h\ge2^j\) there for counted indices.
This proves (6) even for \(t<1\).

### A single finite cover for each space (lines 110–140)

Write \(H(t)=\#\{h:\lambda_h\le t\}\le Lt\) with \(L\) absolute.
The change \(b_h=a_hM_h,\ g_h=f_h/M_h\) preserves the sum, gives \(\sum_h\lambda_h|b_h|\le AZ\), and ensures \(\|g_h\|_2\le1\).
With \(\delta=\eta Z^{-1/3}\), the two rounding probabilities are \(1-x,x\) for the floor and ceiling, where \(x\) is the fractional part of \(b_h/\delta\).
A lattice point stays fixed.
Weak sign preservation gives \(\mathbb E|\delta s_h|=|b_h|\), and the error has mean zero and variance \(\delta^2 x(1-x)\le\min(\delta^2,\delta|b_h|)\), using the interval adjacent to zero when \(|b_h|<\delta\).
Independence cancels every mixed inner product in expectation, even for coincident grid vectors.
Splitting at \(T=Z^{2/3}\) gives expected squared error at most \(L\delta^2 T+A\delta Z/T=L\eta^2+A\eta\).
Choose \(\eta>0\) so this is below \(1/32\).
The probability of error above \(1/2\) is then less than \(1/8\).
Also \(\mathbb E\sum_h\lambda_h|s_h|\le AZ/\delta\), so the probability of exceeding \(B_*=2AZ/\delta\) is at most \(1/2\).
For each input some list satisfies both bounds and its center \(\delta\sum_h s_h g_h\) has total error at most \(3/4\) including the grid tail.

For \(y>0\), integrating the nonnegative indicators of \(\lambda_h\le t\) gives \(\sum_h e^{-y\lambda_h}=\int_0^\infty H(t)y e^{-yt}\,dt\le L/y\).
On any initial segment the signed integer choices have exponential sum \(\prod_h\frac{1+e^{-y\lambda_h}}{1-e^{-y\lambda_h}}\).
The logarithm is bounded by
\[
 2\sum_{r\ge1,\ r\ {\rm odd}}\frac1r\sum_h e^{-ry\lambda_h}
 \le \frac{2L}{y}\sum_{r\ge1}r^{-2}.
\]
Each list of cost at most \(B_*\) contributes at least \(e^{-yB_*}\).
The same count bound holds on the increasing union of initial segments by zero extension, so support positions need no extra charge.
Taking \(y=B_*^{-1/2}\) gives log count \(O(\sqrt{B_*})=O(Z^{2/3})\).
These centers cover every admissible input, proving (1).

### Even signs and the band (lines 142–175)

In the squared geometric sum there are \(N-|r|\) pairs of difference \(r\) for \(|r|<N\).
Averaging the shifts by \(j/N\) leaves only frequency zero, whose coefficient is one.
Nonnegativity then gives the two asserted supremum bounds.
Reflection makes the normalized discrete transform real.
The two translates of the spectrum by \(\pm bN\) are disjoint for all the stated \(b\).
For \(h=bN+r\), the factor \(1/2\) from modulation cancels the factor two converting a positive complex Fourier coefficient to a cosine coefficient.
This gives line 158 including \(r=0\).

Residue zero has just weight one.
For residue \(1\le a<N\) the representatives \(a,a-N\) have weights \(1-a/N,a/N\), with squared sum in \([1/2,1]\), including \(a=N/2\).
Character orthogonality gives total squared transform \(N^{-1}\sum_j|\xi_j-\xi'_j|^2\) over residues.
This proves (7) for differences and for a single list by taking the second vector zero.

There are \(q=N/2+1\) independent signs, with both fixed points of reflection counted once.
If at most \(N/32\) of these coordinates differ from a fixed center, the sum of products with that center is at least \(q-N/16\ge7q/8\).
These products are independent uniform signs.
The exponential moment bound \((\cosh u)^q\le e^{qu^2/2}\) at \(u=7/8\) bounds this one-sided probability by \(e^{qu^2/2-7qu/8}=e^{-49q/128}\le e^{-49N/256}\).
Greedy deletion therefore selects at least \(\rho e^{49N/256}\) centers from a subset of relative size \(\rho>0\), exponential for fixed \(\rho\).
Reflection cannot decrease their distances.
This proves the assertion also for the full set, without assuming independence of the reflected entries.

### Cyclotomic realization and separation (lines 177–202)

For \(b=4\), \(f_h-f_{3h}\) is the negative log modulus of
\[
 \frac{1-z^{3h}}{1-z^h}=1+z^h+z^{2h}
       =\prod_{d\mid3h,\ d\nmid h}\Phi_d(z).
\]
Each listed divisor has \(3\)-adic valuation exactly one more than that of \(h\), even if \(3\mid h\).
All factors are thus allowed for \(3\nmid n\).
At \(z^h=1\) the replacement difference is \(-\log3\), as required by the polynomial.
The sum of the totients for this divisor set is precisely \(2h\).
Collecting equal orders gives \((u_\xi)_d=-\sum_{h:\,d\mid3h,\,d\nmid h}c_h(\xi)\).
By (7), \(\sum_h c_h^2\le1\), so Cauchy–Schwarz on the \(2N-1\) possible indices in \((3N,5N)\) gives
\[
 D(u_\xi)\le2\sum_h h|c_h|\le10\sqrt2\,N^{3/2},
 \qquad V_{u_\xi}=U_\xi.
\]

On the circle the radial log has complex coefficients \(-r^{|k|}/(2|k|)\) for \(k\ne0\) and constant zero by the power series inside the disk.
For \(1/2\le r<1\), the bounds \(f_1+\tfrac12\log r\) and \(\log2\) give integrable domination by the chord identity.
After dilation, the cosine coefficient of \(f_h\) at \(kh\) is \(-1/k\) for \(k\ge1\).
For \(3N<h<5N\), both \(2h\) and \(3h\) exceed the upper band edge.
Only the first harmonic of each \(f_h\) pairs with the test.
With \(\Delta\) denoting a pair difference, orthogonality and (7) give
\[
 \int\Delta U\,\Delta G\,dt=-\tfrac12\sum_h|\Delta c_h|^2,\qquad
 \sum_h|\Delta c_h|^2\ge\frac{4(N/32)}{2N}=\frac1{16}.
\]
Since \(\|\Delta G\|_\infty\le2\), the circle distance is at least \(1/64\).
Scaling by \(256\) makes it at least four.
For example \(N=2\lfloor (Z/(2560\sqrt2))^{2/3}/2\rfloor\) is even, at least four for large \(Z\), and comparable to \(Z^{2/3}\), with every scaled cost at most \(Z\).

### Error on a complete grid

The applicable part of v175 is its per-factor affine estimate, before adding any \(F_a\) terms.
For an allowed order \(m\), let \(b=\bar\alpha\) run over the conjugates of the primitive \(m\)-th roots \(\alpha\).
Each \(b^n\ne1\).
The circle log of \(\Phi_m\) is the sum of \(k_b(t)=\log|1-be(t)|\) with no constant adjustment.
The absolute resultant with \(z^n-1\) is a positive integer, so
\[
 \prod_b|1-b^n|\ge1,\qquad
 \sum_b\log^-|1-b^n|\le\varphi(m)\log2,
 \quad \log^- x=\max(0,-\log x).
\]
The second inequality follows by bounding each positive part by \(\log2\).
This uses integrality separately for each polynomial.

I checked G0147 v52 (1) at rotation one directly.
Write \(s=1/n\), \(b=e(-\theta)\), \(d=\|t-\theta\|_{\mathbb R/\mathbb Z}\), \(\Lambda=\log^-|1-b^n|\), and let \(I_n\) interpolate the samples affinely and periodically.
At most four cells meet \(d\le s\).
On each such cell \(d\le2s\), so after subtracting \(\log s\) the positive part of the kernel is at most \(\log(4\pi)<3\).
Its negative part integrates to at most \(2\int_0^{s/4}\log(s/(4x))\,dx=s/2\) by the lower chord bound.
At a node \(y\), \(|1-b^n|\le n|1-be(y)|\), giving centered negative part at most \(\Lambda\).
Thus the error on each near cell is at most \(s(9+\Lambda)\).
On a cell of minimum distance in \([js,(j+1)s)\), \(j\ge1\), the absolute second derivative is at most \(\pi^2/(4j^2s^2)\) by the sine formula.
Affine error is bounded by \(s^2/8\) times this supremum, with at most four cells per layer.
Summing gives \(\|k_b-I_n k_b\|_1\le200s(1+\Lambda)\), including wrapped cells.
Only the kernel estimate is used, so roots of unity off the chosen grid are harmless.

For a difference \(F=V_u\) of scaled members, \(D(u)\le2Z\).
Linearity and absolute weighting give
\[
 \|F-I_n F\|_1\le200(1+\log2)D(u)/n,\qquad
 \|I_n F\|_1\le\|F\|_{1,n}.
\]
The second inequality follows by convexity on each grid interval, giving each node total weight \(1/n\).
Hence \(\|F\|_{1,n}\ge4-400(1+\log2)Z/n\ge3\) for \(3\nmid n\) and \(n\ge800Z\).
No frequency orthogonality on the sampled grid, degree window from v175 or lower bound for a real-powered resultant is needed.
A closed unit ball has diameter at most two regardless of its center.
The exponential family therefore gives (2) in the claimed spaces, and rescaling restores the original \(B,\epsilon\).

### Sources, prior findings and limits

I checked [Bell, p. 3, Lemma 1](../../literature/pdf/Bel17--author-2017.pdf#page=3) and [p. 6, Theorem 7](../../literature/pdf/Bel17--author-2017.pdf#page=6), including the primitive factorization and monic division proving integrality.
The product with negative powers is first used inside the disk before taking boundary limits.
[Hoeffding, p. 13, (1.1)–(1.4)](../../literature/pdf/Hoe63.pdf#page=2) and [p. 16, Theorem 2, (2.6)](../../literature/pdf/Hoe63.pdf#page=5) match the sign estimate with \(q\) widths two and mean deviation \(7/8\).
I checked the statement and the local sign proof, without re-auditing the general theorem.

For attribution at lines 148–158, the classical Fejér identity is the unnumbered display before (10) in [Smyth, arXiv:math/0701397v2, §4.1, p. 325](../../literature/pdf/Smy08.pdf#page=4).
I checked that twice that display with \(K=N-1,\ x=2\pi t\) gives exactly \(K_N\), since the phase-centered sum is real.
The candidate defines the square directly and omits this source locator.
The identification is supplied here for the separate assessment.
The finite expansion above verifies the weights independently of any convergence theorem.

The comparison with v176 concerns its retained conductors \(m\le n^4\), where \(\sum_{h\mid m}h/\varphi(m)\le\prod_{p\mid m}(1-1/p)^{-2}\) by geometric summation.
The maximum of this product enters the estimate for \(\sum h|a_h|\) and then the split bounding \(\sum|a_h|\).
I checked the G0147 v134 (3) comparison in v176 with [Kedlaya, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at statement scope.
At modulus one with \(A=3\), partial summation gives \(\sum_{p\le x}1/p=\log\log x+O(1)\) since the integrated error converges.
The largest product on \(r\) primes uses the first \(r\), all \(O((1+r)^2)\) by the same prime count.
Its logarithm is bounded by twice that reciprocal sum plus \(O(1)\).
This accounts for the squared logarithm in the older estimate.
Neither this prime estimate nor the older budget \(D(u)\le Cn\) enters (1) or (2).

After the independent checks I compared [R1763](Yin_R_G1763_v1.md#finding) for reduced cost, [R1773](Yin_R_G1773_v1.md#finding) for signed transfer and [R1774](Yin_R_G1774_v1.md#finding) for radial cancellation and divisor bounds.
I also compared [R1257](Yin_R_G1257_v1.md#finding) for the divisor estimate, [R1662](Yin_R_G1662_v1.md#finding) for the Fourier and sign normalizations and [R1304](Yin_R_G1304_v1.md#finding) and [R1751](Yin_R_G1751_v1.md#finding) for the kernel errors.
The proof texts before their assessment histories, with LF endings and one final newline, match the hashes in R1763, R1773, R1774, R1662 and R1304 for their respective candidates.
The earlier findings agree at the interfaces used here.
I found no circular reliance or unresolved source identification affecting these bounds.

This is a mathematical review of the fixed prose proof.
It provides no proof-assistant verification, lower bound on other grids, packing for integral quotients, approximation of a specified target or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v177 statement](../../claims/Yin_C_G0917_v177.md#statement) | Entire class, cost, measures, ambient closed balls, all parameters and uniformity of (1) and (2). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0917_v177.md#weights) | Scaling, radial convention, both divisor and moment bounds in (3) and weighted cost (4). |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0917_v177.md#norms) | Circle and grid (5), small grids, unrestricted conductor tails, fourth moment and counting in (6). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0917_v177.md#rounding) | Independent rounding, simultaneous error and cost, signed lists, infinite index set and full cover. |
| [Finding](#finding) | [Band](../../claims/Yin_C_G0917_v177.md#band) | All stated modulation parameters, Fourier normalization, (7), even signs and fixed positive density subsets. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0917_v177.md#packing) | Exact orders, signed cost, harmonic isolation, separation, scaling, transfer, grid range and cardinality. |
| [Finding](#finding) | [G0917 v175 definitions](../../claims/Yin_C_G0917_v175.md#statement) | Finite real lists, degree cost, admissibility and probability measures only. |
| [Finding](#finding) | [G0917 v175 transfer](../../claims/Yin_C_G0917_v175.md#transfer) | Per-factor error and its signed sum on any allowed complete grid, with the required direction of comparison. |
| [Finding](#finding) | [G0917 v176 radial limit](../../claims/Yin_C_G0917_v176.md#large) | Cancellation and pointwise bound per conductor before imposing any budget or cutoff. |
| [Finding](#finding) | [G0147 v7 sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary divisor estimate at arbitrary fixed positive exponent, used at one eighth. |
| [Finding](#finding) | [G0910 v13 notation](../../claims/Yin_C_G0910_v13.md#notation) | Primitive logarithms, Möbius expansion and probability length. |
| [Finding](#finding) | [G0910 v13 identities](../../claims/Yin_C_G0910_v13.md#identities) | Radial domination, binomial Fourier coefficients, dilation and totient bound. |
| [Finding](#finding) | [G0910 v13 signs](../../claims/Yin_C_G0910_v13.md#signs) | Independent sign moment bound and its one-sided exponent. |
| [Finding](#finding) | [G0147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Affine part of (1) with rotation one and unit bases nonvanishing at grid points. |
| [Finding](#finding) | [G0917 v152 grid](../../claims/Yin_C_G0917_v152.md#grid) | Single-grid negative-part calculation cited by v175, specialized to zero measure. |
| [Finding](#finding) | [G0917 v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Comparison only with the reduced integral degree and the complete grid. |
| [Finding](#finding) | [G0917 v176 coordinates](../../claims/Yin_C_G0917_v176.md#coordinates) | Binomial coefficients and the role of the older maximum divisor product for comparison. |
| [Finding](#finding) | [G0147 v134 divisibility](../../claims/Yin_C_G0147_v134.md#divisibility) | Product estimate (3) in the comparison only. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive orders, degrees, factorization and integral coefficients. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign inequality attribution and normalization. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-u001) | Attribution and normalization of the finite Fejér identity only. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one prime count at statement scope for the older comparison alone. |
