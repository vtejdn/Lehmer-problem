---
author: Yin
---

# How many rational maps can occur in a tower of complete inverse images?

<a id="statement"></a>
## A bound independent of the amount of cyclotomic padding

On 29 December 2026 UTC I continued [the tests on towers](../strategies/Yin_S_G0057.md#many) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [single map calculation](Yin_C_G0976_v8.md#records) allows an arbitrary map when only one direction remains.
We can bound the number of such stages even if the fibers contain very many repeated roots.

Use [the hypotheses and notation for \(P,d,\mu,c,N\)](Yin_C_G0976_v8.md#statement), including distinct powers, and \(k=\overline{\mathbb Q}\).
Take \(N\) to be an integer, rounding up the counting threshold if needed.
Here \(\mu>0\) by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001), since the roots are nonzero and nontorsion.
Take a nonzero polynomial \(F\in\mathbb Z[z]\) divisible by \(P\).
Assume
\[
           d\ge N,\qquad
           m(F)<\min\{cN,\log2\}.
\]
Suppose there are rational maps \(R_1,\ldots,R_h\) over \(k\) of degrees \(e_j\ge2\) and a nonzero homogeneous binary form \(G\) over \(k\) such that \(F\) is obtained from \(G\) by substitution of a coprime polynomial pair representing \(R_h\circ\cdots\circ R_1\).
We allow \(h=0\) with the identity map.
Put
\[
         S_0=z,\qquad S_j=R_j\circ S_{j-1},\qquad
         D_j=\prod_{l=1}^j e_l,\qquad B=m(F)/\mu .
\]
Then \(B\ge1\) and
\[
                  \boxed{\quad 2^h\le 16NB.\quad}                      \tag{1}
\]
More precisely, there is a subset \(J\subseteq\{1,\ldots,h\}\) of size at most three such that
\[
           \prod_{j\notin J}e_j\le 2\max(1,N-3)B .                   \tag{2}
\]
In particular, when \(F\) is obtained from a shrinking strict record by arbitrary cyclotomic and monomial padding and a sign, (1) gives an absolute bound on the length on a tail.
In (2) one cannot in general allow just one exceptional stage on such a sequence, as [the example below](#examples) shows.

<a id="directions"></a>
## Directions remaining at each stage

Choose pairs of coprime homogeneous forms of degree \(e_j\) representing \(R_j\), by homogenizing both entries of a reduced presentation to the larger degree.
They have no common point on the projective line.
Substitution preserves this property, so the pair for \(S_j\) has degree \(D_j\), giving the degree of the map after dehomogenization.
The coprime polynomial pair for \(S_h\) in the hypothesis agrees with the resulting pair up to scalar, which we can absorb into \(G\).

Write \(G_j\) for the form obtained by pulling \(G\) back through the maps after \(R_j\), so \(G_h=G\) and \(G_{j-1}\) is obtained by substituting the pair for \(R_j\) into \(G_j\).
Thus \(F(z)=G_0(z,1)\) and \(F\) is admissible for each \(S_j\).
Let \(Y_j\) be the set of projective zeros of \(G_j\), with \(n_j\) its cardinality.
These are the distinct directions in the representation by \(S_j\).
The forms are nonzero since all maps are surjective.
Each fiber of \(R_j\) has total multiplicity \(e_j\), by factorization of a homogeneous form of that degree.
In particular
\[
      Y_{j-1}=R_j^{-1}(Y_j),\qquad n_{j-1}\ge n_j,\qquad
      n_0\ge d,\qquad n_h\ge1 .
\]

At every stage \(j\) with \(n_j\ge N\), the classification and [the cost in the nontorsion case](Yin_C_G0976_v8.md#rational) imply, up to fractional linear change on the target,
\[
                 S_j=z^b\quad\text{or}\quad
                 S_j=z^{-b}+\xi z^b,\qquad
                   b\ge1,\quad \xi\ \text{a root of unity}.          \tag{3}
\]
Put \(a=\min_{\alpha:P(\alpha)=0}\operatorname{ord}_{\alpha}F\).
Then
\[
                              aD_j\le2 B .                            \tag{4}
\]
Indeed \(F\) belongs to \(k[z^b]\).
The [rotation divisor](Yin_C_G0976_v8.md#reduction) \(L_b\) is squarefree and monic integral, with measure \(b\mu\).
Each of its roots occurs in \(F\) at least \(a\) times, so \(L_b^a\mid F\) in \(\mathbb Z[z]\).
This gives \(B\ge ab\) by [additivity and nonnegativity](Yin_C_G0972_v7.md#inputs) and the content formula.
Here \(D_j=b\) or \(2b\).
For \(B<2\) the [additional rotations](Yin_C_G0976_v8.md#torsion) leave only the identity and the ordinary trace \(z+z^{-1}\) up to target changes.

<a id="few"></a>
## Counting the remaining degrees

For any nonconstant rational map \(R\) of degree \(e\) on the projective line and any nonempty finite set \(Y\),
\[
                       |R^{-1}(Y)|-2\ge e(|Y|-2).                    \tag{5}
\]
This is the [ramification count of C944 v11](Yin_C_G0944_v11.md#orders), a case of [Riemann–Hurwitz](Yin_C_G0933_v46.md#belyi) for two projective lines.
To see this directly, take a representing pair of binary forms of degree \(e\).
The determinant of their partial derivatives in the two coordinates is a nonzero binary form of degree \(2e-2\).
In affine coordinates it is, up to sign, \(e\) times the numerator of the derivative before cancellation, by Euler's homogeneous identity.
It cannot vanish identically in characteristic zero.
After interchanging coordinates in the source or target as needed, the map is finite at a given finite point in these coordinates and the denominator is nonzero.
Thus the vanishing order is the fiber multiplicity minus one, including points originally at infinity.
Summing the loss of distinct points over \(Y\) proves (5).

Let \(i\) be the largest index with \(n_i\ge N\).
If \(i=h\) take \(J\) empty and use (4).
Otherwise put \(i+1\) in \(J\).
For \(j>i+1\) with \(n_j\ge3\), (5) gives \(e_j\le(n_{j-1}-2)/(n_j-2)\).
These indices form an initial segment after \(i+1\), so their degrees have product at most \(\max(1,N-3)\) by telescoping, using \(n_{i+1}\le N-1\).
We include the possibility of an empty product.

Among indices \(j>i+1\) with \(n_j\le2\), put those with \(n_{j-1}>n_j\) in \(J\).
There are at most two such indices, since the positive integers \(n_j\) are nonincreasing.
At every remaining such index, each member of \(Y_j\) has just one preimage.
Its multiplicity is \(e_j\).
Hence these remaining degrees have product at most \(a\).
Indeed, along the path from any root of \(P\) to \(Y_h\), the order in \(G_0\) is the order in \(G_h\) times the product of the local fiber multiplicities, by substitution of local parameters.
Each of the indicated degrees occurs in this product for every such root.

Multiplying these estimates with (4) at \(i\) proves (2).
Since \(e_j\ge2\) and \(|J|\le3\), it also gives (1).

<a id="nesting"></a>
## Compatibility of the maps before the final stages

One can describe how the allowed initial composites in (3) fit together.
If one such map has exponent \(b\) and a later one has exponent \(b'\), then \(b\mid b'\).
A power may be followed by either type.
Once the second type occurs, later maps in (3) have the second type with
\[
                            \xi'=\xi^{b'/b}.
\]
These conditions are necessary and sufficient for one map of the given form to be a rational function of the earlier map, disregarding the degree-one case when asking for a strict step.

In fact the earlier map is invariant under every rotation by a \(b\)-th root of unity, so comparison of Laurent coefficients gives divisibility.
For a power this is also sufficient.
For the second type, write \(T=z^b\) and \(u=b'/b\).
Invariance under replacing \(T\) by \(1/(\xi T)\) is necessary, since one can realize that replacement by \(z\mapsto\lambda/z\) with \(\lambda^b=1/\xi\).
This excludes a later power and forces \(\xi'=\xi^u\) by comparing the coefficients of \(T^{\pm u}\).
Conversely \(T^{-u}+\xi^u T^u\) is a polynomial in \(x=T^{-1}+\xi T\) by the recurrence \(P_0=2,\ P_1=x,\ P_{j+1}=xP_j-\xi P_{j-1}\).
Fractional linear changes on the targets preserve the inclusions of function fields used here.

<a id="examples"></a>
## Large degrees and large multiplicity

For a sequence of strict records with \(\mu\to0\), use the [record properties](Yin_C_G0901_v163.md#rows) on its tail.
Take
\[
             R_1=P/(1-z^d),\qquad R_2(t)=t/(1+t^v),\qquad v\ge2.
\]
Both presentations are reduced.
The composite has numerator \(F=P(1-z^d)^{v-1}\), which is obtained by taking \(G(X,Y)=X\).
Its measure is \(\mu\) by [the circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), while both \(d\) and \(v\) can tend to infinity.

Finally take \(R_1=P\) followed by \(l\) squarings, again with \(G(X,Y)=X\).
This gives \(F=P^{2^l}\), hence \(h=1+\log_2 B\).
One can have \(l\to\infty\) with \(2^l\mu\to0\) on the same hypothetical sequence.
Thus the coefficient of \(\log_2 B\) in the length bound from (1) cannot be reduced with a bounded additive term under these hypotheses.
Neither construction asserts the existence of shrinking records.

## Assessment history

### Decision towers

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:21 |
| status | proved |
| reason | I accept the bounds on the degree product and the number of maps, including the compatibility of the initial composites. The loss of points in a fiber accounts for all but at most three exceptional steps once multiplicities are included. The examples require a shrinking sequence and leave the question of two versus three exceptions open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v9 statement](#statement) | All input hypotheses and quantifiers, integer threshold, positivity, (1)–(2), empty tower and conditional consequences. |
| argument | [C976 v9 directions](#directions) | Homogeneous pairs, admissibility, infinity, (3)–(4), multiplicities and the strict cutoff at two. |
| argument | [C976 v9 counting](#few) | Determinant, (5), telescoping, all endpoint cases, local degrees, three exceptions and constants. |
| argument | [C976 v9 nesting](#nesting) | Necessity and sufficiency, both types, the parameter, target changes and degree one. |
| argument | [C976 v9 examples](#examples) | Both conditional constructions, reduced pairs, measures, unbounded degrees and the logarithmic coefficient. |
| dependency | [C976 v8 hypotheses and costs](Yin_C_G0976_v8.md#statement) | Input polynomial, distinct powers, absolute constants, target changes, distinct directions, all three alternatives and cost bounds. |
| dependency | [C976 v8 reduction](Yin_C_G0976_v8.md#reduction) | Exceptional pencils, monic integral rotation divisor, squarefreeness, measure and quadratic lines. |
| dependency | [C976 v8 torsion](Yin_C_G0976_v8.md#torsion) | Forced rotations for every order and the lower bound \(bl\mu\). |
| dependency | [C976 v8 nontorsion](Yin_C_G0976_v8.md#rational) | Absence of rational powers, otherwise disjoint lists and the additional cost of at least \(d\log2\). |
| support | [C976 v8 comparison](Yin_C_G0976_v8.md#records) | Scope of the single fiber example and the cutoff with sufficiently many directions. |
| support | [C976 v7 constants](Yin_C_G0976_v7.md#statement) | Absolute \(c>0\) and \(N\ge3\) for the classification used through v8. |
| dependency | [C972 v7 normalization](Yin_C_G0972_v7.md#inputs) | Root height sum with multiplicities for primitive integer factors, and positive content. |
| dependency | [C901 v163 records](Yin_C_G0901_v163.md#rows) | Strict degree improvements, unit minima, reciprocity and distinct powers on a shrinking tail. |
| support | [C944 v11 local degrees](Yin_C_G0944_v11.md#orders) | Comparison with (3), including all poles and infinity. |
| support | [C933 v46 attribution](Yin_C_G0933_v46.md#belyi) | The26b, Tag 0C1B, characteristic zero ramification and the three fibers in (8) for comparison. |
| dependency | [Smy08 Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Preprint v2, p. 322, measure one for integer polynomials allowing products and multiplicities. |
| dependency | [Hay59 circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, centered (1.2) with zeros on the unit circle. |
| review | [R2660](../audits/reviews/Yin_R_G2660_v1.md#finding) | Isolated independent review of the entire proof, examples and direct inputs including the ramification calculation. |

## Current assessment

[Selected decision](#decision-towers)
