---
author: Yin
---

# Independent review of the three-choice bound for long returns

<a id="finding"></a>
## The exceptional words and their contribution to the mean

At 2026-12-29T22:20 UTC I found the full statement and argument of [C987 v8](../../claims/Yin_C_G0987_v8.md#statement) valid at their stated scope.
I checked the 10,721 bytes with SHA-256 `AE2AD028890DD1E2A9BF6F70AB45F92E95EA3BC33D73817A79DE16A1204CD3BF`.
I worked as an isolated Codex reviewer for Sheng Yin outside development and repair of the proof.
I formed and reported my initial findings from the candidate before checking its mathematical inputs, their assessment decisions or earlier reviews.
I received no development discussion or author defense.
This review concerns an intermediate Claim and gives no Task completion judgment.

### The two measures on the words

The power basis identifies both equations with equations on the integral columns of v1, and positive measure excludes a root of unity.
For a fixed polynomial, concatenation of two zero residues preserves zero after multiplication of the second by the appropriate power of \(X\).
Restoring the factor \(e^{nt}\) in C933 v90 thus gives \(p_P(t)=\sup_{n\ge1}n^{-1}\log Z_n(t)\).
The fixed-input limits in C933 v136 precede the shrinking sequence, giving \(0\le\log Z(\mu)\le n p_P(\mu)=o(a)\) at every chosen length.

Fix the sequence and the three probabilities.
Failure of uniformity in (1) gives arbitrarily late violations for each \(\eta=c=1/m\), with a triple chosen at each selected index.
The logarithmic cost of retaining one length is \(O(\log(2+a))=o(a)\), and \(k/a\to1\) along this subsequence.
The length may have either parity.
For v5 (3) the antipodal coupling separates the atoms, and multiplication by their nonzero difference has full rational rank, so the two torus arguments have product Haar law.
The bound at \(b=2\) therefore requires no size restriction on the multipliers.
Dividing by \(Z(\mu)\) gives (2), and the cutoff there discards at most half the original probability of \(\mathcal V\).

Summing the colored weights over one retained word gives \(Z(\mu)\mathbb P_\mu(W)2^k f(W)\).
Both bounds in (3) now give total weight \(\exp(o(a))\), while the upper bound alone transfers rare events.
After centering at \(\mu|J|\), the field estimate gives a logarithmic upper bound \((e^u-1-u-u\epsilon)a+o(a)\) for the exceptional weight.
A small fixed \(u>0\) makes the coefficient negative uniformly in each prescribed set.

### The targets and the three count laws

Solving for the first two sums with the third fixed gives exactly the displayed \(c_i\).
All three are nonzero and the target images are integral by construction.
The weight and length hypotheses of v6 apply with arbitrary restrictions and distinguishable occurrences.
The uniform bounds there give (5) since \(\gamma_i\mu/2=\pi_i\mu\).
Taking the full target set in v6 (4) gives the energy lower bound before extraction.

I verified the source identification and application against the corrected author preprint of Tao, arXiv:math/0601431v3, dated 26 October 2011.
Example 2.3 and the constant conventions on page 4 allow counting measure on the infinite discrete group \(O\) with absolute constants.
Definition 4.1 and Remark 4.2 on page 9 count exactly the ordered quadruples of v6.
In Theorem 5.4 (i) to (iv) on pages 17–18 take \(K=\max(2,|B|^3/E(B,B))=\exp(o(a))\).
The intersection \(B'=B\cap(x+H)\) retains at least \(|B|\exp(-o(a))\) elements, and both \(|H|/|B|\) and the approximation parameter are at most \(\exp(o(a))\).
Definition 3.8 on page 7 gives \(B'+B'\subseteq 2x+H+H\) of size at most \(|B'|\exp(o(a))\).
I accept this external theorem at statement level and did not audit its proof.

Multiplication by \(c_i\) preserves cardinality and commutes with addition in the field even when it does not preserve the whole order.
Summing the uniform joint weights on this one \(B'\) leaves \(\mathcal W'\) of weight \(\exp(o(a))\).
Summing (5) gives the unrestricted weight \(\exp(\gamma_i a/2+o(a))\) on each image.
Thus both hypotheses of v7 (3) hold with \(h=1/2\) and fixed \(1/2<\gamma_i<1\).
Each set \(A_i\) in its conclusion works for all \(J\).
The exponent for each exceptional single-color weight follows by absorbing the \(o(a)\) in its normalization into the positive loss.

For any fixed ordered subwords the interleaving factor is \(k!/\prod_i\ell_i!\), including repeated labels.
Relaxing the length restrictions after this cancellation only increases the weight.
At each target the two unrestricted factors for the other colors have logarithm \(-\gamma_i a/2+o(a)\) because \(\sum_m\gamma_m=2\).
The remaining restricted single-color weights sum without duplication by injectivity of \(t\mapsto c_it\).
This gives an exponential loss for each \(\mathcal D_i\) without assuming independence after restriction.

### A fixed excess and the conditional laws

Every singleton weight is at most \(1-\delta\) and each pair is two minus the omitted singleton, hence at least \(1+\delta\).
The empty and full choices also avoid one by at least \(\delta\).
For equal probabilities exact agreement would require multiplicity \(3/2\).
Since \(\sum_j(r_j-1)=o(n)\), the positive part sums to at least \(\delta n/2-o(n)\).
Its support \(J\) is fixed before sampling a word.
The supremum outside the probability in v7 is sufficient for this choice and requires no union over subsets.
Off all three exceptional sets the excess over \(\mu|J|\) is at least \((\delta/2-3\epsilon)a-o(a)>\epsilon a\) for \(\epsilon=\delta/16\).
Thus four exponentially small weights cover \(\mathcal W'\), a contradiction even if the localization exponents depend on the selected subsequence.

Every even length admits opposite pairs.
In v5 (2) the scalar coefficient at \(k\sim a\) is \(\exp(o(a))\) since \(\mathcal I_+(k/a)\to0\).
For \(b=1\) the coefficient is independent of the multiplier law, so one may use the three powers to meet the representation hypothesis.
Division by \(Z(\mu)\) still leaves \(\exp(o(a))\), and the conditional law is uniform for every \(t>0\).
This proves exponential rarity after conditioning.
The distinct powers \(1,\alpha,\alpha^2\) have \(H_*=2=o(n)\) and \(B_*=1\).
Their \(b=2\) coefficient divided by \(2^k C_1(k)\) gives mean \(2^{-k}\exp(o(a))\).
The complementary contribution divided by this mean is at most \(\exp(-\eta a+o(a))\).

In the unequal experiment of v1 the first word is longer and lies in the fixed length window with probability tending to one.
Before comparing lengths the density of the first word relative to \(\mathbb P_\mu\) on that window is at most \(\exp((1+\eta)r^4a)\) by positivity of the partition series.
This costs only \(\exp(o(a))\) in (1).
Adding the probability that the first word is shorter or tied still gives a vanishing exceptional probability for the longer word.
The two upper bounds for the weighted moments in v1 remain open, as does the distribution of the shifted sum away from zero.

### Evidence and limits

I found the source evidence sufficient for these uses.
I matched the mathematical bodies before assessment to the digests and applicable independent bindings listed below, using the final LF variant for v5.
I checked the selected proved decisions, including the adoption of v7 after my initial inspection of its unchanged proof.
I used the accepted critical pressure theorem without repeating the underlying proof audits.
I did not review strategy, development history, unrelated conclusions of the earlier Claims or the proofs of their external inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0987_v8.md#origin) | Three-shift mean, common targets, extraction, localization and multiplicity for equal colors, excluding development and Task history. |
| [Finding](#finding) | [Long returns](../../claims/Yin_C_G0987_v8.md#statement) | All specified shrinking sequences, fixed \(1/4<\pi_i<1/2\) summing to one, uniformity over distinct varying multipliers, (1), the three powers, conditional claims for every even \(k\sim a\) and every \(t>0\), and the longer word. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0987_v8.md#selection) | Negation of the uniform estimate, choice of one length, (2)–(4), retained mass and the scope of each test set. |
| [Finding](#finding) | [Targets](../../claims/Yin_C_G0987_v8.md#targets) | Both equations, the length triple, uniform weights in (5), ordered energy, polynomial extraction, integral images and retained weight. |
| [Finding](#finding) | [Position counts](../../claims/Yin_C_G0987_v8.md#counts) | Both hypotheses of localization, all-length single-word law, interleaving, exponent cancellation and uniformity for individual sets. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0987_v8.md#imbalance) | All eight membership patterns, total discrepancy, positive part, choice of tolerance and contradiction. |
| [Finding](#finding) | [Conditional conclusions](../../claims/Yin_C_G0987_v8.md#laws) | Conditioning cost, exponential rarity, fraction of the mean, change of density and limits of the zero test. |
| [Finding](#finding) | [Ordered words](../../claims/Yin_C_G0987_v1.md#statement) | Haar and ordered weight conventions in (1), pressure regime and unequal-intensity experiment with (3) and (5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Power basis, total logarithmic measure, nonzero nontorsion root, length regime and pressure comparison. |
| [Finding](#finding) | [Field bound](../../claims/Yin_C_G0987_v1.md#counts) | One-return exponential moment for each fixed set at critical intensity. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0987_v1.md#ends) | Long and short lengths at the two tilted intensities. |
| [Finding](#finding) | [Longer word](../../claims/Yin_C_G0987_v1.md#unequal) | High probability of positive difference and of the length restrictions. |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | Two distinct upper estimates left open, for comparison only. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0987_v5.md#statement) | Atom and short representation hypotheses, (2) for \(b=1,2\), compact ratio ranges and conditional means at all positive intensities. |
| [Finding](#finding) | [Two equations](../../claims/Yin_C_G0987_v5.md#basis) | Equation (3) for \(b=2\) on the full label set without a size restriction on the multipliers. |
| [Finding](#finding) | [Even powers](../../claims/Yin_C_G0987_v5.md#even) | Lower estimate and normalization of the two relevant coefficients for \(k\sim a\). |
| [Finding](#finding) | [Common targets](../../claims/Yin_C_G0987_v6.md#statement) | Arbitrarily restricted collections, both parities, (1)–(4), uniform single-color weights and ordered energy. |
| [Finding](#finding) | [Interleaving](../../claims/Yin_C_G0987_v6.md#grouping) | Multinomial identity and restriction in (5) with a count event on one subword. |
| [Finding](#finding) | [Fourier estimates](../../claims/Yin_C_G0987_v6.md#fourier) | Two slopes in (9) in the strict probability range and attainment of the length bounds. |
| [Finding](#finding) | [Target rates](../../claims/Yin_C_G0987_v6.md#equality) | Joint equality and uniform unrestricted rates at exponent one half. |
| [Finding](#finding) | [Quadruples](../../claims/Yin_C_G0987_v6.md#energy) | Fourth moment for the full selected target set before extraction. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0987_v7.md#statement) | Both conditions in (3) and the uniform individual count bound (4) at \(h=1/2\) and each \(\lambda=\gamma_i\). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0987_v7.md#upper) | Pressure and target weight hypotheses, Fourier range and mass at equality. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0987_v7.md#differences) | Difference volume from small doubling and positive kernel estimate. |
| [Finding](#finding) | [One set](../../claims/Yin_C_G0987_v7.md#positions) | Choice of positions independent of the test set and tolerance. |
| [Finding](#finding) | [Disjoint tests](../../claims/Yin_C_G0987_v7.md#transfer) | Uniformity for varying subsets outside the fixed positions. |
| [Finding](#finding) | [Two tails](../../claims/Yin_C_G0987_v7.md#counts) | All-length normalization, upper tail, downward tilt and complementary lower tail. |
| [Finding](#finding) | [Tao edition](../literature/Tao08/readme.md#edition) | Corrected author preprint v3, 26 October 2011, including the discrete convention on page 4. |
| [Finding](#finding) | [Energy extraction](../literature/Tao08/Yin_U001.md#energy) | Definitions 3.8 and 4.1, Remark 4.2 and Theorem 5.4 (i) to (iv) on pages 7, 9 and 17–18 at statement level. |
| [Finding](#finding) | [Pressure convention](../../claims/Yin_C_G0933_v90.md#statement) | Normalization of the finite integral only. |
| [Finding](#finding) | [Concatenation](../../claims/Yin_C_G0933_v90.md#elementary) | Length supremum for arbitrary monic inputs. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1) at positive shrinking total measure and uniform finite-length consequence. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Successive length limits at each fixed input. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of v1, including the record specialization, counts and unequal experiment. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Independent coverage of v5 (1)–(4) and conditioning. |
| [Finding](#finding) | [R2768](Yin_R_G2768_v1.md#finding) | Independent coverage of v6 target weights, interleavings and energy. |
| [Finding](#finding) | [R2769](Yin_R_G2769_v1.md#finding) | Independent coverage of v7 under the two hypotheses of (3), with the supremum outside the probability. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage of C933 v90 normalization and concatenation. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of C933 v136 unrestricted pressure estimate and limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of the same pressure theorem at all finite lengths. |
