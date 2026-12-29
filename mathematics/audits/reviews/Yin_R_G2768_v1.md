---
author: Yin
---

# Independent review of common targets for three colors

<a id="finding"></a>
## Target weights, Fourier concentration and additive energy

At 2026-12-29T22:14 UTC I found the full statement and argument of [C987 v6](../../claims/Yin_C_G0987_v6.md#statement) valid at SHA-256 `BD511ACE4D5FEA8BFAF89CB6724177E961AAFC9C83048C81AA3106550362C4E5`.
I worked as an isolated Codex reviewer for Sheng Yin and had no role in developing or repairing the proof.
I formed and reported my initial findings from the fixed candidate before consulting its mathematical inputs, their assessment decisions or earlier reviews.
I received no development discussion or author defense.
This finding covers an intermediate Claim and gives no Task completion judgment.

### Reduction to a set of targets

The monic irreducible record identifies the power basis with the indicated integral columns.
Positive measure excludes torsion, so the three example powers are distinct.
Subtracting \(u_0\) times the first equation from the second determines \(t_1\) from \(t_2\), and then \(t_0=-t_1-t_2\) gives (1), including the signs in the example.
The \(c_i\) need only be nonzero field elements.
Each multiplication is injective, and the zero extension of the weights excludes nonintegral images.
All images used as frequencies are integral.

At intensity \(2\mu\) the signed word has weight \(\mu^k/k!\).
The full colored mass at length \(k\) is \(C_2(k)\) of v5 because the independent colors realize its extra equation with probability \(f(W)\).
It is bounded by \(F_{2,I}(2\mu)\le Z(\mu)^2\) by v5 (3).
Indeed the antipodal coupling separates the values since every atom has mass at most \(1/2\).
The two arguments on the product torus have product Haar law because their difference uses multiplication by a nonzero element of \(O\), invertible over \(\mathbb Q\).
Convexity then gives the upper bound without a size restriction on the multipliers or a parity restriction on \(k\).
The even-length lower estimate of v5 uses its additional hypothesis (1).
For example the three stated powers meet that hypothesis, whereas v6 assumes the lower mass bound for the actual collection under consideration.

For fixed ordered words of the three colors, each assignment of their positions specifies exactly one interleaving, even at repeated labels and with empty colors.
Counting these assignments gives the multinomial factor that cancels the factorial of the total length, yielding (5) after restriction to any subcollection.
The weight sum in color \(i\) is bounded by \(\exp(2\mu\pi_i n)\) since there are \((2n)^l\) signed lists at length \(l\).
The cost of each deletion at the first threshold is therefore at most \(\exp((-4+2-\gamma_i)a)\), by bounding the sum of the other two factors by the product of their sums.
At most \(\exp((4+\gamma_i)a)\) targets pass that color's threshold, so the last deletion costs at most \(e^{-2a}\).
The total lost mass is negligible after choosing the length triple.
Both the number of triples and the number of logarithmic groups have logarithm \(o(a)\).
The chosen group has mass \(\exp(o(a))\), hence its individual masses have logarithm \(-ha+o(a)\) uniformly by the factor \(e\) comparison.

### The two slopes and the lengths

The integral at negative intensity is bounded by \(Z(\mu)\) because summing the absolute values of the zero-frequency terms gives the positive series of v1 (1).
Thus both tails admit the same exponential bound.
Moving from the left to the right endpoint of a part costs at most one in the logarithm, including the first part.
Orthogonality and the pointwise bound on \(D\) give (6), and the factor \(2\) in the signed character sum converts \(\mu\pi_i\) to \(\gamma_i\mu\) in (7).
The absolute majorant \(e^{\gamma_i a}\) justifies summation at each fixed input.

Writing \(h_T=a^{-1}\log|T|\), the losses from \(\gamma_i h_T\) are exactly \((\gamma_i-1/2)(h_T-z)\) below \(h_T\) and \((1-\gamma_i)(z-h_T)\) above it.
Both coefficients are fixed and strictly positive.
For \(l=0\) the factorial estimate reads \(1\), with \(\Phi(0,q)=q\).
For \(l=O(a)\), attainment of the upper rate forces the losses from the slopes and from \(\Phi\) to be \(o(1)\) on the same part since there are only \(O(1+a)\) parts.
The second derivative bound on the segment between \(p\) and \(q\) gives the displayed quadratic lower bound by continuity also at \(p=0\).
The maximum of \(p,q\) stays bounded, so \(p-q=o(1)\) even when \(q\) tends to zero.

For \(B\) the factor \(e\) comparison turns the sum bounds into individual upper bounds.
Their logarithms add to \(-ha+o(a)\) because \(\sum_i\gamma_i=2\).
Equation (5) leaves only \(o(a)\) total slack, forcing each color weight to reach its bound uniformly both at the chosen length and after summing over lengths.
Hence \(\ell_i/a=\gamma_i h+o(1)\) for all three colors.
Their sum gives \(h=1/2+o(1)\), yielding (2) and the uniform-color exponent \(-1/6\).

### Every subset of the stated size

Once \(B\) is chosen, its uniform lower bounds apply to every sequence \(B'\subseteq B\) with the stated logarithmic size.
Summing (2) on \(B'\) gives the rate \(\gamma_i/2\) for the second integral in (7).
Taking absolute values inside and splitting by sign preserves a part of at least this rate up to \(o(1)\) in the normalized logarithm.
Its endpoint tends to \(1/2\) by (9), where a negative part could contribute only \(\exp(o(a))\).
On the positive part the exponential factor is at most \(\exp(\gamma_i a/2+o(a))\), so \(L\ge\exp(-o(a))\).
The tail estimate gives \(m\le\exp(-a/2+o(a))\).
The threshold \(L/(2m)\) is therefore at least \(|B'|\exp(-o(a))\), and the retained measure is at least \(L/(2|B'|)\).
These bounds prove (3) with \(X_i\) allowed to depend on both the color and the subset.
The fourth moment on this set alone is at least \(\exp(3a/2-o(a))\).
Orthogonality counts ordered quadruples because multiplication by \(c_i\) preserves and reflects equality of sums.
The upper bound \(|B'|^3\) follows by solving for the fourth entry, giving (4).

### Inputs and limits

I checked the selected proved decisions and matched the mathematical texts before assessment history to the digests and relevant independent bindings listed below, using the recorded final LF variant for v5.
At fixed \(P\), concatenation gives the supremum of the normalized log integrals after restoring the factor \(e^{nt}\) removed in C933 v90.
Thus C933 v136 gives \(0\le\log Z(\mu)\le n p_P(\mu)=o(a)\) for every chosen length along the shrinking sequence.
I used the accepted pressure theorem without repeating the underlying proof audits.
I did not reopen external originals or review unrelated results of earlier versions, development history or strategy.

For the comparison in the introduction, v5 (10) gives exponential decay at \(\log S(J)=o(k)\) for a prescribed family of \(\exp(o(a))\) supports of size at most \(\rho n\) with fixed \(\rho<3/(2e)\) and uniformly \(o(k)\) exceptions.
The proof of v6 allows arbitrary restrictions through (5), provided the retained mass meets its hypothesis.
It supplies necessary conditions and leaves open the case of dispersed words with few signings and both upper estimates in v1.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common targets](../../claims/Yin_C_G0987_v6.md#statement) | Every indicated shrinking sequence, three distinct multipliers varying with the record, fixed probabilities in the open range, either parity at \(k\sim a\), all collections meeting the weight hypothesis, (1)–(4) and the examples. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0987_v6.md#grouping) | Interleavings, full mass, (5), both deletion estimates, logarithmic grouping and uniformity. |
| [Finding](#finding) | [Fourier bounds](../../claims/Yin_C_G0987_v6.md#fourier) | Every nonempty finite set with integral images for the chosen color, both tails and (6)–(9), including the length loss at zero and attainment for \(l=O(a)\). |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0987_v6.md#equality) | Simultaneous equality of the three bounds for both weights, length ratios and size of \(B\). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0987_v6.md#energy) | Every indicated sequence of subsets, separate positive parts for each color, threshold, fourth moment and limits of the restrictions. |
| [Finding](#finding) | [Signed lists](../../claims/Yin_C_G0987_v1.md#statement) | Occurrences, signing count, absolute convergence and zero-frequency normalization in (1). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0987_v1.md#records) | Monic irreducible inputs, columns, total measure, length regime and critical pressure upper bound. |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | Two separate upper estimates for comparison only. |
| [Finding](#finding) | [Return weights](../../claims/Yin_C_G0987_v5.md#statement) | Fixed-length signed weight, independent multiplier law, \(C_2(k)\) and scope of the coefficient comparison. |
| [Finding](#finding) | [Extra equation](../../claims/Yin_C_G0987_v5.md#basis) | Full sum in (3) for \(b=2\) on \(I\) without the short representation condition. |
| [Finding](#finding) | [Even lengths](../../claims/Yin_C_G0987_v5.md#even) | Scope of the lower estimate at \(k\sim a\) for comparison only. |
| [Finding](#finding) | [Signing cutoff](../../claims/Yin_C_G0987_v5.md#signs) | Prescribed families, uniform exceptions and the strict threshold in (10) for comparison. |
| [Finding](#finding) | [Record definition](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease and irreducibility below the elementary threshold. |
| [Finding](#finding) | [Pressure normalization](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation and fixed-input infimum before restoring the exponential factor. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1), total measure, Haar probability and all finite lengths. |
| [Finding](#finding) | [Order of limits](../../claims/Yin_C_G0933_v136.md#limits) | Successive length limits at the fixed polynomial. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of v1 conventions, records and moment tests. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Independent coverage of v5 upper bound, coefficient comparison and signing cutoff. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict record reduction. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage of the elementary pressure normalization. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of C933 v136 (1) and the pressure limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of C933 v136 for arbitrary monic inputs and every length. |
