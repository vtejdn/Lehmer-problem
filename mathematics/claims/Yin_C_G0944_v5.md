---
author: Yin
---

# Relative ramification for a sparse equation of small projective height

<a id="origin"></a>
## Why allow denominators and a ramified base

I developed this extension for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
Two strategy delegates proposed retaining the embedding of a moving cyclotomic field in the critical point argument and varying the size of rational integer coefficients.
To apply the same method to all relations over the abelian closure one needs to allow coefficients of small projective height in a field that may have large conductor.
A power basis of roots of unity need not be available in the actual field of definition.
Also the loss from passing from absolute to relative discriminants could be as large as the desired lower bound.
We charge good contacts only at places unramified in the base.
For the auxiliary fields we use a relative discriminant estimate with an additive cost for the base field.
For the equation we retain the finite part of the projective height throughout.

<a id="statement"></a>
## The relative estimate

Use the [height, absolute value and discriminant conventions of ND26](../audits/literature/ND26/Yin_U002.md#nd26-u002-statement), with natural logarithms.
For a number field \(K\) of absolute degree \(e\) and a place \(v\) over \(p\) put \(n_v=[K_v:\mathbb Q_p]/e\), taking the usual archimedean modulus and \(\mathbb Q_\infty=\mathbb R\).
Write
\[
  \delta_K=e^{-1}\log|\operatorname{Disc}K|,\qquad
  h_1(c)=\sum_v n_v\log A_v(c)
\]
for a nonzero vector \(c\) over \(K\), where \(A_v\) is the largest coefficient modulus at finite places and their sum at infinity.
This height is invariant under scaling.
Write \(h\) for the absolute logarithmic Weil height.

Fix \(t\ge3\) and consider a sequence of equations
\[
   P(T)=c_0+\sum_{j=1}^{t-1} c_j T^{a_j},\qquad
   c_j\in K^\times,\quad 0<a_1<\cdots<a_{t-1}=N,\quad
   \gcd(a_1,\ldots,a_{t-1})=1 .
\]
Let \(z\) be a nontorsion simple root with no nonempty proper vanishing subsum.
Set \(L=K(z)\), \(d=[L:K]\).
Assume
\[
  N\longrightarrow\infty,\qquad
  \log e+\delta_K=O(\log N),\qquad h_1(c)=o(\log N),
  \qquad d\gg N/(\log N)^5 .                                           \tag{1}
\]
Neither \(K\) nor the \(c_j\) need be fixed.
Then
\[
 \boxed{\quad
   \delta_L-\delta_K\ge
          \log N-O\big(1+\log\log N+h_1(c)\big).
       \quad}                                                         \tag{2}
\]
In particular, for the minimum \(H\) of \(z\) over \(K\), with the [finite discriminant functional of ND26](../audits/literature/ND26/Yin_U003.md#nd26-u003-statement),
\[
                 D_K(H)\ge (1-o(1))d\log N .                            \tag{3}
\]
Constants may depend on \(t\) and the bounds in (1).
The implication uses [the asymmetric height estimate (2.1)](../audits/literature/ND26/Yin_U001.md#nd26-u001) at its recorded scope and the [direct closed-disc calculation](Yin_C_G0940_v1.md#statement).
In particular the [verification limits of the Witt input](../audits/literature/Ser26/Yin_U001.md#verification) apply.

<a id="labels"></a>
## The chosen root and the auxiliary points

We adapt the [labelled proof for cyclotomic fields](Yin_C_G0944_v1.md#statement) of the estimate originating in [ND26, printed pp. 11–20](../audits/literature/ND26/Yin_U002.md#nd26-u002), in the indicated edition, making the changes below.
Divide all coefficients by \(c_0\) so that \(c_0=1\).
Each \(A_v(c)\ge1\) and \(h(c_j)\le h_1(c)\).
Take the fixed simplex support for
\[
            F(X)=1+\sum_{j=1}^{t-1}c_jX_j,\qquad
            u=(a_1,\ldots,a_{t-1})^t,\qquad R=D_uF .
\]
Here \(D_b=\sum b_jX_j\partial_{X_j}\).
The Euclidean size of \(u\) is between \(N\) and \(\sqrt t N\), a bounded change of scale in that proof.
Use the sup norm as in [C944 v1](Yin_C_G0944_v1.md#lattice) in the estimates below.
The exponent gcd \(q\) on p. 15 equals one.
There is no required lower bound for the shortest relation on \(u\).
Distinct exponents, the nonzero proper subsums and simplicity, which need that hypothesis in §3.1, are given here.
Across a gap of length at least \(N/(t-1)\) divide the upper terms by the monomial at the beginning of that block.
At \(|z|_v>1\) use the lower terms instead.
As in the [gap estimate](../audits/literature/ND26/Yin_U002.md#nd26-u002-simple), the product formula for this nonzero subsum gives
\[
                    Nh(z)\le(t-1)h_1(c).
\]
In particular the heights of the coordinates of \(\beta=z^u\) are \(O_t(h_1(c))\).
Also \(R(\beta)=zP'(z)\ne0\).

Count all \(ed\) embeddings of \(L\) at each rational place, keeping the embedding \(\sigma\) of \(K\) in each label.
Use the same reduced basis, indices \(i\), lengths \(\ell_i\) and direction \(h_i\) as in [§3.2](../audits/literature/ND26/Yin_U002.md#nd26-u002-curves).
For the [plane coordinates](Yin_C_G0944_v1.md#critical) we have \(M_i\asymp_t N/\ell_i\), and the degrees in \(x,y\) after clearing monomials are \(O_t(B), O_t(C)\) with \(BC\asymp_t M_i\) in the notation there.
Use the retained indices \(\ell_i\ge(\log N)^{B_0}\) with \(B_0=10(C_*+10)\), up to the bounded change of size above.
The coefficient sizes of the short direction vectors used in (3.6) are at most a fixed power of \(\log N\).
None of these choices uses any value of \(c_j\).
For each \(\sigma\) use its own coefficients \(\sigma c_j\).

For each \(i\) count the critical points \(r=T_r^u S_r^{h_i}\) of the source with the label \(\sigma\) attached, including when coefficients from different embeddings coincide.
The conditions are \(F(r)=R(r)=0\), \(A_i(r)=D_{h_i}F(r)\ne0\), with the embedded coefficients.
At fixed \(S_r\) the equation in the \(T\) coordinate is a nonzero Laurent polynomial with distinct powers.
The order \(j_r\) of its zero at \(T_r\) is at least two and less than \(t\) by the Vandermonde determinant on the exponents.
Write \(L_r\ne0\) for its first nonzero Taylor coefficient in the variable \(T/T_r-1\).
The \(S\) derivative is nonzero and the graph as a function of \(T\) has finite order of contact with \(S=S_r\), so the critical point is isolated as in §3.2.
Each labelled orbit has size
\[
           [E_r:\mathbb Q],\qquad E_r=\sigma(K)(r),
\]
since fixing the label fixes \(\sigma(K)\) pointwise and fixing \(r\) then fixes the generated field.

<a id="minor"></a>
## Projecting the critical points without clearing denominators

We claim, with the sum for each \(i\) running over its labelled points, that
\[
  \begin{split}
   \#\{(\sigma,r)\}&\ll_t e M_i,\\
   \sum_{\sigma,r}\left(\sum_k h(r_k)+h(A_i(r))+h(L_r)+\delta_{E_r}\right)
              &\ll e M_i\log N .
  \end{split}                                                         \tag{4}
\]
Write \(k=\sigma(K)\) when working in one copy of the ground field.
First construct a single nonzero maximal Sylvester minor \(W\in K[x]\) for the projection onto \(x\) in the [elimination argument](Yin_C_G0944_v1.md#minor).
The rank computation, with the gcd over \(K[x,y]\), and the loss of rank over each projected value use field operations.
They apply equally to each embedding of the same minor.
In particular its degree is \(O_t(BC)\) and the multiplicity at a projected value bounds the number of isolated points above that value, including in the presence of a common component.
This proves the count.
The coefficients of \(W\) may have denominators.
For its matrix size \(h_0=O_t(C)\), at finite places the coefficients of both plane polynomials have modulus at most \(A_v(c)\) because the factors \(a_j\) in \(D_u F\) are integers.
At infinity their coefficient sums are at most \(N A_v(c)\).
The determinant expansion and the multiplicative upper bound for these norms give
\[
     h_1(W)\le h_0h_1(c)+h_0\log N+\log(h_0!)=O_t(C\log N).
\]
Here \(B,C\ll_t N\) by the covolume bounds and \(B,C\ge1\).

For every nonconstant polynomial \(W\) over \(K\), the sum of the heights of its roots counted with multiplicity is at most \(h_1(W)\).
Indeed over a splitting field the local product of the leading modulus with the maxima of one and the root moduli gives the Gauss norm at a finite place and at most the coefficient sum at infinity by [Jensen's formula](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The leading term drops out by the product formula, and a zero root has height zero.
The bound also holds for a nonzero constant.
Consequently, without a common integer multiple of the coefficients, we have
\[
      \sum_{\sigma,r}h(x(r))\ll_t e C\log N,\qquad
      \sum_{\sigma,r}h(y(r))\ll_t e B\log N
\]
by applying this bound separately for each \(\sigma\) in both projections.
Each \(r_k\) is a monomial in \(x(r),y(r)\) with exponents bounded respectively by \(B,C\).
The coefficients in \(A_i\) and in the Taylor coefficients of orders below \(t\) come from multiplying the \(c_j\) by integers of size \(N^{O_t(1)}\).
At a point this gives heights \(O_t(\log N+h_1(c)+\sum_k h(r_k))\).
This proves all terms in (4) except the field term.

<a id="discriminants"></a>
## A relative basis estimate

Let \(E/k\) have degree \(b\), and let \(\lambda_1,\ldots,\lambda_b\) be any \(k\)-basis.
With \(h_\infty^{\rm pr}(\lambda)\) denoting the projective height computed with the maximum norm at **all** places, we have
\[
             \delta_E\le\delta_k+\log b+2h_\infty^{\rm pr}(\lambda).
                                                                         \tag{5}
\]
For clarity, let \(\mathfrak a=\sum_j\mathcal O_E\lambda_j\) and
\(\Delta=\det(\operatorname{Tr}_{E/k}(\lambda_i\lambda_j))\ne0\).
At each prime of \(k\) the module generated over the local integers by the \(\lambda_j\) lies in the localization of \(\mathfrak a\).
Both have full rank.
The trace discriminant of the larger one is the local relative discriminant times the square of the norm ideal of \(\mathfrak a\).
Indeed after completion the extension is a product of local fields and the fractional ideal is generated by a single element in that product.
Multiplication by it changes the basis determinant by its norm, and the trace determinant by the square of that norm.
The inclusion of the smaller module adds a square of an integral determinant.
Taking absolute norms yields
\[
           |\mathrm N_{k/\mathbb Q}\Delta|
              \ge \mathrm N_{k/\mathbb Q}\mathfrak d_{E/k}
                                (\mathrm N_{E/\mathbb Q}\mathfrak a)^2 .
\]
This uses the relative discriminant ideal \(\mathfrak d_{E/k}\) over the ground field.
For each embedding of \(k\), its value on \(\Delta\) is the square of the determinant of the matrix of the \(b\) extending embeddings on the basis.
The row bound gives
\[
     \log|\mathrm N_{k/\mathbb Q}\Delta|
          \le [E:\mathbb Q]\log b
                  +2\sum_{\tau:E\to\mathbb C}\log\max_j|\tau\lambda_j| .
\]
At the finite places the projective sum multiplied by \([E:\mathbb Q]\) is \(-\log\mathrm N_{E/\mathbb Q}\mathfrak a\).
The [discriminant tower identity](../audits/literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) now proves (5).

For \(E=E_r\) take the [monomial basis over \(k\)](Yin_C_G0944_v1.md#fields) before multiplying by any powers of roots of unity.
The construction only uses the two plane equations over \(k\) and the isolated point, and the underlying argument over \(k\) allows arbitrary coefficients there.
The two exponents in the basis are nonnegative and \(O_t(B)\), \(O_t(C)\).
Thus \(h_\infty^{\rm pr}(\lambda)\ll_t B h(x(r))+C h(y(r))\).
Since \(b\ll_t M_i\) by counting the points over a single embedding, (5) with \(\delta_k=\delta_K=O(\log N)\) proves (4).

<a id="excess"></a>
## A sum over fields

The [height excess and bad-prime calculation](Yin_C_G0944_v1.md#excess) now gives
\[
 \sum_{\sigma,r:S_r\ne1}\mathcal E_{E_r}(S_r)
            \ll eN/(\log N)^5,\qquad
 \sum_{\sigma,r}\frac1{[E_r:\mathbb Q]}
       \sum_{\mathfrak p\ {\rm bad}}\log\mathrm N\mathfrak p
            \ll eM_i\log N.                                          \tag{6}
\]
Here \(\mathcal E\) denotes the [excess in (2.1)](../audits/literature/ND26/Yin_U002.md#nd26-u002-excess).
Indeed \(h(S_r)\le\ell_i\sum_k h(r_k)\), and a nonunit prime for \(S_r\) is a nonunit prime for some \(r_k\).
With \(U=\lceil(\log N)^6\rceil\) the first term of (2.1) after summation costs \(O(eN/(\log N)^5)\).
The other terms cost
\[
        O\big(eM_i((\log N)^{19}+(\log N)^{7C_*}
                                      +(\log N)^{6C_*+1})\big)
\]
by (4) and \(\log [E_r:\mathbb Q]\le\log(e O_t(M_i))=O(\log N)\).
The cutoff \(B_0\) absorbs all three powers of the logarithm.
Keep the same bad primes, including nonunits of any of the original normalized coefficients and primes ramified in \(E_r\) over \(\mathbb Q\).
A nonzero number \(a\in E_r\) has normalized nonunit prime sum at most \(2h(a)\), including denominator primes.
The [primewise different bound](../audits/literature/ND26/Yin_U002.md#nd26-u002-different) charges ramified primes to \(\delta_{E_r}\).
Together with (4) this proves (6).

<a id="places"></a>
## Local scaling at the embedded root

Use \(v(x)=-\log|x|_v\), \(v^+(x)=\max(v(x),0)\) at each place, with \(v(0)=+\infty\).
At a fixed embedding in the completion let \(a_v=\log A_v(\sigma c)\ge0\), writing the weight locally without further factors.
Use [the error in C944 v1, (8)](Yin_C_G0944_v1.md#local) with the following changes.

* At infinity replace \(\log\mathcal H\) by \(\log2+a_v\).
* At a finite place choose \(b_v\) among the embedded coefficients with \(|b_v|_v=A_v(\sigma c)\).
  In every local calculation at this place use \(\widetilde F=\sigma F/b_v\) and its derivatives, which now have integral coefficients.
  Evaluate the subsums and short derivatives in the local error using this normalization.

Call the resulting error \(E\).
It can vanish at a finite place.
The cost of each normalized positive valuation as compared with its original value is at most \(a_v\), since \(v(b_v)=-a_v\).
The zero sets for the short derivatives are unchanged.
All the original nonzero evaluations appearing in this error have heights \(O_t(1+h_1(c)+\log\log N)\) by the gap bound and the size of the short directions.
In fact the integral multipliers in the short derivatives have finite modulus at most one and archimedean logarithmic size \(O_t(1+\log\log N)\).
At every place one can bound the contribution of the vector \(c\) by \(a_v\) before summing.
Since \(\sum_{\iota,v}a_v=ed h_1(c)\) over the embedded roots \(\iota:L\hookrightarrow\overline{\mathbb Q}\) and rational places, we have
\[
          \sum_{\iota,v} E\ll_t ed(1+h_1(c)+\log\log N).                \tag{7}
\]

The [finite Taylor estimate and implicit series](Yin_C_G0944_v1.md#finite) apply to \(\widetilde F\).
In particular the nonzero partial sum selected by Chinese remaindering uses the normalized error, the inverse of the largest monomial makes the series integral, and the leading transverse derivative in the scaled equation is a unit.
All conditions for [C940 v1](Yin_C_G0940_v1.md#statement) are unchanged, including the case \(E=0\).
The local variable can be chosen anew for this scaled equation.
Assignments reach the same algebraic sets of critical points and their labels because scaling changes neither zero set nor order of vanishing.
The derivative we must bound satisfies \(v^+(R(\beta))\le v^+(\widetilde R(\beta))\), suppressing the embedding on the left.
In the identity for \(S_r\ne1\),
\[
                v(F(T_r^u))=v(A_i(r))+v(S_r-1),
\]
the scalar cancels on the two sides.

<a id="contacts"></a>
## Finite charges

At a good contact of order one all the embedded coefficients are units, so \(a_v=0\).
The [tame calculation](Yin_C_G0944_v1.md#tame) puts the prime of \(K\) below this contact over an unramified extension of the rational completion, since the critical field \(E_r\) contains \(\sigma K\) and is unramified there.
In detail, in the unramified critical completion the lifted factor of degree \(j_r\) is Eisenstein and its derivative at the chosen displacement has valuation \((j_r-1)\log p/j_r\).
Further adjoining that unramified completion to the completion of \(L\) preserves the absolute ramification index.
Thus the relative index over the completion of \(K\) is \(j_r\).
The relative different exponent is \(j_r-1\), by the [primewise bound with tame equality](../audits/literature/ND26/Yin_U002.md#nd26-u002-different) and trivial different for the unramified base in the tower.
Counting each such pair of an embedded root and rational prime only once bounds its total cost over all pairs by \(\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}=ed(\delta_L-\delta_K)\).

For all remaining assignments group by \(i,\sigma,r,p\) as in the [Gauss norm estimate](Yin_C_G0944_v1.md#groups).
The scaling is common in each group.
With \(m'=0\) for \(S_r\ne1\) and \(m'=j_r\) otherwise, the difference
\[
        v\big([Z^{m'}]P(T_r(1+Z))\big)
           -\min_j\{v(c_j)+a_j v(T_r)\},\qquad a_0=0,
\]
is unchanged by scaling.
It bounds the sum of positive displacement valuations for the distinct assigned roots, whose multiplicities in the zero sum are bounded by \(t\).
The first nonzero coefficient is evaluated by the displayed identity above or by \(L_r\).
For \(v(S_r)=0\) one has \(N|v(T_r)|\le\sum_k|v(r_k)|\).
The only extra cost over the integral argument, when written for the original coefficients, is at most \(a_v=-\min_j v(c_j)\) per group.
Here the local symbol \(a_v\) refers to the place, and the \(a_j\) in the minimum are the exponents.
Each labelled orbit pays for the sum of these additional costs at finite places by at most \([E_r:\mathbb Q]h_1(c)\).
Indeed its labels run over the embeddings of \(E_r\), and the height computed with the weights of that field agrees with the one over \(K\).
Hence these extra terms sum to \(O_t(eM_i h_1(c))\) for each \(i\).

For every remaining positive order \(k'=\operatorname{ord}_{\mathfrak p}(S_r-1)\) with \(S_r\ne1\) we have \(k'\le2(k'-1)_++\mathbf1_{\mathfrak p\ {\rm bad}}\).
The unnormalized prime sum is paid by summing (6) over the full orbit, exactly as for the additional costs.
Combining (4), (6), (7) and the good contacts gives
\[
  \sum_{\iota,v\ {\rm finite}}v^+(R(\beta))
   \le ed(\delta_L-\delta_K)+
     O\left(ed(1+h_1(c)+\log\log N)+eN/(\log N)^5\right).              \tag{8}
\]

<a id="infinite"></a>
## Infinite charges and the product formula

At infinity use the [local complex inequality](Yin_C_G0944_v1.md#complex) with our \(E\).
The estimates of the function and its derivatives on the fixed polydisc now use \(\sum_j|\sigma c_j|=e^{a_v}\le e^E\).
The lower Taylor coefficient uses the normalized frequency gap in the ordered exponents and the nonzero subsums in \(E\).
The same exponential bounds in \(E\) therefore hold without bounding \(a_v\) by \(\log N\).
In particular the transverse derivative has the same lower bound when \(|R(\beta)|/N\) is small enough to require the implicit function.
All radii in that local argument shrink as \(E\) increases.

The [first radius count](Yin_C_G0944_v1.md#radii) uses only the bounded number of terms and the bounded frequencies \(a_j/N\) in the one-variable exponential sum after normalization by its first derivatives of orders zero through \(t-1\).
The count of exceptional embeddings is still \(O_t(eN/(\log N)^{10})\) by (4).
The additional cost of \(O_t(\log N)\) on those embeddings at the second radius is \(O_t(eN/(\log N)^9)\).
The error proportional to \(E\) at either radius is already in (7).
At the [smaller radius](Yin_C_G0944_v1.md#jensen) the error in the expansion transverse to the critical point is bounded by \(N^2\exp(O_t(E))|\xi|^2\) in the notation of that argument, since the coefficient sum at this embedding is at most \(\exp E\).
The displacement \(\xi\) is exponentially small in a sufficiently large multiple of \(E+\log N\).
Thus the lower estimate of the nonzero constant term used there persists.

For the grouped Jensen estimate use the boundary bound on \(|Z|=N^{-2}\)
\[
 \log\left|Z^{-m'} F(T_r^u(1+Z)^u)\right|
       \le a_v+O_t\left(\log N+\sum_j|\log|r_j||\right).
\]
Indeed \(T_r^u=r S_r^{-h_i}\), \(\|h_i\|_\infty\ll_t N\) and \(N|S_r-1|=o(1)\) on the assigned groups.
The two perturbations of each monomial are bounded factors and the order removed is less than \(t\).
The new cost \(a_v\) is charged only once up to bounded multiplicity per label.
There are \(O_t(M_i)\) points per base embedding, so its contribution over all labels for fixed \(i\) is \(O_t(eM_i h_1(c))\).
The logarithmic losses at the centre remain bounded by the coordinate and derivative terms of (4) and the archimedean part of (6).
We obtain
\[
           \sum_{\iota}\log^-|R(\beta)/N|
            \ll ed(1+h_1(c)+\log\log N)+eN/(\log N)^5.                 \tag{9}
\]
Here \(\log^-|x|=\max(0,-\log|x|)\) for \(x\ne0\).

Apply the product formula to \(R(\beta)\) in \(L\), using the original coefficients with \(c_0=1\).
The left side of (8) bounds the sum of the archimedean logarithms from above even when \(R(\beta)\) has denominators.
That sum is at least \(ed\log N\) minus the left side of (9).
Division by \(ed\) and the lower bound on \(d\) in (1) prove (2).
Finally the [local comparison (4.4)](../audits/literature/ND26/Yin_U003.md#nd26-u003-local) gives
\[
         D_K(H)\ge e^{-1}\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}
                    =d(\delta_L-\delta_K).
\]
This proves (3).

<a id="limits"></a>
## Scope

The proof requires the order of the chosen root to be one and uses the absence of proper zero subsums in the local coefficient estimates.
The field degree and root discriminant enter the excess calculation through (4) and (6).
The result supplies no such hypotheses for an arbitrary equation.

## Assessment history

### Decision projective-ramification

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:54 |
| status | proved |
| reason | I accept (2) and (3) under (1) after R2358 and the separate verification of C944 v1 by R2355.
The denominator charge is taken at each place of the embedded coefficient field and counted once per group in the remaining finite sum.
The relative basis calculation pays for the ground field in the auxiliary heights, while the good contacts contribute directly to the relative different.
The estimate retains the verification scope of ND26 (2.1) and C940 v1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v5](#statement) | Relative ramification and the polynomial discriminant for sparse equations with algebraic coefficients of sublogarithmic projective height. |
| argument | [Chosen orbit](#labels) | The simplex, height, labels and field degrees. |
| argument | [Projection](#minor) | Nonintegral minors and the sum of the heights of the roots at both projections. |
| argument | [Relative bases](#discriminants) | The discriminant of a fractional ideal and the monomial basis. |
| argument | [Excess](#excess) | Uniform height input, excluded primes and dependence on the base. |
| argument | [Local scaling](#places) | Integral normalization of the derivatives at each finite place. |
| argument | [Finite charges](#contacts) | The relative different and the grouped Gauss norms. |
| argument | [Infinite places](#infinite) | Individual errors, both radii, one coefficient cost per label and the product formula. |
| argument | [Scope](#limits) | Required root and field hypotheses. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#statement) | The argument for integral coefficients with embedding labels. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#lattice) | The two-dimensional torus and short direction selection. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#critical) | Isolation and labelled fields. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#minor) | The ranks of the elimination matrices. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#fields) | The monomial basis over the original coefficient field. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#excess) | Summing the excess and the excluded primes. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#local) | The local derivative estimates. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#finite) | The implicit series and assignment of contacts. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#tame) | The primewise charge at good contacts. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#groups) | Grouping the remaining finite contacts. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#complex) | The uniform inequality at infinity. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#radii) | The first count. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#jensen) | Jensen summation at the smaller radius. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The leading coefficient in the circle formula. |
| dependency | [ND26 U002](../audits/literature/ND26/Yin_U002.md#nd26-u002-statement) | The valuation and discriminant conventions. |
| dependency | [ND26 U001](../audits/literature/ND26/Yin_U001.md#nd26-u001) | The asymmetric height estimate (2.1). |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | The scope of the verification evidence. |
| dependency | [ND26 U002](../audits/literature/ND26/Yin_U002.md#nd26-u002-different) | Primewise bounds from the trace dual. |
| dependency | [C940 v1](Yin_C_G0940_v1.md#statement) | The closed-disc zero sum. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-local) | The relative polynomial discriminant estimate. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | The tower identity with its degree weights. |
| support | [R2355](../audits/reviews/Yin_R_G2355_v1.md#finding) | Separate review of the unchanged argument in v1. |
| review | [R2358](../audits/reviews/Yin_R_G2358_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-projective-ramification)
