---
author: Yin
---

# Independent review of the norm comparison for angular clusters

## Finding

At 2026-12-26T09:36 UTC I found no mathematical gap in the [statement and complete argument of C933 v128](../../claims/Yin_C_G0933_v128.md#statement), including the real form and the signal estimates.
The fixed working file had SHA-256 `18FF4F9D18EB02D9A585FA0F1B95C8E71184D11C42579C929441105187C3D609`.
The constants in (2) are uniform under (1), even for arbitrarily small positive depths and unbounded finite multiplicities.
This finding covers an intermediate result and makes no decision on the degree-independent Mahler measure gap or its negation.

I was the isolated Codex reviewer for Sheng Yin and had no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting the selected decisions, earlier findings and attribution records for their specific uses.
I used no development dialogue or author defense.
The references to the research contracts, strategy and v126 describe provenance or motivation.
No step requires a result from those references.

### Shift and upper estimate

In the block for \(\beta\), the operator \(S-\beta^{-1}I\) takes a polynomial to \(\beta^{-1}\) times its forward difference, after the common exponential is removed.
It lowers degree, whereas each factor belonging to another distinct root is triangular with nonzero diagonal on this block.
Isolation of each block proves independence on the half-line, including roots of different depths with the same angle.
The determinant therefore counts \(\beta^{-1}\) exactly \(m_\beta\) times, and synthesis onto the span is bijective.
For the empty family both spaces are zero.

The adjoint of deletion inserts zero.
With the first variable linear, \(S_i^*=\Pi_i S^*|_{K_i}\) and \(a_i^*w=w\Pi_i\mathbf e_0\), and the same compression formula holds on \(K\).
The defect \(I-S_i^*S_i=a_i^*a_i\) has rank one on a nonempty cluster.
Taking determinants gives the exceptional squared singular value \(e^{-2\sigma_i}\), hence both the evaluation norm and the inverse norm in (3), also in dimension one.

In the complex Schur construction, putting a unit eigenvector first gives a zero lower left block.
The characteristic polynomial factors into the first linear factor and that of the compression, so induction on the orthogonal complement preserves the diagonal multiplicities.
The diagonal error is at most \((\pi C+b)/L\), using the short lift of each arc about its midpoint even across zero.
Subtracting the squared diagonal norm from the trace \(n_i-1+e^{-2\sigma_i}\) bounds the squared Hilbert–Schmidt norm of the strict upper part by
\[
 e^{-2\sigma_i}-1+2\sigma_i
 =\int_0^{2\sigma_i}(1-e^{-x})\,dx\le 2\sigma_i^2 .
\]
The operator norm of this part is therefore at most \(\sqrt2\,b/L\), giving \(D=\pi C+(1+\sqrt2)b\) in (4) independently of the dimension.
The ambient modulation has inverse phase as adjoint, and \(S\mathcal M_i=\mathcal M_i e(c_i)S_i\) gives (5) with the stated sign.

For (6) the cutoff is at least one on the required block and has two continuous derivatives at both ends of its support.
The sum of absolute second differences is \(O(M^{-1})\), so the trivial bound near integral frequencies and division by \(|1-e(x)|^2\) elsewhere give (7) with an absolute constant.
The centers inherit the arc gaps.
Ordering each half-circle separately, including an antipode only once, gives \(M\|c_i-c_j\|_{\mathbb T}\ge k\rho\) for the \(k\)-th center on that side.
Thus \(1+2\sum_{k\ge1}(1+k\rho)^{-2}\) bounds the absolute row sums after division by \(A_0 M\).
Hermitian symmetry gives the same column bound, so \(2|x_i x_j|\le |x_i|^2+|x_j|^2\) gives (6) and translation changes only phases.

In a block, each difference at \(p\) contributes only for \(\ell>p\), so the same bound applies to each such tail.
Averaging the starting value costs \(M^{-1/2}\|v\|_J\) and at most one more copy of the sum of the difference norms.
Cauchy–Schwarz thus gives the term \(2M\|\Delta v\|_J\) after the carrier estimate.
Including the last difference of each block only enlarges the bound.
The disjoint blocks cover all lags, and the triangle inequality over blocks gives \(U=\sqrt{A_\rho}(1+4D)\) because \(L\le M\le 2L\).
This use of (5) needs no uniform decay rate.

### Model spaces, determinant and lower estimate

The disk node must be \(1/\bar\beta\) so that its conjugate powers are the past coefficients.
Expanding the kernel in (9) gives coefficients \(\binom{\ell}{q}\bar\alpha^{\ell-q}\) for \(\ell\ge q\), producing the divided derivative in the first variable.
All nodes are nonzero, so the binomial polynomials give an invertible change within each block.
For a finite product, boundary modulus one proves the multiplier isometry first on polynomials and then by density and continuity of evaluation.
Vanishing of the prescribed jets makes \(f/B\) analytic.
The bound away from zero for \(B\) on an outer annulus gives bounded radial means there and hence square summability of the quotient coefficients.
The annulus may depend on the input.
This identifies \(K^\perp=BH^2\).
Multiplying the independent kernels by \(Q\) gives \(n\) independent polynomials of degree at most \(n-1\), establishing the rational representation in (10).

The exact phase of the products gives \(P_B=z^n\overline Q\) on the circle, so the factor \(\bar z\) in (11) produces reversal of length \(n\).
Reversing twice and integrating prove involutivity and the conjugated inner product identity, including the stated conjugate-linear adjoint.
The identity \(J_B f_i=A_iJ_{B_i}f_i\) puts \(A_iK_i\) in \(K\) and in \(B_jH^2\) for \(j\ne i\).
Both conjugations preserve norms, giving \(\|\mathcal W\|\le U\) with the external sum norm.

In the product rule for divided derivatives the scalar multiplying the evaluation of \(f\) must be conjugated when moved to the second slot.
Thus \(M_{A_i}^*\) already preserves the indicated kernel span, and (13) gives the diagonal \(\overline{A_i(\alpha_\beta)}\) once for each derivative order below \(m_\beta\).
The nonorthogonal basis suffices for the determinant.
Expanding \(A_i\) gives precisely \(m_\beta m_\gamma\) copies of each cross-cluster factor and no factor internal to a cluster.

For the circular distance \(0<t\le1/2\), the radii are at least \(e^{-b/L}\ge1/2\), so \(4|z||w|\sin^2(\pi t)\ge4t^2\).
Together with \(1-e^{-2h}\le 2h\) and \(\log(1+x)\le x\), the factor \(1/2\) in the logarithm of the squared distance ratio gives \(-\log\chi\le h_\beta h_\gamma/(2d_{ij}^2)\).
Cutting the complement of the chosen arc at its endpoints puts every other arc in a single interval, also when the chosen arc is a point.
From either end the \(k\)-th interval has at least \(k\) intervening gaps, each at least \(\rho/L\).
Taking the smaller directional distance and bounding its inverse square by the sum of the two inverse squares handles wraparound and ties.
Thus (16) gives
\[
 -\log|\det D_i|
 \le \frac{\sigma_i}{2}\sum_{j\ne i}\frac{\sigma_j}{d_{ij}^2}
 \le \frac{b^2}{2L^2}\frac{4L^2}{\rho^2}.
\]
Projection after an isometry is contractive, so each singular value is at most one and their product is at most the least singular value.
This gives the lower bound \(\delta=\exp(-2b^2/\rho^2)\) for both \(D_i\) and \(D_i^*\), with the identity compression for one cluster.

Pairing against each component gives \(\mathcal S^*g=(\Pi_i g)_i\) and \(\mathcal W^*g=(\Pi_i M_{A_i}^*g)_i\).
The off-diagonal terms vanish by \(A_jK_j\subset B_iH^2\) for \(j\ne i\).
Thus \(\mathcal W^*\mathcal S=\bigoplus_i D_i^*\), yielding the lower norm factor \(\delta/U\) and the left inverse (17), which is the inverse by surjectivity.
Its components can differ from orthogonal projections.

### Real form and signals

For a conjugation-invariant multiset, coefficient conjugation commutes with the real shift and interchanges the projections of reflected clusters.
Synthesis intertwines the two conjugations on the external sum and the whole past, so bijectivity and the adjoint identities restrict to their real fixed spaces by taking real parts.
A fixed cluster has real dimension \(n_i\).
The paired isometry \(x\mapsto(x,\kappa x)/\sqrt2\) gives output \(\sqrt2\Re x\), real dimension \(2n_i\) and absolute real shift determinant \(e^{-2\sigma_i}\) by complexification.
A fixed cluster contributes \(e^{-\sigma_i}\).
Applying (2) to each orbit and to the full input gives the ratios \(\delta^2/U^4\) and \(U^4/\delta^2\) in (18) for squared norms of the actual orbit outputs.
For unpaired arcs, the union of any arc and any reflected arc has length less than one, so cutting outside their union proves connectedness of a nonempty intersection.
Uniqueness of the two labels partitions the occurrences, reflection swaps the labels, and a distinct label in either position forces the original gap.
Each cell inherits the length and depth bounds.

Applying the rank-one calculation to the entire span gives squared evaluation norm \(1-\exp(-2\sum_i\sigma_i)\).
On a conjugation-invariant span the projection of \(\mathbf e_0\) is real.
Thus squared evaluation norms on the actual real span of a pair and on its external paired input are respectively \(1-e^{-4\sigma_i}\) and \(2(1-e^{-2\sigma_i})\).
The second value follows by choosing a phase in the complex representative.
These norms refer to different domains.

The choice \(L_0=\max\{1,2C+1,b/\log 2,2D\}\) meets every size restriction.
The logarithm series at \(\|T_i-I\|\le1/2\) gives \(\|G_i\|\le 2D\).
The identity \(\exp((j/L)G_i)=T_i^{-j}=e(-jc_i)S_i^{-j}\) gives (20) for both signs of \(j\).
Differentiation supplies \(G_i^q\), and the power norm costs at most \(e^{\max(j,0)\sigma_i}\).
For complex time the exponential series gives \(e^{2DT}\) on \(|t|\le T\).
Rescaling the argument contributes \(L^{-q}\), while each forward difference inserts \(T_i^{-1}-I\) of norm at most \(e^{b/L}D/L\).
The difference formula bounds all orders at the starting site without requiring the final site to remain in the window.
The real series coefficients and reflected phases give the identity \(F_{i',\kappa u}(t)=\overline{F_{i,u}(\bar t)}\), including fixed centers at zero and half a turn.

Similarity of the whole shift to the direct sum costs \(U^2/\delta\) in the power estimate.
Summing the squared block estimates before recovery gives
\[
 \left(\sum_i|F^{(q)}_{i,(Rg)_i}(j/L)|^2\right)^{1/2}
 \le \sqrt{2b/L}\,(2D)^q e^{bT}\|Rg\|_{\mathcal E}
 \le (U/\delta)\sqrt{2b/L}\,(2D)^q e^{bT}\|g\|_2 .
\]
The individual bound retains \(\sqrt{1-e^{-2\sigma_i}}\), with division by \(\sqrt{\nu_i}\) for the stated normalization.
For a standard real Gaussian on the real past, a real orthonormal basis there is a complex orthonormal basis of \(K\).
For a complex linear row \(\lambda\), the independent centered coordinates of variance one give \(\mathbb E|\lambda g|^2=\sum_h|\lambda e_h|^2=\|\lambda\|^2\), even when the row is nonreal.
This verifies (23) without independence of recovered components.
Cauchy–Schwarz against the component norms gives \((\sum_i |w_i|^2(1-e^{-2\sigma_i}))^{1/2}\) in (24), and the same Gaussian calculation applies.
The phases stay fixed during differentiation, and with unit weights evaluation at \(j/L\) recovers the unmodulated site.
The geometric fraction \(1-e^{-2hM}\) tends to zero for \(M=O(L)\) and \(hL\to0\), confirming the finite-interval limitation.

### Inputs and attribution

The fixed input decisions below select proved arguments.
I checked the cited steps and the corresponding portions of their reviews only.
The shift calculation of v85 takes weight zero and the evaluation identity of v107 extends by the complex defect computation above.
In the smooth majorant of v107 the radial parameter can be zero.
The use of v108 retains the row and chord estimates without its lower depth hypothesis or its simple-node interpolation argument.
The isometry in C296 is unchanged by a constant phase of modulus one.

I checked the cited editions and statements through the local inspection records, without reopening the source originals or auditing their proofs.
Par88 uses \(S\) for multiplication by \(z\), which is the candidate's \(S^*\).
CRW08 identifies the rational form and GR13b gives (11) for a nonconstant inner function, allowing repeated zeros and no normalization at the origin.
GMPW14 addresses the individual normalized kernels of v108 at \(\bar z_j\), where \(1-|z_j|^2\asymp L^{-1}\).
Day22's unit-vector formulation matches (2) by writing each nonzero component as its norm times a unit vector, with common Riesz constant \(U/\delta\).
Day22 formulates the disk condition at every point and weak separation in terms of pairwise subspace angles.
The candidate derives its uniform constants directly by estimating products at the zeros and using the compressed operators.
The separate bibliographic check for finite complex Schur triangularization was outside my assignment.
The local induction supplies the mathematical step, and this finding makes no assessment of that separate attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complex comparison](../../claims/Yin_C_G0933_v128.md#statement) | All quantifiers, (1)–(2), external norm, empty input and uniform constants. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v128.md#origin) | Roles of local calculations and external attributions in the argument. |
| [Finding](#finding) | [Modulated shift](../../claims/Yin_C_G0933_v128.md#shift) | Independence, multiplicities, adjoints, Schur form, trace and (3)–(5). |
| [Finding](#finding) | [Separated centers](../../claims/Yin_C_G0933_v128.md#sieve) | Cutoff, second differences, circular ordering and (6)–(7). |
| [Finding](#finding) | [Consecutive intervals](../../claims/Yin_C_G0933_v128.md#upper) | Terminal intervals, averaging, block summation and (8). |
| [Finding](#finding) | [Hardy realization](../../claims/Yin_C_G0933_v128.md#model) | Shift convention, disk nodes and multiplier isometries. |
| [Finding](#finding) | [Derivative kernels](../../claims/Yin_C_G0933_v128.md#kernels) | Divided evaluations, vanishing orders, analytic division and (9)–(10). |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_G0933_v128.md#reversal) | Polynomial reversal, adjoint, complementary ranges and (11)–(12). |
| [Finding](#finding) | [Diagonal compression](../../claims/Yin_C_G0933_v128.md#compression) | Adjoint on every derivative order and the full multiplicity product (13)–(14). |
| [Finding](#finding) | [Arc packing](../../claims/Yin_C_G0933_v128.md#packing) | Chord estimate, both directional gaps, (15)–(16) and least singular value. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0933_v128.md#duality) | Both adjoint products, lower constant and recovery (17). |
| [Finding](#finding) | [Real form](../../claims/Yin_C_G0933_v128.md#real) | Fixed spaces, paired norms and dimensions, determinants, (18) and refinement. |
| [Finding](#finding) | [Signals](../../claims/Yin_C_G0933_v128.md#signals) | Evaluation on each domain, logarithm, time orientation, (19)–(21), differences and reflection. |
| [Finding](#finding) | [Whole past](../../claims/Yin_C_G0933_v128.md#whole-signal) | Powers, normalization, derivative rows, Gaussian moments and fixed phases in (22)–(24). |
| [Finding](#finding) | [Finite interval](../../claims/Yin_C_G0933_v128.md#scope) | Geometric example and limits of the comparison. |
| [Finding](#finding) | [C933 v85 past](../../claims/Yin_C_G0933_v85.md#past) | Independence and the defect and determinant at zero weight. |
| [Finding](#finding) | [C933 v107 Gram matrix](../../claims/Yin_C_G0933_v107.md#gram) | Rank-one determinant identity for lag zero. |
| [Finding](#finding) | [C933 v107 cutoff](../../claims/Yin_C_G0933_v107.md#test) | Equation (10) with zero radial parameter and scale \(M\). |
| [Finding](#finding) | [C933 v108 Theorem 2](../../claims/Yin_C_G0933_v108.md#statement) | Comparable depths and scaled spacing in the earlier setting. |
| [Finding](#finding) | [C933 v108 norms](../../claims/Yin_C_G0933_v108.md#norm) | Equation (8), majorant and separation product for individual nodes. |
| [Finding](#finding) | [C296 isometry](../../claims/Yin_C_G0296_v1.md#endpoint-row-hardy-closure) | Boundary norms and extension by density for finite Blaschke products. |
| [Finding](#finding) | [C933 v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selection of the past argument and R2032. |
| [Finding](#finding) | [C933 v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selection of the Gram and cutoff passages and R2122. |
| [Finding](#finding) | [C933 v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of the interpolation passage, R2123 and attribution follow-up. |
| [Finding](#finding) | [C296 decision](../../claims/Yin_C_G0296_v1.md#decision-isolated-whole-review-adoption) | Selection of the proof containing the isometry and the two endpoint findings. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#hardy-spaces) | Lemmas 2.3 and 6.3, printed pp. 15 and 57, first-linear convention and shift direction. |
| [Finding](#finding) | [Par88 edition](../literature/Par88/Yin_U001.md#definition-recheck) | Scan and printed page correspondence for the two passages. |
| [Finding](#finding) | [CRW08 U001](../literature/CRW08/Yin_U001.md#retained-original-check) | Published pp. 357–358, (1.2), rational model only. |
| [Finding](#finding) | [GR13b](../literature/GR13b/readme.md#conjugation) | Author copy, §2.4, p. 5, (2.8), conjugation for the whole product. |
| [Finding](#finding) | [GMPW14](../literature/GMPW14/readme.md#bounds) | Preprint v2, p. 2, Proposition 2.1(i) and Theorem 2.2, individual kernel attribution. |
| [Finding](#finding) | [Day22](../literature/Day22/readme.md#systems) | arXiv:2102.03447v2, Theorems 1.1 and 1.3, pp. 2 and 5, terminology and comparison only. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Separation of repeated modes and the one exceptional singular value in v85. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Lag-zero determinant and second differences in v107. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Norm comparison in v108 and the kernel attribution question addressed at GMPW14. |
| [Finding](#finding) | [R0541](Yin_R_G0541_v1.md#current-endpoint-limit-finding) | Self-review of the closed isometric range in C296. |
| [Finding](#finding) | [R0548](Yin_R_G0548_v1.md#f-g297) | Independent finding on the same multiplier step in C296. |
