---
author: Yin
---

# A reciprocal unit family with unbounded measures of both canonical halves

<a id="counterexample"></a>
## The family and its measures

For \(n=3^r\), \(r\ge1\), put
\[
 S_n(X)=1+X+\cdots+X^{n-1},\qquad P_n(X)=S_n(X)^2-3X^{n-1}.
\]
Each \(P_n\) is a monic irreducible reciprocal unit minimum of degree \(2n-2\).
Every positive power of any root has the same degree.
The logarithmic Mahler measures \(m(P_n)\) tend to a positive limit and satisfy \(m(P_n)\le\log 12\).
For each of the [two canonical unit seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) of \(P_n\), one has
\[
                       m(f_{\epsilon,n})=\log(2n)+o(1)
                       \qquad (\epsilon=\pm1).
\]
Nevertheless a completion with the single cyclotomic cofactor \(X-1\) has a coprime seed of logarithmic measure at most \(\log6\).

The reciprocal symmetry, constant term and degree follow from the formula for \(P_n\).
Modulo \(3\), \(S_n(X)=(X-1)^{n-1}\), while \(P_n(1)=n^2-3\) has \(3\)-adic valuation one.
Thus \(P_n(X+1)\) is Eisenstein at \(3\).
To compute the limiting measure, use the Laurent polynomial
\[
 H(X,Y)=Y^2-\bigl[3(X+X^{-1})-4\bigr]Y+1,\qquad
 H(X,X^n)=(1-X)^2P_n(X).
\]
The sum of the absolute coefficients of \(H(X,X^n)\) is \(12\), giving the asserted upper bound.
The shortest nonzero integral relation on \((1,n)\) has maximum norm \(n\), so the [Boyd–Lawton specialization theorem](../audits/literature/Den09/Yin_U002.md#den09-u002) gives \(m(P_n)\to m(H)\).
For \(X=e^{it}\) with \(\cos t\le0\), the trace \(6\cos t-4\) of the quadratic in \(Y\) is at most \(-4\).
Its larger root in absolute value is at least \(2+\sqrt3\).
At every other \(t\) the monic quadratic has nonnegative logarithmic measure.
Jensen's formula in \(Y\) therefore gives \(m(H)\ge \tfrac12\log(2+\sqrt3)>0\).

<a id="powers"></a>
## A unique root of maximum modulus

Set \(w=-X\).
Since \(n\) is odd, every root \(X\) of \(P_n\) gives
\[
                      w^n+w^{-n}=3(w+w^{-1})+4.
\]
For \(s>1\), put \(A(s)=s+s^{-1}\) and \(B(s)=s-s^{-1}\).
There is a unique \(R>1\) with \(A(R^n)=3A(R)+4\).
Indeed \(A(s^n)/A(s)=\cosh(nt)/\cosh t\), \(t=\log s\), increases strictly from one to infinity, and \(3+4/A(s)\) decreases.
Hence \(A(s^n)\ge3A(s)+4\) for \(s\ge R\).

If \(w=se^{i\phi}\), then \(w^n+w^{-n}\) lies on the ellipse with semiaxes \(A(s^n),B(s^n)\).
In the coordinates normalized by those two semiaxes the right side is
\[
 \left(\frac4{A(s^n)},0\right)+
 \left(\frac{3A(s)}{A(s^n)}\cos\phi,\frac{3B(s)}{B(s^n)}\sin\phi\right).
\]
Here \(B(s)/A(s)=\tanh(\log s)<B(s^n)/A(s^n)\).
For \(s\ge R\) the norm of this vector is at most \((4+3A(s))/A(s^n)\le1\).
Equality throughout requires \(s=R\), \(\sin\phi=0\) and \(\cos\phi=1\).
Conversely \(w=R\) solves the equation and \(X=-R\ne1\) is a root of \(P_n\) by its identity with \(H(X,X^n)\).
Thus \(-R\) is the unique root of maximum modulus and \(P_n\) has positive measure for every \(n\).
For every integer \(a\ge1\), the fibers of \(z\mapsto z^a\) on the conjugate set all have the same cardinality by Galois transitivity.
The fiber containing the unique root of maximum modulus is a singleton, so every power preserves degree.

<a id="halves"></a>
## Measures of the canonical unit seeds

Write \(h=n-1\) and let \(q_j=[X^j](X+1)P_n\).
Then \(q_j=2j+1\) for \(0\le j<h\), and \(q_h=2n-4\).
The canonical formula gives
\[
 f_{\epsilon,n}(X)
  =\epsilon+(2n-4-\epsilon)X+
     \sum_{j=0}^{n-2}(2j+1)X^{n-j}.
\]
Fix \(b>1/2\) and set \(|X|=b/n\).
The linear term has modulus tending to \(2b>1\), and the terms of degree at least two have absolute sum at most \(2n(b/n)^2/(1-b/n)=o(1)\).
By Rouché's theorem the seed has one root of modulus less than \(b/n\) for all sufficiently large \(n\).
Its constant coefficient has modulus one, so Jensen's formula gives \(m(f_{\epsilon,n})\ge\log(n/b)\).
Letting \(b\downarrow1/2\) yields \(\liminf_n(m(f_{\epsilon,n})-\log(2n))\ge0\).

For the reverse bound, taking two successive differences of the coefficients gives
\[
 (1-X)^2f_{\epsilon,n}(X)
 = (2n-1)X-(2n+1)X^2+X^{n+1}+X^{n+2}
   +(1-X)^2\bigl[\epsilon-(3+\epsilon)X\bigr].
\]
Dividing by \(2n\) gives uniform convergence on the unit circle to \(X(1-X)\).
The logarithms of the absolute values are uniformly bounded above and converge almost everywhere to \(\log|X(1-X)|\).
The upper form of Fatou's lemma bounds the limit superior of their means by \(m(X(1-X))=0\).
Since \(m(1-X)=0\), this proves the claimed asymptotic for both choices.

<a id="cofactor"></a>
## A bounded seed after multiplication by a cyclotomic factor

Put \(H_n=X^{n+1}+2X-3=(X-1)g_n\), with reversal \(F^*(X)=X^{\deg F}F(1/X)\).
Direct expansion gives
\[
 (X-1)^2P_n=X^{n-1}H_n+H_n^*,\qquad
 (X-1)P_n=X^{n-1}g_n-g_n^*.
\]
The first polynomial \(H_n\) has a simple root at \(1\), since \(H_n'(1)=n+3\).
Every common root of \(g_n\) and \(g_n^*\) is a root of \((X-1)P_n\).
The point \(1\) is excluded by simplicity, and irreducibility excludes any root of \(P_n\) since \(\deg g_n=n<2n-2\).
Thus \(\gcd(g_n,g_n^*)=1\) and \(m(g_n)=m(H_n)\le\log6\).
The [auxiliary resultant estimate](Yin_C_G0911_v4.md#outer-bound) applies with \(A=2\), \(C=X-1\) and \(k/d=n/(2n-2)\le3/4\).

The counterexample rules out a uniform bound on the smaller canonical seed over all full-degree-power reciprocal minima in a fixed positive interval containing \(m(H)\) in its interior.
It leaves open bounds on other positive intervals, and on the high-divisibility exponents in the [prescribed-interval power windows](Yin_C_G0911_v4.md#half-seeds).
Indeed, the bases given here already have \(m(P_n)\) bounded below, so \(m(\alpha_n^a)=a\,m(P_n)\) permits only bounded exponents in any fixed bounded interval.

## Assessment history

### Decision halves-and-cyclotomic-completion

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:38 |
| status | proved |
| reason | The Eisenstein family, preservation of degree under every power, both sharp seed asymptotics and the bounded replacement have been checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Measures and irreducibility](#counterexample) | Measures and irreducibility. |
| argument | [Degree preservation](#powers) | Degree preservation. |
| argument | [Sharp asymptotics for both canonical seeds](#halves) | Sharp asymptotics for both canonical seeds. |
| argument | [Bounded alternative completion](#cofactor) | Bounded alternative completion. |
| dependency | [Specialization of a fixed Laurent polynomial](../audits/literature/Den09/Yin_U002.md#den09-u002) | Specialization of a fixed Laurent polynomial. |
| dependency | [Canonical half seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Canonical half seeds. |
| dependency | [Auxiliary resultant estimate](Yin_C_G0911_v4.md#outer-bound) | Auxiliary resultant estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1136_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-halves-and-cyclotomic-completion)
