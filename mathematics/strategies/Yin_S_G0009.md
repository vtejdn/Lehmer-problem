---
author: Yin
---
# Integral square roots at the complex and 2-adic places

## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer gap](../tasks/Yin_T_G0001_v1.md#contract) | Seek a degree-independent lower bound, or an intermediate gain, by comparing linear independence over the rational function field in characteristic zero with relations and divisibility at 2 for functions built from the same reciprocal unit. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Deferred after fixed-prime 2-adic rational-approximation ceilings (C860v8), compact-cut slit-capacity floors (C855v6), vanishing Jacobian correspondences (C858v18--v20, J204) and quantitative dihedral holonomy audits (CDT25b-U001) confirmed the d-branch-point capacity barrier; half-degree glued-lattice slope jumps are tracked separately in paused S16. Reopen only on a concrete original-degree integral linear upper bound opposing C858v29 or a varying-prime residual Smith-factor lower bound with full archimedean return. |

**Current allocation.** 2026-12-15 UTC: disposition `active` -> `paused` (this root route has no child subroutes).
Primary-source audit [CDT25b-U001](../audits/literature/CDT25b/Yin_U001.md#cdt25b-u001) confirms that quantitative simultaneous arithmetic holonomy bounds (Theorem 2.6) still assign zero negative \(\tau(b)\) credit to additional \(2\)-adic divisibility of integral power series, while the order-\(1/2\) entire dihedral resolution \(\varphi_{\alpha,\beta}\) (Lemma 3.2) requires at most two finite branch points on \(\mathbb P^1\setminus\{\alpha,\beta,\infty\}\) and cannot bypass the \(d\)-branch-point slit-capacity floor \(\log\operatorname{cap}(K)\ge m(P)^2/\log d\) ([C855v6](../claims/Yin_C_G0855_v6.md#statement)) governing \(\sqrt{P(z)}\) as \(d\to\infty\).
Because fixed-prime \(2\)-adic rational-approximation ranks remain strictly below that slit-capacity envelope ([C860v8](../claims/Yin_C_G0860_v8.md#statement)), geometric homomorphisms between consecutive powered Jacobians vanish ([C858v18](../claims/Yin_C_G0858_v18.md#statement)--[C858v20](../claims/Yin_C_G0858_v20.md#statement), [J204](../computations/programs/Yin_J_G0204/readme.md#results)), one-sided detached-slit log-volume lower bounds ([C858v29](../claims/Yin_C_G0858_v29.md#salem)) lack an opposing original-degree upper bound, and half-degree two-power lattice filtrations are tracked separately in paused [S16](Yin_S_G0016.md#threshold), S9 is paused under the [diminishing-returns rule](../../framework/rules/strategies.md#choosing-and-revising-a-route).
**Reconsideration condition:** reopen S9 only if an explicit original-degree integral linear upper bound on the detached-slit log-volume difference of [C858v29](../claims/Yin_C_G0858_v29.md#salem) (engaging rank-\(\ge d/2\) data per [C910v16](../claims/Yin_C_G0910_v16.md#statement)) or a non-homomorphism varying-prime divisibility excess in the last Smith factors of the shorter square Taylor matrix ([C858v5](../claims/Yin_C_G0858_v5.md#residual), [C858v15](../claims/Yin_C_G0858_v15.md#question)) surviving full complex-place return costs is exhibited.
The [current G0001 decision](../tasks/Yin_T_G0001_v1.md#current-decision) permits the renewed test of integral roots.
The [Frobenius congruence](../claims/Yin_C_G0911_v1.md#digits) supplies increasing precision on several powers of a single input.
When using the [volume for all cyclic characters](../claims/Yin_C_G0858_v22.md#statement), keep the number of blocks separate from the order of the chosen root.
The [two-block radial estimate](../claims/Yin_C_G0858_v23.md#statement) gives a quadratic contribution even for a single nonconstant character on the signed Salem slit if the log of the root order is small compared with the section length times the depth.
The [bounded transition](../claims/Yin_C_G0858_v23.md#transition) specifies where that argument ceases to give a large cost.
None of these determinants fixes the value of one [half-degree square minor](../claims/Yin_C_G0926_v13.md#square).
On the Salem slit the [projection estimate](../claims/Yin_C_G0858_v24.md#statement) retains a quadratic term after removal of rational directions if their lattice covolume is charged.
The [one-prime control](../claims/Yin_C_G0858_v24.md#control) has the same growth with a small upper bound for the corrected difference, so a passage to that difference still needs arithmetic information.
For arbitrary exterior arguments, the [single-character asymptotics](../claims/Yin_C_G0858_v25.md#powers) identify the measure cost of rational Taylor agreement to leading order on the same integral data.
That cost is [sublinear in the length](../claims/Yin_C_G0858_v25.md#concentration) exactly when the largest scaled exterior depth tends to zero.
The available error does not transfer a bound at a fixed positive scale.
At positive limiting lower depth the [degree of a fit below the largest depth](../claims/Yin_C_G0858_v26.md#statement) is asymptotic to the terminal absolute exterior sum when the measure budget stays below that depth by a fixed margin.
The [slit tradeoff](../claims/Yin_C_G0858_v27.md#statement) gives the full limiting cost on a Salem sequence when the budget is an exponential rate in the length.
It concerns the limsup rate and does not guarantee attainment for every smaller degree cap with that rate.
With degree at most a fixed multiple of the length, [the pair height](../claims/Yin_C_G0858_v28.md#statement) has an extra lower term in the reflected boundary logarithm.
Its summed lower estimate still loses a logarithm per coordinate.
For a detached real slit in a fixed positive depth window, the [comparison by two contractions](../claims/Yin_C_G0858_v29.md#matrix) estimates the change in log volume from the actual exterior factor.
The [strict estimate at the circle](../claims/Yin_C_G0858_v29.md#limit) bounds how much of the reflected logarithm can be lost.
At \(N\ge20V\) on shrinking Salem inputs the [remaining log volume per coordinate](../claims/Yin_C_G0858_v29.md#salem) then tends to infinity.
Test a linear upper bound on this difference using the integral coefficients at the original degree.
For a nonnegative reciprocal symbol the [first half-integral coefficient of the formal square root](../claims/Yin_C_G0345_v917.md#root) can force a [strict pressure loss](../claims/Yin_C_G0345_v917.md#parity) relative to its square.
Seek an upper comparison on strictly positive irreducible symbols retaining all sections of the same symbol.
The [matrix obstruction](../claims/Yin_C_G0345_v918.md#sections) excludes a proof using only positive definite integral Toeplitz matrices, and the [dyadic example](../claims/Yin_C_G0345_v918.md#counterexample) requires testing actual norm representability.
The [squarefree product and the coprime quotient](../claims/Yin_C_G0858_v4.md#construction) have integral roots of arbitrarily large dyadic order, with respective measure costs \(b(2^b-1)\mu\) and \(3b\mu\) for the indicated consecutive powers.
The [exact determinant lower limit](../claims/Yin_C_G0858_v4.md#hankel) at a fixed prime is determined by rational approximation ranks, including the [squarefree dyadic case](../claims/Yin_C_G0858_v4.md#dyadic-profile).
Large root order increases the [necessary quadratic logarithmic cost](../claims/Yin_C_G0858_v5.md#crossing).
Nevertheless even the [simultaneous arithmetic estimate](../claims/Yin_C_G0858_v6.md#comparison) on all powers of one radical or on the six specified orbit sums is insufficient against the indicated capacity envelope on shrinking Salem inputs.
For the shorter window, test the [remaining square directions](../claims/Yin_C_G0858_v5.md#residual) and the residual polynomial on a specified nonzero determinant.
The same row set must support both the valuation estimate and the archimedean comparison.
Even [complete simultaneous character systems](../claims/Yin_C_G0858_v7.md#cut) cannot pay the stated absolute contour cost with common rectangular divisibility on a shrinking Salem sequence.
For the original square the [integral jet calculation](../claims/Yin_C_G0858_v8.md#lifting) identifies every lifting depth.
The [good-prime limit](../claims/Yin_C_G0858_v9.md#statement) equals the canonical height of the difference of the two points over zero, in the normalization of a single theta divisor.
For an exterior germ with unit boundary modulus the [finite coefficient volume](../claims/Yin_C_G0858_v21.md#determinant) now has a linear error uniformly in the number and spacing of branch values with bounded total log radius.
This estimate uses all coefficient rows and a [bounded cost of correcting the character](../claims/Yin_C_G0858_v21.md#surjectivity).
The [trace isometry on two orders](../claims/Yin_C_G0926_v10.md#capacity) uses it at length equal to the original degree.
A lower bound for a prescribed square minor would still require an additional argument.
This proves an upper bound of \(5\mu^2\) for the height without a uniform convergence rate.
The [Green differential and exterior coordinates](../claims/Yin_C_G0858_v10.md#statement) identify the complex limit superior with the least log capacity of an admissible compact set.
The [fixed-prime identity](../claims/Yin_C_G0858_v11.md#statement) promotes this to a limit through all the nonzero indices at each input.
Subtracting the sum of fixed-prime limits gives the height, and the sum subtracted is at most \((\log(2d)+12\mu)/d\).
In the Salem case the [disk and detached segment](../claims/Yin_C_G0855_v7.md#statement) give the sharp quadratic coefficient and its fourth-order correction as the measure tends to zero.
In fact, for [powers on different curves](../claims/Yin_C_G0858_v12.md#statement) of a Salem input of sufficiently large degree one has \(h_{2e}<4h_e\) at every exponent \(e\).
In terms of \(t=e\mu\) the shortfall is comparable to \(\min(t^4,t)\).
The [actual family](../claims/Yin_C_G0858_v12.md#example) gives a strict discrepancy from the sum of the fixed-prime limits even without a shrinking sequence.
Thus full-rate lower bounds require more than summing individual prime asymptotics.
The [matching criterion along powers](../claims/Yin_C_G0858_v13.md#statement) gives \(h_e/e\to4\rho\) for the stated fixed inputs, where \(\rho\) is the largest logarithmic modulus.
The [finite-place calculation](../claims/Yin_C_G0858_v14.md#statement) gives every quadratic rate as the minimum of an explicit energy on disks, with a different stopping rule at two.
The [primitive vector of maximal minors](../claims/Yin_C_G0858_v15.md#statement) has height \(hm^2+O_P(m+1)\) even at zero square indices, and the last \(d-1\) Smith factors of the square carry the entire good-prime contribution when the determinant is nonzero.
The [common good part of consecutive determinants](../claims/Yin_C_G0858_v15.md#question) requires a simultaneous argument at varying primes.
The [uniform bounds for powers](../claims/Yin_C_G0858_v16.md#statement) distinguish a large-exponent range near the linear slope from an interval of bounded powered measure.
In the latter range the vanishing mean on a shrinking sequence is equivalent to [partial pairing of the two original orbits](../claims/Yin_C_G0858_v16.md#window) at distance \(o(\mu)\), charging distance to the disk for unpaired points.
At bounded positive measure the [two integer families](../claims/Yin_C_G0858_v17.md#statement) show that the doubling ratio can approach four or zero already at the first power.
Each height is on a different Jacobian, so any proposed relation between the two curves must identify its maps and the image of the marked point.
On the [common cover for doubling](../claims/Yin_C_G0858_v18.md#statement) the cross maps of Jacobians vanish.
An integral divisor over zero with last coefficient one has minimum height \(h_e/2+h_{2e}/4\), so minimizing there already pays for both heights.
Even for other geometric correspondences the [two projection degrees](../claims/Yin_C_G0858_v19.md#statement) must both tend to infinity for a nonzero map at bounded positive measure and growing degree, assuming preservation of degree under powers.
For [Lehmer's degree-ten input](../claims/Yin_C_G0858_v20.md#statement) an [exact calculation](../computations/programs/Yin_J_G0204/readme.md#results) excludes all geometric homomorphisms except zero in either direction on an infinite progression, despite both marked heights being positive.
Pursue comparisons that do not require a homomorphism, or use the primitive divisors at varying primes directly on one curve.
The [Task's strategy discretion](../tasks/Yin_T_G0001_v1.md#strategy-discretion) and [adaptive allocation](Yin_S_G0001.md#adaptive-allocation) remove its former small-effort cap and fixed ordering behind counterexample construction.
The retained arithmetic and analytic obstructions make a discriminating comparison on specified actual inputs a useful starting choice, while the agent may change the approach, scale or priority as the research judgment develops.
An early test need not already prove a quadratic gain or the unrestricted return; evidence beyond the explicit Boolean factors and already covered controls would strengthen the case for greater investment.

Use the [power-stable reduction and rotation construction](../ledger/Yin_L_G0445_v1.md#rotated-radicals) to produce many independent integral Taylor series from any input needed for the near-zero infimum.
The source of information is the change in relations between these functions over characteristic zero and over the residue field at 2.
[S8](Yin_S_G0008.md#route) supplies the degree descent, while this route tests divisibility of approximants to the functions themselves.
The [complex disk obstruction](../drafts/Yin_D_G0011.md#neutral-disk) explains why the archimedean dimension theorem alone has low priority and records the unreviewed transfer to actual Salem conjugates.

The retained comparison is one available starting point if this route is selected, not a fixed limit on its methods or allocation.
The previously selected \(\overline{P_2}=\Phi_\ell\) family and the quartic Salem example are [calibration controls already covered by a uniform gap](../ledger/Yin_L_G0445_v1.md#covered-control-family).
The distinction from S4/S8 lies in the function-field relations and rational approximation criterion, not in another gap for that class or the use of a prime-adic determinant alone.

<a id="binary-test"></a>
## Next investigation

Start with actual monic irreducible reciprocal power-stable inputs and the [residue classes of their rotated functions](../ledger/Yin_L_G0445_v1.md#first-binary-layer).
Check the [short scalar-period bound](../claims/Yin_C_G0244_v1.md#balanced-scalar-congruence-gap) and the [bounded-binomial-cover bound](../claims/Yin_C_G0135_v2.md#statement) on each proposed unbounded-degree family before treating it as new coverage.
Not satisfying these sufficient hypotheses does not itself establish small Mahler measure or positive prospects.

[C857 v2](../claims/Yin_C_G0857_v2.md#decision-whole-independent-review-2026-11-04) now classifies the simultaneous all-place condition for every odd prime, including repeated residue poles.
For the original r=(P_4-P_2)/(4P_2) modulo two, its reduced representative c and finite symmetry integer g determine all four possible mask spaces; a proper nonempty mask requires c=0 or q dividing g.
The theorem constructs one rational center of degree at most d/2 from the normalized original reduction; its mask products give coherent all-precision integral approximants with each rotation paid once.
It does not show that small positive total measure forces the required symmetry or a useful precision-to-rank ratio.
The earlier arbitrary-field one-place theorem and its m(P)>log2 high-precision controls remain at their exact v1 scopes.

[C860 v4](../claims/Yin_C_G0860_v4.md#decision-whole-independent-review-2026-11-04) gives the exact asymptotic rank of every specified fixed-center binomial trace: its slope is the union of residual pole orders, including infinity.
The uncentered slope is exactly b=d times the size of the union of orbit masks; coherent rational centers of degree below d retain at least that slope.
The resultant precision budget then makes their elementary-disk certificate tend to zero uniformly over every proper or full mask and every odd prime when the denominator coefficient norm has logarithm o(d).
This includes the zero-or-one denominator lifts supplied by C857, without assuming q*m tends to zero.
The fixed-binomial trace therefore cannot be improved by further cancellation of its leading pole coefficients alone.
[C860 v5](../claims/Yin_C_G0860_v5.md#decision-whole-independent-review-2026-11-04) doubles the single-radical disk coefficient using explicit Pade approximants and determines the exact minimum rank among all integral Q2-rational approximants when the normalized residual has good reduction.
That minimum covers precision-dependent centers on the stated single-radical class; the two good-reduction clauses and the distinction from sums of radicals remain essential.
[C860 v6](../claims/Yin_C_G0860_v6.md#decision-whole-independent-review-2026-11-04) adds a projective pole-excess lower bound under bad reduction, retaining infinity factors and every integral rational approximant, and gives the exact first-step rank.
Its actual nonrational quadratic control improves on a bad presentation's apparent rank slope and has an exact rank-one precision limit, but lies above log2; higher-layer sharpness and favorable near-one supply remain open.

[C855 v2](../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) supplies the all-original-root slit contour and proves d times the positive radial square mass is at least 1/20 for the reciprocal power-stable input.
Its ordinary norm descent and finite-place argument give the universal raw p=2 floor; the original p=1 gap needs additional arithmetic because the radial-concentration ratio is exactly d on Salem inputs.
[C855 v3](../claims/Yin_C_G0855_v3.md#decision-whole-independent-review-2026-11-04) proves that the specified radial-hull capacities retain a quadratic cost on actual high-degree Salem inputs, uniformly over disk radii and all nonempty finite rotation collections.
The coefficient-four asymptotic holds for a single hull on a hypothetical near-one sequence, and no determinant lower bound is inferred from this geometric boundary.
[C855 v6](../claims/Yin_C_G0855_v6.md#decision-whole-independent-review-2026-11-05), through the adopted finite-graph arguments in v4 and v5, extends the positive envelope cost to every compact cut on whose unbounded complement the original exterior trace is single valued and holomorphic.
Its bound log cap(K)>=m(P)^2/log d is uniform over all the stated prime rotation collections, and dominates log d/d on a hypothetical actual Salem near-one sequence.
Thus arbitrary changes of compact cuts for this same trace cannot supply an envelope on the latter scale; neither actual determinant valuations nor a different function or covering-surface construction is classified.
The [higher-degree common-component recentering](../drafts/Yin_D_G0011.md#common-as-recentering) gives a paid depth/rank calculation and finite parity test for the first joint Pade error at author-working scope; it supplies no uniform total gap or optimal joint rank.
The [actual frequency and orbit test](../drafts/Yin_D_G0011.md#joint-pade-orbit-frequency) identifies pair orbits with an extra initial digit and distinguishes per-factor parity from simultaneous injectivity; that finite test by itself does not bound higher-digit growth.
[C860 v7](../claims/Yin_C_G0860_v7.md#decision-whole-independent-review-2026-11-04) now settles that growth for fixed componentwise Pade traces under supplied equivariant centers: extra precision is only O(log t), while moving poles give the exact leading sum-of-component-degrees rank.
It determines this family's leading elementary-divisor certificate, without bounding actual determinant valuations above or minimizing over genuinely different joint approximants.
[C860 v8](../claims/Yin_C_G0860_v8.md#decision-whole-independent-review-2026-11-04) goes beyond a chosen family for products with coprime residual denominators: it proves the exact minimum over every integral Q2-rational approximant and realizes that minimum over Q at each precision.
For the original single radical with squarefree reduction, the constant-one Hensel factors supply the hypotheses exactly when P4 is congruent to P2 modulo eight; otherwise no rational approximation exists modulo four.
The finite-profile branch has an exact weighted depth budget whose leading coefficient is at most [log(d/2)+(12-6/d)m(P)]/(d log2), so different rational competitors for that germ do not supply a uniform positive arithmetic coefficient.
Together with C855 v6, this excludes closing the squarefree original single-radical comparison solely by different rational approximants or different compact cuts: the exact arithmetic certificate has a smaller asymptotic scale than every such capacity envelope on the hypothetical Salem boundary.
Repeated reduction, sums of several mask radicals and arithmetic beyond this rational-approximation certificate remain unresolved and still require a positive original-input return.
[C858 v2](../claims/Yin_C_G0858_v2.md#decision-whole-independent-review-2026-11-05) now controls actual determinants in a different branch: a nonzero original Artin--Schreier class gives v2(Delta_h)=h for infinitely many h, even with repeated reduction, while each good odd prime has infinitely many unit determinants.
[C858 v3](../claims/Yin_C_G0858_v3.md#decision-whole-independent-review-2026-11-05) now supplies a common progression for every finite collection of nonrational odd residue series, together with any nonzero dyadic AS class including repeated poles.
Its exact shifted-kernel and lattice argument makes every positive multiple of a paid input-dependent period nonzero; the selected odd-prime valuations are zero and the dyadic valuation is exactly h there.
This excludes an all-late positive quadratic lower bound from only those fixed places, while leaving different chosen index sets, rational-residue places and primes growing with h unclassified.
The [characteristic-zero working test](../drafts/Yin_D_G0019.md#characteristic-zero-power-interface) now gives the exact Hankel divisor positions and shows that the natural degree-four power correspondence annihilates their varying index; its product approximation also loses half the supplied even precision.
These are complete author derivations without independent review, not a determinant-value lower bound or a classification of other correspondences.
Further investment in this lead requires a different surviving arithmetic quantity or an actual normalized determinant identity with a uniform original-measure return; fixed-curve positivity and the product formula alone do not supply it.
The [working factorwise construction](../drafts/Yin_D_G0011.md#factorwise-pade-sharing) instead approximates basic radicals before forming mask products, sharing each basic denominator once.
It gives a paid rank upper bound and an equivariant antipodal refinement at author-working scope; the displayed certificates have only finite-factor gains over the older union-binomial method in the stated controlled class, with actual product-sum rank and favorable near-one supply still open.
The remaining [working comparison](../drafts/Yin_D_G0011.md#remaining-comparison) therefore concerns bad-reduction residuals, higher binary trace layers, arithmetic beyond rational approximation or a different original-input analytic return.
The unreviewed [disk-chart argument](../drafts/Yin_D_G0011.md#neutral-disk) remains a separate possible obstruction, not adopted support for this conclusion.

<a id="joint-evaluation-question"></a>
## Unselected joint evaluation question

The [CDT24 comparison](../audits/literature/CDT24/Yin_U001.md#zero-denominator-threshold) confirms that its denominator and convexity refinements leave the strict expansion threshold unchanged for L445's already integral germs.
Their statements do not assign negative denominator cost to additional dyadic divisibility; exploiting it would require a further arithmetic evaluation estimate.
This comparison does not adopt D11's working disk argument as a universal obstruction.

The bounded agent-S round retains one precise version of the existing joint-mask question, without selecting a proof or computation project.
For the actual independent integral orbit sums \(f_1,\ldots,f_R\) of L445, consider the common polynomial module
\[
 E_N=\sum_{i=1}^R\sum_{j=0}^{N-1}\mathbb Z\,x^j f_i.
\]
Ask whether the complete dyadic Smith profile of one explicitly specified Taylor evaluation map on \(E_N\) yields a leading-order gain beyond the already paid componentwise approximations.
This retains simultaneous cancellations among different masks across precision layers, which the single-radical and coprime-product minimum-rank statements do not themselves evaluate for this entire module.
Any continuation must specify the actual nonzero evaluation minors and their row indices, preserve basis-change and complex-place costs, and return the surviving gain to the original total Mahler measure.
A favorable finite control alone would not supply near-one coverage; componentwise addition, a constant-factor improvement or a finite-depth cancellation alone would not justify raising this lead's priority.
No such additional gain or uniform return has been established in this round.

The subsequent [joint evaluation comparison](../ledger/Yin_L_G0455_v1.md#joint-evaluation-test) specifies the six original orbit sums at q=3 and actual nonzero minors on the already covered quartic control.
An apparent extra dyadic bit in the smallest twelve-column square minor disappears after additional actual rows are included; the finite Smith data do not establish an asymptotic profile.
Boolean differences preserve a paid weighted window over the cyclotomic integers, but their invariant differences need not belong to the original unweighted rational orbit module.
Their explicitly extracted column factors have [vanishing quadratic normalization](../ledger/Yin_L_G0455_v1.md#complete-return-test), including simultaneous growth with N>=qd; this is not an upper bound for the deeper Smith profile.
The remaining question requires additional divisibility on specified nonzero minors after integral descent, with the same minors' complete complex-place and original-input return costs.

The [minimal weighted extension](../ledger/Yin_L_G0455_v2.md#q3-minimal-invariant-module) now adjoins the missing double difference as the actual polynomial direction BR, without dividing by B or removing its degree cost.
Its [exact two-window calculation](../ledger/Yin_L_G0455_v2.md#finite-normalized-evaluation), reproduced by [J137](../computations/programs/Yin_J_G0137/readme.md), has an odd full-column minor after the explicit factors are extracted in both quartic windows.
Consequently all dyadic Smith exponents in those maps are explained by those factors; the test supplies no additional mod-4 or mod-8 gain and no asymptotic bound on other inputs.
The [changing sparse-map candidate](../ledger/Yin_L_G0450_v5.md#moving-map-sublinear-factor-criterion) supplies a height asymptotic and a relative-norm restriction, but currently supplies no new relation in the normalized original Taylor evaluation.
Its subsequent [two-adic splitting construction](../ledger/Yin_L_G0450_v6.md#moving-map-local-factor-proliferation) supplies many local factors, not a joint Taylor relation; the extension degree O(log n) is distinct from its scalar period of order n^h, and a full-ring half-value would additionally require every binary prime and its ramification depth.
The [moving-layer content formula](../ledger/Yin_L_G0458_v2.md#moving-pair-exact-content-control) concerns the polynomial output's coefficient gcd; its growth does not establish additional divisibility in the normalized joint Taylor minors, and the explicit global-factor example already pays an increasing complete cost.
The [square-layer and three-block tests](../ledger/Yin_L_G0458_v3.md#exceptional-layer-next-construction) supply already priced scalar half-values on excluded classes or unit relations, respectively; neither supplies an unexplained normalized joint Taylor rank loss or a reason to enlarge this allocation.
The [prime-square period](../ledger/Yin_L_G0458_v4.md#prime-square-original-factor-cost) is proportional to its construction parameter, while the [inverse-factor modulo-two and modulo-four conditions](../ledger/Yin_L_G0450_v7.md#inverse-factor-quartic-unit) constrain candidate coefficients before actual divisibility is known; neither is additional Smith divisibility on a supplied original Taylor map.
For the retained joint-evaluation test, specify an actual admissible original input, a weighted window and the proposed source of extra residual divisibility after the explicit factors are extracted.
Its finite certificate must retain full rational column rank and show smaller binary rank for the normalized matrix, including enough actual evaluation rows to exclude the earlier short-window artifact.
Growing arithmetic gain with the complete complex-place price for the same original minors would support a higher priority for this mechanism.
A concrete candidate with additional residual divisibility is one reason to expand the test, while other approaches and allocations remain open to autonomous reassessment.

A reason to increase investment would be a quantitative divisibility gain surviving these costs on an unbounded-degree class not already covered by the cited gap criteria, with a precise statement of what remains needed for the unrestricted inputs.
A full residue rank, only the full-product relation, costs absorbing the gain, or an improvement confined to the covered controls calls for setting aside that family as a route to new coverage.
The remaining obligation is a uniformly favorable original-input supply or a different joint mechanism that survives the complete arithmetic and complex costs.
