---
author: Yin
---

# Independent review of shifts obtained by reselecting a signing

<a id="finding"></a>
## Two signings, the exceptional set and the inverse mean

At 2026-12-29T23:20 UTC I found the full mathematical statement and argument of [C987 v16](../../claims/Yin_C_G0987_v16.md#statement) valid at SHA-256 BEF50727348591191FD0C3189ACB3C64DC57E8FB417E7EF9AB432B7CFC6E488D.
I worked as an isolated Codex reviewer for Sheng Yin and had no role in developing or repairing the proof.
I formed and reported my initial findings from the fixed text and the relevant mathematical sections of v1, v3, v5, v10 and v14 before consulting their assessments, earlier reviews or the cited strategy context.
I received no development discussion or author defense.
This finding concerns an intermediate Claim and gives no Task completion judgment.

### The two moments at every required length

Write \(A=m\mu\) and \(b=\log 2\).
The assumption on \(d\log(2m)\) forces \(A\to\infty\) and \(m/d\to\infty\).
Since \(\log(2n)=\log(2m)+\log(2t)\) and \(\log(2t)/t\) is bounded, the same small error relative to \(a=2tA\) holds on the full window.
The upper pressure estimate applies at both lengths because the fixed-polynomial pressure dominates every finite normalized logarithm before passing to the shrinking sequence.
Thus \(\log Z_m(\mu)=o(A)\) and \(\log Z_n(\mu)=o(a)\), with zero as a lower bound from the empty word.

For even \(k\sim 2A\) use index one in v5 (2), where the auxiliary fair law on \(0,1\) satisfies (1) with \(H_*=0\) and \(B_*=1\).
Here \(k/A\) stays in a compact interval above one, so the scalar upper tilt is \(k/A\) and the lower estimate uses the full interval of length \(m\).
The ellipsoid has volume at least \(\exp(-A-O(d\log(2m)))\), and the bounded cosine loss costs \(O(k/m)\) in logarithms.
Evenness permits discarding the complement of the ellipsoid.
Consequently the log coefficient at \(\mu\) is \(-A(2b-1)+o(k)\), and the factor \(2^k\) raises it to \(A+o(k)\) at \(2\mu\).
The log prefactors \(\log(m^k w_\lambda(k))\) at \(\lambda=\mu,2\mu\) are respectively \(k(1-2b)+o(k)\) and \(k(1-b)+o(k)\) by integral comparison.

For each list, two valid signings split it into two ordered returns by agreement and disagreement.
The reverse interleaving recovers both signings even for repeated labels or an empty part.
The binomial count absorbs the factorials, so summing \(w_\mu(k)|B(r)|^2\) over all lengths and lists gives \(Z_m(\mu)^2\).
Keeping only the required length gives the second moment bound.
With \(L=(b-1/2)k\), the log first moment is \(L+o(k)\) and the log second moment is at most \(2L+o(k)\).
For the chosen \(\eta\), the two discarded tails contribute at most \(2\exp(L-\eta k+o(\eta k))\) to the first moment.
Dividing the remaining first moment by \(e^{L+\eta k}\) gives list probability at least \(\exp(-o(k))\) and the required uniform control.

### Reselecting a signing and joining intervals

Taking the half sum and half difference of the signed equations verifies the two separate returns in (3), with the latter multiplied by \(\alpha^m\).
Reduction modulo \(m\), the sign and the half containing each label recover the triple occurrence by occurrence.
For fixed \(u,v\) the new halves determine \(w\), so distinct choices prescribe disjoint displacement events.
Their probabilities are exactly the kernel entries, since a change of half in either direction costs \(d_1\).

For the set \(E\) of bad rows, expanding the kernel on \(E\times E\) yields nonnegative squares and the empty subset contributes \(|E|^2c^k\).
If \(E\) is nonempty, its sum is strictly less than \(|E||B|c^k/2\) by comparison with the full rows.
Thus at least half the rows work for every first signing, including when \(d_0=d_1\) and only the empty subset contributes.
The lower bound on each retained row has logarithm \(L+k\log c+o(k)=k(-1/2+\log(d_0+d_1))+o(k)\).
No error depends on a lower bound for the masses, even if they tend to zero.

The two signing choices supply \(2L-o(k)\) in logarithms, canceling the weight cost \(2L+o(k)\) after counting lists.
Distributing \(K/2\) pairs among \(t\) intervals uses only two possible even lengths, both asymptotic to \(2A\) since \(K/(2t)\sim A\to\infty\).
Translation preserves each zero sum and the successful displacements stay in the same interval.
The disjoint intervals recover the interleaving, whose multinomial count converts \(w_\mu(K)\) to the product of the component weights.
Independence gives the product lower bound for success.
The total error is bounded by \(K\) times the larger of the two absolute errors per occurrence, which both tend to zero irrespective of how fast \(t\) grows.

After division by \(Z_n(\mu)\), the family has unconditional probability \(p=\exp(-o(a))\).
The two-signing sum on the full window divided by \(Z_n(\mu)\) gives \(\mathbb E_{\mathbb P_\mu}S(J)=Z_n(\mu)\).
Hence the discarded probability is at most \(p/2\), and \(\log(2Z_n(\mu)/p)=o(K)\) bounds every retained signing count in logarithms.
Conditioning on length \(K\) only increases the family probability and gives the uniform law there.

### Rates and the inverse experiment

For \(p=1/2-\kappa\), any remaining mass after the three specified atoms can be split among at most \(\lceil1/p\rceil\) further consecutive multiples of \(m\).
This gives span \(O_\kappa(m)\), hence \(o(n)\) when \(t\to\infty\).
The powers are distinct by infinite order, and multiplication by their differences is nonsingular over the field, as required in v14.
At \(K=2\lceil a/2\rceil\) every fixed \(0<\sigma\le1\) is covered.
The all-zero choice gives \(p^K\) and (1) supplies the other lower bound.
A fixed \(\gamma\) strictly above the smaller rate absorbs the error for all sufficiently late inputs and leaves probability exceeding \(e^{-c'a}\) for every fixed \(c'>0\).
When the smaller rate comes only from (1), the error there need not permit equality in (4).

For \(p\ge1/3\) the sum \(p+d_1\) is \((1+p)/2\), and for \(p\le1/3\) it is \(2p\).
Both rates exceed \(\log 2\), since \(p<1/2\) and \(p+d_1\le3/4<e^{1/2}/2\).
The second rate is below one for \(\kappa<(1-e^{-1/2})/2\), including the uniform three shifts at \(\kappa=1/6\).
This is consistent with the gain of v14.
The one-nat benchmark in v3 (5) uses a uniform interval with \(q=o(n)\), \(\mu q\to\infty\), \(M\sim a\) and \(\epsilon=o(M)\).
It supplies a comparison only and gives no such estimate for the three sparse shifts.
The localized examples in v5 (6), (11) have about half the positions and exponentially many signings in probability, whereas (1) imposes a uniform subexponential cutoff on the original words.

In the inverse experiment the difference law has numerators \(81,56,56,16,16\) over \(225\) at \(0,m,-m,2m,-2m\).
The maximum is \(9/25=1/2-7/50\).
The exponential series from order four at one has sum at most \((1/24)/(1-1/5)=5/96\), proving \(9/25<e^{-1}\).
Concavity of the logarithm then gives \(H(\pi)\ge-\log(9/25)>1\).
Conditional on \(W\), averaging the fresh inverse probability over the forward choices gives independent differences at the occurrences since the fresh law depends only on the observed length.
The final window condition is exactly the one defining \(f_0^*\), with no window test at the intermediate observation.
The exact match contributes \((81/225)^K\), while (1) uses \((81+56)/225=137/225\) in the rate.
The degree-three partial sum \(79/48\) of \(e^{1/2}\) exceeds \(225/137\), so the latter rate is strictly below one.
This conclusion concerns a conditional mean and leaves the typical inverse probability, actual posterior uncertainty and bounded \(m\mu\) regime unresolved.

### Inputs and limits

I found the source evidence sufficient for these uses.
I matched the five cited C987 bodies before assessment history, each ending in one LF, to the digests and applicable bindings of their selected independent reviews.
All five decisions are proved.
I checked the pressure normalization and order of limits against C933 v136 and its two selected findings on the matching mathematical text.
I used the accepted pressure theorem without repeating the proof of its underlying estimates.
The record assumptions already supply the algebraic unit of infinite order.
The strict threshold for reciprocity agrees with the recorded inspection of Smyth, and the degree-dependent example for choosing a window in v1 is unnecessary here.
I did not reopen original publications, reprove the other entropy or tail estimates, verify the development history or assess the strategy or either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0987_v16.md#origin) | Mathematical comparisons, the critical scale and the scope of the obstruction for three shifts. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0987_v16.md#statement) | All stated sequences, unrestricted positive integer \(t\), every even \(K\sim a\), varying finite laws, all three estimates in (1), conditioning and interval confinement. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0987_v16.md#lists) | Every even \(k\sim2A\), the two intensities, both moments, both tails and uniform (2). |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0987_v16.md#kernel) | Both zero sums, injectivity, disjoint shifts, every subset, the bad rows and the equal-mass endpoint. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0987_v16.md#weight) | Weight cancellation, all interleavings, error summation for arbitrary \(t\), independence, normalization and signing cutoff. |
| [Finding](#finding) | [Margin](../../claims/Yin_C_G0987_v16.md#margin) | Every fixed margin and length fraction in range, atom cap, span, strict inequality (4), both branches and the threshold for rate one. |
| [Finding](#finding) | [Inverse mean](../../claims/Yin_C_G0987_v16.md#inverse) | Forward law, fresh masks, both window conventions, entropy, constants, exact matches and limits of the mean estimate. |
| [Finding](#finding) | [Return law](../../claims/Yin_C_G0987_v1.md#statement) | Weights, ordered lists, distinguishable occurrences, signings, empty return and pressure convention. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, total measure, pressure at both lengths and ellipsoid for the scalar coefficient. |
| [Finding](#finding) | [Two signings](../../claims/Yin_C_G0987_v1.md#weights) | Equal-intensity identity in (7) for all lengths, the fixed-length upper bound and the full signing mean. |
| [Finding](#finding) | [Entropy comparison](../../claims/Yin_C_G0987_v3.md#statement) | Natural logs and the width, relative entropy and mean length hypotheses in (5). |
| [Finding](#finding) | [Exact lengths](../../claims/Yin_C_G0987_v5.md#statement) | Index one of (2) with the fair auxiliary law at even \(k\sim2m\mu\). |
| [Finding](#finding) | [Upper tilt](../../claims/Yin_C_G0987_v5.md#basis) | Scalar coefficient on the full half interval. |
| [Finding](#finding) | [Even powers](../../claims/Yin_C_G0987_v5.md#even) | Scalar case of (4), positivity, full length and factorial estimate. |
| [Finding](#finding) | [Localized construction](../../claims/Yin_C_G0987_v5.md#positions) | Conditions in (5), size of the support and length in (6) for comparison. |
| [Finding](#finding) | [Localized signings](../../claims/Yin_C_G0987_v5.md#inverse) | Count in probability under the uniform law in (11) only. |
| [Finding](#finding) | [Fresh experiment](../../claims/Yin_C_G0987_v10.md#statement) | Observed signed word, fresh independent inverse law and window conventions. |
| [Finding](#finding) | [Prescribed target](../../claims/Yin_C_G0987_v14.md#statement) | Fixed margin, target zero, admissible matrices, exceptional event and positive gain in (1). |
| [Finding](#finding) | [Difference law](../../claims/Yin_C_G0987_v14.md#inverse) | Integral multiplication maps, maximum atom and conditional averaging over forward shifts. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, unit and reciprocal threshold only. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Accepted first assertion of (1) at total measure and the length supremum. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-input order of limits and independence of the finite length choice. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation and normalization converting the infimum to the pressure supremum. |
| [Finding](#finding) | [Volume convention](../../claims/Yin_C_G0986_v2.md#statement) | Power columns and logarithm of the square root of the Gram determinant. |
| [Finding](#finding) | [Volume bound](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate in (1) at \(m\ge d\) for the scalar lower bound. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict multiplicative threshold on printed page 169 for the record comparison. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Critical pressure at every length and fixed-input limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Monic inputs, total measure and unrestricted length quantifier. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Record application, joint law and normalization in v1. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Interval entropy comparison in v3. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Scalar even coefficients and localized signing comparison in v5. |
| [Finding](#finding) | [R2776](Yin_R_G2776_v1.md#finding) | The two fresh inverse experiments in v10. |
| [Finding](#finding) | [R2782](Yin_R_G2782_v1.md#finding) | Margin and prescribed target comparison and conditional mean identity in v14. |
