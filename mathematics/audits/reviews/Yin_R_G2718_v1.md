---
author: Yin
---

# Independent review of the length and Mahler measure bounds for cyclic traces

<a id="finding"></a>
## Estimates uniform in the number of matrices

At 2026-12-29T17:54 UTC I completed the mathematical check for Sheng Yin of the entire [eighth version](../../claims/Yin_C_G0985_v8.md#statement), SHA-256 `0BE4C9D48E8BC7F24D22D84D04F275ED33B4229FC24D3990665D838F2B5C401F`.
I worked as an isolated Codex reviewer outside proof development, with no development discussion or author defense.
I reported my first findings from the candidate before reading the supporting arguments, assessments, earlier reviews or source records.
I find (2) proved for every list and every positive integer \(q\) satisfying (1) under the stated size restrictions.
The deduction of (3) and its two-point corollary is valid subject to acceptance of the [large mass bound](../../claims/Yin_C_G0985_v7.md#statement), which was pending at this check.
That input is unnecessary for (2).

### Fourier coefficients and the second moment

For \(D>0\), take a set \(S\) of size \(D\) with \(A(S)\ne0\).
The averages \(D^{-1}\sum_{i\in S}a_{g(i)}^2\) sum to \(2E\) over \(g\) and are each at most \(E/D\).
The arithmetic-geometric mean inequality therefore gives the stated upper bound, including at \(D=2\), while (1) gives the lower bound \(1/q\).
For \(D\ge2E\) this yields \(2^{D/2-1}\le2Eq\), and all smaller degrees already satisfy the required estimate.
This use of the degree estimate allows either exceptional sign and ordinary endpoints.

On the imaginary segment, \(\sqrt{1+u^2x_i^2 a_{g(i)}^2}\le\exp(a_{g(i)}^2/2)\) gives the claimed supremum after the sign average.
Differentiating the trigonometric polynomial twice costs at most the supremum times \(2\sum_{j=1}^D j^2\), and the quadratic coefficient enters with factor \(-2\).
For cosine and sine together the diagonal terms give \(E\) per permutation, while the two squares give \(|s_h|^2\) by translation and complex conjugation.
The factor \(1/2\) in the quadratic form leaves exactly \(n(|s_h|^2-E)\), even at zero frequency or a frequency of order two.
This also covers \(D=0\), and \(E\ll e^{E/2}\) gives (4).

Each ordered pair of positions occurs twice in the sum of \(c_g\).
With the positive Fourier sign in the candidate the two correlations transform to \(s_h s_{-h}\) and \(s_h^2\), respectively.
Both contribute \(n^{-1}\sum_h |s_h|^4\) by orthogonality, and \(\sum_h|s_h|^2=nE\).
In the expansion of the second moment each relative permutation occurs \(2n\) times, and removing the empty set subtracts one inside each parenthesis.
Only an upper bound on that parenthesis is needed.
Cauchy–Schwarz bounds \(\sum_i|a_i a_{g(i)}|\) by \(E\), so both products have modulus at most \(e^E\le4e^E c_g\) when some \(|a_i a_{g(i)}|\ge1/2\).
Otherwise the two positive products are bounded by \(e^{\pm b_g}\) and their mean minus one by \(b_g^2e^E\).
Consequently (5) controls the sum, and \(|A(S)|\le q A(S)^2\) gives (6) including zero sums.

### From words to measure

The matrix entries give one power of \(z\) for each column bit equal to one and one parameter for each change of bit.
Any even change set closes the word for either initial bit, and reflecting edges by \(i\mapsto j-i\) reflects vertices by \(i\mapsto j+1-i\).
Thus the word expansion and its symmetry hold for both parities without strictness or nonvanishing.
The two complementary words contribute total coefficient norm two before weighting, even when their powers coincide.
Averaging over the group counts stabilizers with exactly the multiplicities of (1), so the factor \(1/n\) cancels the \(n\) in (6).
Since \(E>1\), the logarithm of \((1+D)^3\) and all absolute constants are absorbed in (2).

Global negation preserves the trace, every even sum and the endpoint count.
With \(a_0=-1-\varepsilon\), \(0<\varepsilon\le1\), the cutoff \(\alpha=1/2\) in version 7 is covered by (1), and the endpoint penalty vanishes since \(|F(1)|\ge1\).
For at most one ordinary endpoint take \(\gamma=1/2\) once \(E\ge2\).
For either endpoint allowance the range below the applicable threshold is bounded in terms of \(\gamma\), so \(E\ll_\gamma 1+\log q\) also holds when \(q=1\).
Equation (2) now gives \(L(F)\le(2q)^B\) for some \(B\) depending only on the allowed fraction.
The trace is monic with constant term one, so its integral coefficients give \(1\le k\le L(F)\) for its support size \(k\).
The [support theorem](../../claims/Yin_C_G0345_v163.md#statement) gives either zero total logarithmic measure or at least \(c/(k^4\log(2k))\).
Since \(\log(2k)\le2k\) and \(2q\ge2\), increasing a single exponent beyond \(5B\) absorbs \(c/2\) in the lower bound while preserving the upper bound.

### Examples and evidence

In version 2 it is \(R\), the denominator of the two-point sums, that can play the role of \(q\) here.
At each denominator prime remove the unique index of negative valuation from each even set containing it.
The remaining set has odd size and reflection fixes no other index in odd length, so reflected products pair off and cancel modulo the remaining precision.
Restoring that factor and multiplying by \(R\) gives local integrality, and repetitions in \(A(S)\) preserve it.
Thus under the two field choices and pairwise coprimality there, any fixed bound on \(R\) gives a uniform gap for integral traces with \(F(1)\ne0\), including composite odd lengths and zeros when allowed.
The rational test in version 5 places no such upper bound on the separate denominators.
For lists of nonzero entries at odd prime lengths as in version 6 one may take \(q_1=q\) and \(q_2=2nq\), since summing the orbit sums at each even degree gives \(2n\) times its elementary symmetric sum.
Hence \(\log q\gg n\) for sufficiently large odd primes with a fixed cutoff, independently of the size of the measure.

I checked the cited project statements, the arguments at the interfaces used here and the recorded [measure convention](../literature/Den09/Yin_U001.md#mahler-measure).
For the support estimate I used the [first](Yin_R_G0562_v163.md#whole-proof) and [second independent reviews](Yin_R_G0562_v163.md#second-whole-proof) at their recorded scope.
I found no missing source for the new deductions.
I verified that the clarified corollary and revised heading in version 7, SHA-256 `BB54C4556D27D89AE2768364D454201F7EE965CD9FF2EA2F46DBEE27F4638696`, leave the estimate used here unchanged.
This finding does not independently certify all upstream proofs, the original literature proofs or completion of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Length and measure](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Length and measure](#finding) | [Statement](../../claims/Yin_C_G0985_v8.md#statement) | Every length at least three, both signs, real lists, all common denominators in (1), both endpoint allowances and the constants in (2) and (3). |
| [Length and measure](#finding) | [Fourier bound](../../claims/Yin_C_G0985_v8.md#frequency) | All degrees including zero, imaginary segment, quadratic extraction and every frequency in (4). |
| [Length and measure](#finding) | [Second moment](../../claims/Yin_C_G0985_v8.md#moment) | Both correlations, multiplicities and product estimates in (5) and (6), word average and (2). |
| [Length and measure](#finding) | [Gap](../../claims/Yin_C_G0985_v8.md#gap) | All hypotheses and uniformity of (3), the two-point consequence and both comparisons. |
| [Length and measure](#finding) | [Trace](../../claims/Yin_C_G0985_v1.md#product) | Ordered product, cyclic words, leading and constant coefficients for the enlarged range. |
| [Length and measure](#finding) | [Reflection](../../claims/Yin_C_G0985_v1.md#reflection) | Edge and vertex actions for both parities, multiplicities and the two field conventions. |
| [Length and measure](#finding) | [Two-point sums](../../claims/Yin_C_G0985_v2.md#budget) | Clearing all even sums by R under pairwise coprimality in odd length, independently of the sign. |
| [Length and measure](#finding) | [Degree](../../claims/Yin_C_G0985_v3.md#degree) | Arithmetic-geometric mean bound with nonzero sums of modulus at least the reciprocal of q. |
| [Length and measure](#finding) | [Rational test](../../claims/Yin_C_G0985_v5.md#test) | Scope of (5) and absence of an upper bound on the separate denominators. |
| [Length and measure](#finding) | [Prime length](../../claims/Yin_C_G0985_v6.md#statement) | Nonzero entries, two fields, at most one ordinary endpoint, endpoint magnitude and both denominator tests. |
| [Length and measure](#finding) | [Symmetric sums](../../claims/Yin_C_G0985_v6.md#application) | Passage from a common orbit denominator to the two tests with the factor 2n. |
| [Length and measure](#finding) | [Large mass](../../claims/Yin_C_G0985_v7.md#statement) | Conditional use of (2) with cutoff one half and a nonzero integral endpoint value, for both endpoint allowances. |
| [Length and measure](#finding) | [Support](../../claims/Yin_C_G0345_v163.md#statement) | Full one-variable integral input with arbitrary degree, coefficients and multiplicities, using (1) only. |
| [Length and measure](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm of total Mahler measure including circle zeros. |
