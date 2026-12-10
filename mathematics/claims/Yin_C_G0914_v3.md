---
author: Yin
---

# Uniform boundary logarithms for Salem numbers obtained from cyclotomic interlacing

<a id="interlacing-boundary"></a>
## Boundary means of the original minimal polynomials

Write \(A(R)=\int_0^{2\pi}\log^+|R(e^{it})|\,dt/(2\pi)\) and let \(m(R)\) be the logarithmic Mahler measure.
Fix \(B>1\).
There is a bound depending only on \(B\) for \(A(R)\) when \(R\) is the minimal polynomial of a Salem number \(1<\tau\le B\) in one of the following classes.

* The single circularly interlacing construction with monic denominator in McKee and Smyth allows nonmonic numerators and a cyclotomic cofactor in the output.
* The second class consists of Salem numbers admitting a type I or type II representation in their Theorem 7.3.
* The third includes both constructions from two CC interlacing pairs with monic denominators in their Theorem 3.2.

The source's respective endpoint hypotheses apply in each construction. [Single circular pair](../audits/literature/MS05/Yin_U001.md#ms05-circular-interlacing) and [types and two-pair equations](../audits/literature/MS12b/Yin_U002.md#ms12b-u002)
In each case \(R\) is the only noncyclotomic irreducible factor, up to multiplicity, of a rational integer polynomial having a number of nonzero terms bounded in terms of \(B\).
In the first two cases one may use the multiplicity of \(R\) in the complete interlacing output.

