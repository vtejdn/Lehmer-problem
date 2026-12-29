---
author: Yin
---

# Periods in the test at one for a factor selected by trace zero

<a id="statement"></a>
## Question and scope

I ran this calculation for Sheng Yin on 29 December 2026 UTC for [S50](../../../strategies/Yin_S_G0050.md#trace) in [G0002](../../../tasks/Yin_T_G0002_v1.md#contract).
For \(B_b(t)=\prod_{j=1}^b(1-2t^j)\) and \(R_b(t)=(B_b(t)+t B_b(1/t))/(1+t)\), compute the constant Laurent coefficient of the 2-adic logarithm of \(R_b\) modulo 512 for \(0\le b<40\).
Given the [recurrence of order 40](../../../claims/Yin_C_G0964_v2.md#period), determine the first return of the entire initial vector and the zero residues for each modulus \(2^h\) with \(4\le h\le9\), testing periods through 1920.
The [reduction at one](../../../claims/Yin_C_G0964_v2.md#moments) states the range in which those zeros give the test for the selected factor.

## Files

| File | Role |
| --- | --- |
| [main.py](main.py) | Computes powers of \((1-R_b)/2\) by convolution and applies the recurrence. |
| [verify.py](verify.py) | Computes by weight using exact integers and fractions, compares with the first program's initial values and checks the cycles by generating functions. |

<a id="run"></a>
## Reproduction

From the repository root I used Python 3.14.3 and the standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_G0220/main.py
python -B mathematics/computations/programs/Yin_J_G0220/verify.py
~~~

Both programs print their results and require no files from a previous run.
The programs and the finite comparison data in the second program suffice for reproduction with empty outputs.
All operations are exact and deterministic.

The first program forms \(B_b\) modulo 1024.
For \(C=(1-R_b)/2\), the nonnegative coefficients follow from \(C_{j-1}=-[t^j]B_b/2-C_j\) for \(j\ge1\), starting with zero at the degree of \(B_b\).
Symmetry supplies the rest.
It computes through \(C^4\), then takes the inner product of two centered coefficient lists to get the constant of \(C^n\) for \(1\le n\le8\).
For \(-2^n/n\) it cancels powers of two before modular inversion.
It multiplies out the annihilating polynomial and generates 1920 more terms.

The second program keeps the variable \(x\) in place of 2 and counts subsets of each size through eight by their sum.
Expanding each quotient \((t^s+t^{1-s})/(1+t)\) directly gives the coefficients of \(R\) in \(x\).
Solving \(R L=x\partial R/\partial x\) successively for the coefficients of \(L\) gives the constant of the logarithm after weighting by \(2^n/n\).
The program computes the numerator of the ordinary generating function in the index \(b\) from the first 40 values by successive finite differences and additions.
It divides by the factors of the denominator one at a time, verifies the full return after 1920 shifts and tests smaller rotations on that cycle.

<a id="results"></a>
## Results and limits

Both calculations agreed for the 40 initial values modulo 512 and on every period and full list of zeros at the six precisions.
The [finite conclusions](../../../claims/Yin_C_G0964_v2.md#finite) use these results.

| \(h\) | Least period | Zeros per period |
| --- | ---: | ---: |
| 4 | 1 | 1 |
| 5 | 8 | 4 |
| 6 | 48 | 12 |
| 7 | 96 | 12 |
| 8 | 960 | 60 |
| 9 | 1920 | 60 |

The [second program](verify.py) also retains the list of 60 indices modulo 1920 under the name `LAST_ZEROS`.
Neither program constructs the high degree local factor or tests descent itself.
A zero means only that the indicated precision at one permits that residue.
