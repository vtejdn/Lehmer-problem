---
author: Yin
---

# Uniform logarithmic sums after deleting the nearest conjugates

On 29 December 2026 UTC I investigated the [rotation argument](../strategies/Yin_S_G0057.md#rotations) in draft D178 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much a variable target can lower a product of projective distances to a relative orbit after a small number of deletions.
The estimate below allows independent targets at all places, with no bound on the degree of the base field.
The main researcher added a bound from the other side without deleting any conjugates.
Neither estimate by itself supplies a relation among the rotated polynomials.

<a id="statement"></a>
## The estimate over all places

Let \(K\) be a number field and let \(\alpha\ne0\) be algebraic with \(N=[K(\alpha):K]\ge2\).
Use the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and absolute values extending the usual ones on \(\mathbb Q\).
Write \(w_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) for a place \(v\) above \(v_0\).
At each \(v\) take the full list of roots \(\eta_1,\ldots,\eta_N\) of the monic minimal polynomial of \(\alpha\) over \(K\) in an algebraic closure of \(K_v\).
For nonzero coordinate pairs \(p,q\) write
\[
 \|p\|_v=\max(|p_1|_v,|p_2|_v),\qquad
 \delta_v(p,q)=\frac{|\det(p,q)|_v}{\|p\|_v\|q\|_v}.
\]
This depends only on the two projective points, with the representative \((z,1)\) for a finite point and \((1,0)\) for infinity.

Fix an integer \(1\le k<N\).
For a projective point \(t\), order the distances \(d_i=\delta_v(\eta_i,t)\) increasingly, with arbitrary ordering of ties, and put
\[
 R_v(t)=-\sum_{i=k+1}^N\log d_i .
\]
At infinity take all complex projective points.
At finite places allow any valued extension containing the orbit and carrying an extension of the specified absolute value, including a rational function field with a Gauss absolute value.
Then
\[
 \boxed{\quad
 \sum_v w_v \sup_t\max(0,R_v(t))
 \,\le\,
 \frac{2N(N-1)h(\alpha)+N\log(2N)+2N}{2k-1} .
 \quad}                                                               \tag{1}
\]
The positive part is taken after summing the logarithms at each place.
Over the infinite places the weighted sum is the average over the embeddings of \(K\), since conjugating all the points leaves the supremum unchanged.
Deleting up to \(b\) more points at each place increases the right side needed in (1) by at most \(b\log 2\), since \(\delta_v\le2\) at infinity and \(\delta_v\le1\) elsewhere.

In particular put \(H=h(\alpha)+\log(2N)/N\).
As \(N\to\infty\) and \(h(\alpha)\to0\), the choice \(k=\lceil N\sqrt H\rceil\) eventually satisfies \(k<N\), gives \(k/N\to0\) and bounds (1) by \(3N\sqrt H=o(N)\).
Indeed the numerator is at most \(3N^2H\) since \(\log(2N)>1\), and \(2k-1\ge N\sqrt H\).
More generally the right side is \(o(N)\) whenever \(H=o(k/N)\).

<a id="discriminant"></a>
## The common discriminant and the finite places

Use the ordered sum
\[
 D_v=-\sum_{i\ne j}\log\delta_v(\eta_i,\eta_j).
\]
Writing \(\Delta\in K^\times\) for the discriminant of the monic minimal polynomial gives
\[
 D_v=-\log|\Delta|_v+2(N-1)\sum_i\log\max(1,|\eta_i|_v),\qquad
 \sum_v w_vD_v=2N(N-1)h(\alpha).                                      \tag{2}
\]
Indeed the product formula removes the first term.
For each \(v\), a place \(u\) of \(K(\alpha)\) above \(v\) accounts for \([K(\alpha)_u:K_v]\) roots in the second term, giving the height with precisely these weights.
This uses the [relative discriminant calculation](Yin_C_G0901_v208.md#cost) with the full projective normalization, so integrality of \(\alpha\) is unnecessary.
At finite places \(D_v\ge0\), with equality outside finitely many places.
At infinity \(D_v\ge-N\log N\) by [Mahler's discriminant bound](../audits/literature/Mah64/readme.md), since the Vandermonde row at \(\eta_i\) has norm at most \(\sqrt N\max(1,|\eta_i|)^{N-1}\).

For a finite place normalize each coordinate pair to have norm one.
The identity
\[
 \det(p,q)t=\det(t,q)p+\det(p,t)q
\]
for three such pairs gives \(\delta_v(p,q)\le\max(\delta_v(p,t),\delta_v(q,t))\).
Each pair with \(i\le k<j\) therefore contributes at least \(-\log d_j\) in each ordering, and all other contributions are nonnegative.
Thus
\[
                       2kR_v(t)\le D_v .                              \tag{3}
\]
This argument only uses the extended absolute value for the target.

<a id="energy"></a>
## Circular regularization in projective coordinates

At an infinite place omit \(v\) from the notation and write \(g(p,q)=-\log\delta(p,q)\).
For measures write \(E(\lambda,\nu)=\iint g(p,q)\,d\lambda(p)d\nu(q)\) and \(E(\lambda)=E(\lambda,\lambda)\).
We use the [circle regularization of the discriminant](Yin_C_G0345_v194.md#test) with a different radius for each point.

For any real linear combination \(\lambda\) of the circle measures used below, \(E(\lambda)\ge0\).
Indeed the probability \(m\) of uniform arclength on the unit circle satisfies
\[
 \int \log|x-y\zeta|\,dm(\zeta)=\log\max(|x|,|y|)
\]
for \((x,y)\ne(0,0)\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), with \(x=0\) immediate.
Thus \(E(\lambda,m)=E(m)=0\), and subtracting \(\lambda(\mathbb P^1)m\) leaves the energy unchanged.
Choose an affine chart whose point at infinity misses all the finitely many circles.
In that chart the measures have bounded densities on compact circles because the changes of coordinates are Möbius transformations without poles on those circles.
The logarithmic singularity is integrable against each pair of these measures, including coincident circles, by the same circle mean formula.
In these coordinates \(g\) differs from \(-\log|z-w|\) by a constant and a sum of functions of one variable, by writing the original lifts as \(A(z,1)\) for an invertible matrix \(A\).
These extra terms integrate to zero for the measure of mass zero paired with itself.
The [Dirichlet energy identity for signed measures](Yin_C_G0345_v172.md#disk) gives the asserted nonnegativity.

Interchange the two coordinates throughout if necessary so the target has representative \((t,1)\) with \(|t|\le1\).
This preserves all projective distances and includes a target originally at infinity.
Write \(p_i=(x_i,y_i)\) with \(\|p_i\|=1\), so \(d_i=|x_i-ty_i|\).
Set \(r=d_{k+1}>0\), using distinctness of the conjugates and \(k\ge1\).
If \(r>1\) then \(R(t)\le0\), so assume \(r\le1\) and put
\[
 L=\log(1/r),\qquad M_i=\max(d_i,r|y_i|),\qquad Q=-\sum_i\log M_i .
\]
All \(M_i\) are positive and at most two.
For \(i\le k\) we have \(M_i\le r\), while \(M_i=d_i\) for \(i>k\).
In particular
\[
                          Q\ge R(t)+kL .                              \tag{4}
\]

Let \(\sigma\) be the law of \((t+r\zeta,1)\) with \(\zeta\) uniform on the unit circle.
For each \(i\) keep one coordinate of \(p_i\) of modulus one fixed and vary the other by adding \(s_i\zeta\), where \(s_i=M_i/(2N)\).
Let \(\mu_i\) be the resulting probability and \(\mu=\sum_i\mu_i\).
Use the specified lifts separately on each circle in computing
\[
 G_\mu=\sum_i\int\log\|p\|\,d\mu_i(p),\qquad G_\sigma=\int\log\|p\|\,d\sigma(p).
\]
Both are nonnegative, and \(G_\mu\le\sum_i s_i\le1\).

For \(i\ne j\), averaging the logarithm of the determinant of two independent lifts against \(\mu_i,\mu_j\) gives at least \(\log|\det(p_i,p_j)|\) by applying the circle mean formula in each variable.
For \(i=j\) the determinant has modulus \(s_i|\zeta-\zeta'|\), with independent uniform phases, and its mean logarithm is \(\log s_i\).
The analogous mean for \(\sigma\) is \(\log r\).
Consequently
\[
 \begin{aligned}
 E(\mu)&\le D+N\log(2N)+Q+2N G_\mu,\\
 E(\sigma)&=L+2G_\sigma .
 \end{aligned}                                                         \tag{5}
\]
For a lift \(p=(x,y)\) in the support of \(\mu_i\), the mean log determinant against \(\sigma\) is
\[
 \log\max(|x-ty|,r|y|)\le\log(M_i+s_i)
                    \le\log M_i+\frac1{2N}.
\]
Here \(|t|\le1\) and \(r\le1\) control both terms when either coordinate varies.
It follows that
\[
 E(\mu,\sigma)\ge Q+G_\mu+NG_\sigma-\tfrac12 .                         \tag{6}
\]

Combining (5) and (6) in \(0\le E(\mu-k\sigma)\) gives
\[
 (2k-1)Q
 \le D+N\log(2N)+k^2L+2(N-k)G_\mu-2k(N-k)G_\sigma+k .
\]
Thus (4) gives
\[
 (2k-1)R(t)+k(k-1)L\le D+N\log(2N)+2N-k .                             \tag{7}
\]
The choice of \(s_i\) puts the same \(Q\) in the diagonal contribution and the mixed term, so this estimate holds even for \(k=1\) and arbitrarily small \(r\).
Since \(D+N\log(2N)+2N-k>0\), dropping the \(L\) term bounds \(\max(0,R(t))\) also when \(r>1\).
Summing this last bound and (3) with the weights in (2), and using \(\sum_{v\mid\infty}w_v=1\), proves (1).

<a id="upper"></a>
## An upper bound for the full product

At each place use the original product and allow \(\log0=-\infty\).
For \(0<r\le1\) and any real \(a>0\),
\[
 \sum_v w_v\sup_t\max\left(0,\sum_{i=1}^N\log d_i\right)
 \le \frac{2N(N-1)h(\alpha)+N\log N+2N}{2a}
       +\frac a2\log(1/r)+1+(N+a)r .                                \tag{8}
\]
Indeed finite places give zero on the left.
At each infinite place choose the chart as before and let \(\sigma\) be the same target circle measure, now with the prescribed radius \(r\).
Use \(s_i=1/N\) throughout, so \(G_\mu\le1\) and \(G_\sigma\le r\).
The diagonal estimate now gives
\[
                       E(\mu)\le D+N\log N+2N.
\]
If every distance is positive, Jensen's formula in both variables gives
\[
              E(\mu,\sigma)\le -\sum_i\log d_i+1+Nr .
\]
Thus \(0\le E(\mu+a\sigma)\) gives the claimed local majorant with \(D\) in place of \(2N(N-1)h(\alpha)\).
It is positive even when the product vanishes, by the Vandermonde bound.
Sum over the infinite places and use (2) and the nonnegativity of the finite \(D_v\) to obtain (8).

In particular when \(H\to0\), take \(r=\sqrt H\) and \(a=N\sqrt{H/\log(2/H)}\).
Then (8) divided by \(N\) is
\[
                               O\big(\sqrt{H\log(2/H)}\big).
\]
In this same range put \(k=\lceil a\rceil\).
One has \(a\to\infty\), since \(H\ge\log(2N)/N\), and \(k/N\to0\).
Thus the bound (1) with these fewer deletions has the same order as this last upper bound after division by \(N\).
This choice permits a further loss of order \(\log(2N/k)\) per deleted point while retaining that order for the normalized error.

## Assessment history

### Decision orbits

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:07 |
| status | proved |
| reason | I accept the bounds on both sides. Matching each radius to its truncated distance gives the deletion estimate even with just one point removed, and the same energy inequality with positive mass bounds the full product above. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All relative orbits, both estimates (1) and (8), further deletions and simultaneous limits. |
| argument | [Discriminant and finite places](#discriminant) | Ordered pairs, weights, denominators, finite support, Vandermonde bound and arbitrary valued extensions in (2)–(3). |
| argument | [Projective energy](#energy) | Circle integrability, change of chart, zero-mass reduction, variable radii, mixed term, (4)–(7) and summation. |
| argument | [Full product](#upper) | Every positive parameter and allowed radius, zero products, (8), simultaneous asymptotics and the deletion error budget. |
| dependency | [Absolute height](../audits/literature/BGH21/Yin_U001.md#normalization) | Local degree weights and absolute values for any field containing the element. |
| dependency | [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros, with the center-zero case evaluated separately. |
| dependency | [Signed energy](Yin_C_G0345_v172.md#disk) | Nonnegativity for compactly supported real signed measures of zero mass and finite logarithmic energy. |
| review | [R2643](../audits/reviews/Yin_R_G2643_v1.md#finding) | Isolated independent review of the orbit normalization, both local arguments, summation and parameters. |

## Current assessment

[Selected decision](#decision-orbits)
