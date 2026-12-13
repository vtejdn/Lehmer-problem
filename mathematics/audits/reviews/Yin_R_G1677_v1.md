---
author: Yin
---

# Independent whole-proof review of dyadic errors, slice rank and triangle wire costs in C928 v8

<a id="finding"></a>
## Whole-proof finding

**The three conclusions hold at the stated scope.**
I recommend acceptance of the fixed statement and direct argument, including the conditional interpretation of the charge.
I found no missing mathematical premise or failed estimate.
This finding makes no adoption decision.

At 2026-12-13T06:49 UTC I completed this review as an independent Codex reviewer for Yin, outside proof development, with no proposer discussion or defense.
I received the fixed candidate and the review instructions.
I checked the argument, its actual premises, the cited primary statements and the finite example before comparing the source unit and earlier project findings.
I used no earlier verdict to supply a proof step.
The object is the 13 December 2026 working copy of [Yin_C_G0928_v8](../../claims/Yin_C_G0928_v8.md), lines 1–464, SHA-256 `748A32123DE550F20956996FB92DD9316E763B93488EBD27512009B46086CEEF`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`, with no assumption that it contains these working bytes.

### Diagonal, minors and integral slices

The \(K\) unit entries among \(K^3\) give the prescribed norm \(\sqrt K\).
The hypotheses imply \(2^bL\) integral.
Expanding each part of (1) along its distinguished subspace and conversely spanning the singleton vectors of a slice sum proves the equivalence, including zero.
Taking one whole space gives \(r\le K\).

For (4), a term using \(d\) columns of \(D\) vanishes for \(d>u\) and otherwise has valuation at least \(qk-hd\ge qk-hu\).
Here \(u\) is an integer rank bound in every use.
A dyadic minor in \(2^{qk-hu}R\) lies in \(2^{qk-hu}\mathbb Z\) by cancellation of odd denominators, even for negative exponent.
Its nonzero absolute value therefore has the required lower bound.
The Gram determinant of the selected columns restricted to the selected rows is at most the product of their squared norms, hence at most \((\|A\|_F^2/k)^k\).
For \(k=0\) the inequality reduces to \(-hu\le0\).

On each cut the equal-index columns give a genuine identity block, and restriction increases neither Frobenius norm nor rank.
The kernel costs at least \(K-k\) in squared error, so \(k\ge(1-\rho^2)K\).
For \(s<1\), \(\rho<1/3\), and \((1+\rho)/\sqrt{1-\rho^2}=2^\delta\).
The endpoint values of \(\delta,\alpha\) at \(1/3\) are \(1/2,1\), respectively.
Convexity of the first and concavity of the second give \(\rho^2+\delta/q\le(1/3+3/2)\rho\le\alpha\).
Thus \(1-\delta/q>0\), and (4) gives \(u/K\ge(1-\beta)(1-\rho^2)(1-\delta/q)\ge1-s\), also for \(\rho=0\).
The rank-two consequence follows from \(u\le2\) and is automatic if \(s\ge1\).

For each rational slice space, the least-valuation row minor makes all coordinates after pivot normalization ratios in \(R=\mathbb Z_{(2)}\).
The identity rows recover coefficients of every integral vector in that space.
The complementary standard columns give an invertible matrix over \(R\), including empty and full spaces.
Transforming \(2^bZ\) by the inverses preserves integrality over \(R\).
The block outside all three spaces is zero, so allocating each remaining coefficient once gives an integral decomposition over \(R\).
For \(v\in\mathbb Z^K\) with \(W^\top v\in2^hR^{r_3}\), the third part after division contributes to \(2^qR\) together with \(G(v)\).
The other two parts have combined rank at most \(r_1+r_2\) and denominators allowed in (4).
Crucially \(A(v)\) itself is dyadic in the original bases, where the norm is measured.

For \(b=0\), each nonzero entry of \(L\) costs at least one in squared norm.
Deleting its first index at all sites leaves \(m\ge(1-\rho^2)K\) common states.
The integral cover reduces modulo two without increasing its dimensions, and \(q\ge1\) kills \(G\).
Putting ones in all free positions of a third-space annihilator leaves at least \(m-u_3\) diagonal pivots versus at most \(u_1+u_2\) from the other slices.
This proves (5) even with an empty restriction.

### Conditional differences at every bit scale

For \(1\le j\le q\), reduction of the odd denominators gives at most \(2^{hr_3}\) syndromes.
Conditional resampling preserves both the syndrome and the higher bits, giving the required congruence and \(|v_i|<2^j=M\).
The two samples are independent given \(\mathcal C_j\).
Their expected squared image difference is twice the mean conditional variance.
Dropping the syndrome can only increase that variance on average, and the low coordinates given \(D_j\) have covariance \((M^2-1)I/12\).
Thus (6) applies to both contraction maps with the stated Frobenius norms.
For \(\mathbb E k>0\), concavity of the logarithm with density \(k/\mathbb E k\) in (4) bounds the weighted mean of the logarithms by \(\log_2(\mathbb E\|A(v)\|_F^2/\mathbb E k)\).
Rank zero means a zero matrix and contributes nothing to either average.
Removing \(\log_2 M=j\) gives (7), also directly valid for \(\mathbb E k=0\).
For (8) the intersection of the coordinate space on \(I\) with the kernel has dimension at least \((|I|-k)_+\).
On it each unit vector costs at least \(\tau^2M^2\) in squared image norm under \(L(v)\).
Summing on an orthonormal basis and averaging gives precisely the loss \(\rho^2/(6\tau^2)\).

For \(s<1/3\), \(\rho<0.087\), \(b<q/2\) and \(C_\rho<1/4\).
After (5) we need only \(b>0\), hence \(q\ge3\).
Revealing the bits downwards gives exactly the successive conditioning in the text.
Since \(J_0\ge q/3\), some \(j\le J_0\) has deficit at most the average, which is at most \(hr_3/J_0\le9r_3/2\).
The coordinate deficits sum to at most the joint deficit by conditional subadditivity.
The curvature bound \(-H_2''(p)\ge4/\ln2\) gives the claimed binary estimate by integration and continuity.
At conditional probability \(p\), the disagreement probability is \(2p(1-p)=1/2-2(p-1/2)^2\ge1/2-(\ln2)(1-H_2(p))\).
Consequently \(r\le K/128\) would give a differing-bit fraction at least \(1/2-9\ln2/256\) in expectation.
A crossing with distance below \(M/8\) is impossible through \(M=8\) and confines the first residue to fewer than \(M/4\) choices thereafter.
Only its unconditional uniformity is needed.
Using \(\ln2<0.7\) in (8) gives
\[
 x_j\ge 1/4-9\ln2/256-64\rho^2/6>0.144>1/8.
\]
Thus \(\log_2(C_\rho/x_j)<1\) and \((q/2-1/2)/h\ge1/6\).
Equation (7) forces \(a>1/48\), a contradiction.

When \(s\to0\), (5) handles every integral subsequence.
On \(b>0\), \(b/q=\beta/(1-\beta)\to0\) forces \(q\to\infty\).
The proposed integer \(B\) tends to infinity, is \(o(q)\) and gives \(2^B\rho\to0\), including zero errors.
For (9), conditioning also on the second block leaves the first block's entropy unchanged.
Appending the failure indicators costs at most \(K\) bits even though they may depend on lower bits.
On success the two floors differ by at most one, giving at most three choices, while failure costs at most \(B\) bits per coordinate.
This proves (9) without independence between coordinates.

At fixed endpoints below one, the upper bound on \(x\log_2(C_\rho/x)\) is uniform down to zero.
Dividing (7) by \(q-j\ge(1-t_i)q\) therefore gives the stated uniform estimate on each interval.
Previously exposed blocks and remainders supply exactly \(D_j\) in addition to \(S\).
The lower entropy bound loses at most \(hr_3\) once over all intervals.
After division by \(qK\), floors and remainders cost \(O(n(B+1)/q)\) and the additional full-block losses are bounded by \(2^{2B}\rho^2/6+(1+\log_2 3)/B\).
For fixed \(n\) these vanish independently of \(K\).
Each geometric interval has width \((1-t_i)/n\), so the coefficient of \(a\) is one and \(a+c\ge t_n-o(1)\).
This gives \(5/9\) for two intervals and \(1-e^{-1}\) on taking \(n\to\infty\) after the lower limit.

### Field of definition and grouped powers

The support minimum \(f\) and the secondary minimum exist by compactness for each of finitely many realized supports.
For nonzero \(Z\), \(f\ge1\).
The threshold-product description is equivalent to coverage by expansion in any adapted bases.
In each intersection of two flags, the preceding two intersections overlap exactly in the preceding corner.
Induction thus gives the simultaneous adapted basis, including repeated weights.
In these bases the two lists cover the same coordinates of \(Z\), so a distinct pair would strictly improve the secondary objective at its midpoint.
This proves uniqueness of the weighted flags.

Field automorphisms preserve the rational tensor and transport the flags with their real weight labels unchanged.
Every nonrational algebraic element can be moved by separability, and a transcendental element can be translated by one in a transcendence basis over \(\overline{\mathbb Q}\).
The induced isomorphisms extend to the algebraic closures by maximal extension and are onto because the image is algebraically closed and the target algebraic over it.
Thus every invariant flag subspace has rational reduced echelon form.
Choosing bases over \(\mathbb Q\) along the chains preserves coverage and total weight.
The three proposed thresholds sum to one and, after permutation, each has density \(3/2\) on \([0,2/3]\).
Strict failure to select any member of a support triple would give weight sum below one.
The expected count is at most \(3f/2\), giving \(r\le3f/2\).

For (11), contractions make every singular exponent nonnegative.
At a singular limit \(W_0\to\infty\), compactness gives limiting right bases and normalized exponents of total one along a subsequence.
If the minimum limiting sum on the support were \(m>1/f\), division by \(m\) and capping at one would cost at most \(1/m<f\).
Hence some limiting nonzero coefficient persists with weight sum at most \(1/f+o(1)\).
Orthogonality precludes cancellation in its squared norm contribution.
The determinant contributes \(2W_0/R_0\), forcing divergence for \(0<R_0<f\) and excluding every singular minimizing limit.

The one-sided variation is feasible even on the operator norm boundary.
Its log determinant contribution is \(2/R_0\) against the derivative \(-2u^*T_iT_i^*u/\|T\|_F^2\) of the logarithm of the squared norm.
After normalization, the grouped Gram matrices are tensor powers with operator norm at most \(R_0^{-N}\).
On the covering sum the three commuting orthogonal projections extended to the full space sum to at least the identity there.
For each site the projected mass is the trace against its row Gram matrix, bounded by the **site** dimension of the cover times \(R_0^{-N}\).
Thus every cover costs at least \(R_0^N\).
Invertible changes and nonzero scaling preserve slice rank in both directions.
For each integer \(N\ge1\), letting \(R_0\uparrow f\) proves (10), with the factor \(2/3\) applied once after taking the root.
The zero tensor is immediate.

### Wire costs and strict comparison

With all legs at each vertex grouped, the incident dimensions of a product are \(a_i b_i,b_i c_i,c_i a_i\) up to order.
Local maps cannot increase a cut rank.
The best singleton expansion in that summand costs at most the minimum, hence at most \((a_i b_i c_i)^{2/3}\).
Concatenating these expansions permits different cuts in different terms and proves (12) with the sum inside the \(N\)-th root.
All transport indices count, empty edge products are one, and no bound on the number of terms is needed beyond finiteness.
For one product, each grouped cut rank is the \(N\)-th power of the original rank, giving \(B_N\ge(1-s)K\) for \(s<1\).

Conditionally on the stated compatible planar systems, each individual multiplicative functional satisfies
\[
 \varphi_S(Z)^N\le \sum_i(a_i b_i c_i)^{2/3}.
\]
Indeed each wire has logarithmic value \(\log_2 d\) and \(\Delta(S)=3/2\).
The local maps on disjoint blocks implement the sum after the direct sum.
Multiplicativity, monotonicity and block additivity apply before taking logarithms and the supremum.
This gives the upper certificate for nonzero \(Z\) without assuming additivity of a supremum.
With \(\mathcal P_2(Y)=\tfrac32\log_2 K\), diameter one and \(\log_2 D_Y=3\log_2 K\), substituting that upper certificate gives the sufficient strict test (3).

For \(s<1\) nonvanishing gives \(B_N\ge1\).
Solving (3) gives \(B_N<3^{-1/(1-s)}K^{(1-3s)/(1-s)}\), impossible already at \(s=1/3\) and above.
Below \(1/3\), (13) requires \(B_N/K<1/3\), excluding a single product since \(1-s>2/3\).
For sums, \(B_N/K>1/192\) forces \(s\to0\) along any putative sequence with \(K\to\infty\) by (13).
Then (2) and (12) give lower limit at least \(2(1-e^{-1})/3>1/3\).
This contradiction is uniform in \(N\).
For mixed sums below \(s=1/3\), the sequence argument leaves individual finite cases outside the stated estimates undecided.
It gives no lower bound for \(\mathcal P_2(Z)\) from the size of its upper certificates.

### Inputs, attribution and limits

I compared [Ope26j](../../literature/pdf/Ope26j.pdf#page=2), 9 December 2026, pp. 1–4 and 6, with the [source unit](../literature/Ope26j/Yin_U001.md#ope26j-u001) and the [S13 comparison](../../strategies/Yin_S_G0013.md#next-step).
The printed inequality in Theorem 1.1 is **(1.1)** on p. 3, despite the references to (1.2) in the unit.
The displayed formula used here agrees with the primary text.
Corollary 1.2 concerns powers of a fixed target with \(\|L_n\|_F/\|Y\|_F^n\to0\) and \(b_n/q_n\to0\), and its maximum-length conclusion assumes \(2^{o(n)}\) summands.
The divisible error \(G_n\) has no norm bound.
The corollary supplies no premise for the arbitrary finite sums in v8.
The spectral existence and modular stability proofs remain unaudited and are unnecessary for the arithmetic obstruction.
I also checked [Theorem 2.1 and its proof](../../literature/pdf/Ope26j.pdf#page=6) beyond the unit.
For cut rank \(K\) and error \(\rho<1/3\), its loss is at most \(\delta\) since \(\sqrt{1-\rho^2}+\rho\le1+\rho\).
Its diagonal application agrees with v8, which proves the more general contracted minor estimate locally.

I checked [Derksen, arXiv:2002.08435v1](https://arxiv.org/pdf/2002.08435), Definition 1.2 on p. 2, the grouped product on p. 4, and the cited results on pp. 7, 13, 16 and 20.
With unit weights, order three and perfect fields, Proposition 4.9 bounds the rational \(G\)-stable rank below by \(2r/3\).
Theorem 2.5 preserves it under extension to \(\mathbb C\), Theorem 5.4 gives supermultiplicativity there for grouped products, and Corollary 3.7 bounds the result above by complex slice rank.
The support program is Definition 4.3 on p. 14 with Theorem 4.4 on pp. 14–15 and the infimum over bases in Corollary 4.2.
The word “maximum” at the start of §4.1 conflicts with that infimum and is unused.
The rounding agrees with the three-site threshold construction in the proof of Proposition 4.9 up to permutation.
[Chen and Ye, Remark 5.5, (22)](https://arxiv.org/html/2409.04034v4#S5) compare a field with its algebraic closure, giving \(3/2\) in order three.
That display alone supplies neither the extension from \(\mathbb Q\) to \(\mathbb C\) nor the power bound.
[Tao, Lemma 1, (2)](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/) counts the nonzero diagonal coefficients over any field and applies to the three-site reduction over \(\mathbb F_2\).
These are statement and applicability checks with selected proof comparisons, without reliance on a complete external proof audit.

For additional attribution, the determinant bound is [Lin and Sinnamon, (1), p. 1](https://arxiv.org/pdf/2007.13155#page=1) on the positive definite Gram matrix of a nonzero square minor.
The fixed-field step matches [Milne, Fields and Galois Theory, Kea Books, 2022, Theorem 9.29, pp. 157–158](../../literature/pdf/Mil22.pdf#page=167) with perfect subfield \(\mathbb Q\) in algebraically closed \(\mathbb C\).
For finite entropy see [Madiman and Tetali, Lemma IV and the singleton specialization, pp. 4–5](https://arxiv.org/pdf/0901.0044#page=4).
Factoring joint probabilities gives the chain rule, and entropy concavity gives the conditioning inequality.
The binary estimate also matches [van Erven and Harremoës, Theorem 31, p. 17](https://arxiv.org/pdf/1206.2459#page=17) at order one with variation \(2|p-1/2|\) and divergence \((1-H_2(p))\ln2\).
These identifications leave no missing theorem in the direct argument.

### Calibration and independence of the proof

In [v7](../../claims/Yin_C_G0928_v7.md#packet) the congruence \(T_{2n}\equiv T_n^2\equiv T_n\bmod 2\) makes \((T_{2n}-T_n)/2\) integral.
The odd Hankel determinant permits inversion over \(R\).
The selected rows of \(HB\) reduce to the target columns because ternary digits give \(a_i+a_j=2a_k\) exactly on the diagonal.
Thus \(G=Y-U\) has the prescribed divisibility, and the two rounded simple terms give \(2^{3p+1}Z\) integral with \(L=U-Z\).
This verifies the example independently of v7's reverse reference to the cut bound.

I inspected [J205](../../computations/programs/Yin_J_G0205/readme.md#results) and its [verifier](../../computations/programs/Yin_J_G0205/verify.py), SHA-256 `DF5BC3FE1ACA27CF1818A1F3307B9D9ABFB0C271C198F8CBE49B5289E6960C10` for the program.
I ran `python -B mathematics/computations/programs/Yin_J_G0205/verify.py` from the repository root with Python 3.13.15.
I checked the trace recurrence against multiplication traces, the centered modular decoder, signed bounds from root bisection, strict rounding cells and division of the squared residual by \(K=4\).
For degrees ten and 28 respectively, the two odd determinants are \(-4940116089,-11226440937\).
At \(p=24\) and \(q\in\{1,8,160,512\}\) the eight rounded tests have \(b=73\) and \(\rho>11\).
Accounting for the powers of two in the reported shifts, the minimum of \(\lfloor10^6\rho\rfloor\) occurs at degree ten and \(q=1\) and equals \(11916165\).
This concerns the nonsingular centered tests only.
For instance the degree-ten unrounded rational decoder comparison has floor \(936734\) at shift zero and is a different experiment.

I then compared [R1676](Yin_R_G1676_v1.md#finding) for the packet and controls.
Its v8 coverage was partial and at a different hash beginning `CE06F98D`.
The present v8 includes the Theorem 2.1 attribution there requested.
The [v1 matrix test](../../claims/Yin_C_G0928_v1.md#statement) is motivation only.
Neither its disputed two-sided interpretation in [R1669](Yin_R_G1669_v1.md#finding) nor the [v10 correction reviewed in R1670](Yin_R_G1670_v1.md#finding) enters this proof.
There is no dependency cycle.
The finding covers the literal diagonal in the stated bases with one dyadic decomposition and the specified wire charges.
It does not cover additional shared factors, place-dependent lists, arbitrary planar bounds, or completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.
This is a mathematical review without proof-assistant certification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v8.md#statement) | Entire diagonal test, hypotheses and conclusions 1–3, including the quantifiers in (2) and (3). |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0928_v8.md#data) | Bases, dyadic decomposition, normalizations, slice covers and all stated bounds. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0928_v8.md#cuts) | Minor estimate (4), all singleton cuts, constants and rank-two consequence. |
| [Finding](#finding) | [Integral slices](../../claims/Yin_C_G0928_v8.md#integral) | Saturation, allocation, contracted rank and congruence, integral case (5). |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0928_v8.md#contraction) | Conditional law, variance, rank-weighted averaging and large coordinates in (6)–(8). |
| [Finding](#finding) | [Finite bound](../../claims/Yin_C_G0928_v8.md#uniform) | Single-bit argument at all scales, small precisions and strict constants. |
| [Finding](#finding) | [Vanishing errors](../../claims/Yin_C_G0928_v8.md#vanishing) | Block estimate (9), remainders, uniformity, two intervals and iterated limit. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0928_v8.md#powers) | Complete direct proof of (10) across fields for every grouped power, including zero. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0928_v8.md#weights) | Support minimization, flag uniqueness, rational descent and rounding. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_G0928_v8.md#scaling) | Attainment, derivatives, powers of row Gram matrices and projection bound. |
| [Finding](#finding) | [Wires](../../claims/Yin_C_G0928_v8.md#wires) | Single and mixed products, (12)–(13), conditional upper certificate and sequence contradiction. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0928_v8.md#scope) | External statements, alternative derivation of (10), attribution and limits on reuse. |
| [Finding](#finding) | [Spectral conventions](../literature/Ope26j/Yin_U001.md#ope26j-u001) | Conditional axioms and comparison parameters only, with the printed equation locator corrected above. |
| [Finding](#finding) | [Packet](../../claims/Yin_C_G0928_v7.md#packet) | Example only, from the odd determinant through the two rounded simple terms. |
| [Finding](#finding) | [Control results](../../computations/programs/Yin_J_G0205/readme.md#results) | Finite nonsingular centered errors cited in the introduction, with their actual normalization. |
| [Finding](#finding) | [Control program](../../computations/programs/Yin_J_G0205/verify.py) | Inspected and executed for those controls, with no inference to general scales. |
