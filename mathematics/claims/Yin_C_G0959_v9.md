---
author: Yin
---

# Sparse sums in a standard indefinite lattice

<a id="question"></a>
## Distance to a standard splitting and expansion in its coordinates

On 28 December 2026 UTC I investigated [the several-root question](../strategies/Yin_S_G0041.md#several) in working draft D75 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how the [compression estimate](Yin_C_G0959_v6.md#bound) constrains **all** standard integral splittings, including splittings unrelated to the presentation of the negative plane.
For a plane obtained by filtering the given negative axes, the same method gives an additional lower bound on the ordinary Euclidean expansion of the integral operator itself.
The coordinating agent suggested testing the standard lattice and projection and added the [application at linear dimension](#application) to the two estimates.
The argument uses [the orbit bound in any metric](Yin_C_G0958_v3.md#statement) and [the entropy estimate for integer labels](Yin_C_G0960_v1.md#entropy).

<a id="statement"></a>
## Two restrictions

Let \(P\) be monic, irreducible, reciprocal and integral of degree \(d\) with \(P(0)=1\) and logarithmic Mahler measure \(\mu>0\).
Let \(r\) be the number of its exterior roots.
Suppose \(M\) is a semisimple integral isometry of
\[
           G=\operatorname{diag}(I_p,-I_\nu),\qquad \nu=ar,\qquad
           \chi_M=P^a C_0,\qquad a\ge1,
\]
where \(C_0\) is a product of cyclotomic polynomials, possibly empty.
Let \(L\ge1\) be a common multiple of the orders of the roots of \(C_0\).
In particular \(L=2\) is allowed for arbitrary multiplicities of \(1,-1\) and no other cyclotomic roots.
Write \(N=a(d-r)\), so \(p\ge N\ge ad/2\).

Let \(V\) be any maximal negative subspace and \(\pi_V\) the \(G\)-orthogonal projection onto it.
Write \(A[x]=x^\top Ax\) for quadratic forms, and use \(E_H\) for the [logarithm of the largest exterior norm](Yin_C_G0958_v3.md#statement) in a positive definite metric \(H\).
Put
\[
 H=G(I-2\pi_V),\qquad c=E_H(M),\qquad
 R=E_I(H^{1/2}),\qquad E=E_I(M).
\]
Here \(H\) is positive definite, equal to \(-G\) on \(V\) and \(G\) on its orthogonal complement.
In \(H\)-orthonormal coordinates adapted to this decomposition, \(c\) is exactly the [sum of inverse hyperbolic cosines of the compression singular values](Yin_C_G0959_v6.md#bound).
The estimate \(a\mu\le c\) follows on the exterior power of degree \(ar\) and allows multiplicities.

For any integer \(m\ge d\), set
\[
 F=F_m(P,c)=
 \left(\frac{\det(R_m(P)R_m(P)^\top)}{\binom md}\right)^{1/d}
 e^{-2(m-1)c/d},\qquad T=\frac{F}{(1+e^{Lc})^2}.
\]
The columns of \(R_m(P)\) are the coefficient vectors of the remainders of \(1,X,\ldots,X^{m-1}\) modulo \(P\) in ascending order of powers.

1. For **every** standard integral \(G\)-orthonormal basis, compute \(R\) using the Euclidean metric of that basis.
   Then for every integer \(1\le s\le\min(N,T/64)\),
   \[
                         2R\ \ge\ \log\left(2^s\binom Ns\right)
                                \ \ge\ s\log(2N/s).                       \tag{1}
   \]
   The infimum of \(R\) over these bases is invariant under simultaneous integral isometric conjugacy of \(M,V\).
   The estimate holds also on taking an infimum over planes satisfying a common upper bound on \(c\), using that upper bound in \(F,T\).

2. Now fix the standard basis and its last \(\nu\) vectors \(e_i\).
   Let \(S=\ker P(M)=\operatorname{im}(I-M^L)\), and let \(\pi_S\) denote \(G\)-orthogonal projection.
   Suppose
   \[
       \pi_S V\ \subseteq\
       \operatorname{span}_{\mathbb R}
           \{\,\pi_S M^h e_i:1\le i\le\nu,\ h\in J\,\}                   \tag{2}
   \]
   for some \(J\subseteq\{0,1,2,3,4\}\) containing zero.
   This includes \(V\) spanned by \((I\pm M)^{j_i} e_i\) for \(1\le j_i\le4\), with either choice of sign and with unequal exponents.
   One can take \(J=\{0\}\) for the span of the projections of the \(e_i\) off \(\ker(I-M)\), since this kernel is orthogonal to \(S\).
   For every integer \(1\le s\le N\) with \(16s<F\),
   \[
        s\log(2N/s)\ \le\ \log\left(2^s\binom Ns\right)
        \ \ll\ \sum_{j\in(-J)\cup(L-J)} E_I(M^j)
        \ \ll\ (1+L) E .                                                \tag{3}
   \]
   All implicit constants are absolute.
   This estimate concerns the basis in (2), and also the infimum over all such presentations with a common upper bound for \(c\).
   It does not assert (3) after a change of basis that loses (2).

The proof uses no independent bound on \(p,\nu\), the entries of \(M\) or the denominators of \(V\).
In (1) and (3) there is no additive loss proportional to \(\nu\).
When \(\mu\to0^+\) with \(c,L\) bounded, [C958 v3, (2)](Yin_C_G0958_v3.md#scale) from [C933 v197, (1)](Yin_C_G0933_v197.md#statement) gives \(\log F_{2d}(P,c)\gg\log(1/\mu)\) without a power-degree condition.
Under the additional hypotheses in [C958 v3, (3)](Yin_C_G0958_v3.md#scale), its longer lengths give \(\log F\ge(1-o(1))k\log k\) for \(c=O(\mu)\), \(k\sim(2/\mu)^{1/3}\) even and \(m/d\sim k^2\).
In these applications one may take \(s\) comparable to \(\min(N,F)\) with constants depending on the bounds for \(c,L\).
Degree must tend to infinity as \(\mu\to0^+\), since bounded degree and bounded measure bound all coefficients by the elementary symmetric sums.

<a id="cycles"></a>
## Cross pairings of short cyclic lattices

The rational decomposition into \(S\) and the periodic space \(\ker(I-M^L)\) follows from semisimplicity, coprimality and the fact that \(P\) has no torsion root.
These spaces are \(G\)-orthogonal, since eigenvectors with eigenvalues whose product differs from one pair to zero.
Thus \(G\) is nondegenerate on \(S\).
Its expanding space is totally isotropic of dimension \(ar\), by letting negative powers tend to zero there.
Consequently \(G|_S\) has exactly \(\nu\) negative directions and the periodic space is positive definite.

For \(0\ne u\in S\cap\mathbb Z^{p+\nu}\) let \(S_u\) be the rational span of its \(M\)-orbit.
This is a simple rational module of dimension \(d\) with characteristic polynomial \(P\), since the minimal polynomial of \(u\) is the irreducible \(P\).
Choose an integral basis matrix \(A_u\) for the primitive lattice of this subspace.
The restriction of \(M\) to this lattice is an automorphism and its exterior norms for \(H_u=A_u^\top H A_u\) are bounded by \(e^c\).
Its first \(d\) iterates of \(u\), starting with \(u\), have nonzero integral determinant in these coordinates.
Hence [C958 v3, (1)](Yin_C_G0958_v3.md#statement) yields
\[
                         H[u]\ge F (\det H_u)^{1/d}.                    \tag{4}
\]

Whenever \(G\) pairs \(S_u,S_v\) nontrivially, the pairing is nonsingular because its left kernel is invariant and \(S_u\) is simple.
Since \(I-2\pi_V\) is an \(H\)-isometry and represents \(G\) in the \(H\) metric, we obtain
\[
                1\le |\det(A_u^\top G A_v)|
                  \le (\det H_u\det H_v)^{1/2}.
\]
Indeed, normalizing each basis by the inverse square root of its Gram matrix gives a pairing matrix of operator norm at most one.
In this case (4) gives \(H[u]H[v]\ge F^2\), including \(u=v\).
In particular whenever \(G[u]\ne0\) we have \(H[u]\ge F\).
The use of two cyclic spaces allows a single one to be totally isotropic, including when \(P\) has no root on the unit circle.

Put \(f=I-M^L\).
The span \(U\) of all \(S_{fx}\) for integral \(x\) with \(H[x]<T\) and \(fx\ne0\) is totally isotropic.
In fact \(\|f\|_H\le1+e^{Lc}\) gives \(H[fx]<F\), and the cross pairing just proved vanishes for every pair of these spaces.
Thus \(\dim U\le\nu\).
The composite of \(f\) with the quotient onto \(S/U\) has rank at least \(ad-\nu=N\).
All dimensions here agree after extension of scalars to the reals.
Consequently one may select \(N\) standard coordinate axes with independent images in this quotient.
Every nonzero integral combination of these axes has squared \(H\)-length at least \(T\).

<a id="packing"></a>
## Packing with no loss from unused dimensions

Use the \(2^s\binom Ns\) sums of \(s\) distinct selected axes with coefficients \(\pm1\).
Their images by \(H^{1/2}\) have pairwise distances at least \(\sqrt T\).
In the singular directions with singular values at most two, a projected difference has norm at most \(4\sqrt s\le\sqrt T/2\).
Project instead onto the \(b\) remaining left singular directions, whose singular values are \(\lambda_i>2\).
The projected images have distances at least \(\sqrt T/2\) and lie in the ellipsoid with semiaxes \(\sqrt s\,\lambda_i\).
In particular \(b>0\).

Place disjoint open balls of radius \(\sqrt T/4\) about these images.
The union lies in the ellipsoid with semiaxes \(2(\sqrt s\,\lambda_i+\sqrt T/4)\), by the triangle inequality after rescaling each coordinate by \(1/(\sqrt s\,\lambda_i+\sqrt T/4)\).
The volume ratio gives
\[
       2^s\binom Ns\le 2^b\prod_{i=1}^b (1+4\sqrt{s/T}\,\lambda_i)
            \le 2^b\prod_{i=1}^b\lambda_i \le e^{2R}.
\]
This proves (1), since \(\binom Ns\ge(N/s)^s\).

For the geometric interpretation write \(V\) as the graph over the negative coordinate space of a linear map with singular values \(\tanh u_i\), \(u_i\ge0\).
The graph exists and its map has norm less than one by negativity.
Orthogonal changes of the positive and negative coordinates separately give negative unit vectors \((\sinh u_i,\cosh u_i)\) on mutually orthogonal two-dimensional blocks.
In each block \(H\) has diagonal entries \(\cosh(2u_i)\) and off-diagonal entries \(-\sinh(2u_i)\).
The unused positive directions carry the identity.
Thus \(R=\sum_i u_i\).
Simultaneously conjugating \(M,V\) by an integral isometry permutes all standard integral bases and preserves \(c\), proving the invariance assertion in (1).

<a id="labels"></a>
## Entropy of integral negative coordinates

Let \(B_j\) be the block of \(M^j\) taking the positive coordinates into the negative coordinates.
If \(X\) is any finitely supported random integral vector in the positive coordinates with \(\mathbb E XX^\top\le I\), its negative coordinates after \(j\) steps satisfy
\[
                         \mathcal H(B_j X)\ll E_I(M^j),                 \tag{5}
\]
where \(\mathcal H\) is Shannon entropy with natural logarithms.

To prove this, let \(b=\operatorname{rank} B_j\), omitting the trivial case \(b=0\).
If \(D_j\) is the negative-to-negative block, then \(B_j B_j^\top=D_jD_j^\top-I\) by the isometry equations.
Apply the [hyperbolic cosine-sine decomposition](../audits/literature/Hig03/Yin_U001.md#compression) to \(M^j\) in the order with the \(\nu\le p\) negative coordinates first and with the sign of the form reversed.
The singular values of \(D_j\) greater than one are \(\cosh t_i\) for \(t_i>0\) with \(\sum_{i=1}^b t_i=E_I(M^j)\), so the nonzero singular values of \(B_j\) are \(\sinh t_i\).
At least one \(b\)-rowed minor of \(B_j\) is a nonzero integer.
Hence \(\prod_i\sinh t_i\ge1\) by the exterior norm at rank \(b\).
Concavity of \(\log\sinh t\) gives \(b\,\operatorname{arsinh}(1)\le E_I(M^j)\).

Choose \(b\) independent rows to form \(B\).
Then \(Y=BX\in\mathbb Z^b\) determines the full label \(B_jX\).
Set \(D=I+BB^\top\), so \(\mathbb E Y^\top D^{-1}Y\le b\).
The [counting entropy inequality](Yin_C_G0960_v1.md#entropy) with potential \(z^\top D^{-1}z\) gives
\[
            \mathcal H(Y)\le b+\log\sum_{z\in\mathbb Z^b} e^{-z^\top D^{-1}z}
                         \le O(b)+\tfrac12\log\det D .
\]
For the last inequality, on the unit cube about \(z\) we have
\(x^\top D^{-1}x\le2z^\top D^{-1}z+b/2\), since \(D\ge I\).
Integrate \(e^{b/4-x^\top D^{-1}x/2}\) over these cubes and sum.
The ordered singular values cannot increase on selecting rows, so
\[
                \tfrac12\log\det D\le\sum_i\log\cosh t_i\le E_I(M^j).
\]
This proves (5).

<a id="collision"></a>
## Why the labels must distinguish all sparse sums

The restriction of \(f=I-M^L\) to the positive coordinate space has rank at least \(ad-\nu=N\), since restricting the domain costs at most \(\nu\) dimensions.
Choose \(N\) positive axes on which the images are independent.
Let \(X\) be uniform on their signed sums of support \(s\), so the second moment matrix is \(s/N\) times the coordinate projection onto those axes.

Record the labels \(B_j X\) for \(j\in(-J)\cup(L-J)\).
If two distinct sums have identical labels, their difference \(x\) has \(z=fx\ne0\) in \(S\).
For \(h\in J\), \(M^{-h}z=M^{-h}x-M^{L-h}x\) has zero negative coordinates.
Thus \(G(z,M^h e_i)=0\), and (2) implies \(z\perp_G V\) since \(z\in S\).
In particular \(z\) lies in the positive coordinate space because \(0\in J\).
Both \(x\) and \(M^Lx\) lie there and have the same Euclidean norm by \(G\)-invariance.
As \(\|x\|\le2\sqrt s\), the nonzero positive vector \(z\) satisfies
\[
             F\le H[z]=G[z]=\|z\|^2\le4\|x\|^2\le16s,
\]
by [the single cyclic estimate](#cycles), contradicting the hypothesis of (3).
The labels therefore determine \(X\).
Subadditivity of entropy and (5) prove the first upper bound of (3).
For the second, \(E_I(M^{-1})=E_I(M)\) by the unit determinant in absolute value, and \(E_I(M^j)\le |j|E\) by [submultiplicativity on each exterior power](Yin_C_G0926_v1.md#statement).

<a id="comparison"></a>
## Comparing the two bounds

When \(V\) is spanned by the columns \(W=[(I\pm M)^{j_i} e_i]_i\), there is also a direct comparison
\[
                           R\le 10 E+5\nu\log 2.                       \tag{6}
\]
Indeed \(D=-W^\top G W\) is positive definite with integral entries, so \(\det D\ge1\).
The projection of \(WD^{-1/2}\) onto the negative coordinates has absolute determinant \(\prod_i\cosh u_i\) by the [graph description](#packing).
It is at most the ordinary Euclidean volume of \(W\) since projecting cannot increase volume and \(\det D\ge1\).
For a group of \(b\) columns with exponent \(j\), their volume is at most \((2^b e^E)^j\).
In fact the \(i\)-th largest singular value of \(I\pm M\) is at most \(1+\sigma_i(M)\), by restricting to the orthogonal complement of the first \(i-1\) right singular vectors of \(M\).
Take the largest \(b\)-fold product and then use submultiplicativity.
Here the same sign is used throughout \(W\).
The total volume is at most the product of the four group volumes by orthogonal projection.
Since \(\sum_{j=1}^4 j=10\) and \(\cosh u_i\ge e^{u_i}/2\), this proves (6).
The entropy argument in (3) avoids the linear loss in (6) even for a large negative index.

In particular the bounds allow one or two copies of \(P\), with no penalty for any number of extra \(1,-1\) directions.
A cyclotomic factor of unbounded prime order may make \(L\) large in both bounds.
For such factors (1) loses through \(e^{Lc}\) and (3) through the costs of high powers.
The estimates apply to the stated class of isometries regardless of how it is constructed.
The [bilinear realizations](Yin_C_G0959_v5.md#statement) alone do not supply a standard integral splitting of \(G\).
Even in a class covering all \(P\), there is no upper bound here on the minimum distance to a standard splitting or on the minimum Euclidean expansion under (2).
That remains the obstruction to excluding small measure.

<a id="application"></a>
## Consequences at linear dimension

In (4) take the primitive lattice of any one cyclic space.
The argument applies to every nonzero vector of this lattice with the same \(H_u\), since each generates the same cyclic space.
It follows that \(F\le d\).
Indeed after mapping the metric to the ordinary one and normalizing the covolume to one, an open cube of side \(1+\epsilon\) contains two points differing by a nonzero lattice vector.
This follows by integrating the translated point count on a fundamental parallelepiped, since the cube has volume greater than one.
Their difference has squared length at most \(d(1+\epsilon)^2\).
Use (4) and let \(\epsilon\downarrow0\).

For fixed \(L\) and bounded \(c\), take \(t=\log(1/\mu)\) and, for sufficiently large \(t\), put
\[
           m=d\left\lfloor\min(e^{t/2},t/c)\right\rfloor .
\]
Then, with no restriction on power degrees,
\[
            \log F_m(P,c)\gg t\min(t,\log(t/c)).                     \tag{7}
\]
Indeed \(m\ge2d\) and the [long interval estimate](Yin_C_G0933_v198.md#statement) gives \(d^{-1}\log\det(R_m R_m^\top)\gg t\log(m/d)\).
The binomial coefficient costs at most \(1+\log(m/d)\) after normalization by \(d\), by bounding the coefficient in \((1+d/m)^m\).
The remaining cost is at most \(2t\).
Since \(t/c\to\infty\), these losses are of lower order.
In particular \(\log F\gg_\epsilon t^2\) if \(c\le\mu^\epsilon\) for any fixed \(0<\epsilon<1\).

By the [double construction in standard coordinates](Yin_C_G0959_v7.md#size), for every \(P\) there are presentations with \(a=2,\ L=2,\ p+\nu\le11d+11\) and \(c\le3\mu\) satisfying (2) for either of its two rules.
Use \(J=\{0\}\) for the projection rule and \(J=\{0,1,2,3,4\}\) for the powers rule.
In every such presentation along a shrinking sequence, both \(R\) and \(E\) satisfy
\[
       \min(R,E)\gg F\log(2d/F),\qquad \log F\gg t^2 .                \tag{8}
\]
In fact \(N\ge d\ge F\) and one may take \(s\) a fixed small fraction of \(F\), rounded down.
The first inequality holds also with the longer length from [C958 v3, (3)](Yin_C_G0958_v3.md#scale) under its hypotheses, now with \(\log F\ge(1-o(1))k\log k\).
For a projection, \(E_I(M^2)\) itself has the same lower bound by (3), since the cost at exponent zero vanishes.

In the same dimension range let \(B=\max_{i,j}|M_{ij}|\).
There are at most \(2r\) Euclidean singular values above one by the decomposition used in (5), and the operator norm is at most \((11d+11)B\).
Thus if \(r=o(F/\log F)\), then \(\log B/\log d\to\infty\).
Indeed
\[
       \frac{\log(2d/F)}{\log d}\ge \frac{\log2}{\log F}
\]
for \(d\ge F\ge2\), and (8) bounds \(2r\log((11d+11)B)\) from below.
This conclusion applies in particular to Salem inputs, where \(r=1\).
Even an upper bound only polynomial in the degree for these filtered presentations would have consequences in that range.
The existence of a presentation in linear dimension gives no such control of its entries.

<a id="attribution"></a>
## The volume comparison

The initial cube argument in [the linear dimension application](#application) is the strict volume case of Blichfeldt's theorem.
See [Fukshansky's notes](../audits/literature/Fuk19/readme.md#edition), §1.3, the proof of Theorem 1.3.1 on printed p. 10 and the general lattice formulation on p. 11.
Changing to covolume one lattice coordinates preserves volume, and the strict inequality only uses the translated pieces.
This identifies the established result proved here by integration.
[R2475](../audits/reviews/Yin_R_G2475_v1.md#finding) identified the missing attribution in the original submission.

## Assessment history

### Decision sparse-sums

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:36 |
| status | proved |
| reason | I accept the proof and isolated review. The metric estimate survives every standard splitting. The Euclidean estimate uses the specified relation between the negative plane and the coordinates. I supplied the omitted attribution after the reviewed argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Distances and labels](#statement) | Two estimates including arbitrary multiplicity and the specified periodic exponents. |
| argument | [Cross pairings](#cycles) | Simple cyclic modules and the totally isotropic space from all short vectors. |
| argument | [Packing](#packing) | Separation, projection and the distance in any standard basis. |
| argument | [Labels](#labels) | Entropy of integral negative coordinates via the singular values. |
| argument | [Collisions](#collision) | The necessary labels for each signed sum. |
| argument | [Direct estimate](#comparison) | Volumes for the four groups of powers. |
| statement | [Linear dimension](#application) | Logarithmic growth with arbitrary power degrees and superpolynomial entries at sufficiently few exterior roots. |
| argument | [Choice of length](#application) | Volume bound, control of the two losses and consequences for each rule. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#bound) | Compression cost and exterior expansion. |
| dependency | [C958 v3](Yin_C_G0958_v3.md#statement) | Orbit bound in an arbitrary metric. |
| dependency | [C958 v3](Yin_C_G0958_v3.md#scale) | Short and long lengths at the indicated costs. |
| dependency | [C933 v197](Yin_C_G0933_v197.md#statement) | Short bound without power hypotheses. |
| dependency | [C933 v198](Yin_C_G0933_v198.md#statement) | Interpolation on the longer interval for all power degrees. |
| dependency | [C959 v7](Yin_C_G0959_v7.md#size) | Two copies and linear dimension for both tests. |
| dependency | [C960 v1](Yin_C_G0960_v1.md#entropy) | Counting entropy inequality. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Singular value formula on exterior powers. |
| dependency | [Hig03](../audits/literature/Hig03/Yin_U001.md#compression) | Singular values and the block across the two signs. |
| support | [C959 v5](Yin_C_G0959_v5.md#statement) | Earlier bilinear realization for comparison. |
| support | [Blichfeldt](#attribution) | Attribution only for the strict volume argument. |
| review | [R2475](../audits/reviews/Yin_R_G2475_v1.md#finding) | Independent review through the linear dimension application and source check for the volume argument. |

## Current assessment

[Selected decision](#decision-sparse-sums)
