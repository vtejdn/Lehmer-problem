---
author: Yin
---

# Coefficient agreement at both ends of a strict record partition

On 29 December 2026 UTC I continued [the study of complete inverse images](../strategies/Yin_S_G0057.md#fibers) in draft D184 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I use the [record partitions](Yin_C_G0977_v1.md#statement) and the [equal degree argument](Yin_C_G0977_v1.md#degrees) in C977 v1.
The aim is to bound the lengths of the common parts of the coefficient lists without assuming that each row is reciprocal.

<a id="statement"></a>
## The first discrepancies

Along any sequence of strict records \(P\) of positive logarithmic measures tending to zero, take a nontrivial partition as above into \(n\ge3\) rows \(F_i\).
Thus the monic rows span a pencil, all their degrees equal \(m=d/n\) with \(d=\deg P\), and their constant terms \(\alpha_i\) are roots of unity.
Write \(F_i^\vee(z)=z^mF_i(1/z)\).
For every \(i\ne j\) put
\[
           p=\operatorname{ord}_0(F_i/\alpha_i-F_j/\alpha_j),
           \qquad
           q=\operatorname{ord}_0(F_i^\vee-F_j^\vee).
\]
These integers are independent of the pair, since the nonzero differences belong to the respective one-dimensional kernels of evaluation at zero in the original and reversed pencils.
The \(\alpha_i\) are either all equal or all distinct, since the constant term is affine on the affine line of monic rows.

On a tail of the sequence, uniformly over the partitions,
\[
 \boxed{\qquad p=q,\qquad
      \begin{cases}
          4p\le m & \text{if the constants are equal},\\
          m-3p\to+\infty & \text{if the constants are distinct}.
      \end{cases}\qquad}                                             \tag{1}
\]
The limit is taken along the distinct constant case.
The bounds do not require the partition to minimize \(m\).

To see \(p=q\), compare the series \(f=\alpha_j F_i/(\alpha_i F_j)\) and \(g=F_i^\vee/F_j^\vee\), both integral with constant term one.
Here integrality of coefficients means algebraic integrality.
At each embedding \(\sigma\), the two series \(f^\sigma\) and \(\overline{g^\sigma}\) agree through order \(\min(p,q)-1\).
If \(p\ne q\), their difference at the next order is, up to sign and conjugation, the image of the same nonzero algebraic integer at every embedding.
By [the estimate (5)](Yin_C_G0977_v1.md#degrees) its modulus is at most \(4\sinh m(P)<1\), contradicting the integer norm.
For this use of (5), the monic polynomial formed from the roots of \(F_i^\sigma\) and the reflections of the roots of \(F_j^\sigma\) has logarithmic measure at most \(m(P)\), irrespective of the degrees.

<a id="count"></a>
## Counting products inside a space of bounded dimension

Let \(V\subset\overline{\mathbb Q}[z]\) be of dimension \(r\ge1\), consisting of polynomials of degree at most \(m\).
For a fixed monic squarefree \(P\) of degree \(nm\), the number of ordered factorizations of \(P\) into \(n\) monic degree \(m\) members of \(V\) is at most
\[
                            n^{n(r-1)}.                             \tag{2}
\]
Indeed if the monic slice is nonempty, its \(n\)-fold product is an affine space of dimension \(n(r-1)\).
For each root of \(P\) at least one of the \(n\) entries must vanish there.
These conditions suffice, by the degree count.
Whenever a condition is not automatic on the current affine space, impose each of its \(n\) alternatives separately.
Each nonempty branch is a proper affine subspace, of strictly smaller dimension.
When all conditions hold throughout a remaining nonempty affine space, it is a single point, since a squarefree polynomial has only finitely many ordered monic factorizations.
Counting the branches proves (2).

Let \(r\) be the dimension of the span of all Galois conjugates of all the rows in a given nontrivial partition.
Then \(r\to\infty\), since [the number of rows stays bounded while the pencil orbit grows](Yin_C_G0977_v1.md#limits), and each image of the pencil comes from a factorization counted by (2).

<a id="ends"></a>
## Recovering coefficients in the overlapping ranges

Write \(U=P^{1/n}\) for the rational formal series at zero of constant term one, and \(u_h=[z^h]U\).
Averaging the normalized rows and expanding their product about their average gives
\[
        \frac1n\sum_i F_i/\alpha_i=U+O(z^{2p}),\qquad
        \frac1n\sum_i F_i^\vee=U+O(z^{2p}).                          \tag{3}
\]
Indeed each difference from the corresponding average has order at least \(p\), and the linear terms cancel.
Both products are \(P\), since \(\prod_i\alpha_i=1\) and \(P\) is reciprocal.
The same formulas apply to every conjugate partition.

If all constants are equal, the unnormalized average \(A=n^{-1}\sum_i F_i\) agrees with \(\alpha_1 U\) below order \(2p\), and its reversal agrees with \(U\) there.
If \(4p>m\), these ranges cover all coefficients.
Thus \(A\) is defined over \(\mathbb Q(\alpha_1)\), of degree at most \(n\) since \(\alpha_1^n=1\).
The [common direction bound below](#common) would bound the whole pencil orbit, which proves the first inequality of (1).

Suppose now that all constants are distinct.
Write
\[
      F_i=A+\alpha_i B,\qquad
      A(0)=0,\quad B(0)=1,\quad [z^m]A=1,\quad [z^m]B=0.
\]
Indeed the differences divided by the differences of constant terms coincide, since they belong to the same one-dimensional subspace and have constant term one after division.
From the two orders of disagreement, \(A\) vanishes through degree \(p-1\) and \(B\) has degree \(m-p\).
With \(s=n^{-1}\sum\alpha_i\), the two equations in (3) give
\[
  B_h+\bar s A_h=u_h \quad(h<2p),\qquad
  A_h+sB_h=u_{m-h}\quad(h>m-2p)
\]
where the subscripts on \(A,B\) denote coefficients in degrees \(0\le h\le m\).
Here \(\bar s=n^{-1}\sum\alpha_i^{-1}\) and \(|s|<1\) by distinctness.
Both statements apply at every embedding with its own mean.

Below \(p\) we have \((A_h,B_h)=(0,u_h)\), and above \(m-p\) we have \((A_h,B_h)=(u_{m-h},0)\).
On the remaining interval \(p\le h\le m-p\), both displayed linear equations hold except possibly in \(2\max(0,m-3p+1)\) positions.
Where both hold, the coefficient vectors are linear combinations of the two fixed lists \((u_h)\) and \((u_{m-h})\) on this range, since the determinant is nonzero.
Restricting each list to its indicated positions and adjoining the individual monomials at the exceptional positions gives
\[
                  r\le4+2\max(0,m-3p+1).
\]
Since \(r\to\infty\), this proves the second assertion of (1).

<a id="common"></a>
## Boundedly many partitions through a common direction

Fix \(P,n,m\) as above, and let \(J\ne0\) be any polynomial of degree at most \(m\).
The number of nontrivial partitions with these parameters whose pencils contain \(J\) is bounded by an absolute constant, even without the minimality assumption in [the disjointness argument](Yin_C_G0977_v1.md#disjoint).

Use \(N\) as an absolute upper bound on the number of rows of any nontrivial partition in [the preceding reduction](Yin_C_G0977_v1.md#limits).
To each such pencil attach the map \(R\) given by a ratio of two basis rows.
The same nonconstant function \(P/J^n\) belongs to \(k(R)\), with \(k=\overline{\mathbb Q}\).
It has degree \(n\) as a function of \(R\), or \(n-1\) if \(J\) is itself a row up to scale, by cancellation of at most one linear factor.
Hence adjoining the maps successively, starting with the field of the first map, increases field degree by a factor at most \(n\) at each step.

At each stage use [the parameter argument](Yin_C_G0977_v1.md#parameter) for the previous generator and the new map.
The resulting field \(k(H)\) contains all the maps used so far.
If its degree over the first map field is \(e\), then each map factors through \(H\) with outer degree \(e\).
Thus the [pullback of the rows](Yin_C_G0977_v1.md#refine) gives a common refinement into \(ne\) rows of degree \(m/e\).
In this case there is no fiber at infinity to discard because all original rows have the full degree.
Indeed the preimages in the \(H\)-line of the chosen row values are simple, as the original fibers are simple.
Each resulting \(H\)-fiber lies inside one row of every earlier partition.

At the first stage the number of refined rows is \(n\le N\).
From any stage with at most \(N\) rows the next has at most \(N^2\) by the field degree bound.
Since \(d>2N^2\) eventually, this cannot be a singleton or inverse pair partition.
It therefore has at most \(N\) rows.
Induction over the finite family gives a common refinement with at most \(N\) rows, hence at most \(N^N\) groupings.
This proves the bound.

<a id="reflection"></a>
## Many unit-circle roots and the field of the rows

Suppose now that \(m\) is minimal among nontrivial partitions of \(P\).
Let \(D_0\) be the number of roots of \(P\) on the unit circle.
Assume
\[
           D_0>m(1+\sqrt{n-1}),
           \qquad
           D_0>d-2m\ \text{if all constants are equal}.              \tag{4}
\]
Then every row of every conjugate partition is [self-inversive](../audits/literature/Sch75/Yin_U001.md#sch75-self-inversive), meaning that its roots are stable under \(\rho(z)=1/\bar z\).
In particular, for a root \(\gamma\) of \(P\), the largest subfield \(E\subset\mathbb Q(\gamma)\) that is totally real or CM satisfies
\[
             n\mid[E:\mathbb Q],\qquad [E:\mathbb Q]\to\infty .
\]
Each row is a union of entire fibers of the restriction of embeddings from \(\mathbb Q(\gamma)\) to \(E\).
If all constants are distinct, then \(E\) must be CM.

Indeed, reflect a conjugate partition by \(\rho\).
The reflected sets still partition the roots of \(P\), and their monic polynomials span a pencil by conjugate reversal in degree \(m\).
If this is a different pencil, let \(x_{ij}\) be the number of roots in row \(i\) also in the reflection of row \(j\), divided by \(m\).
By [the intersection estimate](Yin_C_G0977_v1.md#overlap), \(\sum x_{ij}^2\le2\).
The row and column sums are one, so \(\sum(x_{ij}-1/n)^2\le1\).
Every unit-circle root contributes to a diagonal entry.
Cauchy–Schwarz against the matrix \((\delta_{ij}-1/n)\) gives
\[
          D_0/m\le\sum_i x_{ii}\le 1+\sqrt{n-1},
\]
contrary to (4).
Thus reflection preserves the partition.
The monic reflected polynomial has the original constant term because that term is a root of unity.
When these terms are distinct the reflection consequently fixes every row.
When all are equal a swapped pair of rows would contain \(2m\) roots outside the circle, again excluded by (4).

Let \(L\) be the splitting field, \(G=\operatorname{Gal}(L/\mathbb Q)\), and \(c\) ordinary complex conjugation on \(L\).
For a conjugate row \(F\) with constant term \(\alpha\), self-inversiveness says \(cF=F^\vee/\alpha\).
This holds for every \(gF\) as well, so \(cgF=gcF\).
Consequently the normal subgroup
\[
                 U=\langle gcg^{-1}c:g\in G\rangle
\]
fixes every row coefficient.
It is normal since a conjugate of a displayed generator is the product of two conjugates of \(c\), hence a product of one generator and the inverse of another.

The field \(L^U\) is Galois and complex conjugation is central on it.
Every subfield is therefore stable under conjugation, and its embeddings intertwine this involution with ordinary complex conjugation.
Such a field is totally real if the involution is trivial and otherwise a totally imaginary quadratic extension of its totally real fixed field.
Conversely on every totally real or CM subfield of \(L\), each conjugate of \(c\) acts by the same canonical involution, so \(U\) acts trivially.
This uses the [compatibility of conjugation with embeddings](Yin_C_G0345_v612.md#compatibility).
Thus \(E=\mathbb Q(\gamma)\cap L^U\) is the stated largest subfield.

By Galois correspondence the subgroup for \(E\) is \(U G_\gamma\) with \(G_\gamma\) the stabilizer of \(\gamma\).
Since \(U\) is normal, the fibers of restriction of embeddings are the \(U\)-orbits on roots.
Hence each row is a union of these fibers, of common size \(d/[E:\mathbb Q]\).
This proves divisibility, and a bounded degree for \(E\) would give only boundedly many conjugate partitions by grouping these fibers.
Finally the [products of the canonical sets of roots](Yin_C_G0977_v1.md#statement) are conjugate roots of unity and the one containing \(\gamma\) has product in \(\mathbb Q(\gamma)\), since the stabilizer of \(\gamma\) preserves the set.
If \(E\) were totally real, this root of unity would be \(1\) or \(-1\), since a field generated by a nonreal root of unity is CM.
All the canonical products would then be equal, making the row constants equal.

<a id="limit"></a>
## What the first-coefficient method leaves open

For distinct constants the equal-degree comparison does not fix the coefficients as in the unequal-degree case.
Using \(F_i=A+\alpha_i B\) and fixing \(j\), write \(f_i=\alpha_jF_i/(\alpha_i F_j)\), \(g_i=F_i^\vee/F_j^\vee\) and \(B^*=z^m B(1/z)\).
Then
\[
 f_i-1=(\alpha_i^{-1}-\alpha_j^{-1})\,\frac{\alpha_j A}{F_j},
 \qquad
 g_i-1=(\alpha_i-\alpha_j)\,\frac{B^*}{F_j^\vee}.
\]
After conjugating the second series the scalar factors agree at every embedding.
Thus subtracting the first discrepancies with these factors removed gives no second equation for the remaining coefficients.
The argument establishes (1) and the restriction under (4), leaving open equal-degree partitions of growing coefficient span and bounded row count.

## Assessment history

### Decision ends

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:15 |
| status | proved |
| reason | I accept the bounds at the two ends of the rows, the counting and common-direction arguments and the consequence of many roots on the circle. The minimizing hypothesis is needed for the latter use of the intersection estimate. The order and dimension arguments apply without minimality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C977 v2 statement](#statement) | Both cases of (1), counting, common directions and the additional field restrictions under (4), with their respective hypotheses. |
| argument | [Counting](#count) | General affine bound (2) and divergence of the span dimension. |
| argument | [Coefficient ranges](#ends) | Both products in (3), coverage, exceptional indices, uniform span and both conclusions of (1). |
| argument | [Common direction](#common) | Cancellation, successive field degrees, simultaneous refinement and the uniform grouping bound. |
| argument | [Reflection](#reflection) | Both strict thresholds in (4), all conjugate rows, maximal field, fibers, divisibility, divergence and the CM consequence. |
| argument | [Method limit](#limit) | Both scalar identities, conjugation and the limitation of subtraction. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, degree growth, unit and reciprocal hypotheses. |
| dependency | [C977 v1 statement](Yin_C_G0977_v1.md#statement) | Partition definition, classification, transitive canonical sets and their torsion products. |
| dependency | [Local argument](Yin_C_G0977_v1.md#local) | Common-root test and the distinction between trivial and nontrivial partitions. |
| dependency | [Bounds and orbits](Yin_C_G0977_v1.md#limits) | Absolute row bound, stabilizer and uniform divergence of pencil orbits. |
| dependency | [Minimum degree](Yin_C_G0977_v1.md#minimal) | Scope of the two-pencil comparison and homogeneous maps. |
| dependency | [Parameter](Yin_C_G0977_v1.md#parameter) | Rational degree formula and generation from two nonconstant maps of possibly different degrees. |
| dependency | [Refinement](Yin_C_G0977_v1.md#refine) | Factoring through a generator and preserving multiplicities before any minimality argument. |
| support | [Disjointness](Yin_C_G0977_v1.md#disjoint) | Comparison with the common function for minimizing pencils only. |
| dependency | [Intersection bound](Yin_C_G0977_v1.md#overlap) | Normalized square sum for distinct minimizing pencils with no degree deficit. |
| dependency | [Equal degrees](Yin_C_G0977_v1.md#degrees) | Equal degree conclusion, (5) for any two rows and comparison with the unequal-degree induction. |
| support | [Reciprocal prefix](Yin_C_G0977_v1.md#prefix) | Comparison with the earlier reciprocal averaging argument. |
| dependency | [Conjugation](Yin_C_G0345_v612.md#compatibility) | Intertwining of canonical conjugation with embeddings of totally real or CM fields. |
| support | [Sch75](../audits/literature/Sch75/Yin_U001.md#sch75-self-inversive) | Actual degree, coefficient conjugation and reflection of roots for the definition only. |
| support | [Sch75 inspection](../audits/literature/Sch75/Yin_U001.md#sch75-u001) | Identification of the published 1975 Addendum and printed p. 329. |
| support | [Mil22 subfields](../audits/literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 for attribution of the field calculation. |
| dependency | [Mil22 splitting fields](../audits/literature/Mil22/readme.md#finite-splitting-field) | Characteristic zero, fixed fields and conjugate orbits. |
| review | [R2659](../audits/reviews/Yin_R_G2659_v1.md#finding) | Isolated independent review of the entire result, limits of the method and direct inputs. |

## Current assessment

[Selected decision](#decision-ends)
