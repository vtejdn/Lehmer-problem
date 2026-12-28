---
author: Yin
---

# Rank bounds for integral prefixes and a realization test with one iterated logarithm

<a id="finding"></a>
## Independent finding on C909 v15

At 2026-12-28T12:33 UTC I found the full argument of [C909 v15](../../claims/Yin_C_G0909_v15.md#threshold) valid at its stated scope.
The linear rank bound holds for every integral prefix of each fixed exterior list.
The test with one iterated logarithm characterizes exact realization, and the loss in the cutoff estimate is sharp for arbitrary sequences.
The implication from square summability of the signed errors alone for exterior lists and the uniform gap both remain open here.

I reviewed the undecided file with SHA-256 `BC7460BD0D3F741746FD41B0F97739F55670157474CD854F0AC749107D5223DC` as a separate Codex agent for Yin, with no role in proof development or repair.
I received the fixed input and scope without the proposer's discussion, defense or a prior verdict.
I formed and reported my first findings from the candidate and necessary mathematical passages before consulting assessments, review records or the strategy comparison.
The earlier singleton qualification appears in the mathematical inputs themselves and is immaterial to the multiset argument.

### From the two determinants to exact realization

The coefficient of dilation \(a\) in \(JK\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)=\mathbf1_{a=1}\).
The formal logarithm of \(F\) therefore has coefficients \(-(Jk)_j\).
The corresponding Euler product gives integral coefficients of \(F\) degree by degree even for negative exponents.
Reversing the column order in the lower block gives the entry \(f_{i+j+1}\) in zero-based indices.
Right multiplication by the inverse unitriangular top block preserves integrality, rank and the Gram determinant of the stacked blocks.

In (3) projection discards a positive semidefinite Gram tail.
For each fixed truncated exponential the log weight has mean zero and Fourier coefficients at positive indices equal to \(h_j\) through \(2n-1\), then zero.
The squared residuals of the successive shifts are at least one by reversing their monic factors on the circle and taking the constant coefficient.
Thus the finite determinant is bounded by the strong Szegő limit for that weight, with no rate or interchange across different prefixes.
The factor \(|B|^2=e^{2\mu}\) multiplies the determinant by \(e^{2n\mu}\).

For \(R=R_n>m\) the denominator multiples form a space of dimension \(n-m\), even with repeated factors.
Their images under \(B\) have degree below \(n\), so \(T_B\) scales their norms by \(e^\mu\) and \(H_B\) kills them.
For \(x\) in this space orthogonal to the first \(i-1\) right singular vectors of \(C_U\), the block identity gives
\[
  \|C_F T_Bx\|=\|T_B C_Ux\|\le e^\mu t_i\|x\|=t_i\|T_Bx\|.
\]
The dimension is at least \(n-m-i+1\) after applying \(T_B\), giving \(s_{m+i}\le t_i\).
The \(b=R-m\) positive tail logarithms have sum at most \(E_n\), so this case requires \(E_n>0\).
Dropping the first \(m\) factors \(1-e^{-y_i}\) and using concavity on the tail yields
\[
  1\le \prod_{i=1}^{R}s_i^2\le e^{2n\mu}(e^{E_n/b}-1)^b .
\]
The lower bound uses a nonzero integral minor of order \(R\).
This gives (1) without any smallness condition on \(\mu\).

If \(R/n\) stays bounded away from zero on a subsequence, so does \(E_n/n\) there.
For full rank the lower bound tends to \(\log(1+e^{-2\mu})\) after division by \(n\), explaining the strict threshold in (2).
For one common sequence \(k\), take the last nonsingular leading Hankel size \(q\), allowing zero.
A first failure at row \(M\) of the recurrence fitted to those \(q\) rows would give a nonzero determinant of size \(M+1\) by the anti-diagonal of discrepancies.
Thus \(F\) is rational over \(\mathbb Q\).
With primitive denominator \(Q\), Bézout gives \(c/Q\) integral as a series for some nonzero integer \(c\).
Reducing modulo each prime divisor of \(c\) and dividing repeatedly gives \(1/Q\) integral, hence both constant terms can be set to one.
Taking \(n=j\) in the eventual energy bound gives bounded \(h_j\).
The exponential is zero-free throughout the disk, and coprimality leaves exactly the prescribed interior zeros of the numerator, so reversal realizes the multiset.