For any fixed \(v>0\) there is also a bound depending only on \(v\) for \(A(R_a)\), where \(R_a\) is the minimal polynomial of \(\tau^a\) and \(0<a\log\tau<v\) for an integer \(a\ge1\) and a Salem number in the indicated classes.
The availability of some interlacing representation for every Salem number in Theorem 7.3 also allows types III and IV.
Both polynomials in those types have a noncyclotomic exterior pair. [Scope of the four types](../audits/literature/MS12b/Yin_U002.md#ms12b-u002)

The dependence on the upper bound \(B\) is substantial even for the single circular-pair construction.
For every integer \(T\ge1\) there is an actual Salem minimal polynomial \(R_T\) with root \(T+1<\tau_T<T+3\) and \(A(R_T)\asymp T\), with absolute implied constants.

<a id="torsion-nodes"></a>
## A bounded number of missing torsion nodes

Let \(F(z)=z^m S(z+z^{-1})\) be monic reciprocal integral, and suppose \(M(F)=e^{m(F)}\le B_0\) with \(B_0\ge1\).
Suppose \(S\) has roots \(t_0,\ldots,t_g\) separated by torsion nodes \(t_0<y_1<t_1<\cdots<y_g<t_g\), where \(A_0=\prod_{j=1}^g(X-y_j)\) is a monic integer polynomial and each \(y_j\) is of the form \(\xi+\xi^{-1}\) for a root of unity.
If \(0\le m-g-1\le H\), there is an integer polynomial \(W\) of constant coefficient one and \(s(B_0,H)\) or fewer terms with exactly the same noncyclotomic irreducible factors as \(F\), with multiplicities.
This last assertion compares the complete factorizations at the noncyclotomic factors.

Indeed the [partial interlacing identity](Yin_C_G0345_v38.md#poles) gives positive weights \(\rho_j\) of total mass equal to the variance of a probability distribution on \(t_0,\ldots,t_g\).
Every root of \(S\) has modulus at most \(L=B_0+B_0^{-1}\), since each reciprocal pair of \(F\) lies in \(B_0^{-1}\le|z|\le B_0\).
The degree-\(h\) polynomial \(D\) formed from the remaining roots of \(S\) therefore gives \(\sum_j|\lambda_j|\le L^2(L+2)^H\) for \(\lambda_j=\rho_jD(y_j)\), including zero residues.
The [integer Fourier coefficients and sparse clearing](Yin_C_G0345_v38.md#sparse) apply with this bound in place of the bound for \(B_0=2\).
In detail, the periodic sequence \(\sum_j\lambda_j(\xi_j^k+\xi_j^{-k})\) is integral from the expansion at infinity of the proper part of \(S/A_0\) and the integral trace recurrence.
Its finite Fourier algebra norm is at most \(2L^2(L+2)^H\).
The [signed coset theorem](../audits/literature/San20/Yin_U001.md#san20-u001) gives a bounded number \(s_0(B_0,H)\) of congruence indicators with signs.
Writing their geometric denominators as \(1-z^{d_i}\) gives the exact polynomial identity
\[
 W(z)\, z^g A_0(z+z^{-1})
      =(1-z^2)\prod_{i=1}^{s_0}(1-z^{d_i})\,F(z).
\]
The explicit clearing uses the degree-\((h+1)\) Euclidean quotient of \(S\) by \(A_0\), so its term count is bounded by \((4h+7+s_0)2^{s_0}\), independently of the conductors and the degrees of the interlacing polynomials.
The polynomial \(W\) has constant coefficient one, and all the other displayed factors apart from \(W,F\) are cyclotomic up to sign.
This proves the factor assertion, also for \(g=0\) when \(F\) itself has bounded degree.

If the only noncyclotomic irreducible factor of such \(F\) is a monic unit minimum \(R\) of multiplicity \(e\ge1\), then
\[
                 A(R)\le m(R)+(s-1)\log 2+K_s/2,\qquad s=s(B_0,H).
\]
To verify this deduction, write \(W=\pm C R^e\) with \(C\) the complete monic cyclotomic part, and put \(g_J=\log|J|-m(J)\) on the unit circle.
The [centered logarithm bound](Yin_C_G0912_v2.md#centered-logs) gives \(\int(g_W)_+\le(s-1)\log2\).
The [complete cyclotomic part estimate](Yin_C_G0345_v330.md#statement) gives \(\int(\log|C|)_-=\|\log|C|\|_1/2\le K_s/2\).
Use \(e g_R=g_W-\log|C|\) and \(m(R)\ge0\) to obtain the boundary estimate.
The same deduction applies to any integer Laurent polynomial with a bounded number of terms whose noncyclotomic part is a scalar times \(R^e\), since centering removes the scalar.

<a id="single-pairs"></a>
## The original output of a single interlacing pair

For type I or II let \(d\) be the common degree of the source polynomials \(P,Q\), and choose \(J=P\) in type I and \(J=Q\) in type II.
The chosen \(J\) is monic integral with all roots on the circle and consequently is cyclotomic.
Remove its endpoint factors at \(1,-1\), with all multiplicities.
At most four roots are removed, including the possible triple endpoint in type II.
The others are simple and occur in inverse pairs, so their traces form the \(g\) distinct roots of a monic integral polynomial \(A_0\), with \(2g\ge d-4\).
For the single circularly interlacing construction use the monic denominator for \(J\), even when the numerator is nonmonic.

In types I and II put \(F_0=2(z-1)P-(z+1)Q\), and for the single circular pair use \(F_0=(z^2-1)P-zQ\).
The [upper semicircle sign changes](Yin_C_G0901_v575.md#circle) in the first case and the [single-pair sign changes](Yin_C_G0901_v575.md#other) in the second give a root of \(F_0\) strictly between consecutive upper-semicircle roots of \(J\).
The polynomials \(F_0\) are monic of degree at most \(d+2\) and have a reciprocity sign.
Each \(F_0\) has \(R\) as its only noncyclotomic factor.
The endpoint and repeated-root counts in those same sections bound its multiplicity absolutely, since at least \(d-6\) of the roots of \(J\) yield distinct intervening roots of \(F_0\) on the two semicircles.
Thus \((e-1)\deg R\le8\) when \(R^e\mid F_0\), so \(e\le3\) and \(M(F_0)\le B^3\).

Multiply \(F_0\) by \(z-1\) when its reciprocity sign is negative, then by \(z+1\) if its degree is odd.
Multiply also by \((z-1)^2(z+1)^2\).
The resulting monic reciprocal polynomial of even degree at most \(d+8\) has a monic integral trace polynomial \(S\), with the added trace roots \(-2,2\).
The strict upper-semicircle zeros and the two endpoints supply a root of \(S\) in every gap between consecutive \(y_i\) and on each side of their list.
The degree deficiency \(\deg S-g-1\) is between zero and five.
The preceding argument for \(B_0=B^3,H=5\) gives the required sparse polynomial and the uniform bound for \(A(R)\).

<a id="two-pairs"></a>
## Two interlacing quotients with positive residues

In the [real-variable form of the two CC constructions](Yin_C_G0901_v575.md#product), write
\[
       r_i(x)=q_i(x)/p_i(x)=\sum_j \frac{\lambda_{ij}}{x-b_{ij}},
       \qquad \lambda_{ij}>0,\qquad b_{ij}\in[-2,2]\quad(i=1,2).
\]
The \(p_i\) are monic integral and the \(q_i\) are integral.
The poles are traces of roots of unity by the construction of \(p_i\) from the monic circle inputs after \(z=y^2,\ x=y+y^{-1}\).
The total mass \(c_i=\sum_j\lambda_{ij}\) is a positive integer, the coefficient of \(x^{-1}\) at infinity.
Put \(x_*=\sqrt\tau+1/\sqrt\tau\le\sqrt B+1/\sqrt B\).
For \(x>2\) each \(r_i(x)\ge c_i/(x+2)>0\).
In the construction \(r_1(x_*)r_2(x_*)=1\), this gives \(c_1c_2\le(x_*+2)^2\), and hence bounds each mass since the other is at least one.
In the construction \((x_*-r_1(x_*))(x_*-r_2(x_*))=1\), both factors are positive.
Indeed each \(x-r_i(x)\) is strictly increasing to infinity, so two negative factors at \(x_*\) would give a further solution of their product equation after the larger of their zeros, beyond the largest root.
Thus \(c_i\le x_*(x_*+2)\).

For \(b_{ij}=\xi_{ij}+\xi_{ij}^{-1}\) the periodic sequence \(a_{ik}=\sum_j\lambda_{ij}(\xi_{ij}^k+\xi_{ij}^{-k})\) is integral by monic division at infinity and the integer trace recurrence.
Its finite Fourier algebra norm is at most \(2c_i\), so each series \(\sum_{k\ge1}a_{ik}y^k\) is a sum of a bounded number of signed terms \(y^r/(1-y^n)\) with \(1\le r\le n\).
The identity
\[
     r_i(y+y^{-1})
        =\frac{y}{1-y^2}\left(c_i+\sum_{k\ge1}a_{ik}y^k\right)
\]
therefore writes each quotient with a bounded number of terms in its numerator and its cyclotomic denominator.
Substitution in either product equation and clearing these denominators gives a nonzero integral Laurent polynomial \(W_0(y)\) with bounded term count.
The polynomial is nonzero because the two left sides at infinity are asymptotic respectively to zero and \(x^2\).
All poles and all introduced denominator zeros have torsion \(y\).
Away from them, clearing preserves zeros and multiplicities of the complete equation.
By the source conclusion its non-torsion zeros are exactly those of \(R(y^2)\), with the exterior root simple as follows from strict monotonicity at \(x_*\).
Equivalently, the complete reciprocal polynomial of the source is \(R(z)\) times cyclotomic factors and the change \(z=y^2\) preserves the multiplicity of each nonzero zero.
The even Laurent polynomial \(W_0(y)W_0(-y)\), expressed in \(z=y^2\) and multiplied by a monomial to clear negative exponents, has bounded term count and has precisely \(R(z)^2\) as its monic noncyclotomic part.
The centered-logarithm estimate gives the asserted bound for the original minimum.

All Salem numbers in the three listed classes have an absolute uniform lower bound for \(\log\tau\) by the [interlacing gaps](Yin_C_G0901_v575.md#statement).
The exterior conjugate is unique in modulus, so every positive power preserves degree.
The [boundary sum over the power map](Yin_C_G0911_v6.md#powers) gives \(A(R_a)\le a A(R)\) by subadditivity of the positive part and integration.
For \(a\log\tau<v\), one has \(\tau<e^v\) and \(a\) is bounded in terms of \(v\), proving the power-orbit assertion.

<a id="trace-growth"></a>
## The size of the boundary mean on the negative-trace examples

For \(q=2T+2\) use the [irreducible McKee–Smyth examples](../audits/literature/MS05/Yin_U001.md#ms05-arbitrary-distinct-prime-construction) of trace \(-T\), and write \(\tau=\tau_T>1\).
Their [exact root equation](../audits/literature/MS05/Yin_U001.md#ms05-hypersurface-and-killer) gives
\[
 T+1<\tau-\tau^{-1}
       =\tfrac12\sum_{j=1}^q\frac{\tau^{k_j}+1}{\tau^{k_j}-1}
       \le (T+1)\frac{\tau+1}{\tau-1},
\]
because all \(k_j\ge1\).
Thus \((\tau-1)^2/\tau\le T+1\), giving \(T+1<\tau<T+3\).
The [earlier measure check](Yin_C_G0008_v1.md#arbitrary-trace-construction-measure-screen) already identifies the escape of the exterior root.

Let \(g(t)=\log|R_T(e^{it})|\) with normalized circle measure.
Each conjugate \(\alpha\) contributes \(-\overline{u_\alpha}/2\) to the first Fourier coefficient, where \(u_\alpha=\alpha/\max(1,|\alpha|)^2\).
This follows by factoring out \(\max(1,|\alpha|)\) and using the first coefficient of \(\log|1-\overline{u_\alpha}e^{it}|\), including the integrable circle-root case by radial approximation.
Only the exterior conjugate changes in the reflected trace, which is \(-T-\tau+\tau^{-1}\).
Since \(\int|g|=2A(R_T)-\log\tau\), it follows that
\[
             A(R_T)\ge \tfrac12\log\tau+
                             \tfrac14(T+\tau-\tau^{-1})>T/2 .
\]
For the reverse bound the [same irreducible construction](../audits/literature/MS05/Yin_U001.md#ms05-arbitrary-distinct-prime-construction) gives \(2(z-1)^{q-1}R_T(z)=h_q(z,z^{k_1},\ldots,z^{k_q})\).
The first term \(2(z^2-1)\prod_j(z^{k_j}-1)\) has coefficient one-norm at most \(4\cdot 2^q\), and each of the \(q\) other terms has coefficient one-norm at most \(2^q\).
Consequently
\[
 A(R_T)\le \log(q+4)+(q-1)\log2+
                  (q-1)\int\log^-|e^{it}-1|\,\frac{dt}{2\pi}
          \le \log(q+4)+2(q-1)\log2 .
\]
The last step uses the zero logarithmic mean and the pointwise upper bound \(\log^+|e^{it}-1|\le\log2\).
Thus these original, all-power degree-preserving minima have boundary mean comparable to \(e^{m(R_T)}\) as their measures grow.

## Assessment history

### Decision interlacing-boundary-means

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:16 |
| status | proved |
| reason | Independent review confirms the three construction classes, the exact squarefree torsion-node input and the two-sided estimates for the negative-trace examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original boundary means in the three classes](#interlacing-boundary) | Original boundary means in the three classes. |
| argument | [Strictly interlacing torsion nodes](#torsion-nodes) | Strictly interlacing torsion nodes. |
| argument | [Single-pair constructions and types I and II](#single-pairs) | Single-pair constructions and types I and II. |
| argument | [Both two-pair constructions](#two-pairs) | Both two-pair constructions. |
| argument | [Growth of the boundary mean on negative trace examples](#trace-growth) | Growth of the boundary mean on negative trace examples. |
| dependency | [Single circular pair construction](../audits/literature/MS05/Yin_U001.md#ms05-u001) | Single circular pair construction. |
| dependency | [Types and product equations](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Types and product equations. |
| dependency | [Sparse polynomial from periodic integer coefficients](Yin_C_G0345_v38.md#sparse) | Sparse polynomial from periodic integer coefficients. |
| dependency | [Signed coset theorem](../audits/literature/San20/Yin_U001.md#san20-u001) | Signed coset theorem. |
| dependency | [Cyclotomic part of a sparse polynomial](Yin_C_G0345_v330.md#statement) | Cyclotomic part of a sparse polynomial. |
| dependency | [Gaps for the specified Salem classes](Yin_C_G0901_v575.md#statement) | Gaps for the specified Salem classes. |
| review | [Independent review](../audits/reviews/Yin_R_G1144_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-interlacing-boundary-means)
