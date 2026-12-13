---
author: Yin
---

# Independent review of prediction energy and determinant doubling for arbitrary circle nodes

<a id="finding"></a>
## Whole proof of C917 v80

At 2026-12-13T02:41 UTC a Codex agent for Sheng Yin independently reviewed the entire [candidate](../../claims/Yin_C_G0917_v80.md#statement) with SHA-256 `304275519E25D89500C4023E4EF8B1FAAF78FB0C2509ED50E20549728904E487`.
The reviewer had no role in the development and received the fixed text and review scope without proposer discussion or prior conclusions on v80.
I reconstructed the argument and checked its necessary premises before consulting the earlier [finite prediction finding](Yin_R_G1330_v1.md#finding) and comparing the source records with the cited passages.
No earlier verdict supplies a step of this review.

**Mathematical finding.**
The proof establishes (1)–(4), the Toeplitz normalization and the two-way assertion for varying sets at the stated quantifiers and constants.
I found no mathematical gap or unresolved premise and recommend the unchanged mathematics for acceptance.
The source attribution follow-up below is separate.
This finding makes no adoption and covers neither later applications nor completion of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Objects and determinant identities

The prediction convention of [C147 v77](../../claims/Yin_C_G0147_v77.md#determinant) applies with weight \(|B|^2\), degree bound \(\max(1,r)\), probability length and complex coefficients.
The weight is nonzero and positive off a finite set.
No evenness, arithmetic condition or uniform prediction estimate from that claim is used.
Since \(1-\overline z_i z\) has simple root \(z_i\), the distinct vanishing conditions give exactly the multiples of \(B\) of total degree at most \(M\), and \(B(0)=1\) preserves the constant constraint.
Coefficient orthogonality gives \(E_N\ge1\), and nesting gives weak decrease.

The square minor on exponents \(0,\ldots,r-1\) has the claimed sign and product by the distinct linear factors, total degree and coefficient of \(\prod_i x_i^{i-1}\).
This agrees with [Krattenthaler, arXiv:math/9902004v3, §2.1, p. 5, (2.1) and its proof](https://arxiv.org/pdf/math/9902004#page=5).
It gives full row rank, \(\Delta_r=\prod_{i<j}|z_i-z_j|^2\) and positivity of all subsequent determinants.
Multiplication by the diagonal of nodes is unitary, so \(A=U_\ell U_\ell^*\) has determinant \(\Delta_\ell\).
The proposed coefficient vector solves the constraint and belongs to \((\ker U_\ell)^\perp\), proving attainment and minimality even at \(\ell=r\).
Its squared norm is \(\mathbf1^*A^{-1}\mathbf1\).
Adding the constant column gives \(A+\mathbf1\mathbf1^*\), and terms with two replacement columns vanish in the rank-one determinant expansion.
Thus the ratios in (2) telescope over exactly \(m\) terms, with extreme predictor degrees \(m-r\) and \(2m-1-r\), also for \(m=r\ge1\).

For the Toeplitz matrix the sign \(j-i\) gives the coefficient quadratic form of multiplication by \(B\), as in [Yin_C_F0006_v1, (12)–(13)](../../claims/Yin_C_F0006_v1.md#scalar-capacity-prediction).
Injectivity gives positive definiteness.
Eliminating the last \(N\) coefficients leaves the scalar Schur complement of the lower-right block, which is the Toeplitz matrix at \(N-1\).
At \(N=0\) the predictor is one and the complementary block has empty determinant one.
Multiplying the ratios from zero through \(N\) gives \(\Delta_{N+r+1}/\Delta_r\) for the Toeplitz determinant, with no change of index or normalization.

### Disjoint arcs and the lower energy estimate

For \(u\ge r\), \(u>0\), an arc has length at most one, with length one representing the entire circle once.
A left endpoint belongs to the arc and the right endpoint is excluded in the lifted interval.
This works across zero and allows adjacent arcs to share a boundary without sharing a node.
Choosing just the prescribed \(k_I\) nodes in each gives \(\sum k_I\le r\) and a finite supremum bounded by \(r^2\), irrespective of excess nodes.

For nonzero center value, factoring the translated polynomial gives the logarithmic mean in [Hay59, Part I, §1.2, p. 4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001).
I checked the zero convention on printed p. 1 and the centered corollary on p. 4 of the TIFR edition.
There are no poles, and a boundary zero contributes zero to the sum.
The local unit-modulus case is valid because the sine singularity has integrable logarithm and doubling preserves the mean, while the two factors have equal means by translation.
The power series inside the unit disk and extraction of the larger modulus outside it give the other cases.
This verifies the polynomial formula with multiplicities independently of the defective general display on p. 1.

At center zero and radius one the formula gives \(\int_{\mathbb T}\log|F(e(x))|^2\,dx\ge 2\log|F(0)|=-\log X\).
For \(x\in I\) all \(k\) selected zeros are at chord distance at most \(2\pi k/(128M)<k/M\), also at \(k=M\).
Thus the loss before rescaling is at least \(2k\log(128/(2\pi))\).
Concavity and the factor \(\exp(-3k)\) give exactly (5).
The translated mean square is positive, and zeros at the center give the valid extended value \(-\infty\) on a null set.

Each coefficient of \(H^{(j)}/j!\) comes from one coefficient with multiplier at most \(\binom Mj\).
Taylor's formula in norm therefore costs at most \((1+k/M)^{2M}\le\exp(2k)\) in squared norm.
Orthogonality gives \(\|F-F(0)\|_2^2=1-X^{-1}\le\log X\).
Extending the nonconstant contribution to the whole circle once per count, after taking the union of its disjoint arcs, costs at most \(2\sum_{k\ge1}\exp(-k)\log X\).
The constant contribution costs at most \(2\exp(-3)|A|\) since \(|F(0)|^2=X^{-1}\le1\).
On the complement the integral of \(|F|^2-1\) equals \(|A|-\int_A|F|^2\), sufficient to cancel \(-|A|\).
Consequently \((1+2/(\exp(1)-1))\log X\ge\lambda T-2\exp(-3)|A|\), with coefficient of \(\log X\) less than \(11/5\).
The tangent integral gives \(\log 2>2/3\), so \(\pi<4\) and \(\exp(1)>8/3\) give
\[
 \lambda-2\exp(-3)>7/3-2(3/8)^3=1711/768>11/5.
\]
Since \(|A|\le T=\sum_I k_I^2/(128M)\), minimization proves (1), including the empty family.
A single qualifying group thus forces \(k^2/(128M)\) in the logarithmic lower bound.
Taking the supremum needs no maximizing family.

### Grid completion and the determinant at length \(m\)

For \(r\ge1\) and \(m\ge2r\) the mean of the auxiliary polynomial on the circle is its unimodular constant coefficient.
As \(e(m\theta)\) ranges over the circle, this gives the required global product bound and excludes every grid coincidence.
There is an unused point after the assignments, even at \(m=2r\).
Every finally unused point was available throughout.
In the lift starting at the unused predecessor \(\beta\), a node beyond its assigned position \(p\) would have met \(\beta+1\) first.
Grid avoidance excludes both equalities, giving \(\beta<s_i<\beta+p/m\).

From the last occupied point of one run to the unused predecessor of the next there is at least one grid spacing, including cyclically at the cut.
Thus even the closed spans of distinct runs are disjoint.
The half-open arc of length \(k/m\) omits the final grid point but contains all \(k\) assigned nodes.
The runs partition the nodes and give \(r\le K\le\mathcal P_m(Z)\).
Each forward path stays inside its closed span, so different runs give the strict cyclic order \(z_i,y_i,z_j,y_j\) starting at \(z_i\).
This reasoning imposes no order on the nodes within a run.

Let \(R\) be the augmented absolute determinant divided by the full grid absolute determinant.
Orthogonality on the grid gives the denominator \(m^{m/2}\).
Successive orthogonal projections of the appended rows have residual norms at most \(\sqrt m\), hence \(R\le\Delta_m^{1/2}m^{-r/2}\).
In (6) differentiation at each simple grid root gives the factor \(m\).
After canceling \(|z_i-y_i|\) for each \(i\), the first product contains the ratios for unused grid points and for each assigned pair the factor
\[
 \frac{|z_i-y_j|\,|z_j-y_i|}{|y_i-y_j|^2}.
\]
The second product converts this to \(|z_i-z_j|/|y_i-y_j|\), as required by the two square determinants.
For different runs the two summands in the complex identity have the same phase because all four lifts increase in one turn and the two sine products are positive.
Thus \(|z_i-z_j|\,|y_i-y_j|\ge |z_i-y_j|\,|z_j-y_i|\), so every such factor in the second product of (6) is at least one.

Within a run both cross distances are at most \(2\pi k/m\).
For \(d=q-p>0\), \(d<k\le m/2\) gives the grid chord at least \(4d/m\) by sine concavity.
The resulting lower factor is \((m|z_i-z_j|/k)d/(\pi^2k)\).
There are \(k-d\) pairs at difference \(d\), so the decreasing integral in (7) bounds their total logarithmic loss from \(k/d\) by \(k^2\).
The loss from \(\pi\) is \(k(k-1)\log\pi\le2k^2\).
The denominators \(m|z_i-y_i|\) cost at most \(k\log(2\pi k)\le k(k+1)\le2k^2\), using \(2\pi<\exp(2)\) and \(\log k\le k-1\).
The numerator is bounded below globally, with no assumption that each run contributes at least one.
This proves \(R\ge W\exp(-5K)\) and hence (8), also for singleton runs with empty pair products.

### Length \(2m\), comparison and limits

After grouping rows, the recursion uses the original evaluations and gives a triangular change with diagonal \(\prod_{p=1}^j(x_{j+1}-x_p)^{-1}\) at position \(j+1\).
The Gram matrix changes from \(G\) to \(LGL^*\) for this row operation \(L\), so \(\sqrt{\det G}\) is divided by exactly the product of all within-run distances.
Subtracting the order \(j-1\) generating functions over a common denominator supplies \((x_{j+1}-x_1)w\) in addition to \(w^{j-1}\).
Cancellation gives the asserted formal series, starting with the geometric series at \(j=0\).
For \(n<j\) the coefficient vanishes, and otherwise it is a sum of \(\binom nj\) unit-modulus terms indexed by weak compositions of \(n-j\) into \(j+1\) parts.
This bounds the row norm over \(0\le n<2m\) by \(\sqrt{2m}\binom{2m}{j}\).

Orthogonalization bounds the transformed volume by the product of those norms.
For \(s=\binom k2\), the estimate \(\binom{2m}{j}\le(2m)^j/j!\) and \(\prod_{j<k}j!=\prod_{p<q}(q-p)\) leave, after extracting \((m/k)^s\), logarithmic cost at most \(s\log2+k^2\le2k^2\).
Restoring the distances gives \(\Delta_{2m}^{1/2}\le(2m)^{r/2}W\exp(2K)\) with the same \(W>0\) as in (8).
Division and squaring give
\[
 \log(\Delta_{2m}/\Delta_m)\le r\log2+2(5+2)K\le15\mathcal P_m(Z).
\]
Distinctness suffices for cancellation at arbitrarily small gaps.
The proof gives no confluent-node assertion.

For (3), \(M=2m\) or \(2m+1\) gives \(N\ge2m-1-r\), so monotonicity and (2) give the middle inequality.
For (4) the average dominates \(\log E_{2m-1-r}\ge\log E_{2m-r}\), and the latter has total degree \(2m\), giving scale \(256m\) by (1).
The upper scale remains \(m\).
When \(r=0\), all determinants and energies are one, including \(\ell=0\) and \(N=0\), and every allowed occupancy is zero.
The restrictions \(M>0\) in (1) and \(m\ge1\) in the averages avoid division by zero.

Along any sequence in the class with \(m\to\infty\) and \(r=o(m)\), we have \(m-r\sim m\) and \(r=o(m-r)\).
The prediction hypothesis gives \(\log E_{m-r}=o(1)\), bounding the nonnegative average in (2) from above.
Conversely \(N\to\infty\) and \(r=o(N)\) give \(m=\lfloor(N+r)/2\rfloor\sim N/2\) and \(r=o(m)\).
Eventually \(m\ge\max(1,2r)\), so (3) bounds \(0\le\log E_N\) by the average, which is \(o(1)\) under the doubling hypothesis.
The substitutions keep the same node sets and prove exactly the equivalence, without asserting either limit for unrestricted sequences or identifying the two arc scales.

### Source completeness and limits

The cited Vandermonde and centered Jensen formulas match the uses above, both with complete local arguments.
I checked the [BDGY21 comparison](../literature/BDGY21/Yin_U001.md#cluster-angles) against arXiv:1909.01927v2, pp. 1, 4–5.
Theorem 2.1, (2.2), gives a lower bound for the minimal principal angle of two separated clusters with constants depending on their two sizes and \(C_1\le N\le C_2/h\).
The source uses radians and \(N+1\) samples per column.
No angle estimate or separation hypothesis enters v80.

The candidate lacks explicit attribution for the following classical steps.
The checked locators below supply the identifications for citation and bibliography follow-up by the responsible author.

- The identity after (6) is Ptolemy's theorem in [Waddle, arXiv:2507.10444v2, Theorem 1, (1), p. 1](https://arxiv.org/pdf/2507.10444v2#page=1), with the four points in the order verified above.
- The coefficients in the divided-difference series agree with [Dubeau, *On Hermite interpolation and divided differences*, §3.4, Theorem 12, p. 266](https://www.utgjiu.ro/math/sma/v15/p15_08.pdf#page=10) at order \(j\ge1\) and monomial degree \(n\).
  The local algebra proves the identity for complex nodes without using a real mean-value theorem.
- The bound on the transformed volume is Hadamard's inequality in [Lin and Sinnamon, arXiv:2007.13155v1, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155v1#page=1) on the positive definite Gram matrix, with diagonal entries the squared row norms.

These are attribution findings only.
I checked the cited statements and their applicability and verified the local proofs, without relying on general source proofs or auditing the full articles.
No proof-assistant verification, priority determination or inference from numerical tests is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Whole statement](../../claims/Yin_C_G0917_v80.md#statement) | All definitions, hypotheses, estimates (1)–(4) and the concluding sequence equivalence for arbitrary distinct circle nodes. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0917_v80.md#energy) | Probability length, constant-one constraint, complex predictors, total and predictor degrees. |
| [Finding](#finding) | [Node determinants](../../claims/Yin_C_G0917_v80.md#vandermonde) | Row orientation, exponent range, Gram convention and empty determinant. |
| [Finding](#finding) | [Occupancy](../../claims/Yin_C_G0917_v80.md#occupancy) | Half-open arcs modulo one, admissible real scales, prescribed counts, disjointness and supremum. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0917_v80.md#comparison) | Both energy and doubling bounds, every scale, degree restriction, constant and endpoint in (1)–(4). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v80.md#determinant) | Full determinant argument, Kra99 (2.1), attainment, telescoping, monotonicity and auxiliary Toeplitz identity. |
| [Finding](#finding) | [Loss on arcs](../../claims/Yin_C_G0917_v80.md#lower) | Entire proof of (1), including disk means, (5), translated norms, aggregation, cancellation and constants. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0917_v80.md#grid) | Rotation, forward assignments, cyclic runs, (6), both pair estimates, (7) and the full lower volume bound (8). |
| [Finding](#finding) | [Divided differences](../../claims/Yin_C_G0917_v80.md#divided-differences) | Recursive definition on distinct scalar nodes, including order zero and vector values. |
| [Finding](#finding) | [Upper volume](../../claims/Yin_C_G0917_v80.md#differences) | Complete triangular change, series, factorial and Gram estimates, cancellation and constant 15. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0917_v80.md#doubling) | Assembly of (3) and (4), both sequence substitutions, distinct scales and comparison-only citation. |
| [Finding](#finding) | [Prediction convention](../../claims/Yin_C_G0147_v77.md#determinant) | Definition and finite Toeplitz convention for the squared modulus of B only. |
| [Finding](#finding) | [Convolution check](../../claims/Yin_C_F0006_v1.md#scalar-capacity-prediction) | Matching finite quadratic form and complementary determinant in (12)–(13) only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) for translated polynomials, real logarithmic modulus, multiplicities and boundary zeros. |
| [Finding](#finding) | [BDGY21](../literature/BDGY21/Yin_U001.md#cluster-angles) | Theorem 2.1, angle direction, range and size dependence for comparison only. |
