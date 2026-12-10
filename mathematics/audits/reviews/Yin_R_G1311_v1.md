---
author: Yin
---

# Review of the common odd divisor across dyadic conductors

On 2026-12-10 at 22:20 UTC I independently checked the fixed three-section G0147 version 58 candidate and the indicated interfaces of version 56.
I had already checked the norm and valuation formulas in version 56 and had received an account of its prime-support restriction.
I did not develop version 58 or receive its development argument before reading its fixed text.

<a id="finding"></a>
## A single odd resultant bounds all common factors, and the surviving norm has the stated exponential rate

Irreducibility of \(F\) forces any common root of \(F,G\) to make \(F\) divide \(G\) over the rationals.
The two polynomials are monic of the same full degree, while squaring the roots doubles the positive logarithmic measure, so their resultant is nonzero even if powered roots collide.
Using \(v(2)=1\), the expansion of \(F(1+X)\) at \(X=\zeta-1\) has a unique least valuation \(r/n\), since \(r\le d<n/4\).
Also \(W_n-F=(1+i)(G-F)/2\) has valuation at least \(1/2\).
Thus \(W_n\) and its conjugate have equal valuation \(r/n\) at the unique prime over two.
In the integral ideal valuation this is \(r\), and residue degree one makes the dyadic factor exactly \(2^r\).
The asymmetric ideal norm in version 56 has no dyadic factor.

After inverting two, \(1+i\) and \(1-i\) are units.
Reciprocity changes the conjugated polynomial evaluations to the same two original evaluations times the common unit \(\zeta^{-d}\).
The sum and difference involving \(iG\) consequently generate the same ideal as \(F(\zeta),G(\zeta)\), because the determinant of their coefficient matrix is \(-2i\).
The odd ideal norm is the cardinality of its quotient in the localized ring of integers.
The power-basis presentation \(X^n+1\) identifies this quotient with the stated quotient of \(\mathbb Z[1/2][X]\).
Multiplication by \(G\) on the free abelian ring \(\mathbb Z[X]/(F)\) has nonzero determinant of absolute value \(R\).
Its cokernel therefore has order \(R\), whose odd part remains after localization.
For two distinct increasing dyadic exponents the larger is an even multiple of the smaller, so its defining polynomial is two modulo the smaller one.
This remains a unit after adjoining \(1/2\) and after quotienting by \((F,G)\).
The Chinese remainder homomorphism from this single finite additive group is surjective onto the product over any finite selection, proving the divisibility of their product including when some quotient ring is zero.

Each exceptional odd divisor is at least three, which gives the logarithmic count even if one tries to select the orders from an infinite set.
Every odd rational prime in a common divisor divides both \(R_{\rm odd}\) and \(S_n\).
The congruences in version 56 place every odd prime of \(S_n\) above \(Y\) once \(q>2D(Y+1)\).
Taking \(Y\) equal to the greatest prime of \(R_{\rm odd}>1\) therefore removes the entire common odd norm and leaves \(I_n=S_n/2^r\).
The same formula already holds at all allowed orders if \(R_{\rm odd}=1\), or at an individual order with the stated coprimality.

On the circle \(F,G\) have real values after the same phase correction.
Hence \(|F^2+G^2|=|F|^2+|G|^2>0\), and all \(2d\) roots of the polynomial \(U\) lie strictly off the circle.
The eigenvalue norm of \(W_n\) gives \(S_n^2=2^{-n}|\operatorname{Res}(X^n+1,U)|\).
Factoring from the \(U\) side gives the compensating leading-coefficient factor \(2^n\) times \(\prod_\alpha|1+\alpha^n|\).
Extraction at exterior roots yields the main term \(n(m(U)-\log2)/2\).
For the remaining factors, \(|\log|1+z||\le-\log(1-|z|)\le|z|/(1-|z|)\) for \(|z|<1\).
There are \(2d\) such terms before dividing by two, giving exactly the stated bound in (2).
The error tends to zero at each fixed input and subtraction of twice the estimate at \(n\) from the estimate at \(2n\) gives \(I_{2n}/I_n^2\to2^r\).

Away from the finitely many zeros or poles of \(G/F\), the normalized squared magnitude is \(|FG|\cosh g\).
The logarithm of this identity is integrable since the individual logarithms are integrable and \(\log\cosh g\le |g|\).
Taking the mean gives \(L_F=(3\mu+\int\log\cosh g)/2\), and convexity with \(\int g=\mu\) gives the asserted positive lower bound.
The support restriction and exponential rate concern the actual odd norms with \(F\) fixed.
For an eligible power input, division of the version 56 digit bound by \(n\) and passage to the limit leave \(L_F\ge v_2(a)\log 2\).
The convergence proof uses the input-dependent \(\rho<1\) and supplies no common rate as \(F\) varies.
I found no gap in the three sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common divisor budget](../../claims/Yin_C_G0147_v58.md#budget) | Nonvanishing, dyadic exponent, localized ideals and the simultaneous Chinese remainder quotient. |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G0147_v58.md#orders) | Number of exceptional orders, largest-prime cutoff, general prime departure and computational criterion. |
| [Finding](#finding) | [Limiting growth](../../claims/Yin_C_G0147_v58.md#limit) | Resultant constant, extraction of exterior moduli, root-by-root error, consecutive ratio, convexity and digit floor. |
| [Finding](#finding) | [Norm and phase](../../claims/Yin_C_G0147_v56.md#gram) | Normalization by \(1+i\) and the squared modulus at every embedding. |
| [Finding](#finding) | [Dyadic norms and asymmetric ideal](../../claims/Yin_C_G0147_v56.md#ideals) | Conjugate phases, ideal norm, cancellation and absence of asymmetric dyadic support. |
| [Finding](#finding) | [Rational prime support](../../claims/Yin_C_G0147_v56.md#support) | The explicit \(2D(Y+1)\) cutoff for the odd part of the whole norm. |
| [Finding](#finding) | [Dyadic digit floor](../../claims/Yin_C_G0147_v56.md#digits) | The normalized valuation \(r/n\) and the lower bound from a power index at the fixed input. |
