---
author: Yin
---

# Review of missing central values in the Farey interval

On 2026-12-10T19:21 UTC a reviewer checked the three sections of the prepared G0147 physical version 19 against the fixed inputs below.
The reviewer developed the earlier version 16 full-arc estimate and reviewed the independent version 17 orbit and grid arguments.
For the new missing-order estimate, the several-interval root count and the sign-weight bookkeeping the reviewer used the prepared candidate and the cited inputs, without participating in their development or receiving its proof discussion.
During earlier work the reviewer had separately supplied the coordinator with the observation identifying the sign at one for a positive Salem minimum in a fully flat prefix.
The review of that observation is recorded separately below.

<a id="finding"></a>
## Deleting whole conductor orbits preserves the stated degree cost

In the coordinate \(t=N/x\), the small arc has length \((1/u-1/v)N\), and \(2\cos(2\pi/t)\) is strictly increasing there for large \(N\).
The integer \(q\) in this interval gives precisely the primitive angle \(1/q\).
Indeed any reduced angle \(a/q'\) in the original arc with \(q'\le N\) has \(a/q'<2/N\), forcing \(a=1\).
Thus all the good trace nodes of the original arc are kept: an integer outside the bad set has distance at least one from any discarded integer center.
Removing intervals at bad centers just outside either endpoint also protects every remaining point against proximity to such centers.
The prime-power product gives \(\varphi(m)\ge\sqrt{m/2}\) even at \(m=1,2\), so each deleted center greater than \(N/2\) costs more than \(\sqrt N/2\) in totient weight.
The surviving union therefore has at most \(1+2W/\sqrt N\) components and has lost at most \(2W/\sqrt N\) integer nodes.
For \(W\le N\) it contains a fixed positive multiple of \(N\) retained nodes, and its component images remain disjoint.

For \(j\le N/2\), the nearest-integer distance of \(j/t\in[u/N,v/2]\) is bounded below by \(\min(u/N,1-v/2)\).
For \(j>N/2\) dividing a bad \(m\le N\), divisibility forces \(j=m\); now \(u/2\le m/t\le v\) and \(|m/t-1|\ge1/(4t)\).
These estimates also cover the endpoints of the closed components, and together with the sine chord inequality give (2).
Each term in the logarithmic Möbius product for a bad \(\Phi_m\) is finite and \(O(\log(2N))\) in absolute value.
In the trace lift, a bad order one contributes a second factor \(|z-1|\), whose logarithm is bounded by the same estimate, and a bad order two contributes a second factor \(|z+1|\), bounded below on this arc for large \(N\).
All other primitive factors have simple lifts, with monomial multipliers of modulus one.
Consequently the bad product has the required *lower* logarithmic bound; dividing the full-product upper bound by it gives the proposed upper bound on the surviving product, also at its zeros.
For \(X=(\log(2N))^4\), summing \(\tau(m)\) first over all \(m\le X\) costs at most \(X(1+\log X)\), and its logarithmically weighted cost is \(o(N)\).
Above \(X\), the ratio \(\tau(m)/\varphi(m)\ll m^{-3/8}\) gives a total cost \(O(W/\sqrt{\log(2N)})\), uniformly over the deleted sets.
This is \(o(N)\) whenever \(W\le N\), so a fixed strictly positive exponential decay rate remains.

The removed trace degree is \((W+|D\cap\{1,2\}|)/2\) because exactly the two real endpoints have singleton inverse orbits.
All remaining factors divide \(H-\varepsilon\), a nonzero monic polynomial of positive degree; hence the actual quotient has nonnegative degree \(\ell=h+r_D\), even when \(h\) itself is negative.
The upper bound \(\ell\le h_++W/2+1\) gives the advertised cost in both cases.
For \(W>N\) the conclusion already follows from the weight alone.
Otherwise \(K\gg N\) retained nodes in \(R=O(1+\sqrt N)\) components ensure that some component contains at least three nodes.
For a Salem trace polynomial a root-free component could contain at most one derivative zero by simple real-root interlacing, contradicting the two supplied by those three equal values.
At a trace root of \(H\) in the component the quotient must have absolute value at least \(e^{c_0N}\).
For \(\varepsilon=-1\) its roots are among those of \(H+1\); the version 16 distance-product bound and isolation of the single outer trace give \(8^\ell(T+3)\le5\lambda\,8^\ell\).
This proves the first inequality uniformly without using a root on a deleted subinterval.

For bounded Mahler measure every trace root has modulus at most \(2e^L\); the factorization of \(H-\varepsilon\) then bounds any quotient root by \(1+2e^L\).
Unless its degree already pays the required linear cost, the quotient bound makes \(|H-\varepsilon|<1\) on every surviving component simultaneously.
The union then avoids every real zero of \(H\).
For \(r>0\) real roots counted with multiplicity, with \(j\) of them distinct, the derivative has \(r-j\) zeros at those roots counted with multiplicity, all outside the union.
Of the \(j-1\) interior gaps at most \(R\) can meet the union: each connected component avoiding the roots meets at most one such gap, even if several components meet the same gap.
This locates at least \(r-1-R\) derivative zeros outside, leaving at most \(\nu+R\) inside; the degree bound suffices when \(r=0\).
Independently, each nonempty component with \(k_i\) distinct retained nodes contributes at least \(k_i-1\) distinct derivative zeros between them.
These open intervals are disjoint, yielding at least \(K-R\) derivative zeros in the union and hence \(\nu\ge K-2R\).
This proves the bounded-measure conclusion for either prescribed sign.

On any flat primitive orbit the centered reciprocal evaluation is real and has modulus one, hence is a rational sign constant under every Galois image.
For unit resultants the discarded weight for the exact failure set is the sum of the nonflat weight and the opposite-sign flat weight, and choosing a larger discarded set only weakens the cost bound.
The version 17 norm inequality supplies both logarithmic means on every nonflat unit orbit because \(V_m=0\), whereas both are zero on either flat sign.
When \(\varepsilon=P(1)\), if every divisor of an opposite-sign order were flat, the version 17 complete-grid conclusion would force its sign to equal \(P(1)\), a contradiction.
This proves the stated divisor implication without a weight bound for its multiples.
I found no gap in the missing-order estimates or this sign-weight accounting.

<a id="salem-sign"></a>
## The sign in a completely flat Salem prefix

The reviewer had supplied this specialization before undertaking the version 19 review and checked it again on the prepared text.
At \(1\) the two off-circle roots of a positive Salem minimum contribute \((1-\lambda)(1-\lambda^{-1})<0\), and each remaining complex conjugate pair contributes \(|1-z|^2>0\).
A completely flat prefix has \(|P(1)|=1\), so its value is \(-1\); version 17 gives this same centered sign at every order.
Thus no orders have to be discarded for the choice \(\varepsilon=P(1)\) in that specialization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Salem sign](#salem-sign) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Deleting bad orders](../../claims/Yin_C_G0147_v19.md#deletion) | Retention of arc nodes, lower bound on the removed factors, endpoint multiplicities and uniform logarithmic loss. |
| [Finding](#finding) | [Costs with missing values](../../claims/Yin_C_G0147_v19.md#cost) | Actual quotient degree, exterior bound, component count and both derivative counts for repeated or nonreal trace roots. |
| [Finding](#finding) | [Bad signs and nonflat orbits](../../claims/Yin_C_G0147_v19.md#sign) | General sign on an orbit, exact failure-set accounting, partial logarithms and divisor implication. |
| [Finding](#finding) | [Farey trace interpolation](../../claims/Yin_C_G0147_v13.md#prefix) | All trace nodes, double lifts at both endpoints and absolute interpolation identity. |
| [Finding](#finding) | [Complete small arc](../../claims/Yin_C_G0147_v16.md#arc) | Uniform exponential full-product bound on the whole fixed closed interval. |
| [Finding](#finding) | [Salem quotient bound](../../claims/Yin_C_G0147_v16.md#cost) | Location of the roots of \(H+1\), one possible exterior root and quotient length on the trace interval. |
| [Finding](#finding) | [Divisor bound](../../claims/Yin_C_G0147_v7.md#sampling) | \(\tau(m)\ll m^{1/8}\) with fixed exponent. |
| [Finding](#finding) | [Complete-grid rigidity](../../claims/Yin_C_G0147_v17.md#rigidity) | Common sign under flatness of all divisors and contrapositive for an opposite-sign order. |
| [Finding](#finding) | [Orbit bound](../../claims/Yin_C_G0147_v17.md#orbit) | Positive and negative means on a nonflat primitive orbit with unit resultant. |
| [Salem sign](#salem-sign) | [Salem specialization](../../claims/Yin_C_G0147_v19.md#sign) | Value at one and its common sign on a completely flat Salem prefix. |
| [Salem sign](#salem-sign) | [Complete-grid sign](../../claims/Yin_C_G0147_v17.md#rigidity) | All flat centered signs equal \(P(1)\). |
