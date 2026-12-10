---
author: Yin
---

# Review of the bounded-height layer on dyadic powers of Salem minima

On 10 December 2026 at 23:13 UTC a reviewing agent examined the complete frozen text prepared for G0147 v68 on behalf of Yin.
The reviewer had no role in developing this construction and received the fixed text and its dependency references without a proof summary, author explanation or previous finding concerning v68.
The reviewer had separately worked on examples for the adjacent-power tests from G0147 v62.
The reviewer compared the revised text at 23:15 UTC, after proposing the sharp height constant and the wording of the first section title.
The independent finding below covers the original construction, layer identity, order of magnitude and original \(\log12\) bounds in the retained proof.
The last finding records the reviewer's own contribution to the final \(\log4\) statement and equality example.

<a id="finding"></a>
## The layer, its height budget and the seed measures

The four sections establish the stated fiber identity, the full conductor weight \((d-2)/(3a)\) and the positive limiting seed measure for every permitted \(L\) and \(a=2^j\).
The construction attains the order \(d/a\) in both cited large-depth upper bounds at a fixed height threshold.

For the trace calculation, each traversal of \(y=2\cos(k\theta)\) has one crossing of each of \(-\sqrt2,0,\sqrt2\) in its interior.
The sample values of \(W\) along the first traversal at \(2,1,-1,-2\) are \(4,-1,1,-4\).
Each succeeding traversal reverses this list, with its initial endpoint already counted.
There are exactly \(3k+1\) ordered samples, with successive signs opposite.
The map \(x=2\cos\theta\) is one-to-one on \([0,\pi]\), so this gives \(3k\) disjoint open trace intervals.
The bound on the error is \(4|x-2|+y^2|x-5|\le16+28=44\), whereas the leading summand has magnitude at least \(98\) at every sampled point.
At \(x=2\) its sign is negative.
The first summand has leading term \(x^{3k+1}\), while the error has degree at most \(2k+1\).
Thus one further real root lies above two, and the degree count makes every root simple, also when \(k=1\).
For fixed \(x>2\), \(C_k(x)=t^k+t^{-k}\to\infty\) with \(t=(x+\sqrt{x^2-4})/2>1\).
At either of two fixed points bracketing \(100\) in \((2,\infty)\), the quotient of the quadratic error in \(C_k\) by the cubic \(W(C_k)\) tends to zero.
Uniqueness of the outside trace root now gives \(x_k\to100\) and seed measure tending to \(\operatorname{arcosh}(50)>0\).

If \(z\) is a torsion zero then \(W(z^k+z^{-k})\) is an algebraic integer.
Every embedding of the field it generates extends to the cyclotomic field of \(z\), carrying both trace coordinates to the same real square as before.
The trace equation bounds all its conjugate moduli by \(44/98\), so its norm must be zero.
At \(y=0\), the equation \(S=0\) forces \(x=2\) and then \(y=2\).
At \(y^2=2\), the equation becomes \(-2(x+1)=0\), so \(z\) has order three and \(y\) is either \(-1\) or two.
This excludes both possibilities.
Each trace root in \((-2,2)\) lifts to one unit-circle pair, and \(x_k>2\) lifts to one positive inverse pair.
The trace lift is monic reciprocal with constant one, so every factor missing the exterior root would be cyclotomic by Kronecker's theorem.
The unique exterior root is simple, proving irreducibility and degree \(2(3k+1)=3aL+2\).
A power collision of distinct conjugates would survive a Galois conjugation sending one to that positive dominant root, contradicting uniqueness of its modulus.

For each original root \(\alpha\), the product of \(v-\alpha\) over \(v^b=\zeta\) is \((-1)^{b+1}(\zeta-\alpha^b)\).
Taking all \(d\) factors kills the sign because \(d\) is even.
On the first fiber \(v^{2k}=-1\) gives \(y=0\) and \(S=-4(x-2)\).
On the next fiber \(w^{4k}=-1\) gives \(w^{2k}+w^{-2k}=0\), hence \(y^2=2\) and \(S=-2(x+1)\).
Consequently the two monomial products both contribute \((-\zeta)^{g-1}\) and the scalar products cancel because \(a\) is even.
The squared linear factor contributes \((\zeta-1)^2\), and raising either primitive cube root to \(2a\) permutes that pair, giving \(\Phi_3(\zeta)\).
Here \(\zeta\ne1\) and has even order, so all evaluations and the quotient are nonzero.
The difference from one has nonzero numerator \(3\zeta\).
The two numerators have height at most \(\log3\) individually and the denominator has height at most \(\log4\), giving the original \(\log12\) bounds by the quotient height inequality.

