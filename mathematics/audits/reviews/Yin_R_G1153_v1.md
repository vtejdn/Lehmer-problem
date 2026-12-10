---
author: Yin
---

# The common-multiplier infimum and sparse equations for a pencil

An agent outside proof development independently inspected the four sections of \(G0912\), physical version 3, and rechecked the stated reciprocity and positive-integer exponent hypotheses on 2026-12-10T11:07 UTC.
Inputs were the fixed proof, its cited mathematical interfaces and the requested scope.
The reviewer received no proof-development discussion or prior finding and read the clarified reversal and exponent conventions in the fixed text after the initial inspection.

<a id="finding"></a>
## Coefficient certificates, reciprocal sums and implicit sparse relations

The infimum (1) over positive integers \(k\) is exact for nonzero real polynomials with no common circle zero.
Estimate (2) holds for \(F^*=F,\ G^*=G\) of the same degree and positive integer \(b\).
The sparse bounds (3) and (4) and the two conditional interval tests follow with the displayed normalizations.

### Coefficient lengths and simultaneous approximation

For each \(X\) on the circle the linear polynomial in \(Y\) has logarithmic measure \(\log\max(|F(X)|,|G(X)|)\) by Jensen's formula, including when exactly one coefficient vanishes.
The absence of a simultaneous circle zero makes this log maximum finite and continuous everywhere.
The real coefficients make it even.
For \(U\in\mathcal U\), the monic root formula gives \(m(U)=\log|U(0)|\), also when \(U=1\).
The boundary maximum for the multiplied pair has logarithmic integral \(\log|U(0)|+kH\), which is bounded above by the logarithm of the larger coefficient length.

The Fejér means of the continuous even function \(H-u\) are real cosine polynomials of mean zero and converge uniformly to it.
Each is the real part of a real polynomial \(A\) with \(A(0)=0\).
The exponential has constant term one and positive minimum modulus on the whole closed disk.
Truncating its Taylor series and then perturbing the finitely many nonconstant coefficients rationally gives \(V(0)=1\), uniformly as close as desired on that disk.
The positive minimum guarantees both a zero-free approximant and arbitrarily small uniform error in its boundary logarithmic modulus.
With fixed \(L>\deg V\), choose \(N\) arbitrarily large through multiples of a common denominator.
Then \(NV+X^L\) is monic integral with constant \(N\), and division by \(N\) makes the perturbation at most \(1/N\) on the closed disk.
In particular its roots are strictly exterior, and the three approximation errors give the claimed bound with \(3\epsilon\).
Powers \(U_0^k\) stay in \(\mathcal U\).
For any nonzero degree-\(b\) polynomial \(D_0\), the coefficient length of \(D_0^k\) lies between \(\|D_0\|_\infty^k\) and \(\sqrt{kb+1}\,\|D_0\|_\infty^k\), by the boundary triangle inequality and normalized Parseval with Cauchy–Schwarz.
Using these bounds for \(U_0F,U_0G\) and \(|U_0^k(0)|=|U_0(0)|^k\) gives the desired upper limit as \(k\to\infty\) with the approximant fixed.
Letting \(\epsilon\) decrease proves (1), and strict comparison with \(\log t\) is equivalent to the existence of a finite certificate by the defining property of an infimum.

### Equal-degree reciprocal inputs

For a real degree-\(d\) polynomial with \(F^*=F\), \(e^{-idt/2}F(e^{it})\) is real.
The explicit identity \(X^dG(1/X)=G(X)\) gives the same phase for \(G\).
Hence the modulus of the sum of their \(2b\)-th powers is exactly \(|F|^{2b}+|G|^{2b}\), including individual zeros on the circle.
The latter expression is between the \(2b\)-th power of the maximum and twice that power, proving (2).
The common-sign restriction matters if reciprocity is taken up to sign.
For example \(F=X+1,\ G=X-1\) have opposite reciprocity signs and \(m(F^2+G^2)/2=\log2/2\), whereas their maximum modulus exceeds \(\sqrt2\) almost everywhere and hence \(H>\log2/2\).

### Sparse representations and the nonzero specialization

