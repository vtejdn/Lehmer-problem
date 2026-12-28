---
author: Yin
---

# How many short relations must the exponents of a one-variable irreducible satisfy?

<a id="origin"></a>
## Projecting the boundary of the lifted polytope

I developed this argument for Sheng Yin on 28 December 2026 UTC for [S38](../strategies/Yin_S_G0038.md#tests) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier count in C901 v78](Yin_C_G0901_v78.md#statement) bounds the dimension left by short relations by the base-two logarithm of the support size.
Here irreducibility of the one-variable polynomial allows the [relative width theorem](Yin_C_G0954_v1.md#face) to be applied to the full lift.
The improved bound is little-oh of that logarithm as the measure tends to zero.
When at least two dimensions remain, exponents near every level must already determine all the surviving parameters.
The argument loses its geometric content when the relations leave only one dimension.

<a id="statement"></a>
## Short balanced relations on the actual support

Let \(P=\sum_{i=1}^k c_i X^{a_i}\) be an integral Laurent polynomial irreducible over \(\mathbb Q\) in the Laurent ring.
Assume \(k\ge2\), with nonzero coefficients and distinct integer exponents.
Write \(m\) for total logarithmic Mahler measure, \(a_-=\min_i a_i,\ a_+=\max_i a_i\), and \(d=a_+-a_-\).
For \(0<\delta<1\) set
\[
  b=\left(\frac{\delta}{48k^2}\right)^{4(k-1)},\qquad
  N=\left\lceil\frac{1+k^2/b}{\delta}\right\rceil,\qquad
  s=m(P)+\delta .
\]
Let \(L\subseteq\mathbb Q^k\) be the span of the integral vectors satisfying
\[
         \sum_i v_i=0,\qquad \sum_i v_i a_i=0,\qquad
         \sum_i |v_i|\le2N .                                        \tag{1}
\]
Put \(r=k-1-\dim L\ge1\).
If \(r\ge2\), then
\[
                s\ge\frac{1}{32(3+2k^{1/(r-1)})}.                   \tag{2}
\]
For \(s<1/160\), set \(\eta=32s/(1-96s)\), so \(0<2\eta<1\).
For all \(r\ge1\) one has
\[
      r\le 1+\frac{\log k}{\log(1/(2\eta))},\qquad
      \dim L\ge k-2-\frac{\log k}{\log(1/(2\eta))}.                  \tag{3}
\]
In particular, on any sequence with \(k\to\infty\), \(m(P)\to0\) and \(\delta\to0\), \(r=o(\log k)\).
The relation length in (1) uses the current \(k,\delta\) at each step.
For positive measures tending to zero one may take \(\delta=m(P)\) eventually.

<a id="lift"></a>
## Irreducibility survives the lift

As in the [lattice construction](Yin_C_G0901_v78.md#lift), take the quotient of the sum-zero integer lattice by its intersection with \(L\).
This is a free lattice of rank \(r\).
Denote the images of \(e_i-e_k\) by \(z_i\), including \(z_k=0\).
The \(z_i\) span the lattice, and evaluation at the original exponents induces an integer linear functional \(\varphi\) with \(\varphi(z_i)=a_i-a_k\).
These values are pairwise distinct.
Use a lattice basis to form \(F=\sum c_i Z^{z_i}\).
The [finite transfer](Yin_C_G0901_v61.md#transfer) gives \(m(F)\le s\), since a sum of \(N\) differences \(z_i-z_j\) killed by \(\varphi\) lifts to a vector in (1) and must itself vanish.

In any Laurent factorization \(F=GH\) over \(\mathbb Q\), the \(\varphi\)-maximal terms of the two factors multiply to the maximal part of \(F\).
This product is a single monomial, so its factors are monomials up to scalars.
The same is true at the minimum.
A nonunit factor must have positive \(\varphi\)-width, since at width zero the entire factor would already be one monomial.
Its two extreme terms therefore survive the specialization by \(\varphi\) as distinct terms.
Two nonunit factors would give two nonunit Laurent factors of \(X^{-a_k}P\).
This proves irreducibility of \(F\).

<a id="cover"></a>
## A covering by neighborhoods of vertices

Suppose \(r\ge2\) and \(s<1/160\), since otherwise (2) already holds.
The polytope \(K=\operatorname{conv}\{z_i\}\) has dimension \(r\).
It is centrally symmetric by [C901 v78 on faces](Yin_C_G0901_v78.md#faces) since \(m(F)<1/160\) is below the logarithm of the plastic number.
Translate its center to zero for the geometric argument.
Write \(W_u\) for width in the direction of a linear functional \(u\).
The [proper face bound (16)](Yin_C_G0954_v1.md#face) implies for every proper nonempty face \(Q\)
\[
                     W_u(Q)\le\eta W_u(K)                            \tag{4}
\]
for integer \(u\), including zero width.
It extends to all real \(u\) by homogeneity and continuity.
For a vertex \(v\) of \(Q\), this gives \(Q\subseteq v+2\eta K\).
Indeed the support function of \(2K\) is \(W_u(K)\), and a point outside \(2\eta K\) would be strictly separated from it by a linear functional.

Take any linear projection \(\pi\) onto \(r-1\) dimensions.
Every point of \(\pi K\) is the image of a boundary point of \(K\), by taking an endpoint of a fiber segment.
That boundary point is in a proper face.
Consequently
\[
        \pi K\subseteq
        \bigcup_{v\ {\rm vertex\ of}\ K}(\pi v+2\eta\,\pi K).
\]
Volume in dimension \(r-1\) gives \(1\le k(2\eta)^{r-1}\), proving (2) and (3).
For \(r=1\), (3) follows directly from \(\dim L=k-2\).

<a id="local"></a>
## What must occur in every interval

Still assume \(s<1/160\) and \(r\ge2\).
Every gap between consecutive exponents in increasing order is at most \(\eta d\).
In fact at every level of \(\varphi\) between its extreme values there is a boundary point of \(K\) at that level.
Take a line through any point of the section in a nonzero direction in \(\ker\varphi\) and use a fiber endpoint.
The vertices of a proper face containing it bracket that level and lie in an interval of length at most \(\eta d\) by (4).
The translation of \(K\) adds the same constant to all levels, which we undo when reporting exponents.
Applying the bracketing to the midpoint of any gap proves the claim.

More quantitatively, for any \(x\in[a_-,a_+]\) and \(0<\lambda\le1\), the number of exponents with
\[
                    |a_i-x|\le(\lambda+\eta)d
\]
is at least \((\lambda/(2\eta))^{r-1}\).
Choose the kernel of the projection in the covering proof to lie in \(\ker\varphi\), so the levels are defined on \(\pi K\).
For \(y\in\pi K\) at the level corresponding to \(x\), the set \(y+\lambda(\pi K-y)\) has volume fraction \(\lambda^{r-1}\).
All its levels lie within \(\lambda d\) of the chosen one.
Any covering translate meeting it has center at level distance at most \((\lambda+\eta)d\), since the range of \(\varphi\) on \(2\eta K\) is \([-\eta d,\eta d]\).
The same volume comparison restricted to those translates proves the estimate.

The indices with \(|a_i-x|\le2\eta d\) include \(r+1\) whose lifted points are affinely independent.
Choose a vertex from the bracketing face, at level distance at most \(\eta d\).
The directions of its incident edges span the full space.
Indeed a hyperplane cutting off just that vertex sufficiently close to it has a section of dimension \(r-1\) whose vertices lie on the incident edges.
To see the last assertion, a point in the relative interior of a face of dimension at least two has a segment through it in that face parallel to the cutting plane, so it cannot be a vertex of the section.
The section has full relative dimension by taking segments to \(r\) other vertices with independent directions from the chosen vertex.
Choose \(r\) independent incident edges.
Each is a proper face and has level length at most \(\eta d\) by (4), proving the assertion.
At \(x=a_-\) or \(a_+\) start at the extreme vertex itself and the radius \(\eta d\) suffices.

It follows that on each such interval the restriction of any \(b'\in\mathbb Q^k\) annihilating \(L\) determines the whole vector.
Indeed \(b'_i-b'_k\) is the value at \(z_i\) of the linear functional induced by \(b'\) on the quotient.
Affine values at the independent points determine the functional and the constant.
In particular \(\eta d>N\) when \(r\ge2\).
Otherwise three of the independent points near the minimum would have exponents \(a<b_1<c\) with \(c-a\le N\).
The three coefficients \(c-b_1,a-c,b_1-a\) form a nonzero relation of type (1), contradicting that independence.

<a id="limits"></a>
## What happens at rank one

If \(r=1\) the short relations already give the entire rational space of balanced relations on the original exponents.
For example \(d\le N\) forces this case by using the same three-term relation with the two extreme exponents and each intermediate one.
The argument gives no bound independent of \(k\) and no exclusion of dense one-variable supports in this case.
The irreducibility step is essential for the application of (4) to the lift.
No claim is made for a product padded by arbitrary cyclotomic factors.

## Assessment history

### Decision short-support-relations

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:07 |
| status | proved |
| reason | I accept the proof on the actual irreducible support and its local consequences in lifted dimension at least two. The cutoff depends on support size and error, and the rank-one regime remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Count](#statement) | Short balanced relations, the explicit bounds (2) and (3), and the asymptotic regime. |
| argument | [Lift](#lift) | Univariate transfer and irreducibility of the full lift. |
| argument | [Covering](#cover) | Conversion of face widths to a covering by translated polytopes. |
| statement | [Local consequences](#local) | Gaps, local counts, affine determination and the lower bound on the span. |
| argument | [Local consequences](#local) | Boundary levels, restricted volume, incident edges and the three-term relation. |
| argument | [Rank one](#limits) | Full space of balanced relations and the remaining univariate regime. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#lift) | Saturated quotient by short relations. |
| dependency | [C901 v61](Yin_C_G0901_v61.md#transfer) | Finite transfer with the current parameters. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#faces) | Symmetry at small logarithmic measure. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#face) | All proper faces of an integral irreducible of support dimension at least two. |
| support | [C901 v78](Yin_C_G0901_v78.md#statement) | Earlier bound logarithmic in support size. |
| review | [R2439](../audits/reviews/Yin_R_G2439_v1.md#finding) | Independent review of the transfer, all counting and local statements, and direct inputs. |

## Current assessment

[Selected decision](#decision-short-support-relations)
