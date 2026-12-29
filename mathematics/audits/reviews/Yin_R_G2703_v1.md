---
author: Yin
---

# Joint height of signed logarithmic derivatives

<a id="finding"></a>
## Independent review of C983 v2

At 2026-12-29T16:40 UTC I found no mathematical gap in the [bounds](../../claims/Yin_C_G0983_v2.md#bounds), their full proof or their stated applications.
I reviewed the working text with SHA-256 F039432E7E4AEC1C24ADB1493543AA4E4E7890166B825FE99271609A7FBC5A90 for Sheng Yin as an isolated agent with no role in developing the argument.
I formed and reported my initial conclusions from that text and its mathematical inputs before consulting assessment decisions, review findings or the strategy comparison.
I received no development discussion or author defense.

### Height and the two sign classes

Degree preservation separates the powers, and evaluation at each pole gives a nonzero numerator value even when \(W=0\).
In a field containing \(\lambda\), retaining only the numerator in each local maximum gives its root height sum by the Gauss norm formula.
The finite local degree times the normalized logarithm agrees with the negative prime order times the log residue field size.
The product formula removes \(\lambda\) and the actual leading coefficient, so a degree drop or a zero at the origin costs nothing.

The content argument of C983 v1 applies because the pure action is given and degree preservation makes the quotient of any two distinct powers in the block a nontorsion unit.
Indeed \(M=\lfloor(b-k)/2\rfloor\ge k\ge2\) permits the two disjoint replacements even at \(b=6\).
If just one weight is a unit at a prime, the leading coefficient is a unit.
Otherwise the two unit weights give the row and column residue counts, and averaging the replacements over the places above that prime preserves the total loss.
The cross pairs, extended row sum and two within-set pair counts cost at most \(1+k/M+2(1-1/M)\) times the order-one bound for a quotient of height at most \(2t\).
Taking index two bounds the content by \(4(\log 2+2t)\).
No size threshold for constructing the block enters this estimate.

The mean of \(m(A^\sigma)\) is \(kt\), yielding (3) by subtraction of integrable logarithms.
One can remove powers of \(z\) before applying centered Jensen at zero.
For each nonempty sign class on the comparison circle, \(\Re H=1/2\) almost everywhere and \(1+H\) has neither exterior zeros nor exterior poles and tends to two at infinity.
Thus \(\log^+|H|\le\log|1+H|\) there with mean of the latter equal to \(\log2\).
The normalized absolute weights across classes sum to one, so two such bounds suffice even with repeated comparison poles.
For the scaled affine pair the truncated integrals obey the successive maximum principles of v1.
Compactness still passes the common upper bound to the limit when the boundary values vary, by taking a subsequence of maximizers and testing each fixed truncation.
Undoing the scaling adds \(kt\) on average, and monicity gives finite pair maxima one for \(F\).
Only the lower bounds are asserted uniformly in the nonzero algebraic scalar.

### Random arcs and moderate logarithms

With smoothing parameter \(e^{-1/b}\), the reflected inequality divided by \(b^2\) costs at most \(2t\) from positive logarithms in expectation, \(O(1/b)\) from smoothing and \(O(\log(2b)/b)\) on the diagonal.
The block discriminant has nonnegative mean logarithm by integrality and distinctness.
Neither partition into conjugate factors nor a signature condition is needed for this local inequality.
The arc multiplier and the additional Poisson multiplier each have square \(O(1/(r|\ell|))\) off zero.
The first gives the variance bound for \(G_r\), and the omitted mass has mean \(O((t+1/b)/r)\) by the radial mean \(2t\) and the kernel tail.
The individual cap \(2\pi/r\) then gives the lower count, also at the antipode.
These disjoint regions give (5).
For (6), \(r\ge\sqrt D\) dominates \(1/b\).
Outside a radial exception of probability \(O(t/r)\), a counted pair has angular gap \(O(r)\) and both enlarged kernels have width between \(r\) and \(3r\).
Their product integral is at least a constant times \(1/r\), including equal labels.
The second multiplier therefore bounds the remaining probability by \(O(r+D)\).

Two spare labels correct parity, so uniform ordered sampling and precomposition by pure even permutations give the same law.
After exposing all positions except one of largest weight, every pair counted by squaring the successful fraction satisfies \(\rho\le8e^{-s}/p_1\).
The denominator is comparable to \(b^2\), so (6) and Cauchy–Schwarz give (8).
In the middle range \(xp_i\le1\) and \(x^2/(r_*x+kDy)\gg y\).
The expected lost weight from failed arc counts is \(O((y^{-1}+D)L)\), enough for the asserted Markov bound without simultaneous success at all radii.
For disjoint ordered pairs the upper bound on the joint probability exceeds the product by at most \(O(1/b)\) times that product even at \(b=6\).
Bounded \(L_i\) give the diagonal variance \(O(M)\), and \(M\gg L\) leaves a failure probability \(O(y^{-1}+1/b)\).

On successful pairs the squared sign coefficient is at least a constant times \(L_i\), which remains true after truncation since \(L_i\le r_*^{-2}\).
For each completed group write \(m_2=\mathbb E|Y|^2\ge4\).
Expansion over real inner products gives \(\mathbb E|Y|^4\le3m_2^2\), hence \(\Pr(|Y|>1)\ge(m_2-1)^2/(3m_2^2)\ge3/16\).
The strict threshold permits the closed unit disk in the separated sign bound on the real plane.
The independent group count gives the stated reciprocal moment, and the total truncated mass is at most \(5g+4\), including \(g=0\).
This proves the middle estimate after averaging the signs.
The exponential terms have bounded integrals, and \(1/b\le D=O(1)\) absorbs the constant errors into \(O(D^{1/4}\log k)\) up to \(s_2\).
If \(s_1<s_0\), (8) already applies past \(s_0\).

### The deep tail

For \(s_2\le s<s_3\) and \(\nu_1\le s/32\), the first term has modulus at least \(e^{-s/32}/(2k)\).
Thus \(|f|<e^{-s}\) forces \(z\) into an arc where some other pole is within \(4k^2p_2e^{s/32}\).
The union of these arcs has integrated cost \(O(k^3/(k+1)^4)\), and the radial exception costs at most \(64t\).
For \(s\ge s_3\) the two pools and the fixed positions use only \(3k-2\) labels.
Each assignment has the original law, without any need for independence between assignments.

Factoring at the actual degree gives (11) by integrating \(\min(q,Ce^{-s})\) for each normalized root.
Evaluation at a pole after division by \(R(a)^{m_0}\) leaves the radial factor \(|a|/R(a)^2=e^{-\nu(a)}\), proving (12).
The mean log distance before normalization is nonnegative by the norm of the integral difference, while \(\rho\le2\), giving (13).
The minimizing regions form a measurable partition up to null sets.
Their entropy is at most \(2\log k\).
Using \(p_1\ge1/k\) in (12) bounds \(\mathbb E_\sigma\max_J(-m(V_{f_J}))_+\) by \(O(k^2)\) after summing (13) and the radial losses over both pools and the fixed labels.
The minimizing term therefore costs \(O(1)\) after both embedding averaging and division by \(k^2\).

Disjoint pools prevent cancellation at any changed pole of a difference.
A separated changed pole with the required radial bound gives \(m(V_g)\ge-5s/16-4\log2\ge-s/2\) since \(p_2\ge e^{-s/16}\).
The normalized factor estimate with at most four roots now costs \(O(e^{-s/8})\), integrable uniformly even after the union over \(k^4\) pairs from \(s_2\) onward.
For the remaining choices, any two neighbors of a fixed pole within \(u\) have \(\rho\le4u\) by the chordal triangle inequality.
Thus one change costs \(O(H_s+\sqrt{N_s})\) choices and two cost \(O((H_s+\sqrt{N_s})^2+N_s)\), including mutually close new poles.
Integrality of the counts and \(H_s\le2k\) give \(O(kH_s+N_s)\) uniformly in the moving minimizer.
Each pair contributes at most \(16(\log4+\log^-\rho)\) to the integrated count, and each radial exception at most \(16\nu\).
After averaging and dividing by \(k^2\) the cost is \(O(1+t)\).
Nonnegative tail integration justifies the averaging throughout, including for arbitrarily small \(p_2\).

### Conclusions and source scope

The two tail estimates bound the negative part in (3).
In passing to (2), \(D^{1/4}\log k\ll1+(kt)^{1/4}\) and \(kt\) absorbs both this variable loss and \(\tfrac12\log(1+kt)\) up to an absolute constant.
For \(b\ge3k\) one has \(k\log(2b)/b\le\log(6k)/3\), so the remaining loss is \(o(\log B)\) as \(k\to\infty\), and is bounded for \(k\ll b/\log(2b)\).
The diagonal term gives no useful uniform lower count at radius \(1/b\).
Shrinking records give \(t=o(1)\) for \(n=O(d)\), whereas \(n=1\) gives \(kt\le\mu/6\) even at bounded positive measure.
This comparison supplies no contradiction.

I checked the selected decisions and applicable review bindings for the direct Claim inputs, including [the primitive content and boundary argument](Yin_R_G2699_v1.md#finding) and [the sign sum argument](Yin_R_G0793_v1.md#small-ball-current-independent).
I found no unresolved source or applicability issue at the uses below.
I used the recorded source inspections and checked the local separated-sum proof without re-auditing original publications, the group classification underlying block existence or unrelated parts of the input Claims.
This finding covers the intermediate Claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0983_v2.md#bounds) | Full hypotheses, all selections and primitive signed weights, (1)–(3), scalar uniformity, actual root multiplicities and upper bound for the unscaled function. |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G0983_v2.md#arcs) | Reflected energy, both smoothing estimates, near and far counts and (4)–(6) including equal indices. |
| [Finding](#finding) | [Moderate range](../../claims/Yin_C_G0983_v2.md#moderate) | All thresholds, (7)–(9), weighted sampling, variance, strict sign estimate and integration. |
| [Finding](#finding) | [Deep tail](../../claims/Yin_C_G0983_v2.md#deep) | (10)–(13), dominance interval, two pools, minimizing partition, separated differences and exceptional counts. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0983_v2.md#limits) | Shrinking records, both selection ranges, diagonal cost and bounded positive comparison. |
| [Finding](#finding) | [Oriented block](../../claims/Yin_C_G0953_v1.md#inputs) | Degree preservation, representatives and pure even permutations. |
| [Finding](#finding) | [Partial products](../../claims/Yin_C_G0983_v1.md#derivative) | Reduced pair in (5), reciprocal coordinates and successive maximum principles with truncation. |
| [Finding](#finding) | [Finite content](../../claims/Yin_C_G0983_v1.md#content) | Primitive weights, local replacement proof of (9), index two and the limitation of the leading coefficient comparison at zero total. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v282.md#statement) | Formula (1), coefficient maxima, coprimality and extension of the coefficient field. |
| [Finding](#finding) | [Root heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), finite Gauss norm, multiplicity and actual degree. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula and integrable circle zeros after removal of center zeros. |
| [Finding](#finding) | [Reflected inequality](../../claims/Yin_C_G0345_v628.md#energy) | Local pair inequality, discriminant, diagonal and smoothing with the whole block. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0531_v1.md#dimension-free-neutral-small-ball) | Independent symmetric groups, fair orientations and reciprocal moment method adapted to unequal coefficients. |
| [Finding](#finding) | [Sign bound](../../claims/Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) | Closed disk, coefficient norms strictly above one, all group counts including zero. |
| [Finding](#finding) | [Partition proof](../../claims/Yin_C_G0531_v1.md#hilbert-separated-subset-sum-proof) | Geometric transfer, binomial count and central coefficient bound. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minima, unit and reciprocal roots, norm descent and unchanged degrees of powers. |
| [Finding](#finding) | [Height conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Logarithmic measure, local weights, field extension and zero roots. |
| [Finding](#finding) | [Classical separated sums](../literature/GK78/Yin_U001.md#gk78-u001) | Recorded Section 9 strict diameter convention and geometric argument. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the shrinking record input. |
| [Finding](#finding) | [Order-one bound](../../claims/Yin_C_G0345_v730.md#statement) | Finite loss at index two for nontorsion quotients of units. |
| [Finding](#finding) | [Order-one proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | Order one in the auxiliary polynomial estimate. |
| [Finding](#finding) | [Reciprocal coordinates](../../claims/Yin_C_G0904_v28.md#contraction) | Scaling method behind the successive maximum principles. |
| [Finding](#finding) | [Block existence](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure and sufficiently large degree on records. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even inversions or coherent representatives in the pure action input. |
| [Finding](#finding) | [Comparison question](../../strategies/Yin_S_G0059.md#selection) | Context of varying selections across embeddings only. |