For a realization of degree \(d_0\), successive cancellation in the reversed integral polynomial gives integral Euler exponents.
Reflection of the exterior bases then bounds the nearest integer errors by \(d_0\tau(j)/j\), including ties.
This puts \(\epsilon\) in \(\ell^{3/2}\) and gives \(|h_j|\le d_0\tau(j)^2/j\), hence \(h\in\ell^2\) by \(\tau(j)\ll j^{1/8}\).
The weights \(j\mathbf1_{j<2n}/n\) tend pointwise to zero and never exceed two.

### Uniformity over prefixes of one fixed list

Along any sequence with \(n\to\infty\) and \(E_n=o(n)\), (1) gives \(R=o(n)\).
The recovery and volume arguments of v14 require only \(R<n\).
Indeed the rational pairs have multipliers divisible by \(z^t\) of degree below \(n-d\), so the kernel dimension \(n-R\) forces \(t=R-d\).
The two reciprocal congruences give individual primitivity.
The kernel basis consists of the \(n-R\) shifts of \(z^tP\), and the transpose kernel gives the corresponding shifts of \(z^tQ\) after reversal.
The image lattice has covolume \((\prod_{i=1}^{R}s_i)/v(\ker C_F)\) and integer index in the saturated image.
The two residual norm bounds \(e^{\mathfrak m(P)}\) and \(e^{\mathfrak m(Q)}\) therefore give the lower bound in (6), also for rank zero with empty product one.

