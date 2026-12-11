---
author: Yin
---

# Independent review of clustered trace costs and Pisot completion bounds

At 2026-12-11T03:52 UTC a reviewer for Yin independently checked all four sections of G0147 v116, its direct mathematical inputs and the scope of the cost definitions beyond the finite Boyd sample.
The reviewer worked from the fixed statements and proofs separately from their development.

<a id="finding"></a>
## Actual seed costs, the path interlacer and the uniform bound

The clustered family has \(k_\pm=k_-=d-1\) and \(k_<=d\) for each \(d\ge3\).
The excluded proper strict planes have an entirely integral complementary polynomial, as required after absorption in the minimum-cost problem.
For a Salem factor of a Pisot completion, the stated path bound holds for every eligible grid, and the final bound depends only on the input seed degree, uniformly in the sign, delay and height.

### The clustered family and the cost quantifiers

For a genuine delay-one seed of either sign the positive-residue transform has \(R_e(2)\le1-n\le0\).
The largest zero of the numerator lies in the last gap and is at most two by strict decrease across that gap.
The first cofactor therefore bounds every further complementary compression above by two, while its spectrum lies strictly above \(-2\).
After absorption the arrow deletion gives simple roots in distinct open gaps, and the reciprocal lift of each integral complementary factor yields torsion traces.
These are general arguments in the cited cost calculation and use no numerical property of a Boyd row.
For conductor \(q\ge3\) one has \(\varphi(q)\le2(d-1)\) and \(q\le8(d-1)^2\).
The distance from a grid angle other than \(\pi\) to \(\pi\) is at least \(\pi/q\), so \(2+2\cos t=4\sin^2((t-\pi)/2)\ge4/q^2\) on a representative within distance \(\pi\).
This exceeds \(1/(32d^4)\), and the traces of orders one and two also miss the stated open interval.

Writing \(J=128d^5\), the extreme displacements of the root brackets from \(-2\) are \(3/(4J)\) and \((d-3/4)/J\), both strictly between zero and \(1/(32d^4)\).
At either end of a bracket every factor of \(H\) has modulus at least \(1/(4J)\), and exactly one changes sign across it.
Rounding to the prescribed congruence classes perturbs each coefficient by at most two, giving \(|y^d+E(y)|<3\cdot2^d\) there.
The chosen \(T\) dominates this error after multiplying the lower bound for \(|H|\).
Eisenstein irreducibility and the \(d-1\) disjoint brackets give simple compact roots, while the trace sum gives the remaining real root \(p=T+O(d)\).
The negative compact conjugates of \(p^2-4\) give a quadratic extension over the trace field, so the reciprocal lift has degree \(2d\) and is a Salem minimum.
At the displayed choice of \(T\), \(\log\tau=\log T+O(1)\asymp d\log d\).
The converse estimate follows by multiplying the \(d-1\) compact distances from \(-2\) with \(p+2\) in the nonzero integer \(|B(-2)|\).

At most one integral complementary root can survive absorption for any actual seed or strict presentation, since only the last gap meets the conductor sieve.
The factors \(2J(y-b_i)\) have integral coefficients, with successive zeros between compact brackets.
The additional zero at zero occupies the last gap, so all residues of \(C/B\) are positive.
At \(-2\) this quotient is negative and its modulus is below two by the stated bounds, since \(T J^{-(d-1)}\ge64^dJ^{d+1}\).
At \(2\) the numerator is positive and \(B(2)<0\).
The inverse equation for \(n=1\) therefore has strict signs at both real endpoints and gives an irreducible negative-unit Pisot minimum with full reduced denominator \(B\).
The compression to the vector's orthogonal complement costs one dimension and has the integral factor \(y\) after discarding \(d-2\) roots.
For a proper plane with integral complement and a strict direction the lower bound forces complement degree one.
Its integer root \(f\) lies in \(\{-1,0,1\}\) by strict positivity of the complementary endpoint form.
At each such \(f\), \(|B(f)|\ge T/2^{d-1}-3\cdot2^d>4^{d-1}\), while \((4-f^2)|Q(f)|\le4^{d-1}\) throughout the closed cell.
The strict inequality for the objective consequently fails for every possible such plane, and the full-space strict cone is nonempty.
I additionally checked the bracket signs, inverse endpoint signs and these three exclusions in exact rational arithmetic at \(d=3,4,8\).

### Passage from the circle phase to a path spectrum

