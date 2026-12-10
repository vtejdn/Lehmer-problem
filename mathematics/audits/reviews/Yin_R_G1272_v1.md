---
author: Yin
---

# Review of propagation between flat and nonflat cyclotomic orders

On 2026-12-10T19:24 UTC I independently reviewed the four sections of the prepared G0147 physical version 20 text and its cited interfaces.
I developed the earlier missing-central-value estimate and other cyclotomic sampling bounds, but did not take part in developing this propagation argument or receive its proof discussion.
I checked the norm argument, the weight and support estimates, and the fixed-degree example directly from the completed candidate.

<a id="finding"></a>
## Flat higher orders force the stated norm and inverse bounds

At a primitive point of order \(m\), the polynomial \(D=PP^*-X^d\) takes the value \(\zeta_m^d(\beta\bar\beta-1)\).
A nonflat orbit makes this value nonzero, even when \(P\) vanishes on the orbit.
Simultaneously dividing \(D\) by the distinct monic cyclotomic factors corresponding to flat orders leaves an integral quotient whose evaluation at \(\zeta_m\) has nonzero integer norm.
The absolute resultant for each index \(mp^j\) is exactly \(p^{\varphi(m)}\), with the same exponent if \(p\mid m\) and with the linear evaluation at one if \(m=1\).
Distinct pairs \((p,j)\) give distinct indices, so dividing the norm logarithm by the full cyclotomic degree gives \(T_m\) with no multiplicity loss.
For a zero orbit the original norm is one and hence \(T_m=0\).

At a nonzero nonflat orbit all absolute logarithms are strictly positive, by cyclotomic conjugacy.
The identity \(\log||P|^2-1|=\log|P|+\log(2\sinh|\log|P||)\) and concavity of the last function with respect to its positive argument give the stated inverse hyperbolic sine lower bound.
When \(R_m=1\), the signed mean vanishes and both one-sided means equal half the absolute mean.
The norm inequality gives a conjugate with \(||P|^2-1|\ge e^{T_m}\).
Since \(|P|^2>0\) and \(e^{T_m}\ge1\), the lower alternative \(|P|^2\le1-e^{T_m}\) is impossible, including at \(T_m=0\).
For \(u=\beta\bar\beta\) we also have \(|N(u)|=R_m^2=1\), so \(|N(u^{-1}-1)|=|N(u-1)|\).
Applying the same argument to \(u^{-1}\) gives the same \(\sqrt{1+e^{T_m}}\) threshold for the reciprocal modulus.
The two conclusions are maxima over the orbit and allow different embeddings.

Among first-level nonflat multiples \(mp\), the totient ratio is \(p\) when \(p\mid m\) and \(p-1\) otherwise.
Consequently the budget in units of \(\varphi(m)\) bounds \(\sum(p-1)\) by \(Y\).
The elementary estimate \(\log p\le(p-1)\log2\) gives the linear loss.
Splitting at \(z=\max(2,\sqrt{Y\log(2+Y)})\) costs \(O(z)\) below the split and \(O(Y\log(2z)/z)\) above it, yielding both alternatives in (4).
For \(y=\max(2,\log m)\) the comparison of the Euler factors at exponents \(1\) and \(1+1/\log y\) has bounded logarithmic cost by partial summation.
The comparison product is at most \(1+\log y\).
There are at most \(\log(2m)/\log y\) distinct prime factors of \(m\) larger than \(y\), each with logarithmic cost \(O(1/y)\), giving the asserted \(m/\varphi(m)\) bound at all \(m\).
The hypothesis on \(W\) then gives \(Y/x=o(1)\) uniformly and \(x\to\infty\) because \(Y\ge1\).
The prime number theorem applies uniformly on this final range.
The growth of the one-sided means follows from \(\operatorname{arsinh}(e^t/2)\ge t\), and the two maxima follow from the square-root bounds.

