---
author: Yin
---

# Reconstructing trace factors at primes with two local roots

<a id="census"></a>
## Complete recovery on four primitive directions

For \(P_\epsilon=q(1+\epsilon X^{u+v})-(q+1)(X^u+\epsilon X^v)\), the table gives the results of testing every local factor choice through half the trace degree at one indicated prime \(\ell\).
Each prime has exactly one repeated trace residue and its two local roots split over \(\mathbb Q_\ell\).
The column \(k\) is the precision of the centered coefficients in powers of \(\ell\); the quadratic block was lifted to \(2k\) digits.
The cross column counts the candidate orientations taking one local root from that block.
The bound column counts all candidates surviving the coefficient magnitude test, before the exact gcd check.

| \(\epsilon\) | \(q,u,v\) | \(\ell\) | trace degree | discriminant valuation | \(k\) | candidates | cross | within bound | proper original factors recovered through half degree |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| \(-1\) | \(2,3,134\) | 19 | 68 | 2 | 3 | 31 | 16 | 0 | none |
| \(-1\) | \(5,2,45\) | 173 | 23 | 2 | 2 | 31 | 16 | 0 | none |
| \(-1\) | \(57,1,221\) | 11 | 110 | 4 | 5 | 127 | 64 | 0 | none |
| \(+1\) | \(2,1,13\) | 139 | 7 | 2 | 2 | 31 | 16 | 1 | \(X^6-X^5-X^3-X+1\) |

The respective lists of simple residual trace factor degrees, apart from the one repeated linear residue, are \((4,9,15,38)\), \((2,2,8,9)\), \((2,5,6,9,14,72)\), and \((1,1,1,2)\).
The second row includes two distinct degree-two factors.
Each full local orientation is counted separately, retaining the two choices at a split when they differ at the selected precision.

The first three trace polynomials are irreducible since any proper rational factorization would have a factor through half degree.
Their original endpoint remainders have respective degrees \(136,46,220\) and are irreducible by the [circle-conjugate and rational recovery criterion](../../../claims/Yin_C_G0901_v348.md#rational).
All three heights are not perfect powers, so the [leading coefficient argument](../../../claims/Yin_C_G0901_v333.md#dilations) gives irreducibility of every positive common dilation of each remainder.
For the last row the two distinct global factors actually use the same residue \(t=52\bmod139\), with cross resultant of magnitude \(278\); its sextic yields the [known Salem number](witnesses.md#witness).
The calculation locates this divisor from the selected prime, without supplying either global factor to the program. [Reciprocal-sign proof](../../../claims/Yin_C_G0901_v349.md#sextic)

<a id="method"></a>
## Modular and rational checks

The [verifier](trace_factor_recovery.py) forms the trace polynomial by the three-term recurrence and factors it in the prime field.
It lifts the pairwise coprime blocks by multifactor Hensel lifting and checks their product modulo \(\ell^{2k}\) against the original leading coefficient and polynomial.
For the quadratic block it inspects the discriminant valuation and leading square class, lifting the unit square roots to compute the possible individual linear factors modulo \(\ell^k\).
It checks the remainder of division by each such linear factor at this precision.
The discriminant valuation in the table equals that of the quadratic block since the remaining blocks are simple and separated.

For every admissible local selection of trace degree \(h\) it forms the reciprocal lift \(\widetilde S\), checks its division into \(P_\epsilon\bmod\ell^k\), and centers the coefficients of \(X(P_\epsilon/\widetilde S)\widetilde S'\).
The [four-term bound](../../../claims/Yin_C_G0901_v347.md#coefficients) and its [reciprocal counterpart](../../../claims/Yin_C_G0901_v349.md#recovery) require every coefficient to have absolute value at most \(4(2q+1)(2h)\).
The modulus exceeds twice that bound for every allowed degree.
For surviving vectors the gcd with the derivative difference over \(\mathbb Q\) is normalized to a primitive integral polynomial, and its degree, reciprocal form, endpoints, reduction and exact numerator equality are checked.
The whole remainder supplies an additional positive control for the reciprocal lifting and numerator, including on the three irreducible rows.
The local-to-global use of logarithmic derivative coefficients has antecedents in polynomial factor recombination. [Hart, van Hoeij and Novocin](https://wrap.warwick.ac.uk/id/eprint/43600/)
The explicit size bound and the treatment of the repeated residue in these calculations are proved for the given four-term sections.

<a id="reproduction"></a>
## Running the four rows

The four rows were run with Python 3.14 and SymPy 1.14.0.
From the repository root run

~~~powershell
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0185/trace_factor_recovery.py
~~~

For one row append, for example, `--row 5 2 45 173`; for the positive witness append `--row 2 1 13 139 --reciprocal`.
