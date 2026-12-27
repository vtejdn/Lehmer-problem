---
author: Yin
---

# Independent review of the finite inverse Gram bounds in C933 v177

## Finding

At 2026-12-27T11:23 UTC I found no mathematical gap in the two pointwise bounds, the resultant estimate or the applications in the [fixed candidate](../../claims/Yin_C_G0933_v177.md#statement).
The upper bound applies at every integer length \(L>d\).
The lower bound in (2) holds for \(L\ge51200d\), and (9) allows every span at those lengths for \(J(F)>0\).
The restriction on \(d+n\) in (1) ensures this length and absorbs the displacement penalty in (9).
The last implication still requires the construction of integral nonmultiples with the proposed norm bound.
This finding covers only the intermediate claim.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 13,778-byte working file `mathematics/claims/Yin_C_G0933_v177.md` with SHA-256 `B180E9CC5BB76D37B036B631613498B5326FA97F97B11DA900FB4F8483EA3BAF`.
I received the fixed input, the original question, the review scope and the main agent's startup facts.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior findings at their actual interfaces.
I used no development dialogue or author defense.

### Evaluation and the upper bound

Independence of the shifts follows by cancelling \(P\) in a polynomial identity.
For a complex coefficient column \(x\) of \(U\), its squared norm after multiplication by \(P\) is \(x^*Gx\).
Evaluation is \(v_l(z)^{\mathsf T}x\), whose squared dual norm is \(v_l(z)^{\mathsf T}G^{-1}\overline{v_l(z)}\).
Real symmetry of \(G^{-1}\) gives (4).
The constant term of \(|F|^2 z^{j-i}\) on the circle is \(\sum_v c_{v+i}\overline{c_{v+j}}\), giving the stated real cost with the factor \(1/L\).

For (3) the interior majorant follows factor by factor from \(|1-\bar\alpha x|^2-|x-\alpha|^2=(1-|x|^2)(1-|\alpha|^2)\) for interior roots and the Poisson formula for the outer factors.
Removing a power of \(X\) contributes a nonpositive logarithm in the disk and zero on the circle.
This covers \(s=0\) at interior arguments, including the origin.
For \(s>0\), \(r=e^{-s/2}\) gives \(|Y^\#(rz)|=r^q|Y(z/r)|\) on the circle, also for complex coefficients and \(q>\deg Y\).
The two Poisson averages together send \(z^k\) to \(r^{2k}w^k\) for \(k\ge0\), with the conjugate identity for negative modes.
Every boundary zero contributes a finite multiple of a translated \(\log|1-e^{i\theta}|\) locally up to a bounded term.
This is square integrable, and both kernels are bounded for the fixed interior arguments, justifying composition and integration.
When \(Y(w)=0\), the majorization holds in the extended sense.

On the boundary each exterior root contributes its modulus times \(|1-\bar w_i z|\), giving the constant \(e^\mu\) in the product.
The circle logarithm series evaluated against \(K_a\) therefore gives \(\mu+\log|D_u(z)|\) for \(a=e^{-1/L}z\), even when \(P(z)=0\).
The entropy of \(K_a\) is \(-\log(1-|a|^2)\) by the same factor integral.
Concavity applied to \(|PU|^2/K_a\) under \(K_a\,d\nu\) adds half this entropy to \(\log\|PU\|_2\) in the upper bound for the mean of \(\log|PU|\).
Subtracting the mean of \(\log|P|\), applying (3) and squaring gives the multiplier
\[
 \frac{\exp(\deg U/L)}{L(1-e^{-2/L})}\le 2e
\]
in front of \(e^{-2\mu}|D_u(z)|^{-2}\) in (4) after division by \(L\).
Indeed \(\deg U\le l-1<L\) and \(L(1-e^{-2/L})\ge 2L/(L+2)\).
This works for \(l=1\) and uses no restriction on \(F\).

### The lower bound and both orthogonal summands

Reality and reciprocity pair each exterior occurrence with \(1/\bar\beta_i\), with equal multiplicities.
After reflection these pairs are identical interior points, and the total depth is \(2\mu\).
Conjugation matches the groups, so the constrained minimum in v176 supplies a real \(D_b\) with all \(b_i\) strictly inside.
The comparison with \(r=e^{-s_i}\) and \(v=\bar w_i z\) gives \(|P|^2\le e^{2\mu+\sigma}|D_b|^2\), in the direction needed to lower bound (4).

The reversed Taylor list of \(p/D_b\) is orthogonal to \(X^iD_b\) because its pairing extracts coefficient \(L-1-i\) of \(p\), ranging from \(d\) to \(L-1\).
Here reversal is linear and the coefficients of \(D_b\) are real.
Since \(D_b(0)=1\), the first \(d\) Taylor coefficients recover \(p\).
This gives dimension \(d=L-l\), proving equality with the entire complement.

The numerator of each \(e_i\) over \(D_b\) has degree at most \(d-1\).
The squared boundary modulus of \(e_i\) is \(K_{b_i}\), which integrates to one.
For \(k>i\), cancelling the common factors leaves evaluation at \(b_i\) against the normalized geometric kernel, and the remaining factor \(z-b_i\) makes that evaluation zero.
This proves orthonormality for repeated points too and gives squared evaluation norm \(\sum_i K_{b_i}(z)\).
On the boundary the numerator of \(\Theta\) is \(z^d\overline{D_b(z)}\), so \(h\) has the conjugate reversal of \(p\) padded to length \(d\) over \(D_b\).
All series can be differentiated on the circle because the poles lie strictly outside.
The angular derivative of \(\Theta\) contributes \(\sum_i K_{b_i}\), and conjugating \(zg\) contributes the negative of the moment with weights \(j+1\).
Thus
\[
  \sum_{j\ge0}(j+1)|g_j|^2+\sum_{j\ge0}j|h_j|^2
       =\int \sum_i K_{b_i}|g|^2\,d\nu\le M\|g\|_2^2.
\]

Dividing \(p-D_bT_Lg\) by \(X^L\) gives a polynomial of degree at most \(d-1\), so the shifted tail admits the same evaluation bound.
With \(x=M/L\), the moment bounds its squared norm by \(x\|g\|_2^2\) and leaves at least \((1-x)\|g\|_2^2\) in the truncation.
The minimum estimate gives \(x\le4(1/51200+1/512)<1/64\) throughout (5).
Consequently the squared norm of evaluation on the truncations divided by \(L\) is at most \(x(1+\sqrt x)^2/(1-x)\le9/448\).
The reversal evaluates to \(z^{L-1}(T_Lg)(\bar z)\), preserving the bound.
The squared norms on the two orthogonal summands add to \(L\), leaving at least \(L/2\) on \(D_b\mathbb C[X]_{<l}\).
Dividing by \(|D_b(z)|^2\) and applying (6) in (4) gives exactly the lower half of (2).

### Product, entropy and length

A shift by a power of \(X\) preserves the boundary modulus and multiplies the absolute product by one since \(\prod_i|\beta_i|=1\).
The resulting polynomial has degree \(n\), including \(n=0\).
A zero product makes (1) immediate.
For positive product, exterior evaluation uses \(F^\#(1/\bar\beta_i)=\bar\beta_i^{-n}\overline{F(\beta_i)}\).
Its boundary modulus equals \(|F|\) for complex coefficients.
The exterior factors in (8) therefore cost \(n\mu/d\), and (3) costs \(n\sigma/(2d)\) over all occurrences.

The mean of \(\log|D_b|\) against \(\phi_b\) is the double sum of the factor logarithms divided by \(d\), hence \(-A(b)\).
Concavity applied to \(|F/D_b|^2/\phi_b\) contributes \(2A(b)-E(b)\) after separating \(F\).
Combining this with the lower bound in (2) and twice (8) gives the penalty \((d+n)\sigma/d\) and constant \(-\log 2\) in (9).
All densities used here are strictly positive and continuous for each fixed displaced list.
Zeros of \(F\) on the circle have integrable logarithms by the same calculation as in (3).

I checked the estimate of v176 for the constrained groups used here.
At the minimum the tied partial derivatives agree, and the one-sided test gives \(\sum_j H_{ij}\le d+t\) with equality for \(s_i>0\).
Choosing a nearest \(b_i\) gives \(K_{b_j}(z)\le4H_{ij}\).
Under the extra contraction in v176 the entropy loss is at most the average single-kernel loss by convexity of relative entropy under convolution.
The v172 fiber estimate \(A'\ge E'\) applies to the whole contracted list with repetitions.
Indeed the positive argument derivative gives \(d\) distinct boundary preimages of each circle value, and the squared Vandermonde determinant on these preimages is at most \(d^d\).
The within-group terms in twice the energy then leave weights \(2m_i-1\), equal to one and three.
For \(s_i\le1/d\), the terms \(s_iH_{ij}\) from other groups are controlled by \(L_{ij}\) of v176 (7), with at most two bounded within-group terms per row.
For \(s_i>1/d\), the comparison \(H_{ij}\le25H'_{ij}\) and \(Z\le(d+t)\sigma_I\) in the proof of v176 (12) allow absorption of \(25d\sigma_I\) since \(t\ge100d\).
These estimates supply the positive linear term in v176 (3) uniformly.
The sums of depths on singletons and paired indices are bounded by \(\sigma\) and \(2\mu+\sigma\) respectively, with absent groups omitted.
This covers \(f=0,\mu=0\) and \(f=1\), including the possible zero displacement in the latter case.

For \(t=L/512\), the two parts of \(c_0\) give \(t\ge100d\) and \(h=d+n\le ct/2\).
In v176 (4) the residual \(cx/2-3\log(1+x)\) with \(x=t\sigma/d\) is bounded below uniformly.
Replacing \(t/d\) and \(2\mu+d/t\) by the scales in (1) costs at most a factor \(512^{1+2f}\le512^3\).
Thus the implied constant in (1) is absolute.

### Integral consequences

After shifting an integral nonmultiple, multiplication by the shifted polynomial on the power basis modulo monic \(P\) has an integer matrix.
Over \(\mathbb C\) the distinct roots diagonalize this multiplication by evaluation.
Irreducibility and \(P(0)=1\) ensure that every diagonal entry is nonzero, so the absolute determinant is \(J(F)\ge1\).
For \(F_0-PV\) the fixed nonzero remainder guarantees this condition even when \(M_0=0\).

For every splitting in v171, convolution by \(P\) takes \(g-V\) to \(F_0-PV\) by the two expansions of each simple pole.
Reciprocity identifies the \(l\) row equations in the length \(L\) window \([t-d,t+l-1]\) with that convolution on \([t,t+l-1]\).
The least squared norm for those equations is the inverse Gram form of the right side.
Nonzero right sides occur only for \(1-l\le t\le M_0+d-1\), and their windows lie in \([1-L,M_0+L-2]\).
Using the same splitting and correction on those windows counts each squared entry at most \(L\) times, proving \(\mathcal Q_L(F)\le E_{L,M_0}(g,V)\).
This uses the first inequality of v171 (6), which holds for every middle length.
The entries \(g_{-d},\ldots,g_{-1}\) determine the splitting by a Vandermonde matrix, giving coercivity for the continuous rounded objective.
Nearest integers minimize each middle term for that splitting, including ties.

The span satisfies \(n\le M_0+d-1\), so \(M_0+2d\le c_0L\) suffices for (1) and \(1+n/d\le2+M_0/d\).
The bound holds before minimizing, which gives (10) with all cross terms.
For \(L\ge dB^3\) and \(M_0\le dB\), the ratio \((M_0+2d)/L\le(B+2)/B^3\) tends to zero and the exponential is bounded below by \(e^{-2(1+2/B)}\).
The other factors give at least \(B^{3(1-f)}(B/2)^{3f}\ge B^3/8\) for \(B\ge1\).

For the last test the upper estimate gives \(\mu\mathcal Q_L(F)\le2e\,e^{-2\mu}\mu\int|F/D_u|^2\,d\nu=O(1)\) on the proposed subsequence.
The line theorem of v167 requires divergence for every such choice at \(L\ge d\log^3(3d)B^{2+\eta}\) with fixed \(\eta>0\).
It uses the same Gram matrix, total measure and Laurent nondivisibility and permits arbitrary span.
This proves the conditional contradiction.

### Evidence and limits

I checked the proved decisions of the cited claim versions.
The mathematical prefixes of v167, v171, v172 and v176 through one terminal newline matched the working hashes in R2292, R2296, R2297 and R2301 at 31,952, 29,464, 11,554 and 10,584 bytes respectively.
I relied on [R2292](Yin_R_G2292_v1.md#finding) for the established line theorem at its stated scope.
I checked the other applications directly and compared the relevant findings for the tail inequality, fibers and minimum.
I did not repeat the transitive proof audit of the line theorem.

Den09 U001 records the total natural logarithm and the root formula for the arXiv v1 edition, Section 1, pages 1–2.
JT26 U001 makes the monic product convention explicit for arXiv v1, Section 2.
I checked the recorded source evidence and the local applications without reopening the original papers.
The model space references in v128 identify the rational representation and the conjugation formula.
I recognize the displayed basis as the finite Takenaka–Malmquist system.
The inspected passages leave the precise attribution of this basis to be verified against a source covering repeated points.
The direct checks of orthonormality and dimension above establish the step independently.
This review makes no claim of bibliographic completeness or determination of the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v177 context](../../claims/Yin_C_G0933_v177.md#origin) | I checked the earlier length factor and the purpose of the proposed test. |
| [Finding](#finding) | [C933 v177 statement](../../claims/Yin_C_G0933_v177.md#statement) | I checked both comparisons, all quantifiers, repeated roots, the span and the absolute constant. |
| [Finding](#finding) | [C933 v177 evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked (3) for complex polynomials, zero constant terms, boundary zeros and both ranges of the displacement. |
| [Finding](#finding) | [C933 v177 upper bound](../../claims/Yin_C_G0933_v177.md#upper) | I checked the complex dual norm in (4), the entropy sign and the bound for every allowed length. |
| [Finding](#finding) | [C933 v177 complement](../../claims/Yin_C_G0933_v177.md#complement) | I checked (5) and (6), the reversal indices, reality and the dimension in both directions. |
| [Finding](#finding) | [C933 v177 first moment](../../claims/Yin_C_G0933_v177.md#trace) | I checked the orthonormal basis, conjugation and both inequalities in (7). |
| [Finding](#finding) | [C933 v177 truncation](../../claims/Yin_C_G0933_v177.md#truncate) | I checked tail membership, the length constants and the subtraction of the squared evaluation norms. |
| [Finding](#finding) | [C933 v177 product](../../claims/Yin_C_G0933_v177.md#product) | I checked the Laurent shift, reflection, Jensen inequality, (8) and (9) and the uniform deduction of (1). |
| [Finding](#finding) | [C933 v177 applications](../../claims/Yin_C_G0933_v177.md#tails) | I checked (10), rounding, the shrinking sequence and the conditional test at unrestricted span. |
| [Finding](#finding) | [C933 v169 comparison](../../claims/Yin_C_G0933_v169.md#statement) | I checked the logarithm in the earlier length factor as context only. |
| [Finding](#finding) | [C933 v168 cost](../../claims/Yin_C_G0933_v168.md#statement) | I matched the shift count and the real autocorrelation normalization. |
| [Finding](#finding) | [C933 v168 integral formula](../../claims/Yin_C_G0933_v168.md#predictors) | I checked the integral representation by coefficient extraction. |
| [Finding](#finding) | [C345 v956 majorant](../../claims/Yin_C_G0345_v956.md#radial) | I checked the interior upper bound in (5) and removal of powers of the variable. |
| [Finding](#finding) | [C917 v5 circle logarithm](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the square integrable factor expansion up to unit modulus. |
| [Finding](#finding) | [C933 v128 model](../../claims/Yin_C_G0933_v128.md#model) | I checked the first-linear convention and the rational coefficient norm. |
| [Finding](#finding) | [C933 v128 rational representation](../../claims/Yin_C_G0933_v128.md#kernels) | I checked the numerator degree and repeated factors in (10). |
| [Finding](#finding) | [C933 v128 reversal](../../claims/Yin_C_G0933_v128.md#reversal) | I checked (11) and the conjugate reversal of the padded numerator. |
| [Finding](#finding) | [C933 v172 boundary estimate](../../claims/Yin_C_G0933_v172.md#statement) | I checked the upper entropy inequality in (1) for the contracted open disk list. |
| [Finding](#finding) | [C933 v172 fibers](../../claims/Yin_C_G0933_v172.md#fibers) | I checked the factor mean, angular derivative, change of variables and determinant bound. |
| [Finding](#finding) | [C933 v176 displacement theorem](../../claims/Yin_C_G0933_v176.md#statement) | I checked the groups, total depth, constrained minimum and hypotheses of (2) through (4). |
| [Finding](#finding) | [C933 v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the tied derivatives, the endpoint sign and the bound on the kernel sum. |
| [Finding](#finding) | [C933 v176 entropy](../../claims/Yin_C_G0933_v176.md#entropy) | I checked the single kernel entropy and the mixture estimate after contraction. |
| [Finding](#finding) | [C933 v176 displacement cost](../../claims/Yin_C_G0933_v176.md#charge) | I checked the two ranges of displacements and absorption of the large terms. |
| [Finding](#finding) | [C933 v176 depths](../../claims/Yin_C_G0933_v176.md#depth) | I checked the two group weights, endpoint fractions and the penalty in (4). |
| [Finding](#finding) | [C933 v171 tails](../../claims/Yin_C_G0933_v171.md#statement) | I checked the splitting, middle corrections, minimum and required direction of (6). |
| [Finding](#finding) | [C933 v171 convolution](../../claims/Yin_C_G0933_v171.md#solutions) | I checked the signs of both pole expansions and the nonzero remainder in (14). |
| [Finding](#finding) | [C933 v171 window fits](../../claims/Yin_C_G0933_v171.md#windows) | I checked the window endpoints, multiplicity bound, nearest integers and attainment. |
| [Finding](#finding) | [C933 v167 line theorem](../../claims/Yin_C_G0933_v167.md#statement) | I checked the hypotheses, length threshold and uniform divergence in (2) against the proposed test. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithm, probability measure and monic root formula with circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product convention with multiplicities and the monic specialization. |
| [Finding](#finding) | [CRW08 U001](../literature/CRW08/Yin_U001.md#retained-original-check) | I checked the stated scope of the published formula (1.2) cited in v128. |
| [Finding](#finding) | [GR13b conjugation](../literature/GR13b/readme.md#conjugation) | I checked the scope of (2.8) on page 5 of the author copy as recorded for v128. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | I checked the independent coverage of the v167 line theorem used in the conditional contradiction. |
| [Finding](#finding) | [R2296](Yin_R_G2296_v1.md#finding) | I compared the prior check of the window inequality and minimization in v171. |
| [Finding](#finding) | [R2297](Yin_R_G2297_v1.md#finding) | I compared the independent coverage of the v172 fiber estimate. |
| [Finding](#finding) | [R2301](Yin_R_G2301_v1.md#finding) | I checked the independent coverage of the constrained minimum and absorption in v176. |
