---
author: Yin
---

# Sign changes of boundary poles and the cost of an integral reciprocal seed

<a id="origin"></a>
## Can a whole interval of negative coefficients be treated together?

I developed this argument for Sheng Yin on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [joint Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S42](../strategies/Yin_S_G0042.md#supply) concerns the choice of an integral seed.
The [nonnegative multiplier test](Yin_C_G0961_v6.md#statement) counts each simple negative crossing.
The [signed test on a grid](Yin_C_G0961_v7.md#signed) allows the multiplier to follow the signs instead.
For a general rational function we pair consecutive required sign changes.
Each pair can be replaced in a norm estimate by one point in the closed disk with a bounded total radial cost over all the pairs.
This gives a restriction on alternating signs, even after omitting many small principal parts.

<a id="list"></a>
## The list formed from boundary signs and interior poles

Let \(F\) be rational, holomorphic at zero, with \(\Re F=1/2\) on the unit circle off its poles.
Use \(e(x)=\exp(2\pi i x)\), circle length in turns, normalized arclength \(d\sigma\) and natural logarithms.
For an integer \(L\ge2\) put
\[
  A_L=\sum_{j=0}^{L-1}|[z^j]F|,\qquad
  g=\sum_{|\beta|<1}\log(1/|\beta|),
\]
where the second sum counts the actual interior poles with multiplicities.
At each circle pole \(\xi\) of order \(m_\xi\) write
\[
   \gamma_\xi=\lim_{u\to0}\mathrm i u^{m_\xi} F(\xi e^{\mathrm i u}).
\]
This is real and nonzero by the boundary real part.
At a simple pole the principal part is \(-\gamma_\xi/(1-z/\xi)\).
Omit any subset \(O\) of the simple circle poles, at a cost measured by
\[
  V_L=L\sup_{|I|=1/L}\sum_{\xi\in O\cap I}|\gamma_\xi| ,
\]
where \(I\) runs through closed arcs.

Form a cyclic list of circle points with the following rules.

* At each remaining pole put \(m_\xi-1\) copies of \(\xi\).
  Prescribe the right sign \(\operatorname{sgn}\gamma_\xi\) and the left sign \((-1)^{m_\xi-1}\operatorname{sgn}\gamma_\xi\), in the direction of increasing argument.
* In each gap from one remaining pole to the next, insert a point anywhere in the open gap if the right sign at the first differs from the left sign at the next.
  Insert nothing in a gap with matching signs.
  A lone remaining pole has one gap returning to it.
  With no remaining pole the list is empty.

The number \(s\) of points in this list is even, since the total number of prescribed changes on going around the circle is even.
Pair them consecutively in cyclic order, choosing either starting parity.
For each pair \(e(x),e(y)\) in this order take lifts with \(0\le y-x\le1\) along the chosen arc, and put
\[
              h=\pi(y-x),\qquad \alpha=e^{-h}e((x+y)/2).
\]
Take the lifts in a common traversal of the ordered list, so the pair arcs have disjoint interiors and \(\sum h\le\pi\).
Add these \(s/2\) points \(\alpha\) to the multiset of the interior poles of \(F\).
Call the resulting list \(Z_0\).
With simple boundary poles of both signs, the number added equals the number of cyclic blocks of negative signs after the omissions.
If all remaining boundary poles are simple with one common sign, there are no added points.

<a id="bound"></a>
## The sign estimate

Let \(L/2\le M<L\) be integral, delete any \(a\le(L-M)/4\) occurrences of \(Z_0\) and call the remaining multiset \(Z\).
Use the [occupancy sum \(\mathcal P_M(Z)\)](Yin_C_G0961_v6.md#statement), the supremum of \(\sum_I k_I^2\) over disjoint half-open arcs of lengths \(k_I/M\) containing at least \(k_I\) arguments each, with \(1\le k_I\le M\) integral.
If \(|Z|<M\), then
\[
 \boxed{\quad
     \int\log^+\frac{|F|}{1+A_L+V_L}\,d\sigma
        \ll \frac{\mathcal P_M(Z)+a^2+L(1+g)}{L-M}.
       \quad}                                                         \tag{1}
\]
All implied constants are absolute unless indicated.
This estimate holds for every choice of omissions, intervening points, pairing and deletions as above.

<a id="replacement"></a>
## Replacing two required zeros by one point

For a pair as above set \(w=e((x+y)/2)\) and on the circle write
\[
   J(z)=2(\cos h-\Re(z\bar w)),\qquad
   B_\alpha(z)=|z-\alpha|^2
               =2e^{-h}(\cosh h-\Re(z\bar w)).
\]
These are real trigonometric polynomials of degree one, extended as Laurent polynomials.
The zeros of \(J\) are the two prescribed points, counted with multiplicity.
Indeed \(|J(z)|=|z-e(x)|\,|z-e(y)|\).
Since \(\cosh h+\cos h\ge2\), we have
\[
 |J|\le e^h B_\alpha,\qquad
 \int\log |J|\,d\sigma=\int\log B_\alpha\,d\sigma=0                     \tag{2}
\]
by the [circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
This includes a coincident pair, with \(J=B_\alpha\) if \(h=0\).

Apply the [nonnegative construction of C961 v6](Yin_C_G0961_v6.md#assembly) to \(Z_0\), treating every occurrence at modulus one as requiring a double zero.
It gives a nonzero real trigonometric polynomial \(W_0\ge0\) of degree below \(L\).
In its Laurent extension it vanishes at all interior entries to their specified multiplicities.
By the [prediction bound](Yin_C_G0961_v6.md#prediction) and the separate factors for the \(a\) deletions, it satisfies
\[
     \Gamma(W_0)\ll
          \frac{\mathcal P_M(Z)+a^2+L(g+\pi)}{L-M},\qquad
     \Gamma(W)=\log\int|W|\,d\sigma-\int\log|W|\,d\sigma .
\]
Indeed the total logarithmic radius of \(Z_0\) is at most \(g+\pi\).
The construction and the individual factors apply to an arbitrary list of nonzero nodes in the closed disk.

Every interior zero of \(W_0\) has its reciprocal conjugate as a zero with equal multiplicity by reality on the circle.
Thus \(\prod B_\alpha\), over the pairs, divides \(W_0\) in the Laurent ring.
This remains true for repeated entries and if an entry coincides with an actual interior pole.
In this case the corresponding pole multiplicity remains in the quotient.
Form
\[
                        W=\pm W_0\prod_{\rm pairs} J/B_\alpha .
\]
Its degree is still below \(L\) since the highest and lowest powers of each numerator and denominator are \(1,-1\).
The quotient \(W_0/\prod B_\alpha\) is nonnegative on the circle by continuity.
By (2) we have \(\Gamma(W)\le\Gamma(W_0)+\pi\).

Choose the overall sign so the product of the \(J\)'s with this sign agrees with the prescribed right sign just after one remaining pole, if any.
The prescribed signs then hold on the two sides of every remaining pole by the orders of the zeros and the choices in the gaps.
Additional zeros of the nonnegative quotient cannot reverse a sign.
Thus \(WF\) has at most simple poles there, with principal parts
\(-c_\xi/(1-z/\xi)\), \(c_\xi\ge0\).
In fact the coefficient of \(u^{m_\xi-1}\) in \(W(\xi e^{\mathrm i u})\) times \(\gamma_\xi\) is \(c_\xi\), with zero allowed.
At an omitted pole \(c_\xi=W(\xi)\gamma_\xi\) can have either sign.
In the punctured open disk \(WF\) is holomorphic.

<a id="transfer"></a>
## From the signed polynomial to the rational function

Normalize \(\int |W|\,d\sigma=1\).
First,
\[
                     \sum_{\xi\in O}|c_\xi|\ll V_L .                  \tag{3}
\]
To see this, use the [de la Vallée Poussin kernel](../audits/literature/DTU17/readme.md#edition) \(K=2K_{2L}-K_L\) with \(K_q(x)=q^{-1}|\sum_{j=0}^{q-1}e(jx)|^2\).
Its Fourier coefficients equal one at frequencies of modulus below \(L\), so convolution reproduces \(W\).
By the geometric sum and the triangle inequality,
\[
                    |K(x)|\ll L/(1+L^2\|x\|^2)
\]
where \(\|x\|\) is distance to the nearest integer.
On the two intervals at distances between \(j/L\) and \((j+1)/L\) from a given point, the total omitted weight is at most \(2V_L/L\).
Summing with the kernel bound gives \(O(V_L)\) uniformly over translates.
Use convolution and the normalized absolute mean to obtain (3).

Let \(U\) denote the strictly negative part of \(G=WF\) at zero, put \(U^\dagger(z)=\overline{U(1/\bar z)}\) and \(V=G-U+U^\dagger\).
As in [C961 v6](Yin_C_G0961_v6.md#logarithmic), the nonpositive part of \(G\) agrees with that of
\[
                T=W\sum_{j=0}^{L-1}([z^j]F)z^j .
\]
Thus \(|V(0)|\le\int|T|\,d\sigma\le A_L\).
The function \(V\) is holomorphic in the open disk with boundary real part \(W/2\) away from the poles and the same circle principal parts as \(G\).
It follows that
\[
 V(z)=\mathrm i\Im V(0)+
 \int\left(\frac1{1-z\bar y}-\frac12\right)
          d\left(W\sigma-\sum_\xi c_\xi\delta_\xi\right)(y).
\]
Indeed the difference is holomorphic across the closed disk with zero boundary real part and zero imaginary part at zero.
In particular \(\sum c_\xi=\int W\,d\sigma-2\Re V(0)\), and only omitted points can contribute negatively.
Thus the measure in the transform has variation \(O(1+A_L+V_L)\) by (3).
Also \(U^\dagger\) is the transform of \(\bar T\sigma\) with kernel \(1/(1-z\bar y)\), less its constant term.

Put \(B=1+A_L+V_L\).
The [square root estimate](Yin_C_G0147_v201.md#transform), Fatou's lemma and \(|U|=|U^\dagger|\) on the circle give
\(\int |G|^{1/2}\,d\sigma\ll\sqrt B\).
By concavity,
\[
 \int\log^+(|G|/B)\,d\sigma\le
        2\log\left(1+B^{-1/2}\int|G|^{1/2}\,d\sigma\right)\ll1 .
\]
Since \(\int\log^+(1/|W|)\,d\sigma\le\Gamma(W)+\log2\), this proves (1).

<a id="arithmetic"></a>
## Dense sign changes with integral coefficients

Suppose \(bF\) has integer Taylor coefficients at zero for an integer \(b\ge1\).
If \(0<g\) is sufficiently small, then for every \(0<\delta<1/2\), \(L/2\le M\le(1-\delta)L\) and the preceding choices with \(|Z|<M\),
\[
 \boxed{\quad
   \log\log(1/g)\ll_\delta
   1+\log\!\big(b(1+A_L+V_L)\big)
        +\frac{\mathcal P_M(Z)+a^2}{L}.
       \quad}                                                         \tag{4}
\]
Indeed the positive logarithmic integral of \(bF\) tends to its boundary value along radii tending to one by the [factorwise argument for rational functions](Yin_C_G0961_v4.md#arithmetic).
The total pole mass is \(g\), so (1) gives the characteristic bound needed for the [double exponential estimate of C147 v288](Yin_C_G0147_v288.md#poles) upon adding \(1+g+\log(bB)\) to its right side with a sufficiently large absolute constant.
Taking logarithms twice proves (4).

For \(F=z^nQ/D\) with \(D=z^nQ+\epsilon Q^*\) as in [C961 v4](Yin_C_G0961_v4.md#statement), use the reduced quotient and take \(L=n+t\).
At regular points on the circle \(\Re F=1/2\) by the reciprocal identity.
Here \(A_L=\sum_{0\le j<t}|[z^j]Q/D|\).
With the original output integral, \(D(0)=\pm1\), and \(bQ\) integral, the integrality hypothesis holds.
If a disk pole is visible then \(0<g\le\mu=m(D)\) for the original output by reciprocity.
In particular when \(b,A_L,V_L\) are bounded and \(L\to\infty\), \(\mu\to0\), (4) gives
\[
         \mathcal P_M(Z)+a^2
               \gg_\delta L\min\{L,\log\log(1/\mu)\}.                 \tag{5}
\]
For \(|Z|\ge M\) this uses \(\mathcal P_M(Z)=M^2\), by the full circle.
Thus (5) holds in that case as well.

For either [standard seed](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) of an irreducible reciprocal input \(P\) of degree \(2n\ge4\), take \(t=1\).
Then \(L=n+1\), \(\mu=m(P)\), \(b=A_L=1\), and \(P\) survives since \(\deg Q=n+1<2n\).
The [term estimate on \(1/P\)](Yin_C_G0147_v158.md#bounds) with at most \(2n+2\) terms gives \(\mu\gg n^{-3}\), so the minimum in (5) is \(\log\log(1/\mu)\) for small \(\mu\).
All boundary poles are simple since the original output is \((z+1)P\).
If \(P\) has \(r\) roots inside the disk and there are \(q\) sign changes in cyclic order among the remaining circle coefficients, then \(|Z_0|=r+q/2\).
Taking \(a=0\) gives \(\mathcal P_M(Z_0)\le |Z_0|^2\) by disjointness.
Consequently
\[
                 r+q/2\gg\sqrt{n\log\log(1/\mu)}                     \tag{6}
\]
on every shrinking sequence with bounded \(V_L\).
For instance on a Salem sequence \(r=1\), so (6) requires many alternations even after deleting any poles of bounded total weight per interval in the normalization of \(V_L\).
One long block of negative coefficients contributes only two changes when both signs occur.
The estimates still allow numerous alternating signs or many interior poles.

## Assessment history

### Decision paired-signs

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:20 |
| status | proved |
| reason | I accept the joint review of the clarified list and the signed multiplier. Pairing changes costs at most a bounded total radial contribution and preserves the required signs after reduction to simple poles. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired list](#list) | Cyclic signs, arbitrary orders and omitted simple poles. Local sampling cost, pair count and deletions. Integer series, reciprocal inverses and standard seeds. |
| support | [Estimate](#bound) | Local sampling cost, pair count and deletions. |
| argument | [Replacement](#replacement) | Total radial cost and the signed multiplier. |
| argument | [Transfer](#transfer) | Fourier terms, principal parts and logarithmic mean. |
| argument | [Arithmetic applications](#arithmetic) | Integer series, reciprocal inverses and standard seeds, with proofs. |
| support | [Origin](#origin) | Motivation and comparison of tests. |
| support | [C961 v7](Yin_C_G0961_v7.md#signed) | Earlier signed test for grid samples. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#statement) | Occupancy sum for disjoint arcs. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#assembly) | Nonnegative multiplier with prescribed zeros. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#prediction) | Integral of its negative logarithm. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#logarithmic) | Nonpositive Fourier modes from the Taylor prefix. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle logarithmic mean including boundary roots. |
| support | [DTU17](../audits/literature/DTU17/readme.md#edition) | Name and normalization of the reproducing kernel. |
| dependency | [C147 v201](Yin_C_G0147_v201.md#transform) | Square root integral of a Cauchy transform. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#arithmetic) | Radial limit of logarithmic means. |
| dependency | [C147 v288](Yin_C_G0147_v288.md#poles) | Bound for the total positive pole mass. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#statement) | Reciprocal sum and cancellation conventions. |
| dependency | [C345 v1](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Two integral seeds for the same output. |
| dependency | [C147 v158](Yin_C_G0147_v158.md#bounds) | Degree bound on the reciprocal of the positive measure. |
| review | [R2490](../audits/reviews/Yin_R_G2490_v1.md#finding) | Isolated independent review of (1)–(6), the transfer and arithmetic applications. |

## Current assessment

[Selected decision](#decision-paired-signs)
