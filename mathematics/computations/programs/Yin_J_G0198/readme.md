---
author: Yin
---

# The nearest signed cyclotomic correction for Lehmer's polynomial

<a id="certificate"></a>
## Exact search on the degree-ten polynomial

For the monic polynomial \(P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\), the program checks which signed cyclotomic corrections can give squared centered logarithmic \(L^2\) norm at most \(71/50\).
It encodes the log of a correction as \(\sum b_n\log|1-X^n|\) with finitely supported integer \(b_n\).
The sine and cosine arguments of the four circular root pairs enter through the four real roots in \((-2,2)\) of the trace polynomial \(x^5+x^4-5x^3-5x^2+4x+3\).
Its fifth root exceeds two.
The real interior root of \(P\) is isolated directly.
Root bisection, Chebyshev doubling, outward rounding of the Fourier coefficients, the energy threshold and all branches use integer arithmetic.
The program uses no precomputed roots or floating-point values.

<a id="run"></a>
## Reproduction

From the project root run `python mathematics/computations/programs/Yin_J_G0198/verify.py` with Python 3.
No external packages or output files are needed.
The program checks a lower and upper enclosure for the proposed correction, then exhausts the vectors whose Fourier prefixes could meet the threshold.
It raises an error if a prefix cannot be excluded or further resolved within the certificate's retained frequency range.
Its scope is this polynomial and the indicated quadratic norm over arbitrary signed integral cyclotomic corrections.
The run gave 3279 visited prefixes and largest branching position 54.
The single surviving vector has entries one at index one and minus one at index two, and its squared norm is strictly between 1.409 and 1.412.