For coprime nonzero complex inputs the centered logs are integrable, each with mean zero, so the integral of their maximum is half their \(L^1\) distance.
Pointwise comparison after putting back the two means gives \(H\le\max(m_0,m_1)+D\).
For \(b<0\), swapping \(F,G\) preserves \(D\).
After removing the scalar and monomial from the numerator and shifting both polynomials to clear negative powers, coprimality gives \(V'=UG^{|b|}, W'=UF^{|b|}\) for the same nonzero polynomial \(U\) and the appropriately ordered inputs.
The shifts and scalars preserve support size.
The individual scalings by \(e^{-|b|m_1}\) and \(e^{-|b|m_0}\) give both polynomials measure \(m(U)\).
The indexed coefficient bounds therefore put both circle suprema below or equal to \(2^{s-1}e^{m(U)}\).
Integrating their log maximum yields \(m(U)+|b|D\), and this cancels the entire common-factor contribution, proving (3).
Any circle zeros of \(U\) give integrable logarithms in this calculation.

For the implicit relation, shifting the \(Y\)-powers produces a polynomial in \(Y\) without losing the rational root \(Z\ne0\).
Grouping terms by distinct \(X\)-exponents gives a nonzero Laurent polynomial \(L=\sum_i X^{n_i}L_i(Y)\) with at most \(l\) such exponents and nonzero \(L_i\).
Thus for \(f=\sum_i t_iL_i(Y)\), specialization in the auxiliary variables recovers a nonzero polynomial in \(Y\) over \(\mathbb C(X)\).
Its surviving \(Y\)-degree must be positive since it annihilates \(Z\).
The separate degrees of \(f\) are at most \(\max(1,D_Y)\), and any unused variables may be included to reach the specified \(l\).
The cited FMZ18 statement allows complex coefficients, integer specialization exponents and a nonmonic equation.
It bounds numerator and denominator term counts in a representation that may have common factors, exactly as required by (3).
This review checks the theorem at its registered interface, where the underlying Proposition 2.5 is accepted at statement depth.

### The interval criteria

Degree preservation makes both full powers actual irreducible minima.
They are distinct because \(m_1=p\,m_0>m_0>0\), so they are coprime and have no common circle zero.
The integral power-difference estimate gives \(H\ge(v_p(a)+1)\log p-\log2\).
Together with \(H\le m_1+D\) and \(m_1<pv\) this yields (4) and the explicit support lower bound for both signs of \(b\).
Uniform bounds on \(l,D_Y\) give a uniform FMZ term bound (taking a maximum over the finitely many parameter pairs if necessary), and \(|b|\ge1\) then bounds \(D\).
The coefficient certificate gives \(H\le\log t\) directly, even when its inequality is non-strict.
The implicit certificate gives \(H\le pv+(s-1)\log2\) with a uniform \(s\).
Either yields a common \(B\) on all eligible minima of the interval.
Choose \(p^J\) as in the target and use the cited descent to obtain a reciprocal seed \(\alpha\) of full power degree with \(0<m(\alpha)<(v-u)/p^J\) from a putative smaller positive input.
Then \(a=p^J(\lfloor u/(p^Jm(\alpha))\rfloor+1)\) puts \(a\,m(\alpha)\) strictly between the endpoints and forces \(H>B\).
This proves the conditional gap without assuming an attained infimum or a single certificate for different minima.
Uniform existence of either kind of certificate remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Coefficient infimum](../../claims/Yin_C_G0912_v3.md#coefficient-test) | Circle zeros, integer monic approximation, exterior roots, normalization, limits and strict finite certificates. |
| [Finding](#finding) | [Reciprocal inputs](../../claims/Yin_C_G0912_v3.md#reciprocal) | Same degree and common reciprocal phase, power sums and constants, and the limit of the sign convention. |
| [Finding](#finding) | [Sparse quotient](../../claims/Yin_C_G0912_v3.md#sparse-ratio) | Centered logarithms, common factor, indexed coefficient estimate and FMZ rational-root specialization. |
| [Finding](#finding) | [Gap test](../../claims/Yin_C_G0912_v3.md#gap-test) | Sparse obstruction, uniform certificates, strict interval placement and conditional implication. |
| [Finding](#finding) | [Indexed coefficient estimate](../../claims/Yin_C_G0912_v2.md#centered-logs) | Coefficient and supremum bounds on the two individually scaled sparse representatives. |
| [Finding](#finding) | [FMZ18 Theorem 2.2](../literature/FMZ18/Yin_U001.md#fmz18-u001) | Actual nonzero specialization, degree in each variable, arbitrary integer exponents and unreduced sparse representations. |
| [Finding](#finding) | [Integral power difference](../../claims/Yin_C_G0911_v7.md#difference) | Lower bound on \(H\) for successive powers at a prescribed prime. |
| [Finding](#finding) | [Interval descent](../../claims/Yin_C_G0911_v1.md#window) | Full-degree reciprocal seed and choice of the divisible exponent inside the prescribed interval. |
