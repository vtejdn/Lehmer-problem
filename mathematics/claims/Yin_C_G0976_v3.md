---
author: Yin
---

# Bounding the height of an alternating determinant by many fibers

<a id="statement"></a>
## A uniform inequality from a sparse presentation

On 29 December 2026 UTC I investigated [low-cost lines](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The aim is to reach [the mixed factor test](Yin_C_G0904_v292.md#statement) using a product of distinct directions, without a common bound on the degrees of the coefficient fields.
I combine the [energy inequality of C345 v991](Yin_C_G0345_v991.md#energy) and the [sublevel estimate from a short presentation](Yin_C_G0975_v5.md#boundary) after a separate change of basis at each complex embedding.
The change makes the error independent even of the heights of the coefficients and targets.

Write \(\mathfrak m\) for [absolute logarithmic Mahler height](Yin_C_G0904_v285.md#statement).
This is the average over the complex embeddings of the integral of the log modulus on the torus, plus the weighted sum of the logarithms of the finite coefficient maxima.
Use natural logarithms and probability Haar measures, with \(|p|_v=1/p\) at finite places above \(p\) and local degrees divided by the field degree as weights.
Work over any number field containing the data.
Extension preserves these quantities by [the local degree rule](Yin_C_G0904_v290.md#statement).
In one variable \(\mathfrak m\) is the [sum of the root heights](Yin_C_G0975_v2.md#height) after clearing negative exponents.

Take independent Laurent polynomials \(U,V\) in \(r\ge1\) variables with algebraic coefficients.
Let \(n\ge2\) and take distinct algebraic projective points \([a_i:b_i]\), \(1\le i\le n\).
Set
\[
  P_i=a_iU+b_iV,\qquad
  W(X,Y)=U(X)V(Y)-V(X)U(Y)
\]
where \(X,Y\) are disjoint copies of the variables.
Suppose \(U/V=A/B\) for Laurent polynomials with algebraic coefficients and
\[
                     |\operatorname{supp} A\cup\operatorname{supp} B|\le s.
\]
Then with an absolute constant
\[
  \boxed{\quad \mathfrak m(W)
      \le\frac2n\sum_{i=1}^n\mathfrak m(P_i)
                      +O\left(\frac{s\log(2n)}n\right).\quad}         \tag{1}
\]
Both pairs may have common factors and no \(P_i\) needs to have any fixed coefficient.
There is no height restriction on the data in (1).

<a id="invariant"></a>
## Local expressions unchanged by a change of basis

Use \(m_v\) for the integral of the log modulus at an embedding or the logarithm of the coefficient maximum at a finite place.
Write \(\Delta_{ij}=a_i b_j-a_j b_i\).
At each place consider
\[
  \mathcal D_v=m_v(W)-\frac2n\sum_i m_v(P_i)
                   +\frac1{n(n-1)}\sum_{i\ne j}\log|\Delta_{ij}|_v .
\]
The product formula identifies its weighted sum with the difference of the two main terms of (1).
At a finite place use
\[
      P_i(X)P_j(Y)-P_j(X)P_i(Y)=\Delta_{ij}W(X,Y).
\]
The ultrametric inequality for each coefficient gives
\(m_v(W)+\log|\Delta_{ij}|_v\le m_v(P_i)+m_v(P_j)\).
Thus \(\mathcal D_v\le0\).

The expression \(\mathcal D_v\) is unchanged by rescaling the individual representatives, because each appears \(2(n-1)\) times in the ordered sum.
It is also unchanged by applying an invertible matrix to the pair \(U,V\) and its inverse on the right of each row \((a_i,b_i)\).
The determinant multiplying \(W\) cancels the inverse determinant multiplying every \(\Delta_{ij}\).
At a fixed embedding we may use arbitrary complex changes.
Always apply the same changes to \(A,B\) as to \(U,V\), retaining proportionality and the bound on the union of supports.

<a id="coordinates"></a>
## Coordinates at a complex embedding

Pick a largest absolute two-column minor of the coefficient matrix of \(A,B\) in the embedded field.
It is nonzero by independence.
Apply the inverse of that submatrix on the left.
The selected columns now give the standard basis of \(\mathbb C^2\), and every coefficient modulus is at most one by the maximal minor choice.

Next put \(U'=U,\ V'=t U+V\) and \(A'=A,\ B'=t A+B\) in these coordinates, with \(|t|=1\).
We may choose \(t\) so that all directions in the new basis have representatives
\[
             P_i'=U'-y_i V',\qquad |y_i|\le C n .                   \tag{2}
\]
Indeed the new coefficient row before rescaling is \((a_i-t b_i,b_i)\).
For \(b_i=0\) the assertion is automatic.
For every other \(i\) omit from the unit circle the open disk of radius \(c/n\) about \(a_i/b_i\), for a small absolute \(c>0\).
Each omitted arc has length \(O(c/n)\) by its chord, so some \(t\) remains.
The chosen two coefficients of \(A'-y_i B'\) are \(1-t y_i,-y_i\).
At least one has modulus at least \(1/2\), and \(|B'|\le2s\) on the torus.

For \(u>0\), [the torus sublevel argument in C975 v5, (6)](Yin_C_G0975_v5.md#boundary) gives
\[
           \Pr\{|A'-y_i B'|<\tfrac12 e^{-u}\}\ll e^{-u/s}.           \tag{3}
\]
Indeed on every circle with exponent weights separating the support the supremum is at least \(1/2\) by coefficient extraction.
Apply [the Turán–Nazarov inequality in BS13, Theorem 2.1, p. 556](../audits/literature/BS13/Yin_U001.md#bs13-u001) to the purely imaginary frequencies on that circle and average the torus translates, treating a single term directly.
For
\[
                     \rho=(4s)^{-1}n^{-s},
          \qquad R=U'/V'=A'/B',
\]
it follows that
\[
 \int\log^+\frac{\rho}{|R-y_i|}
      \le\int_0^\infty \Pr\{|A'-y_i B'|<2s\rho e^{-x}\}\,dx
      \ll \frac{s}{n}.                                               \tag{4}
\]
All ratios in the integral are used off their null exceptional sets.

<a id="energy"></a>
## Comparing the image and the target circles

Use the logarithmic energy \(E(\eta,\kappa)=\iint\log|x-y|\,d\eta(x)d\kappa(y)\), \(E(\eta)=E(\eta,\eta)\).
Let \(\nu\) be the law of \(R\) on the torus and \(\lambda\) the average of uniform arclength probabilities on the circles of radius \(\rho\) centered at the \(y_i\).
Writing \(q=m_v(V')\) and \(W'\) for the determinant after the changes, we have
\[
 m_v(W')=2q+E(\nu),\qquad
 q+E(\nu,\lambda)
     =\frac1n\sum_i\left(m_v(P_i')+
                    \int\log^+\frac{\rho}{|R-y_i|}\right).            \tag{5}
\]
The first formula follows from \(W'=V'(X)V'(Y)(R(X)-R(Y))\).
The second uses [the circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), which replaces \(\log|x-y_i|\) by \(\log\max(\rho,|x-y_i|)\).
Applying this also in the other variable gives
\[
       E(\lambda)\ge \frac1{n^2}\sum_{i\ne j}\log|y_i-y_j|
                                    +\frac{\log\rho}n .             \tag{6}
\]

For the energy comparison note that all kernels here are absolutely integrable against the relevant product probabilities.
For \(\nu\otimes\nu\) this follows by the first factorization in (5) and [integrability of the logarithms of Laurent polynomials](Yin_C_G0904_v276.md#sublevel).
For products involving \(\lambda\), the positive part is integrable since \(\lambda\) has compact support and \(\log^+|R|\) is integrable by the same polynomial estimate.
The circle means bounded below by \(\log\rho\) then give integrability of the negative part.
Restrict \(\nu\) to increasing closed disks and normalize to probabilities when their mass is positive.
Apply the [signed energy inequality (21) in C345 v991](Yin_C_G0345_v991.md#energy) to the difference of each such probability and \(\lambda\), and pass to the limit by absolute integrability.
This gives \(E(\nu)\le2E(\nu,\lambda)-E(\lambda)\) even if \(\nu\) has unbounded support.

By (4)–(6), with \(D_*=\sum_{i\ne j}\log|y_i-y_j|\), we obtain
\[
 \mathcal D_v\le O(s/n)+\frac{\log(1/\rho)}{n}
                  +\frac{D_*}{n^2(n-1)} .
\]
Indeed the determinant of rows \((1,-y_i),(1,-y_j)\) has modulus \(|y_i-y_j|\).
By (2), \(D_*\le n(n-1)\log(2Cn)\), and \(\log(1/\rho)=\log(4s)+s\log n\).
Thus the upper bound is \(O(s\log(2n)/n)\) at every embedding.
Summing with the finite bounds proves (1).

## Assessment history

### Decision determinant

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:38 |
| status | proved |
| reason | I accept the determinant bound without height restrictions on the direction parameters. Independent coordinates at each infinite place preserve the local difference, and the normalization keeps one coefficient large in every fiber. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v3 statement](#statement) | All quantifiers, arbitrary common factors, height conventions and the absolute error in (1). |
| argument | [C976 v3 invariance](#invariant) | Ordered pair weights, finite estimates, product formula and both local actions. |
| argument | [C976 v3 coordinates](#coordinates) | Maximal minor, shear, support, coefficient and sublevel bounds, including (2)–(4). |
| argument | [C976 v3 energy](#energy) | Absolute integrability, (5)–(6), disk limit, signed energy and final summation. |
| dependency | [C904 v285 height](Yin_C_G0904_v285.md#statement) | Definition (1), normalized finite valuations and Laurent monomials. |
| dependency | [C904 v290 places](Yin_C_G0904_v290.md#statement) | Multiplicities in field extension for the absolute height. |
| dependency | [C975 v2 root heights](Yin_C_G0975_v2.md#height) | Formula (2), constants, root multiplicities and actual degree. |
| dependency | [C975 v5 sublevels](Yin_C_G0975_v5.md#boundary) | Separating circles and averaging in (6) for the normalized complex rows. |
| dependency | [BS13 U001](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable sets, imaginary frequencies and the absolute constant. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with zeros on the bounding circle. |
| dependency | [C904 v276 logarithms](Yin_C_G0904_v276.md#sublevel) | Translation induction in (5), complex scaling, null sets and absolute integrability. |
| dependency | [C345 v991 signed energy](Yin_C_G0345_v991.md#energy) | Gaussian proof and hypotheses of (21) for compactly supported real measures of mass zero. |
| review | [R2650](../audits/reviews/Yin_R_G2650_v1.md#finding) | Isolated independent review of the weighted identity, both local actions, the probability estimate, the singular integrals and the error. |

## Current assessment

[Selected decision](#decision-determinant)
