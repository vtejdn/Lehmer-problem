---
author: Yin
---

# Independent review of the cyclotomic periods detected by the first prime discrepancy

At 2026-12-11T04:17 UTC a reviewer for Yin checked all three sections of the fixed G0147 v123 claim and their direct interfaces.
The reviewer contributed to the v119 estimate for uncorrected inputs.
The present review used the fixed v123 proof and its dependencies independently of the development of the cyclotomic correction.

<a id="finding"></a>
## Uncorrected first coefficient, disjoint derivative supports and the power window

I find (1)–(4) valid for the stated signed corrections and sparse Laurent representations.
The cutoff is the first discrepancy of the original \(F\) under powering.
Only the coordinates \(a_{pk}\) for \(1\le k\le g\) enter the correction term, and its exact value includes cancellations between periods at the same valuation.

The two polynomials have constant coefficient one and measures \(\nu,p\nu\), so their quotient has a finite first discrepancy.
Extracting \([z^g]Bz(\log(F_{[p]}/F))'/g\) gives \(b\) since \(B(0)=1\).
The factors \(B_j\) remove the two polynomials' exterior roots separately, giving \(\|B\|_2=e^{(p+1)\nu}\).
The two inner derivative terms divided by \(g\) have combined bound \(2e^{(p+1)\nu}\) by Parseval and the multiplier \(n/g\le1\).
This extraction remains valid if the corrected quotient already has a nonzero coefficient below \(g\).

Writing \(h=\log|H|-m(H)\) and \(T_p\) for the probability-normalized power averaging map, the centered logarithm of the corrected quotient is \(pT_p h-h\).
The sparse coefficient bound for each complex Laurent factor gives \(\|h\|_1\le2K\log2\) after the exponents are summed in absolute value.
This covers negative exponents and all scalar and monomial factors.
The Fejér mean of \(B\) has supremum at most \(e^{(p+1)\nu}\), giving the corrected-log contribution \(4e^{(p+1)\nu}(p+1)K\log2\).
Circle zeros and poles have integrable logarithms; the positive Fourier coefficients of \(\log|R|\) equal half the Taylor coefficients of its normalized formal logarithm.
The correction contribution is therefore the coefficient convolution with \(z(\log R)'\) through \(g\).
Cauchy–Schwarz gives \(e^{(p+1)\nu}\sqrt{E_{p,g}(C)}\) after division by \(g\), with no further factor of two.

A binomial of period \(pk\) contributes the difference of logarithmic derivatives of \((1-z^k)^p\) and \(1-z^{pk}\).
Their coefficients cancel at multiples of \(pk\); the remaining coefficients are \(-pk\,a_{pk}\) at \(n=kr\) with \(p\nmid r\).
For \(n=p^jv,\ p\nmid v\), this gives exactly \(-p^{j+1}\sum_{u\mid v}u\,a_{p^{j+1}u}\).
Distinct \(j\) have disjoint support and the lcm count is taken only within one \(j\).
At each \(k\) the coefficient of \(a_{pk}\) at \(n=k\) is \(-pk\); induction over \(k\) proves the claimed equivalence for vanishing through \(g\), including \(g=1\).
As a finite check I directly expanded the powered binomials and divided series to compute \(zR'/R\) for 80 signed inputs across \(p=2,3,5,7\) and truncations through 29.
The grouped coefficient vectors and the lcm quadratic forms agreed exactly.

Each single period has at most \(g/k\) nonzero coefficients before truncation, giving the first estimate in (3) by the Euclidean triangle inequality.
For the second, \(\sum_{v\le V}\sigma_{-1}(v)^2\le V\sum_{h,k}(hk\,\operatorname{lcm}(h,k))^{-1}\), and the gcd decomposition gives a convergent sum of \(d^{-3}a^{-2}b^{-2}\).
Bounding \(v^2\) by \(V^2\) then gives \(\sum_{v\le V}\sigma_1(v)^2\ll V^3\).
The summand for layer \(j\) is thus at most an absolute constant times \(p^2M^2g\,p^{-j}\); the geometric sum is at most two uniformly in the prime.

Finally the full-power congruence applies before adding \(C\), and reversing the polynomials preserves its modulus \(q=p^{1+v_p(m)}\).
The first coefficient of their difference equals \(b\) because their original constant terms are one.
Substitution of \(|b|\ge q\) in (1) gives (4), including its positive part.
For fixed \(p\), bounded \(m\,m(P)\), \(q\to\infty\) and \(K=o(q)\), this forces the stated total energy, the weighted sum of visible multiplicities, and the lower bound for \(g\) when those multiplicities are uniformly bounded.
For the least dyadic \(m\) in the specified window one has \(u\le m\,m(P)<2u\) and \(q=2m\).
If every visible coordinate vanishes, (1) itself forces \(K\gg_u1/m(P)\) on a shrinking sequence.
An energy lower bound spread across several occupied valuations only guarantees that one of them pays at least the average over those valuations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uncorrected first index](../../claims/Yin_C_G0147_v123.md#coefficient) | Choice of cutoff, centering, cost of signed Laurent factors, inner derivatives, Fourier convolution and constants in (1). |
| [Finding](#finding) | [Valuation layers](../../claims/Yin_C_G0147_v123.md#layers) | Binomial transformation, disjoint supports, exact divisor and lcm formulas, triangular inversion, and both estimates in (3). |
| [Finding](#finding) | [Positive measure window](../../claims/Yin_C_G0147_v123.md#window) | Genuine power congruence, positive-part inequality, occupied layers, multiplicity bound and dyadic specialization. |
| [Finding](#finding) | [Weighted coefficient bound](../../claims/Yin_C_G0147_v95.md#weighted) | Normalized inner factors, derivative multipliers and Fejér contraction at the true first index. |
| [Finding](#finding) | [Sparse centered logarithm](../../claims/Yin_C_G0912_v2.md#centered-logs) | Circle \(L^1\) bound for complex Laurent factors, scalars, monomials and signed multiplicities. |
| [Finding](#finding) | [Power transfer](../../claims/Yin_C_G0147_v87.md#row) | Centered transfer by \(pT_p\) for full powers, including signed products. |
| [Finding](#finding) | [Binomial powering](../../claims/Yin_C_G0147_v103.md#kernel) | Effect on periods divisible by \(p\) and periods coprime to \(p\). |
| [Finding](#finding) | [Full cyclotomic covariance](../../claims/Yin_C_G0912_v2.md#cyclotomic-periods) | Comparison with the energy of the entire signed correction before powering. |
| [Finding](#finding) | [Uncorrected comparison](../../claims/Yin_C_G0147_v119.md#coefficient) | Comparison with the separate reflected power sums at the original first index. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise modulus at the full \(m\)-th power, without a degree-preservation requirement. |
| [Finding](#finding) | [Dyadic measure window](../../claims/Yin_C_G0147_v118.md#coefficient) | Minimal choice of dyadic exponent and the size of the compulsory uncorrected coefficient. |
