---
author: Yin
---

# Independent review of the periodic transfer and integer carries in C0917 v152

## Finding

**I recommend acceptance of (1)–(5) and the conditional implication in the final section.**
I found no mathematical gap in the [fixed candidate](../../claims/Yin_C_G0917_v152.md#statement).
The required uniform upper bound for the carry count remains open.
There is one source locator to add at line 41, identified below.
This finding makes no adoption or Task decision.

At 2026-12-13T11:54 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and checking instructions without proposer discussion or defense.
I examined all 153 lines of `mathematics/claims/Yin_C_G0917_v152.md`, 7,530 bytes, SHA-256 `29051DA2860E29C8D1F718E93C85CD6CCD4E08346C27D70B7042DB3FC288305B`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate separately from that base.
I formed my findings from the proof, the mathematical premises and their applications before consulting the earlier project review findings.

### Both bounds for arbitrary real matrices (lines 12–58)

Put \(K=|\mathcal K_n(T)|\).
Every center belongs to the bounded set \(TQ_n-Q_n\), and zero occurs even with single-valued nearest-point selection.
Coordinate rounding covers every image point by its chosen closed unit cube, including simultaneous ties in several coordinates.
With the coordinates outside \(J\) set to zero, projection onto \(I\) therefore covers \(T_{I,J}Q_{|J|}\) by at most \(K\) unit cubes in dimension \(|I|=|J|\).
Projection may identify centers, which only decreases this number.
The volume is the absolute minor, zero for a deficient square block, and the empty minor is one.
This argument needs no measurability of a tie rule.

For \(L=\begin{pmatrix}I_n\\ T\end{pmatrix}\), expanding \(\det(L^\top L)\) over the choices of \(n\) rows gives squares of maximal minors.
Expanding each along the selected identity rows leaves, up to sign, \(T_{I,J}\) with \(I\) the selected lower rows and \(J\) the complement of the selected upper rows.
Each pair occurs once.
Thus
\[
 e^{2n\eta_n}=\prod_i\max(1,s_i^2)
 \le\prod_i(1+s_i^2)=\sum_{|I|=|J|}|\det T_{I,J}|^2
 \le {2n\choose n}K^2\le4^nK^2 .
\]
Taking logs and dividing by \(2n\) costs \(\log 2\).
The same count applies to any selected cover above.

If \(Tx=k+u\) with \(x,u\in Q_n\), then \(k+v=Tx+(v-u)\) for every \(v\in Q_n\), with \(v-u\in2Q_n\).
The full cubes have disjoint interiors, hence volume \(K\) in union.
For \(D=[T\ \ 2I_n]\), \(DD^\top=TT^\top+4I_n\) is positive definite even for singular \(T\).
The map \((DD^\top)^{-1/2}D\) is contractive by orthonormality of its rows.
The vectors \(x\) and \((v-u)/2\) each have squared norm at most \(n/4\), so the transformed union lies in the \(n\)-dimensional ball of squared radius \(n/2\).
Its indicator is bounded by \(e^{n/2-\|x\|^2}\), whose integral is \((\pi e)^{n/2}\).
Undoing the transformation multiplies volume by \(\prod_i\sqrt{4+s_i^2}\).
Since \(4+s^2\le5\max(1,s^2)\), this gives precisely the upper constant \(C_0=\tfrac12\log(5\pi e)\).
Both arguments include \(n=1\) and \(T=0\).

### The arithmetic and the lifts (lines 7–10 and 60–107)

For every positive integer \(a\), symmetry in the full root list gives integral coefficients and leading coefficient \((-1)^d(\prod_\beta\beta)^a\) of modulus one.
In particular \(F_1=z^dP(1/z)\), equal to \(P\) in the stated reciprocal case.
Each factor \(1-\beta^a z\) contributes \(a\log^+|\beta|\) on probability arclength.
Thus \(m(F_a)=a\mu\) with all \(d\) occurrences retained even when powers coincide.
For \(P=1\) the empty product gives \(F_a=1\) and \(m(F_a)=0\).

The cyclic basis identifies multiplication by \(F_1\) with the integer matrix \(A_m\).
The character vectors \(m^{-1/2}(\zeta^{-j})_{0\le j<m}\) are orthonormal by geometric summation and have shift eigenvalue \(\zeta\).
For each base the product over this grid is \(1-\beta^{am}\).
Since the monic resultant uses \(\prod_\beta(\beta^{am}-1)\), the sign is \((-1)^d\).
The lattice index is the covolume ratio, giving \(|\mathcal G_m|=R_m\) when \(R_m>0\).
The condition \(R_{pn}>0\) excludes every root of order dividing \(pn\), so both matrices are invertible, including when \(p\mid n\).
Their common unitary basis gives singular values \(|F_p(\zeta)/F_1(\zeta)|\) and absolute determinant \(R_{pn}/R_n\).
This verifies both normalizations in (2).
For \(P=1\) the transfer is the identity with \(\eta_n=0\), whereas the closed cubes give every carry in \(\{-1,0,1\}^n\) and \(\kappa_n=\log3\).

Multiplying \(T_{p,n}x=k+y\) by \(A_n\) gives the displayed defect equation, and invertibility gives its converse.
The lifts being counted are the distinct vectors \(A_nk\) in the zero class.
An arbitrary integral value of \(B_{p,n}x-A_ny\) would still need membership in \(A_n\mathbb Z^n\).
In [C261](../../claims/Yin_C_G0261_v1.md#periodic-quotient-trajectory-surjection) reduction of a solution modulo the lattice gives \(x_n=x_0\), so the digits \(Ax_j-x_{j+1}\) telescope with weights \(A^{n-1-j}\) to a representative of the prescribed class.
That surjectivity with input-dependent digits is a comparison only.

The signed average can indeed hide both signs at fixed quotient order.
For example take \(P=(z^4-z^2+1)^q\), \(q\ge1\) integral, \(p=2\), \(n=5\).
Fifth powers permute the primitive twelfth roots and tenth powers give each primitive sixth root twice, so \(R_5=R_{10}=1\).
Here \(F_2=(1-z+z^2)^{2q}\).
At \(z=e^{2\pi i/5}\), writing \(w=z+z^{-1}=(\sqrt5-1)/2\), the modulus ratio is \(((w-1)^2/|w^2-3|)^q<1\).
All the sampled logarithms scale by \(q\), and their sum vanishes, so both the positive and the negative parts have equal, linearly growing totals.
This tests (2) in its allowed torsion range only.

### Uniform sampling and constants (lines 109–143)

For torsion-free inputs [C147 v52 (2)](../../claims/Yin_C_G0147_v52.md#convex) applies after harmless sign changes.
At \(m=1\) the distribution is uniform on **all** \(n\)-th roots.
The maximum \(\Psi(x,y)=\max(0,y-x)\) of two affine functions is convex with both Lipschitz weights one, giving \(U=(1+p)\mu\) and \(D=2d\).
The sampled mean is \(\eta_n\), and the Haar mean is \(H_p(P)-\mu\) by subtracting \(\log|F_1|\) from the log maximum almost everywhere.
Each log is integrable, so even common circle zeros away from the grid cause no ambiguity in the integral.

I checked the following explicit error budget from [the two kernel estimates](../../claims/Yin_C_G0147_v52.md#interpolation).
It also verifies the extension beyond the torsion-free hypothesis.
Write \(h=1/n\), \(b=r e^{-2\pi i\theta}\), \(s=1-r\), \(\delta=\|t-\theta\|_{\mathbb R/\mathbb Z}\), and \(\lambda=\log^-|1-b^n|\) with \(b^n\ne1\) and \(\log^- u=\max(0,-\log u)\).
For \(0<r\le1\) the sine formula gives
\[
 (s+\delta)/2\le |1-b e^{2\pi it}|\le 2\pi(s+\delta).
\]
For \(r<1/2\) use \(s\ge\delta\) in the lower bound.
For \(r\ge1/2\) use \(\sin(\pi\delta)\ge2\delta\).
The kernel \(k_b(t)=\log|1-b e^{2\pi it}|\) vanishes for \(b=0\).

In either partition at most four closed cells meet \(\delta\le h\).
On each such cell \(\delta\le2h\).
After subtracting \(\log(s+h)\) the positive part is at most \(\log(4\pi)\), and the negative part is at most \(\log2+\log^+(h/\delta)\).
The last term integrates to at most \(2h\) on the circle, so the absolute integral on the cell is below \(6h\).
At sampled endpoints or centers the absolute centered value is at most \(3+\lambda\), since for \(s<h\) the geometric sum gives \(|1-b e^{2\pi it}|\ge h|1-b^n|\) there, and for \(s\ge h\) the ratio to \(s+h\) is at least \(1/2\).
Thus each near cell costs at most \(h(9+\lambda)\) for either error.

For remaining cells of minimum distance in \([jh,(j+1)h)\), \(j\ge1\), there are at most four per \(j\), counting both sides of \(\theta\).
The log kernel has second derivative bounded by \(16\pi^2/(jh)^2\) in modulus by differentiation.
Linear interpolation has error at most \(h^2/8\) times this bound, and the centered mean has factor \(h^2/24\) by Taylor expansion.
Thus each total error separately is at most
\[
 h\left(36+4\lambda+8\pi^2\sum_{j\ge1}j^{-2}\right)
 \le 200h(1+\lambda).
\]
The near-cell estimate covers the wrapped grid with \(n=1\) as well.

For \(a=1,p\) use \(b=\beta^a\) inside the closed disk and \(b=1/\overline{\beta^a}\) outside.
Reflection contributes exactly \(a\mu\) to the constant.
The product of the sampled absolute values then gives
\[
 \sum_\beta\log|1-b_\beta^n|=\log R_{an}-na\mu,\qquad
 \sum_\beta\lambda_\beta\le d\log2+na\mu
\]
because each positive part is at most \(\log2\) and \(R_{an}\ge1\).
For integral inputs nonvanishing gives both integer lower bounds.
For the real reciprocal extension they are explicit assumptions, and the same reflection and product identities apply.
The group index interpretation is confined to the integral case.

Affine interpolation of both logs on the same intervals bounds the Haar test from above by the sampled test plus the errors, since the integrated endpoint weights are \(1/n\).
Replacing both samples by the means on the same centered cell and applying convexity bounds the sampled test from above by the Haar test plus the other errors.
Thus a permissible absolute bound in (3) is
\[
 E=200\big((p+1)\mu+2(1+\log2)d/n\big).
\]
There is no separation assumption on unsampled zeros, no primitive-orbit divisor and no limit in the period.

For \(\mu>0\) the two measures differ, so the nonzero difference has integrable logarithm even though it vanishes at zero.
The triangle inequality gives \(m(F_p-F_1)\le H_p(P)+\log2\).
By the **lower** carry inequality \(\eta_n\le\kappa_n+\log2\), so
\[
 m(F_p-F_1)\le \mu+\kappa_n+2\log2+E .
\]
This accounts for a second \(\log2\) within the absolute error of (4).
Since \(C_0>\log2\), both carry inequalities give
\[
 \left|\frac{\kappa_n}{p}-\frac{H_p(P)}p\right|
 \le\frac{C_0+\mu+E}{p}
 \le\frac{C_0+\mu}{p}+200\left((1+1/p)\mu+\frac{2(1+\log2)}{c}\right)
 \quad(n\ge cd/p).
\]
This proves (5) with the stated dependence, including when \(cd/p<1\).

### What the upper bounds imply (lines 145–153)

Here \(K=|\mathcal K_n(T_{p,n})|\).
Every conjugate of a nontorsion unit is nontorsion, so all periods are admissible.
For \(\mu\to0^+\) and \(n\ge cd/p\), (1), (3) and (5) make boundedness of \(\log K/(pn)\), \(\eta_n/p\) and \(H_p(P)/p\) equivalent along the same subsequence.
The lower carry bound even suffices for the implication from a single-valued count.
Each such bound forces bounded \(m(F_p-F_1)/p\).
The triangle estimate supplies only this direction.
No step here bounds the positive part from the signed determinant average.

In [v111 (1)–(2)](../../claims/Yin_C_G0917_v111.md#statement) take \(k=1,\ j=p\to\infty\), without corrections.
The depth budget is exactly \((p+1)\mu\le M_0<(\log2)/8\).
The first divergence is for the total measure divided by \(p\).
No trace norm, lower bound on \(p\mu\), concentration or absence of collisions is required.
I checked the following points in that proof, where \(n\) in the coefficient identities denotes a harmonic index independent of the sampling period.

* In [the product data](../../claims/Yin_C_G0917_v111.md#data) take \(\mathcal Q=\mathcal L=\{p\}\), \(h=1,\ b=R=p,\ A_0=1,\ A=B=1\).
  The numerator and denominator are \(F_p,F_1\).
  Each negative exterior occurrence has its positive \(p\)-th power in the list, with weights \(\pm1/p\) and unweighted depth sum \((p+1)\mu\).
  The signed depth \((p-1)\mu>0\) leaves a pole inside the disk in the generating series of \(nr_n\).
* For Euler exponents \(f_i\) of \(F_1\), the difference of traces \(t_{pn}-t_n\) retains precisely the divisors of \(pn\) absent from \(n\).
  Division by \(pn\) gives \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\).
  Thus the integer list is \(a_i=f_{pi}\), and the actual quotient exponents are \(pa-D_pa\).
  The pole and bounded reflected coefficients for each fixed input force infinitely many occupied indices.
  At the \(T\)-th such index \(N\) there are at most \(2T\) occupied quotient exponents through \(N\).
* Under a bounded difference cost divided by \(p\), [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) charges an extra \(O((1+M_0)(1+2T)^2/p)\) after division.
  [v26 (2)–(3)](../../claims/Yin_C_G0917_v26.md#reflection) then interpolates the reflected list normalized by \(-2/p\) through \(2N\) at a cost bounded independently of \(T\), eventually for each fixed \(T\).
  For \(p>2\) all omitted harmonics through \(2N\) come from indices \(i<N\).
  Their quadratic norm is at most \((\sum_{l\ge1}l^{-2})^{1/2}\sum_{i<N}|a_i|/p\) by summing columns.
  Even reflection costs a factor at most \(\sqrt2\) in variation.
* The earlier mass is bounded at each fixed rank by [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff).
  After removing earlier columns, the coefficients below \(N\) vanish, the weight at \(N\) is one and the pole-clearing multiplier has constant one.
  The omitted shallow terms cost at most \(2M_0p^{-9/10}\) and the scaled retained derivatives cost at most \(10M_0/(p\log p)\) before multiplication.
  This bounds \(|a_N|\) by a constant times one plus the earlier mass and the reflected interpolation cost, starting at zero earlier mass.
  Hence the missing terms cost \(o(1)\) for each fixed rank.
  [v110 (2)](../../claims/Yin_C_G0917_v110.md#single) applies with one common variation bound, \(H=2N\) and \(\log p\ge2A\) eventually, so its retained range reaches \(N\).
  Choosing \(T\) above its uniform mass bound contradicts integrality.

Consequently even a bounded subsequence of the tested normalized carry counts would contradict the first divergence.
The constants \(c>0\), \(M_0\) and the count bound must be fixed on that subsequence.
In particular the fixed window \(u\le p\mu\le2u\), \(0<u<M_0/3\), mentioned in [v111](../../claims/Yin_C_G0917_v111.md#prime) would give \(p\to\infty\) and \((p+1)\mu\le3u\).
Neither this window nor an estimate at fixed input proves the required count bound.

If the [unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract) fails, [C911](../../claims/Yin_C_G0911_v1.md#digits) applies after discarding zero roots.
When \(0<m(F)<\log2\), the absolute content of \(F\) and the moduli of the leading and constant coefficients of each remaining primitive irreducible factor are one, since they are positive integers bounded by \(M(F)<2\).
A positive-measure factor supplies a nontorsion unit.
If \(L=\mathbb Q(\alpha^a)\) is a proper subfield of \(K_0=\mathbb Q(\alpha)\), take \(\gamma=N_{K_0/L}(\alpha)\).
Above each embedding of \(L\) all \([K_0:L]\) extensions give equal moduli of \(\alpha\), so the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) gives \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]>0\).
It preserves the unit property and strictly lowers degree.
At termination all powers preserve degree and [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity once the measure is below \(\log\theta\), \(\theta^3-\theta-1=0,\ \theta>1\).
Thus it suffices to obtain the proposed subsequence for every shrinking sequence of those minima.
The descent supplies only the minima.
The argument gives no estimate of the required uniformity from quotient order or convergence of determinant densities at a fixed input.

### Evidence, source completeness and limits

Line 41 names Cauchy–Binet without a precise source locator.
For the Claim record I recommend adding [Knill, Kni14, arXiv:1306.0062v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062v3#page=16) at this use.
I used the source checks in [R1620](Yin_R_G1620_v1.md#finding) and [R1643](Yin_R_G1643_v1.md#finding).
The two matrices in the polynomial identity are both \(T\), real, and the parameter is one, including the empty minor.
Equivalently the full-size formula applies to \(L^\top,L\) as above.
The locator is an attribution issue only.

I used [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) for total natural logarithms and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered root formula, allowing boundary zeros and removing any initial monomial.
The [normalized-height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) does not enter.
For the endpoint of the descent I used [Smy08, §5.1 (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) with the primary statement in Smy71, p. 169.
I accept these sources at their recorded statement and application scopes without a new audit of the original proofs.

The proof through line 115 of C147 v52 matches the digest in [R1304](Yin_R_G1304_v1.md#finding).
Its first two bindings cover the grid inputs, with the selected-grid extension checked here.
I compared [R1126](Yin_R_G1126_v1.md#finding) on the unit reduction and the self-reviews [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and [R530](Yin_R_G0530_v1.md#current-group-quotient-finding) on the descent and alphabet respectively.

I checked the current v111 through line 283, SHA-256 `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`, at the specialization above.
[The independent finding R1693](Yin_R_G1693_v1.md#finding) concerns an earlier byte image.
The current line 53 includes its qualification on earlier mass, and the argument at fixed rank gives that bound.
I relied on the previously reviewed underlying estimates at the scopes of [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding) and [R1692](Yin_R_G1692_v1.md#finding).
The v24 and v26 proof digests match R1543 and R1545, and v110 through line 211 matches the selected proof digest in R1693.
The v95 links at lines 84 and 340 now identify the endpoint estimate and regularized division, and the v110 clarification about separate measures lies outside the single-measure use.
I found no circular dependence or unresolved necessary mathematical input.
This review covers the entire v152 argument and its actual interfaces, without a new recursive audit of all earlier results, proof-assistant verification or a completion finding on Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v152 statement](../../claims/Yin_C_G0917_v152.md#statement) | Entire claim, definitions, both constants in (1), ties and the conclusions (2)–(5) and conditional test below. |
| [Finding](#finding) | [v152 volume](../../claims/Yin_C_G0917_v152.md#volume) | All projected minors, selected covers, full cube volume, contraction, Gaussian integral and singular cases. |
| [Finding](#finding) | [v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Full power lists, resultant sign, quotient, diagonalization, (2), exact lifts and signed cancellation. |
| [Finding](#finding) | [v152 grid](../../claims/Yin_C_G0917_v152.md#grid) | Both directions of (3), off-grid torsion, real extension, (4) and (5) with uniform constants and moving periods. |
| [Finding](#finding) | [v152 gap test](../../claims/Yin_C_G0917_v152.md#gap) | Subsequence quantifiers, fixed budgets, contradiction, sufficient restricted class and open upper estimate. |
| [Finding](#finding) | [C261 comparison](../../claims/Yin_C_G0261_v1.md#periodic-quotient-trajectory-surjection) | Input-dependent alphabet and surjection (10) only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, integrability and total measure with multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary zeros. |
| [Finding](#finding) | [C147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Both errors in (1) on an unrotated complete grid under nonvanishing there. |
| [Finding](#finding) | [C147 v52 convex test](../../claims/Yin_C_G0147_v52.md#convex) | The two Jensen comparisons in (2) with unit weights and conductor parameter one. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | First divergence of (2) under (1) with growing prime exponent and no corrections. |
| [Finding](#finding) | [v111 data](../../claims/Yin_C_G0917_v111.md#data) | Singleton prime set, full normalization, two measures and depth budget. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integer list, harmonic deletion, signs, exterior power pairing and pole. |
| [Finding](#finding) | [v111 omitted terms](../../claims/Yin_C_G0917_v111.md#missing) | First estimate of (8) through twice the rank endpoint and real even interpolation. |
| [Finding](#finding) | [v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Occupied count, variation bound, earlier masses and common-measure contradiction for the actual pair. |
| [Finding](#finding) | [v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime specialization and sufficient upper test. |
| [Finding](#finding) | [v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer estimate (1) for the actual nonzero difference. |
| [Finding](#finding) | [v26](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflection and (3) at scale one over the occupied index. |
| [Finding](#finding) | [v95](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(4) for coefficient extraction with empty additional list. |
| [Finding](#finding) | [v110 hypotheses](../../claims/Yin_C_G0917_v110.md#statement) | Conjugate occurrences, unweighted depth, prime budget and endpoint of (2). |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Fixed common cost and uniform trimmed prefix used in v111. |
| [Finding](#finding) | [C911 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Only passage from shrinking positive measures to reciprocal degree-preserving unit minima. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, embedding multiplicities, strict degree decrease and positive measure. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the strict total measure threshold at the endpoint. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and normalization for the conditional implication only, without completion review. |
