---
author: Yin
---

# Independent review of the obstruction from separate integral orbit sums

<a id="finding"></a>
## The endpoint bound and the cost of a common denominator

At 2026-12-29T17:22 UTC an isolated agent for Sheng Yin checked the full argument of [G0985 v3](../../claims/Yin_C_G0985_v3.md#statement), SHA-256 863FDD68792814B6EA69665D3DFAA3BF88045A92DBB847ABC7D39F05B137CFAC.
I verified that the revision with SHA-256 D439E22EDCC08937DD427D92C96B730A654425C60E8C1ACA8491428A3B088E56 differs only in the heading below the statement anchor, so the same finding applies.
The reviewer took no part in development and reported initial findings from the fixed text before consulting the earlier Claim, its assessment or the cited probability sources.
No prior review, development discussion or author defense supplied an inference.

I find both (2) and (17) proved for the stated real lists, uniformly in every \(n\ge3\), including even lengths, zeros away from the exceptional index and repeated parameters.
In (17) the conclusion holds for every positive integer \(q\) satisfying (16).
The two contradiction arguments may take the lengths, lists and, in the second argument, denominators to vary with \(\varepsilon\to0\).
Failure of uniform positive constants in (17) would permit both \(\varepsilon\) and the ratio of its left side to \(N\) to tend to zero.

### Concentration and locality

The diagonal restriction in (3) gives \(2R(1)=F(1)\), and a negative value forces \(d\ge2\) since \(R(0)=1\).
Each image of one point occurs twice, giving \(\sum_g q_g=2E\), while injectivity gives \(q_g\le E/k\).
For a top coefficient of modulus at least \(1/q\), the arithmetic-geometric mean bound and \(\log(d/E)\ge(d-E)/d\) give \(d-E\le4\log(2Eq)\) when \(d\ge4\) and \(d>E\).
Use \(q=1\) initially.
The stabilizer of a nonempty \(k\)-set has at most \(2k\) elements, so summing once per orbit gives the asserted denominator for \(R\), even if some degrees cancel on the diagonal.
Every prime power in \((r,2r]\) contributes a factor of its prime to the central binomial coefficient, yielding the exponential least common multiple bound by doubling.
This proves (4), and for \(d=2\) the strict sign change between \(1/(1+\varepsilon)\) and 1 excludes the fixed coefficient grid eventually.

The imaginary-axis product bound follows from \(1+u^2a_i^2\le e^{u^2a_i^2}\).
The equally spaced interpolation denominators give the weight sum bound \((2d)^d/d!\) even when \(\deg R<d\).
Both positive products at \(1/3\) are thus bounded by \(\exp(O(E))\), so their logarithmic lower estimates bound both signs of \(\sum_i a_i\).
Together with (4) this forces \(E\to\infty\).
In (6) the single exceptional square gives \(q_g\le1+3/k\), keeping the sum \(O(E)\) for every \(k\ge4\).
The top mixed derivative is constant, and outside its image the regular squares total at least \(T-4\).
Independence and (7) therefore give \(q^{-1/2}\le CEe^{-T/8}\) whenever the top coefficient has that denominator bound.
The defect in (8) follows by subtracting \(E-T-a_0^2\) from \(d-1\).
If \(h\ge cE\) for any fixed \(c>0\) along a subsequence, the product of those \(h\) factors would decay faster than every \(\exp(-CE)\) by the arithmetic-geometric mean inequality.
The remaining factors in \(J\setminus\{0\}\) cost at most \(2^d\), and the signed sum estimate bounds the exterior product by \(\exp(O(E))\), contradicting (4).
The fixed threshold in (9) now discards only \(o(E)\) entries of \(J\), and the tail already has \(o(E)\) squared mass.

With the cutoff \(1/(100Eq)\), removing a small factor from a product of length \(k\ge4\) leaves a product of modulus at most \((4/3)e^2q_g\le10q_g\).
If no image lies wholly in \(B\), the coefficient has modulus at most \(1/(5q)\).
All supersets contributing to a derivative of covered even order are themselves of covered degree.
An image in \(B\) places every difference from \(s\) in the symmetric set \(B-B\), justifying the exterior randomization even when the derivative is identically zero.

### Conditioning, vanishing and the sign of the expectation

For each fixed \(s\), a retained weight requires an image among at most \(E^{21}q^8\) indices, while a nonempty intersection with \(H_g\) requires an image in \(H\).
Each coordinate belongs to at most \(\#(B-B)\) neighborhoods and exactly \(2\#H\) translated or reflected copies of \(H\) with multiplicity.
Thus both event sizes and incidences are polynomial in \(E,q\), with no factor of \(n\).
The discarded weights have total absolute value \(O(E^{-4})\) per condition.
The count margins are fixed positive multiples of \(E\), and the sums of squared widths for the weighted conditions are at most \(4E\).
With \(p=e^{-cE}\) and \(pM=o(1)\), the induction conditions first on events using disjoint variables and then pays at most \((1-2p)^{-M}=1+o(1)\) for the neighbors.
The product of the preceding conditional avoidance probabilities is positive at each finite stage.
The same estimate applies to a single coordinate, giving (10) without any uniform lower bound on the probability of full avoidance.

The two centered sums and half the partition imbalance cost at most \(5\eta E/2\) in (13).
For large \(K_{sg}\) the activated opposite signs lie off \(D\) and give a square-root decay exponent at least \(((\log 2)/100-3\eta)E/2-O(1)\).
For small \(K_{sg}\), even deleting all of \(D\) leaves at least \(\#H/2-E/100\) exterior high positions by the two sign quotas.
The resulting exponent \(0.4/8\) exceeds \((3\eta+(\log 2)/100)/2\), and deleting only four positions permits the stated \(0.9/8\).
The exceptional position costs a bounded factor in either region.
After (6) the square root is below \(q^{-1/2}\) whenever \(\log q=o(E)\), forcing the derivative at the integer vector to vanish.

For \(j\in T_\tau\) the positive weight on the other coordinates preserves independence before conditioning and leaves \(j\) fair.
The probability shift at \(i\ne j\) is \(a_{g(i)}/(2(2+a_{g(i)}))\).
For every translate in a count condition, the negative shifts total \(o(E)\) by (9) and Cauchy-Schwarz.
For a weighted condition the weight vector has squared norm at most the squared mass in \(L\), giving the same bound on the mean shift.
The resulting uniform margins allow (10) under the tilted law, so the exceptional expectation is at least \(1-(1+\varepsilon)(1+o(1))/2>0\) eventually.
The normalizing factors and the independently conditioned opposite product are positive.
For \(j\notin T_\tau\) every factor is already positive.

### Summation and high degrees

Expanding the fourth symmetric sum and dividing by \(p_2^2\) for \(p_2>0\) gives the displayed quartic lower bound, with zero contribution for \(p_2=0\).
For fixed \(g\) the total \(p_2\) over all lists is at most \(2\#H\,E\), so their total negative contribution is \(O(E^3)\) against the diagonal lower bound of order \(E^4\).
On \(D\) every omitted factor equals one, and the even derivative removes the sign power.
Hence the finite sum of vanishing derivatives has strictly positive expectation by (15).

For (17) only the upper bound on the endpoint magnitude in (4) is needed initially.
The exceptional entry costs at most three in the lower bound for \(\sum_i a_i\).
At \(t=1/100\) interpolation gives \(d\log(2e)\ge(t/5-3t^2/2)N-\log 2\), enough for \(d\ge10^{-4}N\).
Thus (16) controls the top coefficient before the degree estimate is used.
The latter gives \(N=O(E)\), so \(\log q=o(E)\), \(T=o(E)\) and the same defect and negative-count arguments apply with \(\log|F(1)|\ge-o(E)\).
The incidence bounds are then \(\exp(o(E))\), and the preceding conditioning and vanishing estimates give (18) for every covered even order.

The full even product average at \(1/4\) is positive for each list since all entries have modulus at most two.
The diagonal exponential rate is at least \(\log(1+(1-2^{-32})/4)/4>0.04\) in the limit inferior.
The omitted degrees cost at most \(\exp(0.001E)\) per list since \(10^{-6}\log(e\,10^6)<0.001\).
Only \(O(E^2)\) lists have \(p_2\ge1\).
For the others each retained \(k\)-term has modulus at most \(E^{k/2}p_2^{k/2}/k!\), so one can factor out \(p_2\) even for an empty list.
These small lists contribute \(O(E^2e^{\sqrt E})\) in absolute value altogether, so both error bounds are negligible compared with the diagonal term.
This proves positivity of the summed weights and the final contradiction with (15).

### Scope and source checks

At \(z=1\) the two common eigenvectors in v1 give the endpoint for either parity.
In the odd case a reflection at a denominator index pairs the odd residual sets with distinct partners, and the prime-power congruences cancel their sums even above two and with zeros elsewhere.
Together with rationality in both fields and coprimality this supplies (1) with multiplicities.
The earlier prime argument uses extra Fourier information.
For the cosine example generic phase avoids finitely many zeros and absolute ties, and scaling at the unique minimum gives the required strict bounds for small \(\varepsilon\) at each fixed odd length.
Each odd product of length below \(n\) has only nonzero frequencies of modulus below \(n\), also for repeated indices and reflected shifts.
Complementation gives zero for every nonempty even orbit sum, leaving \(F(1)=2\), while the fixed point excludes antisymmetry.
Thus the example fails the hypothesis \(F(1)<0\) and shows why the odd moments alone cannot force a reflection.
For integral trace coefficients and negative endpoint, \(|F(1)|\ge1\), but grouped integrality alone supplies no separate orbit hypothesis in this proof.

I checked the cited Hoeffding unit and the journal scan at printed pp. 13, 16 and 22, including Theorem 2 and the exponential moment estimate.
The two tails for independent summands of total squared width at most \(CE\) give the asserted exponent, with deterministic sums immediate.
I also checked Schulman's Fall 2018 notes, §5.1, printed pp. 97–99, for Lemma 90 and the conditioning argument in (5.1)–(5.2).
The Claim proves its own \(2p\) bound and single-coordinate extension.
I found no missing source or unresolved premise for these deductions.
I did not audit the rest of those works, the earlier Mahler measure estimate or the full earlier prime proof.
This finding covers an intermediate Claim and leaves the grouped trace problem and unrestricted gap unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0985_v3.md#statement) | All lengths and real lists, separate even orbit sums and absolute endpoint gap. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0985_v3.md#degree) | Normalization, degree and denominator estimates, interpolation and divergent squared mass. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0985_v3.md#concentration) | Top derivative, tail, defect, sign and threshold estimates (6)–(9). |
| [Finding](#finding) | [Locality](../../claims/Yin_C_G0985_v3.md#locality) | Small-factor bound and support of every contributing superset. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_G0985_v3.md#probability) | Bounded sums, finite conditional induction and (10). |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0985_v3.md#signs) | Uniform incidences, partition, two conditional laws and (11)–(13). |
| [Finding](#finding) | [Vanishing](../../claims/Yin_C_G0985_v3.md#vanishing) | Exterior signs, both intersection sizes and discreteness in (14). |
| [Finding](#finding) | [Positive expectation](../../claims/Yin_C_G0985_v3.md#positive) | Tilt, margins for every translate and positivity in (15) for both signs. |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_G0985_v3.md#contradiction) | Fourth symmetric sum, multiplicities and expected weighted identity. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0985_v3.md#denominators) | Full statement and proof of (16)–(18), including the cutoff and all weighted tails. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0985_v3.md#scope) | Odd reflection consequence, grouped limitation and Fourier example. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0985_v1.md#product) | Trace definition, word expansion and endpoint formula only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0985_v1.md#reflection) | Both fields and the local pairing yielding integral orbit sums at odd lengths. |
| [Finding](#finding) | [Prime comparison](../../claims/Yin_C_G0985_v1.md#prime) | Earlier hypotheses, conclusion and use of nonzero Fourier coefficients. |
| [Finding](#finding) | [Grouped condition](../../claims/Yin_C_G0985_v1.md#remaining) | Difference between grouped coefficients and individual orbit sums. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, both tails and moment normalization. |
| [Finding](#finding) | [Schulman](../../literature/pdf/Sch18.pdf#page=98) | Lemma 90 and conditional induction on printed pp. 97–99. |
