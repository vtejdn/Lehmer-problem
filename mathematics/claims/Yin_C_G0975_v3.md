---
author: Yin
---

# Sparse initial presentations without a field degree bound

<a id="statement"></a>
## A uniform bound from one smaller circle

On 29 December 2026 UTC I investigated [complete inverse images](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [integral approximation by rounding](Yin_C_G0147_v319.md#local) and the [construction by traces](Yin_C_G0972_v3.md#statement) have arithmetic hypotheses on the input polynomials.
The [full circle result over arbitrary number fields](Yin_C_G0904_v284.md#statement) uses the first independent rows of a convolution matrix.
We use its translates on a smaller circle.
The shifts of the columns may exceed the required order of agreement.
We use a separate upper bound for each successive row index, then shorten a relation at its own first exponent.

Take a number field \(K\), polynomials \(U,V\in K[z]\) with \(U(0)\ne0\), an integer \(n\ge1\) and a real \(s\ge0\).
At a finite place \(v\) above the rational prime \(p\) use \(|p|_v=1/p\), weight \(w_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]\) and the coefficient maximum norm \(\|\cdot\|_v\).
Let \(\mathbb E_\sigma\) average the embeddings of \(K\) into \(\mathbb C\), and \(\nu\) denote probability arclength on the unit circle.
Use natural logarithms and the [joint height convention](Yin_C_G0904_v284.md#statement), retaining the original finite terms as the radius varies.
Write
\[
 \begin{split}
 C_v&=\max(\|U\|_v,\|V\|_v),\qquad \gamma=\sum_{v\ {\rm finite}}w_v\log C_v,\qquad r=e^{-s},\\
 L_\sigma&=\int\log\max\big(|U^\sigma(rz)|,|V^\sigma(rz)|\big)\,d\nu(z),\\
 H(s)&=\gamma+\mathbb E_\sigma L_\sigma,\qquad H=H(s)+(n-1)s .
 \end{split}
\]
The product formula applied to \(U(0)\) and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) give \(H(s)\ge0\).
For a nonzero list of coefficients, \(h_{\rm coeff}\) is the corresponding logarithmic projective height, using coefficient maxima also at infinity.

There are \(A,B\in K[z]\) of degrees less than \(n\), allowing \(B=0\), such that
\[
 \boxed{\quad A(0)=1,\qquad AV-BU\equiv0\bmod z^n,\qquad
 |\operatorname{supp}A|+|\operatorname{supp}B|\le N(H),\qquad
 h_{\rm coeff}(A,B)\le H N(H).\quad}                                  \tag{1}
\]
Use the [function \(N(H)\) in (3) of C904 v284](Yin_C_G0904_v284.md#statement), bounded by \(\exp(\exp(C(1+H)))\) for an absolute \(C\).
The estimate is independent of the degree of \(K\), and no coprimality or integrality is required.
If desired, all coefficients in (1) can be taken in the field generated over \(\mathbb Q\) by the first \(n\) Taylor coefficients of \(V/U\) starting with the constant term.

<a id="pivots"></a>
## Row indices before a proposed order of contact

For each embedding use the [analytic division in C904 v284](Yin_C_G0904_v284.md#rows) for \(U^\sigma(rz),V^\sigma(rz)\).
This gives a common analytic denominator \(O_\sigma\), nonvanishing in the open disk with \(O_\sigma(0)=e^{L_\sigma}\), for which the quotients have modulus at most one there.
The construction by Poisson majorization also works when \(V=0\), in which case (1) is immediate with \(B=0,\ A=1\).
Let \(w(i)\) be the mean over the embeddings of the sum of the two squared coefficient moduli at index \(i\) of these quotients.
This mass on the integers is zero at negative indices and has total at most two by Parseval on increasing radii.

Take the [common translates of C904 v284](Yin_C_G0904_v284.md#translates) for this mass and \(H\).
In particular, for \(\epsilon=e^{-16(H+2)}\) there are a nonempty finite \(S\subseteq\mathbb Z_{\ge0}\) and \(T\subseteq\mathbb Z\) with
\[
  2|S|\le N(H),\qquad |T|\le 3|S|/2,\qquad
                   \sum_{a\in S}w(i-a)\le\epsilon\quad(i\notin T).
\]
Make columns of the coefficient vectors of \(z^aU,z^aV\) for \(a\in S\).
Keep the columns in order of increasing shift, counting each shift twice, and write \(p=2|S|\), \(a_1\le\cdots\le a_p\) for this list.

Consider the possibility that every nontrivial combination of these columns, with least shift \(a\) among those actually used, has order less than \(a+n\).
In particular the columns would be independent.
Retain the rows in increasing order exactly when they increase rank, with indices \(i_1<\cdots<i_p\).
For \(1\le j\le p\), the first \(j\) columns would remain independent in rows of indices less than \(a_j+n\), since a relation there would have least shift at most \(a_j\).
This gives
\[
                            i_j\le a_j+n-1 .                          \tag{2}
\]
Write \(M\in K^\times\) for the determinant on the retained rows.

At an embedding replace the two polynomials by the two analytic quotients above, applying the shifts to these quotients.
The determinant on the same rows becomes
\[
          M'_\sigma=r^{\sum_j(i_j-a_j)}e^{-pL_\sigma}\sigma M .
\]
Indeed dilation acts by \(r^{i_j}\) on each retained row and \(r^{-a_j}\) on each column.
Division by \(O_\sigma\) scales the diagonal by \(e^{-L_\sigma}\), adding only combinations of earlier rows, themselves spanned by earlier retained rows.
At a finite place \(|M|_v\le C_v^p\), so the product formula and (2) give
\[
               \mathbb E_\sigma\log|M'_\sigma|\ge-pH .
\]
Every transformed row has mean squared norm at most two and at least \(p-|T|\ge p/4\) have mean squared norm at most \(\epsilon\).
The product of row norms bounds the absolute determinant.
Concavity of the logarithm therefore gives
\[
          \mathbb E_\sigma\log|M'_\sigma|
                    \le (p/8)\log\epsilon+(p/2)\log2<-pH ,
\]
a contradiction.

<a id="relation"></a>
## Preserving the constant term

There is accordingly a nontrivial combination of order at least \(a+n\) where \(a\) is the least shift used.
Remove \(z^a\) and drop all shifts at least \(n\) after subtraction of \(a\).
Keep only rows \(0,\ldots,n-1\).
The resulting matrix on the remaining columns has a relation involving at least one shift-zero column.
Any such relation involves the column of \(V\) with shift zero, since \(U(0)\ne0\).
Thus the unshifted \(V\) belongs to the span of the other columns on these rows.

Take a basis from the other columns and add the column of \(V\) with shift zero.
If the rank is zero then \(V\equiv0\bmod z^n\) and the trivial choice suffices.
Otherwise take the first rank-increasing rows as above, now \(q\ge1\) of them, and write \(M_I\) for the \(q\)-column determinants on those rows.
For any selected columns the indices of the rows are less than \(n\) and the shifts are nonnegative.
The same formula for the transformed minors holds since the row operations are common to all columns.
The transformed column norms are at most one by the disk bounds.
Thus
\[
          |\sigma M_I|\le e^{q(L_\sigma+(n-1)s)},\qquad
          |M_I|_v\le C_v^q .
\]
The signed minors give a relation by expansion with a repeated row.
The coefficient of the unshifted \(V\) is nonzero by the basis choice.
Normalize it to one, and group the columns to give \(AV-BU\).
The number of terms is at most \(q+1\le p\), and the height is at most \(qH\) by the displayed estimates and projective invariance.

Finally the relation with the chosen columns and this normalization is unique.
Multiplying the truncated columns by the invertible series \(1/U\bmod z^n\) gives only shifts of \(1\) and of \(V/U\) through degree \(n-1\).
Thus the normalized solution belongs to the field of the asserted Taylor coefficients by linear algebra.
It follows also that this field is generated by the coefficients of the single pair in (1), since \(A(0)=1\) gives the truncated series back by division.

## Assessment history

### Decision pivots

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:14 |
| status | proved |
| reason | I accept the bounds and the field assertion. Ordering the independent rows controls the cost of dilation even for shifts outside the desired segment, and choosing a basis after moving the first shift to zero keeps the denominator normalized. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C975 v3 statement](#statement) | All quantifiers, radius, heights, (1), degree independence, comparisons and choice of coefficient field. |
| argument | [C975 v3 pivots](#pivots) | Averaged mass, simultaneous shifts, prefix ranks, (2), dilation, division and the two determinant estimates. |
| argument | [C975 v3 relation](#relation) | Least shift, truncation, constant term, minors, counts, height, zero segment and equality of fields. |
| dependency | [C904 v284 statement](Yin_C_G0904_v284.md#statement) | Joint and projective heights in (1), number field scope and the exact function in (3). |
| dependency | [C904 v284 rows](Yin_C_G0904_v284.md#rows) | Analytic division for complex polynomials, squared sums and triangular action on minors. |
| dependency | [C904 v284 translates](Yin_C_G0904_v284.md#translates) | Common sets for the mean mass, sizes, exceptional rows and determinant bound. |
| dependency | [C147 v199 denominator](Yin_C_G0147_v199.md#separation) | Poisson majorization including circle zeros and the coefficient bound. |
| dependency | [C147 v203 shifts](Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass, termination and translation in (2). |
| dependency | [C904 v279 heights](Yin_C_G0904_v279.md#statement) | Formula (1) and projective convention only. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2), centered lower bound and boundary zeros. |
| dependency | [BGH21 U001](../audits/literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, integral prime orders and normalized local weights. |
| review | [R2645](../audits/reviews/Yin_R_G2645_v1.md#finding) | Isolated independent review of the simultaneous determinant bounds, selection of shifts, truncation and coefficient field. |

## Current assessment

[Selected decision](#decision-pivots)
