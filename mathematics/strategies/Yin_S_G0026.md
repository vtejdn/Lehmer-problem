---
author: Yin
---

# Invariant pairs on the conjugate labels and the product of two heights

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek a uniform positive lower bound for the degree times the product of two conjugate heights on the weighted family that encodes every shrinking strict record. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume on a forced interpolation in the effective range, scalar orders at the required depths or a lower bound surviving both projections. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

<a id="mechanism"></a>
## The square-root scale

2026-12-26 UTC.
The [weighted construction](../claims/Yin_C_G0345_v967.md#weighted) starts from two different inverse pairs in a common block of a compressed reciprocal unit \(x\) of bounded positive logarithmic Mahler measure.
It uses \(y=x_i^t x_j,\ z=x_i x_j^t\) with \(t=1+\lceil\sqrt u\rceil\) when the action has \(u\) blocks, respecting the indicated orientations.
These are multiplicatively independent conjugates generating the same field of degree \(D\).
The [normalization](../claims/Yin_C_G0345_v967.md#normalization) gives
\[
             D h(y)h(z)=m(y)^2/D\asymp m(x)^2 .
\]
An absolute positive lower bound on this family would imply the [unrestricted positive gap](../claims/Yin_C_G0345_v967.md#records).
Conversely, an actual family of such weighted outputs with positive normalized measures tending to zero would give scalar inputs with measures tending to zero.
For a pairing alone the converse remains open.

The [alternating action at growing measure](../claims/Yin_C_G0345_v966.md#statement) excludes a commuting partner on the multiplicative labels when \(m(y)\le\sqrt D\exp(-C_0(\log(3D))^{3/4}(\log(2\log(3D)))^{1/4})\).
A single three-cycle on the labels has odd support and cannot respect a pairing.
The direct [two-height inequality](../claims/Yin_C_G0345_v967.md#heights) is stronger for the specific question of pairs, but still loses a power of the logarithm.
The [Salem example](../claims/Yin_C_G0345_v967.md#orbit) has a pairing and measure comparable to \(\sqrt D\).
Thus the general structure theorem alone cannot resolve the limit in this test.

<a id="incidence"></a>
## Recovering a scalar without knowing the two input roots

Seek a criterion on the action and the multiplicative relations of the output itself.
An available model assigns conjugates to unordered pairs of vertices in disjoint complete graphs.
When two such pairs meet, counting their possible joint images can enforce intersection of the rational spans of the multiplicative classes by the [height product bound](../audits/literature/AV12/Yin_U002.md#product).
Test whether the intersections give a monomial of bounded length and sufficiently small **actual** degree.
Equality modulo torsion does not bound the number of torsion twists.
The number of graph components also enters the comparison of the degree and the square root of the total orbit size.

The criterion must cover both [sign actions](../claims/Yin_C_G0345_v274.md#statement) in the forward direction.
A reverse argument using a smaller rank than supplied by that direction needs an independent reason for the stronger hypothesis.
The [local rank test](../claims/Yin_C_G0345_v974.md#statement) now implies the incidence structure and needs just one independent partner of low relative degree.
To prove a gap one still needs a lower estimate for the actual scalar or the pair that survives this descent.
For the opposite direction require an arithmetic family and its total normalization.
Set aside refinements affecting only the logarithmic exponent of the two-height bound.

<a id="arithmetic"></a>
## Arithmetic tests of actual degree

2026-12-26 UTC.
The [primitive classification](../claims/Yin_C_G0345_v969.md#statement) separates natural, edge and square actions.
On edges [three signed factors](../claims/Yin_C_G0345_v968.md#statement) suffice, and the local rank of the corresponding block grows like the square root of twice its size.
On the square, [integral monomials](../claims/Yin_C_G0345_v972.md#orbits) can face a divisor depending on the weights.
The [common scalar over the signed field](../claims/Yin_C_G0345_v976.md#ratios) determines the first extraction.
After [all rational powers](../claims/Yin_C_G0345_v980.md#statement), even the solvable closure of the splitting field outside the rationally solvable numbers has the indicated minimum.
Set this direction aside pending a bound on the actual product of the local denominators and the order of the ideal class in (5), or an arithmetic construction of a square meeting that criterion.
The [formal rotation test](../ledger/Yin_L_G0490_v1.md#rotation) is also a warning about arguments using only the ordinary reflected quotient.

For a natural action on a block of planes compare the [rectangles with a common action on columns](../claims/Yin_C_G0345_v971.md#statement) and the [directed graph obtained from a faithful action on the rows](../claims/Yin_C_G0345_v973.md#statement).
The two projections can retain many different roots of unity on the same line.
The [first formal example](../claims/Yin_C_G0345_v971.md#model) and the [second one](../claims/Yin_C_G0345_v973.md#example) meet the indicated numerical and group conditions with a positive lower bound for all integral monomials.
The [complete natural case](../claims/Yin_C_G0345_v977.md#statement) gives both projections and their common field.
With a sufficiently high proportion of neutral roots a [fixed plane containing a nonneutral root](../claims/Yin_C_G0345_v978.md#statement) now gives scalar descent in either type of grid without any hypothesis on the local rank.
Set aside further classification absent a bound for the projected measures when all such planes move, or a mechanism bearing directly on the value of the rank times height.

<a id="valuation"></a>
## Valuations on the same pair

2026-12-26 UTC.
The [two relative orders and the joint order](../claims/Yin_C_G0345_v975.md#statement) can have no index loss at all in the bounded-measure Salem test.
The [translated denominator](../claims/Yin_C_G0904_v274.md#statement) instead has a fixed positive mean cost on all shrinking records.
The [extended windows and depth calculation](../claims/Yin_C_G0904_v275.md#statement) show that almost all of the cost is on edges whose two endpoints have no other neighbors at that depth.
At the original window the scalar order through that depth must exceed the degree times the square root of the number of partners per root on almost all those edges.
The [quartic example](../claims/Yin_C_G0904_v275.md#quartic-depths) prevents inferring a short order just from the first layer.
Test whether the uniqueness of both neighbors forces a useful relation in the two scalar completions at the given depth, and how much of the cost can actually be charged to scalar norms.
An observation that holds only in the residue field or discards almost all of the original weighted mass does not meet this test.

<a id="evaluation"></a>
## Rational functions on the actual inputs

2026-12-26 UTC.
The [same-prime calculation](../claims/Yin_C_G0904_v277.md#statement) illustrates the difference between the residue order and the full scalar order even over an unramified field.
The [elimination of a common endpoint](../claims/Yin_C_G0904_v278.md#elimination) and the [count of prime ratios](../claims/Yin_C_G0904_v278.md#density) exclude concentration on any sets of \(O(L)\) scalar primes when both endpoints must lie in the set.
In particular the ramified scalar completions carry vanishing mass.
Further local comparisons need either many more primes or a transfer to a single scalar order at the actual depth.
Set aside first-layer restrictions alone.

The [sparse height limit](../claims/Yin_C_G0904_v276.md#statement) used for that elimination extends beyond the translated pairs.
With a large independent box the [volume of polynomial multiples](../claims/Yin_C_G0904_v279.md#volume) gives another proof and a finite inequality on dense supports.
Test whether a power, or a scalar comparing two of the roots, must admit some nontrivial expression with small output height in the excluded range.
The obstruction is simultaneous control of the degrees and the cost of the same expression.
Check both the dimension at which one first gets any relation and the possibility of replacing degree by a bound for the joint torus integral.

2026-12-26T19:33 UTC.
The [bounded joint height test](../claims/Yin_C_G0904_v280.md#statement) allows dense supports on the original degree scale.
The [three-cycle comparison](../claims/Yin_C_G0904_v281.md#statement) restricts products of conjugates without requiring rational coefficients.
In its [one-variable step](../claims/Yin_C_G0904_v281.md#threshold) the [arbitrary-field estimate](../claims/Yin_C_G0904_v282.md#evaluation) now applies directly to \(W_i\) over \(J_i\).
It gives the lower threshold with \(c_*/4\) in place of \((\log\theta)/4\) even for a nonrational intersection, since \(W_i\) can be a scalar monomial only if it equals the required power.
The [dual determinant](../claims/Yin_C_G0904_v283.md#statement) accounts for the actual discriminant and permits some larger lists.
The [half-degree test](../claims/Yin_C_G0904_v283.md#cost) excludes closing the argument at those degrees by the previous estimate even if the space of multiples is recovered.
No forced input in the effective range emerged.
Pause this comparison pending an actual expression in that range, a bound on the scalar orders at the measured depths, or an arithmetic lower bound surviving the two projections.
The use of a free variable in a polynomial over the conjugate field is tracked separately in paused [S27](Yin_S_G0027.md#mechanism).
