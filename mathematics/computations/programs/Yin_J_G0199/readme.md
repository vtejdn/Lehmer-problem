---
author: Yin
---

# Traces of the nonempty reverse Jacobi blocks of the asymmetric two-path family

<a id="certificate"></a>
## Rational enclosures for all trailing degrees

For the two arms of lengths \(m,m+1\), \(m\ge2\), write \(j\) for a trailing Jacobi block degree with \(1\le j\le m\) and \(h=m-j\).
The [trace formula and tail reduction](../../../claims/Yin_C_G0147_v98.md#bounds) reduce all such degrees to \(1\le j\le20,\ 0\le h\le20,\ j+h\ge2\).
The [verifier](verify.py) encloses the powers of a complex algebraic number in rectangles, bounds the decreasing ratios of consecutive Chebyshev values at three, and uses rational interval arithmetic for the trace.
The constant rectangles and all tail thresholds are included in the program.
The proof of the recurrence, the formulas for the traces and the coverage of the unbounded indices are in the linked claim.

<a id="run"></a>
## Reproduction and coverage

From the project root run `python mathematics/computations/programs/Yin_J_G0199/verify.py` using Python 3 with assertions enabled.
The program uses the standard library, requires no generated inputs and prints its three enclosures to standard output.
Across all 419 cases, the outward-rounded endpoints in units of \(10^{-5}\) were \([2325,19016]\) for \(j=1\), \([-3397,-2586]\) for \(j\ge2,h=1\), and \([9016,14131]\) for the remaining cases.
Each interval lies strictly between consecutive integers.
The earlier depths use a separate [dyadic valuation argument](../../../claims/Yin_C_G0147_v98.md#first).
