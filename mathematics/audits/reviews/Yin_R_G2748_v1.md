---
author: Yin
---

# Independent review of the length and signing estimates for sparse returns

<a id="finding"></a>
## The two intensity tests and the law at twice the intensity

At 2026-12-29T20:32 UTC I found the full statement and argument of [C987 v1](../../claims/Yin_C_G0987_v1.md#statement) valid at SHA-256 `33E81C9140306AB536EF3C6300C89506727B904C5CED4FCE6603E9C1B29B0CCD`.
I was the isolated Codex reviewer for Sheng Yin and had no role in developing or repairing the proof.
I formed and reported my initial findings from the fixed text and the relevant mathematical inputs before consulting assessment decisions and earlier review findings.
I received no development discussion or author defense.
This review concerns an intermediate result and makes no Task completion finding.

### Laws and estimates for arbitrary columns

The character integral selects each signed ordered list with zero sum, including the empty list.
At fixed input the exponential majorant remains summable after multiplying its terms by any fixed power of the length.
This justifies both field differentiation and (8) even with the linear factor in the observable.
Each pair of signings determines a unique interleaving because addition and subtraction give twice the separate sums in a torsion-free group.
The factor \(K_1!K_2!/k!\) therefore gives (7) also when labels coincide or a color is empty.

For equal intensities, conditional independence gives \(\sum_{i,j}(R_J)_{ij}^2\) for the conditional second moment.
Removing two ordered marks leaves \(k-2\) signs, so dividing the imbalance in C917 v192 (17) by \(2^k\) gives the factor \(-1/2\), including equal labels.
There are \(k(k-1)\) choices of marks.
Their squared factor \(1/4\) and the two powers of \(2t\) give \(2t^2(\log Z)''(t)\) by its (9).
Equivalently, differentiating the one-copy series gives \(\mathbb E D^2=2\operatorname{Var}K=2\mathbb E K+2t^2(\log Z)''(t)\), which also verifies the diagonal contribution for general columns.
The uniform bound tested in C917 v194 plays no role in this identity or the subsequent estimates.

Increasing a field adds at most its increment to the exponent.
At \(h=z/4\) the exponent after centering in (9) is at most \((-hz+2h^2)a=-z^2a/8\).
The differentiated integral bounds every joint falling factorial because the product of cosines is at most one.
Independent colors give the sum of the two intensities in that bound.
This yields the fourth moment estimate and counts the disjoint pairs in (10), where even repeated labels leave exactly \(2^l l!\) orderings and orientations of a given matching.

The left side of (3) tends to zero, so its positive forty-eighth root is one admissible choice of \(r\).
For every admissible choice, \(r^{24}a\) dominates both logarithms there and \(\mu=o(r^{24})\).
Thus \(l\sim r^{10}a/2\) makes the base in (10) tend to zero.
The upper tail union over the prescribed sets, their complements and the full interval costs only \(\exp(o(r^{20}a))\).
At the lower endpoint \(E=o(r^{14})\), and at the upper endpoint \(h=r^{10}/4<\delta\) keeps the shifted intensity on the linear branch of (2).
There the quadratic error is at most \(h^2+2E\), also for the separate choice \(\lambda=2\).
All resulting exceptional probabilities decay faster than any power of \(a^{-1}\).
Cauchy–Schwarz with the fourth moment absorbs the weight \(k^2\) uniformly.
Since \(r^{10}a=o(m)\) and \(m\sim r^2a\), the endpoint estimates give both differences in (11).

### The restrictions in (4) and (5)

By (8), the integral of the expected product of differences is twice the endpoint difference of the truncated means.
On \(k<r^3a\) the smaller cutoff \(\lceil r^3a\rceil\) leaves the integrand unchanged and costs at most twice that cutoff by positivity.
The small differences cost at most \(2\delta a/r\).
Both are \(o(m)\).
A nonzero remaining contribution requires a short color, so the count bounds for the longer color lose at most \(m+(\lambda-1)a+r^{10}a\le2r^2a\) against the critical centers.
For \(k\le2a\), specifying the short color and its positions costs \(O(r^2\log(1/r))a=o(ra)\) in logarithms by the binomial expansion.
Uniformity of the second signing thus removes the lists with too many signings even under the quadratic weight.
Dividing by \(2\delta\) and using \(T_m\le D^2\) gives the claimed supremum with leading coefficient one.

At unequal intensities the longer color has length \((\lambda+O(r^{10}))a\) and the second has length at most \(r^{10}a\) with probability tending to one.
The complement estimates recover the lower counts simultaneously.
On the prescribed upper length range the log density ratio divided by \(a\) is at most \(\delta\lambda-\lambda+1+2\delta r^{10}+3E=\mathcal I(\lambda)+o(r^9)\).
The position count now costs \(O(r^{10}\log(1/r))a=o(r^9a)\), so the extra \(r^9a\) in the signing threshold suffices.
This proves the high probability assertion with \(D>0\).
The mean of \(D\) loses \(o(a)\) upon restriction by the second moment bound.
For the change of weights one retains the full symmetric event \(\mathcal H\), including both signs of \(D\).
Under the equal law the term \(D\cosh(\delta D)\) then integrates to zero, giving exactly the factor and half integral in (5).

### The comparison law and arithmetic scope

At \(2\mu\) the factorials cancel in \(L\), and the sum of \(P_2^2/Q\) uses precisely the equal law at \(\mu\).
Its log is \(2a+2\log Z(\mu)-2\log Z(2\mu)=o(a)\).
On the support of \(P_2\), the reciprocal likelihood has expectation at most one even when \(Q\) gives mass to impossible lists.
These two bounds prove the entropy sandwich and the two exponential tails by Jensen's and Markov's inequalities.
Substitution of \(k/a\to2\) gives \(2\log 2-1\).
Cauchy–Schwarz transfers exponentially rare events, with no total variation estimate from this argument.

For the record application, bounded-degree attainment and strict decrease exclude a zero root and a positive-measure proper factor.
Smyth's strict threshold gives reciprocity and constant term one eventually.
The roots are nonzero and nontorsion of degree \(d\), so Voutier gives \(d\log(2d^9)/(d^9\mu)=O(d^{-8}\log^4 d)\).
The supremum formula at fixed polynomial in C933 v136 gives the critical estimate for every chosen length before taking the sequence limit.
The upper comparison then follows from monotonicity below \(\mu\) and slope at most \(n\) above it.
For the lower bound the first \(d\) columns force the ellipsoid into the radius \(1/4\) ball.
The inscribed cube in transformed coordinates loses only \(O(d\log(2d))\) in log volume.
Evaluation at all distinct roots gives \(|\operatorname{disc}P|\det(VV^{\mathsf T})\le n^d e^{2(n-1)\mu}\).
Together with the cosine loss this proves (2) uniformly on the full compact interval.
For every shrinking sequence either proposed upper estimate on one admissible subsequence would contradict the respective lower conclusion, since \(r\to0\) in (4) and the deficit in (5) is fixed.
Neither upper estimate is established here.

### Sources and limits

I found the recorded source evidence sufficient for these uses.
I checked the selected proved decisions and matched the mathematical bodies before assessment history to the digests and applicable bindings in R1890, R1893, R2152, R2153 and R2720.
I rely on the accepted pressure theorem at its stated scope, including the fixed-polynomial order of limits, without repeating the reviews of its underlying estimates.
I used the recorded primary-source inspections for Voutier and Smyth without reopening the originals or rechecking their proofs.
The earlier binary colorings and sign products and the fixed-polynomial moment test are comparisons only.
I did not recheck their separate conclusions, the development history or any strategy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed returns](../../claims/Yin_C_G0987_v1.md#statement) | Every sequence satisfying (2), each family chosen in advance and every admissible rate in (3), including all conclusions (4)–(6). |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0987_v1.md#records) | Reduction, length choices and uniform upper and lower bounds for (2). |
| [Finding](#finding) | [Joint law](../../claims/Yin_C_G0987_v1.md#weights) | Occurrence bijection, conditional signs, marked moments, normalization and (7)–(8). |
| [Finding](#finding) | [Tails](../../claims/Yin_C_G0987_v1.md#counts) | Field derivatives, combined factorial moments, matching count, union bound and quadratic weights. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0987_v1.md#ends) | Both intensities, the separate upper intensity twice critical and both means in (11). |
| [Finding](#finding) | [Equal intensities](../../claims/Yin_C_G0987_v1.md#equal) | All truncations and exceptional events in (4), the fiber bound (12) and the supremum. |
| [Finding](#finding) | [Unequal intensities](../../claims/Yin_C_G0987_v1.md#unequal) | Joint count restrictions, tilted probability, sign agreement, symmetry and full normalization in (5). |
| [Finding](#finding) | [Likelihood](../../claims/Yin_C_G0987_v1.md#twice) | Both expectations, support, entropy, signing limit and event transfer in (6). |
| [Finding](#finding) | [Sufficiency](../../claims/Yin_C_G0987_v1.md#scope) | One admissible choice along a subsequence for each shrinking sequence and the fixed deficit in the weighted test. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima below the two thresholds, monic irreducible units and reciprocity. |
| [Finding](#finding) | [C933 v136](../../claims/Yin_C_G0933_v136.md#statement) | Natural logarithms, Haar probability, all lengths and critical pressure as the total measure shrinks. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed input and successive length limits yielding the critical estimate. |
| [Finding](#finding) | [Length supremum](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation of zero sums and normalization of the pressure. |
| [Finding](#finding) | [Recurrence domain](../../claims/Yin_C_G0986_v1.md#count) | Polynomial class, column convention and discriminant root. |
| [Finding](#finding) | [C986 v2](../../claims/Yin_C_G0986_v2.md#growth) | Finite upper estimate in (1) at every length at least the degree. |
| [Finding](#finding) | [Evaluation determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | All roots and squared Vandermonde modulus in (2). |
| [Finding](#finding) | [C917 v192](../../claims/Yin_C_G0917_v192.md#statement) | Quotient and dual Haar conventions. |
| [Finding](#finding) | [Integral columns](../../claims/Yin_C_G0917_v192.md#arithmetic) | Monic division and equivalence to divisibility. |
| [Finding](#finding) | [Signed counts](../../claims/Yin_C_G0917_v192.md#counts) | All quantities in (1), including zero order and repeated positions. |
| [Finding](#finding) | [Two marks](../../claims/Yin_C_G0917_v192.md#switching) | Equation (17) for distinguishable positions. |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G0917_v192.md#duplication) | Positive tilt and factors of two in (9). |
| [Finding](#finding) | [Binary differences](../../claims/Yin_C_G0933_v88.md#statement) | Original word law for comparison. |
| [Finding](#finding) | [Support colorings](../../claims/Yin_C_G0933_v88.md#color) | Color sums and valid maps on a fixed support for comparison. |
| [Finding](#finding) | [Binary word](../../claims/Yin_C_G0933_v89.md#statement) | Fair bit differences for comparison. |
| [Finding](#finding) | [Sign products](../../claims/Yin_C_G0933_v89.md#products) | Valid signs and the two-color interpretation only. |
| [Finding](#finding) | [Earlier test](../../claims/Yin_C_G0917_v194.md#statement) | Fixed polynomial and uniform constant under discussion only. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author manuscript v1, Section 1, pages 1 and 4. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a nontorsion root of degree at least two. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 as used in the record reduction. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection and scope of its endpoint qualification. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of strict decreases and reciprocity in C933 v35. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent coverage of the unconditional identities used from C917 v192. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Coverage of the C933 v136 critical estimate and the finite length normalization. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Coverage of C933 v136 for arbitrary monic inputs and the order of limits. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Independent coverage of the finite upper bound in C986 v2. |
