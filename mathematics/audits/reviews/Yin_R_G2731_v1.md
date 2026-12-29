---
author: Yin
---

# Independent review of a linear right inverse built from shifts of short integer solutions

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T19:04 UTC I found the full statement and argument of [C986 v13](../../claims/Yin_C_G0986_v13.md#statement) valid at SHA-256 8D527570318FACE216D14AF37099C43498A94F871A85871092B846122C2A6386.
I worked for Yin as an isolated reviewing agent with no role in developing the proof.
I reported my initial findings from the supplied text before reading earlier assessments, reviews or source evidence.
I then checked the mathematical inputs and their applicability without consulting development discussions or author defenses.

Along each sequence satisfying (2) of C986 v7, the estimates hold eventually throughout \(d^2/(2\log d)\le W\le d^2\).
The list and linear forms may depend on \(P,N,W\), and in the arithmetic version on the prescribed primes.
They work simultaneously for all real targets in \(V\).

### The two boundary terms

The unit end coefficients make the first \(d\) entries free coordinates and give unique integral continuation for integral initial data.
Extension by one entry never decreases the Euclidean norm and has volume ratio \(e^{\rho_N}\) because it identifies the two lattices.
All its singular values are at least one, so its largest is at most that ratio.
Dropping the first entry then gives \(\|T\|=\|A\|\le e^{\rho_N}\).
The volume estimate gives \(g_N=O(d\log d)\) since \(\delta\ge1\) and \(N\mu/d=o(\log d)\).
Decreasing increments give \(0\le\rho_N\le g_N/(N-d)=o(1)\).

The adjoint of the restricted cyclic left shift from \(V\) to \(\mathbb R^N\) is \(\Pi S\) on the ambient space.
The discrepancy in the last entry thus contributes rank at most one to \(A-\Pi S|_V\).
After projection onto \(V^\perp\), the discrepancy in the first entry between \(S\) and \(T^{-1}\) gives a second map of rank at most one.
Each coefficient functional along an orthonormal image vector has norm at most \(\|A\|+1\le3\) eventually, including when the image has dimension less than two.

For the full lattice take \(a=1\) in (6) of v7.
The translated Gaussian bound there at width \(4b d^{1/4}\) has error at most \(\exp((-8\pi+1/16)\sqrt d)\), enough to bound the translated mass ratio by two and the entry union bound by \(4N(8N)^{-\pi}<1\).
Multiplying the resulting radius by \(\sqrt N\) and using \(b\le d^{1/2+o(1)}\) and \(N=d^{1+o(1)}\) permits a Euclidean upper bound \(R=d^{5/4+o(1)}\).
Thus \(\epsilon=2R/W\le d^{-3/4+o(1)}\) even at the lower endpoint.
Rounding \(Wv/2\) costs at most \(R\), leaving the entry norm at most \(W/2+R\le W\).
For \(v=b_\ell/3\) the first residual divided by \(\epsilon\) is again in the unit ball of \(V\).
The second rounding therefore leaves error at most \(3\epsilon^2\) for \(b_\ell\).
Summing over at most two directions gives \(\|B-S\|\le6\epsilon^2\).
Since \(d\epsilon^2=o(1)\), the bound \((1+6\epsilon^2)^d\le2\) and telescoping give both asserted power estimates on the whole ambient space.

### Sampling and inversion

For \(0\le j<n_p\) one has \(e_p^\top S^j=e_{p-j}^\top\) without cyclic wraparound.
Fix \(s\) in the telescoping expansion.
As \(j\) ranges over \(s<j<n_p\), the indices \(p-j+1+s\) are distinct within the block ending at \(p\) and lie between its first entry and \(p\).
Different blocks are disjoint, including a final block of length one, which contributes no such rows.
The corresponding rows thus select coordinates of \((B-S)B^s x\) by a contraction, giving operator error at most \(12\epsilon^2\) for this \(s\).
Summing over \(s\) and using the sum of squared row norms for the changes \(g_p-e_p\) gives \(12d\epsilon^2+2\sqrt N\epsilon=o(1)\).
This bounds both \(\|L\|\) and \(\|L^{-1}\|\) by two eventually on \(\mathbb R^N\).

In the iteration only \(A^s f\) needs to lie in \(V\), so the terms \(B^{j-1-s}r_\ell\) are legitimate even when \(r_\ell\) lies outside \(V\).
The component \((I-\Pi)e_p\) pairs to zero with \(A^j f\).
Moving the correction terms to the other side and taking adjoints in \(V\) gives exactly (2).
For fixed \(\ell,s\) the change of index \(j\mapsto j-1-s\) selects distinct rows of \(Lr_\ell\) within each block, so \(\|z_{\ell,s}\|_2\le2\).
After applying \(L^{-1}\) and pairing with \(y\), the coordinate terms have coefficients bounded by \(4\|y\|_2/W\).
For the two boundary words per direction the bounds are \(24\|y\|_2/W\) and \(24\epsilon\|y\|_2/W\), respectively.
These are linear forms indexed by list position and shift, with unused coefficients zero.
Coincident words need no merging, and \(q+2h\le q+4\).
Testing against all \(f\in V\) proves equality in \(V\) since every shifted word belongs to \(V\).

Restriction to the first \(d\) entries sends the \(d\) columns for each word to its Hankel matrix.
The image of the entry cube section in the initial coordinates consists of states whose entire length-\(N\) continuation has entry norm at most \(U\).
For \(W=U\) the bound \(\|y\|_2\le\sqrt N U\) gives the claimed \(O(\sqrt N)\) on this set.

### Arithmetic conditions

The length hypotheses imply \(N/d\to\infty\) and \(N=d^{1+o(1)}\), with the same bound on \(N\mu/d\) as in v10.
The prime set may contain up to \(\tfrac12 d^{1.05}\) primes of arbitrary sizes.
At \(W=U/(2\log d)\) removing zero words leaves at least one word since \(V\) has dimension \(d>0\).
For each retained word \(u\), the sum \(2u\) is nonzero, satisfies the inclusive bound \(U/\log d\) and belongs to \(\Lambda_0\) in both parity cases by linearity of the numerator.
The prescribed-sum assertion thus applies uniformly, giving summands in the entry cube with all exclusions and \(H\ge M e^{-o(d)}\), equivalently \((H/M)^{1/d}=1-o(1)\).
For each pair the joint span over \(\mathbb Z\) contains the shifts of one summand and of the sum, in each case for \(0\le j<d\).
The two resulting subgroups have coprime indices by (2) of v10, so the joint span equals \(\Lambda\).
Using half the old coefficient for each new word preserves the representation with bound \(24\|y\|_2\log d/U\) and at most \(2q+8\) words.
This controls real coefficients only and places no entry bound on the continuations after shifting.

### Evidence and limits

The selected decisions for C986 v1, v2, v7, v9 and v10 cover the uses below.
Their texts before assessment match the digests in R2719, R2720, R2725, R2727 and R2728, respectively.
I found no unresolved premise or source issue in the stated uses.
I relied on the earlier checks for the slope and Gaussian estimates underlying the covering bound and for the sampling and product estimates underlying the pair construction.
The recorded source passages permit interpolation at zero off a distinct grid, prime counting at modulus one and the one-variable root formula with circle zeros.
I did not reread the original publications, audit their proofs or repeat the complete reviews of the earlier Claims.
This review covers the intermediate Claim only and gives no conclusion on the existence of shrinking records or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real representations](../../claims/Yin_C_G0986_v13.md#statement) | All stated sequences, the full range of \(W\), list size, fixed linear forms for every target, absolute bound and induced Hankel norm. |
| [Finding](#finding) | [Boundary terms](../../claims/Yin_C_G0986_v13.md#boundary) | Adjoints, rank, two successive approximations and both power estimates. |
| [Finding](#finding) | [Coordinate blocks](../../claims/Yin_C_G0986_v13.md#blocks) | Every block length, both row selections, inversion, (2), coefficients and equality in the full solution space. |
| [Finding](#finding) | [Arithmetic conditions](../../claims/Yin_C_G0986_v13.md#pairs) | Nonzero doubles, parity, exclusions, determinant size, generation, list size and real coefficient bound. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Unit end coefficients, free initial entries and two-sided extension. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Volume upper bound, decreasing increments and one-step extension followed by restriction. |
| [Finding](#finding) | [Lattice setting](../../claims/Yin_C_G0986_v7.md#setting) | Metric, lattice, characteristic polynomial, parameters and (2)–(3). |
| [Finding](#finding) | [Translated masses](../../claims/Yin_C_G0986_v7.md#gaussian) | Equation (4) at index one and isotropic width for covering. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0986_v7.md#covering) | Equation (6) on the full lattice and conversion to Euclidean error. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0986_v9.md#statement) | Lengths in (1), numerator and determinant conventions used by v10. |
| [Finding](#finding) | [Prime set](../../claims/Yin_C_G0986_v10.md#statement) | Prime budget, length assumptions, cube and real maximum. |
| [Finding](#finding) | [Translated sampling](../../claims/Yin_C_G0986_v10.md#sampling) | Uniformity in the center and two forbidden values for the product test in v10. |
| [Finding](#finding) | [Prescribed sums](../../claims/Yin_C_G0986_v10.md#pairs) | Parity subgroup, nonzero sums through the endpoint, (2) and the first \(d\) shifts of each summand. |
| [Finding](#finding) | [Real product](../../claims/Yin_C_G0986_v10.md#product) | Uniform logarithmic loss for the translated product in the prescribed-sum proof. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Reviewed version and recurrence scope of v1. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Expansion, volume and decreasing increments in v2. |
| [Finding](#finding) | [R2725](Yin_R_G2725_v1.md#finding) | Growth, slope and Gaussian inputs to the covering argument in v7. |
| [Finding](#finding) | [R2727](Yin_R_G2727_v1.md#finding) | Reviewed version and sampling hypotheses of v9. |
| [Finding](#finding) | [R2728](Yin_R_G2728_v1.md#finding) | Uniform sampling, product estimate, prescribed sums and generation by shifts in v10. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), distinct nodes in the earlier sampling argument. |
| [Finding](#finding) | [Prime counting](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, at modulus one for the sampling input. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv:0905.0604v1, Section 1, total logarithmic mean for the rescaled univariate polynomial in v10. |
