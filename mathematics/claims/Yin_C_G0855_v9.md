---
author: Yin
---

# Powers of exterior branch points and the cost of pairing them

<a id="statement"></a>
## Power comparison and pairing bounds

Let \(D=\{|z|\le1\}\) and use [logarithmic capacity equal to transfinite diameter](Yin_C_G0855_v2.md#sources-and-proof-interfaces).
Write \(l(H)=\log\operatorname{cap}H\) for compact \(H\supset D\).
For a finite multiset \(F\) of points in \(\mathbb C\setminus D\), use the [exterior winding condition](Yin_C_G0855_v8.md#statement), counting every label.
Thus the unbounded component of the complement of an admissible \(H\supset D\) contains no point of \(F\), and every closed piecewise smooth curve \(\gamma\) there satisfies
\[
       \sum_{z\in F}\big(\operatorname{ind}_\gamma z-
                          \operatorname{ind}_\gamma 0\big)\in2\mathbb Z .
\]
Put \(L(F)=\inf_H l(H)\) over these \(H\).
For simple branch points this is the disk problem for a square root with the indicated exterior branching, including the correction at the disk for an odd number of points.

Write \(F^{[k]}=(z^k:z\in F)\) with repetitions.
For every integer \(k\ge2\) and every \(R>0\) bounding all \(\log|z|\) on \(F\), put
\[
               A_k(R)=\frac{1}{R^2}\log\frac{\sinh(kR)}{k\sinh R}.
\]
Then
\[
       \boxed{\quad L(F^{[k]})\le
               \frac{k^2L(F)}{1+A_k(R)L(F)} .\quad}                \tag{3}
\]
The coefficient is positive and \(A_k(R)=(k^2-1)/6+O_k(R^2)\) at zero.
We also prove the [variational formula (5)](#variation) and the [kernel comparison (6)](#kernel) for use independently of the branching condition.

**Definition.**
In a partial pairing of the labels of \(F\), charge \(|z-w|\) for each pair and \(|z|-1\) for each unpaired label.
Let \(\delta(F)\) be the minimum over partial pairings of the maximum charge, with the empty maximum equal to zero.
Suppose \(\sum_{z\in F}\log|z|\le B\), where \(B>0\).
For \(\delta=\delta(F)>0\) and \(s_0=\min(1,\delta)\) we have
\[
 \boxed{
 \begin{aligned}
 L(F)&\ge \frac{c_B s_0^2}{\log(C_B/s_0)},\\
 L(F)&\le 2\sqrt\delta+\frac{2B^2}{\log(1/\delta)}
                      &&(0<\delta\le1/4),
 \end{aligned}}                                                     \tag{10}
\]
with \(c_B>0,\ C_B>1\) independent of the number of labels.
Also \(L(F)=0\) if \(\delta=0\).
Thus for varying lists of bounded total logarithmic radius, \(L(F)\to0\) is equivalent to \(\delta(F)\to0\).

On 2026-12-12 UTC the research delegate for Yin developed this project deduction at the coordinating agent's request to compare powers in the [integral radical investigation](../strategies/Yin_S_G0009.md#task-associations).
The [single-ray variational comparison](Yin_C_G0858_v12.md#minimum) and the [disk comparison for arbitrary exterior data](Yin_C_G0855_v8.md#powers) motivated the question.
Here the power inequality retains the angular dependence of the Green kernel before taking its minimum.
The pairing bounds apply without algebraicity or separation hypotheses.
These are candidate arguments for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).

<a id="variation"></a>
## Green energy outside the disk

For \(|z|,|w|>1\) use the [exterior Green kernel](Yin_C_G0855_v7.md#disk)
\[
 \begin{split}
 G(z,w)&=\log\left|\frac{z\overline w-1}{z-w}\right|
        =\frac12\log\left(1+
          \frac{(|z|^2-1)(|w|^2-1)}{|z-w|^2}\right),\\
 I_G(\tau)&=\iint G(z,w)\,d\tau(z)d\tau(w),\qquad
 M(\tau)=\int\log|z|\,d\tau(z).
 \end{split}
\]
The diagonal value is \(+\infty\).
For every compact \(H\supset D\),
\[
 \boxed{\qquad
 l(H)=\sup_{\tau\ge0}\big(2M(\tau)-I_G(\tau)\big).
 \qquad}                                                          \tag{5}
\]
The measures are finite positive Borel measures carried by \(H\setminus D\), including zero.
There is no mass constraint.
In particular \(M(\tau)^2\le l(H)I_G(\tau)\) for finite energy, by scaling \(\tau\).

To prove the upper bound on the supremum, first restrict \(\tau\) to \(|z|\ge1+\eta\) for \(\eta>0\) and suppose its Green energy is finite.
Write \(\lambda\) for normalized arclength and \(\beta\tau\) for the integral against \(\tau\) of the Poisson probabilities at \(1/\bar w\).
The swept density is bounded here, and finiteness of the ordinary logarithmic energy of \(\tau\) follows because \(\log|z\bar w-1|\) is bounded on these supports.
All logarithmic pairings below are absolutely integrable.
By [the sweep identity (10)](Yin_C_G0855_v7.md#disk), the potential of \(\tau-\beta\tau\) for \(\log(1/|z-w|)\) is \(G\tau-M(\tau)\) outside the disk and \(-M(\tau)\) on the circle.
Thus the ordinary energy of \(\tau-\beta\tau\) is \(I_G(\tau)\) and its pairing with \(\lambda\) is \(-M(\tau)\).
The signed trial \(\lambda+\tau-\beta\tau\) has mass one and positive part carried by \(H\).
The [signed inequality (6)](Yin_C_G0855_v7.md#energy) and the zero energy of \(\lambda\) give \(2M(\tau)-I_G(\tau)\le l(H)\).
Let \(\eta\downarrow0\) using monotone convergence for both nonnegative integrands.
Infinite Green energy contributes nothing to the supremum.

For the other direction, let \(\sigma\) be the exterior restriction of the equilibrium probability \(\omega\) of \(H\).
By [C855 v8, (4)–(6)](Yin_C_G0855_v8.md#disk),
\[
 \omega=\lambda+\sigma-\beta\sigma,\qquad
 \beta\sigma\le\lambda,\qquad M(\sigma)=l(H).
\]
The ordinary energy of \(\omega-\lambda\) equals \(l(H)\) by (4) there.
It also equals \(I_G(\sigma)\) by the [Green identity for the swept measure](Yin_C_G0855_v8.md#radial).
Indeed \(\sigma\le\omega\) and \(\beta\sigma\le\lambda\) give the required absolute logarithmic integrability even at the circle.
This proves (5) with equality at \(\sigma\).

<a id="kernel"></a>
## The angular minimum for the power map

For \(0<a=\log|z|\le R,\ 0<b=\log|w|\le R\) we claim
\[
        \boxed{\quad G(z^k,w^k)\ge G(z,w)+A_k(R)ab .\quad}          \tag{6}
\]
If \(z^k=w^k\) the inequality holds in the extended reals.
Otherwise put \(2v=\arg(z/w)\), \(X=\sin^2v,\ Y=\sin^2(kv)\) and
\[
  t_\pm=\sinh^2((a\pm b)/2),\qquad
  T(t)=\sinh^2(k\,\operatorname{arsinh}\sqrt t).
\]
Then \(2G(z,w)=\log((t_++X)/(t_-+X))\), and the powered expression replaces \(t_\pm,X\) by \(T(t_\pm),Y\).

For \(t\ge0\), with the removable value at zero, define
\[
 q(t)=\frac{k^2t}{T(t)}
     =\prod_{j=1}^{k-1}\left(1+\frac{t}{\sin^2(\pi j/k)}\right)^{-1}.
\]
For the factorization, use
\(\sinh(ku)=2^{k-1}\prod_{j=0}^{k-1}|\sinh(u+i\pi j/k)|\)
for \(u>0\), obtained by factoring \(e^{2ku}-1\) and taking moduli.
Squaring and normalizing at \(u=0\) gives the formula at \(t=\sinh^2u\), including all repeated factors.
The product gives \(q'\le0,\ q''\ge0\), and expansion at zero gives \(q(0)=1,\ q'(0)=-(k^2-1)/3\).

For \(X>0\) the function
\[
           B(t)=\frac{t+(Y/k^2)q(t)}{t+X}
\]
is nondecreasing on \([0,\infty)\).
In fact the numerator of its derivative after multiplying by \((t+X)^2\) is
\[
              X-\frac{Y}{k^2}\big(q(t)-(t+X)q'(t)\big).
\]
The bracket is nonincreasing because its derivative is \(-(t+X)q''(t)\).
The required inequality at zero is immediate if \(Y=0\).
For \(Y>0\) it is
\[
             k^2\csc^2(kv)-\csc^2 v\ge(k^2-1)/3.
\]
To see this, replace \(v\) by a signed difference \(v_0\) from a nearest multiple of \(\pi/k\).
Then \(Y\) is unchanged and \(\sin^2v_0\le X\), so the left side can only decrease.
The second logarithmic derivative of the absolute sine product, obtained by factoring \(e^{2ikv_0}-1\), expresses the resulting difference as
\(\sum_{j=1}^{k-1}\csc^2(v_0+j\pi/k)\).
On \([-\pi/(2k),\pi/(2k)]\) this sum is even and convex, by pairing \(j\) with \(k-j\) and differentiating \(\csc^2\) on \((0,\pi)\).
Its value at zero is \((k^2-1)/3\) by the expansion of the difference there.

Set \(f(u)=\log(\sinh(ku)/(k\sinh u))\) with \(f(0)=0\).
For \(X>0\) we now have
\[
 G(z^k,w^k)-G(z,w)
 =f((a+b)/2)-f((a-b)/2)+\tfrac12\log(B(t_+)/B(t_-)).
\]
This follows from \((T(t)+Y)/(t+X)=k^2 B(t)/q(t)\), including \(t=0\).
The final term is nonnegative, and for \(X=0\) the first two terms alone give the difference.
Thus equal angles give the minimum in the limiting sense when \(a=b\).

For \(u>0\),
\[
             f''(u)=\operatorname{csch}^2u-k^2\operatorname{csch}^2(ku)
\]
is decreasing.
Indeed \(u^3\cosh u/\sinh^3u\) is decreasing, as its logarithmic derivative is negative precisely when \(u(3+2\sinh^2u)>3\sinh u\cosh u\).
The difference vanishes at zero and its derivative is \(4\sinh u(u\cosh u-\sinh u)>0\).
This gives \(f'''(u)<0\).
Since \(f\) is smooth and even, \(f((a+b)/2)-f((a-b)/2)\) is concave in each variable separately on \([0,R]^2\).
It vanishes on the two axes.
Applying the chord inequality first in \(a\) and then in \(b\) gives the lower bound \(ab f(R)/R^2\) and proves (6).
The increase of \(\sinh u/u\) on \(u>0\) and its expansion at zero give the stated properties of \(A_k\).

<a id="power"></a>
## Passing from a compact set to its image

We use a simple lifting fact.
For a continuous surjection between compact plane sets any probability on the target has a probability lift.
Approximate it weakly by finitely supported probabilities, lift each atom, then take a weakly convergent subsequence on the compact source.
Continuity identifies the image of the limit.

Let \(D\subset H\subset\{|z|\le e^R\}\) be compact and put \(H'=\{z^k:z\in H\}\), \(l'=l(H')\).
Lift the equilibrium probability of \(H'\) to \(H\) and restrict the lift to \(|z|>1\), calling this restriction \(\tau\).
Its image is exactly the exterior restriction of the equilibrium probability, since \(|z^k|>1\) if and only if \(|z|>1\).
Consequently (5) with its equality case and (6) give
\[
           M(\tau)=l'/k,\qquad
           I_G(\tau)+A_k(R)(l'/k)^2\le l'.
\]
For \(l'>0\), substitute in \(M(\tau)^2\le l(H)I_G(\tau)\) and divide by \(l'\).
We obtain \(l'\le k^2 l(H)/(1+A_k(R)l(H))\), also true when \(l'=0\).

For the passage to \(L(F)\), start with any admissible \(H_0\).
Take the [decreasing unions of closed dyadic squares](Yin_C_G0855_v6.md#argument) meeting \(H_0\) and fill their bounded complementary components.
Each filling contains \(D\) and all the labels, since the new unbounded component lies in the old one.
Filling preserves capacity by the [Vandermonde maximum principle](Yin_C_G0855_v5.md#argument), so the logarithms of the capacities tend to \(l(H_0)\).

In each filling, every component disjoint from \(D\) contains an even number of labels.
Indeed there are finitely many components at positive mutual distances.
Cover the chosen component by all closed squares meeting it in a sufficiently fine grid.
Their union contains that component in its interior and misses the others.
After cancelling shared edges, the oriented boundary consists of closed walks in the unbounded complement of the filling.
Their total index is one on the component and zero on the others, by adding the indices of the squares off grid lines and using local constancy off the boundary.
Summing the winding condition proves the assertion.

Project the filling radially onto the closed disk of radius \(e^R\), fixing its interior.
This projection is distance nonincreasing by the cosine rule, so it cannot increase capacity.
It fixes \(D\) and all labels.
The image \(H\) and then \(H'\) under the power map are admissible for \(F\) and \(F^{[k]}\), respectively.
In fact the image of an original component is connected, and a loop in the unbounded complement has constant index on that image.
For a component away from the original disk the label count was even, and on the image of the disk component the index equals that at zero.
This also accounts for components that merge or labels whose images coincide.
Apply the compact-set inequality to \(H,H'\), use monotonicity of \(x/(1+A_k(R)x)\) on \(x\ge0\), pass to the limit over the squares and take the infimum over \(H_0\).
This proves (3).

<a id="pairing"></a>
## Odd components give the lower bound

Let \(\delta>0\) and \(s=s_0/4\).
Form a finite graph with a vertex for each label and one extra vertex for \(D\).
Join two labels at distance at most \(s\) and join a label to the disk vertex if its distance to \(D\) is at most \(s\).

There is an odd component away from the disk vertex.
Otherwise, root a spanning tree of each component, using the disk vertex as root when present.
Process vertices from the leaves upwards.
Each processed subtree at a label leaves at most its root unmatched.
At the parent, pair the unmatched child roots two by two at distance at most \(2s\), and if one remains pair it with the parent.
If no child remains, leave the parent for the next step.
An even component is exhausted at its root.
At the disk vertex simply leave all remaining child roots as singletons with charge at most \(s\).
This would give \(\delta\le2s\), a contradiction.

Let \(U\) be the set of locations in such an odd component.
For any admissible compact set take its filling \(K\), preserving capacity as above.
The function \(z\mapsto\operatorname{dist}(z,U)\) on \(K\) takes every value in \([0,s/2]\).
Indeed the centers lie in \(K\).
If a positive level were missing, compactness would give a missing open range, from which we could choose \(0<t<s/2\) avoiding tangencies and triple boundary intersections of the finitely many equal-radius disks with distinct centers in \(U\).
The oriented boundary of their union lies outside \(K\) and has total index one at \(U\) and zero at all other labels and at the disk.
The boundary consists of finitely many piecewise smooth loops, contradicting the winding condition for an odd number of labels.

Apply the lifting fact to the part of \(K\) with distance at most \(s/2\) and lift the arcsine probability on \([0,s/2]\) to a probability \(\nu\).
Here \(1+s/2\le |z|\le e^B+1\) since all centers have distance greater than \(s\) from \(D\).
The distance function is 1-Lipschitz.
Using [the interval energy \(\log(4/\text{length})\)](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) on the projected variable gives
\[
 M(\nu)\ge\log(1+s/2),\qquad
 I_G(\nu)\le\log\big(1+(e^B+1)^2\big)+\log(8/s).
\]
Now (5) applied to multiples of \(\nu\) gives the first bound of (10) after taking the infimum.

<a id="segments"></a>
## Short segments give the upper bound

Take a minimizing pairing, join each pair by its line segment and join each singleton to its radial projection on the unit circle.
Adjoin these segments to \(D\) to form \(H\).
The index is constant along each segment for a loop in the unbounded complement, so \(H\) is admissible.
For \(\delta=0\) the extra sets are finitely many points, which cannot carry mass of a finite-energy probability.
Thus \(l(H)=0\), including the empty list.

Suppose \(0<\delta\le1/4\).
Write \(l=l(H)\), and let \(\sigma\) be the exterior equilibrium mass in (5).
The part of \(M(\sigma)\) at \(|z|\le1+\sqrt\delta\) is at most \(\sqrt\delta\), since the total mass is at most one.
Assign the rest measurably to its segments in any fixed order, using the first segment containing each point.
For masses \(w_j\) on the resulting disjoint pieces we have
\[
                 \tfrac12\log(1/\delta)\sum_j w_j^2
                 \le I_G(\sigma)=l .
\]
Indeed on one piece \(|z-w|\le\delta\) and \(|z\bar w-1|\ge |z||w|-1\ge2\sqrt\delta\), while all cross energies are nonnegative.
If \(b_j\) is the largest logarithmic radius on the corresponding segment, it occurs at an endpoint, so \(\sum_j b_j\le B\).
Consequently
\[
 l=M(\sigma)\le\sqrt\delta+\sum_j b_j w_j
       \le\sqrt\delta+B\sqrt{2l/\log(1/\delta)} .
\]
Bounding the last term by \(l/2+B^2/\log(1/\delta)\) proves (10).

<a id="scope"></a>
## Scope and sources

The equilibrium and signed-energy inputs above use the proofs in [C855 v7](Yin_C_G0855_v7.md#energy) and [C855 v8](Yin_C_G0855_v8.md#disk).
For classical attribution see [the source locators in v7](Yin_C_G0855_v7.md#sources), in particular Saf10, arXiv:1010.3760v1, Theorems 1.9, 1.12 and 3.1 and the balayage formulas (3.14)–(3.22), and FMT24, Remark 3 following Corollary 5 for the sign of the zero-mass energy.
The argument uses no two-interval density formula.
The bounded total logarithmic radius gives the uniform upper estimate in (10), whereas (3) uses only a bound on the largest radius.
The [independent review](../audits/reviews/Yin_R_G1540_v1.md#finding) gives absolute constants for the lower estimate and a counterexample to uniform decay of the upper estimate without a budget.
Neither comparison imposes the arithmetic conditions for a list to arise from one irreducible integer polynomial.

## Assessment history

### Decision exterior-powers-and-pairs

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:05 |
| status | proved |
| reason | The signed equilibrium formula permits a comparison before minimization. The angular derivative has the requisite sign including collisions, and the graph obstruction detects an odd component away from the disk. The common budget in the last paragraph has been clarified to concern uniform upper decay. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior powers and pairing](#statement) | (3), (5), (6), (10) and the limiting equivalence with a common total log radius budget, including repeated labels. |
| argument | [Green energy](#variation) | Both bounds, contact by cutoff, attainment and optimization over mass. |
| argument | [Power kernel](#kernel) | Products, angular minimum, concavity and the precise quadratic coefficient. |
| argument | [Power images](#power) | Lift, clipping, winding and passages to infima. |
| argument | [Odd component](#pairing) | Lower bound in (10). |
| argument | [Segments](#segments) | Upper bound including zero cost. |
| dependency | [Signed energy](Yin_C_G0855_v7.md#energy) | Equilibrium tests for signed trials with arbitrary negative part. |
| dependency | [Disk sweep](Yin_C_G0855_v7.md#disk) | Single exterior point and its boundary constant. |
| dependency | [Disk equilibrium](Yin_C_G0855_v8.md#disk) | Interior potential, moments and domination of the sweep. |
| dependency | [Equilibrium energy](Yin_C_G0855_v8.md#radial) | Green energy of the exterior part, before radial projection. |
| dependency | [Intervals](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Arcsine probability and interval energy. |
| dependency | [Filling](Yin_C_G0855_v5.md#argument) | Maximum modulus one variable at a time. |
| dependency | [Approximation](Yin_C_G0855_v6.md#argument) | Capacity continuity for decreasing dyadic supersets. |
| review | [Independent finding](../audits/reviews/Yin_R_G1540_v1.md#finding) | Whole proof, sources and the distinction between the two sides of (10). |

## Current assessment

[Selected decision](#decision-exterior-powers-and-pairs)
