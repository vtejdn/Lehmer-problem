---
author: Yin
---

# Integer common multipliers and sparse equations for a quotient of power polynomials

<a id="coefficient-test"></a>
## An exact infimum of simultaneous coefficient lengths

Let \(F,G\) be nonzero real polynomials having no common zero on the unit circle, let \(\|A\|_1\) denote the sum of the absolute coefficients of a polynomial, and put
\[
 H=\int_{\mathbb T}\log\max(|F|,|G|)\,d\nu=m(YF(X)-G(X)).
\]
Here \(\nu\) is normalized circle measure and the last equality is Jensen's formula.
Let \(\mathcal U\) consist of the monic integer polynomials all of whose roots are strictly outside the closed unit disk, including \(1\), and let \(k\) range over positive integers.
Then
\[
 H=\inf_{\substack{k\ge1,\ U\in\mathcal U}}
     \frac1k\log\frac{\max\{\|UF^k\|_1,\|UG^k\|_1\}}{|U(0)|}.           \tag{1}
\]
Every upper bound in this formula uses finite coefficient sums.
For integer \(F,G\) and positive rational \(t\), \(H<\log t\) is equivalent to the existence of \(k,U\) with both sums strictly less than \(t^k|U(0)|\).
Neither the degree nor the measure of the common multiplier is bounded in (1).

For the lower bound, \(m(U)=\log|U(0)|\) by the root product, and the integrand for the pair \(UF^k,UG^k\) is \(\log|U|+k\log\max(|F|,|G|)\).
Its integral is bounded by the logarithm of the larger coefficient sum.

For the other direction let \(u(t)=\log\max(|F(e^{it})|,|G(e^{it})|)\).
This is continuous and even.
For any \(\epsilon>0\), approximate \(H-u\) uniformly within \(\epsilon\) by a real cosine polynomial of mean zero, using the Fejér means of this continuous mean-zero function.
That polynomial is the real part on the circle of a real-coefficient polynomial \(A(z)\) with \(A(0)=0\).
The entire function \(\exp A(z)\) has no zero in the closed disk and equals one at zero.
Approximate it uniformly on that disk by a real polynomial and then by a rational polynomial \(V\), taking \(V(0)=1\).
The uniform approximation may be made close enough to ensure no zero on the closed disk and error less than \(\epsilon\) in the boundary logarithmic modulus, since the minimum modulus of \(\exp A\) on the disk is positive.
Choose a positive integer \(N\) divisible by all coefficient denominators of \(V\), and choose \(L>\deg V\).
The monic integer polynomial \(U_0=NV+X^L\) has \(U_0(0)=N\).
As \(N\) tends to infinity through these multiples, \(U_0/N\) tends uniformly to \(V\) on the disk.
Thus for some \(N\), \(U_0\in\mathcal U\) and
\[
          \max(\|U_0 F\|_{\infty,\mathbb T},\|U_0 G\|_{\infty,\mathbb T})
                            \le |U_0(0)|\,e^{H+3\epsilon}.
\]
For a polynomial \(D\) of degree \(b\), Parseval and Cauchy–Schwarz give
\(\|D^k\|_1\le\sqrt{kb+1}\,\|D\|_{\infty,\mathbb T}^k\).
Use \(U=U_0^k\) in (1) and let \(k\to\infty\), then \(\epsilon\downarrow0\).
This proves equality.

<a id="reciprocal"></a>
## Univariate measures for reciprocal inputs

If \(F,G\) are real reciprocal polynomials of the same degree \(d\), so that \(X^dF(1/X)=F(X)\) and \(X^dG(1/X)=G(X)\), on the circle both become real after multiplication by the same phase.
For every positive integer \(b\) this gives
\[
 H\ \le\ \frac{m(F^{2b}+G^{2b})}{2b}
       \ \le\ H+\frac{\log2}{2b}.                                      \tag{2}
\]
Indeed the boundary modulus of the sum is \(|F|^{2b}+|G|^{2b}\).
For reciprocal integer inputs, (1) and (2) compare the same two-variable measure with integer coefficient inequalities and with the measures of explicit univariate polynomials.

<a id="sparse-ratio"></a>
## The cost of a sparse representation of a quotient

