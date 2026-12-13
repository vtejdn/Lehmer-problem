---
author: Yin
---

# Independent whole-proof review of the progression cover in C0917 v159

## Finding

**I recommend acceptance of [v159 (1)](../../claims/Yin_C_G0917_v159.md#statement), including the simultaneous divisor bound and the stated uniformity in the step.**
I found no mathematical gap, unresolved premise or necessary source correction.
For fixed \(0<\eta,\delta,\epsilon<1\), every fixed \(0<\kappa\le\delta/2\) works.
For each admissible \(M,S,h\) with \(M/h\) sufficiently large, one choice of \(I\) and one cover work for all the eligible real lists.
The constant \(c>0\) and the threshold for \(M/h\) depend only on \(\eta,\delta,\epsilon,\kappa\), while \(I\) and the centers can depend on the data.

I reached this finding at 2026-12-13T11:55 UTC as the independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and checking instructions without proposer discussion, defense or a prior verdict.
I inspected all 148 lines of the working candidate, 7,293 bytes, SHA-256 `64C1489BDA793FFF1D87AA8D3296BF44A0A5451025D78A6B45C7166256EDDC17`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed text separately.
I formed my findings on the proof and the required dependency passages before consulting the earlier reviews identified below.

### Selection and all scales, lines 10–70

For \(D=2^j\), counting the common multiples of \(d,e\) through \(M\) gives \(\lfloor M/[d,e]\rfloor\), where \([d,e]\) is their least common multiple.
After division by \(M\), bound this by \((d,e)/(de)\), replace the gcd by the sum of all common divisors and use \(de\ge D^2\).
Counting both multiples of each \(a\) through \(2D\) gives
\[
 M^{-1}\sum_{n=1}^M r_j(n)^2
 \le 4\sum_{a\le 2D}a^{-1}
 \le 4(1+(j+1)\log 2)\le 8(1+j).
\]
Thus at most \(8MA^{-2}\sum_{m\ge1}m^{-3}\le12MA^{-2}\) indices fail any of the bounds.
Taking \(A^2\ge24/\delta\) leaves at least \(\delta M/2\) members of \(S\) before partitioning into the \(h\) residue classes.
The largest class has at least \(\delta M/(2h)\ge k\) members, so choosing any \(k=\lfloor\kappa M/h\rfloor\) there is independent of \(x\).
No distribution estimate within a prescribed class is needed.
For the least nonnegative representative \(n_0\), \(t_n=(n-n_0)/h\) is a nonnegative integer.
Eventually \(k\ge1\) and \(t_n\le M/h<(k+1)/\kappa\le2k/\kappa\).
The same bounds give \(\sum_{d\mid n}d^{-1}\le A\sum_{j\ge0}(1+j)^2 2^{-j}=12A\) throughout \(I\).

### Prefix measures and the divisor transform, lines 16–24 and 75–104

Under \(z=\mathrm e(\xi)\), [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure) uses the stated negative Fourier sign.
The density \(\sum_{a=1}^l(a/l)x_a\mathrm e(a\xi)\) against probability arclength gives feasibility, and the cutoff \(l=a\) gives \(|x_a|\le W_M(x)\).
Since \(c\sqrt k>0\), each required measure can be chosen with variation at most \(B=2c\sqrt k\) without attainment or compatibility across cutoffs.
Put \(J=\lfloor(3/4)\log_2 k\rfloor\).
The omitted bands together cost at most
\[
 BA\sum_{j>J}(1+j)^2 2^{-j}
 \ll cA k^{-1/4}(1+\log k)^2=o(1)
\]
in each coordinate and hence in \(d_I\), uniformly even when \(M\) grows arbitrarily fast relative to \(k\).

For \(j\le J\), \(D\le k^{3/4}\le M\) and \(1\le n/d\le l=\lfloor M/D\rfloor\) for each divisor in the band.
At that frequency the weight cancels exactly,
\[
 \frac{l}{n}\mu_{\rm M}(d)\widehat\nu_l(n/d)
 =\frac{l}{n}\mu_{\rm M}(d)\frac{n/d}{l}x_{n/d}
 =\frac{\mu_{\rm M}(d)}{d}x_{n/d}.
\]
The bound \(l/n\le1/(\eta D)\) and the selected \(r_j\) give (3) for all real \(u,v\).
The phase at \(u=n_0\xi,\ v=h\xi\) is exactly \(\mathrm e(-(n/d)\xi)\).
The two free real variables enlarge the range for interpolation without requiring coprimality or independent phases along this curve.

### Exact grids and real vectors, lines 89–118

For an integer length \(L\ge1\) the [v143 kernel](../../claims/Yin_C_G0917_v143.md#grid) is \(D_L(t)=\sum_m\chi(m/L)\mathrm e(mt)\).
For this fixed smooth cutoff the [v113 second differences](../../claims/Yin_C_G0917_v113.md#weights) have absolute sum at most \({\rm Var}(\chi')/L\), by integrating adjacent differences of \(\chi'\) over a cell of length \(1/L\) and summing the translates.
Multiplication by \((1-\mathrm e(t))^2\), the bound \(|1-\mathrm e(t)|\ge4\|t\|\) and the absolute coefficient sum \(O(L)\) give \(|D_L(t)|\ll L/(1+L^2\|t\|^2)\).
For \(t_b=b/(5L)\), each distance interval of length \(1/(5L)\) contains at most four grid points about \(t\), giving an absolute bound \(H\) on \(\sum_b |D_L(t_b-t)|/(5L)\).
For every integer \(|a|\le L\), averaging \(D_L(t_b-t)\mathrm e(-at_b)\) retains precisely \(m=a\) since \(5L\mid m-a\) and \(|m-a|\le3L\).
Its value is \(\mathrm e(-at)\), including zero and both endpoints.

In coordinates \((u/Q,v/Q)\) the negative exponent uses the integers \(Q/d,t_n Q/d\), since \(Q=(2D)!\).
They are bounded by \(Q,TQ\) respectively, with \(T=\lceil2k/\kappa\rceil\).
The product grid therefore has \(25TQ^2\) points and coefficient absolute sum at most \(H^2\).
In the original variables its points are \((b/5,b'/(5T))\).
For integration take the Borel representative \(0\le\xi<1\) of each circle point.
The individual grid weights are continuous in real \(u,v\) and measurable under this choice, even though each weight need not descend to the circle in \(\xi\).
The reconstructed vector does descend since \(d\mid n\).

The integrated complex weights \(w_p\) satisfy \(\sum_p|w_p|\le BH^2\).
The target band is real, and \(\Re(w_p F_p)=(\Re w_p)\Re F_p-(\Im w_p)\Im F_p\) for each grid value \(F_p\).
The sum of absolute real coefficients is at most \(\sqrt2 BH^2\).
Use both signs of both parts scaled by \(\sqrt2 H^2\) and place unused convex mass at zero after factoring out \(B\).
This gives
\[
 D'_j\le1+100TQ^2\le C_\kappa kQ^2,\qquad
 R_j=C_R(1+j)^2 2^{-j},\qquad C_R=\sqrt2 H^2 A/\eta .
\]
The maximum coordinate bound suffices because the real Hilbert norm is \(\|\cdot\|_2/\sqrt k\).

### Sample sizes, cardinality and radius, lines 123–148

For \(s\) independent draws from the convex weights, with mean vector \(m\) and empirical average \(\bar Z\), centering kills all cross terms.
Thus \(\mathbb E\|B\bar Z-Bm\|^2=B^2(\mathbb E\|Z_1\|^2-\|m\|^2)/s\le B^2R_j^2/s\).
Some realization therefore has error at most \(BR_j/\sqrt s\).
With \(A_1\ge(8C_R/\epsilon)^2\) and \(s_j\) as in v159, the error is at most \(2C_R/(\sqrt{A_1}(1+j)^2)\le\epsilon_j\), also when \(s_j=1\).
Only multiplicities matter, giving at most \(\binom{D'_j+s_j-1}{s_j}\le[\exp(1)(1+D'_j/s_j)]^{s_j}\) centers by \(s!\ge(s/\exp(1))^s\).

For \(0<c<1\), using the unrounded lower bound on \(s_j\) cancels \(k\) in the ratio and gives
\[
 1+\log(1+D'_j/s_j)
 \le 1+\log(1+C_\kappa/A_1)+2\log(1/c)+2\log Q+2j\log 2 .
\]
Since \(\log Q\le2D\log(2D)\), multiplying by the unrounded sample sizes and summing costs at most \(C c^2\log(2/c)k\), with \(C\) depending only on the four fixed parameters.
Indeed both \(\sum_j(1+j)^8 4^{-j}\) and \(\sum_j(1+j)^9 2^{-j}\) converge.
The extra unit per ceiling costs at most
\[
 O_{\eta,\delta,\epsilon,\kappa}\big((J+1)\log(2/c)+(J+1)2^J\big)=o(k)
\]
for fixed \(c\).
First choose \(c\) so the leading coefficient is below \(\epsilon/2\), then take \(k\) large enough for the remaining log count and tail error.
Adding one center per retained band multiplies the cardinality bounds and adds the errors by the triangle inequality.
Since \(\sum_{m\ge1}m^{-2}<2\), the retained radii sum to less than \(\epsilon/2\).
This proves the claimed ambient cover without counting any union over progressions.

### Dependency, source and decision limits

The [first row of v143](../../claims/Yin_C_G0917_v143.md#costs) has the stated logarithmic loss for unweighted moments.
The only proof inputs from v143 are its grid and sampling arguments.
Neither row's growth hypothesis is imported.
Using only \(l=M\) would give \(M/n\) in the band formula and lose the displayed \(1/D\) gain in this estimate.
The result leaves open that alternative cover and gives no conclusion for an arbitrary prescribed sparse set.

I compared the checked passages with [R1689](Yin_R_G1689_v1.md#finding), [R1702](Yin_R_G1702_v1.md#finding) and [R1736](Yin_R_G1736_v1.md#finding).
The pre-assessment bodies of v105 and v143 match their reviewed digests.
The v113 body differs from R1702's input, so I verified the needed kernel estimate directly in the current text.
The closing qualification there does not enter this proof.
For source completeness I used R1736's inspection of Tro21, corrected March 2023, §9.7, Proposition 9.15 and proof, pp. 76–77, for attribution of Maurey's empirical method.
I did not reopen that original.
The sharper variance and unordered count are proved locally and checked above.
I found no missing source input or circular reliance.
This mathematical finding makes no adoption decision and covers neither later applications nor completion of the [unrestricted Lehmer Task](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v159 statement](../../claims/Yin_C_G0917_v159.md#statement) | All definitions and quantifiers, (1), uniformity in the step, choice independent of the list, divisor bound and ambient metric. |
| [Finding](#finding) | [v159 selection](../../claims/Yin_C_G0917_v159.md#selection) | Simultaneous second moments, density, residue, floor, progression length and both bounds in (2). |
| [Finding](#finding) | [v159 bands](../../claims/Yin_C_G0917_v159.md#bands) | Uniform tail, exact cutoff cancellation, phases, (3), product grid, integration and real convex hull with its size and norm. |
| [Finding](#finding) | [v159 count](../../claims/Yin_C_G0917_v159.md#count) | Sampling, multiset count, factorial and ceiling losses, parameter order, final radius and cardinality, single-cutoff limitation. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Definition (1), free coefficients, separate finite complex measures and last-frequency bound only. |
| [Finding](#finding) | [v143 statement](../../claims/Yin_C_G0917_v143.md#statement) | Comparison with the first cover and distinction between its hypotheses and the new selection. |
| [Finding](#finding) | [v143 costs](../../claims/Yin_C_G0917_v143.md#costs) | Transform, Fourier weights, normalized metric and scope of the two rows for comparison. |
| [Finding](#finding) | [v143 grid](../../claims/Yin_C_G0917_v143.md#grid) | Exact kernel identity, uniform coefficient sum, real convex representation, empirical estimate and count (2) as used in both variables and each band. |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Pointwise second-difference bound for the fixed smooth cutoff at both grid lengths only. |