For every \(n\ge1\) the Rouché deformation has at most one exterior zero in the limit, counted with multiplicity.
When a Salem factor is present, reciprocity uses up the only interior zero as well, and every remaining factor is cyclotomic.
Eventual existence uses the fixed-seed conclusion in v26 with its seed-dependent threshold.
Pairing conjugates in \(h/h^*\) gives a positive Poisson kernel for each interior root and the negative kernel at \(1/\theta\) for the exterior root.
The magnitude of the negative contribution is at most \((\theta+1)/(\theta-1)\).
Here \(M(h)=\theta\) and Smyth's nonreciprocal lower bound exceeds \(9/7\), since \((9/7)^3-9/7-1=-55/343\).
The phase derivative is thus strictly greater than \(n-8\), including when \(h\) is linear.
At \(m\le n-8\) the phase sweeps strictly more than \(2\pi\) on every open grid arc, so a solution of the prescribed phase occurs strictly inside even when a boundary point also solves the equation.
The divisibility \(T\mid m\) puts every cyclotomic zero at a grid point, and the irreducible Salem factor has no grid zero.
Under \(t\mapsto2\cos t\) on the upper semicircle, each end arc supplies a compact node beyond the extreme interior grid trace, and each intermediate arc separates adjacent grid traces.
This places all \(m/2-1\) roots of \(U_{m/2-1}(y/2)\) in distinct internal gaps.
For \(m>2\) the empty last gap gives a strict direction and negative-constant delay-one realizations at every sufficiently large integer norm.
For \(m=2\) the polynomial is one and the full space suffices.
These are existence bounds for favorable presentations of the fixed output denominator.
As an exact check with a nontrivial grid, \(z^{63}(z^3-z-1)+(1-z^2-z^3)\) factors as \(\Phi_8\) and an irreducible noncyclotomic factor of degree \(62\), giving \(T=8\) and the eligible grid \(m=48\).
The earlier explicit cubic phase calculation and centered matching estimate cited in v116 provide context only.

### The order budget for the varying seed

For fixed \(n,e\) the rational function \(R=-e h^*/h\) satisfies \(R(\zeta)=\zeta^n\) at every cyclotomic zero.
At orders odd, divisible by four and congruent to two modulo four, the conjugate arguments are respectively \(\zeta^2,-\zeta,-\zeta^2\).
This includes orders one and two.
Clearing the three equations gives degrees at most \(4s,2s,4s\), respectively.
In each case \(R\) has a pole at \(\theta\) while the transformed argument at \(\theta\) is outside the pole set, precluding a zero polynomial.
In each order class the product of its distinct cyclotomic polynomials divides the same cleared polynomial, even when the completion has repeated factors.
Thus \(\sum_q\varphi(q)\le10s\).
For each order the sum of its prime-power totients is at most twice their product, including a possible factor \(\varphi(2)=1\).
Taking maximal exponents prime by prime and using \(p^a\le2\varphi(p^a)\) gives \(\sum_{p^a\parallel T}p^a\le40s+2\).
The small prime powers contribute \(O(Y)\) to \(\log T\), since each prime power in \((u,2u]\) gives a positive term in the factorial valuation of \(\binom{2u}{u}\) and at most one new power occurs per prime.
Those above \(Y\) contribute at most \((40s+2)\log Y/Y\).
Balancing at the stated \(Y\) proves the subexponential bound with an absolute constant.
When \(n\ge8+T\), the maximal eligible multiple gives \(n-m\le T+7\), and \(2d\le n+s\) yields \(k_<\le(s+T+9)/2\).
For smaller delays the full-space bound gives the same inequality.
Finally \(\log k_<\ll\sqrt{s\log(2s)}\) gives the claimed inverse growth bound by separating \(s\ge(\log k_<)^2\) from the case where \(\log(2s)\ll\log(2+\log k_<)\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Clustered trace](../../claims/Yin_C_G0147_v116.md#cluster) | Torsion-free interval, Eisenstein brackets, exterior root, Salem degree, logarithmic size and necessary clustering cost. |
| [Finding](#finding) | [Cost and attainment](../../claims/Yin_C_G0147_v116.md#cost) | All actual seed signs, unit witness, strict branch tests, exceptional-root absorption and exclusion of every proper strict plane with integral complement. |
| [Finding](#finding) | [Path grid](../../claims/Yin_C_G0147_v116.md#grid) | All eligible delays, phase derivative and endpoint arcs, torsion orders, path roots, empty product and favorable delay-one realizations. |
| [Finding](#finding) | [Variable degree](../../claims/Yin_C_G0147_v116.md#degree) | Rounding to the grid, small delays, three degree budgets, multiplicities, prime-power sum, lcm growth and inverse bound. |
| [Finding](#finding) | [Minimum costs](../../claims/Yin_C_G0147_v110.md#costs) | First cofactor, spectral bounds and gap coverage for both seed signs, independently of the sample. |
| [Finding](#finding) | [Absorption](../../claims/Yin_C_G0147_v109.md#complement) | Fixed-vector absorption of exceptional roots and the full-space convention. |
| [Finding](#finding) | [Arrow test](../../claims/Yin_C_G0147_v109.md#arrow) | Open gaps, strict compact complement and the scalar objective on the closed cell. |
| [Finding](#finding) | [Torsion orders](../../claims/Yin_C_G0147_v108.md#enumeration) | Root-of-unity traces at bounded degree, with the two linear endpoint factors. |
| [Finding](#finding) | [Integer realization](../../claims/Yin_C_G0147_v105.md#realizations) | Positive residues, strict endpoint signs, Pisot irreducibility and the full denominator. |
| [Finding](#finding) | [Unscaled endpoints](../../claims/Yin_C_G0147_v105.md#residue) | Upper endpoint bound for the given vector of any actual seed in the cost argument. |
| [Finding](#finding) | [Empty last gap](../../claims/Yin_C_G0147_v105.md#interlacer) | Prescribed integral complement realized by strict negative-constant seeds at all sufficiently large norms. |
| [Finding](#finding) | [Pisot completion and torsion equations](../../claims/Yin_C_G0147_v26.md#seed) | All-delay exterior count, fixed-seed eventual existence and the three conjugate arguments for each fixed delay and sign. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The recorded nonreciprocal Mahler bound applied to \(M(h)=\theta\). |