Assume now \(F,G\in\mathbb C[X]\) are nonzero and coprime and set \(m_0=m(F)\), \(m_1=m(G)\).
Let
\[
 D=\int_{\mathbb T}\log\max\big(e^{-m_0}|F|,e^{-m_1}|G|\big)\,d\nu .
\]
The two normalized logarithms have mean zero, so \(D\) is half the \(L^1\) distance between them and \(H\le\max(m_0,m_1)+D\).
Suppose \(cX^h(G/F)^b=V/W\) with \(c\ne0\), \(h\in\mathbb Z\), nonzero integer \(b\), and nonzero complex Laurent polynomials having at most \(s\) terms each.
Then
\[
                       |b|D\le(s-1)\log2 .                              \tag{3}
\]
After interchanging \(F,G\) if necessary, \(b>0\).
Remove \(cX^h\) from the numerator and multiply both sides of the numerator-denominator pair by a common monomial to clear Laurent powers.
Coprimality gives the representation \(V'=U G^b,\ W'=U F^b\) with a nonzero polynomial \(U\).
The two term counts are unchanged.
Multiply \(V',W'\) by the respective scalars \(e^{-bm_1},e^{-bm_0}\).
Both resulting polynomials have logarithmic measure \(m(U)\).
By the [indexed sparse coefficient inequality](Yin_C_G0912_v2.md#centered-logs) each has circle supremum at most \(2^{s-1}e^{m(U)}\).
Their logarithmic maximum has integral \(m(U)+bD\), proving (3).
The common factor may have arbitrary noncyclotomic factors and arbitrary measure.

More generally, suppose \(Z=cX^h(G/F)^b\) satisfies a nonzero Laurent-polynomial equation \(L(X,Z)=0\) as an identity of rational functions, with complex coefficients.
Assume \(L\) has degree at most \(D_Y\) in its second variable after a monomial shift in that variable, and at most \(l\) distinct powers of \(X\) in its coefficients taken together.
The [rational-root theorem of Fuchs, Mantova and Zannier](../audits/literature/FMZ18/Yin_U001.md#fmz18-u001) gives a representation of \(Z\) as a ratio of two polynomials with at most \(B_4(\max(1,D_Y),l)\) terms each.
Indeed after the shift write \(L(X,Y)=\sum_i X^{n_i}L_i(Y)\) with the distinct exponents \(n_i\) and use \(f(t_1,\ldots,t_l,Y)=\sum_i t_iL_i(Y)\).
Its monomial specialization is the specified nonzero polynomial \(L\), and its degrees in the \(t_i\) are at most one.
Equation (3) applies with that term bound, uniformly in the exponents \(n_i\), the coefficients and the common factors in the representation.

<a id="gap-test"></a>
## Consequences for an interval of powered minima

Let \(0<u<v\) be fixed, take a prime \(p\), and assume all positive powers of a reciprocal nontorsion unit retain the degree of its minimum \(P\).
At an exponent \(a\) with \(u<m(P_{[a]})<v\), set \(F=P_{[a]}\), \(G=P_{[ap]}\).
These minima are coprime, \(m_1=p\,m_0<pv\), and the [integral power difference](Yin_C_G0911_v7.md#difference) gives
\[
              D\ge (v_p(a)+1)\log p-\log2-pv.                          \tag{4}
\]
Thus every explicit quotient representation in (3) requires
\(s\ge1+|b|((v_p(a)+1)\log p-\log2-pv)/\log2\).
For implicit relations with \(l,D_Y\) both bounded, (3) and (4) exclude every nonzero \(b\) once \(v_p(a)\) is sufficiently large, even with arbitrary shifts and scalar normalization.

Conversely, fix \(t>1\).
If for every degree-preserving reciprocal nontorsion minimum \(F\) on that interval there exist \(k,U\) from (1) with
\[
              \max(\|UF^k\|_1,\|U F_{[p]}^k\|_1)\le t^k |U(0)|,
\]
then the unrestricted positive Lehmer gap follows.
The same conclusion holds if each such quotient admits one of the implicit relations above with common finite bounds on \(l,D_Y\) and some \(b\ne0\).
Either hypothesis gives a uniform bound \(H\le B\), in the second case by (3) and \(m_1<pv\).
Choose \(J\) with \((J+1)\log p-\log2>B\).
A positive input measure below \(\min\{\log2,\log\theta,(v-u)/p^J\}\), where \(\theta\) is the plastic number, would give by the [interval descent](Yin_C_G0911_v1.md#window) a reciprocal power of full degree with \(p^J\mid a\) on this interval, contradicting the lower bound on \(H\).
These implications leave open the uniform existence of either type of certificate on an interval.

## Assessment history

### Decision integer-coefficient-and-sparse-tests

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:08 |
| status | proved |
| reason | Independent review verifies the exact infimum over monic integer multipliers, the positive reciprocal power estimate, and the uniform sparse and interval implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact simultaneous coefficient infimum](#coefficient-test) | Exact simultaneous coefficient infimum. |
| argument | [Univariate measures for reciprocal inputs](#reciprocal) | Univariate measures for reciprocal inputs. |
| argument | [Explicit and implicit sparse relations](#sparse-ratio) | Explicit and implicit sparse relations. |
| argument | [Prescribed-interval consequences](#gap-test) | Prescribed-interval consequences. |
| dependency | [Indexed sparse coefficient estimate](Yin_C_G0912_v2.md#centered-logs) | Indexed sparse coefficient estimate. |
| support | [Rational roots of a nonzero specialized equation](../audits/literature/FMZ18/Yin_U001.md#fmz18-u001) | Rational roots of a nonzero specialized equation. |
| dependency | [Integral floor for powers](Yin_C_G0911_v7.md#difference) | Integral floor for powers. |
| dependency | [Descent to a prescribed interval](Yin_C_G0911_v1.md#window) | Descent to a prescribed interval. |
| review | [Independent review](../audits/reviews/Yin_R_G1153_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-integer-coefficient-and-sparse-tests)
