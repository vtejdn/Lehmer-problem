---
author: Yin
---

# Independent review of exact return lengths and localized shifts

<a id="finding"></a>
## Coefficients, prescribed counts, signing cutoffs and inverse uncertainty

At 2026-12-29T21:57 UTC I found the full statement and argument of [C987 v5](../../claims/Yin_C_G0987_v5.md#statement) valid at their stated scope.
I checked the 385 lines before assessment, with SHA-256 C335E34B000E76F56D7C024BC02BC2F0098A5ECB5AD2EC2B2591BF3E1B608B56 on the supplied 22,108 bytes.
Changing only the final CRLF to LF gives SHA-256 5D63708CDBA72DD9764ADA9E984964285EA4C2FF74C01F35C305322952DCDFDC.
I worked as an isolated Codex reviewer for Sheng Yin outside development of the proof.
I formed and reported my initial findings from the candidate before checking the cited inputs, assessment decisions or earlier reviews.
I had read \(g\) as a positive block count and flagged the wording.
I verified that the text reviewed here makes precisely that positivity explicit and leaves the rest unchanged.
I received no development discussion or author defense.
This finding concerns an intermediate Claim and gives no Task completion judgment.

### The upper bound and the even coefficients

The character expansion has absolute majorant \(e^{|t||T|}\).
At each occurrence the same sign enters all \(b\) equations, and a fresh vector of \(b-1\) independent multipliers supplies exactly \(f(W)^{b-1}\) after conditioning on the signed word.
In the convexity argument each of the \(b\) vectors has the product law because the pairs are independent across coordinates.
The half-open antipodal construction separates values even at atom mass \(1/2\).
Subtracting the initial block row leaves the \(b-1\) separate nonzero multiplication maps, each invertible over \(\mathbb Q\).
The integral matrix therefore lifts every torus translation and gives product Haar probability without a determinant factor.
Jensen's inequality gives (3), with equality for \(b=1\) in the first comparison.
This argument works for arbitrary \(T\), including the empty set, without a size bound on the multipliers.
The coefficient upper bound at \(\tau=\max(1,k/(ba))\) is \(-ba\mathcal I_+(k/(ba))+bEa\) in logarithms.

For \(N=L+2H_*\ge d\), evaluation at all conjugates bounds the Gram determinant times the absolute discriminant by \(N^d e^{2(N-1)\mu}\).
The discriminant is a nonzero integer, the first \(d\) powers give the identity matrix and the inscribed cube in the transformed ball has side \(1/(2\sqrt d)\).
Thus the ellipsoid projects injectively and has the required volume since \(N=O(n)\).
Every integer power of the unit acts by a unimodular matrix, so its transpose preserves Haar probability.
The real representatives for all shifted subvectors can be combined before reducing modulo one.
Their norm bound is \((1+(b-1)B_*)/4\), independent of the number of atoms.
The resulting cosine loss is bounded, so raising the lower bound to power \(l\) costs \(O(l/L)\) in logarithms for large \(L\).
Evenness permits discarding the complement, including for \(l=0\) with the constant coefficient convention.
This proves (4) with the stated uniformity.

For \(k/a\) in a fixed compact subinterval of \((0,\infty)\) and fixed \(b\), the chosen \(L\) is comparable to \(n\).
Below \(ba\) the rounding changes \(b\mu L\) from \(k\) by less than \(b\mu\), and at or above \(ba\) the full window gives the required rate.
The factorial error, \(d\log(2n)\) and \(\mu H_*\) are all \(o(a)\).
Every even length admits a return by pairing opposite signs.
Conditioning on it is uniform for every \(t>0\), so the moment is \(C_b(k)/(b^k C_1(k))\).
This gives both rates in (2), including the first and second moments for \(b=2,3\) at \(k\sim a\).

### Simultaneous counts and detection

Condition (5) gives \(1/g=o(r^{20})\), \(g/a=o(r^{24})\), \(g/n=o(r^{24})\) and \(\mu L\sim a/g\gg d\).
It also implies v1 (3), since \(\log(2+a)=O(\log(2n))\) and \(\log(2+|\mathcal A|)=o(r^{20}g)\).
For \(n=d^9\), \(g=d^2\) and bounded \(H_*\), Voutier's bound gives \(gd\log(2n)/a=O(d^{-6}\log^4(3d))\).
All intervals have logarithmic family size \(O(\log n)\), so a sufficiently slow rate works.

Here \(p=k/(2a)\to1/2\), and one can choose \(\eta=o(r^{10})\) with \(\eta^2g\) dominating \(\log(2+|\mathcal A|)\).
Symmetrizing the Bernoulli variable gives the stated exponential bound even for fractional block weights.
Including \(I\) controls the adjustment to exactly \(m\) blocks.
The alteration and omitted tail cost \(O(\eta n+n/g+g)\) positions in each test, while the error in the total size is only \(O(n/g+g)\).
These give (7) and (8) separately.

The even allocation has \(l_i/(2\mu L)=1+o(r^{20})\) uniformly because the rounding costs \(O(g/a)\) in that ratio.
A global word uniquely identifies its interleaving by the disjoint blocks, also for repeated labels.
Imposing both equations separately on each block gives a lower bound for the global extra equation by independence of the masks.
After multiplication of the scalar coefficient by \(2^{l_i}\), both lower estimates have the same factorial and power terms, with volume costs \(\mu L\) and \(2\mu L\) respectively up to the stated errors.
Summed factorial and ellipsoid errors are \(o(r^{24}a)\), and the quadratic losses near the minimum of \(\mathcal I\) are \(o(r^{20}a)\).

For both full partition functions each label contributes a cosine or an average of cosines of absolute value at most one.
Increasing fields with \(h=z/4\) gives the upper tail \(e^{-z^2a/8}\), and differentiated products give the joint falling factorial bounds.
For \(q\ge2l\), a label of multiplicity \(j\) supplies \(\lfloor j/2\rfloor\ge(j-1)/2\) disjoint pairs when occupied.
Removing the \(2^l l!\) orientations and orders gives the claimed matching estimate.
At \(l=\lfloor r^{10}a/2\rfloor\) its exponential base tends to zero since \(\mu=o(r^{24})\).
The family and its complements cost \(o(r^{20}a)\) in logarithms.
On the fixed length, subtracting the complementary upper tail from \(k\) costs the discrepancy in (8), and replacing the center by \(\lambda\mu\#A\) costs at most \(r^{10}a+o(r^{10}a)\) by (7).
Hence the discarded weights are exponentially smaller than the block lower bounds by (9), proving (6) for the same collection for every law with the prescribed bounds.
The collection uses the scalar constraints alone.

The first detecting family contains \(T\).
For unknown endpoints the extra length of the covering cells is at most \(n/16+2g\), leaving the tested length at most \(9n/16+o(n)\).
This contradicts a count \(k-o(a)\) at \(k\sim a\).
The logarithmic cost \(32g\log2\) is \(o(r^{24}a)\), consistent with v1 (3) and outside the smaller budget in (5).

### Signing counts and the inverse experiment

For a fixed \(\rho>0\) the uniform \(o(k)\) exceptional positions cost only \(e^{o(k)}\) choices relative to \((\rho n)^k\), including the sum over exception counts.
The family size costs another \(e^{o(k)}\) since \(k\sim a\).
The scalar exponent is at most \(k(1+\log\rho+\sigma)+o(k)\).
Changing the intensity from \(3\mu\) to \(2\mu\) contributes \((2/3)^k\) to the second moment bound, so Cauchy–Schwarz gives (10) for either parity.
At \(\sigma=0\) the exponent is strictly negative for \(\rho<3/(2e)\).
For (6) any \(0\le\sigma<\log3-1\) allows a fixed \(\rho>1/2\) close enough to \(1/2\).
The family of interval unions has logarithmic cost \(O(g\log(2n))=o(a)\).
For v1's \(\mathcal H\) the shorter color has length \(o(a)\), and fixing its signing injects the longer signings into the combined ones.
The resulting upper bound \((\mathcal I(\lambda)+r^9)a=o(k)\) gives the claimed cutoff on that longer word.

For (11), below the lower threshold the unsigned lists and signing bound give \(e^{-D_T-z}(2D_T)^k/k!\le e^{D_T-z}\).
Above the upper threshold the sum with the extra factor \(2^{-K}S(J)\) is bounded by the unrestricted two-signing sum on \(T\).
Splitting the two signings into agreement and disagreement positions yields exactly \(Z_T(\mu)^2\) by interleaving.
Thus both tails vanish after normalizing by (6) for every \(z\) proportional to \(k\) with positive fixed constant.

In (12) the two inverse trials for a collision share the forward displacement and use independent fresh inverse displacements.
The inverse zero event needs only one fresh displacement.
These experiments and the two independent forward trials give precisely the three stated multipliers.
Conditioning on the other draws and varying the indicated one is injective by infinite order, so each atom has mass at most \(1/2\), including for a sum of two fair moves.
Dividing (3) for \(b=2\) by the scalar mass in (6) and applying Jensen gives the three lower bounds \(D_T-o(k)\).
The true mask has positive prior probability at every realized observation, so both inverse zero probabilities are positive.

At fixed \(Y\), any one compatible preimage assigns the occurrences to blocks for all subsequent inverse trials.
Each enlarged block uses at most \(L+2H_*\) consecutive powers after translation.
In each embedding a radius \((1+k)\max(1,|\sigma(\alpha)|)^{L+2H_*}\) suffices.
Two distinct algebraic integers in the same half-unit cells would have a nonzero integral norm of modulus less than one, using both real components at each complex pair.
The product of the support bounds costs \(D_T+O(g\mu H_*+gd\log(2n))=D_T+o(k)\) in logarithms regardless of overlaps.
The collision entropy is at most Shannon entropy, which is at most the log support size, proving the first line.

Uniformity on \(\mathcal W\) gives \(H(W)=D_T+\log(k!)-k\log\mu+o(k)=k\log(2|T|)-D_T+o(k)\).
The enlargement changes the upper bound \(k\log(2|T|)\) for an unshifted unrestricted list with signs by \(o(k)\) because \(H_*/L=o(1)\).
Every mask compatible with the observed word and \(\mathcal W\) has exactly one preimage of equal prior weight.
The posterior to prior ratio on that event is therefore \(1/q_Y^*(0)\), and its mean logarithm is \(kH(\pi)-H(B\mid Y)=H(Y)-H(W)\) by invertibility at fixed mask.
Together with \(q_Y^*(0)\le q_Y(0)\) this gives the remaining equalities at \(D_T=k/2+o(k)\), including nonuniform displacement laws.

Finally the conditional scalar probability uses \(2^{-k}/C_1(k)\) times the scalar mass of (6), and the same factor converts the extra-equation mass to its conditional contribution.
This verifies the rarity and the full average exponential rate, including the direct multiplier \(\alpha^D\).
For even \(k\sim a\) the factor is \(2^{-k}e^{o(k)}\), so a strictly negative exponent in (10) gives the claimed further exponential saving on localized supports.
It leaves both weighted moment tests of v1 open.

### Inputs and limits

I found the recorded sources sufficient for the uses above.
I checked the selected proved decisions and matched the preassessment texts of C987 v1, v3 and v4 to the digests and applicable independent bindings in R2748, R2753 and R2759.
The several-equation comparison here has its own proof since v4 requires at least as many words as extra rows of full rank.
I checked the all-length critical pressure interface and the order of limits against C933 v136 and its selected independent findings, whose reviewed text matches the preassessment digest.
I used that accepted theorem without repeating its underlying proof audits.
I relied on the recorded primary-source inspections for Smyth's strict threshold and Voutier's Corollary 2 without reopening either original or auditing either original proof.
I did not review strategy, development history or unrelated parts of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact lengths](../../claims/Yin_C_G0987_v5.md#statement) | All shrinking records in the stated regime, finite laws with the atom bound and (1), fixed \(b\ge1\), uniform even lengths on compact ratio ranges, both lines of (2) and every \(t>0\). |
| [Finding](#finding) | [Several equations](../../claims/Yin_C_G0987_v5.md#basis) | Every subset and admissible atom law without (1), fresh occurrences, product Haar, (3) and the upper tilt. |
| [Finding](#finding) | [Even coefficients](../../claims/Yin_C_G0987_v5.md#even) | Translations, ellipsoids, uniform error in (4), shorter intervals, rounding and both normalizations. |
| [Finding](#finding) | [Prescribed counts](../../claims/Yin_C_G0987_v5.md#positions) | Every family and positive block count in (5), the example, each allowed even length, common collection, (6)–(9) and both exceptional weights. |
| [Finding](#finding) | [Detecting families](../../claims/Yin_C_G0987_v5.md#distinguish) | Known blocks, arbitrary endpoints, exceptional occurrences and the two family budgets. |
| [Finding](#finding) | [Signing cutoff](../../claims/Yin_C_G0987_v5.md#signs) | Either parity in (10), uniform errors, both strict thresholds, the longer color and conditioning for even lengths. |
| [Finding](#finding) | [Inverse experiment](../../claims/Yin_C_G0987_v5.md#inverse) | Both signing tails in (11), all admissible displacement laws and examples, collision and zero probabilities, support and posterior equalities in (12). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0987_v5.md#scope) | Conditional rarity, direct zero rate, signing restriction and the remaining moment questions. |
| [Finding](#finding) | [C987 v1 laws](../../claims/Yin_C_G0987_v1.md#statement) | Ordered returns, pressure, rate, repetitions, signings and the unequal-intensity event. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Power basis, record hypotheses, degree bound, critical pressure and ellipsoid volume. |
| [Finding](#finding) | [Two signings](../../claims/Yin_C_G0987_v1.md#weights) | Interleaving and equal-intensity list weights in (7) restricted to \(T\). |
| [Finding](#finding) | [Field bounds](../../claims/Yin_C_G0987_v1.md#counts) | Exponential and factorial estimates, disjoint pairs and family costs. |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | The two distinct upper estimates left open. |
| [Finding](#finding) | [C987 v3 entropies](../../claims/Yin_C_G0987_v3.md#statement) | Conditional entropy convention and relation of collision and Shannon entropies. |
| [Finding](#finding) | [Half-turn coupling](../../claims/Yin_C_G0987_v3.md#basis) | Distinct values with equal marginals at the atom threshold, integral matrices and Haar comparison. |
| [Finding](#finding) | [C987 v4 experiment](../../claims/Yin_C_G0987_v4.md#statement) | Original rank condition, observed words and independent fresh inverse choices for comparison. |
| [Finding](#finding) | [Random basis](../../claims/Yin_C_G0987_v4.md#basis) | Convexity and full-rank integral map method for comparison. |
| [Finding](#finding) | [Targets](../../claims/Yin_C_G0987_v4.md#targets) | Shared forward mask for the inverse collision and separate zero test. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0987_v4.md#size) | Translation, per-embedding radii, cell count and entropy upper bound. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, monic irreducibility, units and reciprocity. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Adopted first assertion of (1) with total measure, Haar probability and all finite lengths. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-input order of the length limits before the shrinking sequence. |
| [Finding](#finding) | [Pressure normalization](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation and fixed-input infimum after exponential normalization. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Reciprocal input, matrix of powers and polynomial discriminant root. |
| [Finding](#finding) | [Volume notation](../../claims/Yin_C_G0986_v2.md#statement) | Log covolume and Gram determinant at lengths at least the degree. |
| [Finding](#finding) | [Finite volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate in (1) applied to enlarged windows. |
| [Finding](#finding) | [Evaluation matrix](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | All conjugates, squared Vandermonde modulus and the finite bound (2). |
| [Finding](#finding) | [Earlier basis method](../../claims/Yin_C_G0933_v89.md#basis) | Convexity and product Haar under the full-rank integer map only. |
| [Finding](#finding) | [Embedding conventions](../../claims/Yin_C_G0933_v88.md#statement) | Integral order and total logarithmic measure. |
| [Finding](#finding) | [Embedding cells](../../claims/Yin_C_G0933_v88.md#cells) | Norm separation and the number of cells per real coordinate. |
| [Finding](#finding) | [Smyth edition](../literature/Smy71/readme.md#published-1971-edition) | Identification and pagination of the 1971 published source. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 for the reciprocal record reduction. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author version v1, Section 1, pages 1 and 4. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a nontorsion root of degree at least two in the length example. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 record application, weights, fields and moment tests. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Independent coverage of the v3 entropy conventions and single extra equation. |
| [Finding](#finding) | [R2759](Yin_R_G2759_v1.md#finding) | Independent coverage of the v4 basis comparison, inverse trials and support estimate. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of C933 v136 (1) and the order of limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of C933 v136 for arbitrary monic polynomials and all lengths. |
