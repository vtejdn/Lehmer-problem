---
author: Yin
---

# Joint heights of weighted products on a growing selection of inverse pairs

<a id="statement"></a>
## Inputs, normalization and the two types of blocks

On 29 December 2026 UTC I investigated [the angular cost of products](../strategies/Yin_S_G0059.md#selection) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Let \(x\) be a reciprocal algebraic unit of degree \(d\) with [total logarithmic measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(0<\mu\le M\) for fixed \(M\), such that all its positive powers have degree \(d\).
No two distinct conjugates have torsion quotient.
These hypotheses hold eventually on [shrinking strict records](Yin_C_G0933_v35.md#records) if the unrestricted gap fails.

Take \(d\) large enough for the [alternating block theorem](Yin_C_G0345_v270.md#statement) and [inversion alternatives](Yin_C_G0345_v274.md#statement).
On the \(d/2\) inverse pairs the blocks \(B\) have size \(b\gg_M d/(\log(3d))^{212}\).
Choose one representative \(x_i\) in each pair as in the [pure permutation construction](Yin_C_G0953_v1.md#inputs).
Thus all even permutations in one block are induced on its representatives fixing all other blocks pointwise.
In the first alternative all even sets of inversions are also available independently in each block.
In the second, called the oriented case below, the representatives in a block are an oriented half.

Choose arbitrary positive integers \(l_B\) and put
\[
  y_i=x_i^{l_B}\quad(i\in B),\qquad h_B=l_B\mu/d\le1,\qquad
  \Delta=\max_B\left(h_B\log(2/h_B)+\frac{\log(2b)}b\right).
\]
Here \(h_B\le1\) is a restriction on the chosen powers.
For any nonzero list of integers \(a_i\), write
\[
  R_a(z)=\prod_i\left(\frac{z-y_i}{1-y_i z}\right)^{a_i},\qquad
  H_a=\sum_B h_B\sum_{i\in B}|a_i|,\qquad
  k=\#\{i:a_i\ne0\}.
\]
Use the [joint torus height](Yin_C_G0904_v282.md#statement) \(T\), with natural logarithms and probability arclength \(\nu\).
Define the excess above the cost of the roots by
\[
        D_a=\min_{\lambda\in\overline{\mathbb Q}^{\times}}T(\lambda R_a)-H_a.
\]
Only roots of unity minimize, including one.

Use [the independent angular cost](Yin_C_G0981_v1.md#statement) \(K\), extended by \(K(0)=0\), and its constants \(c_1,c_\infty\).
In the oriented case put \(m_B=b^{-1}\sum_{i\in B}a_i\), and in the first alternative put \(m_B=0\).
For \(i\in B\) let \(c_i=a_i-m_B\).
Write
\[
 L_y(z)=\log|z-y|-\log|1-yz|,\qquad
 Z_\sigma=\sum_B m_B\sum_{i\in B}L_{\sigma y_i}
\]
for a uniform automorphism \(\sigma\) of the splitting field.
The main estimate is
\[
       D_a=\tfrac12\mathbb E\left\|Z_\sigma+\sum_i c_i L_{W_i}\right\|_{L^1(\nu)}
                      +O(\Delta^{1/4}\|c\|_2),                                    \tag{1}
\]
where the \(W_i\) are independent uniform circle variables independent of \(\sigma\).
All constants from (1) onward are absolute unless indicated.

<a id="optimization"></a>
## Scalar optimization and the joint distribution

The entries \(y_i,y_i^{-1}\) over all labels are distinct.
Indeed equality between two of them would imply equality of the powers used, since their heights equal those powers times the same positive height \(\mu/d\).
The assertion then follows from the condition on torsion quotients.
Hence the displayed product gives a reduced numerator and denominator, swapping the two linear factors at negative exponents.
Each has finite coefficient maximum one at every finite place since all the roots are units.

For a scalar \(\lambda\) take a number field containing the splitting field and \(\lambda\), use uniform embeddings \(\tau\) and put \(t_\tau=\log|\tau\lambda|\).
At finite places normalize \(|p|_v=1/p\) with [local degree weights](Yin_C_G0933_v4.md#weights) \(d_v\).
As for the [cost of disjoint factors](Yin_C_G0904_v287.md#pairing), we have
\[
  2T(\lambda R_a)=2H_a+
       \mathbb E_\tau\left\|t_\tau+\sum_i a_i L_{\tau y_i}\right\|_1
                 +\sum_{v\ {\rm finite}}d_v\big|\log|\lambda|_v\big|.              \tag{2}
\]
Indeed use \(2\max(u,v)=u+v+|u-v|\) on the local logarithms and the product formula for the scalar.
At infinity each unscaled linear factor has [logarithmic mean](../audits/literature/Hay59/Yin_U001.md#hay59-u001) \(\log^+|\tau y_i|\) with average \(h_B\), giving the formula also for arbitrary multiplicities.

At every embedding the sum of the \(L\) terms in (2) changes sign on conjugating \(z\).
The norm with the scalar shift is therefore the integral of the maximum of the two absolute values.
For \(t_\tau\ne0\) the shift strictly increases the norm by continuity of the sum near \(z=1\), where it vanishes.
Thus equality at the minimum requires unit modulus at every place, which means precisely a root of unity by the [height zero argument](Yin_C_G0904_v282.md#parameters), as in the [single-pair optimization](Yin_C_G0904_v287.md#inverse).
Restricting the embeddings back to the splitting field gives
\[
                        D_a=\tfrac12\mathbb E_\tau
                                  \left\|\sum_i a_i L_{\tau y_i}\right\|_1 .
\]
Apply [the coupling](Yin_C_G0981_v2.md#statement) with all blocks designated for inversions in the first alternative and none in the oriented case.
The powers are constant on each block and preserve the required permutations and inversions.
The squared error bound implies (1) by the triangle and Cauchy–Schwarz inequalities.

<a id="bounds"></a>
## Growing supports

The independent part of (1) is symmetric at each \(z\), and is independent of \(Z_\sigma\).
Adding the latter cannot decrease its expected absolute value.
Thus
\[
              D_a\ge K(c)-O(\Delta^{1/4}\|c\|_2)
                    \ge (c_1-O(\Delta^{1/4}))\|c\|_2 .                            \tag{3}
\]
When all \(m_B=0\) we have directly
\[
                  D_a=K(a)+O(\Delta^{1/4}\|a\|_2).                                \tag{4}
\]
Without any balance assumption we still have
\[
               D_a=K(a)+O\big((\Delta^{1/4}+\sqrt{k\Delta})\|a\|_2\big).          \tag{5}
\]
Indeed \(\|a-c\|_2^2\le (k/b)\|a\|_2^2\) by Cauchy–Schwarz on the occupied positions, and \(\|c\|_2\le\|a\|_2\).
Consequently \(|K(a)-K(c)|\le K(a-c)\le c_\infty\sqrt{k/b}\|a\|_2\).
Estimate (2) of [the coupling](Yin_C_G0981_v2.md#statement) bounds the mean norm of \(Z_\sigma\) by \(O(\sqrt{\Delta}\sum_i|a_i|)\).
These bounds yield (5).
Also, if at most \(\eta b\) entries in each block are nonzero with \(0<\eta<1\), we have \(\|c\|_2\ge\sqrt{1-\eta}\|a\|_2\) by the same calculation with the individual counts.
This gives a lower bound in (3) even when \(k\Delta\) is large.

Suppose now \(\Delta\to0\) and either every \(m_B=0\) or \(k\Delta\to0\).
The independent [two-sided estimates](Yin_C_G0981_v1.md#statement) show that \(D_a/\|a\|_2\) stays between \(c_1-o(1)\) and \(c_\infty+o(1)\).
It tends to \(c_1\) exactly when \(\max_i |a_i|/\|a\|_2\to1\), and to \(c_\infty\) exactly when that ratio tends to zero.
Both regimes can be obtained on any such growing orbit by choosing one label or taking unit weights on a slowly growing number of labels.
These estimates allow \(l_B=O(d)\) uniformly when \(\mu\to0\).
For \(l_B=1\), the same endpoint conclusions apply to the entire minimized height since \(H_a/\|a\|_2\le M/\sqrt d\).

<a id="disk"></a>
## The canonical choice from the exterior roots

For the [disk quotient](Yin_C_G0980_v14.md#height) \(G/R_kG\) with \(G=\prod_{|\alpha|>1}(1-\alpha z)\) over exterior conjugates and \(R_kG=z^kG(1/z)\), take \(l_B=1\) and \(a_i=-1,1,0\) according as \(x_i\) is exterior, interior or on the circle.
Then \(R_a=G/R_kG\), and \(k\) is the disk degree.
The mean correction is zero in the first alternative.
In the oriented case let \(p_B,n_B,q_B\) count exterior, interior and circle roots in the chosen half.
Then
\[
           \|c\|_2^2
             = k-\frac1b\sum_B(p_B-n_B)^2
             =\frac1b\sum_B\big((p_B+n_B)q_B+4p_Bn_B\big).                        \tag{6}
\]
If a block contains a circle root, [conjugation carries its chosen half to the opposite one](Yin_C_G0901_v98.md#mass).
Since inversion does the same, this implies \(p_B=n_B\).
Hence all mean corrections vanish if every block contains a circle root, in particular whenever \(k<b\).
In either alternative with vanishing means we obtain
\[
 T(G/R_kG)=k\mu/d+K(\mathbf 1_k)
           +O\!\left(\sqrt k\,\big(\mu d^{-1}\log(2d/\mu)+\log(2b)/b\big)^{1/4}\right),
\]
where \(\mathbf 1_k\) is the list of \(k\) ones.
In particular \(T(G/R_kG)/\sqrt k\to c_\infty\) if also \(k\to\infty\).
This includes bounded measures and does not distinguish shrinking records by itself.
For full blocks off the circle, (6) displays the possible loss if one side has few roots.

## Assessment history

### Decision weighted

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:30 |
| status | proved |
| reason | I accept the joint estimate and its disk specialization after checking the scalar optimum at every place, the contributions of the block means and the endpoint conditions against the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C981 v3 statement](#statement) | All sufficiently large degrees for fixed measure bound, both actions, all allowed block powers, every nonzero integer list, minimizers and (1)–(6) with all their consequences below. |
| argument | [Scalar optimization](#optimization) | Distinctness and reduction, both local terms in (2), strictness, equality, embedding restriction and coupling error in (1). |
| argument | [Growing supports](#bounds) | Equations (3)–(5), per-block support bound, both endpoint equivalences and examples, uniform powers and the full height. |
| argument | [Disk quotient](#disk) | Exact signs and degree, (6), circle and full blocks, vanishing means, asymptotic formula and growing degree limit. |
| support | [Smy08 normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, absolute height, local weights and the nonzero height-zero criterion. |
| dependency | [C933 v35 records](Yin_C_G0933_v35.md#records) | Conditional supply of reciprocal units with positive bounded measure and degree preservation for every positive power. |
| dependency | [C345 v270 blocks](Yin_C_G0345_v270.md#statement) | Original degree under singleton compression, common size bound and alternating factors on inverse pairs. |
| dependency | [C345 v274 alternatives](Yin_C_G0345_v274.md#statement) | Supported even inversions or two inverse halves transported by the group. |
| dependency | [C953 v1 representatives](Yin_C_G0953_v1.md#inputs) | Pure three-cycles for each block fixing all remaining roots. |
| dependency | [C904 v282 joint height](Yin_C_G0904_v282.md#statement) | Reduced pair, probability arclength, finite maxima and field normalization in (1). |
| dependency | [C981 v1 independent model](Yin_C_G0981_v1.md#statement) | Common point, finite real weights, normalization, sharp constants and both uniform comparisons in (1). |
| dependency | [C933 v4 place weights](Yin_C_G0933_v4.md#weights) | Norms, extension degrees, product formula and both embeddings of a complex pair. |
| support | [C904 v287 disjoint factors](Yin_C_G0904_v287.md#pairing) | Comparison with both local contributions for monic divisors in (9). |
| dependency | [Hay59 centered formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), nonzero centers, multiplicities and integrable circle zeros. |
| dependency | [C904 v282 parameters](Yin_C_G0904_v282.md#parameters) | Height zero and torsion by bounded coefficients of powers. |
| support | [C904 v287 inverse pair](Yin_C_G0904_v287.md#inverse) | Comparison with the scalar shift, strictness and minimizers in (12)–(13). |
| dependency | [C981 v2 coupling](Yin_C_G0981_v2.md#statement) | All action and unit hypotheses, independence, uniform marginal, second moment and block means in (1)–(2). |
| dependency | [C980 v14 reversal](Yin_C_G0980_v14.md#height) | Exterior roots, constant term, reversal, degree and irreducible transitive mean in (1). |
| dependency | [C901 v98 conjugation](Yin_C_G0901_v98.md#mass) | Transport of a half containing a circle root to its inverse, applied here to counts. |
| review | [R2700](../audits/reviews/Yin_R_G2700_v1.md#finding) | Independent review of the full statement, both types of action, the coupling inputs and all conclusions including the disk quotient. |

## Current assessment

[Selected decision](#decision-weighted)
