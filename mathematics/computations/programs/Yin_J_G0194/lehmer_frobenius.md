---
author: Yin
---

# Exact cyclotomic divisors of all prime differences at the Lehmer record

<a id="certificate"></a>
## Reproducing the all-prime classification

The [verifier](lehmer_frobenius.py) checks the finite evidence in the [all-prime theorem](../../../claims/Yin_C_G0904_v248.md#statement).
Its inputs are the ten coefficients of the positive Lehmer minimum, its trace polynomial and four rational angle approximants, all included in the program.
The Baker–Wüstholz estimate and the logical implication from a cyclotomic divisor to angle proximity are supplied by the [analytic reduction](../../../claims/Yin_C_G0904_v248.md#bound).
Run from the repository root with standard Python and assertions enabled.

~~~text
python -B mathematics/computations/programs/Yin_J_G0194/lehmer_frobenius.py
~~~

The program first checks the trace lift, the signs at \(1.176,1.177\), and the estimates used to discard \(k\ge10^{17}\) and then \(k\ge2500\).
For the logarithms in the explicit constants it uses positive rational partial sums of the exponential series.
It prints the signed-difference content (as a positive integer), the complete list of cyclotomic orders with repetitions, and the descending coefficients of the remaining primitive cofactor for each exceptional prime.
The author's run on 2026-12-04 checked 367 primes below \(2500\), with exactly 16 nonempty rows.
The first prime with a noncyclotomic primitive factor is \(29\); the last prime with any cyclotomic factor is \(59\).

<a id="angles"></a>
## Rational certificates for the eight angular endpoint signs

For the four neutral angles in the upper half-plane the fractions \(a/b\) were obtained from continued fractions.
Verification needs only the listed integers and the trace signs at \(x=a/b\pm1/b^2\).
It checks each gcd and the disjoint ordered intervals in \((0,1/2)\).
Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\) and the alternating series through the first 45 terms of each arctangent give
\[
  0<\pi-\pi_0<10^{-60},\qquad
  \pi_0=3141592653589793238462643383279502884197169399375105820974944/10^{60}.
\]
Each alternating remainder is between the next negative term and zero.
For \(t_0=2\pi_0 x\) use the cosine Taylor polynomial through degree 76 and the bound \(4^{77}/77!\), since \(0<t_0<4\).
Replacing \(\pi\) by \(\pi_0\) costs at most \(10^{-60}\) in the cosine, because \(2|x|<1\) and cosine is 1-Lipschitz.
Double the resulting interval for the trace, round outwards to the grid \(10^{-55}\mathbb Z\), and use both endpoints of every interval product in Horner's rule.
The final intervals exclude zero with the four sign pairs in the [claim](../../../claims/Yin_C_G0904_v248.md#angles).
The checker uses integer and rational arithmetic throughout.

<a id="orders"></a>
## Counting orders and dividing the differences

The argument \(\varphi(n)\ge\sqrt{n/2}\) allows completion of the candidate set by \(n=128\).
The program builds \(\Phi_n\) by dividing \(X^n-1\) by the already computed polynomials at the proper divisors of \(n\).
The orders of degree at most eight are
\[
             1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30 .
\]
At each prime exponent it constructs the power polynomial from Newton sums, checking integer divisibility at each recursion and exact division by \(p\) for the difference.
After dividing out its content and \(X\), sign normalization makes the first coefficient positive.
Repeated monic integer division computes every multiplicity and the remaining coefficient list.
The code compares the whole map of nonempty rows against its embedded table, so an unexpected divisor at any of the other primes also causes a failure.
It verifies compatibility with the [earlier \(p\le29\) rows](../../../claims/Yin_C_G0904_v246.md#ten).
