---
author: Yin
---

# Independent review of the determinant with separately marked return times

<a id="finding"></a>
## Whole-proof finding for C926 v37

At 2026-12-15T09:22 UTC I found the [fixed claim](../../claims/Yin_C_G0926_v37.md#statement) mathematically supported throughout its stated scope.
I verified the working-file SHA-256 `F60A17EE074F6747E21EC67E9DF87CF0B627EFB29EAE4986B142243D0FEE659C` before inspection.
This finding covers lines 1–428 before any decision append.
The independent variables, deletion identities and support restrictions hold for \(h\mu\le1/800\).
The level projections, endpoint identity, expansion bound and simultaneous commutation hold for \(h\mu\le1/100\).
I make no Claim or Task decision.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
I received the fixed input and requested checks without a prior verdict on it.
I read the local rules, contracts, selected decision and allocation, then the candidate, the necessary mathematical passages and the cited preprints.
The texts identify earlier reviews.
I formed my own first findings before reading the dependency assessments and review findings, then compared their bindings and checked the supporting source passages.
There was no project erratum file.

### The first application and the lattice norm

The degree of \(\lambda^{ha}\) is \(d\) for each \(a\ge1\), so its minimal polynomial exhausts the characteristic polynomial of \(U^a\).
Inversion preserves the degree.
Normality gives singular values equal to the conjugate moduli raised to \(h\), with multiplicity.
Thus the total expansion is \(h\mu\) and unimodularity gives the same value for the inverse.
Both summands of the orthogonal integral splitting are nonzero.

I checked the slope estimate of v1 on the current text.
Discreteness of the exterior lattice gives attained volume minima at fixed rank, and saturation gives primitive minimizers.
The volume inequality for sum and intersection makes the minimizers at successive strict supporting slopes nested.
The extreme slopes bound sublattice log volumes from below and primitive quotient log volumes from above, after multiplication by rank.
In the two flag bases the positive increases of the permutation entries count each cut with its crossing rank.
Taking exactly the increasing entries uniquely maximizes the increase in that exterior degree.
Upper triangular factors cannot raise weight, so only diagonal blocks act at equality.
The resulting rank-one block has decomposable primal and dual factors on the graded pieces.
Its integral entries in adapted lifts leave an integer of absolute value at least one after primitive generators are taken on the factor lines.
Orthogonal lifts preserve the block, so semistability of the pieces and the dual quotient bound give norm at least the exponential of the sum of increases.
This proves the required bound even with coincident weights of different exterior components.
Each proper cut is crossed by irreducibility, giving slope spread at most \(\eta\), also for a single slope.

For a nonzero integral map of rank \(a\) the kernel is primitive and the image need not be saturated.
The induced map from the orthogonal quotient to the image has absolute determinant at most the \(a\)-th power of the original norm.
The volume ratio is at least \(e^{-a\eta}\), hence the norm is at least \(e^{-\eta}\).
This use of v27, (4), requires neither reciprocity nor a power basis.

I checked both uses of the coefficient criterion of v35.
The singular vector dilation has inverse norm at most one, the same internal block and absolute determinant \(e^{\mathcal E(U)}\) for the operator under consideration.
The internal squared norms cancel on the circle, so the extended transfer has all singular values at least one.
The modulus of its determinant bounds every exterior norm of the compressed transfer.
In v35, (9), the monic numerator has roots in the closed disk and mean log modulus zero, while the denominator has constant term of modulus one and nonnegative mean log modulus.
The logarithmic singularities at circle zeros are integrable.
The internal block of the inverse dilation is contractive, so the multiplier denominator has no interior zero.
Its numerator clears the transfer poles by the adjugate formula, and boundedness on the punctured circle excludes boundary poles.
Off the exceptional points on the circle, the modulus of the multiplier is the reciprocal of the absolute determinant of the extended transfer by v35, (9).
The maximum principle gives the required analytic contractions with real coefficients.

For the two directions the rational inverse relation uses reciprocal arguments because the inverse takes internal input \(y\) to internal output \(zy\).
With common scalar constant \(c\) and \(b=1-c^2\le1/50\), each scalar tail has squared coefficient norm at most \(b\).
The mean real part of the product of one multiplier with the conjugate of the other is therefore at least \(c^2-b=1-2b\).
The integrated squared difference in v35, (11), is at most \(4b\) on unit vectors.
The stacked coefficient column is contractive, so centering its product with its adjoint at \(I/2\) bounds the off-diagonal block by \(1/2\).
In the convolution induction only earlier diagonal products survive, bounded by \((1-2b)^{-1}\).
At unequal indices at most one earlier term uses a constant scalar coefficient.
The resulting bound in v35, (13), is at most \((0.784+0.162/0.96)/0.98<0.973\) in each order.
This is strictly below \(0.99\), including at the threshold.
The products at unequal indices thus vanish by integrality.
For fixed \(j\), the germs \(S(z)T_j=z^jS_jT_j\) at zero and \(T(1/z)S_j=z^{-j}T_jS_j\) at infinity extend rationally before combination.
They give both triple products, then finite support by disjoint idempotent ranges and both identity sums by the rational inverse relation.

For \(U\), orthogonal extension by zero gives \(\gamma\ge e^{-\eta}>0.99\), and the multipliers have common constant \(e^{-\eta}\ge e^{-1/100}\).
Irreducibility kills the residual after a first return because its forward span would lie in \(K\).
The resulting invariant span of the levels is all of \(V\).
At the lowest remaining level \(k\), applying \(EU^{-k}\) kills the higher ones and the \(P_i\) isolate integral coordinates.
Thus (6) is an equality of lattices, with \(L_i=L\cap W_i\).
The relations \(T_iB=P_i\) and \(BP_i=S_i\) give the asserted inverse and conjugation formulas.
The positive levels fill \(K\), so the internal compression is nilpotent and block elimination gives (1) with exponent \(i+1\).
Counting levels gives \(d=\sum_i t_i r_i\).
A common divisor \(a>1\) of the times would rotate a nonzero root of the reversed determinant to a distinct root with the same \(a\)-th power, contradicting separability for \(U^a\).
A single time would then be one and leave \(K=0\).

### The second application with arbitrary chain lengths

The circle averages in v35 bound the expansions of \(\sum_i w^iP_i\) and \(B\) by \(2\eta\) and \(3\eta\), respectively.
The former has determinant of modulus one, so its absolute log singular values sum to at most \(4\eta\).
Averaging its squared modulus gives \(G\) with spectrum in \([e^{-4\eta},e^{4\eta}]\) and \(\|G-I\|_1\le8e^{4\eta}\eta\).
The logarithm on this interval costs at most \(e^{4\eta}\) in the scalar difference estimate.
The two half-power expansions therefore sum to at most \(4e^{8\eta}\eta\), and \(3+4e^{8\eta}<8\) in this range.

The extension of an endomorphism of \(L_i\) by zero is integral by (6).
Its first extension preserves the norm in the \(G\)-metric and its second preserves the original norm on \(R\).
The change of norm on \(R\) costs at most \(e^{4\eta}\), giving \(\gamma\ge e^{-5\eta}>0.99\) for \(\eta\le1/800\).
The external lattice and this lower bound are independent of every \(m_j\).

In (11) separate orthogonal reorderings of input and output slots give \(B\) in the \(G\)-metric and identity shifts on the remaining copies.
The maps in both directions are integral, with equal expansion at most \(8\eta\le1/100\).
The external space is \(W_i\).
Each chain contributes exactly \(m_j\) internal factors of \(z\), one at its first slot and one for each of its \(m_j-1\) shifts.
The substitution gives \(bX_m(I-DX_m)^{-1}c\) in addition to the direct term.
Reversing the internal slots conjugates the inverse to the same construction with \(B^{-1}\), fixing the external slot even for chains of length one.
Thus both series have the required multipliers with the same constant at least \(e^{-1/100}\).
Only the coefficient conclusions of the criterion are used here.
Neither \(B\) nor the extended automorphism needs to be irreducible.

Expanding \(X(DX)^n\) marks every intervening space once per visit.
The blocks of both maps on the integral direct sum give integral coefficients, each summing all orders with the specified counts.
For a chosen pair the remainder after division by \(C\) is at most \(Nb_0^{q-1}<C\) through degree \(N\).
The quotient gives that degree and the digits recover every count.
All higher degrees start at or beyond \(C(N+1)\), so they cannot interfere even for infinite formal series.
This works for \(N=0\) and for one other space.
Thus both orders of the unequal products and both equal-index triple identities hold coefficientwise.
Whenever either coefficient survives, \(V_\alpha U_\alpha\) is a nonzero idempotent.
Applying these mutually annihilating idempotents to any finite relation proves directness and bounds the common support by \(r_i\).
Choosing \(N\) above all surviving degrees now transfers both complete univariate identity sums to (10).
The denominators are units at zero, so polynomiality of the expansions gives polynomiality of the rational functions.

### Deletion, nilpotence and both ends of the support

The \(r_i\) columns of \(B\) indexed by \(W_i\) carry \(x_i\).
The full-column term (12) is nonzero and uniquely attains weighted degree \(d\).
Weighted degrees add in a product over \(\mathbb Q\), and specialization preserves the total degree \(d\) measured with these weights.
Each factor therefore attains its own weighted degree after specialization.
No nonconstant factor can disappear, and reversal preserves irreducibility because the constant term of the characteristic polynomial is nonzero.
This proves irreducibility of \(F\).

The Schur complement of \(I_Y-DX\) is \(I_{W_i}-x_i(a+bX(I_Y-DX)^{-1}c)\).
Polynomiality from the second application makes this a factorization over the polynomial ring.
The second determinant depends on \(x_i\) by (12), so irreducibility forces the first to be a unit with value one at zero.
This proves (2) for each deletion.
On every proper subset, including the empty one, scaling all retained variables by \(z\) gives the reversed characteristic determinant one for every complex combination.
Its characteristic polynomial is therefore \(X^r\), giving nilpotence.
Conversely nilpotence gives value one at every point of each deleted complex coordinate hyperplane, hence the polynomial identities.
The argument does not establish that all sufficiently long ordered products from the subset vanish.

The inverse has the same index set, with \(T_i=P_i B^{-1}\) and input projections \(Q_i\).
All hypotheses recur for \(U^{-1}\), so deletion holds for \(F_-\) independently.
The inverse of \(BX_R\) is \(X_R^{-1}B^{-1}=\sum_i x_i^{-1}T_i\), and \(\det(-BX_R)=(-1)^r\det(B)\prod_i x_i^{r_i}\).
These give the sign and complementary exponents in (14).
Deletion in both directions confines every term except the two extremes to \(1\le n_i\le r_i-1\).
Specialization may cancel contributions but cannot create another exponent.
With \(d\ge2\), absence of an intermediate coefficient would give a polynomial in \(z^d\), excluded by the rotation argument.
Thus every \(r_i\ge2\), and summing \(t_i\le t_i n_i\le t_i(r_i-1)\) gives the interval \([s,d-s]\) in (4).
Equality \(d=2s\) would allow only the middle exponent \(s\) and again give a polynomial in \(z^s\), with \(s>1\).
Odd reciprocal degree would force the root \(-1\), so the strict inequality gives \(d\ge2s+2\) in the reciprocal case.

### Intermediate projections and simultaneous commutation

Only a nonterminal level can feed a positive level, and terminal levels feed \(R\) by \(B\).
Thus \(C_{i,k}U=C_{i,k-1}\) for \(1\le k<t_i\) and \(C_{i,0}=\widehat P_i\).
Consequently \(C_{i,k}=\widehat P_i U^{-k}\), and \(U^k C_{i,k}=\Pi_{i,k}\) is the coordinate projection for every \(0\le k<t_i\).
Applying \(P_iB^{-1}\) to \(EU=B\sum_j C_{j,t_j-1}\) isolates \(C_{i,t_i-1}\).
Right composition with \(U^{-1}\) gives (15) on all of \(V\), including \(t_i=1\).
It kills every positive input level even if a backward path visits \(R\) earlier.
On \(W_\ell\) it gives \(P_iB^{-1}|_{W_\ell}\).
The image lies in \(W_i\), so left composition with \(U^{t_i}\) gives \(BP_iB^{-1}E=\widehat Q_i\).

The initial reflection restricts to an isometry in the \(G\)-metric on \(R\) and to \(-I\) on \(K\).
Since \(R\perp K\) in the original metric, its total expansion there costs at most the two half-power expansions of \(G\).
The terminal estimate uses the inverse's own Gram operator.
Normality makes the positive and orthogonal polar factors commute.
After orthogonal conjugation the intervening reflections become \(Y_k=H^kJ_iH^{-k}\).
The identity \(Y_{k-1}^*Y_{k+1}=H Y_k^*Y_k H^{-1}\) survives in every exterior degree.
The spectral radius on the right is the squared exterior norm at \(k\), bounded by the product of the neighboring norms on the left.
The logarithms have nondecreasing first differences, so the endpoint bounds control the entire segment, including degree zero and segments with no interior integer.
Taking the maximum over exterior degrees gives \(\mathcal E(2\Pi_{i,k}-I)\le4e^{8\eta}\eta\) without a factor depending on \(t_i\).

All the indicated projections preserve the same \(L\) in the same original metric.
For any two of them the commutator is one quarter of that of their reflections.
Its norm is at most \(\tfrac12 e^{2\epsilon}<e^{-1/100}\le e^{-\mu}\) since \(\epsilon=4e^{0.08}/100<1/20\) and an admissible power forces \(\mu\le1/100\).
The nonzero integral norm bound for \(A\) itself proves pairwise commutation even between different admissible powers.
This uses no common changed metric and gives no uniform commutation conclusion for arbitrary conjugates.

### Source completeness and prior coverage

I found the substantive source identifications adequate at the checked uses.
AR14 v2 describes the bounded-degree base substitution.
The extra shift excluding an infinite tail is justified in v37.
In BL16 v3, Theorem 1.2, \(p=\alpha=1\) and the symmetric operator norm apply to the positive definite exterior powers of \(H,H^{-1}\) and the exterior power of \(J_i\).
The norm of the absolute value equals the original operator norm.
Both calculations have direct proofs here.
BGVW14 v1, Example 3.1, gives the two indicated returns on a unitary three-cycle, of zero expansion and characteristic polynomial \(X^3-1\).
It is a comparison only.

For v35 I accept Smy08's single-root Jensen formula at statement and application depth, including circle roots.
I checked the realization convention in AJL16 at \(1/z\) and the contraction dilation in Rob18 against the local blocks.
Gra84 gives the slope conventions and finite fibres, and Tay92 gives a common basis after refinement to maximal flags.
The quantitative crossing estimate is proved locally.
I did not audit the external works in full.

The pre-assessment texts of C926 v35, v27, v31 and C910 v16 through lines 418, 464, 437 and 239 match the respective digests in R1834, R1807, R1827 and R1668.
Their relevant independent checks agree with the interfaces above.
The current v1 through line 381 does not reproduce the original R1491 digest.
I checked its needed mathematics directly and compared R1491 only at those steps.
Its source recheck supersedes the earlier caveat about Gra84, Lemma 1.15.
The retained scan matches the recheck digest and says finite-to-one.
None of these earlier findings covers the new marking or projection argument.

### Arithmetic and logical limits

The full integral action and inverse are used.
At \(h=1\) the determinant recovers the reversal of \(P\).
On the power order the last companion column contains all lower coefficients with a minus sign.
The disjoint paired directions and the middle coordinate on the even reciprocal space give rank \(d/2\) and expose a genuine denominator.
The support test alone does not retain those values.
The proof controls visit counts without separating their orders and supplies no uniform iteration bound beyond the second application.
It leaves exclusion of mixed return times open.

Failure of uniform exclusion in the orthogonal class means that for every \(\varepsilon>0\) there is an actual admissible normal lattice automorphism with the irreducibility and all-power degree hypotheses, a nontrivial orthogonal integral projection and \(0<\mu<\varepsilon\).
For the comparison in v31 the lattices are power orders and oblique projections are allowed, with both angle cost and positive measure tending to zero.
These are different domains.
Either genuine shrinking family would refute a uniform gap by its integer characteristic polynomials.
The structural restrictions give neither such a family nor a uniform exclusion or a supply of splittings on hypothetical shrinking families.
Neither alternative of the unrestricted Task follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v37.md#statement) | All hypotheses, indices, ranks, (1)–(4), visit counts and reciprocal refinement. |
| [Finding](#finding) | [Level statement](../../claims/Yin_C_G0926_v37.md#level-statement) | Original metric, level range, (5), larger threshold and cross-power commutation. |
| [Finding](#finding) | [First returns](../../claims/Yin_C_G0926_v37.md#inputs) | Degree under powers and inversion, (6)–(8), coprimality, metric and integral norm bounds. |
| [Finding](#finding) | [Marking](../../claims/Yin_C_G0926_v37.md#marking) | Both block series, visit interpretation, integral coefficients and all assertions of (9)–(10). |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G0926_v37.md#chains) | Integral automorphism (11), shifts, reverse transfer, common constant and criterion without irreducibility. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0926_v37.md#separation) | Low-degree recovery, arbitrary tail, both product orders, finiteness, polynomiality and identity sums. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0926_v37.md#deletion) | Full-column term, weighted specialization, irreducibility, (12)–(13) and both implications between (2) and (3). |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0926_v37.md#support) | Inverse deletion, (14), cancellation, both ends of (4), strict inequality and parity. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0926_v37.md#coordinates) | Coordinate recurrence, intermediate projections and (15) on all input levels, including time one. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0926_v37.md#bounds) | Endpoint metrics, polar factors, exterior interpolation, constants and simultaneous integral commutators. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0926_v37.md#sources) | Project inputs, two attributions and the comparison at their stated scopes. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v37.md#scope) | Full arithmetic observation, order of visits, iteration, exclusion, splitting existence and Task limits. |
| [Finding](#finding) | [C926 v35](../../claims/Yin_C_G0926_v35.md#statement) | Orthogonal hypotheses, splitting, transfer coefficients, (1)–(3) and both families of idempotents. |
| [Finding](#finding) | [Induced map](../../claims/Yin_C_G0926_v35.md#induced) | Expansion of the return map and reversed determinant (4)–(5). |
| [Finding](#finding) | [Transfer convention](../../claims/Yin_C_G0926_v35.md#origins) | Realization and integral-map references only. |
| [Finding](#finding) | [Scalar multipliers](../../claims/Yin_C_G0926_v35.md#transfer) | Dilation, compression, (7)–(9), means and analytic removal for both directions, including the chain extension. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0926_v35.md#criterion) | First threshold pair, external lattice norm and precise role of irreducibility. |
| [Finding](#finding) | [Inverse series](../../claims/Yin_C_G0926_v35.md#inverse) | Reciprocal arguments, products, integrated coefficient comparison and (10)–(12). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0926_v35.md#induction) | First constant in (13), both orders, triple products, finite support and both identity sums. |
| [Finding](#finding) | [Integral levels](../../claims/Yin_C_G0926_v35.md#tower) | Residual, invariant span, recovery of lattice coordinates and nilpotence for the original powers. |
| [Finding](#finding) | [Return determinant](../../claims/Yin_C_G0926_v35.md#determinant) | Elimination of the internal block and specialization with the step included. |
| [Finding](#finding) | [Return metric](../../claims/Yin_C_G0926_v35.md#expansion) | Unit circle bounds, Gram spectrum, trace norm and expansion in the new metric. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Slope conventions, total singular expansion, normal case and bound (1). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Minima, nesting, extreme slopes, primitive quotients and primal and dual decomposable wedges. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Flag bases, positive increases, unique integral block, orthogonal lifts and norm comparison. |
| [Finding](#finding) | [C926 v27](../../claims/Yin_C_G0926_v27.md#statement) | Original reciprocal companion hypotheses for comparison only. |
| [Finding](#finding) | [Integral maps](../../claims/Yin_C_G0926_v27.md#integrality) | Volume argument for (4) alone, including unsaturated images. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal convention and degree. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational directions and full rank of the companion column only. |
| [Finding](#finding) | [C926 v31](../../claims/Yin_C_G0926_v31.md#statement) | Splitting question for comparison. |
| [Finding](#finding) | [Angle](../../claims/Yin_C_G0926_v31.md#angle-cost) | Angle cost of an integral idempotent. |
| [Finding](#finding) | [Order](../../claims/Yin_C_G0926_v31.md#companion) | Power order, normal action and degree hypotheses for the comparison. |
| [Finding](#finding) | [Uniform rigidity](../../claims/Yin_C_G0926_v31.md#scope) | Exact negation, observation and separate need for splittings. |
| [Finding](#finding) | [AR14 v2](../../literature/pdf/AR14--arxiv-v2.pdf#page=1) | Section 1, pp. 1–2, bounded individual degrees and decoding by base digits. |
| [Finding](#finding) | [BL16 v3](../../literature/pdf/BL16--arxiv-v3.pdf#page=3) | Theorem 1.2, p. 3, fixed positive parameter one and exterior operator norms. |
| [Finding](#finding) | [BGVW14 v1](../../literature/pdf/BGVW14--arxiv-v1.pdf#page=14) | Example 3.1, pp. 14–15, monitored subspace and both return amplitudes. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Single-root mean, circle zeros and measure normalization. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) and the displayed Jensen formula for complex roots. |
| [Finding](#finding) | [Rob18 v1](../../literature/pdf/Rob18.pdf#page=2) | Theorem 2, the contraction dilation in v35. |
| [Finding](#finding) | [AJL16 v2](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Section 2.1, (2.1)–(2.2), block convention and reciprocal variable only. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Lattice conventions and filtration over the integers. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index in Lemma 1.15. |
| [Finding](#finding) | [Grayson scan](../../literature/pdf/Gra84.pdf#page=7) | Printed pp. 605–610, quotient metric, sign of slope, Theorem 1.12(ii), polygon and semistability. |
| [Finding](#finding) | [Grayson wording](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, Lemma 1.15 in the scan identified by R1491. |
| [Finding](#finding) | [Tay92](../../literature/pdf/Tay92--april2021.pdf#page=38) | April 2021 edition, pp. 28–30, chambers and Theorem 5.2 for the two flags. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent evidence for the v35 multipliers, coefficient criterion, levels, determinant and metric only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Comparison of the v1 slope and crossing arguments at their mathematical scope. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding interpretation of Grayson, Lemma 1.15. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent evidence for v27, (4), and the quotient argument. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence on exact observations and their rational rank. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent evidence on the companion and angle hypotheses and the quantifiers in v31. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, polynomial domain, quantifiers and comparison with both completion criteria. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation required on 15 December 2026. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Position of the return and splitting questions only. |
