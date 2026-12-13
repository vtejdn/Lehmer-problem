---
author: Yin
---

# Frobenius separation and nontorsion for two curves from Lehmer's polynomial

<a id="scope"></a>
## Question and scope

For the [degree-ten Salem example](../../../claims/Yin_C_G0858_v20.md#statement), can reduction at 131 exclude a common Frobenius eigenvalue after passage to any finite extension, and can two smaller reductions and a calculation at infinity exclude torsion of both marked classes?
A research delegate for Yin developed this certificate on 2026-12-12 UTC for the [integral radical investigation](../../../strategies/Yin_S_G0009.md#task-associations) at the coordinating agent's request.
The delegate first tested the arithmetic interactively and then implemented and ran the retained program.
All calculations are exact.
The finite evidence covers this one polynomial, two specified powers of its pair of branch orbits, the three primes below and a congruence giving the [exponent progression](../../../claims/Yin_C_G0858_v20.md#progression).
The argument on geometric homomorphisms and the implication for canonical heights belong to the Claim.

## Files

| File | Role |
| --- | --- |
| [certificate.py](certificate.py) | Generate both curves and both quotients, check good reduction, compute the spectra, point counts, orders and minors and verify the period. |

The only polynomial input is \(P=x^{10}+x^9-x^7-x^6-x^5-x^4-x^3+x+1\), also given in [C227 v1](../../../claims/Yin_C_G0227_v1.md#exact-coarse-bounds-for-the-lehmer-root).
The program contains the input, the finite field moduli, the exponent bounds and the proposed period.
All polynomial arrays use increasing powers, including those for monic characteristic polynomials.

<a id="reproduction"></a>
## Reproducing the certificate

The following command was run from the project root using Python 3.13.15 and the standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_G0204/certificate.py
~~~

There are no file inputs, prerequisite runs, random choices or tolerances.
The program recomputes the numbers from integers, writes no files and prints the results to standard output only after all checks succeed.
Its checks raise exceptions on failure and remain active under Python optimization.
The generation method and displayed witnesses suffice for replay from empty output storage.

<a id="spectra"></a>
## Two Frobenius calculations

The coefficient of \(x^{2j}\) in \(P_m(x)P_m(-x)\) is the coefficient of \(x^j\) in \(P_{2m}\).
The program checks the odd powers vanish and constructs \(F_i=P_{2i}P_{4i}\) for \(i=1,2\).
It recovers \(T_i\) by subtracting \(x^{10}(x+x^{-1})^k\) times the current leading coefficient for \(k=10,\ldots,0\), checking zero remainder.
It tests each model at its specified primes by both the polynomial gcd with the derivative and a Sylvester determinant.
The latter uses descending coefficient rows for the first polynomial and then the second.
At five the leading derivative coefficient of a degree-ten polynomial vanishes modulo five.
The determinant uses the original degrees and reduces the integer resultant, which is valid because the first polynomial is monic.
Equivalently, expanding past each vanished leading derivative coefficient removes one row of the first polynomial with leading entry one.

For the [Frobenius argument](../../../claims/Yin_C_G0858_v20.md#frobenius), the program takes \(p=131,\ g=9\) and forms the matrix with entry \([x^{pi-j}]F^{65}\) for \(1\le i,j\le9\).
It uses Newton identities on the traces of powers of this matrix and compares the resulting characteristic polynomial \(f\) with interpolation of the determinant at \(0,\ldots,9\).
The degrees in Newton's divisions are invertible modulo \(p\), and the interpolation nodes are distinct there.
With \(N=\operatorname{lcm}(1,\ldots,648)\), matrix powering by repeated squaring and the same trace identities give the characteristic polynomial of the \(N\)-th power.
A second computation raises \(t\) to \(N\) in \(\mathbb F_p[t]/(f)\) and interpolates the characteristic polynomial of multiplication by the result, using the transpose in the power basis.
Multiplication by \(t\) has companion matrix with characteristic polynomial \(f\).
Triangularization over an algebraic closure therefore gives the same multiset of powered eigenvalues with multiplicities, even for repeated roots.
The program checks equality and then computes both the gcd and resultant of the two powered polynomials.

<a id="counts"></a>
## Point counts and the test at infinity

For the [two quotient curves](../../../claims/Yin_C_G0858_v20.md#quotients), the field moduli at degrees \(1,2,3,4\) are
\[
\begin{array}{c|llll}
 5 & X & X^2+2 & X^3+X+1 & X^4+2\\
 7 & X & X^2+1 & X^3+2 & X^4+X+1 .
\end{array}
\]
The program tests all monic potential divisors of positive degree through half the modulus degree.
For each element \(u\) it evaluates \(T_i(u)\) in the power basis and compares enumeration of all squares with the character given by raising to \((q-1)/2\) in a field of \(q\) elements, treating zero separately.
Indeed the \((q-1)/2\) nonzero squares exhaust the roots of \(X^{(q-1)/2}-1\), and all nonzero elements have \((q-1)\)-st power one.
Two rational points at infinity are included.
The code computes the first four characteristic coefficients by exact Newton division, checks those divisions and uses the reciprocal formula in [C858 v20](../../../claims/Yin_C_G0858_v20.md#orders).
It checks the two cross-prime exclusions and divisibility of sixteen by each pair of orders' gcd.

For \(g_i(z)=\sqrt{z^{10}T_i(1/z)}\) with constant term one, recursion divides by two modulo seven.
Squaring the result checks every coefficient through degree 28.
Gaussian elimination computes the determinant with row indices \(17,\ldots,28\) and column indices \(0,\ldots,11\) from [the infinity calculation](../../../claims/Yin_C_G0858_v20.md#infinity).
Finally the program uses binary powering of \(x\) modulo the original \(P\) at each of the three primes.

<a id="results"></a>
## Results and limits

The retained program completed successfully on 2026-12-12 UTC with the following output.

~~~text
T1 = [1, -8, 6, 34, -29, -40, 27, 16, -9, -2, 1]
T2 = [-31, 28, 166, -50, -241, -20, 103, 16, -17, -2, 1]
F1 mod 131: resultant 13
char = [28, 44, 29, 31, 56, 16, 126, 109, 8, 1]
powered = [130, 71, 121, 118, 96, 50, 58, 128, 23, 1]
F2 mod 131: resultant 109
char = [7, 66, 28, 0, 113, 35, 35, 65, 8, 1]
powered = [130, 95, 127, 102, 2, 34, 127, 66, 102, 1]
powered gcd = [1], resultant = 6
p = 5, quotient resultants = [1, 1]
T1: counts (8, 28, 116, 544), order 932
T2: counts (10, 28, 124, 656), order 1472
p = 7, quotient resultants = [3, 6]
T1: counts (12, 56, 372, 2528), order 4692
T2: counts (12, 60, 342, 2496), order 4752
T1: gcd 4, infinity minor mod 7 = 6
T2: gcd 16, infinity minor mod 7 = 2
x^1339816678200 mod (P,5) = [1]
x^1339816678200 mod (P,7) = [1]
x^1339816678200 mod (P,131) = [1]
~~~

These are the delegate's calculations and comparisons, with common input and some shared arithmetic routines.
They carry no independent review.
The period was checked for sufficiency only.
The checks make no claim about other residue classes of exponents, other Salem polynomials, or a uniform lower bound for [positive Mahler measures](../../../tasks/Yin_T_G0002_v1.md#contract).
