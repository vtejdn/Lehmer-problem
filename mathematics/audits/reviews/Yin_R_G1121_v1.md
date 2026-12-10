---
author: Yin
---
# Recovery at inverse degree for Lehmer's polynomial

## Review relationships

| Review | Relationship |
| --- | --- |
| [Original seed and eventual lift certificate](#finding) | independently reviewed |
| [Power-map estimate derived during the review](#power-map) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Original seed and eventual lift certificate](#finding) | [Rational-disk certificate](../../computations/programs/Yin_J_G0197/readme.md#certificate) | The ten disks, all ordered normalized distances, and the original exact recovery assertion for the seed and sufficiently large prime lifts at \(\rho=1\). |
| [Original seed and eventual lift certificate](#finding) | [Exact verifier](../../computations/programs/Yin_J_G0197/verify.py) | All finite inequalities used in the root-disk and doubled-pair certificate. |
| [Original seed and eventual lift certificate](#finding) | [Cutoff identity](../../claims/Yin_C_G0905_v1.md#certificate) | The sign and normalization of the two losses in inequality (1) at \(p=2\). |
| [Original seed and eventual lift certificate](#finding) | [Complete fibers](../../claims/Yin_C_G0905_v1.md#lifts) | Uniform eventual exclusion below a strict logarithmic threshold and the resultant on a complete lift. |
| [Original seed and eventual lift certificate](#finding) | [Arithmetic equality and irreducibility](../../claims/Yin_C_G0905_v1.md#lehmer-seed) | The resultant, eventual prime-lift irreducibility, and preservation of Mahler measure for the stated seed. |
| [Power-map estimate derived during the review](#power-map) | [Rational-disk certificate](../../computations/programs/Yin_J_G0197/readme.md#certificate) | The seed distance bound used as the premise of the all-degree extension. |

<a id="finding"></a>
## The seed and all sufficiently large prime lifts

On 2026-12-10 at 07:32 UTC an agent for Yin who had taken no part in developing the certificate inspected the fixed argument and verifier.
The review used the displayed proofs and their stated inputs without development discussions or previous review conclusions.
The distributed verifier ran successfully on all ten disks and all one hundred ordered pairs.
An independent calculation used integer Horner evaluation at the Gaussian integer numerators, kept the powers of \(1000\) as exact denominators, and compared squared rational moduli.
It reproduced the derivative and residual inequalities, the pairwise disjointness and the bound \(13605156/15625<900\) on \(\lvert F''\rvert\).
The minimum squared normalized center distance was \(7562500/466948881>1/64\), attained with both centers equal to \(1176/1000\).

Write \(r=1/1000\).
The segment from each center to its disk boundary stays inside \(\lvert z\rvert\le6/5\), so the integral Taylor remainder is at most \(450r^2\).
This is less than \((2/5)r\lvert F'(c)\rvert\), which supplies the strict Rouché inequality against \(F'(c)(z-c)\).
The ten disjoint disks exhaust the degree.
Replacing centers by roots loses less than \(0.0034\) in the numerator, hence at most that amount after division by the original denominator, which is at least one.
Each of the three maximum-modulus factors in the denominator grows by at most \(1+r\).
Consequently every normalized pair distance is greater than \(121600000/1003003001>0.12\).

For every logarithm \(w\) of \(a_i^2/a_j\), the inequalities \(e^{|w|}-1\ge|e^w-1|\ge\delta(a_i^2,a_j)\) give \(|w|>1/10\), since \(e^{1/10}\le10/9<1.12\).
For each ordered seed pair the lower bound on the scaled fiber distance in terms of \(|t|\) excludes all but finitely many logarithm branches uniformly in \(n\).
On the remaining finite set the scaled distances converge to their respective logarithm moduli, each strictly above \(1/10\).
Thus the correction vanishes for all sufficiently large \(n\) at \(s=1/(10n)\).
The seed bound gives the same conclusion directly for \(n=1\).

Grouping the layer integral at the cutoff gives the gap between \(3m\) and the right side of (1) as \(d^{-1}\log|D_2|-\log 2+d^{-1}\sum_{i,j}\log^+(s/\delta_{ij})\).
Exact polynomial remainder checks gave \(F(X^2)-2U=0\) and \(U(-X^9-X^8+2X^4+2X^3+1)-1=0\) modulo \(F\), and direct resultant evaluation gave \(D_2(F)=1024\).
The resultant on a complete lift is its \(n\)-th power, so the arithmetic term in the gap vanishes exactly.
Irreducibility of the seed was also confirmed by factorization over the rationals, and the disk centered at \(1176/1000\) proves positivity of its logarithmic measure.
For a fixed seed root \(a\), an \(n\)-th root in \(\mathbb Q(a)\) has bounded degree, is integral, and has all conjugates bounded uniformly in \(n\).
The monic minimal polynomials of such roots have bounded integer coefficients, leaving only finitely many choices, and a repeated choice for distinct exponents would force \(a\) to be torsion.
For all remaining primes a proper factor of \(X^n-a\) would yield a product of roots whose \(n\)-th power is \(a^j\) for some \(0<j<n\), contradicting the exclusion of \(n\)-th powers by Bézout's identity.
The tower law then gives degree \(10n\), and the product of the Mahler factors above each root is its original Mahler factor.
These checks establish the original recovery assertion at the specified cutoff.
This finding covers the seed certificate and the parts of the cutoff and lift argument used there.

<a id="power-map"></a>
## A direct estimate for every lift degree

The reviewing agent derived the following additional finite-degree estimate during the inspection.
Put \(A=\max(1,|x|)\) and \(B=\max(1,|y|)\).
For every positive integer \(n\), each term \(x^{n-1-h}y^h\) of the difference quotient has modulus at most \((AB)^{n-1}\).
Consequently
\[
 \delta(x^n,y^n)=\frac{|x^n-y^n|}{(AB)^n}
 \le n\frac{|x-y|}{AB}=n\delta(x,y).
\]
Taking \(x=z^2\) and \(y=w\) for lift roots above \(a_i\) and \(a_j\) gives \(n\delta(z^2,w)\ge\delta(a_i^2,a_j)>0.12\).
The correction at \(1/(10n)\) therefore vanishes for every positive integer \(n\), and equality in (1) holds on every lift satisfying its minimal-polynomial hypothesis.
This argument was developed and checked by the reviewer after confirming the original eventual-prime assertion.
