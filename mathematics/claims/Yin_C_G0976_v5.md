---
author: Yin
---

# Bounded joint height from many small lines without a field bound

<a id="statement"></a>
## Uniform control in the coordinates of one small line

On 29 December 2026 UTC I investigated [the number of small directions](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
We now impose neither an upper bound on the degrees of the coefficient fields nor a small height hypothesis on the targets.
The point is to use [the bound after deletion in C976 v4](Yin_C_G0976_v4.md#statement) with the fraction deleted chosen **after** the height at which to test the first disagreement.

Use coprime \(U,V\in K[z]\) over any number field with \(U(0)=1\) and \(V=z^b C\) for \(b\ge1,\ C(0)=1\).
Let \(y_0=0,y_1,\ldots,y_{n-1}\in K\) be distinct and set \(P_i=U-y_i V\).
Use \(w(P_i)\) for the [sum of the absolute logarithmic heights of all roots with multiplicity](Yin_C_G0975_v2.md#height).
Take the [joint height \(H(s)\) at depth \(s\ge0\)](Yin_C_G0975_v3.md#statement) of \(U,V\), with natural logarithms and the finite terms included.
There are absolute \(c>0,\ H_1>0,\ n_0\ge3\) such that
\[
           n\ge n_0,\qquad \max_i w(P_i)<c
                 \quad\Longrightarrow\quad H(0)\le H_1.             \tag{1}
\]
Consequently \(U/V\) has a presentation over \(K\) of absolutely bounded support size and projective coefficient height by [C904 v284, (2)–(3)](Yin_C_G0904_v284.md#statement).
Here the normalization \(y_0=0\) specifies which representative \(U\) of constant term one is used in the height.
Arbitrary translations \(U\mapsto U+tV\) need not have this bound, since the coefficient of order \(b\) of \(V\) is one and translations over the integers already give unbounded circle means for the fixed pair \(1,z\).

Suppose (1) fails.
Take a sequence with \(n\to\infty\), \(\max_i w(P_i)\to0\) and \(H(0)\to\infty\).
By [C976 v4, (1)](Yin_C_G0976_v4.md#statement), the absolute logarithmic heights satisfy \(\max_i h(y_i)=O(1)\), and the finite joint contribution \(\gamma\) tends to zero.
Use the finite place notation and the embedding averages of that result.
Let \(B_0\ge1\) be an absolute upper bound for the limit superior in (2) there for every fixed fraction \(0<\delta<1/4\).

<a id="loss"></a>
## A fixed fraction at every point

In the rest of the proof \(0<\delta<1/4\) is fixed when taking limits.
At an embedding and a point \(e^{-s}z,\ |z|=1\), write \(g=\max(|U|,|V|)\) in embedded notation and use the loss
\[
                  \mathcal L_i=\log\frac{g\max(1,|y_i|)}{|P_i|}.
\]
Let \(E\) consist of the \(k=\lceil\delta n\rceil\) indices of largest loss at each point, breaking ties by index.
Let \(\mathbb E\) average the embedding, the angle with probability arclength and the index from zero to \(n-1\).

By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), the mean logarithm of each \(P_i\) at depth \(s\) is at most that at depth zero.
Since its constant term is one, its finite contribution is nonnegative.
Therefore
\[
           H(s)\le \gamma+\max_i w(P_i)+\mathbb E\mathcal L_i .
\]
This simply drops the mean logarithm of \(\max(1,|y_i|)\).
By [the bound on the remaining distances](Yin_C_G0976_v4.md#deletions), the contribution outside \(E\) is at most \(B_0+o(1)\), uniformly over \(s\ge0\), since the projective target there can be taken as \((U,V)\) at each point.
For \(i=0\) the nonnegative loss \(\log(g/|U|)\) contributes at most \(H(s)/n\) even if kept on the whole circle, by \(U(0)=1\).
Thus
\[
  H(s)\le B_0+o(1)+H(s)/n+
                \mathbb E[\mathbf1_{E'}\mathcal L_i],
             \qquad E'=E\cap\{i\ne0\}.                               \tag{2}
\]
For large \(n\) the error is bounded by one and the conditional fraction of indices in \(E'\) is at most \(2\delta\) at every embedding and angle.

<a id="contact"></a>
## Dependence on a prescribed approximation

Take \(A,B\in K[z]\) with \(A(0)=1\) and \(AV-BU\ne0\).
Use \(J=\operatorname{ord}_0(AV-BU)\), \(l=|\Lambda|\) for \(\Lambda=\operatorname{supp} A\cup\operatorname{supp} B\), and \(H_0=h_{\rm coeff}(A,B)\).
Suppose \(J\ge1,\ L\ge\max(2,l)\) and \(j\le(1-1/L)J\) for \(j\in\Lambda\).
For \(0<s\le\min(1/b,1/J)\) put \(H_*=H(s/4)\).
We claim an absolute \(C_1\) along the sequence such that eventually, for all such choices,
\[
 H(s)\le C_1+C_1\delta\left[
        H_0+l\left(H_*+\log\frac{2L}{\delta}+\log\frac1{Js}\right)
                             \right].                              \tag{3}
\]
In particular \(C_1\) is independent of \(\delta\), though the starting index need not be.

We justify the use of the derivative and contact calculations here because the targets need not have vanishing average height.
On the list with \(i\ne0\) put \(Z_i=P_i/U,\ \partial=z\,d/dz\), and let
\[
             D_i=\max_{0\le j\le l}
                    \frac{|\partial^j Z_i|}{J^j|Z_i|}.
\]
The [event estimate (6) of C975 v4](Yin_C_G0975_v4.md#derivatives) applies with an absolute constant.
In fact the input to its annular calculation is now bounded by
\[
        2\left(1+\int\log g(e^{-s/4}z)\,d\nu(z)+\log(1+|y_i|)\right)
\]
since \(P_i(0)=1\).
Here \(\nu\) is probability arclength and \(g(z)\) denotes the same maximum as a function of its argument.
The average of this quantity is \(O(1+H_*)\) by the absolute height bound on the \(y_i\).
This is the only average input needed for the disk and tail estimates there.
The proportion of \(E'\) conditioned on \(i\ne0\) lies between \((k-1)/(n-1)\) and \(k/(n-1)\), hence is comparable to \(\delta\) eventually.
Accordingly
\[
  \mathbb E[\mathbf1_{E'}\log D_i]
      \ll l\delta\left(H_*+\log\frac{2l}{\delta}+\log\frac1{Js}\right).
\]
Here and below integrands restricted to \(E'\) are set to zero at \(i=0\).

Apply the [operator calculation (7)–(8) of C975 v4](Yin_C_G0975_v4.md#operator).
For
\[
 W=U^{l+1}J^{-l}\prod_{j\in\Lambda}(\partial-j)(AV/U),
      \qquad X=\log\frac{2^l L M_\sigma\,g^{l+1}}{|W|},
\]
where \(M_\sigma\) is the largest embedded coefficient modulus of \(A,B\), it gives
\[
 \mathcal L_i\le X_++\log D_i+\log^+(1/|y_i|),\qquad
 X_-\le\log2+\log D_i+\log^+(1/|y_i|)
\]
for \(i\ne0\), with nonnegative positive and negative parts.
The product formula at the first discrepancy gives
\[
          \mathbb E X\le H_0+(l+1)H(s)+l\log 2+(l+1)\log L+1
\]
independently of the targets.
The mean of \(\log^+(1/|y_i|)\) on the nonzero list is bounded by \(\max_i h(y_i)\) by the product formula.
Use the same derivative estimate on that whole list to get
\[
            \mathbb E X_+\ll H_0+l\left(H_*+\log(2L)+\log\frac1{Js}\right).
\]
Since \(X_+\) is independent of \(i\), its contribution on \(E'\) is at most \(2\delta\mathbb E X_+\).
We may pay the final \(\log^+(1/|y_i|)\) on the whole nonzero list once more at absolute cost.
Using (2), and moving \(H(s)/n\) to the left, proves (3).

If \(C_1 l\delta\le1/2\), iterate (3) at \(s/4^j\).
The remaining term is at most \(2^{-j}H(0)\) and tends to zero for the fixed input.
The geometric sum is at most two and the final logarithm at step \(j\) increases by \(j\log4\), so for an absolute \(C_2\ge1\)
\[
      H(s)\le C_2+C_2\delta\left[
             H_0+l\left(\log\frac{2L}{\delta}+\log\frac1{Js}\right)
                          \right].                                 \tag{4}
\]

<a id="threshold"></a>
## Choosing the height before the deletion fraction

Set \(T_*=C_2+2\).
Use the [initial presentation of C975 v3](Yin_C_G0975_v3.md#statement) with height parameter bounded by \(T_*+1\).
Let \(L\ge2\) be an absolute upper bound for both the number of terms in that presentation and its logarithmic projective coefficient height.
Now fix a single \(0<\delta<1/4\) so small that
\[
           C_1L\delta\le1/2,\qquad
           C_2\delta L\big(1+\log(2L^2/\delta)\big)\le1 .
\]
All preceding estimates are used with this fixed \(\delta\) from now on.

For \(A=1,\ B=0\) the order is \(J=b\), the support union is \(\{0\}\) and \(H_0=0\).
Thus (4) at \(s=1/b\) gives \(H(1/b)\le C_2+1<T_*\) eventually.
As \(H(0)\to\infty\), [continuity and monotonicity](Yin_C_G0975_v4.md#statement) give \(0<t<1/b\) with \(H(t)=T_*\).
Take \(d=\lfloor1/t\rfloor+1\).
Then \(H(t)+(d-1)t\le T_*+1\), so use the indicated initial presentation
\[
            A(0)=1,\qquad AV-BU\equiv0\bmod z^d,\qquad
                         \deg A,\deg B<d
\]
with both bounds \(L\), allowing a zero second entry.

Use [the truncation of C975 v5](Yin_C_G0975_v5.md#threshold).
Append \(d\) to the ordered union of the two supports and truncate both rows just before the right endpoint \(v\) of a gap of length at least \(d/L\).
This preserves \(A(0)=1\) and does not increase either bound.
If \(AV-BU\ne0\) after truncation, its order \(J\ge v\ge d/L\), and each retained exponent is at most \(v-d/L\le(1-1/L)J\).
Take \(s=\min(t,1/J)\).
Then \(Js\ge1/L\) since \(dt\ge1\).
By (4),
\[
             T_*=H(t)\le H(s)\le C_2+1<T_*,
\]
a contradiction.

Thus \(AV=BU\) exactly on the tail.
Since \(U,V\) are coprime, \(A=PU,\ B=PV\) for a nonzero polynomial \(P\) over \(K\).
The [product formula for the joint height](Yin_C_G0904_v284.md#lists) gives
\[
           H(0)\le H(0)+w(P)=T(A,B)\le H_0+\log L\le L+\log L ,
\]
where \(T\) uses the full circle.
Indeed the common multiplier contributes its log modulus at infinity and its log Gauss norm at finite places.
The upper bound follows from the term count and coefficient maxima.
This contradicts \(H(0)\to\infty\), proving (1).

## Assessment history

### Decision joint

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:43 |
| status | proved |
| reason | I accept the joint height bound with the indicated normalization. The bound after deletion is independent of the chosen fraction in the stated limit, so the support size at the prescribed height can be fixed first. The exact sparse presentation contradicts unbounded height. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v5 statement](#statement) | All quantifiers, normalization, (1), presentation, translations and sequence of counterexamples. |
| argument | [C976 v5 losses](#loss) | Radial means, uniform deletion, zero index, signs and (2). |
| argument | [C976 v5 contact](#contact) | Every admissible approximation and depth, nonzero list, derivative and operator estimates, (3) and iteration to (4). |
| argument | [C976 v5 threshold](#threshold) | Order of choices, first test, continuity, initial presentation, truncation and both contradictions. |
| dependency | [C976 v4 statement](Yin_C_G0976_v4.md#statement) | Sequence hypotheses, weights, maximum norm and the uniform constants in (1) and (2). |
| dependency | [C976 v4 finite terms](Yin_C_G0976_v4.md#finite) | Finite target bound, minor estimate and constant terms. |
| dependency | [C976 v4 triples](Yin_C_G0976_v4.md#triples) | Absolute constant and individual target bound in (6). |
| dependency | [C976 v4 averages](Yin_C_G0976_v4.md#averages) | Vanishing finite contribution and uniform target heights. |
| dependency | [C976 v4 deletions](Yin_C_G0976_v4.md#deletions) | Supremum at each embedding, ordering, positive part and fixed fraction limit. |
| dependency | [C975 v2 heights](Yin_C_G0975_v2.md#height) | Formula (2), constants, actual degree and multiplicities for fibers and the common multiplier. |
| dependency | [C975 v3 initial presentation](Yin_C_G0975_v3.md#statement) | Joint and coefficient heights, order, support and both uniform bounds in (1). |
| dependency | [C975 v4 statement](Yin_C_G0975_v4.md#statement) | Radial continuity and monotonicity, first order and separate smallness hypothesis for the earlier theorem. |
| dependency | [C975 v4 derivatives](Yin_C_G0975_v4.md#derivatives) | Boundary data, strip and disk estimates and arbitrary events in (6) under the modified mean bound. |
| dependency | [C975 v4 operator](Yin_C_G0975_v4.md#operator) | First coefficient, finite and infinite terms, substitutions and inverse target cost in (7) and (8). |
| dependency | [C975 v5 truncation](Yin_C_G0975_v5.md#threshold) | Gap construction, coefficient maxima, relative separation and depth only. |
| dependency | [C904 v284 statement](Yin_C_G0904_v284.md#statement) | Full circle normalization, (2) and (3) over the given number field. |
| dependency | [C904 v284 lists](Yin_C_G0904_v284.md#lists) | Common factor additivity and the upper bound from support and coefficient height. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, centered (1.2), circle zeros and the qualification on the theorem display. |
| dependency | [BGH21 U001](../audits/literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, local degree weights and height in any containing field. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, §1, root formula, constants, zero and height convention. |
| review | [R2652](../audits/reviews/Yin_R_G2652_v1.md#finding) | Isolated independent review of the loss bound, event estimates, order of choices, exact identity and coefficient field. |

## Current assessment

[Selected decision](#decision-joint)
