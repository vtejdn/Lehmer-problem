---
author: Yin
---

# Independent review of the cost of three separate polynomial or rational factors

<a id="finding"></a>
## Bounds, attainment and equality cases

At 2026-12-29T13:19 UTC I found the full argument of [C979 v3](../../claims/Yin_C_G0979_v3.md#statement) valid given the stated three-line gap.
I reviewed the unassessed text at SHA-256 `522D41C6EAB118AA133656200D22731B7CF5A4302065F746614930EFBB39B873` as an isolated Codex reviewer for Yin outside proof development.
I reported my initial findings from the claim and the necessary mathematical passages before consulting prior assessments or findings.
I received no development discussion or author defense.

The gap required here is exactly [C978 v8, (1)](../../claims/Yin_C_G0978_v8.md#statement), with fixed joint degree bound \(D\) over \(E\), arbitrary conductor and a maximum over embeddings of a sum.
Its mathematical text had SHA-256 `621BA651F830B5DD41D74FF2FDCEA281F9434EEEC77B0BE47FD061769AF3BDB2` and no selected decision when inspected.
My conclusion for the steps using this gap is conditional on that input.
The constructions and the lower bounds by \(L\) alone are unconditional.

### Reduction and polynomial cost

Removing the initial monomial and reversing makes a normalized polynomial monic, so its nonzero reciprocal roots are algebraic integers.
Any subproduct of the normalized linear factors, including an initial monomial, remains normalized.
At each embedding the measure is the sum of the nonnegative \(\log^+\) of the reciprocal root moduli.
Extending to a common splitting field repeats each embedding equally often and exposes every conjugate of each reciprocal root.
Thus zero maximum is equivalent to torsion of every nonzero root by Kronecker.
For fixed \(D\), failure of a positive uniform gap would give a sequence of positive costs below \(1/j\), proving the stated sequential equivalence.

In both reductions the coefficient field over \(E\) contains the prescribed products, cleared polynomials, normalized gcd and quotients by field arithmetic.
The splitting field used to count orders imposes no extra degree requirement on the gap.
Clearing denominators and dividing by the gcd preserve the three distinct lines and their rank two.
The one-dimensional kernel is defined over the coefficient field and each coordinate is nonzero.

Lowest-order cancellation forces the minimum order to occur twice or three times.
At each prescribed root, two orders are already at least the median, so the common divisor contains \(G_0\), including the full root multiplicity in its unique \(P_\lambda\).
The deficits below the median sum to \(y_\lambda-x_\lambda\), even at ties.
After division the sum of the three measures at each embedding is bounded by the padding sum plus \(U-L\), since \(G/G_0\) contributes nonnegatively.
Either the cost is at least \(\max(L,L+\epsilon_D-U)\), or the gap forces all nontorsion multiplicities to agree at their respective roots.
In the latter case the gcd contains \(M\), costing at least \(L+2U\) in the added factors.
Taking the smaller bound gives (1).
The triple \(1,1+z,1-z\) attains the upper bound, which equals the lower bound even at \(3U=\epsilon_D\).
For strict inequality every minimizer falls in the latter case.
The prescribed quotients then exhaust the cost at every embedding, leaving exactly the zero-cost triples of (2) with the required rank and distinct lines.

### Rational cost

At each nonzero point the absolute changes in order count the coprime numerators and denominators without cancellation.
Uncrossing follows from the indicated nondecreasing difference of distances, also for negative orders.
The first two sorted distances cover \(y-x\), and the last two cover \((v-w)-(z-y)\).
Clearing adds the same order to the three entries, so gcd division leaves just \(v-w\) in their total order.
Weighting (5) at each embedding gives the lower bound \(L\) and bounds the reduced cost by the six-factor cost plus \(U\).
Orders at zero have no cost.

Below \(\epsilon_D-U\) the gap gives \(v=w\) at every nonzero nontorsion point.
The distances to the two extremes then cover \(z-x\), leaving at least \(\lvert w-y\rvert\) extra.
This proves (3) since the sum of the weighted extreme differences is \(L+U\) at every embedding.
The median construction attains that cost and gives the minimum through \(L+2U=\epsilon_D\).
Under strict inequality each minimizer lies below the gap cutoff.
Each nonzero nontorsion point has positive weight at some embedding by integrality and Kronecker.
The common lower bound at every embedding therefore forces \(w=y\) pointwise, without requiring one embedding to detect all points.
Removing \(G_0/A_i\) leaves ratios supported only at zero and torsion points, with initial scalar one by normalization.
Conversely such ratios are defined over \(E\) and preserve the cost on reduction to coprime terms, proving (4) with the stated line conditions.
These arguments also cover \(L=U=0\) and an empty prescribed family.

### Rotations, comparison and sources

The [strict record argument](../../claims/Yin_C_G0901_v163.md#rows) supplies monic irreducible unit polynomials of positive measure and singleton conjugate classes modulo torsion on the indicated tail.
Distinct rotations therefore have disjoint roots, and conjugation preserves the rotation form and the circle mean.
Three separate rotations give \(L=0,\ U=3\mu\), yielding the two thresholds and costs as stated.
For distinct exponent vectors the disjoint nontorsion supports still distinguish every pair after torsion factors and scalars are removed or inserted.
Here \(L+U>0\), so (3) excludes zero cost for \(L>0\) or \(U<\epsilon_1\).

For reduced triples over fields of bounded absolute degree the full relation descends by rank two.
Averaging the normalized root formula gives the sum of the absolute heights since reciprocal roots are integral and inversion preserves height.
The maximum dominates that average and they vanish together, giving the comparison with [C972 v7](../../claims/Yin_C_G0972_v7.md#statement) only at its own threshold.
Restricted collections need to contain the constructions for the asserted attainment argument to apply.
Even the leading coefficient of \(P(\lambda z)/P(0)\) can have unbounded degree as \(\lambda\) runs through roots of unity of prime order exceeding \(\deg P\).

I checked the selected decisions and independent findings for the strict record and bounded absolute degree inputs at the uses below.
The recorded source evidence supports the measure formula in Den09, Section 1, and the height normalization and irreducible zero case in Smy08, including the multiplicity qualification on p. 322.
I found no missing source for these uses.
I did not reopen the publications, independently reprove the input gaps or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Input](../../claims/Yin_C_G0979_v3.md#input) | Uniform gap formulation, sequence criterion, relation field, normalization, conjugates and zero cost. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v3.md#statement) | All prescribed products, multiplicities, embedding hypotheses, joint degree, (1), attainment and (2). |
| [Finding](#finding) | [Polynomial proof](../../claims/Yin_C_G0979_v3.md#proof) | Forced gcd, costs at every embedding, both alternatives, construction and strict equality cases. |
| [Finding](#finding) | [Rational factors](../../claims/Yin_C_G0979_v3.md#rational) | All hypotheses and conclusions of (3)–(5), order matching, clearing, weights, medians and both directions of (4). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0979_v3.md#rotations) | Record application, costs, thresholds, independence, bounded absolute degree comparison and restrictions on attainment. |
| [Finding](#finding) | [Relative degree gap](../../claims/Yin_C_G0978_v8.md#statement) | Conditional use of (1) on both normalized gcd reductions for fixed joint relative degree. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0901_v163.md#rows) | Eventual monic unit minima, positive measure and singleton classes modulo torsion. |
| [Finding](#finding) | [Record review](Yin_R_G0562_v1223.md#finding) | Prior coverage of strict improvement and exclusion of nontrivial torsion classes. |
| [Finding](#finding) | [Absolute degree gap](../../claims/Yin_C_G0972_v7.md#statement) | Comparison only, via the height sum of reduced polynomials and a relation in the field of definition. |
| [Finding](#finding) | [Absolute degree review](Yin_R_G2641_v1.md#finding) | Prior coverage of uniformity, full relations and root height sums under the absolute degree bound. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability arclength, monomials, additivity and the univariate root formula. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Nonzero algebraic integers with all conjugates of modulus at most one. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height, inversion, zero, multiplicities and averaging over embeddings. |
