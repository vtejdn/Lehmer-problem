---
author: Yin
---

# A common divisor of degrees controls rational splitting of a reciprocal sum

<a id="origin"></a>
## Can the counts at separate radii obstruct every small factor?

I investigated the [moving exponents in S50](../strategies/Yin_S_G0050.md#tests) for Sheng Yin on 29 December 2026 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [counts for consecutive multiples](Yin_C_G0964_v5.md#counts) leave a possible proportion \(1/q\) in each group.
Here the same argument makes the proportion independent of the group for arbitrary exponents.
In particular it gives irreducibility after removal of all cyclotomic factors when the exponents are relatively prime as a set.
The result also applies to products of polynomials each of whose roots has the same absolute value greater than one.

<a id="statement"></a>
## Discrete proportions for every factor

Let \(A=\prod_{i=1}^u A_i\) be squarefree with \(u\ge1\) and each \(A_i\in\mathbb Z[X]\) monic of positive degree \(h_i\).
Assume the roots of \(A_i\) all have absolute value \(\rho_i>1\).
Different groups may have the same radius.
Put
\[
 H=\sum_i h_i,\quad g=\gcd_i h_i,\quad
 L=\log|A(0)|=\sum_i h_i\log\rho_i,\qquad A^*(X)=X^H A(1/X).
\]
Use the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(m\), so \(m(A)=L\).
For an integer \(D>H\) and either sign let
\[
                F(X)=X^{D-H}A(X)\pm A^*(X).
\]
There is an absolute constant \(C\) such that the following holds whenever
\[
                      D\ge C H^6(H+L)\log(2H).                         \tag{1}
\]
Every zero \(\beta\) of \(A\) has a unique closest zero \(\alpha_\beta\) of \(F\), at distance at most \(D^{-2}\).
These assignments are distinct.
These zeros give all the exterior roots, the inverse roots give all the interior roots, and the remaining roots lie on the circle.
All roots of \(F\) are simple.

For each monic integer divisor \(R\) of \(F\) of degree \(e\ge1\), let \(n_i\) count the \(\alpha_\beta\) in \(R\) for which \(A_i(\beta)=0\).
There is an integer \(t_R\in[0,g]\) with
\[
 \boxed{\quad n_i=\frac{t_R h_i}{g}\quad(1\le i\le u),\qquad
          \left|m(R)-\frac{t_R L}{g}\right|\le H D^{-2}.\quad}         \tag{2}
\]
In fact \(|n_i-e h_i/D|<1/(4H)\).
Exactly the products of cyclotomic factors have \(t_R=0\).
The positive values of \(t_R\) on the irreducible factors sum to \(g\), and each such factor is reciprocal.
Hence \(F\) has at most \(g\) noncyclotomic irreducible factors over \(\mathbb Q\).
For \(g=1\) it has precisely one, with logarithmic measure within \(H D^{-2}\) of \(L\).
More generally every positive measure divisor satisfies \(m(R)\ge L/(2g)\).

In particular, take distinct positive integers \(h_i\) and \(A_i=X^{h_i}-2\).
Then \(L=u\log2\), the radii are distinct and (1) follows from \(D\ge C' H^7\log(2H)\).
A sequence of positive factor measures tending to zero in this range requires \(g/u\to\infty\).
For example, the exponents \(q,2q,\ldots,(u-1)q,uq+1\) with \(u\ge2\) give just one noncyclotomic irreducible factor throughout this range.

<a id="separation"></a>
## Uniform control at the individual seed roots

All implied constants below are absolute.
Use \(K=H+L\).
We have
\[
             \log\rho_i\ge(\log2)/h_i,\qquad \rho_i\le e^L,           \tag{3}
\]
since \(|A_i(0)|\) is an integer greater than one.
For any two distinct roots of \(A\) the positive part of the logarithm of their distance is at most \(\log2\) plus the logarithms of their two absolute values.
Summing over unordered pairs costs \(O(HK)\).
The product of the distances squared is the absolute value of a nonzero integer discriminant.
Thus the sum of all negative parts, taken positively, is also \(O(HK)\).
In particular all distances exceed \(4\delta\) for \(\delta=\exp(-C_0 HK)\) with a large absolute \(C_0\).
For \(H=1\) the pair estimate is empty and the same choice works.

On the closed disk of radius \(\delta\) about \(\beta\) one has \(|z|\ge1+c/H\) for an absolute \(c>0\) by (3), and \(|z|\le2e^L\).
The product of the distances from \(z\) to any subset of the other roots has logarithm bounded in absolute value by \(O(HK)\).
Indeed each distance is between one half and twice the corresponding distance from \(\beta\).
Also
\[
                         \big|\log |A^*(z)|\big|\ll HK,
\]
because each factor \(1-\gamma z\), with \(A(\gamma)=0\), has modulus between \(c/H\) and \(1+2e^{2L}\).

On the boundary these bounds give \(\log |A(z)|\ge-O(HK)\) whereas \((D-H)\log|z|\gg D/H\).
For a sufficiently large constant in (1), the first term of \(F\) dominates the second on the boundary.
The [disk comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives one zero \(\alpha_\beta\) counted with multiplicity.
At that zero the equation of \(F\) and the bound on the product over all other roots give
\[
               |\alpha_\beta-\beta|\le\exp(O(HK)-c'D/H)
                                     \le D^{-2}                       \tag{4}
\]
for an absolute \(c'>0\).
The estimate \(D/H\gg HK+\log D\) with arbitrarily large constant follows by increasing \(C\) in (1), since \(D/\log D\) increases for \(D>3\).
Increasing \(C\) also makes (4) less than \(\delta/2\), which proves the unique closest zero assertion.

The quotient \(z^{D-H}A(z)/A^*(z)\) on the circle has modulus one and winding number \(D-2H\).
This follows from the factorization since \(A^*\) has \(H\) interior roots and \(A\) has none.
The derivative of its argument with respect to the angle is
\[
              D-H-\sum_{A(\beta)=0}
                     \frac{|\beta|^2-1}{|z-\beta|^2}.
\]
Indeed \(A^*(z)=\prod_{\beta}(1-\overline\beta z)\) and the displayed expression follows by logarithmic differentiation.
Each summand is bounded by \((|\beta|+1)/(|\beta|-1)\ll H\).
Thus the derivative is positive by (1), and the quotient takes either prescribed sign exactly \(D-2H\) times on one turn.
Since reversal of \(F\) gives \(\pm F\), the inverse exterior roots supply \(H\) further roots and this accounts for the entire degree.

<a id="means"></a>
## Mean of each factor on a selection of the circle roots

Write \(\gamma_1,\ldots,\gamma_v\) for the roots of \(R\) on the unit circle.
For \(a\ge1\) set \(S_a=\sum_l\gamma_l^a\) and put \(\theta=1-1/D\).
As in the [ordered pair estimate](Yin_C_G0964_v5.md#means),
\[
                \mathcal E=\sum_{a\ge1}\frac{\theta^a}{a}|S_a|^2
                         \ll e(\log D+K).                             \tag{5}
\]
Here is the bound with nonuniform radii.
The sum of the positive logarithms of all root moduli of \(F\) is at most \(L+HD^{-2}\) by (4).
Among the ordered pairs of distinct roots of \(R\), at most \(4eH\) pairs involve a root off the circle.
Their log distances sum to at most
\(4eH\log2+2e(L+HD^{-2})\)
by the triangle inequality.
The integral nonzero discriminant of \(R\) gives the opposite lower bound for the sum over distinct circle roots.
Expanding the logarithm in (5) gives \(-\sum_{l,j}\log|1-\theta\gamma_l\overline{\gamma_j}|\).
The diagonal costs \(v\log D\).
For the rest use \(|1-\theta z|\ge\sqrt\theta|1-z|\) on the circle, paying at most \(O(e^2/D)=O(e)\) in addition to the discriminant bound.

For each seed root \(\beta\), the power series for \(\log|1-\gamma_l/\beta|\) and Cauchy–Schwarz give
\[
 \left|\sum_l\log|\beta-\gamma_l|-v\log|\beta|\right|
 \le\sqrt{\mathcal E}
       \left(\sum_{a\ge1}\frac{(\theta|\beta|^2)^{-a}}{a}\right)^{1/2}
 \ll\sqrt{e(\log D+K)\log(2H)}.
\]
Indeed \(\theta|\beta|^2\ge1+c''/H\) for some \(c''>0\) by (1) and (3).
Summation over \(A_i\) gives this same error times \(h_i\) when the sum of \(\log|A_i|\) on the circle roots is replaced by \(v h_i\log\rho_i\).

<a id="counts"></a>
## Rounding all norms simultaneously

Take the [separate integer norms](Yin_C_G0964_v5.md#norms)
\[
                     V_i(R)=\prod_{R(\alpha)=0} A_i(\alpha).
\]
They are determinants of integral multiplication maps and divide the corresponding values for \(F\).
Interchanging the two sets of roots gives
\[
  1\le |V_i(R)|\le |V_i(F)|=\prod_{A_i(\beta)=0}|A^*(\beta)|
                         \le \exp(O(HK)).
\]
No root of \(A\) is a zero of \(A^*\), and the last bound follows by summing
\(\log2+\log|\beta|+\log|\gamma|\)
over those \(\beta\) and all the roots \(\gamma\) of \(A\).

At the selected exterior root near a zero of \(A_i\) the equation of \(F\) gives
\[
  \log|A_i(\alpha_\beta)|
    =-(D-H)\log|\alpha_\beta|+\log|A^*(\alpha_\beta)|
                       -\sum_{j\ne i}\log|A_j(\alpha_\beta)|
    =-D\log\rho_i+O(HK).
\]
Here (4) permits the replacement of the modulus, and the remaining products are bounded in both directions as in the [disk argument](#separation).
For a root near a zero of a different group, \(\log|A_i|\) is \(O(HK)\) by the same separation.
At an interior root this also holds since the distances to the seed roots are between \(c/H\) and \(1+e^L\).

Combining the estimates, with \(e-v\le2H\) and \(h_i\log\rho_i\le L\), gives
\[
 |e h_i-D n_i|\log\rho_i
       \ll H^2 K+h_i\sqrt{e(\log D+K)\log(2H)} .
\]
By (3) and \(e\le D\),
\[
 \left|n_i-\frac{e h_i}D\right|
       \ll\frac{H^3K}{D}
               +H^2\sqrt{\frac{(\log D+K)\log(2H)}{D}}<\frac1{4H}.   \tag{6}
\]
For the last inequality, both terms decrease with \(D\) in the range of interest.
At the lower endpoint in (1), \(\log D\ll\log C+K\), so the bound times \(H\) tends uniformly to zero as \(C\) increases.

The integer \(h_j n_i-h_i n_j\) has absolute value less than one by (6).
Thus the fractions \(n_i/h_i\) are identical, and their reduced denominator divides \(g\).
This gives the first part of (2).
Summation of the logarithms using (4) gives the second part.
When the proportion is positive the error \(HD^{-2}\) is at most \(L/(2g)\) since \(L\ge\log2\) and \(g\le H\).

<a id="consequences"></a>
## Counting the noncyclotomic factors

If the proportion is zero, every root is on the circle by the constant term of modulus one.
The monic integer polynomials made by raising all the roots to a common positive power have bounded coefficients by their degree and hence range over a finite set.
Each root has only finitely many powers and is a root of unity.
The converse is immediate.
If the proportion is positive, (6) gives \(e\ge3D/(4H)>2H\) by using an index with \(n_i\ge1\).
Thus \(R\) has a root on the unit circle.
For irreducible \(R\) of positive measure, its conjugate inverse pair there forces \(R\) to agree up to sign with its reversal.
Since \(R(1)\ne0\), the sign is positive.
Finally summing \(n_i\) over all irreducible factors gives \(h_i\) at each group, so the integers \(t_R\) sum to \(g\).
This proves all the assertions.

## Assessment history

### Decision proportions

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:20 |
| status | proved |
| reason | I accept the proof since the discriminant estimate controls separate products even at coincident radii, and the final bound is uniform enough to round all the proportions at once. The result restricts the possible fractions without asserting their attainability. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Exponents beyond consecutive multiples and the possibility of further splitting. |
| statement | [Common proportion](#statement) | All squarefree products of the stated groups, either sign, the degree threshold, counts, factor bounds and applications to arbitrary distinct exponents. |
| argument | [Locations](#separation) | Uniform disk and product estimates, nearest roots and the count on the circle. |
| argument | [Power sums](#means) | Discriminant of a divisor, dependence on the logarithm of the degree and the error for each group. |
| argument | [Rounding](#counts) | Integral norms for all groups and simultaneous rounding of the cross products. |
| argument | [Consequences](#consequences) | Torsion, reciprocity and number of irreducible factors. |
| support | [Consecutive multiples](Yin_C_G0964_v5.md#counts) | The previous scale and possible fraction. |
| support | [Earlier mean](Yin_C_G0964_v5.md#means) | Adaptation to the sum of exterior logarithms. |
| support | [Earlier norms](Yin_C_G0964_v5.md#norms) | Taking separate determinants for each group. |
| dependency | [Root product](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure. |
| dependency | [Disk comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Rouché's theorem with multiplicities. |
| review | [R2565](../audits/reviews/Yin_R_G2565_v1.md#finding) | Isolated independent review of the degree threshold, both signs, all choices of groups and every divisor. |

## Current assessment

[Selected decision](#decision-proportions)
