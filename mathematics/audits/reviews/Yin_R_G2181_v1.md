---
author: Yin
---

# Independent review of shared prediction on overlapping periodic trajectories

## Finding

At 2026-12-26T15:26 UTC I found no mathematical gap in the [construction in C933 v145](../../claims/Yin_C_G0933_v145.md#statement), including the exact zeros, (4), the two ends of (5), and the simultaneous assertion (3).
The shrinking sequence in (3) is a hypothesis.
This review makes no Claim or Task decision and establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in the development or repair of the proof.
I received the fixed locator and digest, review questions, original objective and startup facts.
I verified the entire working file `mathematics/claims/Yin_C_G0933_v145.md`, lines 1–726, 40,236 bytes, SHA-256 `1FE05376A40DFBB172B59AE01C0B6532E65095DE1CDA1BEFB808D8F42859127D`.
I formed my initial findings from this text and the mathematical passages of its inputs before checking earlier decisions, source inspection evidence and the cited review findings and bindings.
I treated mentions of earlier reviews in the candidate as references to check.
I used no development dialogue or author defense and checked the comparison with v144 only after deriving the conclusions independently.

### The arithmetic and the trajectory count

A torsion root would force \(P\) to divide a polynomial \(z^k-1\).
The unit constant term makes the total positive and total negative logarithmic moduli equal in magnitude, so both rates are positive and at least \(\mu/d\).
The strict decreases in v35 (9) suffice for the conditional application.
The coefficient bounds give finiteness at each bounded degree when the logarithmic measure is at most \(\log 2\).
Failure of the gap forces infinitely many strict decreases below \(\log 2\).
At each such decrease a minimizer has the indicated degree, leading coefficient of modulus one and, after excluding a removable zero, constant coefficient of modulus one.
Additivity on integer factors would give a lower-degree positive competitor for any proper factorization.
No reciprocity or condition on powers is needed.

In the pairing on \(O=\mathbb Z[\alpha]\), multiplication by \(\alpha\) corresponds to the forward shift on characters.
The equations at all shifts kill the whole ideal \(\Phi_{qr}(\alpha^N)O\), which contains \((\alpha^n-1)O\).
Conversely a character of the resulting quotient gives all the required coordinates.
For the multiplication matrix \(D_0\), pairing integrally with \(D_0^{-\mathsf T}\mathbb Z^d\) means membership in \(D_0\mathbb Z^d\).
Thus the stated ideal is exactly the annihilator, also for a nonmaximal order.
Evaluation in all embeddings gives (7), with no zero factor.
Take \(N-1\) to be the difference of successive exponents along one convergent subsequence of the neutral powers with gaps tending to infinity.
Then \(\beta^N\to\beta\) at each neutral root, so every neutral factor has a positive limiting modulus.
The inside and outside factors give (8) by their constant and leading terms.
The integer Bézout relations force each component of the addition kernel into \(m_r\)-torsion.
The first \(d\) entries then bound the fiber size by \(\prod_r m_r^d\), giving precisely the loss allowed in (9).

For each primitive \(qr\)-th root \(\zeta\), the congruences defining the row shifts give \(\zeta^{k_q}\) and \(\zeta^{k_B}\) of orders \(q\) and \(r\), respectively.
This proves both identities in (10), including the constant sequence for \(r=1\) and the trivial second shift for \(B=1\).
The monic recurrence in \(b\) has bounded integer coefficients on the finite range used for each fixed \(Q\).
In the time direction evaluation of the power remainders gives rows \((\beta^i)_{i<m}\).
For the evaluation matrix \(V\), the product of those row norms bounds \(|\det V|\sqrt{\det G_m}\).
Dividing by the fixed nonzero \(|\det V|\) gives \(\sqrt{\det G_m}\le C_P m^{d/2}e^{m\mu}\) as in v66 (13).
The first \(d\) observations give \(G_m\ge I\).
The ellipsoids of radius \(N^{-2}/2\) in this norm therefore project injectively, and an intersection would put two selected strings at maximum distance less than \(N^{-2}\).
Their volumes give (11) for open strings, with no periodicity requirement on the covering centers.

### The laws and the information in one observation

For two independent uniform points the chance of matching every center is the sum of squared list probabilities, at least the reciprocal list count.
Their difference is uniform before this restriction.
On a match the \(O_Q(N)\) factors in (13) together lose only \(O_Q(N\cdot N^2 N^{-4})\) in the logarithm.
This bounds \(Z_r/|U_r|\) from below.
Since each positive atom is at most \(1/Z_r\), summing (14) and using (9) gives the required lower bound for the entropy of the sum.

With one factor removed, each Fourier integral of the remaining weighted image is a nonnegative sum of character averages equal to zero or one.
The coefficient ratio preceding (15) is smallest at zero and the new end coefficients are nonnegative.
Consequently the weighted mean of \(\sin^2(\pi u)\) is at most \(1/(2(M+1))\), giving the upper bound \(1/(8(M+1))\) for the mean squared circular distance.
The denominator has a positive contribution at zero on the finite group.
Integer combinations in \(b\), addition in \(r\) and the zero row sum give (16) and the last-row error by the \(L^2\) triangle inequality.
Since \(F_r(0)=1\), a uniform coset law here would be uniform on a subgroup.
The nonzero means of the tested characters would make them trivial there.
The first \(d\) equalities with \(a=1,b=0\) propagate around the period, forcing \(qx=0\) by (10).
The resulting entropy bound \(d\log q\) contradicts (14) for each fixed input as \(N\) increases.

The true anchor has a center within \(N^{-2}\).
Nearest selection in (18) therefore costs at most this error plus twice the maximum weighted noise.
Its expected squared error in that metric is \(O(N^{-2})\) by (15) for Haar measure and \(\sum_s w_s^2=O(1)\).
The floor \(N^{-1/2}\) and the end weights at least \(1/d\) give the two scales in (20) after including the contrasts.
In particular the expected maximum squared contrast is bounded by the sum of \(O_Q(N)\) second moments.
The estimator for the last row uses the integer multiplier \(-(q-1)\).
Taking the real correlation in (1) proves uniform prediction throughout the initial intervals.

On the good event, two sums with the same \(W\) and the same \(B(q-1)\) tail labels differ by at most \(2\epsilon\) in the windows and \(2(q-1)N^{-2}\) throughout the tails by (10).
The centered lift of the difference has image under \(P(S)\) integral and strictly smaller than one in maximum norm, including at the row boundaries.
Real invertibility forces equality of the sums.
The flag costs at most \(\log 2\), and the bad event costs \(O_{P,Q}(N^{-1})(n\mu+d\log 2)=O_{P,Q}(1)\) in expectation.
Thus (11) bounds \(H(X\mid W)\) by \((q-1)B(N-L)\mu+O_{P,Q}(\log N)\).
Subtracting from the lower bound for \(H(X)\) leaves \(BL\mu-O_{P,Q}(\log N)\) for \(I(X;W)\).
The finite range of \(W\) gives the matching upper bound on \(H(W)\), hence also the upper bound on \(H(X)\) in (4).
The noise and the fixed Borel selection give the same conditional distribution of \(W\) for every decomposition of \(X\).
It follows that \(I(\mathbf X;W)=I(X;W)\) exactly after discretization.

### Exact cancellation

Expanding the translated noise densities before integration in (21) shows that the cell can affect coefficients but cannot introduce frequencies.
After fixing the other points, all \(B\) anchors at a given time act on row zero of \(U_1\) by its period \(qN\).
The differences contribute at most \(2(q-2)M\) and the anchors at most \(BM\) to the sum of absolute frequencies at that time.
Without the observation the row coefficients sum to zero separately at each time.
Orthogonality in (22) is applied to counting measure on \(U_1\) after including its density in this expansion.

If a surviving evaluation \(T(\alpha)\) were nonzero, its principal index would be at least \(|U_1|\) and at most \(J_N^d e^{((q-2)N+m)\mu}\).
The strict margin in (25) excludes this.
With the total evaluation zero, take the highest row \(k\) with nonzero evaluation.
For \(k=0\) there is immediate contradiction.
For \(k>0\) division by \(\beta^{kN}\) at every exterior conjugate bounds that row by \(J_N|\beta|^{m-N}\), since all higher rows vanish at every conjugate.
The other embeddings cost at most \(J_N\) each.
The resulting nonzero integral norm would be at most \(J_N^d e^{-(N-m)\mu}<1\).
This verifies both steps of (26), including neutral embeddings.

For \(t<L\) the margin is \(N-L+1\).
In the gap take \(m=t\) for \(u\le v\), and multiply by the unit \(\alpha^v\) for \(v<u\).
Then \(s+v\le N-u<N\), and the test moves to the next row at zero, with the wrap justified by \(\alpha^{qN}=1\) modulo the annihilator.
The margin is \(\max(u,v)\) in either orientation, eventually sufficient for (26).
Summing the required row zeros in the unconditional case leaves \(c_*\alpha^t\) or \(c_*\), with \(c_*\in\{1,-(q-1)\}\).
Both are impossible, proving (29) already on \(U_1\) and hence for the independent sum.

For a term to survive in an observed cell, evaluate a row with tested coefficient of modulus one at the extreme exterior or interior embedding.
Dividing by the modulus of the monomial at the nearer window end gives the corresponding necessary inequality in (30).
Failure kills the joint moment for every cell even with the other points fixed, so the conditional moment vanishes almost surely.
For a changed budget \(M'\), either the strict index margin fails or the geometric bound applies.
Solving those alternatives gives the minimum in (30a).
When \(u,v\ge\delta N\), using \(q+DLM'\le(q+DN)M'\) and \(\rho_\pm\ge\mu/d\) gives its logarithmic consequence at the specified support.

### The logarithmic prediction interval

For (31) the squared \(L^2(\sigma)\) norm is a quadratic form with nonnegative entries in the Fourier coefficients.
The omitted left indices split uniquely as \(l-i-kN\) with \(0\le i<N\) and \(k\ge p\).
After translation by \(kN\) their coefficients are at most \(e^{-k^2 N^2/(M+1)}\le e^{-k^2/2}\) times the corresponding coefficients of \(f\).
Reflection gives the same bound on the right, also for odd \(M\).
The triangle inequality followed by Cauchy–Schwarz on the squared moduli gives the relative error \(2\varepsilon_p\) against the full mass.
The strict cutoffs give degree at most \(\min(M,2pN)\).

In a single replacement in \(F_1\) the integral of the absolute weight difference over the whole subgroup equals that for the removed coordinate against the image weighted by the other factors.
Those factors retain nonnegative Fourier coefficients and positive value at zero.
Normalization therefore costs at most \(2\varepsilon_{p_s}\) in total variation per replacement, and the same argument applies separately to the independent noise densities with Haar base.
Using \(p_s=p+\nu_s\), each depth occurs at most twice.
The unchanged map to \((X,W)\) contracts total variation.
By the cell sum in (1), the change of \(A_j\) is at most twice this distance, hence bounded by the left side of (32).
This avoids any division by individual cell probabilities.
For fixed \(Q,\tau\), choosing \(p\) once makes a zero of the modified conditional moment sufficient for \(A_j<\tau\) in the original law.

The modified support still satisfies (26) with the old budget.
In (30) its finer bound at distance \(k\) from the relevant end is \(2DN(p+k)\), giving \(e^{\rho h_*}\le 2DNp/(1-e^{-\rho})^2\) for survival.
This proves (33).
Conversely the chronological state matrix and its inverse are integral, and the distinct-root eigenbasis gives (34) in both directions.
Advancing \(u\) steps from the state ending at \(L-1\) ends at \(t\).
Going back \(v\) steps from the state beginning at the next row starts at \(t\), advancing both row labels to select that initial state even across the period boundary.
The expected squared maximum of the \(d\) centered starting errors is \(O_{P,Q}(N^{-2})\) by the end estimate in (20).
Applying the appropriate matrix power to these errors gives valid lifts of the extrapolation errors.
The resulting correlation loss is at most \(C'_{P,Q}N^{-2}e^{2\rho h_*}\), giving (35) with the stated factor \(1/2\) in the logarithmic correction.
For each fixed \(0<\tau<1\), each end therefore contributes \(\rho_\pm^{-1}\log N+O_{P,Q,\tau}(1)\) positions.
The two ranges are eventually disjoint because \(N-L\) grows linearly.
Rounding and any holes between the two bounds cost only a bounded count.
The sharper threshold estimate does not assert exact cancellation immediately outside those ranges.

### Order of limits and source scope

For fixed \(P,q,B,\theta\) the period subsequence can meet every large-\(N\) requirement, including \(L,N-L\ge d\) and the nonuniformity test.
For the diagonal argument first fix \(P_i\), the primorial \(B_i\) and \(q_i>\max(i,2)\) prime.
Then choose \(N_i\) along the corresponding returns, absorbing the errors in (4), (8) and the degree condition at scale \(\lambda_i\).
The exact exclusion (30) leaves only \(O_{P_i,Q_i}(\log N_i)\) possible gap positions per row.
Requiring their fraction and the initial prediction loss each to be at most \(1/i\) gives
\[
  \frac{L_i}{N_i}\le\eta_\tau(W_i)\le\frac{L_i}{N_i}+\frac1i
  \qquad\text{once }1-1/i\ge\tau>0.
\]
Thus one sequence works for every fixed threshold below one without a uniform truncation parameter.
For threshold one, a positive-probability cell has positive Haar measure, and every translated noise density is positive almost everywhere.
Each such cell retains all input phases, at least two at each position by (29), so every conditional mean has modulus strictly below one.

The Euler product contains the harmonic sum through \(i\), and \(\varphi(r)\le\varphi(B_i)\) for every divisor.
It follows from (8) that the largest normalized subgroup logarithm is at most \(\varphi(B_i)/B_i+o(1)\to0\).
The total tends to one by (4).
The normalized information is \(L_i/(q_iN_i)+o(1)\to0\), while the normalized output entropy tends to \(1-\theta\).
No bound on how fast the constants grow with \(i\) enters these limits.

I found the source evidence sufficient for the uses here.
I checked the local U records for Smy08, arXiv:math/0701397v2, opening measure definitions in the inspected Sections 1–4, and Li26, arXiv:2609.01529v2, definitions on p. 1.
The inputs are total log measure with the leading coefficient included and Shannon entropy of finite laws in nats.
No external entropy comparison, resultant multiplicity claim or external proof is required.
I did not re-audit the original publications.
The cited findings on v35, v66 and v143 cover the indicated earlier interfaces.
For constant \(W\) the threshold defined using (1) is precisely the one in v143 (4).
At fixed positive threshold (2) also meets v144's smallness hypotheses, and its total subgroup logarithm is at most \(\lambda+o(\lambda)\).
These comparisons and the examples in the last section supply no premise of the construction.
This is a mathematical review at the fixed input, without formal verification or a full-chain completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0933_v145.md#statement) | Quantifiers in (3), fixed-input assertions (4)–(5), simultaneous thresholds and dependence of constants. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v145.md#origin) | Distinction between the motivating question and the mathematical inputs only. |
| [Finding](#finding) | [Prediction test](../../claims/Yin_C_G0933_v145.md#test) | Monic irreducible polynomial with unit constant term, normalizations, order of averaging and thresholding, and conditions (1)–(2). |
| [Finding](#finding) | [Subgroups](../../claims/Yin_C_G0933_v145.md#periods) | Full annihilator, group orders, simultaneous neutral returns, overlaps and entropy loss in (6)–(9). |
| [Finding](#finding) | [Rows and covers](../../claims/Yin_C_G0933_v145.md#rows) | Chinese remainder labels, both relations in (10), and the open-string cover (11). |
| [Finding](#finding) | [Difference laws](../../claims/Yin_C_G0933_v145.md#law) | Finite Fourier expansion, normalized laws, collision count and entropy lower bound (12)–(14). |
| [Finding](#finding) | [Accuracy](../../claims/Yin_C_G0933_v145.md#accuracy) | Fourier signs, (15)–(16), propagation and exclusion of uniform cosets. |
| [Finding](#finding) | [Common observation](../../claims/Yin_C_G0933_v145.md#observation) | Noise, fixed cells, range and the two error scales in (17)–(20). |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_G0933_v145.md#entropy) | Good-event uniqueness, complement cost, entropy of the sum and information equality after rounding. |
| [Finding](#finding) | [Observation frequencies](../../claims/Yin_C_G0933_v145.md#bandwidth) | Cell integration, reduction to the first component and coefficients in (21)–(24). |
| [Finding](#finding) | [Two norms](../../claims/Yin_C_G0933_v145.md#determinant) | Strict index margin and individual row vanishing in (25)–(26). |
| [Finding](#finding) | [Exact zeros](../../claims/Yin_C_G0933_v145.md#zero) | Both orientations, wrap, unconditional cancellation, cellwise exclusion and (30a). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0933_v145.md#truncate) | Relative approximation (31), successive normalization, total variation and (32). |
| [Finding](#finding) | [Prediction distances](../../claims/Yin_C_G0933_v145.md#returns) | Weighted frequencies, both chronological extrapolations, (33)–(35) and count (5). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v145.md#limits) | Choice of periods after fixing inputs, subgroup sizes, simultaneous thresholds and endpoint one. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v145.md#scope) | Comparison statements and limits on what the construction demonstrates. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm of the full root product, multiplicativity and coefficient bound. |
| [Finding](#finding) | [Smy08 source](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and recorded inspection of the normalization passages. |
| [Finding](#finding) | [Li26 entropy](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite Shannon convention only, excluding the fair Bernoulli comparison. |
| [Finding](#finding) | [Li26 source](../literature/Li26/Yin_U001.md#li26-u001) | Edition and recorded inspection of the definitions on p. 1. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases in (9) through the reduction to monic irreducible units. |
| [Finding](#finding) | [v66 periodic pairing](../../claims/Yin_C_G0933_v66.md#periodic) | Forward shift, finite duality, recurrence and small periodic lift separation. |
| [Finding](#finding) | [v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Distinct-root specialization of (13) with length \(m\). |
| [Finding](#finding) | [v113 group order](../../claims/Yin_C_G0933_v113.md#order) | Identity (6) for arbitrary periods without the subsequent prime restriction. |
| [Finding](#finding) | [v113 ellipsoids](../../claims/Yin_C_G0933_v113.md#volume) | Geometric comparison for the volume calculation, with open strings checked separately. |
| [Finding](#finding) | [v143 quotient](../../claims/Yin_C_G0933_v143.md#quotient) | Annihilator index on a shift-invariant subgroup. |
| [Finding](#finding) | [v143 window](../../claims/Yin_C_G0933_v143.md#window) | Principal ideal index inequality only, independent of the binary mask estimate. |
| [Finding](#finding) | [v143 periods](../../claims/Yin_C_G0933_v143.md#lifts) | Finite Euler product inequality applied to the primorial. |
| [Finding](#finding) | [v90 Fourier signs](../../claims/Yin_C_G0933_v90.md#elementary) | Comparison of nonnegative character expansions only. |
| [Finding](#finding) | [v140 separation](../../claims/Yin_C_G0933_v140.md#alphabet) | Comparison of polynomial separation and norm arguments near (8)–(9). |
| [Finding](#finding) | [v143 unconditional bound](../../claims/Yin_C_G0933_v143.md#statement) | Constant observation case of (4) and the scope of unconditional bias. |
| [Finding](#finding) | [v144 shared bound](../../claims/Yin_C_G0933_v144.md#statement) | Fixed-threshold comparison of hypotheses and conclusion only. |
| [Finding](#finding) | [v68 interior](../../claims/Yin_C_G0933_v68.md#interior) | Comparison with translation of binary sums in the order. |
| [Finding](#finding) | [v76 translates](../../claims/Yin_C_G0933_v76.md#translates) | Comparison with phase estimation using independent copies and entropy growth. |
| [Finding](#finding) | [v138 reflection](../../claims/Yin_C_G0933_v138.md#limit) | Comparison with the specified conditional laws at odd prime periods. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record passage and R1890. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the evaluation and periodic passages and R2008. |
| [Finding](#finding) | [v113 selection](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected order and volume passages at their indicated scopes. |
| [Finding](#finding) | [v143 selection](../../claims/Yin_C_G0933_v143.md#decision-bias-in-independent-components) | Selected subgroup, period and threshold passages and R2179. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and binding for the record reduction in v35. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent finding and bindings for v66 (13), periodic pairing and separation. |
| [Finding](#finding) | [R2179](Yin_R_G2179_v1.md#finding) | Independent finding and bindings for v143 (4), the subgroup index and period examples. |
