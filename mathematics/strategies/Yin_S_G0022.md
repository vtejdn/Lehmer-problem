---
author: Yin
---
# Thin-annulus resultants, short lattice multiples and cofactor avoidance

<a id="annular-resultant-cofactor-avoidance"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Defer short multiples and power certificates until there is an actual integral upper estimate or a way of using the quotients by the compulsory factors. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a new construction that avoids the shared factors or uses the quotients without losing the simultaneous arithmetic information. |
| parent | [Arithmetic heights and resultant route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Periodic lifts and annular comparisons in S4](Yin_S_G0004.md#periodic-lifts) | Split from S4 on 2026-12-16 UTC to elevate the C147v225--v228 thin-annulus resultant and short-multiple cofactor-avoidance duality as an independently managed primary route distinct from S4's torus averages and S8's dyadic-grid signed correlations. |

<a id="mechanism-and-duality"></a>
## Three-way duality on power towers and thin exterior annuli

2026-12-16 UTC.
Split from [parent S4](Yin_S_G0004.md#arithmetic-resultant-route) under the [macro-strategic convergence](Yin_S_G0001.md#adaptive-allocation) because [C147v225](../claims/Yin_C_G0147_v225.md#statement), [C147v226](../claims/Yin_C_G0147_v226.md#statement) and [C147v228](../claims/Yin_C_G0147_v228.md#statement) reduce the unrestricted positive-gap question along degree-preserving strict records to a divisibility problem on full \(\mathbb Z[z]\) polynomials (automatically satisfying the rank-\(\ge d/2\) integrality observation gate of [C910v16](../claims/Yin_C_G0910_v16.md#statement)).

Let \(P\in\mathbb Z[z]\) be a hypothetical sequence of strict Mahler-measure records of even degree \(d\ge 2\) preserving degree at all positive powers with \(0<m(P)\to 0^+\), and let \(F=P_j\in\mathbb Z[z]\) be the first dyadic power (\(p=2\)) entering the fixed positive window \(1\le m(F)<2\) (\(j\to\infty\)).
1. **Unconditional tower divergence with arbitrary integral cofactors ([C147v225](../claims/Yin_C_G0147_v225.md#cost), [Theorem 1](../claims/Yin_C_G0147_v225.md#tower)):**
   Define the cofactor-tolerant Sylvester score
   \[
   T(F)=\inf_{\substack{k\ge 1,\ U,V\in\mathbb Z[z]\setminus\{0\}\\ F^k\mid U,\ F\nmid V}}
   \left(\frac{\deg U+\deg V}{k d}+\frac{h(U,V)}{k}\right).
   \]
   On any prime-power tower \(P_i\) of a degree-preserving nontorsion algebraic unit, Sylvester elimination forces \(T(P_j)\ge 2\sqrt{c_p(j+1)}-c_p\) (\(c_2=(\log 2)/6\)) with no hypothesis on exterior root counts, moduli or arguments.
   Consequently, proving a uniform upper bound \(T(F)=O(1)\) on first window entries of strict records (or on the larger power-stable reciprocal window class of [C147v225](../claims/Yin_C_G0147_v225.md#criterion)) suffices to establish a uniform positive Mahler gap.
2. **Equivalence to thin-annulus resultants and bounded-degree trigonometric tests ([C147v225](../claims/Yin_C_G0147_v225.md#weights), [Theorem 3](../claims/Yin_C_G0147_v225.md#finite); [C147v226](../claims/Yin_C_G0147_v226.md#statement)):**
   Let \(\mathcal Q_d\) consist of all monic irreducible \(Q\in\mathbb Z[z]\) of degree \(n\ge 1\) whose roots all lie in the thin exterior annulus \(e^{1/d}<|\gamma|<e^{2/d}\) (so \(n/d<b=m(Q)<2n/d\) and \(\operatorname{Res}(F,Q)\ne 0\)), and let \(\mathcal Q_d(F)\subseteq\mathcal Q_d\) be the admissible Poisson-smoothed subfamily of unbounded degree \(n\to\infty\) satisfying the cofactor resultant cap (1) of [C147v226](../claims/Yin_C_G0147_v226.md#statement).
   Reversal symmetry (\(Q\) versus \(Q^*\), which share unit-circle modulus while having disjoint roots) and convex duality yield
   \[
   \frac{1+m(F)/2+\mathcal B(F)}{4}\ \le\ \frac{T(F)}{4}\ \le\ R_\infty(F)\ \le\ R(F)\ \le\ T(F)\ \le\ 6+\frac{m(F)}{2}+8\mathcal B(F),
   \]
   where \(R_\infty(F)=\lim_{N\to\infty}\sup_{Q\in\mathcal Q_d(F),\,\deg Q\ge N}\frac{\log|\operatorname{Res}(F,Q)|}{n(1+d b/n)}\) fixes \(F\) *before* taking the auxiliary degree \(n=\deg Q\to\infty\), and \(\mathcal B(F)\) tests even trigonometric polynomials of degree at most \(d\) constrained only against irreducibles \(A\ne F\) of degree at most \(16d\log(2d)\).
3. **Unconditional short multiples versus forced \(F\)-multiplicity and discriminant deficit ([C147v228](../claims/Yin_C_G0147_v228.md#statement), [#multiplicity](../claims/Yin_C_G0147_v228.md#multiplicity), [#removal](../claims/Yin_C_G0147_v228.md#removal)):**
   Covolume comparison on the \(n\)-dimensional lattice of multiples of \(Q\in\mathcal Q_d\) guarantees a nonzero \(C\in\mathbb Z[z]\) of degree \(<n\) with \(\log\|Q C\|_1\le\frac{4n}{d}+o_F(n/d)\) as \(n\to\infty\) for fixed \(F\).
   Writing \(k=\operatorname{ord}_F C\), \(s=k d/n\in[0,1)\), \(h=\frac{d}{n}\log\|Q C\|_1\), \(R=\frac{1}{n}\log|\operatorname{Res}(F,Q)|\), and \(\Delta_F=\frac{(d\log d-\log|\operatorname{disc}F|)_+}{d}\) ([C926v12](../claims/Yin_C_G0926_v12.md#discriminant-error), [C219v10](../claims/Yin_C_G0219_v10.md#bound)), one has
   \[
   R\le h+2 m(F)+s\,\Delta_F+s\log\frac{2e}{s}.
   \]
   If \(k=o_F(n)\) along a sequence achieving \(R_\infty(F)\), dividing \(C\) by \(F^k\) produces \(D=C/F^k\in\mathbb Z[z]\) avoiding \(F\) with \(\log\|Q D\|_1\le\frac{4n}{d}+o_F(n/d)\), immediately bounding \(R_\infty(F)\) and \(T(F)\).
   Conversely, \(R\ge 10+\eta\) (\(\eta>0\)) forces **every** short multiple (\(h\le 4+o_F(1)\)) to carry positive \(F\)-multiplicity density \(s\,\Delta_F\ge\eta\) (already impossible when \(\Delta_F=0\)).

<a id="next-step"></a>
## Current tests and the order of the limits

2026-12-29T01:14 UTC.
I kept this route paused after the [growing degree comparison](../claims/Yin_C_G0147_v300.md#multiples).
On selected shrinking records one can choose many independent short multiples whose cofactors have few positive factors relative to the prescribed multiplicity.
The [three simultaneous bounds](../claims/Yin_C_G0147_v300.md#test) require a family of tests with enough divisibility after the degree and measure charges.
The single prime congruences for the usual powers do not provide such a family.

2026-12-26T02:57 UTC.
I am pausing this branch at the [single multiple obstruction](../claims/Yin_C_G0147_v252.md#statement).
On a subsequence of every shrinking record sequence it would suffice to find an integral multiple \(F^a\mid G\ne0\) with \((\deg G)\log\|G\|_1=o(a^2dj)\), using the notation below.
The [power criterion](../claims/Yin_C_G0147_v284.md#statement) now applies even to different irreducible orbits of rational powers with torsion twists.
Its stated comparison can yield a fixed positive bound only with a positive fraction at logarithmic residue multiplicity for a bounded prime and bounded numerator and degree multiplier.
In that case [two powers suffice](../claims/Yin_C_G0147_v284.md#lower).
With bounded abelian intersection the [original minimum](../claims/Yin_C_G0147_v284.md#example) must already have this concentration.
The Salem family there rules out forcing it by bounded measure, power stability and primitivity alone.
The [field comparison](../ledger/Yin_L_G0469_v1.md#overlap) tests the proposal to create such collisions by an extension.
The [projected lattice calculation](../ledger/Yin_L_G0470_v1.md#projection) tests simultaneous rounding after orthogonal projection.
Matching the two components still requires an upper estimate for the integral sublattice or a special residue class.

The [weaker estimate](../claims/Yin_C_G0147_v284.md#unscaled) with the multiplicity factor outside the minimum and the [entropy calculation](../claims/Yin_C_G0147_v284.md#rational) exclude a gain from merely adding denominator indices.
The restart conditions in the Task association apply throughout the earlier tests below, including refinements at the asymptotic coefficient \(9/4\).
The leading arithmetic question remains a uniform one.

2026-12-20 UTC.
Let \(F\) have degree \(d\) at the first positive dyadic window of a strict record, with \(j\) squarings.
For \(k\ge1\) and nonzero \(G\in\mathbb Z[X]\) divisible by \(F^k\), price the larger of \(\lambda\deg G/d\) and \(\log\|G\|_1\) per copy.
By [C147 v229](../claims/Yin_C_G0147_v229.md#statement) its infimum \(B_\lambda(F)\) at \(\lambda=1\) lies between \(T(F)/2\) and \(T(F)\).
The [finite construction](../claims/Yin_C_G0147_v229.md#proof) has no requirement on the other factors.
For every \(\lambda>0\) the exact value is the supremum of
\[
  \frac{\log|\operatorname{Res}(F,Q)|}{\deg Q+d\,m(Q)/\lambda}
\]
over primitive nonreciprocal irreducibles with nonzero constant coefficient, or the limiting supremum over monic expanding irreducibles of growing degree.
The [realization](../claims/Yin_C_G0147_v229.md#source) uses the [Orloski–Sardari statement](../audits/literature/OS23/readme.md#realization).
Keep the distinction between the open band with inner radius one there and the tighter two radii and simultaneous tests of [v226](../claims/Yin_C_G0147_v226.md#statement).

The constructive target on a subsequence of every shrinking sequence is [one multiple with \((\deg G)\log\|G\|_1=o(jdk^2)\)](../claims/Yin_C_G0147_v229.md#records).
The degree and coefficient costs need not be comparable.
On the other side, test whether the normalized resultant can be controlled using the distribution of all roots of an expanding \(Q\).
In both tests the record and \(F\) are fixed before allowing auxiliary degrees or multiplicities to grow.

The [simultaneous section in C147 v231](../claims/Yin_C_G0147_v231.md#section) gives the two conductor memberships and exact mixed resultants.
Test the [joint cost](../claims/Yin_C_G0147_v231.md#limits) after projection, retaining the squared multiplicities in the discriminant.
Bounded measure before projection alone cannot control this cost in the [large order regime](../claims/Yin_C_G0147_v231.md#reduction).
Set aside the [signed shifts](../claims/Yin_C_G0147_v231.md#shifts) of bounded relative width, retaining the pure sections and [unexcluded adjacent representatives](../claims/Yin_C_G0147_v231.md#adjacent).
The [binary construction without same-degree ancestry](Yin_S_G0019.md#binary-window) has yet to meet the measure window.

<a id="forced-degree"></a>
### The contributions of all forced factors

2026-12-20 UTC.
Use the [strict degree budget](../claims/Yin_C_G0147_v254.md#statement) \(x>1\) and write \(W=d(x-1)\).
Let \(b\) be the infimum of \(\log\|F^aH\|_1/a\) for integral nonzero cofactors of degree less than \(aW\).
The [limiting logarithmic covolume](../claims/Yin_C_G0147_v254.md#energy) now splits as
\[
                        V(0)=Wb+\int_b^\infty \Delta(s)\,ds,
\]
where \(\Delta(s)\) measures the degree forced into every cofactor below height \(s\), divided by the exponent.
The [simultaneous inequality for earlier powers](../claims/Yin_C_G0147_v254.md#tower) retains their cross-resultants.
The missing estimate is an upper bound on the remaining contribution \(Wb\) relative to \(jW/x\).
Seek a lower bound for the integral close enough to \(V(0)\) to leave \(xb=o(j)\) on a subsequence of every shrinking record sequence.
Alternatively choose [prescribed real multiplicities](../claims/Yin_C_G0147_v254.md#count) with \(xV(t)/w_t=o(j)\).

For a second formulation use the [unique minimizing test](../claims/Yin_C_G0147_v255.md#statement) for the count, with both [upper and lower bounds](../claims/Yin_C_G0147_v255.md#two-sided) on the polynomial logarithms.
At the first minimum [the limiting rank determines the maximum difference](../claims/Yin_C_G0147_v255.md#threshold) between the degree charge and half the energy.
Every maximizing test has equality at each factor forced at some strict height above \(b\).
Compare that requirement across powers of one irreducible while retaining the angular exclusions on the measures for the count.

The [local depth estimate](../claims/Yin_C_G0147_v252.md#statement) requires
\[
                     xb\ge \frac{\log 2}{3}E_2(F)
                                \ge \frac{\log 2}{3}(j+1).
\]
Retain the larger bound from repeated geometric roots modulo two when applicable.
If both charges of one multiple are at most \(K\sqrt j\), its exponent must be at least of order \(j/\log j\) for fixed \(K\).
The [squarefree example](../claims/Yin_C_G0147_v252.md#squarefree) and [quotient comparison](../claims/Yin_C_G0147_v252.md#quotients) limit the gain available from the indicated valuation estimates alone.

<a id="unique-test"></a>
### The optimal test at the first minimum

2026-12-20 UTC.
Use the allowance \(W=d(x-1)>0\) as variable, set \(D=d+W\) and denote the same first price by \(b(W)\).
For the [unique maximizing probability and charge](../claims/Yin_C_G0147_v259.md#statement) we have
\[
  b(W)=\int\log|F|\,d\rho_W-W\tau_W,\qquad
                  -b'(W)=\tau_W=\tfrac12 E(\rho_W)>0.
\]
The [strict inequality and endpoint limits](../claims/Yin_C_G0147_v260.md#statement) give \(b(W)-m(F)=\int_W^\infty\tau_v\,dv\).
On first entries a sufficient target is \(x=o(j)\) and \(x\int_W^\infty E(\rho_v)\,dv=o(j)\) on a subsequence of every shrinking record sequence.
The equalities are for each fixed input.
The tests \(\int\log|P|\,d\rho_W+\tau_W\deg P\ge0\) still apply to every nonzero integral \(P\).

The [interpolation derivative](../claims/Yin_C_G0147_v256.md#statement) allows a test without an initial short multiple.
For fixed \(x\) and positive additive error, [a finite list](../claims/Yin_C_G0147_v256.md#cutoff) of reciprocal factors of degree \(O(d\log d)\) suffices for the covolume infimum.
The [full squarefree product](../claims/Yin_C_G0147_v259.md#rank) of all the forced factors at that margin satisfies the same order of degree bound.
At a given \(W\) distinguish the degree remaining at the threshold from the total degree of these distinct factors.
If the normalized rank tends to zero, that total degree must grow at least logarithmically in the reciprocal rank.
Its reflected root probability then tends to \(\rho_W\) and its normalized measure to \(\tau_W\).

For [every asymptotically optimal integral multiple](../claims/Yin_C_G0147_v261.md#statement), pass to limiting multiplicities on fixed factors.
Any remaining degree \(w\) contributes exactly \(w\tau_W\) in normalized measure and \(w\rho_W\) in reflected roots.
One [realization](../claims/Yin_C_G0147_v261.md#realization) uses a power of a single changing irreducible approaching the dual supremum for all this degree.
The [least simultaneous multiplicities](../claims/Yin_C_G0147_v261.md#least) maximize \(w\).
Compare the two cases \(w_*=0\) and \(w_*>0\) in (4) there.
For the second, a positive remaining degree controls the energy distance between the maximizing tests at different allowances.

All [irreducibles of growing degree approaching the exact score](../claims/Yin_C_G0147_v260.md#resultants) converge to this same reflected probability.
Both the logarithmic discriminant divided by squared degree and the normalized logarithmic resultant of two distinct optimizing sequences tend to zero.
Under [the near-circle condition](../claims/Yin_C_G0147_v260.md#escape), a vanishing fraction of roots carries asymptotically all the measure in the monic case.
The condition holds at sufficiently early levels of every hypothetical shrinking record sequence for each fixed \(x>1\).
Bounding all the root radii of the monic auxiliary polynomial by a fixed constant in that setting costs a strictly positive amount even in the degree limit.
Keep this loss distinct from the difference between the two powers in a tower.

For the [earlier-power matrix](../claims/Yin_C_G0147_v258.md#volume), the [bound for a growing dyadic range](../claims/Yin_C_G0147_v258.md#scope) is on the quadratic expression computed from its principal matrix.
When \(x,b\asymp\sqrt j\), the last \(\tfrac12\log_2 j-O(1)\) levels alone account through that expression for at most half the normalized covolume logarithm.
This leaves the actual forced-degree integral on those levels, interactions with earlier ones and unbounded odd parts to be tested.
The [simultaneous multiplicity inequality](../claims/Yin_C_G0147_v258.md#statement) charges different odd parts against one height budget.

<a id="allowed-factors"></a>
### Restricting the cofactor and the radii of the auxiliary roots

2026-12-20 UTC.
The [radial remainder of C147 v263](../claims/Yin_C_G0147_v263.md#statement) removes the near-circle hypothesis from the preceding large-root conclusion.
For every monic irreducible reciprocal input of positive measure, bounding the moduli of all roots of a monic irreducible comparison by \(\exp(L)\) gives an upper bound on the limiting ordinary score of \(b(W+c_L)\).
The [allowance increment](../claims/Yin_C_G0147_v263.md#loss) is bounded below for fixed \(L>0\) in the positive dyadic window.
It is an absolute increment in \(W\), and the decrease of \(b\) has no known uniform lower bound here.
Every fixed expanding comparison, even a product, loses a strictly positive amount in the reflected score as well.

At each fixed \(F,W\), [an arbitrary allowed family](../claims/Yin_C_G0147_v264.md#statement) of irreducibles retains \(b(W)\) exactly when it contains every individually compulsory factor and has polynomials of unbounded degree with charged height tending to zero.
When there are infinitely many compulsory factors, they already suffice together.
The [degree bound in every neighborhood](../claims/Yin_C_G0147_v264.md#mass) forces a positive fraction above any fixed degree threshold in nearly optimal multiples, with the fraction depending on that threshold.
All cyclotomics together with the earlier minima on one fixed tower still miss the exact price.
A search at specified additive error may still use the finite list.
A minimizing sequence with monic cofactors requires unbounded root radii, while large leading coefficients can contribute in the nonmonic case.
No nonreciprocal irreducible has [zero charged height](../claims/Yin_C_G0147_v263.md#exclusion) at the optimum.

<a id="power-degree"></a>
### The degree common to short multiples on a growing tower

2026-12-20 UTC.
For a first entry at depth \(j\), let \(s>b(W)\) and \(X_0=W/d\).
The [lower bound for arbitrary integral cofactors](../claims/Yin_C_G0147_v266.md#statement) requires compulsory degree at least of order \(d\sqrt{\log X_0}\) per copy if \(X_0\to\infty\) and \(X_0s=O(j)\).
For \(X_0\asymp j\) and bounded \(s\) this increases to order \(dj\).
Only \(O(d)\) then comes from the preceding half of the tower and all torsion rotations of the designated and later powers together.
Find how the rest could be distributed among much earlier levels, cyclotomics and other low-height factors.
The [matrix estimate with penalties](../claims/Yin_C_G0147_v266.md#matrix) can test smaller selections by their actual differences.

By the [signed logarithm comparison](../claims/Yin_C_G0147_v269.md#lists), even removing a sublist whose logarithm is invariant under multiplication by every \(M\)-th root of unity for a single integer \(M>8C\) leaves [a positive fraction of the degree](../claims/Yin_C_G0147_v269.md#statement) outside the exceptional levels.
The bound is uniform in that order.
The [bounds on prime exponents](../claims/Yin_C_G0147_v271.md#statement) allow any fixed finite set of primes coprime to this \(M\) when the individual factors in \(\mathbb Z[X^M]\) have been removed.
For each fixed box in (2) there, either the retained noncyclotomic factors or the retained cyclotomic orders in that box must supply substantial degree.
The estimate decays with the position of the box.

The [depth count at two](../claims/Yin_C_G0147_v270.md#statement) permits arbitrary integral witnesses.
Allowing separate depths gives a lower bound on the [least common multiple of the homogenized reductions](../claims/Yin_C_G0147_v275.md#tower) for every substantial part of the compulsory degree.
For fixed dyadic \(M>8C\), remove the [rational powers and torsion twists of unrelated bases](../claims/Yin_C_G0147_v275.md#powers) within the budget in (7) of that result.
In particular, arbitrarily many bases whose reductions divide the reduction of the original minimum can use the odd data in [v270 (8)](../claims/Yin_C_G0147_v270.md#tower).
The two endpoint valuations enter separately when the bases are nonunits.
Investigate whether the remaining large least common multiple is compatible with the height and mutual resultants of the same compulsory factors.

The [pairwise resultant estimate](../claims/Yin_C_G0147_v278.md#statement) now selects a substantial family at each of most of the first several dyadic powers.
The selection may depend on the power.
Against the whole selected family each row has a bounded weighted logarithmic cost per degree after a sign change.
The [simultaneous bounds on reductions](../claims/Yin_C_G0147_v278.md#reductions) imply a linear lower bound at two for the degree of the least common multiple of every subfamily, with projective multiplicities retained.
Test overlaps at odd primes on this same family together with the designated row, whose allowed cost has a different scale.

For [cyclotomic prescriptions alone](../claims/Yin_C_G0147_v265.md#covolume), a degree cost \(o(W)\) cannot reach covolume price \(O(j/x)\) as \(x\to\infty\).
The [Fourier bound](../claims/Yin_C_G0147_v265.md#fourier) allows the corrections to consume the full degree budget.
For the opposite direction, [smoothing separately at different orders](../claims/Yin_C_G0147_v267.md#upper) saves at least half the leading excess of the unweighted covolume for each fixed input without circle roots.
For varying inputs use the frequency cutoff and error scales in (3) there.
For [arithmetic tests at small charge](../claims/Yin_C_G0147_v267.md#statement) the corresponding half bound has an additive error on the scale of that charge.

The [dynamical comparison](../claims/Yin_C_G0147_v262.md#dynamics) keeps the change of charge under squaring.
Use the [strict-price terms](../claims/Yin_C_G0147_v262.md#finite) even when the limiting rank vanishes.
The [block estimate](../claims/Yin_C_G0147_v262.md#block) constrains the sum of the contributions from sign changes, forced factors and energy distances.
The [application to shrinking records](../claims/Yin_C_G0147_v262.md#records) uses its condition (9) for forcing the preceding levels.
The example with torsion permits increasing degrees on passage to earlier levels.

<a id="prime-distribution"></a>
### The original minimum at the prime scale

2026-12-20 UTC.
Use the original reciprocal minimum \(P\), of degree \(d\) at all positive powers, and write \(\mu=m(P)\to0\), \(L=\log(1/\mu)\).
The scaled quantity here is \(\mu(\log d/\log\log d)^3\).
For a comparison with the historical coefficient \(9/4\), the [weighted orbit estimate](../claims/Yin_C_G0147_v268.md#statement) keeps the discriminant, order indices, mixed resultants and short traces together.
The [full radial energy](../claims/Yin_C_G0147_v272.md#energy) also tests the dispersion of the logarithmic radii.
For [the score with that statistic](../claims/Yin_C_G0147_v277.md#score), the optimal prime weights have a sine profile at positive dispersion and a linear profile at zero.
This computes the optimum after the indicated radial estimate and omission of the arithmetic surplus.
At dispersion tending to \(1/2\) it gives the lower coefficient \(32/\pi^2\).
For a Salem number the dispersion is \(1/d\).
Approaching \(9/4\) would require [concentration of radial height](../claims/Yin_C_G0147_v272.md#statement), [orthogonality at distinct fixed powers](../claims/Yin_C_G0147_v273.md#statement) and [convergence of the weighted counts in short arcs](../claims/Yin_C_G0147_v273.md#arcs).
The latter is an integral over centers and allows exceptional arcs.
The [mean square estimate](../claims/Yin_C_G0147_v282.md#square) now controls the second moment over those centers.
For the difference between two independently drawn angles the [relative error tends uniformly to zero](../claims/Yin_C_G0147_v282.md#statement) for all centers and all radii at least \(c\mu^{1/3}L/d\) with any fixed \(c>0\).
The estimate permits removing any vanishing mass before renormalization.

If the scaled quantity tends to \(9/4\), take the degree allowance \(dx\) per copy with \(x=3(2/3)^{1/3}/(4\mu^{1/3})\).
The [whole distribution of successive minima](../claims/Yin_C_G0147_v274.md#statement) must have limiting tail \(\min(1,4(2/3-y)_+^2)\) in logarithmic height divided by \(L\).
The first price is asymptotic to \(L/6\).
The [integrality of each order](../claims/Yin_C_G0147_v274.md#copies) rules out any near-minimizing witnesses \(P^aJ\) with bounded \(a\mu^{1/3}\).
At each fixed \(y>1/6\), even the [squarefree product of the factors close to equality](../claims/Yin_C_G0147_v276.md#statement) must agree with the specified prime list up to lower order errors in both degree and total measure.
The [optimizing measure for the count](../claims/Yin_C_G0147_v276.md#measure) is then approximated in energy by a positive combination of smoothed powered orbits.
The [pencil estimate and Cauchy sums](../claims/Yin_C_G0147_v281.md#statement) give an angular test even for a Salem unit.
Use every powered minimum in the indicated prime range and assign phases separately to the simple poles.
In the Salem case one may omit both real poles at each prime.
At the benchmark the positive logarithm of the modulus of the sum divided by \(\log d\) must then approach one in mean absolute error against arclength.
A choice producing cancellation on a set of fixed positive arclength at a fixed power of \(d\) below this scale would exclude that limit.
For [the shorter prime range](../claims/Yin_C_G0147_v281.md#fixed-price), use the complementary measure, keeping the price parameter fixed.
The [regular polygon calculation](../ledger/Yin_L_G0468_v1.md#polygon) illustrates why the two angular conditions can coexist after forgetting the prime labels.
A conflict at \(9/4\) alone would still leave the unrestricted uniform gap open.

<a id="power-optimum"></a>
### Which power comparisons can improve the leading coefficient?

2026-12-20 UTC.
Enlarging the [optimized prime comparison](../claims/Yin_C_G0147_v277.md#score) to [all positive exponents](../claims/Yin_C_G0147_v279.md#statement) preserves the leading value, even with the \(p\)-adic valuation of the smaller exponent in each prime power ratio.
Every asymptotically maximizing choice approaches the same weights in squared norm.
That result allows the radial statistic and the diagonal logarithms.

For the [full block determinant of C232 v2](../claims/Yin_C_G0232_v2.md#multilevel-exact-block-ceiling), write \(\delta=\log d-d^{-1}\log|\operatorname{disc}P|\).
As \(\delta\to\infty\), the [exact optimum of the specified lower certificates](../claims/Yin_C_G0147_v280.md#statement) is
\[
  \left(\frac{9B(B+1)}{(2B+1)^2}+o(1)\right)
                                \left(\frac{\log\delta}{\delta}\right)^3
\]
when each multiplicity away from the original orbit is at most \(B\).
The estimate is uniform in the cap, with \(9/4\) for no cap.
The [integer construction](../claims/Yin_C_G0147_v280.md#layers) attains the leading coefficient using only one and the primes.
This closes the search for an improvement by varying only these exponents and multiplicities with the stated arithmetic lower bounds.
It gives no upper estimate on the omitted arithmetic surplus for genuine units.
Require a further input from the actual indices, mixed resultants, angular distribution or another arithmetic constraint before trying a new choice of weights in these comparisons.

The [comparison of the two optimized scores](../claims/Yin_C_G0147_v283.md#statement) now controls even the error from allowing composite exponents.
For \(L=\log(1/\mu)\) that error is \(o(L^{-b})\) for each fixed \(b>0\), uniformly in the radial parameter.
At radial parameter zero use the [next term](../claims/Yin_C_G0147_v283.md#expansion) before converting to degree.
The [degree bound](../claims/Yin_C_G0147_v283.md#degree) is asymptotic and still tends to zero as a lower bound for \(\mu\).
These estimates do not bound the omitted surplus on the relevant power pairs.

<a id="prescribed-values"></a>
### Prescribed values at a powered root

2026-12-20 UTC.
For a fixed \(F\), the [two restrictions in C147 v236](../claims/Yin_C_G0147_v236.md#tests) preserve the full value \(B_\lambda(F)\).
One can require a power of two times a unit in the original order, or one rational prime as the resultant.
The [fixed ray class proof](../claims/Yin_C_G0147_v238.md#prime) supplies the latter primes independently of the [prime-element estimate and its qualifications](../audits/literature/Kai22/Yin_U001.md#limitations).
If \(F\) has \(r\) roots inside the disk, the [least shift \(r+1\)](../claims/Yin_C_G0147_v239.md#statement) for a single Salem cofactor still permits the full value and every sufficiently large dyadic exponent.
For [successive remainders](../claims/Yin_C_G0147_v241.md#transfer) we can secure two levels at a sublinear number of indices.
The [minimum total precision](../claims/Yin_C_G0147_v241.md#obstruction) is possible arbitrarily close to the supremum, so the first value alone does not force any further precision.

For one repeated factor, [C147 v242](../claims/Yin_C_G0147_v242.md#construction) prescribes a linear number of successive remainders at full precision.
For fixed \(F\), all sufficiently large primes \(p\) allow \(F^t\mid Z\bmod p^e\) for \(t\) of order \(e\log p/B_1(F)^2\) at half the best score, and the [upper bound](../claims/Yin_C_G0147_v242.md#depth) has the same order.
The threshold in \(e\) may depend on \(F,p\).
With [the simultaneous restrictions](../claims/Yin_C_G0147_v242.md#competitors), two has an additional bound from the [preceding minimum](../claims/Yin_C_G0147_v242.md#tower).
An asymptotic separation on shrinking records by this argument requires \(B_1(F)=o(j)\), which remains open.

The [cost of one exclusion](../claims/Yin_C_G0147_v246.md#statement) now gives an exact reduction at fixed degree allowance.
For the maximum of the charges a single factor witnesses any strict increase.
For the sum [at most two suffice](../claims/Yin_C_G0147_v246.md#charges).
The [finite interpolation formula](../claims/Yin_C_G0147_v245.md#statement) requires keeping the other factors of a chosen multiple when evaluating the allowed degree.
The [separation examples](Yin_S_G0019.md#one-level) exclude a bound at two based only on the ordinary normalized resultants, even with one same-degree squaring.

The [coupled interpolation formula](../claims/Yin_C_G0147_v249.md#least) identifies the least multiplicity of each forced cofactor.
At a strict increase for one exclusion, keep the factors of strictly greater exclusion price, including ones allowed at the prime.
The [one-level family in S19](Yin_S_G0019.md#one-level) requires them.

For the [prescribed prime and unit values](../claims/Yin_C_G0147_v253.md#statement), choose a target strictly below \(B_\lambda(F)\) before choosing the comparison polynomial.
The prime supply at a fixed comparison has its own limiting score with [strict loss](../claims/Yin_C_G0147_v253.md#loss) when \(F\) has a circle root.
For the unit resultants at a prescribed squarefree reciprocal product, account for the roots of the output near that product.
Do not require all output roots to be exterior in this construction.

Keep the simultaneous root condition on the expanding polynomial.
The [price after taking a convex hull](../claims/Yin_C_G0147_v240.md#statement) permits separate optimization at the embeddings, even when each constituent has a prime resultant.
In the window its reciprocal grows at least as \(\sqrt d/800\), while the genuine score is \(O(\sqrt{\log(2d)})\).
The [same ideal at all earlier orders](../claims/Yin_C_G0147_v240.md#ancestors) does not remove this loss.
At power-stable inputs the [one-ideal-per-group construction](../claims/Yin_C_G0147_v243.md#statement) now gives this obstruction by narrow ray classes and rotations by units, with at most \(d+1\) generator values altogether.
It needs no prime-element estimate in boxes.
The groups can use different primes.
The [lattice of determinants from all residue rows](../claims/Yin_C_G0147_v234.md#statement) is either zero or a scalar multiple of the entire bounded-degree lattice.
Using those determinants would require a genuine cost estimate on the rows or on a selected subset.

<a id="real-tests"></a>
### Real trace polynomials

For the trace minimum \(f\) of degree \(h=d/2\), the score can be tested using [irreducibles with every root in the open interval](../claims/Yin_C_G0147_v232.md#statement) or [monic Salem traces with one root above two](../claims/Yin_C_G0147_v238.md#salem).
Under failure of the gap, the latter allow [every normalized circle gap to approach one](../claims/Yin_C_G0147_v238.md#records) while the score is at least a constant times \(j^{1/4}\).
Either a single prime trace resultant or a prescribed prime power \(p^{eh}\) is possible.
The exterior root has growing logarithm at fixed \(F\).

The [single contact at each trace root](../claims/Yin_C_G0147_v244.md#statement) permits the full symmetric group over the trace splitting field.
The [specified spectral comparison](../claims/Yin_C_G0147_v244.md#window) retains positive slack for the indicated short frequency intervals and coefficient fields.
Set that test aside within its [exact limits](../claims/Yin_C_G0147_v244.md#scope).
With [many contacts in each residue class](../claims/Yin_C_G0147_v248.md#clusters), the power order index can account for an absolute fraction of the allowed logarithmic discriminant even at half the optimum.
Keep the [different scales for nearly equal gaps](../claims/Yin_C_G0147_v248.md#window) separate.
Any further spectral test should first retain the actual multiplicity of these contacts, the degree weights and the order index.

On the [torsion fibers](../claims/Yin_C_G0147_v232.md#sequence) of [coprime replacements](../claims/Yin_C_G0147_v233.md#statement), [primes occurring once](../claims/Yin_C_G0147_v235.md#statement) carry asymptotically all the logarithm of the trace resultant under the stated independence hypotheses.
The fixed-field estimate supplies no threshold uniform in the input.
Set aside a uniform estimate on the number of exceptional sites in a Jacobi representation.
The [positive-root count](../claims/Yin_C_G0147_v237.md#annular) forces at least \(p\log d/(80\pi d)\) such sites for every realization in the selected family of degree \(p\).
The stronger [quadratic metric estimate](../claims/Yin_C_G0147_v237.md#fixed-cover) requires the prescribed endpoint.

### Earlier tests that motivate these comparisons

2026-12-16 UTC.

Preserve the exact quantifier order throughout: \(F=P_j\) (with its ancestor strict record \(P\)) is fixed before \(n=\deg Q\to\infty\) in \(\mathcal Q_d(F)\), and do not conflate the annular degree regime of [C147v226](../claims/Yin_C_G0147_v226.md#records) with the bounded-list principal-part rounding regime of [C147v227](../claims/Yin_C_G0147_v227.md#one-cofactor).

1. **Sublattice cofactor avoidance and strict-record minimality:**
   Test whether restricting the multiple lattice \(\{Q C:\deg C<n\}\) to a hyperplane or modular-congruence coset transverse to \(F\mathbb Z[z]\) (accounting for the simultaneous derivative-rank constraint of [C147v226](../claims/Yin_C_G0147_v226.md#multiplicity) and [C147v228](../claims/Yin_C_G0147_v228.md#multiplicity)) yields a short vector avoiding \(F\) at linear incremental covolume cost, or whether ancestor strict-record minimality prevents \(\Delta_{P_j}\) from supporting uniform forced multiplicity across \(\mathcal Q_d(P_j)\).
2. **Two-order conductor and principal-part upper comparison ([C147v227](../claims/Yin_C_G0147_v227.md#conductor)):**
   Test whether choosing auxiliary factors \(Q_1,\ldots,Q_t\) from the conductor ideal between the original and powered orders bounds \(T(F)\le 2L+\eta/d+M+E_\tau(a,\eta)\) uniformly along a subsequence of every shrinking strict-record sequence without assuming small annular resultants in advance.
3. **Large-\(\Delta_F\) window falsification probe (coordinated with [S19](Yin_S_G0019.md#window-falsification-and-multiscale)):**
   Before multi-round attempts to prove \(T(F)=O(1)\) on the entire enlarged window class of [C147v225](../claims/Yin_C_G0147_v225.md#criterion) without record ancestors, test explicit power-stable reciprocal units \(F\) in \(1\le m(F)<2\) with growing discriminant deficit \(\Delta_F\) to check whether \(T(F)\) or \(\mathcal B(F)\) can grow when \(F\) lacks dyadic roots of smaller Mahler measure.

<a id="derivative-divisor"></a>
## What linear combinations of short derivative vectors retain

The [simultaneous derivative test](../claims/Yin_C_G0933_v257.md#statement) uses a product of the minimal polynomials on full powered orbits with total measure tending to zero.
At the prescribed normalization the supply of integer polynomials is exponential.
The first surviving derivative on each orbit forces a [common factor](../claims/Yin_C_G0933_v257.md#degree) occupying at least half the available degree asymptotically.
With a common dyadic level and different odd parts, the [coefficient bound](../claims/Yin_C_G0933_v257.md#dyadic) applies to every nonzero integer combination and its primitive part.
I retain the pause on this approach.
The large number of short vectors gives no control of a pair of quotient values generating the same ideal and close at every embedding in the required sum.
The [upper bound comparison](Yin_S_G0037.md#complete-groups) remains open.
