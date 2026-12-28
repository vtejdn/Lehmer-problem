---
author: Yin
---

# Independent review of weighted polynomial bases with a unit resultant

## Finding

At 2026-12-28T13:33 UTC a separate AI reviewer for Yin checked the full statement and argument of [G0933 v211](../../claims/Yin_C_G0933_v211.md#statement) before its assessment.
The inspected file had SHA-256 `9BC373754120460EC7199CCC5DA51F2638A88BE289789E405CB5E6717F937889`.
The reviewer had no part in development and received the fixed object and review scope without development discussions or prior verdicts.
The reviewer reported an initial judgment from the argument and necessary mathematical inputs before checking the comparison texts, source evidence and the earlier circle expansion's assessment.

The proof establishes (1), (2) and the specialization to the input weight at their stated scopes.
The construction works for every fixed monic irreducible \(P\in\mathbb Z[X]\) of positive degree, bounded conjugation-invariant probability density \(p\), real \(C\) and integer \(n\ge1\).
The same unit works for all \(0\le j<d\) at each level.
No mathematical gap or unresolved substantive source input was found.

### Evaluation and approximation

The circle logarithm is integrable even at a root, and translation in \(L^1\) against bounded \(p\) gives a continuous weight with the required symmetry.
The positive continuous norm weight bounds the coefficients on each norm ball, and the constant 1 and the power basis give feasible competitors for the minima.
For \(|u|=1\), the real part of \(-\sum_{j\ge1}(\bar u z)^j/j\) has the stated boundary logarithm in \(L^2\), by square summability and the pointwise radial limit off \(u\).
Poisson averaging at an interior point recovers its real part there.
The interior Poisson kernel is bounded for each such point, which justifies Fubini, and the defining integral handles boundary roots directly.
Reflection contributes \(d\log|\alpha|\) at each exterior root, so summing the integrals with \(P\) monic gives \(\sum_\alpha L_\alpha=-d\beta\).
The reversed polynomial at \(1/\alpha=\bar w_\alpha\) has value \(\alpha^{-nd}Q(\alpha)\) and the same weighted boundary maximum as \(Q\).
Multiplying the resulting bounds over all roots gives (4), with a nonzero integer resultant for integral \(Q\) avoiding \(P\) by irreducibility.
An integral basis spans 1, so at least one member avoids \(P\).

For the symmetric quantiles the distribution function takes value \(1/2\) at \(\pi\).
At a flat interval at most one sample can have the corresponding quantile value, so the count discrepancy stays within 1.
The translated kernel has variation at most \(2\log(4m)\) since \(1-e^{-1/m}\ge1/(2m)\).
Integration by parts has no endpoint contribution because the signed mass vanishes.
The zero means and the lower bound \(-1/(2m)\) on \(K_r-K_1\) give the \(L^1\) bound \(1/m\), hence the smoothing cost \(d\|p\|_\infty\) after scaling.
The product has real coefficients and all its zeros outside the disk, so harmonicity extends the estimate to the closed disk.
Reversal preserves the boundary modulus and gives a nonzero denominator at the designated exterior root, including when the exact weight polynomial has degree below \(d\).

### Lifts, rounding and growth

The class of \(X\) is integral and its first \(d\) powers starting with 1 form a field basis over \(\mathbb Q\), so \(B\) is a full order.
Doubling one coordinate per complex pair puts the target in the unit theorem's sum-zero hyperplane, where a bounded fundamental region supplies the simultaneous \(O_P(1)\) error even in rank zero.
Conjugate interpolation at the distinct roots gives real polynomials of degree at most \(nd-1\) with the stated integral remainders.
For \(m=n-1>0\), the denominator cancels the factor \(e^{mL_\alpha}\) in the unit estimate and the numerator leaves \(e^{-h}\) after weighting.
The two errors together cost at most \((4m)^4 e^{2d\|p\|_\infty}\), or 1 for \(D^m\).
At \(n=1\) ordinary interpolation suffices, including \(P=X\) with \(j=0\).

Each remainder basis is unimodular by unit multiplication.
Nearest-integer rounding gives coefficients of absolute value at most \(1/2\), and each division lowers the degree bound by \(d\).
Reversing the divisions expresses the corrected lift as a sum of integral remainders times powers of \(P\), preserving its first class.
The norm of that class has absolute value 1 for \(j=0\) and \(|P(0)|^j\) for \(j>0\).
Each lower level uses at most \(d/2\) times the largest uncorrected lift bound there, scaled by \(\rho^{n-k}\).
Multiplying an earlier corrected lift by a further power of \(P\) only extends those powers of \(\rho\), giving a subsum of (1).
The quotient basis and the kernel \(P\mathbb Z[X]_{<(n-1)d}\) give the asserted integral basis by induction.

The polynomial loss in the sum is subexponential even at \(\beta=\log\rho\).
Under \(h\ge f\), the upper exponent is at most \(\max(0,\beta)\) and the positive part of the lower estimate matches it.
For exact polynomial weights the strict inequality \(\rho e^{-\beta}<1\) bounds the geometric sum uniformly after division by \(e^{n\beta}\).
For \(h=f\) without circle roots, all reflected radii are strictly below 1, so the Poisson mixture is bounded and the two Fourier series are absolutely convergent.
The monic root formula supplies the constant \(\mu\), and pairing the two signs of each nonzero frequency gives \(\int pf\,d\nu=\mu-d^{-1}\sum_{j\ge1}|\sum_\alpha w_\alpha^j|^2/j\).
This verifies the sign, factor of two and threshold \(\beta>0\) for the asserted constant-factor estimate.

### Sources and limits

The recorded inspection of Conrad's *Dirichlet's Unit Theorem*, Section 3, pp. 3–7, covers arbitrary full orders and the doubled complex coordinates used here.
The convention in Deninger's arXiv:0905.0604v1, Section 1, pp. 1–2, gives total logarithmic Mahler measure, with no division by degree.
The reviewer used those source records and checked applicability without re-auditing the original proofs.
Only the elementary circle expansion was needed from G0917 v5.
The earlier weighted \(L^2\) minima, the hyperbolic-unit lattice and the principal-part corrections explain the motivation and methods.
Their full theorems were neither invoked nor rechecked.
This review covers the intermediate claim alone and gives no uniform constants as \(P\) varies or Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and construction](../../claims/Yin_C_G0933_v211.md#origin) | Mathematical motivation and extent of the comparisons. |
| [Finding](#finding) | [Minima and basis](../../claims/Yin_C_G0933_v211.md#statement) | All hypotheses, quantifiers, inequalities, limits and exact-weight conditions. |
| [Finding](#finding) | [Resultant estimate](../../claims/Yin_C_G0933_v211.md#evaluation) | Interior, boundary and exterior evaluation and product lower bound. |
| [Finding](#finding) | [Polynomial approximation](../../claims/Yin_C_G0933_v211.md#envelope) | Quantiles, variation, smoothing, harmonic extension and reversal. |
| [Finding](#finding) | [Conjugate values](../../claims/Yin_C_G0933_v211.md#lifts) | Full order, unit choice, real interpolation and norm estimate. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0933_v211.md#rounding) | Integrality, residue classes, resultants, basis and summed cost. |
| [Finding](#finding) | [Input weight](../../claims/Yin_C_G0933_v211.md#ratio) | Poisson representation, Fourier identity and sharp range. |
| [Finding](#finding) | [Circle expansion](../../claims/Yin_C_G0917_v5.md#coefficient) | Boundary logarithm in square mean and its Poisson extension. |
| [Finding](#finding) | [Unit theorem](../literature/Con26/Yin_U002.md#con26-u002) | Cocompactness in every signature for the actual order. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural logarithm and monic root formula. |
| [Finding](#finding) | [Successive minima question](../../claims/Yin_C_G0933_v208.md#origin) | Motivation from simultaneous divisibility. |
| [Finding](#finding) | [Earlier distribution](../../claims/Yin_C_G0933_v208.md#statement) | Weighted \(L^2\) norm and the forced factors in the comparison. |
| [Finding](#finding) | [Earlier limits](../../claims/Yin_C_G0933_v208.md#scope) | Distinction between divisibility and control of the quotient. |
| [Finding](#finding) | [Earlier fixed unit](../../claims/Yin_C_G0345_v670.md#statement) | Hyperbolic-unit setting of the lattice comparison. |
| [Finding](#finding) | [Weighted conjugates](../../claims/Yin_C_G0345_v670.md#lattice) | Analogy with scaling the embedding lattice. |
| [Finding](#finding) | [Pole corrections](../../claims/Yin_C_G0147_v227.md#proof) | Descending levels preserve higher corrections. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0147_v227.md#rounding) | Simultaneous correction at a single level as methodological background. |