The measures are bounded by (6).
On the larger disk \(|\log U|\le \sqrt{E_n}\big(\sum_{j\ge1}(\rho')^{2j}/j\big)^{1/2}\), and each polynomial costs at most \(2^R\) times its multiplicative measure.
The order \(2n-R+d>n\) permits division by \(z^n\) in the maximum principle, giving (7).
For each center, scaling the radial interval to length one bounds the average negative logarithmic distance from any root of \(Q\) by \(\log(1/\Delta)+2\).
Averaging the sum gives one radius for all roots of \(Q\) at this center, also when \(Q\) is constant.
Since \(\Delta\to0\), different centers have disjoint disks and the other factors of \(B\) stay bounded away from zero there.
The combined logarithmic cost is at most \((R+m)cn/(R+1)+2R+o(n)\le an/4+o(n)\).
This gives the strict boundary inequality for \(BUQ\) and \(P-BUQ\), both holomorphic past every chosen disk.
Rouché's theorem counts all prescribed multiplicities, with any further zeros of \(Q\) harmless.

The interior root formula now gives \(\mathfrak m(P)\ge\log P(0)+\mu-O_\Lambda(\Delta)\) because the finitely many centers are nonzero.
The upper bound in (6) is \(\mu+o(1)\) after division by \(2(n-R)\), forcing the common positive integer constant to be one.
For \(R\to\infty\), writing \(u=n/(R+1)\) gives \(n\Delta/R=(1+1/R)u e^{-cu}\to0\).
Consequently the exponent obtained from (6) and the tail product is bounded below by
\[
 \frac{-2R\mu-O_\Lambda(n\Delta)}{R-m}=-2\mu-o(1).
\]
An unbounded ratio \(R/(1+E_n)\) would permit a sequence with \(R\to\infty\) and \(E_n=o(R)\), contradicting the resulting positive lower bound for \(E_n/R\).
This proves (4) without compatibility between prefixes.
For \(R\le n/2\) the excess of the upper bound in (6) over \(\mu\) is \((2R\mu+E_n)/(2(n-R))\), as needed in (5).
Also \(e^{-cu}=O_\Lambda(1/u)\) covers bounded ranks.
The constants in localization were fixed before the sequence was chosen, so failure for every pair of cutoffs would give counterexamples with \(n\ge j\) and \(E_n/n\le1/j\) for each \(j\).

### The cutoff and the ranked test

The smooth and rough kernels factor \(J\) coefficientwise by unique factorization.
For the smooth part the row bound is \(O(\log Y)\), and a column at \(d\) costs at most \(\sqrt{d/n}\,2\sqrt{2n/d}\), including a zero column.
Multiplying the two bounds by rowwise Cauchy–Schwarz gives the squared norm estimate.
For the rough part a common output exists exactly when all small-prime valuations agree.
Summing at multiples of the least common multiple gives \(c_Y G\), with \(c_Y\le\zeta(2)\), so \(G\) is positive semidefinite.

In the trace expansion a starting index and all valuation increments determine at most one walk.
At each large prime the nonzero closed tuples have total absolute increment at least two, and \(2k/p<1/4\) gives a geometric tail \(O(k^2/p^2)\).
The product therefore costs \(\exp(O(k^2/Y))\), already sufficient using only primes dividing support indices.
Taking the \(k\)-th root absorbs \(q\) since \(k\ge\log(2q)\), including \(q=1\).
Together with \(\log Y\ll L(q)\) this proves (8).

For (9) the cutoff Gram entries are bounded by \(2\zeta(2)/(ab)\) for \(u/v=a/b\) in lowest terms.
Each fixed row has distinct pairs and bounded \(\ell^{4/3}\) norm.
For nonzero input of finite \(A\), normalize in \(\ell^2\) and take absolute values.
On each block \(L(T_s)\ll L(j)\), and Cauchy–Schwarz bounds adjacent interactions by twice the diagonal total.
Beyond \(T_s^4\), the fourth power sum is at most \(T_s^{-4}\), so the row estimate and the block's \(\ell^1\) norm give a summable \(O(T_s^{-1/2})\).
Finite prefixes suffice at each cutoff by triangularity.
Each individual column of \(J\) is square summable, and reranking the discarded tail only lowers its weights, proving convergence in (9).

Applying (9) gives \(E_n/n\to0\) for the signed errors with finite \(A\).
Conversely \(\ell^{3/2}\) gives ranked decay \(O(j^{-2/3})\), sufficient even for \(L(j)^2\).
Omitting reflected powers changes the distances by at most \(m\tau(j)/j\), also in \(\ell^{3/2}\) for each fixed list.
The bound at ranks \(2j-1,2j\) and \(L(2j)\ll L(j)\) transfer finiteness in both directions.

### Sharpness and the gap implication

Different odd parts give disjoint sets of \(M+1\) indices for each \(d\), and \(N\ge2^M\max\mathcal D\) ensures integral indices.
The excluded fraction is at most \(PM/(P^2+1)=o(1)\).
For every retained \(d\) and odd \(a\le P\), one has \(d/a\in\mathcal D\).
The formula \(\ell_d=\lceil\log_2(N/d)\rceil\) gives \(0\le\ell_{d/a}-\ell_d\le M\), putting \(d2^{\ell_d}/a\) in the support.
Each corresponding top index is in \([N,2N)\) and receives the odd harmonic sum divided by \(\sqrt q\).
Summation gives squared norm \(\gg(\log P)^2/(M+1)\gg L(q)\).

The successive supports can be separated because their smallest indices are at least \(2^{-M}N_s\).
Their scaled entries decrease weakly across blocks and \(L(sq_s)\ll\log P_s\) by the cardinality bound.
Thus one vector works simultaneously for every fixed \(0\le\alpha<1\), since the cost is \(O_\alpha(\sum_s s\,2^{-(1-\alpha)s})\).
At \(N_s\) positivity preserves a squared norm at least a constant times \(s\).
This disproves the unrestricted operator implication only.

With all occurrence weights one, the total depth is \(\mu\) and every distinct base survives.
The first crossing result bounds the maximum over all integer cutoffs through \(H\) from below uniformly over integral prefixes for fixed \(0<\eta<1\).
For \(x=(Kr-k)^{\le H}\) and \(T\le H\), the first \(T\) coordinates of \(Jx\) equal those of \(r-Jk\).
They all occur in \(D_TJx\), even for \(T=1\), so (9) gives the asserted lower bound on \(A(x)\).
Truncation cannot increase the rearranged entries.
Any sequence of positive total logarithmic measures tending to zero eventually has unit leading coefficients up to sign and nonempty exterior lists of exactly those measures.
A uniform upper bound for the ranked errors of realizable lists would contradict this lower bound.

### Sources and limits of the check

I found no unresolved source issue for the stated uses.
I used the recorded source inspections at statement and applicability depth, without independently auditing the original external proofs.
The two direct inputs are Shapiro, Sha23, Corollary 7.44, pp. 83–84, with multiplicity as in Theorem 7.43, and Williams, Wil74, Theorem 1, p. 356, with modulus and residue one.
The latter gives the reciprocal product bound for all \(Y\ge8\) after enlarging the constant over a bounded range.
The row and column calculation is the constant-weight Schur test in [Tec24, Exercise 7.2, Lemma 0.1](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1), as identified for the weighted case in [R1483](Yin_R_G1483_v1.md#finding).
The earlier unrestricted estimate uses LR17b, Theorem 5, p. 5, through the sawtooth inner product, independently of the normalization in its separate display (4).

I checked the finite determinant normalization against the recorded inspection of Simon, Sim05b, arXiv:math/0402110v1, Theorem 1.1, p. 3, (1.5), where size \(n\) corresponds to \(D_{n-1}\).
The rational denominator argument is Fatou's lemma for rational series as identified in BR10, Chapter 7, Corollary 1.2, p. 122.
The current v201 includes the attribution flagged in R1477.
The recurrence is the elementary Hankel criterion used in C147 v197, with no bounded characteristic hypothesis needed for this step.

I compared the prior findings and bindings below only for the indicated interfaces.
The bodies before the assessment histories of C909 v9 and v14, C147 v197, C926 v12 and C917 v104 match the respective reviewed digests with one terminal newline.
For C909 v8 I checked the current multiset reasoning directly and excluded the earlier unqualified singleton converse.
I used the established first crossing and octave bounds at their reviewed scopes.
I did not re-audit all transitive proofs, unrelated applications of these inputs, the development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0909_v15.md#threshold) | Multiset domain, any integer sequence, (1)–(2), rationality, reversal and nearest integer converse. |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_G0909_v15.md#singular) | Both Gram estimates, dimension loss, tail comparison, integral minor and concavity. |
| [Finding](#finding) | [Linear rank bound](../../claims/Yin_C_G0909_v15.md#linear) | All prefixes for fixed data, (4)–(7), both measures, multiplicities, constant terms and simultaneous thresholds. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0909_v15.md#local) | Uniform (8), factorization, row and column sums, rough Gram matrix and trace. |
| [Finding](#finding) | [Ranked criterion](../../claims/Yin_C_G0909_v15.md#ranked) | Both assertions of (9), all block interactions, both realization criteria and directions. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0909_v15.md#sharp) | Cardinalities, lower bound, a single vector for (10) and the scope of the obstruction. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0909_v15.md#gap) | First crossing, all integral prefixes, normalization, truncation and the sufficient uniform bound. |
| [Finding](#finding) | [Exterior convention](../../claims/Yin_C_G0909_v8.md#test) | Real coordinates, rounding and multiset realization only. |
| [Finding](#finding) | [Integral germ](../../claims/Yin_C_G0909_v8.md#arithmetic) | Integral Euler exponents, reflection, divisor decay and the earlier square summability criterion. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0909_v8.md#scales) | Reduction of a shrinking sequence to monic realizations only. |
| [Finding](#finding) | [Previous test](../../claims/Yin_C_G0909_v9.md#criterion) | Domain and squared weight for the distance test. |
| [Finding](#finding) | [Rank blocks](../../claims/Yin_C_G0909_v9.md#arrangement) | Unrestricted comparison, Gram rows, rank endpoints and distant interactions. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0909_v9.md#equivalence) | Necessity, omitted powers and the rearrangement inequality. |
| [Finding](#finding) | [Finite matrix](../../claims/Yin_C_G0909_v14.md#volume) | Integral graph, truncation, Gram normalization and finite determinant bound. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0909_v14.md#recovery) | Rank deficiency alone, rational pairs, primitivity and exact contact order. |
| [Finding](#finding) | [Kernel lattices](../../claims/Yin_C_G0909_v14.md#measures) | Both covolumes, inverse graph and product of positive squared singular values. |
| [Finding](#finding) | [Hankel criterion](../../claims/Yin_C_G0147_v197.md#hankel) | Leading determinant recurrence over the rationals, including the empty determinant. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0147_v201.md#poles) | Primitive denominator, Bézout argument and Fatou attribution after rationality. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0917_v104.md#scale) | Equations (1)–(2) with unit weights, the full integer lattice and the prefix maximum. |
| [Finding](#finding) | [Pointwise estimate](../../claims/Yin_C_G0917_v104.md#multiplier) | Dependence on unsigned depth and the weighted sum in (4). |
| [Finding](#finding) | [Existence](../../claims/Yin_C_G0917_v104.md#threshold) | Nonzero residue and first crossing overshoot. |
| [Finding](#finding) | [Correlation](../../claims/Yin_C_G0917_v104.md#orthogonality) | Uniform lower estimate for all corrections from the bounds at all earlier cutoffs. |
| [Finding](#finding) | [Octave estimate](../../claims/Yin_C_G0917_v88.md#statement) | Equation (1) for signed integer lists as used in the correlation estimate. |
| [Finding](#finding) | [Octave normalization](../../claims/Yin_C_G0917_v88.md#notation) | Real cutoffs and weighted normalization of (1). |
| [Finding](#finding) | [Finite Gram estimate](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Monotonicity and the strong Szegő estimate for a fixed smooth positive weight. |
| [Finding](#finding) | [Schur test](../../claims/Yin_C_G0909_v7.md#matrix) | Attribution of the row and column calculation at constant weight only. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality on a closed disk and multiplicity. |
| [Finding](#finding) | [Prime product](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one with all primes through the cutoff. |
| [Finding](#finding) | [Earlier Gram bound](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 for sawtooth dilates as the unrestricted comparison only. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, leading coefficient and multiplicities in one variable. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including integrable boundary zeros in the kernel volume bound. |
| [Finding](#finding) | [R2504](Yin_R_G2504_v1.md#finding) | Established integral graph, rank loss and both volume estimates for v14. |
| [Finding](#finding) | [R1484](Yin_R_G1484_v1.md#finding) | Multiset criterion and reduction in v8, excluding the singleton converse. |
| [Finding](#finding) | [R1485](Yin_R_G1485_v1.md#finding) | Squared rank weight, distances, reflection and scope of the qualification. |
| [Finding](#finding) | [R1471](Yin_R_G1471_v1.md#finding) | Discrepancy argument for the leading Hankel determinants. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Reduced rational series and the BR10 attribution check. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Simon statement, determinant indexing and smooth weight applicability. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | Recorded Tec24 identification for the weighted Schur calculation. |
| [Finding](#finding) | [R1686](Yin_R_G1686_v1.md#finding) | First crossing, unrestricted integer infimum and uniformity for fixed exponent. |
| [Finding](#finding) | [R1636](Yin_R_G1636_v1.md#finding) | Signed octave bound (1) for all cutoffs only. |
| [Finding](#finding) | [Finite tests](../../strategies/Yin_S_G0045.md#prefix) | Comparison with the question about finite integral data only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and normalization of the uniform gap implication only. |
