---
author: Yin
---

# The exact cost of testing rational boundary values at one angle

<a id="cost"></a>
## One fixed cyclotomic observation recovers the denominator cost

On the unit circle put \(T=|1+z|^2=2+z+z^{-1}\), use probability Haar measure \(\nu\), and write \(m_T(S)=\int\log|S(T)|\,d\nu\) for nonzero \(S\in\mathbb Q(T)\).
This integral is finite by one-variable factorization.
Fix finitely many \(R_i=H_i/K_i\in\mathbb Q(T)\), where \(H_i,K_i\in\mathbb Z[T]\), \(K_i\ne0\), the pair is coprime over \(\mathbb Q[T]\), and the gcd of all coefficients of the two polynomials together is one.
These choices determine \(K_i\) up to sign, including \(K_i=1\) when \(R_i=0\).
Call \(m_T(K_i)\) the cost of \(R_i\).
It is nonnegative, since \(K_i(2+z+z^{-1})\) is a nonzero integer Laurent polynomial.

For any nonnegative integer bounds \(d_i\),
\[
 \min_G m_T\bigl(G(T,R_1,\ldots,R_k)\bigr)
                  =-\sum_{i=1}^k d_i\,m_T(K_i).                         \tag{1}
\]
Here \(G\in\mathbb Z[T,Y_1,\ldots,Y_k]\) ranges over all polynomials with \(\deg_{Y_i}G\le d_i\) for which the composition is nonzero.
There is no bound on the degree in \(T\).
All observations use the same angle, with arbitrary algebraic relations among the \(R_i\).
In particular, an affine test \(U(T)+V(T)Y\) attains the minimum for one input and degree bound one.

Multiplying the composition by \(\prod_i K_i^{d_i}\) gives a nonzero integer polynomial in \(T\), hence an integer Laurent polynomial in \(z\) with nonnegative logarithmic measure by Jensen's formula.
This proves the lower bound.
To attain it, we construct for each reduced pair \(H,K\) a nonzero \(C=VH+UK\) with \(U,V\in\mathbb Z[T]\) and \(m_T(C)=0\).
Then \(U+V(H/K)=C/K\), and taking the product of the \(d_i\)-th powers of the individual affine tests proves (1).

<a id="certificate"></a>
## A cyclotomic multiple in the integral ideal

Let \(I=(H,K)\) in \(\mathbb Z[T]\).
A rational polynomial Bézout identity, after clearing its denominators, puts a positive integer \(r\) in \(I\).
If \(r=1\), use \(C=1\).
For each \(p^e\Vert r\), the reductions of \(H,K\) are not both zero by the joint content condition.
Write \(g\) for their monic gcd in \(\mathbb F_p[T]\).
If \(g=1\), take \(C_p=1\).
Otherwise each root \(\alpha\) of \(g\) in \(\overline{\mathbb F}_p\) has the form \(2+w+w^{-1}\), since \(w^2-(\alpha-2)w+1\) has a nonzero root in a finite extension.
Such a \(w\) has finite multiplicative order.
Choose a positive common multiple \(N\) of these orders.
Use the integral polynomials \(D_0=2,D_1=X,D_{n+1}=XD_n-D_{n-1}\), which give \(D_n(w+w^{-1})=w^n+w^{-n}\) in every characteristic.
Thus \(D_N(T-2)-2\) vanishes at every root of \(g\).
Taking \(h\) at least the greatest multiplicity of a root of \(g\), set \(C_p=(D_N(T-2)-2)^h\).
Its reduction is divisible by \(g\), and
\[
       C_p(2+z+z^{-1})=\bigl(z^{-N}(z^N-1)^2\bigr)^h,
       \qquad m_T(C_p)=0.
\]
If an irreducible factor of \(g\) has degree \(f\), the \(p^f\)-power map fixes \(\alpha\) and sends \(w\) to \(w\) or \(w^{-1}\).
The order therefore divides \(p^f-1\) or \(p^f+1\), and the conjugate roots of that factor admit choices of the same order.
In particular \(N\) may be taken at most \((p+1)^{\deg g}\), by multiplying one such bound per distinct factor.