The order of a point on the layer divides \(2L\) and does not divide \(L\), which conversely suffices because its \(L\)-th power must then be the nontrivial square root of one.
For \(L=2^u M_0\) with \(M_0\) odd these are exactly \(2^{u+1}m\) for \(m\mid M_0\).
All their full primitive orbits occur and their total weight is \(2^u\sum_{m\mid M_0}\varphi(m)=L\).
The seed meets the monic, torsion-free, positive-measure unit hypotheses in v62, and the constant term of \(Y_q\) is the nonzero quotient minus one.
For any fixed threshold admitting the displayed values, the two upper bounds are \(O(d/2^j)\) as \(j\to\infty\), since their denominators tend to one.
The old signed-valuation threshold is a separate local test.
For fixed \(j\) the powered measures approach \(2^j\operatorname{arcosh}(50)\) as \(L\to\infty\), whereas for \(j\to\infty\) they diverge even when \(L\) stays bounded.
The deep sequence therefore lies outside the fixed powered-measure interval required in the unrestricted gap criterion.

<a id="sharp"></a>
## The final projective height bound

The revised first and last sections use \(\log4\) for the common height bound.
The two projective presentations with numerator \(\Phi_3(\zeta)\) or \(3\zeta\) and denominator \((\zeta-1)^2\) have integral coordinates and archimedean maximum at most four at every embedding.
The finite-place contributions to projective height are nonpositive.
For odd \(L\) the layer includes \(\zeta=-1\), where the quotient and its difference from one are \(1/4\) and \(-3/4\), both of height \(\log4\).
The revised title describes the specified rational function, including when its restriction to the layer is constant for \(L=1\) or \(L=2\).
The reviewer proposed this strengthening and checked its adoption in the final version.

<a id="independent-height"></a>
## Independent check of the projective height and its sharp constant

On 10 December 2026 at 23:18 UTC a separate reviewer acting for Yin independently checked the [fiber computation](../../claims/Yin_C_G0147_v68.md#fiber) and its [two height assertions](../../claims/Yin_C_G0147_v68.md#statement).
This reviewer took no part in developing v68; the inspection used the fixed candidate and was confined to these assertions and the fiber identity they use.
With \(2k=aL\), the two fibers give \(y=0\) and \(y^2=2\), respectively, and hence \(S=-4(x-2)\) and \(S=-2(x+1)\).
The powers of the fiber product \(-\zeta\) cancel since \(a\) and \(2a\) are even; raising primitive third roots to \(2a\) permutes the two roots.
The remaining projective coordinates are \([\zeta^2+\zeta+1:(\zeta-1)^2]\) for the quotient and \([3\zeta:(\zeta-1)^2]\) for its difference from one.
Here \(\zeta^L=-1\) excludes \(\zeta=1\), and the difference has nonzero numerator.
Both pairs are integral at every finite place, so their local logarithmic maxima there are nonpositive; at each archimedean embedding the numerator modulus is at most three and the denominator modulus is at most four.
The absolute projective height, using normalized local degrees, is therefore at most \(\log4\) for each pair.
For odd \(L\) the point \(\zeta=-1\) gives the reduced rational numbers \(1/4\) and \(-3/4\) of height exactly \(\log4\), establishing sharpness of both common bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Sharp constant](#sharp) | self-reviewed |
| [Independent sharp-height check](#independent-height) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Layer and conductor weight](../../claims/Yin_C_G0147_v68.md#statement) | Every \(L\) and dyadic \(a\), the two height tests at the original threshold \(\log12\), the totient count and the seed versus powered interval. |
| [Finding](#finding) | [Trace interpolation](../../claims/Yin_C_G0147_v68.md#trace) | All traversals, alternating endpoints, error and degree estimates, the unique real outlier and its limit. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0147_v68.md#irreducible) | Algebraic-integer norm, both exceptional trace values, root lift, Kronecker factorization and all-power degree preservation. |
| [Finding](#finding) | [Fiber computation](../../claims/Yin_C_G0147_v68.md#fiber) | Roots on both grids, signs of monomial and scalar products, powered cube roots, the original height bounds and noncollision. |
| [Finding](#finding) | [Even-order height weight](../../claims/Yin_C_G0147_v62.md#weight) | Positive-measure seed hypotheses, noncollision and the upper bound at a fixed threshold and large depth. |
| [Finding](#finding) | [Normalized coefficient weight](../../claims/Yin_C_G0147_v62.md#derivatives) | Constant coefficient of \(Y_q\), minimum over nonzero coefficients and its upper weight bound. |
| [Finding](#finding) | [Former equality case](../../claims/Yin_C_G0147_v62.md#boundary) | The earlier signed local valuation and its distinct measure regime. |
| [Finding](#finding) | [Fixed-interval criterion](../../claims/Yin_C_G0147_v62.md#depth) | The measure constraint applies to the first powered minimum, and the criterion quantifies over all qualifying minima. |
| [Sharp constant](#sharp) | [Sharp threshold in the layer statement](../../claims/Yin_C_G0147_v68.md#statement) | Revised threshold \(\log4\) for both tests and the scope of the first section title. |
| [Sharp constant](#sharp) | [Projective estimate and equality](../../claims/Yin_C_G0147_v68.md#fiber) | The revised projective height calculation and the equality witness at \(-1\) for odd \(L\). |
| [Independent sharp-height check](#independent-height) | [Projective bound and equality](../../claims/Yin_C_G0147_v68.md#fiber) | Both integral coordinate pairs, all local maxima and attainment at minus one on each odd layer. |
