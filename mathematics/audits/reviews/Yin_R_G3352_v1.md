---
author: Yin
---

# Independent review of simultaneous pivots for overlapping power intervals

## Finding

At 2027-01-01T15:33 UTC I found no mathematical gap in the full argument of [C1031 v2](../../claims/Yin_C_G1031_v2.md#statement) at its stated scope.
The loss estimate (2) and the dyadic bound (4) hold without a global spectral inequality.
The first inequality of (3) and its general positivity consequences use the stated rational hypothesis.
The diagonal estimate in (3) is elementary.
These conclusions concern tests on hypothetical shrinking records and give no Task verdict.

I reviewed the entire working file for Sheng Yin as a separate Codex agent in a fresh context with no role in proof development or repair.
Its SHA-256 was `FD3CFFC5C521693D6FD443ABD92D3EAFC9D1CEA4D0861100834C771B7083F741`.
I formed my initial findings from the candidate, the mathematical portions of its inputs and the local spectral definitions with assessment histories withheld.
I then checked the relevant fixed decisions, their review evidence, the source inspections and the cited norm descent following the assessment history in C231 v1.
I received no proof discussion or author defense.

### Records and spectral data

The normalization agrees with Den09 v1 and the centered Jensen formula in Hay59.
Removing the monomial at zero preserves the circle mean, and a boundary zero has an integrable logarithm and contributes zero to the correction.
The total logarithm includes the leading coefficient and every multiplicity.
At multiplicative measure at most two, the coefficient bounds give finiteness in each bounded degree.
Strict decrease excludes removable zero roots and proper positive-measure factors.
On the shrinking tail the extreme coefficients have modulus one, and the monic irreducible minimum meets the strict Smy71 threshold since $\exp\mu$ tends to one and the root is neither zero nor one.
The root is a nontorsion unit with absolute height $h=\mu/d$.

For $K=\mathbb Q(\alpha)$ and $L'=\mathbb Q(\alpha^n)$, extensions of each embedding of $L'$ give a common modulus on $\alpha$.
Taking the product in each fiber gives $\mu=[L':\mathbb Q(\gamma)]m(\gamma)$ for $\gamma=N_{K/L'}\alpha$.
A proper subfield would therefore give a smaller-degree competitor of positive measure at most $\mu$, including equality.
Every signed power of either orientation generates $K$, and distinct labels have disjoint orbits by their heights $nh$.
Each line receives at most $R/d$.

If every complex conjugation fixed a mark, $K$ would be totally real.
The unit gives mean absolute logarithmic radius $2h$.
For real conjugates with $t_i=\log|\alpha_i|$, the estimate $|\alpha_i^2-1|\le 2|t_i|e^{2|t_i|}$ and the arithmetic and geometric mean inequality bound the normalized log norm of $\alpha^2-1$ by $\log(4h)+4h<0$ eventually.
This contradicts its nonzero integral norm.
Thus the reflection sign is positive also within each interval.
The identity metric gives $h_{I_2}(P_n)\ge(\log 2)/2$ by averaging $1+|x_n|^2\ge 2|x_n|$ over embeddings and using the unit product.

I checked the 14 December 2026 Ope26w PDF on pages 7–11, including the printed displays on pages 8–10.
Its SHA-256 was `CEB103A5340739235684658F612F1EEEBAE88FFA1BA492C72710CF0FD58598B1`.
I accept the stated Fontaine ring properties at the cited scope and checked the relevant elimination and interchange steps of Lemma 2.2.
For the power marks a product of earlier kernel generators times $e_1$ always supplies a nonzero next reading.
Dividing the other basis outputs by one of minimum valuation gives integral ratios.
Surjectivity of evaluation lifts those ratios for column subtraction, and multiplying the remaining nonvanishing column by the kernel generator gives a basis together with the cleared columns.
The increments in the two orders agree because truncation at the contact in (2.5) gives the same weighted valuation of each minor at both slots in (2.6).
I use order independence only for the weighted sum, as stated in the printed lemma.
An individual pivot can change when another slot is read first.
At zero shift the unimodular flag gives $\mathcal A^2$, and the order-one quotient is $\mathbb C_p$, so the representative $X_i$ has precisely the required image.
The substitution $z=p^{s_i}u$ gives $dR(z)=p^{-s_i}dR(u)$ and charges $t_i$ once per earlier slot.
The weights over each prime sum to one.
A lone slot has zero pivot, so compact support away from zero leaves only finitely many contributing primes.

### Simultaneous replacement and pairing

In the tilt the reduction of $Q_i$ has valuation $\sum_{j>i}t_j<t_i$, strictly even for a consecutive finite dyadic tail.
It divides the reduction of $p-\xi_{s_i}$.
Lifting that quotient gives (7), and any later evaluation of $U_i$ has valuation zero by (2.5).
The unit criterion therefore gives one invertible multiplier for the whole tuple of later evaluations.
Multiplication by its inverse works simultaneously on all components and commutes with the existing common factor.

By (8), for each test column there exists a representative in the actual kernel agreeing in both coordinates throughout the remaining tuple.
A current zero puts that representative in the next kernel with all later coordinates preserved.
This justifies applying (7) after imposing a zero.
A nonzero test bounds the minimum from above.
In (5) Frobenius acts by powering on the multiplicative lift of $\alpha$ and fixes the integer signs even at two.
Nontorsion makes equality or opposition of lifts possible only at equal signed normalized exponents.
Consequently the same decisions work at every place over $p$.

All costs below omit the common contribution $bt_i+p^{-s_i}\nu_v(\theta_{s_i}\Delta)$.
On addition, $p^ke_1$ costs $kt_i$ and the vanishing columns yield $L_{k+1}(X)$ on the remaining tuple.
For $k=0$ the center is free.
For opposite lifts at two with equal $\rho$ and $k=1$, the change in $v_C$ is a multiple of $2e_1$, preserving $L_1$ when the new slot becomes center.
With $k\ge2$ in that dyadic case, $X-C=2U$ with $U=-C$ a unit.
The cost from $v_C$ is $t_i$.
The second column in the displayed cancellation has output $2^k-2^{k-1}U^{-1}2U=0$.
The first yields $2v_C$ later, so $2^{k-1}U^{-1}v_C$ can be added back to recover $2^ke_1$.
This gives $2L_{k-1}(C)$ without a difference factor.

In every other removal $v_C$ costs $p^{-s_i}\nu_v(\theta_{s_i}F_i)$ at the current slot, and we obtain $pv_C$ and $p^kv_X$ on the later tuple.
Since $k\ge1$, subtraction yields $p^kF_i e_1$ up to sign, and multiplication gives $pF_i v_C$.
These generate the required $pF_i L_{k-1}(C)$.
Removing a noncentral pending slot when possible keeps the center in the pending set.
Removing the sole pending slot leaves a full module up to the common factor.
The removed slot and the center always have equal $\rho$, including after a change of center.

The pending signs agree by the imposed condition on normalized absolute exponents.
At addition they pay exactly $k_lt_l$.
Opposite auxiliary signs at removal entail $d_l=0$.
Equal auxiliary signs save at least $t_l$ since the only removal with $d_l=1$ requires $k_l\ge2$.
Each earlier pair of opposite auxiliary signs contributes exactly one match at every later slot.
An equal-sign pair can cost at most one excess match per later slot, and its own saving strictly exceeds their total weight by (6).
Each saving pays for just its own pair, proving (10) with all accumulated errors included.

### Later evaluations and the arithmetic error

For each ordinary removal fix its original center $c$ and its paired slot $j$.
The factor $F_i$ remains fixed through every later replacement.
For every $l\ge i$, its second term has sign $\epsilon_{n_c}$ and exponent $p^{s_l}\rho_c=p^{s_l}\rho_j$.
This proves (11) even if $j$ had the other lift sign or $c$ subsequently left the pending set.
Equal exponents in a factor introduced at removal require opposite signs at an odd prime, since the equal-sign case adds a slot and both opposite dyadic cases avoid the factor.
The value is then twice a unit up to sign and has valuation zero.

Otherwise the quotient of the signed powers is $y=\epsilon_{n_i}\epsilon_{n_c}\alpha^e$ with $e\ne0$.
This is a nontorsion unit of height $|e|h$ independent of the place.
Thus every factor has a nonzero evaluation wherever used, and the valuation of the product adds exactly the earlier terms of $e_l$.
For $q=p^{s_l-s_j}$ the ratio of the two unsigned exponents is $(p^{s_j}u/n_j)/(p^{s_i}u/n_i)\le T$.
This gives $|e|\le(T+1)qn_j$ even for opposite orientations, while $p^{s_l}u\in qI_{n_j}\cap I_{n_l}$ gives $qn_j\le TN$.

In C345 v730 the consecutive-power determinant has modulus at most $\ell^{\ell/2}$ on the unit circle for auxiliary size $\ell\ge2$.
The polynomial degree $\ell(\ell^2-1)/6$ divided by $\ell(\ell-1)/2$ is $(\ell+1)/3$.
The disk and reversed-polynomial bounds and the product formula therefore give the bound $\log\ell/(\ell-1)+(\ell+1)h(y)/3$ by retaining the first cyclotomic factor with coefficient one.
The other deficits are nonnegative, and integrality of $1-y$ permits restricting the finite sum to $v\mid p$.
The infimum defining $\omega$ is nondecreasing because each of its affine functions is increasing.
This gives (12) with the full local weights and no extra prime logarithm.

For fixed $p,q,n$ and $z$, the half-open base range determines $u,s_l$ uniquely and $q$ then fixes $s_j$.
Each pending slot can be paired only once, even if several factors use the same center.
Consequently the charge occurs at most once at $z$ and integrates to at most $R'_n/q$ times the bound in (12), including overlaps within one original interval.
This proves the error estimate in the first part of (2) by subtracting (10) from the scalar sum.
For $0<x\le1$ the stated integer choice gives $\ell-1\ge x^{-2/3}$, $\ell\le3x^{-2/3}$ and $\ell+1\le4x^{-2/3}$.
Since $x^{1/3}\log(1/x)\le3$, division by $x^{1/3}$ gives at most $\log3+2+4/3<5$.
For $x>1$ the choice $\ell=2$ suffices.
Each prime power occurs once, so we can enlarge the sum to all positive integers through $Y=TN/n$.
Using $\sum_{q\le Y}q^{-2/3}\le3Y^{1/3}$ and $(T+1)nhY=Z$ gives at most $15Z^{1/3}+Z$ before multiplication by $R'_n$.

### Rational comparison and uniformity

The reciprocal cut uses the same relative position on every interval of the split component.
On an exact overlap the normalized positions coincide because the reciprocal intervals scale by the inverse label.
The signs thus meet (2) and the two masses are exactly $R/2$.
Real cut points are allowed in the finite interval partitions of Ope26w.
The orders are the two disjoint indicator functions on the coordinate lines, with total profile $|f|$.
The signed function enters the expanded quadratic forms.
The values of $f$ lie in $\{0,1,-1\}$, so no rescaling of the orders is needed.
The two rational lines have zero height and satisfy stability at equality.
The separate scalar columns give twice the rational gain as $2C^0(f_+)+2C^0(f_-)-C^0(a)=C^0(f)=C^0(a)-2W$.
Indeed each opposite-sign pair subtracts twice its scalar contact in $C^0(f)$.
Substitution of $\mathcal L\ge W-\mathcal E$ into $\sum_v n_vG_v=C^0(a)/2-\mathcal L$ gives (13) for the algebraic gains.

The printed difference sign is the product of the rational signs and reflection has its negative, including both diagonal blocks.
The first rational case of v1 gives $C^0(f)\le C(f)-D_+(f)$.
The identity for $1/(s+t)$ gives an integral of squares with absolute convergence by compact support away from zero.
After subdivision the diagonal terms agree and no pair from different original intervals can increase its coefficient above $1/2$.
Within a split interval the coefficient increases by one.
Integrating the touching pieces gives the binary entropy times $R'_n$, at most $R'_n\log2$.
Only one component is split, so the outer factor $1/2$ costs at most $b_0R_{\max}$.
Together with the height lower bound this proves the first part of (3).

On a reciprocal square the integral of $s+t$ is $(R'_n)^2(l_n+h_n)$.
Cauchy–Schwarz gives the stated reciprocal integral lower bound, and $R'_n/(l_n+h_n)=(T-1)/(T+1)$.
The coefficient for half the reflection form is $1/8$.
In the first positivity regime $Z\to0$ and this diagonal term divided by $R$ stays positive uniformly.
In the second the component term divided by $R$ stays positive uniformly.
The stated estimates alone give no uniform comparison of the error with both terms when $T\to1$ and $R_{\max}/R\to1$.

### Dyadic example and monotonicity

For $X=2N$ the contact at $q\le X$ has reciprocal length $1/q-1/X$.
The difference between $\log(X!)/X$ and the scalar sum lies between zero and $X^{-1}\sum_{q\le X}\Lambda(q)$ by the floor identity.
The central binomial coefficients bound the latter by $2\log2$ after dyadic summation, giving (14) with the integral lower bound for $\log(X!)$.
Only contacts at two are exact and they total at most $\log2$, so the mismatched sum diverges even after division by $R\to1$.
At odd primes the parity signs capture every first-power contact, while higher powers cost at most $\sum_p\log p/(p(p-1))$.
The constant signs at two obey the exact-overlap requirement.
Thus $C^0(a)-W\le B_*$ with an absolute constant, since $\sum_{m\ge2}\log m/(m(m-1))$ converges.

For $h\le1$ the labels through $N_*$ form a frequency prefix with unchanged readings at every base point.
Using increasing slots for both profiles preserves each earlier kernel and pivot.
For an appended slot the product of the earlier $\xi_{s_j}$ times $e_1$ has nonzero output with weighted valuation $(i-1)t_i$ by (2.5), exactly the scalar increment.
This includes the empty prefix by the empty product.
Hence every increment of scalar contact minus the weighted pivot is nonnegative.
Integration and the normalized sum above each prime give $\mathcal L\ge\mathcal L_*$.

The prefix has $Z_*\le6$ and mass at most one.
Using (2) there and (14) on both supports gives the lower bound in (4) since $2N_*\ge\min(N,h^{-1})$ and $C_P(a)/2\ge-\Gamma_0/4$.
The resulting subtracted constant is at most $\Gamma_0/4+1+(5/2)\log2+B_*+15\cdot6^{1/3}+6$.
The logarithmic main term is the minimum of $\tfrac12\log N$ and $\tfrac12\log(1/(Nh^2))$.
Both diverge when $N\to\infty$ and $Nh^2\to0$.

### Evidence and limits

The selected decisions in C1031 v1, C933 v35, C231 v1 and C345 v730 cover the interfaces checked here.
The v1 mathematical text through its last sentence with a terminal line feed matches the hash in R3346 and R3347.
I checked the relevant earlier findings only for their recorded inputs.
I found the source evidence adequate for these uses.
I used the cited inspections for Jensen's formula, height conventions and the reciprocity threshold without repeating whole-source reviews.
I checked the statement and local calculus of Ope26w at the passages above.
Its global proof through Parts II–IV remains outside this review.
The argument requires no global comparison on the algebraic marks, no weighted rational test and no higher-order reading.
It gives no extension to optimized flags or metrics.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1031_v2.md#statement) | I checked all sign choices, the uniform estimates (2)–(4) and both positivity regimes. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1031_v2.md#origin) | I checked the comparison with the earlier first-order estimates. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G1031_v2.md#data) | I checked the record class, normalization, marked intervals, forms and rational hypothesis. |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_G1031_v2.md#columns) | I checked the lifts, valuations and simultaneous congruence (5)–(7). |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G1031_v2.md#pairing) | I checked (8) under addition, both dyadic cases and ordinary removal. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G1031_v2.md#count) | I checked (9)–(10) with disjoint savings and the full error at each slot. |
| [Finding](#finding) | [Later evaluations](../../claims/Yin_C_G1031_v2.md#errors) | I checked every later sign and exponent in (11), the norm bound (12), injectivity and the constants in (2). |
| [Finding](#finding) | [Balance](../../claims/Yin_C_G1031_v2.md#balance) | I checked the comparator domain, signs, subdivision cost, (13) and both estimates in (3). |
| [Finding](#finding) | [Dyadic chain](../../claims/Yin_C_G1031_v2.md#dyadic) | I checked (14), mismatches, parity, prefix monotonicity and the absolute constant in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1031_v2.md#scope) | I checked the relative sizes of the two lower bounds and the limits of the test. |
| [Finding](#finding) | [Earlier chains](../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | I checked the common annihilating column in the compatible first-order example as context. |
| [Finding](#finding) | [C1031 v1 decision](../../claims/Yin_C_G1031_v1.md#decision-conditional-interval-comparison) | I checked the selected scope of the earlier conditional proof. |
| [Finding](#finding) | [C1031 v1 definitions](../../claims/Yin_C_G1031_v1.md#input) | I checked (1), the unshifted lattice and the first rational class. |
| [Finding](#finding) | [C1031 v1 statement](../../claims/Yin_C_G1031_v1.md#statement) | I checked the mismatch definition and the comparison with the earlier (3). |
| [Finding](#finding) | [C1031 v1 signs](../../claims/Yin_C_G1031_v1.md#signs) | I checked (9) for the balanced indicator parts and the positive reflection form. |
| [Finding](#finding) | [C1031 v1 powers](../../claims/Yin_C_G1031_v1.md#marks) | I checked the orbit sizes, exclusion of total reality and stability. |
| [Finding](#finding) | [C1031 v1 finite sum](../../claims/Yin_C_G1031_v1.md#sum) | I checked (20) for every signed nontorsion unit used here. |
| [Finding](#finding) | [C1031 v1 limits](../../claims/Yin_C_G1031_v1.md#limits) | I checked the distinction between aligned powers and the other tests. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) over all integer competitors, the threshold and preservation of degree. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm product and the exact multiplicity in (17)–(19) used by C933. |
| [Finding](#finding) | [C345 v730](../../claims/Yin_C_G0345_v730.md#statement) | I checked (1) with the complete finite-place sum over the chosen field. |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the degree, determinant, product formula and coefficient of the first factor. |
| [Finding](#finding) | [Ope26w edition](../literature/Ope26w/readme.md#edition) | I matched the local preprint title, date and pagination. |
| [Finding](#finding) | [Ope26w definitions](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the local data, weighted pivot sum, stability and signed forms against the source. |
| [Finding](#finding) | [Ope26w scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the boundary between the inspected local lemma and the assumed global input. |
| [Finding](#finding) | [Ope26w p. 7](../../literature/pdf/Ope26w.pdf#page=7) | I checked the heights, finite place weights, step profiles and allowed equality in stability. |
| [Finding](#finding) | [Ope26w p. 8](../../literature/pdf/Ope26w.pdf#page=8) | I checked the ring, the primitive row, the order-one quotient and (2.1)–(2.2). |
| [Finding](#finding) | [Ope26w p. 9](../../literature/pdf/Ope26w.pdf#page=9) | I checked (2.3)–(2.4), the statement of Theorem 2.1 and the touching-interval identity. |
| [Finding](#finding) | [Ope26w p. 10](../../literature/pdf/Ope26w.pdf#page=10) | I checked unit detection, (2.5), elimination and the exchange formula in Lemma 2.2. |
| [Finding](#finding) | [Ope26w p. 11](../../literature/pdf/Ope26w.pdf#page=11) | I checked the symmetry of the truncated increments and the scalar calculation. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula after removal of zero roots and the treatment of circle zeros. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute logarithmic height and normalized local weights. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention and division by degree. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used by C933 for the record tail. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and applicability of the reciprocity theorem. |
| [Finding](#finding) | [R3346](Yin_R_G3346_v1.md#finding) | I checked the prior coverage of v1 for the signed test, power marks and finite norm estimate. |
| [Finding](#finding) | [R3347](Yin_R_G3347_v1.md#finding) | I checked the prior coverage of v1 for the conditional scope, scalar subtraction and height conventions. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of C933 v35 for strict records and degree descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review of the C231 v1 norm multiplicity used in the record argument. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I checked the independent coverage of C345 v730 for (1) and the first cyclotomic factor. |
