---
author: Yin
---

# Polynomial tests with one positive power on the exterior inverse of \(B\)

<a id="origin"></a>
## The exceptional case of the area estimate

On 1 January 2027 UTC I developed this project deduction for Sheng Yin as a proof draft for [S86](../strategies/Yin_S_G0086.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
For \(f=B+B^{-1}\), the [test with \(B\) in C1022 v5](Yin_C_G1022_v5.md#checks) allows equality at zero measure.
I ask whether increasing the degree of the test polynomial can change this conclusion while keeping its normalized derivative integral and just one positive power at infinity.

<a id="statement"></a>
## A common polynomial power

Let \(B\in\mathbb Z[X]\) be monic of degree \(b\ge1\).
Take the monic greatest common divisor \(G=\gcd(B,B')\) and put
\[
 S=B/G,\qquad U=B'/(bG),\qquad Q(T)=\operatorname{Res}_X(U,T-B).
\]
Assume
\[
 U\in\mathbb Z[X],\qquad |\operatorname{Res}(B,U)|=1,\qquad
 \tau=m(Q)<\frac{\log 2}{4}.                                      \tag{1}
\]
The monic rational factors \(G,S\) of \(B\) are integral by the [primitive product lemma of Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Indeed, scaling them to primitive integral polynomials with positive leading coefficients gives a primitive product equal to a positive integer times \(B\), so both leading coefficients are one.
In particular \(B'/b=GU\) is integral.
Use the [resultant convention of JT26, arXiv v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) and the [natural logarithm and Haar probability measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(P(z)=a\prod_i(z-\alpha_i)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(P)=\log|a|+\sum_i\log\max(1,|\alpha_i|),
\]
counting multiplicities and allowing roots on the unit circle.

Take \(A=B^2+1\), so \(\deg A-\deg B=b\) and \(\operatorname{Res}(B,A)=1\).
By [C1022 v5, (3) and its proof](Yin_C_G1022_v5.md#exception), \(Q(T)=\prod_{U(\xi)=0}(T-B(\xi))\) is monic integral with \(|Q(0)|=1\), and the total logarithmic measure of the full lift of the critical values of \(A/B\) is \(\mu=2\tau\).
Indeed the logarithms of \(|B(\xi)|\) sum to zero, so their absolute values sum to \(2\tau\).
For \(U=1\) the product is empty and \(\tau=0\).

Write \(m_r\) for the multiplicity of each distinct root \(r\) of \(B\).
Use the [branches of C1022 v3](Yin_C_G1022_v3.md#branches) for \(f=A/B=B+B^{-1}\) with pole orders \(e_\infty=b\) and \(e_r=m_r\).
On \(|w|>\exp(2\tau/e_p)\) the branch \(x_p\) at \(p\) satisfies \(f(x_p(w))=w^{e_p}+w^{-e_p}\).
The [choice of root in C1022 v5](Yin_C_G1022_v5.md#checks) gives
\[
 \psi(w)=x_\infty(w)=w+O(1),\qquad B(\psi(w))=w^b,\qquad
 x_r(w)=r+O(w^{-1}),\qquad B(x_r(w))=w^{-m_r}.                     \tag{2}
\]
The two possible values of \(B(x_p(w))\) are distinct throughout this domain, so the behavior at infinity determines the choice.

Let \(d\ge b\) be any integer and let \(H\in\mathbb C[X]\) be monic of degree \(d\) with
\[
 H'/d\in\mathbb Z[X],\qquad H(\psi(w))=w^d+O(1)
                  \quad(w\longrightarrow\infty).
\]
Put \(h=\gcd(b,d)\) and \(q=b/h\).
There exist a monic \(D\in\mathbb Z[X]\) of degree \(h\) and a constant \(C\in\mathbb C\) such that
\[
 \boxed{B=D^q,\qquad H=D^{d/h}+C.}                                \tag{3}
\]
For \(s>2\tau\) the area inequality for \(H\) on all the branches reduces to
\[
                  d e^{-2sd/b}\le d e^{2sd/b}.                     \tag{4}
\]

<a id="series"></a>
## Integral coefficients through index \(b\)

Let \(W=B^{1/b}=X+O(1)\) be the Laurent expansion at infinity with leading coefficient one.
It is the inverse of \(\psi\) near infinity by (2).
For a series with leading term \(X^l\) call the coefficient of \(X^{l-k}\) its coefficient at index \(k\).
Write \([\,\cdot\,]_+\) for the polynomial part, including the constant term.

Differentiating \(W^b=B\) gives \(W'/W=B'/(bB)=U/S\), and substituting \(w=W(X)\) in the hypothesis on \(H\) gives \(W^d-H=O(1)\).
The derivative of the latter Laurent series is \(O(X^{-2})\), so
\[
 W^d\,U/S-H'/d=O(X^{-2}),\qquad
 W^d=(S/U)(H'/d)+O(X^{-1}).                                      \tag{5}
\]
Here \(S,U\) are monic integral with degrees differing by one, so \(S/U\in X\mathbb Z[[X^{-1}]]\).
Thus \(W^d\) has integral coefficients through index \(d\).
Choose integers \(u,v\) with \(ud+vb=h\).
Then
\[
 Z=W^h=X^h(W^d/X^d)^u(B/X^b)^v.
\]
Both series in parentheses have constant term one and integral coefficients through index \(b\), since \(d\ge b\).
Inverting either series preserves this integrality by equating successive coefficients in the product with its inverse.
It follows that
\[
 Z=D+\sum_{j=1}^{b-h} a_j X^{-j}+O(X^{h-b-1}),\qquad
 D=[Z]_+\in\mathbb Z[X],\qquad a_j\in\mathbb Z.                    \tag{6}
\]
Taking polynomial parts of \(Z'/h=ZU/S\) gives \(D'/h=[DU/S]_+\), since \(Z-D=O(X^{-1})\) and \(U/S\in X^{-1}\mathbb Z[[X^{-1}]]\).
In particular \(D'/h\) is integral.

If all the displayed \(a_j\) vanish, then \(B-D^q=Z^q-D^q=O(X^{-1})\) by factoring the difference of powers, so \(B=D^q\).
This includes \(q=1\), in particular \(d=b\) and all cases with \(b=1\).
Otherwise take the least \(j\) with \(a_j\ne0\) and write \(a=a_j\).
We have
\[
 B-D^q=qaX^{b-h-j}+O(X^{b-h-j-1}),\qquad
 D(\psi(w))=w^h-a w^{-j}+O(w^{-j-1}).                             \tag{7}
\]
The second expansion uses \(Z(\psi(w))=w^h\) and \(\psi(w)/w=1+O(w^{-1})\).
Since \((D^q)'/b=D^{q-1}D'/h\) and \(B'/b\) are integral, \(b\mid (b-h-j)qa\), including when \(b-h-j=0\).
Consequently \(h\mid ja\).

<a id="area"></a>
## The first negative power and the remaining coefficients

For any polynomial \(F\) write \(F(x_p(w))=\sum_l c_{p,l}(F)w^l\).
For \(s>2\tau\) put \(\Omega_s=\{X:e^{-s}<|B(X)|<e^s\}\).
The two roots of \(z+z^{-1}=f(X)\) are \(B(X)\) and \(B(X)^{-1}\), so the logarithm of their larger modulus is \(\bigl|\log |B(X)|\bigr|\).
By the [boundary calculation in C1022 v3](Yin_C_G1022_v3.md#area), the curves \(x_p(e^{s/e_p+i\theta})\) give its whole positively oriented boundary, including the clockwise inner curves.
Applying [C1022 v5, (6)](Yin_C_G1022_v5.md#area) with the polynomial weight \(F\) gives
\[
 0\le \frac1\pi\int_{\Omega_s}|F'(X)|^2\,dA_X
   =\sum_p\sum_{l\in\mathbb Z} l|c_{p,l}(F)|^2 e^{2sl/e_p},         \tag{8}
\]
where \(dA_X\) is planar area.
Indeed the boundary integral of \(\overline F\,dF/(2\pi i)\) pairs equal Laurent indices, and all series and their derivatives converge uniformly on these circles.

At each finite pole \(F(x_r(w))\) is bounded at infinity, so its contribution is nonpositive.
For \(F=D\) the only positive power at infinity is \(w^h\) by (7).
Keeping just the negative powers there with \(1\le k\le b-h\) in (8) gives
\[
 \sum_{k=1}^{b-h}\frac{k}{h}|c_{\infty,-k}(D)|^2 e^{-2s(h+k)/b}\le1.
\]
Since \(h+k\le b\), the unweighted sum is at most \(e^{2s}\).
Taking \(s\) down to \(2\tau\) in this finite bound gives
\[
 \sum_{k=1}^{b-h}\frac{k}{h}|c_{\infty,-k}(D)|^2
       \le e^{4\tau}<2.                                             \tag{9}
\]
This uses no regularity of the limiting level curves.

The term \(ja^2/h\) from (7) is a positive integer because \(h\mid ja\).
It must equal one, so \(a=\pm1\) and \(j=h\).
In particular \(q\ge2\).
Set \(\varepsilon=-a\) and \(E=D-Z-\varepsilon Z^{-1}\).
The coefficient at \(X^{-h}\) cancels, and (6) gives integral coefficients of \(E\) at every \(X^{-k}\) with \(h<k\le b-h\) by inversion of \(Z/X^h\).
If the first nonzero term in that range is \(cX^{-k}\), then
\[
 D(\psi(w))=w^h+\varepsilon w^{-h}+c w^{-k}+O(w^{-k-1}).
\]
The two negative powers contribute \(1+(k/h)|c|^2>2\) to (9).
Thus \(E=O(X^{h-b-1})\), also when the range is empty.

Use the [recurrence in C1022 v1, (13)](Yin_C_G1022_v1.md#even) with \(T_0=2,\ T_1=Y,\ T_{l+1}=YT_l-\varepsilon T_{l-1}\).
It gives \(T_q(z+\varepsilon/z)=z^q+(\varepsilon/z)^q\) for \(z\ne0\).
The difference \(T_q(D)-T_q(Z+\varepsilon Z^{-1})\) factors as \(E\) times a polynomial of total degree at most \(q-1\) in the two arguments, each of order \(X^h\).
Hence
\[
 T_q(D)-T_q(Z+\varepsilon Z^{-1})
      =O(X^{(q-1)h+h-b-1})=O(X^{-1}),\qquad
 T_q(Z+\varepsilon Z^{-1})=B+\varepsilon^q/B.
\]
Taking polynomial parts yields \(B=T_q(D)\).

Choose a \(q\)-th root of unity \(\zeta\ne1\) and take \(z^2=\varepsilon\zeta\).
Then \(z^q=(\varepsilon/z)^q\) and \(1-\varepsilon/z^2\ne0\).
At this \(z\), differentiating the identity for \(T_q\) gives
\[
 (1-\varepsilon/z^2)T_q'(z+\varepsilon/z)
       =\frac{q}{z}\bigl(z^q-(\varepsilon/z)^q\bigr)=0.
\]
Thus \(z+\varepsilon/z\) is a critical point of \(T_q\) with value \(2z^q\) of modulus two.
At any solution \(\xi\) of \(D(\xi)=z+\varepsilon/z\) we therefore have \(B'(\xi)=0\) and \(|B(\xi)|=2\).
Such a solution exists since \(h\ge1\).
As \(G\mid B\), we have \(G(\xi)\ne0\) and \(U(\xi)=0\).
The root formula gives \(\tau\ge\log 2\), contradicting (1).
This excludes every nonzero \(a_j\) in (6), so \(B=D^q\).
The leading term selects \(Z=D\) among the \(q\)-th roots of \(B\) near infinity.
Now \(H-D^{d/h}=H-W^d=O(1)\) is a polynomial and hence constant, proving (3).

<a id="equality"></a>
## Contributions of the individual poles

For each root \(r\) of \(B\), equation (3) gives \(q\mid m_r\).
By (2), \(D(x_r(w))w^{m_r/q}\) has \(q\)-th power one and is constant on the connected exterior domain.
Thus for some \(|\eta_r|=1\),
\[
 H(\psi(w))=w^d+C,\qquad H(x_r(w))=C+\eta_r w^{-dm_r/b}.
\]
Here \(dm_r/b=(d/h)(m_r/q)\) is a positive integer.
The finite pole \(r\) contributes \(-(dm_r/b)e^{-2sd/b}\) to (8).
Since \(\sum_r m_r=b\), the right side of (8) for \(H\) equals \(d(e^{2sd/b}-e^{-2sd/b})\), giving (4).
Two such tests of the same degree differ by a constant since their difference is bounded at infinity.
In a finite linear combination of these tests, combine the coefficients of equal degrees and discard the constant.
Distinct degrees give distinct nonconstant powers on each branch, so (8) adds the individual differences with weights equal to the squared moduli of the coefficients.

The inequality (4) allows equality in the limit \(s\downarrow0\) when \(\tau=0\), as for \(B=X^b\).
It gives no positive lower bound on \(\tau\) for the exceptional family.
The existence of a sequence in this family with \(0<m(Q)\to0\) remains open in this argument.

## Assessment history

### Decision one-positive-exterior-power

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:17 |
| status | proved |
| reason | I accept (1) through (9) and the finite linear comparison after R3196 and R3197 on the final body. The normalized derivative forces integrality through the necessary index. The truncated area bound leaves only an error with unit coefficient, and the Dickson identity in that case would give a critical value of modulus two. R3196 used my exact extracts of the six prior claim sections without assessments. R3197 inspected the cited inputs separately. The obstruction applies to the specified polynomial tests on the exceptional family and leaves the possible positive measures of that family unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v6](#statement) | A common power for the denominator and each allowed polynomial test up to a constant, and the resulting limiting equality. |
| argument | [Polynomial part](#series) | Integrality through the required index and the divisibility of the first error. |
| argument | [Weighted area](#area) | Bound on the negative terms and exclusion of the Dickson case. |
| argument | [Joint boundary terms](#equality) | All degrees in the resulting family and their finite linear combinations. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#exception) | The exceptional lift, the unit condition and its measure. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#branches) | Existence and normalization of the inverse branches. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#checks) | Choice of branch for the denominator. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#area) | Orientation of the boundary curves. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#area) | The area calculation with a polynomial weight. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#even) | The Dickson recurrence and its two terms. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and monic division. |
| review | [R3196](../audits/reviews/Yin_R_G3196_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3197](../audits/reviews/Yin_R_G3197_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-positive-exterior-power)
