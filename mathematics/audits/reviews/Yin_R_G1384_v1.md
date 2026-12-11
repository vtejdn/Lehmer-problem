---
author: Yin
---

# Independent review of square-sum estimates for cofactor frequencies

At 2026-12-11T05:15 UTC a reviewer for Yin independently checked the four sections of the fixed G0147 v131 candidate.
The reviewer received this argument after its development and checked the underlying real martingale and divisor estimates in the cited v130 inputs.

<a id="finding"></a>
## Cofactor filtrations, fourth moments and the fixed-window consequence

I find both inequalities of (1) valid with an absolute exponential dependence on the largest number of active cofactor bases.
The estimates hold for real coefficients and for pairwise coprime composite bases with arbitrarily high powers.
The growth condition (2) uses the integral binomial coefficients in the specified transfer.

Write the uniform circle point as \((J+u)/N\) with \(J\) uniform modulo \(N\) and \(0\le u<1\) uniform independently.
The highest power of each base divides \(N\); pairwise coprimality makes their product divide \(N\) and gives joint uniformity of their residue coordinates.
A frequency \(n=N/d_{\boldsymbol j}\) uses only \(u\) and those coordinates through their indicated depths.
Conditioning one depth lower in coordinate \(i\) gives all \(q_i\) lifts with equal probability.
Their arguments differ by the multiples of \(1/q_i\) in some order by the Chinese remainder theorem, and multiplying the argument by \(q_i\) yields the argument at \(\boldsymbol j-\boldsymbol e_i\).
Taking logarithms of the complete linear-factor product yields the coefficient \(1/q_i\) in the conditional expectation.
The root singularities occur on a null set and the logarithm belongs to \(L^4\).

In each positive coordinate the unprojected term is its last difference plus its coarser value times \(1/q_i\).
The coordinate projections commute, so iterating the one-coordinate decomposition gives the coefficient \(d_{\boldsymbol h}/d_{\boldsymbol j}\) including at zero depth.
If two multi-indices differ, their layers are orthogonal in a differing coordinate conditional on the others and \(u\), including when one corresponding depth is zero.
The restricted projections of \(F_{\boldsymbol h}\) have squared norms \(\|f\|_2^2/\prod_{i\in D}q_i^2\), since the coarser function still has the circle distribution.
The alternating sum over \(D\) gives (4).
The lower product bound \(1/2\) follows by telescoping the product over all integers from two, as the \(q_i\) are distinct.
For \(L^4\), each complementary conditional expectation has norm at most two.

The inverse of the one-coordinate geometric sum is the one-step upper difference.
Taking the product of these inverses gives the formula in the candidate including the zero boundary at the end of the box.
At fixed lower index the products of selected bases are distinct, bounding the sum of squared weights by \(\zeta(2)\).
A given nonzero upper coefficient is counted by at most \(2^r\) lower indices because all decrement coordinates belong to its support.
For the forward estimate the Cauchy–Schwarz split uses powers \(3/2\) and \(1/2\) of the reciprocal integer ratios.
These integer ratios are distinct at fixed lower index and the reverse sum of the \(1/2\)-powers for each upper index is bounded by the product of at most \(r\) geometric series.
Thus neither estimate charges the number of available coordinates.

At fixed support \(I\), grouping the layers by the depth in one coordinate gives real martingale differences, also after fixing signs in any other coordinate.
The sign bound and its inverse in v130 apply to this enlarged filtration and require no bound on the number of levels.
The iterative independent-sign fourth moment bound uses a distinct tuple of levels for each coefficient and then Minkowski in the circle and residue variables.
This gives (6) uniformly through the entire coordinate box, including \(I=\varnothing\).
In the full fourth moment a coordinate occurring in only one support kills that product on conditional integration.
For other products, Hölder provides the product of the four bounds in (6).
The two-point auxiliary variable has moments \(0,2,2,6\) in orders one through four, so each surviving mixed moment for its independent copies is at least one.
The nonnegative coefficients used in this comparison are essential.
Expansion gives \(\mathbb E(s+tX)^4=s^4+12s^2t^2+8st^3+6t^4\le(s^2+10t^2)^2\).
The resulting one-coordinate \(L^4\) inequality squared is bounded by the sum of the squared \(L^4\) norms of the constant part and ten times that of the linear part, by the triangle inequality in \(L^2\).
Induction charges \(10^{|I|}\) regardless of the number of coordinates in the ambient group.
This establishes the fourth moment control, while orthogonality and (4) give the lower second moment.
Hölder interpolation with exponents \(3/2,3\) and the two directions of the coefficient comparison yield (1).

If the cyclotomic quotient has bounded \(L^1\) norm and bounded support size on a subsequence, v130 bounds the sum of absolute coordinates and the numerator trace on that subsequence.
Divergence therefore forces \(t\to\infty\); the nonzero integer coordinates give \(\|a\|_2\ge\sqrt t\), and taking logarithms in the lower inequality gives exactly (2).
The prior prime-partition family has one active cofactor base at every frequency, consistently with its independent two-sided comparison.
The conclusion concerns this obstruction to the bounded-window construction; it supplies no uniform bound when the cofactor order is unrestricted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cofactor count and norm comparison](../../claims/Yin_C_G0147_v131.md#bound) | Real coefficients, composite bases, arbitrary depths, necessity for the binomial transfer and scope. |
| [Finding](#finding) | [Conditioning on residues](../../claims/Yin_C_G0147_v131.md#decompose) | Chinese remainder coordinates, conditional expectations, telescoping, orthogonality and both layer norms. |
| [Finding](#finding) | [Coordinate estimates](../../claims/Yin_C_G0147_v131.md#coordinates) | Inversion at the boundary, support incidence and both weighted square-sum estimates. |
| [Finding](#finding) | [Fourth moments](../../claims/Yin_C_G0147_v131.md#fourth) | Martingale sign changes, conditional cancellations, auxiliary variable, dimension-independent induction and interpolation. |
| [Finding](#finding) | [Conditional transfer](../../claims/Yin_C_G0147_v129.md#factor) | Bounded mean and divergent first numerator trace in the fixed-window obstruction. |
| [Finding](#finding) | [Divisor tail bound](../../claims/Yin_C_G0147_v130.md#tail) | Bounded coordinate mass for bounded \(t\) and bounded \(L^1\). |
| [Finding](#finding) | [Positive multiplicity expansion](../../claims/Yin_C_G0147_v130.md#parts) | Bounding the numerator trace once both coordinate quantities are bounded. |
| [Finding](#finding) | [Martingale estimate](../../claims/Yin_C_G0147_v130.md#rank) | Real martingale comparison, inverse sign change and iterated fourth moments for independent sign arrays. |
| [Finding](#finding) | [Prime-partition example](../../claims/Yin_C_G0345_v330.md#prime-energy) | Distinct prime cofactors and the prior square-root-size comparison. |
