---
author: Yin
---

# Three-site restrictions of dyadic trace differences on Salem minima

<a id="scope"></a>
## Question and scope

Can the [trace packet of C928 v7](../../../claims/Yin_C_G0928_v7.md#packet) extract a four-state diagonal and leave a small Euclidean error after keeping only the growing exterior powers?
A research delegate for Yin developed this computation on 2026-12-13 UTC for [S13](../../../strategies/Yin_S_G0013.md#next-step), tested the construction interactively and ran the retained verifier.
The three inputs are the [degree-ten Lehmer polynomial](../../../claims/Yin_C_G0147_v72.md#lehmer) and the [positive completions](../../../claims/Yin_C_G0147_v156.md#attainment) with total degrees 28 and 40, using \(H=1-z-z^3\) and \(H(z)+z^dH(1/z)\).
The test uses the first doubling, labels \(0,1,3,4\), ten rows and ten columns, and traces through 36.
The dyadic calculation uses \(q=1,8,160,512\) and 24 fractional bits per leg whenever the matrix determinant is odd.

## Files

[verify.py](verify.py) contains the polynomial inputs, modular and real witnesses, exact arithmetic and checks.
Polynomial arrays are in increasing exponent order.
The main calculation uses no external data.

<a id="reproduction"></a>
## Reproducing the three controls

Run the following command from the project root.
The retained calculation used Python 3.13.15 and its standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_G0205/verify.py
~~~

There are no file inputs, prerequisite runs, random choices or tolerances.
All arithmetic uses integers and rational numbers.
A failed check raises an exception, including with assertions disabled.
The program prints its report after all checks have succeeded and writes no files.
The retained inputs and verifier suffice to reconstruct all table entries from empty output storage.

<a id="roots"></a>
## Root and trace checks

The [reduction to finite checks](../../../claims/Yin_C_G0928_v7.md#controls) explains how the trace certificates prove the Salem property.
The following integers, divided by the indicated denominator, give successive test points for alternating signs of the trace polynomial.
The last column gives the lower numerator \(N\) for the exterior interval \((N,N+1)/10^{10}\).

| Degree | Prime | Denominator | Numerators of test points | \(N\) |
| --- | --- | --- | --- | --- |
| 10 | 2 | 10 | −20, −18, −14, −5, 10 | 11762808182 |
| 28 | 7 | 10 | −20, −19, −18, −16, −13, −9, −5, −2, 3, 7, 12, 16, 19, 20 | 14656439468 |
| 40 | 107 | 20 | −40, −39, −38, −36, −33, −29, −24, −19, −13, −8, −3, 4, 10, 16, 22, 28, 32, 36, 39, 40 | 14655719732 |

The verifier checks the trace lift by exact subtraction and excludes all modular factor degrees through half the trace degree.
It bisects the exterior interval 600 times.
To round a signed linear combination of powers it applies the lower or upper endpoint to each term according to its sign and checks that the entire interval lies strictly inside one rounding cell.
For the comparison without rounding it instead encloses each contracted error and then its square, accounting for intervals containing zero.

The program compares Newton sums with the traces obtained by reducing the powers of the variable in the polynomial quotient.
It checks the rational matrix equation, its reduction at each precision, every entry of the exact rational diagonal and every entry of the congruence for the integral packet.
It tests independence of the two rounded vectors at every site and verifies the minimal common power-of-two denominator.
The integer square root of the integer part of each scaled squared error supplies a lower endpoint, and the next integer supplies a strict upper endpoint.
Both endpoint inequalities are checked.

<a id="results"></a>
## Results and limits

The retained verifier completed the indicated scope.
For degrees 10 and 28 the determinants were \(-4940116089\) and \(-11226440937\).
Their absolute values were the least common denominators of the four selected inverse columns.
At that denominator the maximum absolute numerators were \(746897800\) and \(15875206840\), respectively.
For degree 40 the rank was six and the difference sequence through index 18 agreed with that of \(z^3-z^2-1\).
The program also checked the [recurrence of C928 v7](../../../claims/Yin_C_G0928_v7.md#singular) on all four row windows in each of the ten columns.
Its first window excludes the first target column even modulo two.

Let \(N_\rho=\lfloor10^6\,2^{-j}\|U-Z\|_F/2\rfloor\) with the shift \(j\) in the table.
The three bit counts give the maximum binary lengths of absolute entries of \(B,U,2^{73}Z\), respectively.
The denominator exponent \(b\) was exactly 73 throughout.

| Degree | \(q\) | \(j\) | \(N_\rho\) | Bit counts | \(\lfloor\alpha\rfloor\) | \(\beta\) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 1 | 0 | 11916165 | 1, 8, 81 | 5 | 73/74 |
| 10 | 8 | 0 | 2446228323 | 7, 15, 88 | 12 | 73/81 |
| 10 | 160 | 160 | 6466764 | 159, 167, 240 | 164 | 73/233 |
| 10 | 512 | 512 | 9221302 | 511, 519, 592 | 516 | 73/585 |
| 28 | 1 | 0 | 17322631 | 1, 19, 92 | 5 | 73/74 |
| 28 | 8 | 0 | 1724555249 | 7, 25, 98 | 12 | 73/81 |
| 28 | 160 | 160 | 7496696 | 159, 177, 250 | 164 | 73/233 |
| 28 | 512 | 512 | 8295571 | 511, 530, 603 | 516 | 73/585 |

The following comparisons give \(\lfloor10^6\rho\rfloor\) without shifting.
The rational decoder gives \(U=Y\), and both centered comparisons use \(q=1\).
The last comparison first rounds the exterior root to eight fractional bits and then uses its exact powers, giving denominator exponent 273.

| Degree | Rational decoder, true root | Centered decoder, true root | Rounded root | Centered decoder, rounded root |
| --- | --- | --- | --- | --- |
| 10 | 936734 | 11916165 | 301/256 | 12350692 |
| 28 | 1770739 | 17322596 | 375/256 | 4606091320 |

At degree ten and \(q=1\), adding \(R\) to the odd increments leaves the decoder unchanged for \(R=2,4,8,16,128\).
The verifier checks the resulting affine shift and its squared normalized coefficient 90.
The [padding argument](../../../claims/Yin_C_G0928_v7.md#padding) gives the arithmetic realization and the formula for every even \(R\).
The computation checks only these finite objects.
It supplies no bound for other packets, no proof of spectral stability and no independent review.
