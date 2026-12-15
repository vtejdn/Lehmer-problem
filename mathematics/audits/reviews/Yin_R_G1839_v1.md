---
author: Yin
---

# Independent review of the angle costs at all first-return cutoffs

<a id="finding"></a>
## Whole-proof finding for C926 v39

At 2026-12-15T09:40 UTC I found the [whole claim](../../claims/Yin_C_G0926_v39.md#statement) mathematically supported at its stated scope.
I verified the working-file SHA-256 `9B2F55FAB453A49B3467B9BC7028EE9BF560564374A453A2785BC3D9F8FF2FEA` before inspection.
This finding covers lines 1–446 before any decision append.
It covers both directions simultaneously in (1), the separate bounds (2a)–(2b), the orthogonal estimates (3) and the strict rank-dependent inequality (4).
It makes no Claim or Task decision.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
I received the fixed input and requested checks without a prior verdict on v39.
I read the rules and Task materials, then the candidate, the applicable allocation, the mathematical inputs and relevant source material.
The texts identify earlier reviews and the Grayson source unit mentions a correction.
I formed my first mathematical findings before consulting the dependency decisions and earlier review texts, then compared their bindings and checked the remaining source passages.
There was no `mathematics/erratum.md` at inspection.

### The arithmetic hypotheses and the two towers

The power basis gives characteristic polynomial \(P\) and last column \((-p_0,\ldots,-p_{d-1})^{\mathsf T}\).
The unit constant gives an integral inverse.
Normality counts the moduli of all conjugates as singular values with multiplicity, so the positive log sum is the total \(\mu\).
Unimodularity makes the negative log sum \(-\mu\) and gives the same expansion for the inverse.
The column detects every coefficient denominator and is injective on the reciprocal perturbation space of C910 v16 in degree \(2g\), since the \(g-1\) pairs and the middle coefficient have disjoint supports.
The proof uses the integral action and inverse on the whole lattice, including the quotient isomorphisms below.

I checked the oblique hypotheses with the original metric.
Idempotence and integrality split \(L\) exactly as \(L_R\oplus L_K\).
In v31 the graph lift of the quotient onto the kernel multiplies volume by \(\det(I+D_E^*D_E)^{1/2}\).
Thus \(2\delta\le h^2\le e^{2\delta}-1\) by the logarithm bound and the linear terms in the determinant product.
The largest singular value of \(E\) is at most \(e^\delta\).
The zero and identity projections both have cost zero.

The slope input to v36 uses the original lattice.
In v1, primitive minima follow from discrete basis wedges and saturation.
Submodularity follows by projecting after quotienting by the intersection and then saturating the sum, which can only lower its covolume.
It gives nesting of the minimizers at successive supporting slopes, and lifting sublattices on each segment gives semistability.
The first slope bounds sublattices below and subtraction of the kernel ordinate bounds primitive quotients above by the last slope, per rank.
In the common flag bases each upward position counts every cut it crosses.
If there are positive increases, taking precisely those positions is the unique maximizing choice at the exterior degree equal to their number.
The triangular factors cannot raise weight, and equality forces each factor in the wedge to keep its block index.
The resulting rank-one component has integral entries in adapted lifts, so its tensor of primitive decomposable factors has a nonzero integer multiplier.
Orthogonal lifts preserve this component.
The primal wedge lower bounds on the segments and the dual bounds from the quotient volumes give the exponential of the sum of increases as a lower norm bound.
Irreducibility forces each proper cut to be crossed, giving slope spread at most \(\mu\).
For a single segment the spread is zero.

For a nonzero integral map \(D\) on \(L\) of rank \(a\), the kernel is primitive and the ratio of image volume to quotient volume is at least \(e^{-a\mu}\), even for a nonsaturated image.
The induced isomorphism on orthogonal representatives bounds the ratio above by \(\|D\|^a\).
This is the volume argument of v27 (4) as used in v35 and v36, independent of the reciprocity in v27.
For a nonzero integral \(Z\) on \(EL\), the map \(ZE\) is integral and restricts to \(Z\) there.
Consequently
\[
 e^{-\mu}\le\|ZE\|\le e^\delta\|Z\|,\qquad
 \|Z\|\ge e^{-\mu-\delta}\ge e^{-\mu-\rho(h)}\ge e^{-1/100}>0.99
\]
whenever the return hypothesis holds.

In v36 the auxiliary rotation with zero auxiliary output realizes each expanding singular value, and the feedback equation uses \(k=(-D_Ey,y)\) in both input \(x+zk\) and output \(S_Ux+k\).
The contraction bounds exclude boundary poles even for the internal function, whose radial growth is at most \((1-r^2)^{-1/2}\).
Summing the conjugates of \(GG^*\le I-CC^*\) gives the bound \(h^2\) for the mean squared Hilbert–Schmidt norm of \(\Phi\).
The replaced row loses at most \(t\) in the omitted exponent and at most \(t\) for its own log norm.
The trace term has zero mean.
For \(h>0\) the remaining majorant has mean at most \(h+(h^{-1}+1/2)h^2=\rho(h)\), and for \(h=0\) one has \(\Phi=0\).
The adjugate clears the possible inverse poles.
This verifies two analytic scalar multipliers with the same constant \(c=e^{-\mu-\rho(h)}\) for the two directions.

These are precisely the algebraic direct sum hypotheses of v35's separate criterion.
The rational inverse uses \(1/z\) in the reverse transfer.
With \(b=1-c^2\le1/50\), orthogonality of the powers of \(\bar z\) bounds the sum of squared differences in v35 (11) by \(4b\) on unit vectors.
The stacked column estimate contributes \(1/2\) for distinct indices.
The convolution induction bounds the diagonal products by \((1-2b)^{-1}\), and the off-diagonal bound in (13) is at most \((0.784+0.162/0.96)/0.98<0.99\).
Integrality therefore kills the off-diagonal products in both orders.
Extending the single-term identities separately from zero and infinity justifies the triple products and finite support.
For a vector in \(P_iR\), earlier zeros put the intermediate images in \(K\) and later zeros confine the forward span of the return residual to \(K\).
Irreducibility kills that residual and forces the levels to span \(V\).
Applying \(EA^{-k}\) at the lowest remaining level \(k\), followed by the \(P_i\), recovers its coefficients integrally and proves directness without an index loss.

In the indexing of v39, the two resolutions give \(S_s=S_sT_sS_s\) and \(T_s=T_sS_sT_s\).
Thus the supports coincide and every listed projection in either family is nonzero.
The sums of the two coefficient families are integral inverses.
For \(s=t_i-1\), multiplication gives \(BP_i=S_s\), \(P_iB^{-1}=T_s\) and \(Q_i=BP_iB^{-1}\).
In particular \(A^{t_i}L_{W_i}=BL_{W_i}=L_{U_i}\), since each projection image is the full lattice in its range.
Hence \(A^{-k}L_{U_i}=A^{t_i-k}L_{W_i}\) for \(0\le k\le t_i\).
The intermediate levels in reverse order fill exactly \(L_K\), and the new base fills \(L_R\).
This proves (5)–(6) even for an oblique splitting, including empty intermediate levels at time one.
Inversion interchanges the coefficient families and the two projections without any adjoint assumption.

The resolutions exclude empty support.
A single time would give \(A^{t_1}R=R\), with \(t_1>1\) by the dimension count and \(K\ne0\).
Every nonzero member \(x\) of such a rational space generates \(x\mathbb Q[\alpha^{t_1}]=V\), contradicting properness.
Thus \(m\ge2\), and every nonempty proper tail in either family has rank strictly between zero and \(\dim R\).

### Simultaneous variation

For each prefix pair the map \(x+Y_a\mapsto Mx+MY_a\) is a lattice isomorphism because \(ML_Z=L_{MZ}\).
Orthogonal quotient volumes therefore give \(\lambda'_a-\lambda_a=\log|\det M_a|\).
In the orthogonal representatives the two flags give a block upper triangular matrix.
In each exterior degree every factor can only decrease its block index or keep it.
Equal source and target counts keep the sum of indices fixed, so the compression is precisely the tensor product of the diagonal exterior blocks.
Maximizing over the counts and degree bounds the expansion of their orthogonal direct sum by \(\mathcal E(M)\).
Each positive log determinant is bounded by that block's expansion, proving (2) for the whole flag at once.

For \(Y\subseteq Y'\) and \(X\cap Y'=0\), the intersection of \(X+Y\) with \(Y'\) is \(Y\).
Submodularity gives \(l(X\mid Y)\ge l(X\mid Y')\).
In both towers a predecessor strictly before level \(k-1\) goes to a level below \(k\) or returns to the base.
Every base summand precedes level \(k\ge1\).
A predecessor at \(k-1\) has larger index and strictly longer time, so it remains earlier at level \(k\).
This checks (7).
At the last step any return of an earlier level is to \(Z_a\) with \(a<i\), and all same-level predecessors move into \(K\).
The target \(Z_i\) is disjoint from \(K+Z_{<i}\), giving (8) with the same inequality sign.
At \(t_i=1\) only the same-level check is needed.

In (9) the intermediate terms subtracted are \(b_{i,k-1}-a_{ik}\ge0\).
Thus \((d_i^\pm)_+\le e_i^\pm\) with a single sum bounded by \(\mu\) in each direction, regardless of the number of levels or cutoffs.
Maximizing over all subsets keeps the positive terms, including the empty choice if there are none.
The two prefix sums in (10) telescope with opposite orders at the two ends.
They both start at zero and end at \(-\delta\).
For \(F_j\) the range is \(W_{>j}\) and the kernel is \(K+W_{\le j}\), with the corresponding \(U\) spaces for \(H_j\).
This gives exactly
\[
 \Delta(F_j)-\delta=v_j+\sum_{i\le j}d_i^-,
 \qquad
 \Delta(H_j)-\delta=-v_j+\sum_{i\le j}d_i^+ .
\]
This checks both signs in (2b) and its cost formulation.
Cancellation at every \(j\) gives \(C_i-C_{i-1}=d_i^++d_i^-\).
Subadditivity of positive parts gives the total positive variation at most \(2\mu\), with \(C_0=2\delta\) and \(C_m=0\).
Each cutoff consequently costs at most \(2(\delta+\mu)\) in total.
The final nonempty tail consists of the longest time alone, so the smaller of its two costs is at most \(\delta+\mu\).

### Orthogonal starting projection

Here \(h=0\) and v35 (4) applies in the original metric.
For its mean expansion bound, the orthogonal enlargement has least singular value at least one and determinant modulus \(e^\mu\).
On the circle the internal squared norms cancel, so the enlarged transfer is expansive wherever defined.
External orthogonal compression bounds the expansion of the original transfer by the log determinant modulus of the enlargement's transfer.
In v35 (9) the numerator is monic with roots in the closed disk and the denominator has constant term of modulus one.
Their log means are zero and nonnegative respectively, including integrable circle zeros.
This gives (8) of v35 for both directions.
For fixed \(|z|=1\), the identity \(D(z)=T(1/w)S(wz)\) bounds its expansion by \(\mathcal E(T(1/w))+\mathcal E(S(wz))\).
Averaging this inequality over \(w\) gives the uniform bound \(2\mu\) for the phase operator.
Only this orthogonal application uses that bound.

The distinct exponents are \(t_i-1\).
The action by unit scalars on the direct summands gives determinant of modulus one even when the \(P_i\) are oblique on \(R\).
The positive and absolute negative log sums therefore agree at \(s\le2\mu\).
For \(a,b\ge0\), merging two terms of the same sign increases the sum of exponential excesses by \((e^{\pm2a}-1)(e^{\pm2b}-1)\ge0\).
Thus the trace excess is at most \(e^{2s}+e^{-2s}-2=4\sinh^2s\), also for \(s=0\).
The normalized full-circle integral of the finite Gram polynomial keeps exactly \(\sum_iP_i^*P_i\).
Complexification preserves the real Hilbert–Schmidt norms, and extension by zero on the orthogonal complement preserves them as well.
The ranks sum to \(\dim R\), so v31 (6) bounds twice the sum of angle costs by the integrated trace excess.
This gives the first constant \(2\sinh^2(2\mu)\) in (3).
The inverse has the same invariant subspaces and expansion, and its projections are exactly the \(Q_i\).
The second sum obeys the same bound, with possibly different minimizing indices after division by \(m\).

### Descent and logical scope

For \(0<\mu\le1/100\), the nonnegative root \(u_\mu\) satisfies \(\rho(u_\mu)=1/100-\mu\).
Since \(e^{2D_\mu}-1=u_\mu^2\), the graph bound gives (11) including equality.
Under the negation \(\delta+(r-1)\mu\le D_\mu\), the smaller of the two complementary ranks can be chosen initially without changing \(\delta\).
At step \(n\le r-1\) the cost is at most \(\delta+n\mu\le D_\mu\).
The original \(A,L\) and metric still give the integral-map bound above for \(E_nL\).
The longest-time choice extends integrally by composition with \(E_n\), costs at most \(\Delta(E_n)+\mu\), and reduces the rank by at least one while keeping it positive.
Rank one is impossible by the two nonzero summands and must be reached by step \(r-1\).
This includes \(r=1\) initially and \(\mu=1/100\), where \(D_\mu=0\).
The contradiction proves the strict (4) without an initial return hypothesis or an irreducibility assumption on a return map.

The simultaneous estimate is for one splitting.
Changing the splitting changes the flags, and (3) allows positive costs for children of an orthogonal projection.
Thus (3) alone does not justify iterating the quadratic bound.
The longest-time bound from (1) permits another \(\mu\) at each descent and gives no rank-independent control of the cumulative increase.
A positive power of \(A\) would fix every summand of a nontrivial finite rational decomposition permuted by \(A\), contradicting the degree hypothesis.
Thus failure of the proposed uniform exclusion in v31 means that for every \(\epsilon>0\) some actual companion in that class, normal metric and nontrivial integral idempotent satisfy \(0<\mu<\epsilon\) and \(\delta<\epsilon\) together.
Such witnesses would give a genuine sequence for the small-measure alternative.
The accumulated allowance in (4) supplies no such witnesses.
The separate assertion that every shrinking family in the relevant class has a subsequence admitting initial splittings with \(\delta\to0\) would fail only for a genuine shrinking family lacking any such subsequence.
Neither alternative of the unrestricted Task follows from v39.

### Source completeness and prior evidence

I checked the cited Grayson conventions in the retained scan, including quotient multiplication, the submodularity sign and the finite-to-one assertion of Lemma 1.15.
The scan matches the digest of R1491's superseding source recheck.
The quantitative crossing estimate is local to v1.
Taylor's common apartment gives its common basis interpretation after refining the rational flags.
In FH24 the positive off-diagonal singular values are \(\tan\psi_j\), giving \(\sec\psi_j=\sqrt{1+\tan^2\psi_j}\) and units for the remaining nonzero singular values.
The graph determinant is proved locally.

I checked the block conventions in AJL16 and Rob18 and accept the single-root Jensen formula in Smy08 and the maximum principle in Sha23 at statement and application depth.
The latter applies to nonconstant scalar matrix elements, with constants immediate.
The Fourier arguments use full-circle orthogonality of finite or absolutely convergent series.
The qualifications in R1835 about Sha23's integration limits and proof passages do not affect these calculations.
I found no missing substantive source input at these uses and did not audit the external works in full.

The pre-assessment prefixes of C926 v27, v31, v33, v35 and v36 through lines 464, 437, 385, 418 and 391 match the respective digests in R1807, R1827, R1828, R1834 and R1835.
The C910 v16 prefix through line 239 matches R1668.
The current v1 through line 381 does not reproduce R1491's candidate digest.
I checked the necessary mathematics directly on the current v1, SHA-256 `BE82CB0540C60E1171006EB7CB58177063A78441DDB47FF561772D264EA6D4B1`, which agrees with the current-file identification in R1828.
I compared R1491 and the later findings only at the indicated interfaces.
None of those earlier reviews covers the new cutoff and descent argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v39](../../claims/Yin_C_G0926_v39.md#statement) | Entire statement, original metric, power degrees, coefficient indexing, hypotheses and all conclusions (1)–(4). |
| [Finding](#finding) | [Cutoffs](../../claims/Yin_C_G0926_v39.md#cutoffs) | All tails and zero extensions, both endpoints, strict rank drops, positive variation and the final minimum. |
| [Finding](#finding) | [Directional bounds](../../claims/Yin_C_G0926_v39.md#directions) | Both increments, nonnegative errors, subset equivalence, (2a)–(2b) and the two signed cost bounds. |
| [Finding](#finding) | [Orthogonal bounds](../../claims/Yin_C_G0926_v39.md#orthogonal-statement) | Both sums in (3) and their separate averaging conclusions. |
| [Finding](#finding) | [Smaller rank](../../claims/Yin_C_G0926_v39.md#rank-statement) | All nontrivial idempotents, threshold, strict sign and full measure range of (4). |
| [Finding](#finding) | [Both towers](../../claims/Yin_C_G0926_v39.md#towers) | Unimodularity, total expansion, matched supports, integral images, (5)–(6) and exclusion of one time. |
| [Finding](#finding) | [Flag inequality](../../claims/Yin_C_G0926_v39.md#flag) | Primitive lattice quotients, log determinant changes and equal-count exterior compression in (2). |
| [Finding](#finding) | [Level comparisons](../../claims/Yin_C_G0926_v39.md#levels) | Both orders, (7)–(9), tie rule, returns at time one, both budgets and arbitrary subsets. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0926_v39.md#variation) | Prefix identities (10), ranges, kernels, cancellation, all cutoffs and the longest time. |
| [Finding](#finding) | [Gram trace](../../claims/Yin_C_G0926_v39.md#orthogonal) | Phase expansion, determinant, both signs of the log sum, averaging and conversion to angle costs for each direction. |
| [Finding](#finding) | [Rank descent](../../claims/Yin_C_G0926_v39.md#descent) | Implication (11), original integral-map estimate, smaller complement, cost and rank induction, rank one and equality cases. |
| [Finding](#finding) | [Attribution](../../claims/Yin_C_G0926_v39.md#sources) | Project proof inputs, earlier review scopes, volume conventions and projection singular values. |
| [Finding](#finding) | [Arithmetic and limits](../../claims/Yin_C_G0926_v39.md#scope) | Full column, rank loss, changing flags, separate splitting supply, exact negation and unrestricted alternatives. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Primitive lattices, slopes, degree zero, total expansion, normal case and (1)–(2) only. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity (3), quotient metric and volume, nesting, extremal bounds and primal and dual wedges. |
| [Finding](#finding) | [All cuts](../../claims/Yin_C_G0926_v1.md#crossings) | Common bases, unique maximizing exterior block, integral multiplier, orthogonal lifts and slope spread. |
| [Finding](#finding) | [Selection for v1](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Identification of the filtration and crossing arguments and the Grayson correction. |
| [Finding](#finding) | [C926 v27](../../claims/Yin_C_G0926_v27.md#statement) | Original reciprocal hypotheses for the comparison with the general volume argument. |
| [Finding](#finding) | [Integral norm](../../claims/Yin_C_G0926_v27.md#integrality) | Proof of (4) only, including a potentially nonsaturated image and the primitive kernel. |
| [Finding](#finding) | [Selection for v27](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Identification of the integral norm argument and its review. |
| [Finding](#finding) | [C926 v31](../../claims/Yin_C_G0926_v31.md#statement) | Location of the integral splitting question. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Definition for all integral idempotents on the ambient lattice. |
| [Finding](#finding) | [Graph calculation](../../claims/Yin_C_G0926_v31.md#metric) | Orthogonal quotient, graph volume, (6), projection norm, zero and identity cases and singular values. |
| [Finding](#finding) | [Companion](../../claims/Yin_C_G0926_v31.md#companion) | Unit, normal metric, every positive power and nontrivial integral splitting. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0926_v31.md#window) | Exclusion of finite permuted rational decompositions by power irreducibility only. |
| [Finding](#finding) | [Uniform exclusion](../../claims/Yin_C_G0926_v31.md#scope) | Exact proposed implication, its negation and the separate supply requirement. |
| [Finding](#finding) | [Selection for v31](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Identification of the graph proof, companion scope and R1827. |
| [Finding](#finding) | [C926 v33](../../claims/Yin_C_G0926_v33.md#statement) | Ordered integral decomposition, orthogonal representatives and transported order only. |
| [Finding](#finding) | [Flag compression](../../claims/Yin_C_G0926_v33.md#transport) | Prefix quotient isomorphisms and exterior powers for equal source and target counts. |
| [Finding](#finding) | [Selection for v33](../../claims/Yin_C_G0926_v33.md#decision-ordered-quotient-obstruction) | Identification of the transport proof and R1828. |
| [Finding](#finding) | [C926 v35](../../claims/Yin_C_G0926_v35.md#statement) | Transfer coefficients, both product orders, integral families and tower (1)–(3) with the appropriate hypotheses. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_G0926_v35.md#induced) | Uniform bound in (4) for the phase operators under orthogonality. |
| [Finding](#finding) | [Transfer convention](../../claims/Yin_C_G0926_v35.md#origins) | Reciprocal variable, direct and internal blocks and the scope of the integral norm input. |
| [Finding](#finding) | [Mean expansion](../../claims/Yin_C_G0926_v35.md#transfer) | Orthogonal enlargement, compression, (7)–(9), determinant, circle zeros and removability. |
| [Finding](#finding) | [Algebraic criterion](../../claims/Yin_C_G0926_v35.md#criterion) | First threshold pair, common scalar value, norm bound, actual role of irreducibility and orthogonality. |
| [Finding](#finding) | [Inverse product](../../claims/Yin_C_G0926_v35.md#inverse) | Reciprocal variable, reality, contraction and distinct-index estimates (10)–(12). |
| [Finding](#finding) | [Coefficient induction](../../claims/Yin_C_G0926_v35.md#induction) | Both product orders, first threshold in (13), separate germs, triple products, finite support and integral inverse. |
| [Finding](#finding) | [Integral levels](../../claims/Yin_C_G0926_v35.md#tower) | Residual, invariant span, recovery by lowest level and full lattice directness. |
| [Finding](#finding) | [Return determinant](../../claims/Yin_C_G0926_v35.md#determinant) | Distinction between the reversed characteristic polynomial and the transfer determinant used for the mean estimate. |
| [Finding](#finding) | [Phase and Gram operators](../../claims/Yin_C_G0926_v35.md#expansion) | Circle averaging for the phase bound and the Gram identity in the original metric. |
| [Finding](#finding) | [Selection for v35](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Identification of the coefficient criterion, integral levels, metric argument and R1834. |
| [Finding](#finding) | [C926 v36](../../claims/Yin_C_G0926_v36.md#statement) | Algebraic versus orthogonal coordinates, induced metric and exact multiplier cost. |
| [Finding](#finding) | [Oblique tower](../../claims/Yin_C_G0926_v36.md#lattice) | Angle inequalities (2), irreducible threshold, polynomiality, both resolutions, integral levels in (3) and inverse. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0926_v36.md#enlargement) | Auxiliary coordinates, holomorphic extension, telescoping and the integrated bound (5). |
| [Finding](#finding) | [Feedback](../../claims/Yin_C_G0926_v36.md#feedback) | Signs of both graph components, local inversion and adjugate formula (6). |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v36.md#rows) | Unitary rows, row replacement, singular cases and both losses in (7). |
| [Finding](#finding) | [Scalar normalization](../../claims/Yin_C_G0926_v36.md#multiplier) | Trace removal, convergence, mean bound, zero angle and exact constant for both multipliers. |
| [Finding](#finding) | [Oblique application](../../claims/Yin_C_G0926_v36.md#criterion) | Projection bounds, slope input, extension of integral maps and the first threshold pair in v35 at every descent. |
| [Finding](#finding) | [Analytic sources](../../claims/Yin_C_G0926_v36.md#sources) | Block conventions, attribution of the row estimate and analytic arguments, and qualifications on Fourier references. |
| [Finding](#finding) | [Scope of oblique input](../../claims/Yin_C_G0926_v36.md#scope) | Companion data, uniform exclusion and separate supply as context only. |
| [Finding](#finding) | [Selection for v36](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Identification of the oblique criterion, lattice conclusion and R1835. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and definition of reciprocity only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Independent paired coefficients and middle coefficient, rational affine rank and denominator detection by the full column. |
| [Finding](#finding) | [Selection for C910](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the observation statement and its review only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected active Task. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and unrestricted alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities, leading coefficient, unrestricted domain and both completion criteria. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement and the question about successive costs. |
| [Finding](#finding) | [Lattice route](../../strategies/Yin_S_G0016.md#threshold) | Original action versus induced return map as route context only. |
| [Finding](#finding) | [Grayson edition](../literature/Gra84/readme.md#edition) | Journal scan and printed to PDF page correspondence. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean lattice conventions, quotient metric, slope sign and semistability. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index for arbitrary subgroups in Lemma 1.15. |
| [Finding](#finding) | [Grayson scan](../../literature/pdf/Gra84.pdf#page=7) | Printed pp. 605–610, Lemma 1.8, slope, lower polygon, filtration and semistability conventions. |
| [Finding](#finding) | [Submodularity](../../literature/pdf/Gra84.pdf#page=9) | Printed p. 607, direction of Theorem 1.12 for the volume comparison. |
| [Finding](#finding) | [Finite-to-one assignment](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, Lemma 1.15 in the scan identified by the source recheck. |
| [Finding](#finding) | [FH24 edition](../../literature/pdf/FH24.pdf#page=1) | arXiv 2403.05214v1 and its idempotent block convention on pp. 1–2. |
| [Finding](#finding) | [FH24 blocks](../../literature/pdf/FH24.pdf#page=3) | Lemma 2.2 and Theorem 2.3, pp. 3–4, positive singular values and remaining unit values. |
| [Finding](#finding) | [Taylor flags](../../literature/pdf/Tay92--april2021.pdf#page=36) | April 2021 edition, pp. 28–29, frames and maximal flags. |
| [Finding](#finding) | [Common apartment](../../literature/pdf/Tay92--april2021.pdf#page=38) | Theorem 5.2 on p. 30 as attribution for common flag bases. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | One-variable Jensen formula and integrable circle zeros only. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, single-root formula for both determinant polynomials in v35 (9). |
| [Finding](#finding) | [Maximum principle](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52, pp. 88–89, holomorphic scalar elements on the disk. |
| [Finding](#finding) | [Julia operator](../../literature/pdf/Rob18.pdf#page=1) | Theorem 0, scalar rotation in v36 with the prescribed auxiliary output. |
| [Finding](#finding) | [Halmos dilation](../../literature/pdf/Rob18.pdf#page=2) | Theorem 2, singular vector blocks in the orthogonal enlargement of v35. |
| [Finding](#finding) | [Transfer notation](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Section 2.1, (2.1)–(2.2), block order and reciprocal variable only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent filtration and crossing checks compared with the current proof, without assuming matching bytes. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding interpretation of Lemma 1.15 in the retained scan only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation basis, combined rank and full-rank recovery. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent coverage of the quotient proof of v27 (4) only. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent coverage of graph volume, projection singular values and scope of uniform exclusion. |
| [Finding](#finding) | [R1828](Yin_R_G1828_v1.md#finding) | Independent coverage of the triangular compression and identification of the present v1 text. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent coverage of the separate coefficient criterion, integral levels, orthogonal transfer and phase estimates in v35. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Independent coverage of the oblique multiplier, integral criterion, inverse and limits of the Fourier references in v36. |
| [Finding](#finding) | [R1837](Yin_R_G1837_v1.md#finding) | Comparison of source and digest checks for v1 and v35 only. |
