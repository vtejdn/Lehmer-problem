---
author: Yin
---

# Bounding a cofactor from the first two occupied positions

<a id="question"></a>
## The bounded degree case of the near equality test

I obtained this exploratory calculation on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
It is a proposed continuation of [L496](Yin_L_G0496_v1.md#short) without independent review.
The first empty interval of exponents can be short if the second class starts early.
In that case I keep both initial terms in the logarithmic derivative and use the inverse of any root hidden by their common factor.

Use [the record hypotheses](../claims/Yin_C_G0345_v1010.md#images) of L496 with \(d\to\infty\), total natural logarithmic measure \(\mu=m(P)\to0\), \(q\ge5\) and \(1\le j<q\).
Use its primitive two-class polynomial
\[
             F_0(T)=T^{-c}\big(U(T^q)-T^j V(T^q)\big)=P(T)Q(T)
\]
of least exponent zero.
Suppose \(r=\deg Q\le R\) for a fixed positive integer \(R\).
On the tail \(d+r<2d\), so the deduction of reciprocity in L496 applies and \(\gcd(q,j)=1\).
Write \(M=m(Q)\ge0\), and use [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
I get the proposed bound
\[
                 M\ll_R \mu+\frac{\log(2d)}q                           \tag{1}
\]
as \(q\to\infty\).
The case \(r=0\) is automatic by primitivity.

<a id="truncation"></a>
## An exact polynomial identity

Let \(u=F_0(0)=Q(0)\ne0\).
The only other possible term of degree less than \(q\) is \(vT^b\) for \(0<b<q\).
If present, \(v\ne0\) and
\[
          \log |v|\le M+\log(d+r)+b(\mu+M).                            \tag{2}
\]
Indeed the coefficient of degree \(b\) in \(TF_0'/F_0\) is \(b v/u\) and is minus the sum of inverse \(b\)-th powers of the roots of \(F_0\), counted with multiplicity.
This follows by expanding the logarithmic derivative of its linear factors.
Every inverse root has modulus at most \(\exp(\mu+M)\) by the root formula for the reversal, and \(|u|\le\exp M\).

Put \(\eta=1/(100(R+1))\).
If the second term is present with \(b<\eta q\), put \(B=u+vT^b\), \(n=q\).
Otherwise take \(B=u\) and let \(n=b\) if the term is present and \(n=q\) if absent.
Write \(a=\deg B\).
Then \(F_0\equiv B\bmod T^n\), \(n\ge\eta q\), \(a\le\eta n\).
At the origin define
\[
      S(T)=\sum_{k=1}^{n-1}s_kT^k,\qquad
                   s_k=\sum_{P(\gamma)=0}\gamma^{-k}.
\]
The \(s_k\) are rational algebraic integers by monicity and the unit property.
We have \(|s_k|\le d e^{k\mu}\).
Since the logarithmic derivatives multiplied by \(T\) agree modulo \(T^n\) and \(TP'/P\equiv-S\bmod T^n\), we have the exact relation
\[
            C-BQ S=T^n G,\qquad C=T(BQ'-B'Q),\qquad G\in\mathbb Z[T].
                                                                         \tag{3}
\]
The two polynomials \(C,G\) have degree at most \(a+r\) when nonzero.
Using \(\|H\|_1\) for the sum of absolute coefficients, \(\|Q\|_1\le 2^r e^M\) by multiplying the linear factors.
By (2), \(\log\|B\|_1\le M+\log(2(d+r))+a(\mu+M)\) also for constant \(B\).
Taking norms of products in (3) and allowing up to \(R\) ordinary derivatives gives for \(0\le i\le R\)
\[
 \log\max(1,\|C^{(i)}\|_1,\|G^{(i)}\|_1)
       \le (a+2)M+(n+a)\mu+O_R(\log(2d)+\log(2n)).                    \tag{4}
\]
Indeed each differentiation costs a factor at most \(a+r+1\), and \(\|S\|_1\le nd e^{n\mu}\).
In this application \(q\le d+r+1\).
Otherwise the width allows only the two initial terms, giving a binomial vanishing at \(\alpha\).
That would make a positive power of \(\alpha\) rational, impossible by degree preservation.
Thus the last logarithm in (4) is \(O_R(\log(2d))\).

<a id="evaluation"></a>
## Evaluating at the roots of the cofactor

Let \(\beta\) be a root of \(Q\) of multiplicity \(l\) with \(B(\beta)\ne0\).
It is nonzero.
The order of \(C\) there is exactly \(l-1\), and \(BQS\) has order at least \(l\).
Consequently \(G\) has order \(l-1\), and differentiation of (3) gives
\[
       0\ne C^{(l-1)}(\beta)=\beta^n G^{(l-1)}(\beta).
\]
For an integral pair of degrees at most \(a+r\) the height of the quotient at \(\beta\) is at most \((a+r)h(\beta)\) plus the log of the larger coefficient sum.
Use the triangle inequality at infinity, the maximum bound at finite places and the product formula for the common denominator.
By (4),
\[
         (n-a-r)h(\beta)
             \le (a+2)M+(n+a)\mu+O_R(\log(2d)).                        \tag{5}
\]
For a root of \(Q\) with \(B(\beta)=0\), either \(h(\beta)=0\) or \(B(\beta^{-1})\ne0\).
Indeed if both vanish, the binomial gives \(\beta^{2b}=1\).
Reciprocity of \(Q\) makes \(\beta^{-1}\) available in (5) with the same height.
This also covers repeated common roots.

Primitivity and factorization over the rationals give \(M=\sum_{Q(\beta)=0}h(\beta)\), counting multiplicity, since each primitive irreducible factor contributes its degree times its root height.
Summing (5) and using \(a\le\eta n\) gives
\[
      (n-(r+1)a-3r)M\le r(n+a)\mu+O_R(\log(2d)).
\]
The left coefficient is at least \(n/2\) for large \(q\).
This gives (1).

<a id="return"></a>
## The other inequality at the same pair

Set \(L_*=\log\log\lambda_*\) in [the return cost comparison](../claims/Yin_C_G0345_v1009.md#statement).
For \(U/V\) at \(\alpha^q\) returning \(\alpha^j\), that comparison gives
\[
                 L_*\ll\mathcal H,\qquad
       \mathcal H=\int_{|z|=1}\log\max(|U(z)|,|V(z)|)\,d\nu(z)
\]
on the tail, since \(L_*\to\infty\) and the upper cost is \(\mathcal H+\log2\).
Use [C345 v902, (1)](../claims/Yin_C_G0345_v902.md#comparison) with two rows, \(n=q,\ h=1,\ b=j\) there, and torus polynomial \(U(X)-YV(X)\).
Its torus measure is exactly \(\mathcal H\) by integration in \(Y\), and the row maximum has the same mean logarithm.
The two rows have distinct extreme exponents and the log separation cost is at most \(\log(d+r)\).
Thus
\[
       \mathcal H\le \mu+M+
           \frac{\log(d+r)+2\mathcal H+O(\log(2q))}{q}.
\]
Combining with (1) would force
\[
                         q L_*\ll_R \log(2d) .                         \tag{6}
\]
The case of bounded \(q\) also satisfies (6) by [the length bound](../claims/Yin_C_G0948_v5.md#degree).

In particular, the [small defect calculation](Yin_L_G0496_v1.md#slack) would rule out a bounded defect on any sequence of odd \(q\) with \(qL_*/\log(2d)\to\infty\).
These estimates need an independent check before adoption.
They do not control a cofactor of growing degree or force a small defect on shrinking records.
