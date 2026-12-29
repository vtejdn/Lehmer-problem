---
author: Yin
---

# Integral coefficients for four real punctures from a quadratic

<a id="statement"></a>
## Question and scope

I ran this test for Sheng Yin on 29 December 2026 UTC for [S52](../../../strategies/Yin_S_G0052.md#families) in [G0002](../../../tasks/Yin_T_G0002_v1.md#contract).
Take the absolute values \(\alpha>\beta>0\) of the real roots of \(x^2-hx+c\) with integers \(h>0,\ c\ne0\) and \(2<\alpha<8\).
For a meromorphic function on the unit disk omitting \(\pm1/\alpha,\pm1/\beta\), with integral odd series \(F(z)=z+O(z^3)\), which coefficients through degree twenty can pass the [Schur tests](../../../claims/Yin_C_G0965_v12.md#schur)?
For each prefix left over, bound the [radius for later coefficients](../../../claims/Yin_C_G0965_v12.md#unique).

## Files

[main.py](main.py) contains the parameter loops, interval arithmetic, inverse branches, Schur recursion and checks on the radii.
It requires no input files or previous outputs.

<a id="run"></a>
## Reproduction

I used Python 3.14.3 and the standard library from the repository root.

~~~text
python -B mathematics/computations/programs/Yin_J_G0221/main.py
~~~

All computations use integers.
The endpoints are multiples of \(2^{-320}\), with outward rounding for products and reciprocals.
The [series and tail bounds](../../../claims/Yin_C_G0965_v12.md#intervals) apply with 1200 terms for the two solutions at zero.
The program raises an error on an undecided division or a possible equality in a Schur step that would require division.
When extracting the next integer it keeps every integer in the enclosing interval, restricted to zero for an even index.
It uses the further branch for \((2,-1)\) only when checking later radii.

<a id="results"></a>
## Results and limits

These are the results of the stated command.

~~~text
Pairs: 291
Extra lift: [(1, -6), (1, -5), (1, -4), (1, -3), (2, -2), (2, -1), (3, 1), (5, 6)]
Eliminated by last tested order: [(1, 238), (2, 25), (3, 8), (4, 5), (5, 5), (6, 2), (10, 3), (14, 1), (18, 1)]
Remaining odd coefficients through degree 20
(2, -3) [[1, -2, 3, -4, 7, -12, 17, -24, 36, -52]] radii in thousandths: [369]
(2, -1) [[1, -1, 0, 1, -1, 1, 0, -2, 2, -1]] radii in thousandths: [370]
(4, 3) [[1, -2, 3, -4, 7, -12, 17, -24, 36, -52]] radii in thousandths: [369]
~~~

The extra list contains the pairs for which the first derivative test did not certify the strict upper bound \(8/5\) for the covering radius.
The counts give the last tested degree when no prefix remains.
For each remaining prefix the final column bounds the radius in units of \(1/1000\), rounded up.
The output gives necessary conditions only.
It does not prove that the retained prefixes occur or decide whether a sequence of small measures exists.
