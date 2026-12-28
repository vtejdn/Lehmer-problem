---
author: Yin
---

# Angular concentration required of the exceptional crossings

<a id="origin"></a>
## Can a linear number of crossings still give a uniform bound?

On 28 December 2026 UTC I tested [the angular part of the reciprocal sum strategy](../strategies/Yin_S_G0042.md#mechanism) for Sheng Yin under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the joint problem](../tasks/Yin_T_G0002_v1.md#contract).
The [product estimate](Yin_C_G0961_v4.md#universal) charges separately for every prescribed zero of a nonnegative trigonometric polynomial.
A whole separated set can share the same range of frequencies.
This permits a fixed positive proportion of the delay as the number of exceptional crossings.

<a id="statement"></a>
## A test on every short arc

Use the [reduced real seed, output, multiset \(E\) and prefix \(B_t\)](Yin_C_G0961_v4.md#statement).
Let \(L=n+t\), let \(k=|E|\), and take \(0<\delta<1\).
Distances and arc lengths on the circle are measured in turns.
Assume that for an integer \(q\ge1\)
\[
 \begin{gathered}
  q+r\le c_\delta L,\qquad
  \#\{\xi\in E:\ |\xi|=1,\ \xi\in I\}\le q
      \quad\text{for every closed arc }I\text{ of length }(1+\delta)q/L ,
                                                                        \tag{1}
 \end{gathered}
\]
where \(r\) is the number of interior members of \(E\) and \(c_\delta>0\) is sufficiently small depending only on \(\delta\).
All counts include multiplicities.
Then there is a multiplier \(H\) as in C961 v4 with
\[
           J(H)=-\int\log H\,dm
             \ll_\delta \frac{q(k-r)+(r+q)^2}{L}.                     \tag{2}
\]
Here \(dm\) is normalized arclength.
The term \((r+q)^2\) can be replaced by \(r^2\) if \(q\) divides \(k-r\).

In particular, under [the integer and pole assumptions of C961 v4](Yin_C_G0961_v4.md#arithmetic), with bounded denominator \(b\) and prefix \(B_t\), the right side of (2) must diverge along any sequence satisfying (1) with \(m(D_{\rm in})\to0\).
Here and below keep \(\delta\) fixed.
More generally, allow \(a\) members of the circle list to be discarded before testing (1).
Assume \(q+r+a\le c_\delta L\).
Then (2) holds with \(r\) replaced by \(r+a\).

In particular, suppose \(L\to\infty\), \(m(D_{\rm in})\to0\) under these arithmetic assumptions, \(r=O(\sqrt L)\) and \(k=O(L)\).
For every \(q\ge1\) with \(qk=O(L)\), the least number of deletions making the arc condition hold, divided by \(\sqrt L\), must tend to infinity.
Indeed \(k/\sqrt L\to\infty\) by [the individual cost test](Yin_C_G0961_v4.md#arithmetic), so \(q=o(\sqrt L)\).
A subsequence with \(a=O(\sqrt L)\) would therefore give a bounded cost, a contradiction.
Even after discarding any \(O(\sqrt L)\) defects one can thus find an arc of length \((1+\delta)q/L\) with more than \(q\) remaining defects.
This applies in particular to both half-degree seeds of a hypothetical shrinking Salem sequence, even though the number of their exterior roots is allowed to grow linearly.
For these seeds \(r=1\), \(b=1\) and \(B_0=0\).
When the output has simple circle roots, only crossings of negative orientation count.
Multiplicities at shared circle factors are removed before the test.

<a id="spacing"></a>
## Lower bound for evaluation at separated points

For an integer \(M\ge1\) put \(e(x)=\exp(2\pi i x)\) and
\[
                 v_M(x)=(e(-jx))_{0\le j<M}.
\]
Fix \(\eta>0\).
For all sufficiently large \(M\), any set \(X\) of points in \(\mathbb R/\mathbb Z\) with mutual distances at least \((1+\eta)/M\) satisfies
\[
     \left\|\sum_{x\in X} a_x v_M(x)\right\|_2^2
                           \gg_\eta M\sum_{x\in X}|a_x|^2              \tag{3}
\]
for complex coefficients.
The threshold in this standard estimate is the one in [the account of Moitra's bound by Aubel and Bölcskei](../audits/literature/AB19/readme.md#separation).
Here is a direct proof with no optimization of the constant.

Weight coordinate \(j\) in the squared norm by \(\sin((2j+1)u)\) for \(u=\pi/(2M)\).
This only decreases the left side.
The diagonal of the resulting Gram matrix is \(1/\sin u\).
For distance \(x\) between two distinct points, summing the geometric series after writing the sine as a difference of exponentials gives the absolute off-diagonal entry divided by the diagonal as
\[
              \frac{\sin^2 u\,|\cos(\pi M x)\cos(\pi x)|}
                   {\sin^2(\pi x)-\sin^2 u}.
\]
Ordering neighbors separately in the two directions up to distance \(1/2\), the \(j\)-th distance in each is at least \(j(1+\eta)/M\).
The row sum of relative off-diagonal entries is bounded by
\[
    2\sum_{1\le j\le M/(2(1+\eta))}
       \frac{\sin^2 u}{\sin^2(\pi j(1+\eta)/M)-\sin^2 u}.
\]
The summands are dominated by a summable constant times \(1/j^2\), since the sine in the denominator is at least \(2j/M\) and \(\sin u\le\pi/(2M)\).
The displayed sum converges to
\[
    2\sum_{j\ge1}\frac{1}{4(1+\eta)^2j^2-1}
         <2\sum_{j\ge1}\frac{1}{4j^2-1}=1
\]
by telescoping on the right.
The diagonal bound for the quadratic form, using \(2|a_xa_y|\le|a_x|^2+|a_y|^2\), proves (3).

<a id="projection"></a>
## A multiplier for a whole separated set

Let \(M\) be sufficiently large for \(\eta\) and \(X\) as in (3).
Identify coefficient vectors in \(\mathbb C^M\) with polynomials of degree below \(M\), with the Euclidean coefficient norm.
Use an orthonormal basis \(f_1,\ldots,f_a\) of the subspace vanishing at all \(e(x)\) for \(x\in X\).
By (3), \(a=M-|X|\).
The function
\[
                   H_X(e(y))=M^{-1}\sum_{j=1}^a|f_j(e(y))|^2
\]
is the restriction of a Laurent polynomial of degree at most \(M-1\) in each direction.
It vanishes at least twice at the prescribed points.
It lies between zero and one since \(M H_X(e(y))\) is the squared projection norm of \(v_M(y)\) onto the subspace.
Parseval gives
\[
                       \int(1-H_X)\,dm=|X|/M.                         \tag{4}
\]
We claim that
\[
             H_X(e(y))\gg_\eta\min(1,M^2 d(y,X)^2),                   \tag{5}
\]
where \(d\) is circular distance and the empty set gives \(H_X=1\).

Choose \(0<\sigma<1/10\) so small that \((1+\eta)(1-\sigma)>1+\eta/2\) and put \(M'=\lceil(1-\sigma)M\rceil\).
Separate off the at most five points of \(X\) at distance less than \(2/M\) from \(y\).
The remaining points together with \(y\) have separation at least \((1+\eta')/M'\) for some \(\eta'>0\) depending only on \(\eta\), since \(2(1-\sigma)>1\).
By (3), \(v_{M'}(y)\) has distance at least \(c_\eta\sqrt M\) from the span of the remaining evaluation vectors.
The normalized projection onto their orthogonal complement gives a polynomial of degree below \(M'\) and norm one vanishing there with value of modulus at least \(c_\eta\sqrt M\) at \(e(y)\).

For each removed point \(x\), multiply this polynomial by
\[
                 (z^h-e(hx))/2,\qquad h=\lfloor\sigma M/6\rfloor .
\]
Each factor has modulus at most one on the circle, so the resulting coefficient norm is at most one by Parseval.
The degree is below \(M\) for large \(M\).
The factor has modulus \(|\sin(\pi h(y-x))|\gg_\eta M d(y,x)\) at \(e(y)\), by \(h d(y,x)\le1/2\).
Apart from a nearest point, all removed points have distance at least \(1/(2M)\) by separation.
The value obtained now proves (5) by the extremal property of the projection norm.

On the set \(d(y,X)\ge1/M\), (5) implies \(-\log H_X\ll_\eta 1-H_X\).
On the remaining set assign each \(y\) to a nearest \(x\).
The bound (5) there integrates to \(O_\eta(1/M)\) per point since \(\int_0^1-\log u\,du=1\).
Consequently (4) gives
\[
                        J(H_X)\ll_\eta |X|/M .                        \tag{6}
\]

<a id="packing"></a>
## Dividing the available degrees

Order the \(k-r\) circle members of \(E\) cyclically.
Leave aside the final \(s\) members, where \(0\le s<q\) is the remainder on dividing \(k-r\) by \(q\).
On the rest take the \(q\) classes of indices modulo \(q\).
Cyclic neighbors in any one class are separated in their forward direction by at least \(q\) steps in the original list, including across the omitted members.
Thus (1) gives mutual distances greater than \((1+\delta)q/L\) within each class, with no repeated point.
Empty classes and singletons cause no spacing condition.

Let \(\omega=\delta/8\) and \(M=\lfloor(1-\omega)L/q\rfloor\).
Choose \(c_\delta\) small enough that \(M\) is sufficiently large and \(M(1+\delta)q/L\ge1+\delta/2\).
Apply (6) to each class with \(\eta=\delta/2\).
Their product costs \(O_\delta(q(k-r)/L)\) in logarithmic integral and uses degree at most \(q(M-1)\) in either direction.
For the remaining \(r+s\) points use the [individual construction](Yin_C_G0961_v4.md#universal) with length \(\lfloor\omega L\rfloor\), possible since \(r+s<\lfloor\omega L\rfloor\) after decreasing \(c_\delta\).
This costs \(O_\delta((r+s)^2/L)\).
The product of all multipliers has degree strictly below \(L\) in both directions and the required orders at every point.
For the variant with deletions, assign the discarded points to the individual construction along with the interior points and compute the remainder on the shortened list.
It proves (2), and when \(s=0\) the last cost uses only \(r\).

This obstruction controls local counts, without proving that the crossings of any one integral inverse obey (1).
The estimates permit an arbitrarily large cluster at a small part of the circle.

## Assessment history

### Decision angular-crowding

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:30 |
| status | proved |
| reason | I accept the proof and isolated review of the short-arc and deletion tests. They force concentration in a putative shrinking sequence under the stated assumptions without excluding that concentration. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Arc test](#statement) | Angular cost, deletions and the canonical Salem seeds. |
| argument | [Spacing](#spacing) | Lower singular value estimate with arbitrarily small fixed excess. |
| argument | [Projection](#projection) | Nonnegative multiplier with controlled logarithmic integral for one separated set. |
| argument | [Packing](#packing) | Cyclic classes, remainder and separate cost for the deleted points. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#statement) | Reduced seed, defect count and permitted degree. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#universal) | Product for the remaining points. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#arithmetic) | Visible pole and divergence of the individual cost. |
| support | [AB19](../audits/literature/AB19/readme.md#separation) | Attribution of the separation threshold. |
| review | [R2484](../audits/reviews/Yin_R_G2484_v1.md#finding) | Isolated independent review including the projection estimate, deletions and the Salem application. |

## Current assessment

[Selected decision](#decision-angular-crowding)
