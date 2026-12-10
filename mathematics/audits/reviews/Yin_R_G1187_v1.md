---
author: Yin
---

# Review of the reciprocal-modulus range and its two endpoints

At 2026-12-10T13:32 UTC an agent outside proof development independently examined the final two sections of the registered \(G0922\), physical version 1.
The reviewer received the fixed text and requested scope without proof-development dialogue, an author explanation or prior findings about these sections.

<a id="finding"></a>
## The Chebyshev box, the strict minimum bound and both examples

The range inequality \(W\ge4e^{-2m(P)}\) and its strict consequence for the minimum circle modulus hold with the given hypotheses.
The quadratic example proves optimality of the range constant over all measures, while the rational example establishes the endpoint for the auxiliary-polynomial test.

### The range calculation

If the reciprocal integer polynomial \(P\) has odd degree, evaluation at \(-1\) gives \(P(-1)=0\).
Whenever a circle zero is present, the strict minimum bound holds since \(e^{2m(P)}/4>0\).
Otherwise the degree is \(2m\) and \(z^{-m}P(z)\) is a continuous nonzero real function of the circle argument by reciprocity and the reality of the coefficients.
Its sign is constant.
After choosing that sign, \(T=|P|\) on the circle, with logarithmic measure \(m(P)\).
The two Laurent endpoint coefficients are nonzero, making \(T\) nonconstant.
Thus its reciprocal has as image an interval \([l,u]\) with \(0<l<u<\infty\).

Let \(c=(u-l)/4\) and \(n\ge1\).
The leading coefficient of \(2c^k\mathcal T_k((2x-l-u)/(u-l))\) is \(2c^k\,2^{k-1}(2/(u-l))^k=1\) even at \(k=1\).
The affine argument ranges over \([-1,1]\), giving supremum norm at most \(2c^k\).
Together with \(B_0=1\) these polynomials form a real triangular monic basis, so the lattice corresponding to integer coefficients in the monomial basis has covolume one in these coordinates.
For \(C=2c^{n/2}\), multiplying the \(n+1\) half-lengths gives \(C^{n+1}/(2^n c^{n(n+1)/2})=2\).
The centrally symmetric convex box has volume \(2^{n+2}>2^{n+1}\), the strict Minkowski threshold in dimension \(n+1\).
The resulting nonzero integer polynomial \(A_n\) has degree at most \(n\) and interval supremum norm at most \((n+1)C\) by summing the \(n+1\) basis contributions.

Clearing the denominator in \(A_n(1/T)\) with \(T^n\) gives an integral Laurent polynomial.
It is nonzero since \(1/T\) ranges through an interval of positive length.
After a monomial shift its circle logarithmic integral is nonnegative by Jensen's formula for a nonzero integer polynomial, including any on-circle zeros.
Thus \(0\le n m(P)+\log(2(n+1))+(n/2)\log((u-l)/4)\).
Taking the limit after division by \(n\) gives \(u-l\ge4e^{-2m(P)}\).
Positivity of \(l\) gives \(u>4e^{-2m(P)}\), hence \(\min |P|=1/u<e^{2m(P)}/4\).
The stated lower bound on \(m(P)\) under \(\min|P|\ge\delta>1/4\) follows with the same strictness.

### The quadratic polynomials and the rational endpoint

For the monic quadratic \(X^2+aX+1\) with integer \(a\ge3\), neither possible rational unit root occurs.
Its roots are a negative exterior number of modulus \(\lambda=(a+\sqrt{a^2-4})/2\) and its inverse.
On the circle its modulus has minimum \(a-2\) and maximum \(a+2\).
Consequently \(W_a=4/(a^2-4)\) and \(m(P_a)=\log\lambda\).
The identity \(a=\lambda+\lambda^{-1}\) yields \(W_a/(4e^{-2m(P_a)})=(1-\lambda^{-2})^{-2}\), tending to one as \(a\) tends to infinity.
This sharpness sequence has increasing measure.

For the second example, \(2+z+z^{-1}=z^{-1}(1+z)^2\) ranges over \([0,4]\) and has zero logarithmic measure.
For each nonzero integer polynomial \(A\), composing with this Laurent polynomial gives a nonzero integral Laurent polynomial of nonnegative logarithmic measure.
Its supremum norm is \(\|A\|_{[0,4]}\), and is therefore at least one.
The reciprocal rational function has an integrable logarithmic pole at \(-1\), measure zero, and minimum \(1/4\) at \(z=1\).
The closure of its inverse-value range is \([0,4]\); adding \(n m(T)=0\) to the composed log integral preserves its nonnegativity for every \(n\).
This describes the limit of the interval test and leaves sharpness near zero positive measure for the integer-polynomial minimum open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full reciprocal range](../../claims/Yin_C_G0922_v1.md#range) | Reciprocal degree and sign, nonconstant interval, monic Chebyshev lattice, Minkowski volume, Jensen composition and both inequalities (6). |
| [Finding](#finding) | [Two endpoints](../../claims/Yin_C_G0922_v1.md#endpoints) | Exact quadratic measure and range, sharpness over all measures, integer uniform-norm obstruction on \([0,4]\), rational pole and the open small-measure endpoint. |