The construction gives \(C_p\in I+(p)\).
Raising to the \(e\)-th power gives \(C_p^e\in I+(p^e)\) by the binomial expansion.
The product \(C=\prod_{p^e\Vert r} C_p^e\) has zero logarithmic measure and belongs to \(I+(p^e)\) for every \(p^e\Vert r\).
For each such prime power, write \(C\equiv V_pH+U_pK\bmod p^e\).
The coefficientwise Chinese remainder theorem gives a single pair \(V,U\in\mathbb Z[T]\) satisfying these congruences simultaneously, after padding the finitely many lists of coefficients with zeros.
This places \(C\) in \(I+(r)=I\) and gives the required exact affine identity after absorbing the multiple of \(r\) into \(I\).

<a id="powers"></a>
## Polynomial denominators and actual power quotients

The inversion-invariant integer Laurent polynomials in one variable are precisely \(\mathbb Z[T]\).
Indeed \(z^n+z^{-n}=D_n(T-2)\), and the outermost Laurent coefficient gives the leading coefficient in the corresponding \(T\)-basis for \(n>0\).
The substitution in the other direction is injective modulo every prime by its outermost Laurent term.
In particular passing between these two forms preserves primitivity.
For a nonzero rational polynomial \(P\), let \(d\) be the least positive integer clearing its coefficients, and put \(A=dP\).
The squared boundary modulus is \(A(z)A(z^{-1})/d^2\).
For every \(p\mid d\), \(A\) has nonzero reduction, so its product with its inverse-variable substitution has nonzero reduction in \(\mathbb F_p[z,z^{-1}]\).
Thus the reduced denominator in \(\mathbb Z[T]\) is exactly \(d^2\), and (1) gives minimum \(-2\log d\) in degree one.
For the [rational models with a sharp initial segment of zero coefficients](Yin_C_G0916_v6.md#length), the entire later scalar denominator is detected, irrespective of the length of that segment.

More specifically let \(P\in\mathbb Q[z]\) be monic, irreducible and reciprocal with constant term one and \(m(P)=\varepsilon>0\).
Suppose all positive powers retain the full degree, and let \(P_{[a]}\) denote the monic polynomial of the full powered root list.
For any distinct positive integers \(a,b\) and any signed products \(E_1,E_2\) of monic cyclotomic polynomials, put
\[
       R(T)=\left|\frac{P_{[a]}(z)E_1(z)}{P_{[b]}(z)E_2(z)}\right|^2
       \qquad (|z|=1).
\]
The exact minimum in (1) for this single observation and degree bound one is
\[
                 -2b\varepsilon-2\max(a,b)\log d .                      \tag{2}
\]

To see this, use the \(p\)-adic Gauss norm on coefficients with \(|p|_p=p^{-1}\).
Its multiplicativity follows by scaling each factor to norm one over a splitting field and reducing the product of the two nonzero residue polynomials.
Factoring a monic polynomial into linear factors then gives \(\|P\|_p=\prod_{\alpha}\max(1,|\alpha|_p)\), with multiplicities.
Powering gives \(\|P_{[a]}\|_p=\|P\|_p^a\), so the least clearing denominator for \(P_{[a]}\) is \(d^a\).
The ordinary root formula similarly gives \(m(P_{[b]})=b\varepsilon\).
The full-degree polynomials \(P_{[a]},P_{[b]}\) are irreducible and distinct since their houses are different powers of a number greater than one.
They are reciprocal and neither has a root of unity.

Put \(A_s=d^s P_{[s]}\), a primitive reciprocal integer polynomial of common degree \(n=\deg P\), and \(g=\gcd(d^a,d^b)\).
With \(E_1=E_2=1\) the reduced numerator and denominator, expressed first as Laurent polynomials, are
\[
       (d^b/g)^2 z^{-n} A_a(z)^2,\qquad (d^a/g)^2 z^{-n} A_b(z)^2 .
\]
The primitive factors have disjoint root sets, and the two scalar contents are coprime.
The squared moduli of the remaining signed cyclotomic factors multiply numerator and denominator by primitive integral polynomials in \(T\) of zero measure.
After cancelling common cyclotomic factors, none can cancel a factor of \(A_a\) or \(A_b\).
The denominator thus has measure \(2\log(d^a/g)+2\log(d^b)+2b\varepsilon\), giving (2).
For integral seeds the cost is \(2b\varepsilon\), also after any such corrections.
The [finite rational power-orbit models](Yin_C_G0916_v5.md#model) pay the additional \(2\max(a,b)\log d\).
Formula (1) permits \(T\)-dependent polynomial coefficients chosen for the input.
Whether every previously constructed rational pair satisfies the [specific difference of squared moduli under arbitrary signed cyclotomic corrections](Yin_C_G0922_v1.md#shared-angle) remains a separate question.

<a id="neighborhood"></a>
## An excluded first-moment neighborhood of a fixed rational observation

Let \(R=H/K\in\mathbb Q(T)\) be positive almost everywhere on the circle, with cost \(c_R=m_T(K)>0\), and fix a certificate \(VH+UK=C\) from the construction above.
Let \(S\in\mathbb Q(T)\) also be positive almost everywhere, with reduced-denominator cost \(c_S\).
Put \(\Delta=\int|\log S(T)-\log R(T)|\,d\nu\) and
\[
        A(z)=\max\bigl(\, |VH/C|,\ |(V+K)H/C|\,\bigr)(T(z)).
\]
Let \(B\) be the greatest pole order on the circle of either of the two rational functions before taking absolute values, measured in the coordinate \(z\), and take \(B=0\) when both have no circle pole.
For \(0<\beta<1/(1+B)\),
\[
 c_R-c_S \ \le\ \Delta+
     \frac1\beta\left(\int A^{\beta/(1-\beta)}\,d\nu\right)^{1-\beta}
     \Delta^\beta .                                                     \tag{3}
\]
The constant is finite because each pole of order at most \(B\) has locally integrable power \(\beta/(1-\beta)\) in this range.

Take the two affine tests \(G_0(T,Y)=U+VY\) and \(G_1(T,Y)=G_0(T,Y)+KY-H\).
At \(R\) both are \(C/K\).
At least one is nonzero as a rational function at \(S\), since if both vanished then \(KS=H\) and evaluation at \(R\) would give zero.
For that test, (1) gives \(m_T(G_i(T,S))\ge-c_S\).
The difference from its value at \(R\) is \(V(S-R)\) or \((V+K)(S-R)\).
Writing \(l=|\log S-\log R|\) pointwise, one has \(|S-R|\le R(e^l-1)\).
After division by \(|C/K|\) and integration this yields
\[
           c_R-c_S \le \int\log(1+A(e^l-1))\,d\nu .
\]
Pointwise \(1+A(e^l-1)\le e^l(1+A\min(l,1))\).
Using \(\log(1+x)\le x^\beta/\beta\) and applying Hölder's inequality with exponents \(1/(1-\beta)\) and \(1/\beta\) proves (3).

Consequently, for any fixed \(0\le c_0<c_R\), the logarithm of \(R\) is at positive \(L^1\) distance from the logarithms of all such \(S\) with \(c_S\le c_0\).
This includes arbitrary-degree integral squared moduli with signed cyclotomic corrections, whose costs vanish, and the positive-measure integral power quotients in (2) when \(2b\varepsilon\le c_0\).
The neighborhood is measured using uncentered logarithms and depends on the fixed rational observation and certificate.
The argument supplies no uniform radius along a changing family of rational models or absolute gap for the positive integral measures.

## Assessment history

### Decision sharp-same-angle-cost

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:20 |
| status | proved |
| reason | A cyclotomic polynomial belongs to each relevant integral ideal after combining the local certificates. The resulting affine tests attain the denominator bound and give a quantitative neighborhood of each fixed positive-cost model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact minimum for a degree box](#cost) | Exact minimum for a degree box. |
| argument | [A cyclotomic integral ideal certificate](#certificate) | A cyclotomic integral ideal certificate. |
| argument | [Costs of rational power quotients](#powers) | Costs of rational power quotients. |
| argument | [Exclusion near a fixed low-cost comparison](#neighborhood) | Exclusion near a fixed low-cost comparison. |
| dependency | [Rational models with integral initial coefficients](Yin_C_G0916_v6.md#length) | Rational models with integral initial coefficients. |
| review | [Exact minimum, power denominators and neighborhood](../audits/reviews/Yin_R_G1191_v1.md#finding) | Exact minimum, power denominators and neighborhood. |

## Current assessment

[Selected decision](#decision-sharp-same-angle-cost)
