---
author: Yin
---

# Partitions of a strict record into complete fibers over arbitrary fields

On 29 December 2026 UTC I investigated [the number of directions](../strategies/Yin_S_G0057.md#fibers) in draft D183 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is which pencils can account for the roots of a small record without any additional factors.
Each row of a nontrivial partition is a union of canonical sets of roots.
I compare two such partitions of least possible maximum row size and show independently that the [relative norms force all rows to have equal size](#degrees).
The issue that remains is the existence of many different pencils on the same record as the number of canonical sets tends to infinity.

<a id="statement"></a>
## Reduction to whole blocks or oriented halves

Consider any sequence of [strict degree records](Yin_C_G0933_v35.md#records) \(P\) with \(m(P)=\log M(P)>0\) tending to zero.
All assertions about these records apply on a tail, uniformly in the choices of partitions.
Write \(d=\deg P\), and partition its roots into \(n\ge3\) nonempty sets \(S_i\) such that the monic polynomials
\[
             F_i(z)=\prod_{\alpha\in S_i}(z-\alpha)
\]
span a space \(W\) of dimension two over \(k=\overline{\mathbb Q}\).
This rank condition is unchanged over any larger field.
Call these polynomials the rows, and write \(m=\max_i\deg F_i\).
The leading coefficient in degree \(m\) has a one-dimensional kernel on \(W\), so at most one row has smaller degree and \(n=\lceil d/m\rceil\).

The record is irreducible, reciprocal and a unit polynomial with [distinct powers of its roots](Yin_C_G0901_v163.md#rows), and \(d\to\infty\).
Use the [canonical blocks of inverse pairs](Yin_C_G0345_v270.md#statement), numbering \(u\ll(\log(3d))^{212}\) with \(b=d/(2u)\) pairs in each.
In the [independent inversion case](Yin_C_G0345_v274.md#statement) take the full set of roots over each block.
In the oriented case take the two canonical halves over each block separately.
Call the resulting sets \(B_1,\ldots,B_t\), of common size \(L\), so \((t,L)=(u,2b)\) or \((2u,b)\), respectively.
The Galois group \(G\) of the splitting field acts transitively on these sets.

Exactly one of the following holds.

1. The rows are all singletons.
2. The rows are all inverse pairs.
3. Each row is a union of sets \(B_j\), and \(m\ge L\).

Call the third possibility nontrivial.
The first two occur for every such record, with spaces spanned by \(1,z\) and by \(1+z^2,z\), respectively.
In the third case each row has constant term a root of unity.
Indeed full inverse pairs have product one, and [the norm of an oriented half](Yin_C_G0345_v274.md#fields) is a unit of degree at most \(2u<d\) and logarithmic measure at most \(m(P)\).
By strict minimality its measure vanishes, so it is torsion by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001).

<a id="local"></a>
## Comparing relations under a permutation of small support

Let \(g\in G\) move at most \(s\) roots.
If \(m>s\), it fixes every row setwise.
Indeed, pick \(i\) of size \(m\) and any other two indices \(j,\ell\).
There is a relation
\[
              a_i F_i+a_j F_j+a_\ell F_\ell=0
\]
with nonzero coefficients in the splitting field, by pairwise coprimality and linear algebra.
Put \(r_v=|S_v\setminus gS_v|\) and \(H_v=g(F_v)/F_v\).
Each \(H_v\) has a monic numerator and denominator of degree \(r_v\) after cancellation, and \(\sum_v r_v\le s\).

At the \(m-r_i\) common roots of \(F_i\) and \(g(F_i)\), both \(H_j\) and \(H_\ell\) are regular and nonzero.
Comparing the original and transformed relations there gives
\[
        \frac{H_j}{H_\ell}=\frac{a_j g(a_\ell)}{a_\ell g(a_j)}.
\]
The degrees of the numerator and denominator on the left are at most \(r_j+r_\ell<m-r_i\).
The identity therefore holds everywhere, with constant one by evaluation at infinity.
In reduced form the possible poles of \(H_j\) and \(H_\ell\) are disjoint, so both are identically one.
The displayed equality of coefficients now makes \(g(F_i)\) proportional to \(F_i\) by the two relations, hence equal by monicity.
Varying the two other indices proves the assertion.

The [supported lifts](Yin_C_G0345_v274.md#cycles) of three-cycles move at most six roots.
In the independent case include also the double flips, moving four roots, to make the action transitive on all roots over each block.
In the oriented case the supported three-cycles already act transitively on each half.
These are the local actions used in [the orbit calculation](Yin_C_G0901_v159.md#orbits).
Thus \(m>6\) gives the third possibility.

Suppose \(m\le6\), \(d>42\) and \(b\ge9\).
Each of the same permutations leaves at least two rows untouched since \(n\ge8\).
Those rows span \(W\), so the permutation preserves \(W\).
A transformed row meeting any original row in a root must coincide with it, since independent lines of \(W\) cannot share a root.
Consequently these permutations preserve the partition.
A row containing two roots from different inverse pairs would admit a supported three-cycle fixing one root but sending the other's pair to a label absent from the row.
Indeed choose two absent labels in the block of the moving pair, possible for \(b\ge9\).
This is a contradiction.
If some row has degree two then there are at least two such rows, both inverse pairs.
Their span contains no monic linear polynomial with nonzero constant term.
This proves the classification.

<a id="limits"></a>
## The number of rows and the field of the pencil

In the nontrivial case one has \(n\le t\).
In fact \(n\) is absolutely bounded by [C976 v7](Yin_C_G0976_v7.md#statement).
Two distinct rows are coprime and define the pencil over a number field.
The sum of the [heights of these \(n\) lines](Yin_C_G0975_v2.md#height) is \(m(P)\) by the [primitive height formula](Yin_C_G0972_v7.md#inputs).
For \(n\) at least the absolute threshold of C976 v7, the mean height \(m(P)/n\) is eventually below its required bound.
The ordinary space with no common zero at the origin must then be spanned by \(1+\xi z^{2a},z^a\) for \(a>0\).
Indeed the least exponent in the union of the supports is zero, and one can reverse the sign of the exponent in the Laurent description by interchanging the ends and rescaling.
The product of the rows would belong to \(k[z^a]\), forcing \(a=1\) by distinct powers.
This contradicts \(m\ge L>2\).

The orbit size \(|GW|\) must tend to infinity along any sequence of nontrivial partitions.
Otherwise on a subsequence a reduced row echelon basis of \(W\) is defined over a field of bounded degree, since the stabilizer of \(W\) fixes this unique basis.
Then [C976 v2](Yin_C_G0976_v2.md#records) allows only the two trivial spaces.
In particular \(t\to\infty\), since the kernel of the action on the \(B_j\) fixes all rows.
The stabilizer of \(W\) is exactly the group preserving its unordered partition, by the common-root argument above.

<a id="minimal"></a>
## Two different pencils of least nontrivial degree

Whenever there is a nontrivial partition, minimize \(m\) among all such partitions of the given \(P\).
The number \(n=\lceil d/m\rceil\) is then the same for every minimizing partition.
Homogenize every row to degree \(m\) using coordinates \([X:Y]\) with \(z=X/Y\).
The product of the resulting binary forms is
\[
           P_h(X,Y)=Y^{nm}P(X/Y).
\]
Its finite roots are simple, and the extra multiplicity \(q=nm-d\) at infinity lies in just the one short row if \(q>0\).
A basis of each homogeneous pencil defines a rational map from the projective line to itself, of degree \(m\) and with no base point, including at infinity.
The rows are its complete fibers over \(n\) distinct values.

Let \(R,S\) be maps from two different minimizing pencils.
Then
\[
 \boxed{\quad k(R,S)=k(z)
         \quad\text{or}\quad k(R,S)=k(z+z^{-1}).\quad}              \tag{1}
\]
The second alternative holds precisely when every row of both partitions is a union of inverse pairs.
In either case
\[
            e=[k(R,S):k(R)]=[k(R,S):k(S)]\ge m/2.                 \tag{2}
\]
In particular there is no nonzero polynomial relation of degree less than \(m/2\) in one of the variables, of arbitrary degree in the other.

<a id="parameter"></a>
### A parameter for the common refinement

For the underlying field facts see [Milne, Fields and Galois Theory, Kea Books, 2022](../audits/literature/Mil22/readme.md#editions), [Theorem 9.19 and Lemma 9.24](../audits/literature/Mil22/readme.md#subfield), printed pp. 153–155, PDF pp. 163–165.
I checked the statements there for attribution to Lüroth's theorem and the rational function degree formula, without auditing the book's proof.
Here is a direct proof in the required case.

For a nonconstant \(f=A/B\in k(z)\) in lowest terms, \([k(z):k(f)]\) is the degree of \(f\).
Indeed \(A(T)-ZB(T)\) is irreducible in \(k[T,Z]\) by coprimality and linearity in \(Z\), hence irreducible over \(k(Z)\) by Gauss's lemma.
Substitute the transcendental element \(f(z)\) for \(Z\).

Put \(E=k(R,S)\), \(s=[k(z):E]\).
For each of \(R,S\) form the polynomial
\[
                A(T)B(z)-B(T)A(z)
\]
using its own reduced presentation.
Take their gcd \(D(T,z)\) in \(k[T,z]\).
Neither polynomial has a factor in just one variable by coprimality and independence of the two coefficients \(A,B\) as polynomials.
By symmetry the two degrees of \(D\) coincide.
Over \(k(z)\) its roots in \(T\) are the simultaneous solutions of \(R(T)=R(z)\) and \(S(T)=S(z)\).
These are precisely the images of \(z\) under \(E\)-embeddings of \(k(z)\) into an algebraic closure, since each solution is transcendental over \(k\) and the substitution fixes both generators.
All are simple by separability of the minimal polynomial over \(k(R)\) just computed.
Thus \(D\), made monic in \(T\), is the minimal polynomial over \(E\) of \(z\), and both degrees equal \(s\).
Some coefficient \(H(z)\) of the monic polynomial is nonconstant since \(z\) is transcendental.
It lies in \(E\) and has degree at most \(s\) as a ratio of two polynomial coefficients of \(D\).
The degree formula and tower law force \(E=k(H)\) and \(\deg H=s\).

<a id="refine"></a>
### Pulling back the rows

Write \(R=R_0(H)\) and \(S=S_0(H)\), where the outer maps have degree \(e=m/s\) by the tower law.
If \(s=m\) then both outer maps have degree one and the two pencils coincide, since two reduced presentations of the same map differ only by a scalar.
Thus \(s<m\).
Every row of either partition factors into fibers of \(H\), by factoring the corresponding homogeneous binary form of degree \(e\) on the intermediate projective line.
In fact substituting the two forms for \(H\) in the two forms of an outer map introduces no base point, so these factorizations preserve all multiplicities.

Take the complete \(H\)-fibers in the first factorization and discard any fiber supported only at infinity.
Each remaining fiber occurs just once and has only simple finite roots, because the finite roots of \(P_h\) are simple.
Its finite roots belong to one row of each partition, as both maps factor through \(H\).
There are at least \(n\) remaining fibers, since each original row has a finite root.
At most one of the remaining fibers contains infinity.
Their finite root polynomials therefore form a partition of the required kind with maximum degree \(s\).
By minimality it must be one of the two trivial partitions.
Its map \(H\) is a fractional linear change of \(z\) or \(z+z^{-1}\), proving (1) and (2).
If both original partitions are unions of inverse pairs then all row degrees coincide, by monicity and constant term one, and their ratios are invariant under inversion.
Thus \(E\ne k(z)\) in this case.
The converse follows from the factorization through \(z+z^{-1}\).

<a id="disjoint"></a>
## No shared direction and no shared proper union

The two homogeneous pencils have zero intersection as vector spaces.
Indeed for a common nonzero form \(J\), the nonconstant function \(P_h/J^n\) belongs both to \(k(R)\) and to \(k(S)\), as a rational function of degree at most \(n\) in either parameter.
It is nonconstant because there are \(n\) distinct directions in the product.
Equating the two presentations and clearing denominators contradicts (2), since \(n\le t\), \(m\ge L\), and \(t\) grows at most polylogarithmically in \(d\).

More generally the two partitions cannot have the same nonempty proper union of rows, even just on the finite roots.
Such a union determines its row count \(r\) as the ceiling of its size divided by \(m\), and determines whether the short row is present.
The products \(A\) on this union and \(B\) on its complement would therefore coincide in the two homogeneous factorizations.
Now \(A^{n-r}/B^r\) would give a nonconstant common function of degree at most \(r(n-r)\) in each parameter, again contradicting (2).
Equivalently, the bipartite graph of rows meeting on the finite roots is connected.
For example, the stabilizer in \(G\) of any nonempty proper union of rows must preserve the partition.

<a id="overlap"></a>
## A square sum bound on all intersections

Let \(k_{ij}\) count the common roots of row \(i\) of the first partition and row \(j\) of the second, adding \(q\) to the intersection of the two short rows if \(q>0\).
Every row and column of this matrix sums to \(m\).
Then
\[
             \boxed{\quad\sum_{i,j}\left(\frac{k_{ij}}{m}\right)^2
                            \le 2.\quad}                              \tag{3}
\]
In particular at least \(\lceil n^2/2\rceil\) entries are nonzero, by Cauchy–Schwarz.
With \(c=m/L\), every nonzero entry is at least \(L\), so \(nc\ge\lceil n^2/2\rceil\).

Write \(a_{ij}=k_{ij}/L\).
All are integers by the classification, including at the short rows since \(q\) is a multiple of \(L\).
Write \(A=\sum a_{ij}^2\), \(K=nc\) and \(T=KA/c=nA\).
Since \(A\le nc^2\) and \(nc=t+q/L\le2t\), we have \(T\le4t^2<m/2\) eventually.

Use forms on the product of the two target lines of bidegree \((p,r)\) with \(p+r=T-1\) and \(|p-r|\le1\).
At the pair of target values corresponding to \((i,j)\), impose vanishing to order at least \(K a_{ij}\).
In local coordinates this sets to zero the coefficients of total degree less than \(K a_{ij}\), giving at most \(K a_{ij}(K a_{ij}+1)/2\) homogeneous linear conditions.
After composition with \((R,S)\), such a form vanishes at every common finite root to order at least \(K a_{ij}\).
At infinity both maps have local order \(q\) over the values of the short rows when \(q>0\), so this intersection contributes at least \(qK a_{ij}\) there.
The total vanishing order is at least
\[
                \sum k_{ij} K a_{ij}=LKA=mT.
\]
The composite has degree \(m(T-1)\) as a binary form, hence is identically zero.
By (2) the original form is zero, since dehomogenization gives degrees at most \(p,r<m/2\).

Comparing the dimensions with the number of conditions gives
\[
         \frac{T^2}{4}\le(p+1)(r+1)
              \le\frac{K^2 A+Knc}{2},
         \qquad K A(A-2c^2)\le 2nc^3 .
\]
If \(A\ge2c^2+1\), the left side is at least \(nc(2c^2+1)>2nc^3\).
Thus \(A\le2c^2\), proving (3).

<a id="degrees"></a>
## Equal row degrees forced by the relative norms

In fact every partition above has all rows of degree \(m\), so \(d=nm\).
Only the nontrivial case needs proof.
The argument uses the [torsion constant terms obtained from the relative norms](#statement) and the small total measure at every embedding.
More generally, three pairwise coprime monic polynomials in a pencil with algebraic integer coefficients and torsion constant terms cannot have degrees \(m,m,m-q\), with \(0<q<m\), if the sum of their logarithmic Mahler measures is less than \(\operatorname{arsinh}(1/8)\) at every embedding.

Suppose two long rows \(F_1,F_2\) and a short row \(B\) have these degrees.
Write \(\alpha_i=F_i(0)\), \(\beta=B(0)\).
The leading coefficients and the pencil condition give
\[
           F_1-F_2=\frac{\alpha_1-\alpha_2}{\beta}B,
           \qquad \alpha_1\ne\alpha_2.
\]
Write \(D^\vee=z^{\deg D}D(1/z)\) for ordinary reversal.
Form the two pairs of power series
\[
      f_i=\frac{\beta F_i}{\alpha_i B}=\sum_{h\ge0}u_{ih}z^h,
      \qquad
      g_i=\frac{F_i^\vee}{B^\vee}=\sum_{h\ge0}v_{ih}z^h.
\]
Their constant terms are one and all coefficients are algebraic integers, since the denominators at zero are units.
For \(h\ge1\) one has
\[
  \alpha_1u_{1h}=\alpha_2u_{2h},\qquad
  v_{1h}-v_{2h}=\mathbf1_{h=q}\,(\alpha_1-\alpha_2)/\beta.         \tag{4}
\]

At any embedding \(\sigma\) compare \(f_i^\sigma\) with the series \(\overline{g_i^\sigma}\) obtained by conjugating coefficients.
If these agree through degree \(h-1\), then
\[
       |\sigma u_{ih}-\overline{\sigma v_{ih}}|
            \le4\sinh\big(m(F_i^\sigma)+m(B^\sigma)\big)
            \le 4\sinh m(P).                                          \tag{5}
\]
Indeed, put \(D=(\sigma\beta)F_i^\sigma\overline{(B^\sigma)^\vee}\), which is monic with constant term of modulus one.
Then \(f_i^\sigma/\overline{g_i^\sigma}=D/(D(0)\overline{D^\vee})\).
The roots of \(D\) are the roots of \(F_i^\sigma\) and the reflections \(1/\bar\gamma\) of the roots \(\gamma\) of \(B^\sigma\).
Its logarithmic Mahler measure is the displayed sum because the product of the root moduli of \(B^\sigma\) is one.
Apply the [first coefficient estimate](Yin_C_G0345_v274.md#gap) at this one embedding.
In detail, after the common unit-circle factors cancel, the quotient is a ratio of two finite Blaschke products with equal values \(a=\exp(-m(D))\) at zero, using the interior roots of \(D\) and the reflections of the exterior roots.
Every coefficient of positive index of either product has modulus at most \(1-a^2\), by averaging over the roots of unity of that index and applying Schwarz–Pick at zero.
The coefficient of their difference at \(h\) is \(a(\sigma u_{ih}-\overline{\sigma v_{ih}})\), giving (5).
The last inequality uses that the conjugates of the two rows still divide \(P\) with disjoint roots.
In the more general statement replace \(m(P)\) throughout by the maximum over embeddings of the sum of the three measures.

Induct on \(h\ge1\) with agreement through \(h-1\) at both indices and all embeddings.
Subtract the two differences in (5).
By (4) and conjugation of roots of unity, the result is the image under \(\sigma\) of the algebraic integer
\[
              u_{1h}-u_{2h}
             -\mathbf1_{h=q}\,\beta(\alpha_1^{-1}-\alpha_2^{-1}).
\]
Its modulus is at most \(8\sinh m(P)<1\) at every embedding, so it vanishes by the integer norm.
The first equality of (4) now gives \(u_{ih}=\mathbf1_{h=q}\,\beta/\alpha_i\).
In particular these coefficients are zero or roots of unity.
Conjugating (5) at each embedding and applying the same norm argument to \(v_{ih}-\mathbf1_{h=q}\,\alpha_i/\beta\) completes the induction.
This step uses conjugation only on known roots of unity and does not assume that complex conjugation commutes with the embeddings on the coefficient field.
Consequently \(f_i=1+(\beta/\alpha_i)z^q\), so \(F_i=(\alpha_i/\beta+z^q)B\), contradicting coprimality.

<a id="prefix"></a>
## A restriction on the first coefficient of disagreement

Suppose a minimizing partition consists of unions of inverse pairs.
All rows are then monic reciprocal of the same degree \(m\).
Let \(j\ge1\) be the first exponent at which their coefficients differ and write \(A=n^{-1}\sum_i F_i\).
Expanding the product in \(F_i-A\), whose sum vanishes, gives
\[
                   P=A^n+O(z^{2j})
\]
as a formal series at zero.
Since \(A(0)=1\), all coefficients of \(A\) below order \(2j\) are rational, by recursive comparison with the unique formal \(n\)-th root of \(P\) of constant term one.
Reciprocity gives the same conclusion for the coefficients above order \(m-2j\).
If \(4j>m\) then \(A\) is rational.
It would be a common direction of all conjugate pencils, impossible by [disjointness](#disjoint) and [the unbounded orbit size](#limits).
Hence \(4j\le m\).

The comparison leaves open partitions with growing \(t\), bounded \(n\ge3\) and a growing orbit of pairwise disjoint pencils.
In particular (3) allows nearly uniform intersections.
It gives no existence assertion for a nontrivial partition and no lower bound for arbitrary strict records.

## Assessment history

### Decision partitions

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:07 |
| status | proved |
| reason | I accept the partition restrictions and the equal-degree obstruction. Local permutations force whole sets, the two-map parameter gives the stated intersection bound and the use of complex conjugation in the coefficient induction involves only known roots of unity after subtraction. The variable field case with bounded row count remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C977 v1 statement](#statement) | Classification including equal degrees, constraints on different minimizing partitions and the separate equal-degree lemma with its stated hypotheses. |
| argument | [Local actions](#local) | Rational comparison, supported permutations and both degree ranges. |
| argument | [Limits](#limits) | Absolute row bound, field descent, stabilizer and divergence. |
| argument | [Minimal pencils](#minimal) | Choice of minimum, homogeneous maps, (1), (2) and relation degrees. |
| argument | [Parameter](#parameter) | Degree formula, equal gcd degrees, embeddings, separability and generation. |
| argument | [Refinement](#refine) | Multiplicities, exceptional infinity fiber, minimality and inversion equivalence. |
| argument | [Disjointness](#disjoint) | Both common functions, row counts, connectedness and union stabilizer. |
| argument | [Overlap](#overlap) | All orders, dimension argument, integral bound (3) and support consequences. |
| argument | [Degrees](#degrees) | General three-polynomial lemma, (4), (5), induction and embedded record triples. |
| argument | [Prefix](#prefix) | Formal expansion, reciprocal endpoints, conjugate pencils and remaining scope. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict minima over all integer competitors, unit property and descent. |
| dependency | [C901 v163](Yin_C_G0901_v163.md#rows) | Reciprocity and distinct conjugate powers on the tail. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Identification of labels with inverse pairs. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Canonical blocks, uniform size bound and alternating actions. |
| dependency | [Block action](Yin_C_G0345_v270.md#partition) | Uniqueness and supported factor actions at large degree. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Independent and oriented cases for compressed reciprocal units. |
| dependency | [Lifts](Yin_C_G0345_v274.md#cycles) | Fourth powers, double flips and transitivity on selected halves. |
| dependency | [Relative norms](Yin_C_G0345_v274.md#fields) | Degree and total measure of each oriented product. |
| dependency | [First discrepancy](Yin_C_G0345_v274.md#gap) | Complex Blaschke coefficient estimate at one embedding. |
| support | [C901 v159](Yin_C_G0901_v159.md#orbits) | Comparison of the local actions only. |
| dependency | [C976 v7](Yin_C_G0976_v7.md#statement) | Absolute many-line threshold and Laurent exceptional forms in one variable. |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | Absolute Mahler height convention in one variable. |
| dependency | [C975 v2](Yin_C_G0975_v2.md#height) | Height of each line including its actual finite roots. |
| dependency | [C972 v7](Yin_C_G0972_v7.md#inputs) | Primitive integer measure as total root height. |
| dependency | [C976 v2](Yin_C_G0976_v2.md#records) | Application to \(P\) at a fixed degree bound for the pencil field. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Recorded Kronecker characterization on p. 322 for a nonzero algebraic unit. |
| support | [Mil22 edition](../audits/literature/Mil22/readme.md#editions) | Kea Books 2022 and the ten-page offset. |
| support | [Mil22 subfields](../audits/literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 on printed pp. 153–154 for attribution. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Gauss's lemma III.6.11 for the polynomial coefficient ring. |
| review | [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding) | Isolated independent review of all sections and the direct inputs, including the general lemma for three monic polynomials and the comparison of minimizing partitions. |

## Current assessment

[Selected decision](#decision-partitions)
