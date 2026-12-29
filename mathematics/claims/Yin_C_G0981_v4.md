---
author: Yin
---

# Two sharp thresholds for a rational function supported on conjugate roots

<a id="statement"></a>
## Separate costs for one and for several zeros or poles

On 29 December 2026 UTC I investigated [the cost of selecting conjugate factors](../strategies/Yin_S_G0059.md#selection) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I asked a research delegate to test arbitrary algebraic scalings at the second threshold.
We independently obtained the lower bound.
The proof here tests two angular coordinates by the sign of a linear combination of cosines.
A single test works for either choice of signs and all multiplicities.

Take a nontorsion reciprocal algebraic unit \(x\) of degree \(d\to\infty\), with [logarithmic measure and absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) related by \(\mu=m(x)=d h(x)\le M\) for fixed \(M\).
Assume every positive power still has degree \(d\).
Write the conjugates in inverse pairs, called labels.
For each conjugate \(y\) we may choose at most one point \(\beta\) with
\[
                        \beta^v=y^u\qquad (u,v\in\mathbb Z_{>0}) .                   \tag{1}
\]
The exponents may vary and have no prescribed bound.
This includes arbitrary torsion multiples of positive rational powers, by raising to a further power.
All points are algebraic units.
No two positions give points of torsion quotient, since conjugates have equal positive height, distinct conjugates have nontorsion quotient and the powers in (1) are positive.

Take a nonempty finite set \(S\) of these points and assume
\[
           \delta=\sum_{\beta\in S} h(\beta)\longrightarrow0 .
\]
For \(a_\beta\in\mathbb Z\setminus\{0\},\ j\in\mathbb Z\) and nonzero algebraic \(\lambda\), put
\[
 F(z)=\lambda z^j\prod_{\beta\in S}(z-\beta)^{a_\beta},\qquad
                   m_*=\sum_{\beta\in S}|a_\beta|.
\]
Thus \(\delta\) is computed without multiplicities.
Use the [joint torus height](Yin_C_G0904_v282.md#statement) \(T(F)\) of the reduced pair.
The following conclusions hold uniformly as \(d\to\infty,\ \delta\to0\).

* If \(T(F)\) stays bounded then \(m_*\) stays bounded.
* With \(f(z)=\log|1-z|\) and probability arclength \(\nu\) on the circle, put
\[
 c_0=\tfrac12\int |f|\,d\nu,\qquad c_1=\frac{7\zeta(3)}{2\pi^2}.
\]
Then \(c_0<c_1<2c_0\), and
\[
 \liminf T(F)\ge c_0,\qquad
 m_*\ge2\ \Longrightarrow\ \liminf T(F)\ge c_1.                                   \tag{2}
\]
* The first endpoint is approached exactly when \(m_*=1\) eventually and \(h(\lambda)\to0\).
For a simple zero and a simple pole, the second is approached exactly when \(h(\lambda)\to0\).

This applies to arbitrary integral multiplicities on all or any of the original conjugates on [shrinking strict records](Yin_C_G0933_v35.md#records) since then \(\delta\le\mu\to0\).
It also gives both sharp constants without assuming such records exist, as [the examples](#examples) below show.

<a id="support"></a>
## A uniform bound on the total multiplicity at bounded cost

Use the [alternating blocks](Yin_C_G0345_v270.md#statement) of \(b\gg_M d/(\log(3d))^{212}\) labels and the [pure permutations](Yin_C_G0953_v1.md#inputs) on their representatives.
We extend the [evaluation determinant argument](Yin_C_G0904_v287.md#rank) to points with unrelated radical denominators.

First, if \(\beta_1,\ldots,\beta_s\) come from distinct labels with \(s\) bounded, then for any nonzero integer \(n\),
\[
 [E_i(\beta_i^n):E_i]\ge b-s+1,\qquad
             E_i=\mathbb Q(\beta_1,\ldots,\beta_{i-1}).                             \tag{3}
\]
Indeed on the block of \(\beta_i\) take the pure alternating group on the labels other than those used earlier, fixing all remaining roots.
Take its full inverse image under restriction from a finite normal extension containing the splitting field, the points and the roots of unity of the orders \(v\) used in (1).
Its second derived subgroup still maps onto the pure group by perfectness, since the latter acts on at least five positions for large \(d\).
Here we use the [alternating group properties in the block argument](Yin_C_G0345_v270.md#partition).
This second derived subgroup fixes the earlier \(\beta_j\).
In fact the first derived subgroup fixes the roots of unity, and acts on each earlier \(\beta_j\) by multiplication by such a root since the corresponding \(y\) is fixed.
This action is abelian.
Moving the current label now gives at least \(b-s+1\) images of \(\beta_i^n\), since their \(v\)-th powers come from distinct conjugates of \(y^{un}\).

Suppose \(T(F)\le H\) and drop the monomial \(z^j\), which does not affect the height.
Write the result as a reduced polynomial pair.
By [the sparse presentation theorem](Yin_C_G0904_v284.md#statement) there are two nonzero Laurent polynomials \(U,V\) representing this same fraction with at most \(N=N(H)\) terms in total.
Each has exponent span at most \(2Nm_*\) since the original degrees are at most \(m_*\).
A nonzero point of multiplicity \(r\) on either side of the reduced pair must have multiplicity at least \(r\) in the corresponding sparse entry.
A Laurent polynomial with \(l\) terms has order at most \(l-1\) at any nonzero root, since applying \((z\,d/dz)^i\) for \(0\le i<l\) gives a Vandermonde matrix on the distinct exponents.
Hence \(m_*\le N|S|\).

If \(|S|\ge 8N\), at least half the points have height at most \(2\delta/|S|\).
At least \(|S|/4\) of these occur in one of \(U,V\), and at most two points belong to each label.
Thus for the actual number \(l\le N\) of terms of this entry we can take \(l\) distinct such labels and one such point on each.
For the exponents \(e_1,\ldots,e_l\) of this entry, consider the matrix of values \(\beta_i^{e_j}\) on these \(l\) points.
In row \(i\) the pairwise quotients have height at most \(4N^2\delta\), using [height under powers](Yin_C_G0933_v4.md#weights), and degree at least \(b-l+1\) over \(E_i\) by (3).
Thus the entries of row \(i\) are linearly independent over \(E_i\), by the [relative independence criterion](Yin_C_G0904_v271.md#statement) since \(4N^2\delta\le1/(16l^2)\) and \(b-l+1\ge64l^2\log(2l)\) eventually.
If row \(i\) were a complex linear combination of the preceding rows, take a nonzero vector over \(E_i\) annihilated by those \(i-1<l\) rows.
The same vector would give a forbidden dependence in row \(i\).
Thus the matrix is invertible, yet it annihilates the nonzero vector of coefficients.
This proves \(|S|<8N\) and \(m_*<8N^2\) eventually.

<a id="angles"></a>
## Three angular coordinates suffice

Take uniform embeddings \(\sigma\) of a common number field and an independent uniform circle point \(z\).
Put
\[
  w_\beta=\frac{\sigma\beta}{|\sigma\beta|},\qquad U_\beta=z\overline{w_\beta}.
\]
For any choice of up to three distinct points in \(S\), their \(U_\beta\) tend jointly in distribution to independent uniform circle points.

Indeed consider a nonzero integer frequency vector \(n\) on the chosen points.
If its entries have nonzero sum, averaging the character in \(z\) gives zero.
Otherwise \(A=\prod\beta^{n_\beta}\) is nontorsion.
To see this, if a label occurs just once in the support, raise \(A\) to a common multiple of the denominators \(v\) and move that label by a pure three-cycle with two unused labels.
The quotient of the transform by the original power of \(A\) is a nonzero power of a nontorsion quotient of conjugates.
If there is no such label, just two points occur from the same label, with opposite nonzero frequencies, so the assertion follows from their nontorsion quotient.

For fixed \(n\), the absolute height of \(A\) tends to zero.
Its degree tends to infinity since units of bounded degree and height give only finitely many minimal polynomials by the elementary symmetric formulas, and height zero would imply [torsion](Yin_C_G0904_v282.md#parameters).
Thus the [angular mean bound](Yin_C_G0904_v271.md#phases) over \(\mathbb Q\) makes the character average tend to zero.
Trigonometric approximation by products of Fejér kernels as in [the inverse pair calculation](Yin_C_G0904_v287.md#inverse) gives the assertion.

Every coordinate is exactly uniform by averaging in \(z\).
Thus the convergence also holds for a single factor \(f(U_\beta)\) times any of the bounded signs used below on the same tuple.
First truncate \(f\) with arbitrarily small integral error.
Approximate each sign by a continuous function away from a small neighborhood of its zero set, which has product measure zero.
The probability of that neighborhood can be bounded using a continuous majorant with arbitrarily small integral.
All these conclusions are uniform, since the argument applies to every sequence of choices.

<a id="scalar"></a>
## The finite cost of a scalar and two tests at infinity

Let \(t_\sigma=\log|\sigma\lambda|\) and put
\[
  B=\sum_{v\ {\rm finite}} d_v\big|\log|\lambda|_v\big|,
  \qquad
  B\ge|\mathbb E_\sigma t_\sigma|,\qquad
  B+\mathbb E_\sigma|t_\sigma|=2h(\lambda)
\]
by the product formula with [local degree weights](Yin_C_G0933_v4.md#weights).
As in the [calculation for disjoint factors](Yin_C_G0904_v287.md#pairing), we have
\[
  2T(F)=\sum_\beta |a_\beta|h(\beta)+B+
          \mathbb E_{\sigma,z}\left|t_\sigma+
                        \sum_\beta a_\beta\log|z-\sigma\beta|\right| .             \tag{4}
\]
Indeed the two unscaled monic entries have coefficient maxima one at all finite places since all roots are units after dropping \(z^j\).
Use \(2\max(u,v)=u+v+|u-v|\) for the logarithms, the product formula for the scalar and the [circle mean](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for each linear factor.
For \(r>0\) the function
\[
                 \log|z-r|-f(z)-\tfrac12\log r
\]
is nonnegative almost everywhere by squaring the distances and has integral \(\tfrac12|\log r|\).
Thus replacing \(\log|z-\sigma\beta|\) by \(f(U_\beta)\) costs at most \(\big|\log|\sigma\beta|\big|\) in integral norm.
For bounded \(m_*\), (4) consequently gives
\[
        2T(F)=B+\mathbb E\left|t_\sigma+\sum_\beta a_\beta f(U_\beta)\right|+o(1)    \tag{5}
\]
since \(\mathbb E_\sigma\big|\log|\sigma\beta|\big|=2h(\beta)\).
For lower bounds it suffices to work on subsequences of bounded \(T(F)\), where the [multiplicity bound](#support) applies.

For independent uniform \(U,V\), the [difference integral](Yin_C_G0147_v22.md#constant) gives \(\tfrac12\mathbb E|f(U)-f(V)|=c_1\).
Since \(f\) has mean zero and takes values on both sides of almost every value in its law with positive probability, conditioning on \(U\) gives \(c_1>c_0\).
The triangle inequality is strict on pairs with the same nonzero sign, giving \(c_1<2c_0\).

For any selected index \(i\), write \(s_i=\operatorname{sgn} a_i\).
Test the absolute value in (5) against \(s_i\operatorname{sgn} f(U_i)\).
The test has mean \(s_i/3\) for each embedding since the arc where \(f<0\) has probability \(1/3\).
The scalar contributes at worst \(-B/3\).
All other coordinates contribute \(o(1)\) by the [angular limit](#angles) for pairs and the zero mean of \(f\).
Thus \(T(F)\ge |a_i|c_0-o(1)\).

For two distinct indices \(i,j\) test instead against
\[
                    g=\operatorname{sgn}(-s_i\Re U_i-s_j\Re U_j).
\]
Its mean in \(z\) vanishes for every embedding by \(z\mapsto-z\), taking the sign of zero to be zero.
All other coordinates contribute \(o(1)\) by the angular limit for triples.
Under the limiting law,
\[
                 s_i g = \operatorname{sgn}\big(f(U_i)-f(-s_i s_j U_j)\big)
\]
almost surely, since \(f\) decreases as the real part increases.
The two terms inside the sign are independent with the same law, so exchangeability gives \(\mathbb E[s_i g f(U_i)]=c_1\).
The same argument applies to \(j\).
Consequently \(2T(F)\ge c_1(|a_i|+|a_j|)-o(1)\).
A repeated single point costs at least \(2c_0-o(1)\).
These estimates prove (2).

<a id="endpoints"></a>
## When the scalar can be ignored

At the first limit (2) requires a single simple point eventually.
In this case let \(Y=\pm f(U)\) with the appropriate sign and \(U\) uniform, and let \(q(t)=\mathbb E|Y+t|\).
Thus \(q(0)=2c_0\) and \(q'(0)=\pm 1/3\).
For an absolute constant \(c>0\),
\[
                q(t)-q(0)-q'(0)t\ge c\min(t^2,|t|).                               \tag{6}
\]
Indeed \(Y\) has continuous positive density near zero since the two zeros of \(f\) are simple.
Integrating the change of slope gives the quadratic bound near zero, and convexity extends a linear bound beyond this neighborhood.
Conditioning in (5) on the embedding and using \(B\ge|\mathbb E t_\sigma|\) gives
\[
  2T(F)\ge 2c_0+\tfrac23 B+
                 c\mathbb E_\sigma\min(t_\sigma^2,|t_\sigma|)-o(1).
\]
At this limit \(B\to0\) and \(\mathbb E_\sigma|t_\sigma|\to0\), by Cauchy–Schwarz on the part with \(|t_\sigma|\le1\).
Conversely \(h(\lambda)\to0\) suffices by the triangle inequality in (5).

For a simple zero and a simple pole, let \(D=f(U_1)-f(U_2)\).
For each embedding \(z\mapsto w_1w_2\bar z\) exchanges the two distances, so
\[
  \mathbb E_z|D+t|-\mathbb E_z|D|
       =\mathbb E_z(|t|-|D|)_+\gg\min(t^2,|t|).
\]
Indeed \(D\) vanishes at the midpoint of a longer arc between \(w_1,w_2\), with angular derivative uniformly bounded within angular distance \(\pi/4\) of this midpoint.
Integrate where \(|D|\le|t|/2\) on an interval of length at least a constant times \(\min(|t|,1)\).
For coincident points the inequality holds directly.
Since \(\mathbb E|D|\to2c_1\) by [the angular limit](#angles), (5) now gives the second equivalence by the same reasoning.

<a id="examples"></a>
## Attainment without shrinking measures

Use the [fixed measure family](Yin_C_G0980_v14.md#family) of degrees \(2k\) for powers \(k\ge4\) of two, with \(\mu=2\log(9+4\sqrt5)\) and no torsion quotient of distinct conjugates.
Take \(x\) to be any one root.
The functions \(z-x\) and \((z-x)/(z-x^{-1})\) have \(\delta\le 2\mu/d\to0\) and scalar one.
Their limits are \(c_0\) and \(c_1\), respectively.

## Assessment history

### Decision thresholds

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:37 |
| status | proved |
| reason | I accept the bounds and the two stated endpoint equivalences for entire sequences. The degree argument fixes the earlier radicals without bounding their denominators. The two tests handle arbitrary scalars, and the examples realize both constants unconditionally. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses, uniform quantifiers, costs, endpoint conditions and record application. |
| argument | [Multiplicity](#support) | Radical degrees, sparse orders, label count and determinant contradiction. |
| argument | [Angles](#angles) | Characters on up to three points and convergence with logarithms and signs. |
| argument | [Scalar](#scalar) | Exact cost, uniform radial error, constants and both tests for all signs. |
| argument | [Endpoints](#endpoints) | Both directions, including uniformity in the phases and scalar tails. |
| argument | [Examples](#examples) | Admissibility and attainment of both limits. |
| support | [Height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, logarithmic measure and field weights. |
| dependency | [Joint height](Yin_C_G0904_v282.md#statement) | Formula (1) for the reduced Laurent pair. |
| dependency | [Height zero](Yin_C_G0904_v282.md#parameters) | Torsion criterion for nonzero algebraic numbers. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Reciprocity, unit property and preservation of degree on shrinking records. |
| dependency | [Blocks](Yin_C_G0345_v270.md#statement) | Growth of the block size and independent alternating actions. |
| dependency | [Alternating groups](Yin_C_G0345_v270.md#partition) | Perfectness for the remaining sufficiently large sets of positions. |
| dependency | [Pure actions](Yin_C_G0953_v1.md#inputs) | Permutations of oriented representatives fixing all other roots. |
| support | [Evaluation comparison](Yin_C_G0904_v287.md#rank) | Earlier field tower and kernel argument for original roots. |
| dependency | [Sparse presentation](Yin_C_G0904_v284.md#statement) | Field-independent term bound and support inclusion in (2). |
| dependency | [Local weights](Yin_C_G0933_v4.md#weights) | Product formula, normalized valuations and height under powers. |
| dependency | [Relative independence](Yin_C_G0904_v271.md#statement) | Joint degree and height thresholds over each preceding field. |
| dependency | [Phase means](Yin_C_G0904_v271.md#phases) | Inequality (3) over the rationals for each fixed character. |
| dependency | [Inverse pair comparison](Yin_C_G0904_v287.md#inverse) | Fejér approximation and radial replacement for the earlier pair. |
| support | [Pair cost comparison](Yin_C_G0904_v287.md#pairing) | Formula (9) for disjoint monic factors and its extension to multiplicities. |
| dependency | [Circle mean](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) for linear factors including boundary zeros. |
| dependency | [Difference integral](Yin_C_G0147_v22.md#constant) | Product Haar quantile integral and odd-frequency sum. |
| dependency | [Fixed measure](Yin_C_G0980_v14.md#family) | Reciprocal irreducible family, degree, measure and absence of torsion quotients. |
| review | [R2701](../audits/reviews/Yin_R_G2701_v1.md#finding) | Independent full review including the radical fields, sequential uniformity, both scalar conditions and the hypotheses of each direct input. |

## Current assessment

[Selected decision](#decision-thresholds)