Pointwise \(||P|^2-1|\le\max(1,L^2-1)\) with \(L\ge1\), the latter because some nonzero integer Fourier coefficient is bounded by the circle supremum.
Integrating the stated Turán–Nazarov sublevel function after division by \(L\) costs \((s-1)(1+\log A)\).
Together with the monomial case this proves (6).
If \(p>\max(1,L_0^2-1)\), one flat \(mp^j\) would violate the norm bound at cutoff \(mp^j\).
The same conclusion can be applied at each intermediate nonflat index, giving all \(mk\) with \((k,B_0)=1\).
There is no condition \((k,m)=1\), since \(\varphi(mk)/(\varphi(m)\varphi(k))=\prod_{p\mid(m,k)}(1-1/p)^{-1}\ge1\).
For real \(x\ge1\), writing \(k=eh\) in the Möbius expansion imposes coprimality to \(B_0\) on both factors.
The restricted sum of \(h\) has main term \(\varphi(B_0)(x/e)^2/(2B_0)\), and the sum of its errors is \(O_{B_0}(x\log(2x))\).
Extending the absolutely convergent series in \(e^{-2}\) costs \(O(x)\) after restoring \(x^2\).
The resulting positive Euler product, with the factor \(1/2\), proves the stated quadratic lower bound, including \(B_0=1\) and bounded \(x\).
Its consequence for \(W\) uses \(m\le N\) and \(m/\varphi(m)\ll\log\log(3m)\).

In the example, the two fifth-order trace roots form a complete quadratic orbit.
Deleting precisely those roots preserves the integrality of \(B\), and distinctness of the other trace nodes gives \(B(t)\ne0\).
Multiplication by \(B(t)\) on \(\mathbb Z[t]\) has nonzero determinant, so the quotient is finite.
The image of \(t\) is invertible because \(t(t+1)=1\), and an arithmetic progression of positive exponents therefore gives \(t^j\equiv1\bmod B(t)\).
Writing the quotient in the basis \(1,t\) gives an integral polynomial of degree at most one.
The extra monic quadratic times \(B\) fixes the leading coefficient and degree of \(H_j\) while preserving every prescribed evaluation.
The reciprocal lift is monic with constant coefficient one.
At order five both real trace embeddings occur twice in the primitive orbit and have opposite logarithms, so the absolute norm is one and both extreme moduli grow as \(t^{-j}\) for the original and inverse maxima.
All other conductors in the prefix are flat with unit resultant, giving \(W=4\) and the claimed prime-power sum for \(T_5\).
As an exact check at \(N=5\), \(B(y)=y(y+1)(y^2-4)\) and \(j=4\) allows \(L_4(y)=2y-1\).
I independently computed the five integer resultants of the resulting degree-twelve lift and obtained \(1,1,1,1,1\), with trace evaluation \(2-3t=t^4\) at order five.
Fixed degree gives \(\log L\le d\log2+m(P_j)\), so the growing sampled maxima require unbounded measure in this family.
The example concerns monic reciprocal integer polynomials and makes no irreducibility assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Norm from flat multiples](../../claims/Yin_C_G0147_v20.md#norm) | Product divisibility, zero orbits, concavity and the two separate square-root estimates. |
| [Finding](#finding) | [Weighted exception estimate](../../claims/Yin_C_G0147_v20.md#weight) | Prime-level totient budget, divisor denominator and uniform statement including the empty set of tests. |
| [Finding](#finding) | [Support and propagation](../../claims/Yin_C_G0147_v20.md#size) | Supremum bound, arbitrary iterated primes, quadratic totient sum with its leading coefficient. |
| [Finding](#finding) | [Single fifth-order example](../../claims/Yin_C_G0147_v20.md#example) | Integral interpolation, fixed reciprocal degree, complete prefix and unbounded extremal values and measure. |
| [Finding](#finding) | [Prescribed central values](../../claims/Yin_C_G0147_v19.md#deletion) | Distinction between discarded orders for fixed central values and modulus-one flatness. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Prime-power index ratios, both argument orders up to absolute value and the linear case. |
| [Finding](#finding) | [Orbit concavity](../../claims/Yin_C_G0147_v17.md#orbit) | Full cyclotomic multiplicities, \(\log(2\sinh x)\) and one-sided mean normalization. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one prime sum and its Chebyshev upper bound by partial summation. |
| [Finding](#finding) | [Measurable sublevel inequality](../literature/BS13/Yin_U001.md#bs13-u001) | Purely imaginary frequencies, interval length one and absolute constant before the exponent. |
| [Finding](#finding) | [Support-to-supremum comparison](../../claims/Yin_C_G0147_v15.md#small-primes) | Integration of the normalized sublevel bound and the monomial case. |
| [Finding](#finding) | [Farey trace nodes](../../claims/Yin_C_G0147_v13.md#prefix) | Distinct trace nodes and rational integral monic product after omitting the fifth-order orbit. |
