---
author: Yin
---

# A prescribed second sum on a long return

<a id="finding"></a>
## Independent assessment of the exponential bound

At 2026-12-29T23:04 UTC I found the full mathematical statement and argument of [C987 v14](../../claims/Yin_C_G0987_v14.md#statement) valid at SHA-256 `3E9F39416F2F2804B36F25F29C2BD0DA84F196C9CB769D114B5C323CE17279EC`.
I reviewed this intermediate Claim as an isolated agent for Yin with no part in developing the proof.
I formed and reported my initial findings from the fixed text and necessary mathematical inputs before consulting their assessments and selected reviews.
I received no development discussion, author defense or prior verdict for that initial check.

### Selection and the two equations

The ordered expansion has absolute majorant \(e^{2a}\), and taking the Fourier coefficient at \((0,b)\) multiplies the original weight by \(2^K f_b(W)\).
For a distinct pair, subtracting the first projection from the second exhibits the nonsingular difference matrix and hence product Haar law.
The antipodal coupling gives distinct values even at mass \(1/2\), so Jensen gives the same \(Z^2\) bound for the binary collision test.
The two tests can be truncated together at \(4Z\) divided by the probability of the selected length and event, since each normalized expectation is at most \(Z\).

If common constants failed for fixed \(\sigma,\kappa\), the diagonal choice could force \(a\to\infty\), \(\log Z/a\to0\) and vanishing loss in both exponents.
For \(0\le p\le1\), \(e^{tp}-1\le p(e^t-1)\) controls each field increase independently of the sign of its cosine.
At \(t=\log 2\) the resulting length tail costs \((2\log 2-1)a\) in the exponent.
Selecting one of the remaining lengths costs \(O(\log(2+a))\), leaving \(k\asymp a\) and a subsequential \(h\in[\sigma/2,1]\).
The lower threshold and simultaneous truncation give (4) uniformly on the retained words.

### Transfer to a single set of pairs

The auxiliary label has insertion weight \(1/(k+1)\) at each possible place, including when its zero column coincides with another column.
The separate label and fixed negative sign give exactly the required marginal on deletion.
The weighted size is \(n+1/\mu\), the new scale is \(a+1\), and the pressure integral at \(2\mu\) lies between one and \(e^2 Z^2\).
The extra cosine changes the normalized field by \(O(1/a)\).
Thus v13 applies to the indicator of the selected augmented returns, with the same limiting ratio \(h\).

In v13 the completion ratio lies in \([0,1]\) and its denominator is positive by sign reversal.
The central split costs at most a factor \(k+2\) for the augmented length, and the shifted power localizes the norm before a test is chosen.
The tilt has negative linear coefficient for each fixed count deficit, and conditioning the sample on its size costs only the reciprocal central binomial probability.
This permits the later test from v12.
There the lower coupling masses and fixed margin give three distinct projections, and the two restricted translations give overlap on the required exponential scale.
The positive kernel bound applies simultaneously before the phase cutoff, so the resulting single \(A\) works on a subset of the original \(E\) of the same exponential rate even at \(h=1\).
The argument uses no lower bound on individual positive atom sizes.

With \(z=h\) and the extra label excluded from the test, the count threshold \(T=(2h-\epsilon_{a+1})(a+1)\) satisfies \(T/k\to1\).
Deletion preserves that count, so \(m=\lceil\max(0,k-T)\rceil=o(k)\) gives (5).
The resulting \(p_j\) are fixed across words, and \(\mu\sum_jp_j=ha+o(a)\).
The marginal density bound \(Z2^kf_b(W)=\exp(o(a))\) on the selected words makes every fixed positive excess negligible relative to (5).
Taking the tolerances successively justifies (6) without a union bound over possible \(A\).

### Restrictions and the extra cost

Fixing an exceptional set loses only \(\exp(o(k))\) as a factor.
The remaining mass is at most \(Z2^k\) times the largest joint probability in (7).
For a maximizing word the product of the restricted masses bounds that probability from above and is itself at most \(2^{-k}\exp(o(k))\) by the arithmetic and geometric mean inequality.
This leaves conditional success at least \(\exp(-o(k))\).
Since \((\log p)''\le-1\) on \((0,1]\), summing the tangent bound with quadratic remainder at \(1/2\) gives the claimed \(o(k)\) sum of squared deviations.
For all but \(o(k)\) positions in \(D\), \(p_i'\ge1/2-\kappa/2\), so the probability of two distinct allowed draws is at least \(p_i'(p_i'-\max_u\pi_u)\ge\kappa/8\).
Consequently the mean size of \(J_{uv}\) is at least \((k-o(k))\kappa/8\), which forces probability at least \(\kappa/32\) of size at least \(k\kappa/32\).

In (8) the omitted factors \((p_i')^{-2}\) are at least one, and discarding pairs outside \(\mathcal B\) decreases the nonnegative deficit.
Convexity bounds the exponential of the conditional mean by the conditional mean of the exponential, with a single pair used throughout each product.
For every such pair the transpose difference preserves Haar law by surjectivity.
Matching independent binary choices off a subset \(S\) has probability \(2^{|S|-k}\), giving the same collision bound for all subsets after division by this factor.
The chord bound therefore integrates to at most \(\exp(o(k))(1-\lambda/2)^{|J_{uv}|}\), uniformly with \(\lambda\ge1-e^{-\kappa/32}\).
This contradicts the conditional lower bound, irrespective of the exceptional choices or target.
A prescribed family of \(\exp(o(a))\) targets costs only \(o(a)\) in the exponent.

### Powers, inverse shifts and sharpness

In the record regime the pressure supremum gives \(\log Z(\mu)\le n p_P(\mu)=o(a)\) after the length limit at fixed \(P\).
The power basis gives integral multiplication matrices, and every nonzero field difference acts invertibly over the rationals.
The constant coefficient gives a unit and positive measure excludes finite order.
Thus distinct differences of displacements give distinct powers even for negative exponents.
Each difference mass is bounded by the squared norm of the displacement law by Cauchy–Schwarz.
A fresh inverse mask gives \(\mathbb E[q_Y(b)\mid W]=f_b(W)\), so halving the gain costs at most \(e^{-\delta\sigma a/2}\) in conditional probability off the exceptional event.
No displacement window occurs in this calculation.

At zero target every constant multiplier works.
For v5 (2) take index one, for which the multiplier factor is identically one and the auxiliary law can be uniform on \(0,1\) with \(H_*=0\) and \(B_*=1\).
At even \(k\sim a\), the rate tends to zero and division by \(Z(\mu)\) leaves \(\mathbb P_\mu(K=k)=\exp(o(a))\).
Rounding \(a\) up to an even integer includes \(\sigma=1\).
This verifies the obstruction at mass \(1/2\) conditional on the specified record regime.

### Inputs and scope

The direct mathematical inputs have proved decisions at the inspected versions.
I checked the relevant bindings of [R2748](Yin_R_G2748_v1.md#finding), [R2753](Yin_R_G2753_v1.md#finding), [R2766](Yin_R_G2766_v1.md#finding), [R2779](Yin_R_G2779_v1.md#finding) and [R2780](Yin_R_G2780_v1.md#finding) against their uses above.
The three sums in v8 have the form \(c_i t\) for a common parameter \(t\), and v11 controls a maximum under its small collision hypothesis.
Those are comparisons only.
From v10 only the experiment and the meaning of the fresh draw are needed.
I checked these scopes against [R2770](Yin_R_G2770_v1.md#finding), [R2775](Yin_R_G2775_v1.md#finding) and [R2776](Yin_R_G2776_v1.md#finding).

I found the source evidence adequate for these uses.
The recorded Fejér expansion suffices without a rate of approximation.
Smyth's strict threshold and Voutier's optional length example belong to the record background.
I used the accepted pressure and volume results at the interfaces below without repeating their full proof audits or reopening original literature.
I did not audit the other conclusions of the comparison Claims, development history, Task authority or Task completion.
The result gives no unrestricted maximum over targets selected after the word.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0987_v14.md#origin) | Common parameter, comparison with a maximum, transfer, translations and the half-mass constraint. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0987_v14.md#statement) | All stated sequences, finite laws and matrices, fixed positive margin, every fixed \(0<\sigma\le1\), prescribed targets and subexponential families, both applications. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0987_v14.md#selection) | Fourier coefficient, endpoint coupling, diagonal failure, field bounds, length and simultaneous truncation in (2)–(4). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0987_v14.md#transfer) | Marginal, auxiliary label including zero target, scale, order of tests and retained mass in (5)–(6). |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0987_v14.md#restricted) | Exceptional sets, (7), conditional law, quadratic deficit, mean size and probability of good pairs. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0987_v14.md#pairs) | Renormalization, common pair in (8), Haar change, chord, subset collision and contradiction. |
| [Finding](#finding) | [Inverse experiment](../../claims/Yin_C_G0987_v14.md#inverse) | All finite displacement laws as stated, fresh draw without a window, conditional tail, sharpness and limit on target choice. |
| [Finding](#finding) | [Ordered law](../../claims/Yin_C_G0987_v1.md#statement) | Equation (1), weights, repeated labels and Haar probability. |
| [Finding](#finding) | [Record regime](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, degree and length hypotheses, critical pressure and ellipsoid. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0987_v1.md#counts) | One-return field comparison extended to weights between zero and one. |
| [Finding](#finding) | [Antipodes](../../claims/Yin_C_G0987_v3.md#basis) | Distinct coupling up to and including mass one half and product Haar law. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0987_v5.md#statement) | Auxiliary law satisfying (1) and index one of (2) for every even \(k\sim a\). |
| [Finding](#finding) | [Upper coefficient](../../claims/Yin_C_G0987_v5.md#basis) | Index one and the full interval. |
| [Finding](#finding) | [Lower coefficient](../../claims/Yin_C_G0987_v5.md#even) | Even power, ellipsoid and normalization at index one. |
| [Finding](#finding) | [Three choices](../../claims/Yin_C_G0987_v8.md#statement) | The three distinct multipliers and the zero second sum for comparison. |
| [Finding](#finding) | [Common parameter](../../claims/Yin_C_G0987_v8.md#targets) | The three coefficients of the single parameter after elimination. |
| [Finding](#finding) | [Masks](../../claims/Yin_C_G0987_v10.md#statement) | Original return, forward shifts, fresh inverse draw and distinction of window conventions. |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_G0987_v11.md#statement) | Comparison with the first experiment under the small collision hypothesis. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0987_v12.md#statement) | Varying finite matrix sets and laws, strict margin and one set of pairs in (2) at every fixed \(0<h\le1\). |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0987_v12.md#projections) | Product Haar law, (3) with any distinct coupling and triple selection under a strict margin. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0987_v12.md#translations) | Restricted fibers, overlap and distribution of the difference. |
| [Finding](#finding) | [Kernel test](../../claims/Yin_C_G0987_v12.md#difference) | Simultaneous kernel bounds and retained overlap in (7)–(8). |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0987_v12.md#phases) | Aligned means, fixed kernel limits and uniform partial field on a subset. |
| [Finding](#finding) | [Transfer mechanism](../../claims/Yin_C_G0987_v13.md#origin) | Normalizing by unrestricted completions and preserving one set for later tests. |
| [Finding](#finding) | [Count transfer](../../claims/Yin_C_G0987_v13.md#statement) | Positive weights, selected augmented words, common set in (2) and the later single test at \(z=h\) in (3)–(4). |
| [Finding](#finding) | [Split](../../claims/Yin_C_G0987_v13.md#split) | Permutation, completion ratio and norm estimates for arbitrary selections. |
| [Finding](#finding) | [Region](../../claims/Yin_C_G0987_v13.md#region) | Shifted power, localization and lower norm bound on later subsets. |
| [Finding](#finding) | [Tilt](../../claims/Yin_C_G0987_v13.md#tilt) | Coefficient order and exponential separation for fixed positive deficit. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0987_v13.md#counts) | Conditioning, original selected mass and test-dependent tolerance. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, unit and reciprocal regime only. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Total logarithmic measure and the supremum over all positive lengths. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-polynomial order of the length limits for the accepted estimate. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound in (1) used for the record ellipsoid. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Recorded Corollary 2 for the optional length example. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Recorded multiplier from the proof of Proposition 9 divided by the kernel length. |
