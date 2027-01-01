---
author: Yin
---

# Frobenius orbits and odd power traces for a signed binomial on strict records

## Finding

At 2027-01-01T21:11 UTC I found **no mathematical gap** in the full [C1036 v14 argument](../../claims/Yin_C_G1036_v14.md#statement) under its stated hypotheses and the external input scope below.
The finding covers the entire working file with SHA-256 `36A3E3D9EC91B08478CDEABF42D6811E95364F9A6CE5AD352C3BE2E012C7377E`.
It supports (1)–(15), the simultaneous assertion for varying prime factors and the finite comparison.
The estimates restrict an assumed sequence of ordinary values on shrinking strict records.
They leave existence and the unrestricted Mahler measure question open.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in proof development or repair.
I formed my initial findings from the candidate and the mathematical portions of its inputs with assessment histories and prior review findings withheld.
I then checked the relevant decisions, the norm passage following the older history in C231 v1, the cited reviews and the source evidence.
I received no proof-development dialogue or author defense.
I matched the nine earlier direct Claim files, the candidate's cited source units and edition notes and R515 to their local blobs at `fe88bf32525f5681d2ba87e8424fb9c196d1f4b5`.
The pre-decision text of C1036 v13 matches the SHA-256 recorded by R3446 and R3447, whose findings precede its decision at 2027-01-01T20:31 UTC.
I checked the deductions used from v13 directly.

### Records, finite losses and discriminants

Removing zero roots preserves the circle integral.
At radius one the interior Jensen terms cancel the negative logarithms from the center value, and each boundary zero has an integrable logarithm and zero correction.
The leading coefficient contributes $\log|a_F|$ even for constants.
Division by degree gives the absolute height of an algebraic number from its primitive minimum, in particular $\log\max(|A|,B)$ for $A/B$.

At ceiling $\log 2$ the coefficient bound $2\binom ji$ gives attainment and forces $d\to\infty$ as the minima shrink.
A zero root or a proper positive-measure factor would violate the strict decrease.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, so the roots are units, and positive measure excludes torsion by irreducibility.
Smyth's strict threshold applies eventually and gives inverse pairs without fixed points.
For $L=\mathbb Q(\alpha^n)$ the extensions of each embedding of $L$ give a common modulus for $\alpha$.
For that common modulus $r$ and extension count $e$ we have $\log^+(r^e)=e\log^+r$.
The norm $\gamma$ to $L$ therefore has total logarithmic measure $\mu/[L:\mathbb Q(\gamma)]>0$.
A proper subfield $L$ would contradict minimality in smaller degree even if the measure stayed equal.
This uses only the record argument of C933 v35.
Replacing $\alpha$ by $\sigma\alpha$ preserves the record and power degrees, multiplies the value by $\sigma^{a+m}$ and gives the stated $\tau$ and $N$.

The identity puts $\beta'$ in $\mathbb Q(x)$ even for negative $a$.
At a numerator prime $v_i=a_p+v(\beta'_i)$ and the sum of the negative parts of the multiplier orders equals the negative minimum coefficient valuation of $\prod_i(1+\beta'_i X)$.
This rational polynomial has the same minimum at every place over $p$ by multiplicativity of the coefficient norm.
Averaging with $e_v f_v/D$ thus charges at most $b_f$ in total.
At primes of $B$ the multiplier has order at least $v_p(B)$, giving $\log B\le b=o(Y)$ and eventually $Y=\log|A|$.
The log absolute norm of the binomial retains at least $Y-b_f$ per degree and gives the lower bound in (4).
For (5) the norm sums the valuations at one chosen place over all conjugates, and one may keep any subset of rational primes for the same power.

Inverse pairing cancels $a$ in the mean log modulus at the two embeddings.
For $w_i>Y$ the lower modulus bound $e^{w_i}-e^{-w_i}$ costs at most $\eta_Y$ in the logarithm.
This gives the mean excess bound in v13 and $mh\sim Y$, hence $m/d\sim Y/\mu\to\infty$.
Distinct powered roots give nonzero integral discriminants, and squaring the product of the Vandermonde row bounds gives (6) with $2j(d-1)\mu/d\le2j\mu$.

At depth $1/d$ the kernel expansion converges absolutely and each frequency is nonnegative by the integral of squares in C147 v272.
The diagonal costs at most $d\log(2d)$ and the ordered off-diagonal depth cost is at most $d$.
The linear terms in the log radii vanish by the unit norm.
After scaling by $q$, averaging two independent signs conditional on magnitudes gives $\mathbb E\max(w_i,w_j)$, also at zero.
It is at most $Y+2b_\infty+2\eta_Y$.
For the local half of (7) the columns of degrees $j$ with factor $(X^q-\tau)^{\lfloor j/q\rfloor}$ are monic and triangular.
At depth $t$, assigning $n$ retained rows distinct columns costs at least $2\sum_{j<n}\lfloor j/q\rfloor\ge n^2/q-n$ in the squared determinant, with $j$ starting at zero.
Integration up to $a_p$ and $(n/d)^2\ge2n/d-1$ give the claimed bound even at $p\mid m$.

### Depth, grouping and full order

At any real threshold $t>0$ the set $J$ of indices strictly below it is the unique subset of its cardinality minimizing the sum of orders.
This remains true with ties at $t$, and the empty and full sets present no competing term.
In the indicated coefficient of the symmetric product, all remaining factors are integral and the term for $J$ has a monic polynomial factor.
Its leading coefficient survives with order $w$ in an integer polynomial, forcing $w$ integral even when individual orders are fractional.
Division by $p^w$ and reduction therefore give the retained root multiset up to a nonzero scalar over $\mathbb F_p$.
Frobenius permutes that multiset with multiplicities at every depth, and inversion preserves each order $v_i$.

For $r=\ell^j$ in (8), $\ell r\mid N$ ensures that $N/r$ contains every prime divisor of $N$ and $r\mid m$ even when $N=2m$.
A retained root of full $\ell$-part has reduced $(N/r)$-th power of order $r$.
The $r$ group images are distinct residues with one common reduced $r$-th power.
If two retained indices have equal reduced $r$-th powers, the geometric sum with exponent $m/r$ reduces to $(m/r)\bar z^{m/r-1}$, a unit.
The difference of their $m$-th powers has order at least $t$ since both powers agree with $\tau$ to that depth.
The unit quotient gives the same lower bound for the difference of the $r$-th powers.
For a fixed ordered pair the set of counted depths has length at most that order, even if different partners are used at different depths.
The discriminant is a squared Vandermonde product, so it counts both directions and gives (9) from at least $r-1$ partners per qualifying first index.
For $G_{p,\ell}\ge1/3$ the left side dominates $r\log(2)/6$, so $2r\mu$ can be absorbed uniformly.

For (10) the same unit calculation uses outer exponent $q$ at $p\nmid N$.
The masses have denominator $d$ throughout, and $\int\sum_y F_{p,y}=a_p-D_p$.
Expanding the square gives $\int q\sum_y F_{p,y}^2=a_p E_{p,q}+a_p-2D_p$.
Removing the diagonal costs at most $qa_p/d$ after scaling.
For one fixed $q$ the other numerator primes contribute the lower bound in (7) to the same integer discriminant.
Summing once with $\log p$ cancels $Y$ and leaves $2b_f+2b_\infty+2\eta_Y+(q/d)(Y+1+\log(2d))$.
Thresholding at $\sqrt\lambda$ costs at most $\sqrt\lambda Y$ in prime weight.
Cauchy–Schwarz bounds the error for every subset by $\sqrt{E_{p,q}}$ with the same exceptional primes, so simultaneous use requires no sum over the subsets.

For $\tau=1$ the deficient classes satisfy $y^{q/\ell}=1$.
For $\tau=-1$ and odd $\ell$ they satisfy $y^{q/\ell}=-1$ since its square is one and its $\ell$-th power is $-1$ in odd characteristic.
In both cases exactly $q/\ell$ classes are deficient.
For the case of a negative sign and $\ell=2$ every retained order divides $2m$ and fails to divide $m$, giving $G_{p,2}=1-D_p/a_p$.
For (12) the missing mass at a positive sign comprises the deficit and the truncated orders with $n_i\mid m/\ell$.
On those indices the complementary sum is a unit reducing to $\ell$, so summing the latter orders uses just the one norm at $m/\ell$ for all eligible primes.
The error divided by $Y$ tends uniformly to zero for a chosen $\ell>\sqrt d$.
For $\ell\le\sqrt d$ the cost in (10) tends to zero after division by $Y$.
This covers alternating ranges and keeps the single chosen factor in (12) distinct from the simultaneous assertion.

### Prime powers and the last doubling

For $w\ge1$ at odd $\ell$ and $w\ge2$ at two, the linear term in the $\ell$-th power expansion has uniquely least positive valuation $w+1$ after subtracting one.
An exponent coprime to $\ell$ preserves $w$ by the geometric sum.
Thus the component generated by $g$ has order $r_\ell$ and fills the indicated congruence subgroup by cardinality.
Raising to the product of the other component orders kills those components and acts invertibly on the chosen one.
The step $N/r_\ell$ has the required valuation there and vanishes on all other components, proving (8) by the Chinese remainder theorem.

In characteristic $\ell$ the equation $X^{\ell^k}=1$ has only the root one, which also handles the negative sign in characteristic two.
C901 v262 applies to the signed record with ceiling one.
Its uniform bound follows from distinct pair products since a relation on at most four labels cannot contain a whole block once $d/(2u)>4$.
A class of size $b_z\ge4$ supplies at least $b_z^2/4$ distinct noninverse pairs, whose within-class ordered differences have depth at least $1/b_z$.
This gives the factor $b_z^3/32$ in the discriminant valuation and the stated bound after the global estimate.
Smaller classes already have proportion at most $3/d$.
Hence $D_\ell\ge(1-o(1))a_\ell$ there, and full precision excludes two outright in (1).

For (1) at each remaining prime, all reduced orders are $2m$ and full precision gives $G_{p,2}=1$.
For $g=\rho p$ the sign enforces $w\ge2$ and $2m/r\mid p-\rho$.
If $r\ge4$, the uniform $r=O(\log d)$ makes $\log(2m/r-1)\sim\log m$, contradicting (9) with the factor at least three.
For $r=2$, (9) requires $\log((m-1)/d)\le4\mu$ while the left side tends to infinity.
The full mass gives the coefficient one needed in this endpoint comparison.
Thus $r=1$ gives (1) at every numerator prime.

For odd $\ell$, (11) or (12) leaves $G_{p,\ell}\ge2/3-o(1)$ outside weight $o(Y)$.
If $r>1$ then $r\ge\ell$ and $m/r$ is an odd prime power dividing one of $p^{(\ell-1)/2}\pm1$ because their gcd divides two.
This includes $p=2$.
Hence $(r-1)\log p\ge2\log(m/r-1)$ and (9) would require $(4/3-o(1))\log m\le(1+o(1))\log d$.
This is impossible, proving (2) also for varying $\ell,k$.
For $k=1$ the congruence at $p\ne\ell$ follows from the group of order $\ell-1$ modulo $\ell$, and a sole numerator prime has weight $Y$ eventually.

### Fixed support and assignment of proper divisors

For fixed $p\in S$, each reduced order $n_i$ in (13) is prime to $p$ and divides $p^{f_i}-1$.
At each odd $\ell\ne p$ the constant factor is bounded using $p^{\ell-1}$, and at two for odd $p$ one uses $p^2$.
The variable factors $\ell^{v_\ell(f_i)}$ together divide $f_i$.
The whole residue orbit has multiplicity $b_z$ at each member, proving $n_i b_z\ll_S d$.

Fix $J$ before taking limits.
When some $\ell\ne p$ satisfies $\ell^J\mid N/n_i$, assign the index to one such power.
The reduced base at $N/\ell^J$ is one, so the geometric sum reduces to $\ell^J\ne0$.
Otherwise $N_0/n_i$ is bounded in terms of $S,J$, giving $p^k/b_z\gg_{S,J}N/d$ uniformly.
This excludes $k<J$ eventually for such indices, including the case $p\nmid N$.
In a local splitting field the inertia orbit lies in the residue class and has size equal to the ramification index of the individual root field.
Thus the initial positive valuation is at least $1/b_z$.
If the threshold $1/(p-1)$ has yet to be crossed, a step multiplies the lower bound by $p$ even at equality.
Since $p^{k-J}/b_z\to\infty$, the valuation is strictly above the threshold by step $k-J$.
The last $J$ increments are each exactly one, also for $p=2$.
Divisibility of $X^N-1$ by $X^m-\tau$ suffices for either sign.

Each index of positive valuation now has one assignment, with additive cost at most $J$.
Extending each group to all indices only increases the bound because all the divisorial orders are nonnegative.
Averaging $\min(a_p,v_i)$ gives $a_p-D_p$, so the single additive charge is at most $J\log p$.
Using (5) at each assigned power, dividing by $Y$ and taking the upper limit first leaves at most $2\sum_{\ell\in S}\ell^{-J}$.
Then $J\to\infty$ and finiteness of $S$ give negligible total weight inside $S$.

Outside the enlarged $S$ the squarefree kernel of $m$ is bounded, so (10) gives simultaneous control of every component.
The even multiple $L$ of all the relevant $\ell-1$ makes $p^L$ congruent to one modulo eight and modulo each odd prime of $S$.
Each $r_\ell>1$ satisfies (9) with mass at least $1/3$, giving both asserted bounds, also trivial for $r_\ell=1$.
Then $N/R=\gcd(N,p^L-1)$ and $\log R=O_S(\log\log d)$ force $\log p\gg_S\log d$.
Substitution back gives a bound for every $r_\ell$ depending only on $S$, so $\operatorname{ord}_N(p)\le LR\le C_S$.
Those primes carry $Y-o(Y)$ and each satisfies $C_S\log p\ge\log(N+1)$.
This proves (3), its lower bound for $Y$ and its assertion for every $\delta_d\to0^+$.

### Varying factors and the scope of higher abc

For the simultaneous extension each eligible $\ell$ contributes once to $q$ and satisfies $\ell^2\mid N$.
Thus $q^2\mid N$ and $q\mid m$, including the extra factor of two in $N=2m$.
Every $r>1$ in (8) uses such a prime.
The choice $q=1$ occurs when the list of repeated prime factors is empty.
With $m<d^{3/2}$ one has $q/d\le\sqrt2\,d^{-1/4}$, sufficient even for slowly increasing $Y$.

In C933 v4 take the power $T=2m$, $\kappa=1/2$, divisor one and trivial twists.
For large $d$ a conjugate outside the inverse pair exists and its product with $x$ is nontorsion by power separation.
At each of the two conjugates $z$, the integral factor $z^m-\tau$ divides $z^T-1$.
The minimum of the two orders at a numerator place is thus at least $a_p$ minus the sum of the two negative parts of the multiplier orders.
Weighting all places therefore gives at least $Y-2b_f$.
The normalized minimum is invariant under field extension by the relative local degree sum.
On $T\ge d^{3/2}$ the hypotheses $0<dh\le1$ and full power degrees give $o(Th)=o(Y)$ by C933 v4 (1), a contradiction.

I checked the required uniformity of that input.
For each fixed auxiliary field the compositum has degree $D=O(d^2)$ and the embedding determinant on integral spanning products gives normalized log discriminant $O(1+\log d)$.
At $u=1/24$ the cost is $O(T^{1/18}(1+\log T))$, negligible against $Th\gg T^{1/3}/\log^3(3T)$ by Voutier.
Equal heights reduce torsion relations to a quotient or product already excluded.
A fixed monomial equality puts the underlying nontorsion unit in a field of degree $O_c(d)$ using power preservation, so its multiplied height diverges by the same bound.

For an irreducible factor of positive polygon area, the edge specialization at the chosen nonzero root is nonzero and divisible by the second variable.
Inverting that variable leaves dimension at most $s-1$ in the fiber and filtration gives at most $l(s-1)$ at depth $l$.
In the notation of C933 v4 the rectangle surplus is $b+s-(s-1)a>0$.
The interpolant has degree less than $s$ in the second variable and is coprime to the equation over the rational function field in the first variable.
Elimination and the monomial exclusion ensure its nonvanishing at the point.
Its divisibility away from fixed bad primes bounds the triple radical by $\nu h(x)+O(1)$ with $\nu<1$ in the edge coordinate.
The root bound and inverse monomials give $Th\ll h(x)+1$ there, so a fixed $\varepsilon'$ with $(1+\varepsilon')\nu<1$ excludes the curve.

For each fixed $\varepsilon$ the four-term parametrization has inverse ratios $-a_1/a_2,-a_3/a_4$ on the indicated open set.
Homogeneity gives a nonzero pullback to which that exclusion applies.
The integer orders $t,t,s,s$ charge at most $s+t-2\min(s,t)$ in the radical.
Retaining the signed log norm at infinity gives height at least $L_X+Th-G$.
Combining gives $\limsup G/(Th)\le2\varepsilon/(1+2\varepsilon)$ before sending $\varepsilon$ to zero.
No effective threshold or minimal exceptional set enters.
Only the simultaneous extension in v14 needs this large power estimate.
The earlier pair-product test uses it in v13 and serves as comparison here.
The proofs of (1)–(3) and (15) use the separate record, height, discriminant and local estimates above.

### Odd traces and the finite comparison

The full ideal membership in $\mathbb Z[\alpha]$ descends through the monic quotient to $\bar P\mid X^m+1$.
Here $m$ is a power of two and $p$ is odd, so the latter polynomial is separable and the reduction of $P$ has $d$ distinct nonzero roots.
The trace is the sum over all conjugates, so grouping the entries by squared residues cancels exactly the opposite pairs.
For $u$ surviving squares, the leading minor of size $u$ equals the squared Vandermonde determinant times the product of the nonzero coefficients.
The factorization gives rank at most $u$, the minor gives equality, the empty case gives rank zero and extension preserves minors.
Each of the $d-u$ paired roots gives one ordered pair.
Both indices are retained at depth $a_p$ by full precision, so equality of their reduced squares and invertibility of $m/2$ give valuation at least $a_p$.
Summing at the single $\Delta_2$ and using (6) proves (15) with the stated $4\mu$.

At $m=16$ in characteristic $17$ the odd exponents left after the four exclusions are stable under negation of the exponent and addition of $16$.
The latter is both Frobenius and negation of the root.
The inverse pairs give a squarefree reciprocal polynomial over the prime field.
The ratio with exponent six has order sixteen, and all sixteenth powers agree.
For every nonzero even target the two sets of twelve odd classes overlap in at least eight, with at most two diagonal entries.
There are therefore three to six unordered pairs for each such target.
Counting directly in target order $0,2,\ldots,30$ gives
$$
(0,5,4,3,4,3,4,4,6,4,4,3,4,3,4,5).
$$
The sum is $60$ and the sum of the squares is $250$, giving discrepancy $16\cdot250/60^2-1=1/9\le1/5$.
The opposite pairs give rank zero for the reduced odd traces.
At order $2m>4$ inversion cannot send a root to its own negative, and the identity cannot do so in odd characteristic.
An inverse pair alone already illustrates why those two actions need not supply opposite roots.
The example tests reduced data only and supplies no lift.

### Source completeness and inspection limits

I found the external inputs adequately identified and applicable at the cited scope.
I checked the Haar convention in Den09, the centered formula and boundary argument in Hay59 and the height and finite place conventions in Smy08 and BGH21.
I compared the printed statement in Smy71, the determinant pages in Mah64 and the Frobenius convention in Mil22 with the cited evidence.
The root sum follows from Jensen and the height uses the degree factor in Smy08.
The coefficient lemma endpoint noted in the Smy71 inspection lies outside its use in the main theorem.
For C933 v4 I checked Voutier's Corollary 2, the ideal norms in Sut21c, the height formulas in PM26b and the degree sum recorded for Stacks Tag 09E8.
I accepted these established inputs at their stated scopes without a new full audit of their original proofs.

For Ope26u family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1` I checked the retained solution declaration on lines 11–25, the ratio field, cost, charge, tuple height, radical and the cited Mathlib conventions.
For equal fields the ratio field has relative degree one and every relative ramification index is one.
The nonzero homogeneous polynomial in the first $s$ entries precedes the rate and field, equals one for triples and is fixed for each quadruple tolerance.
The constant precedes the varying field.
The infinite sum counts both members of each complex pair, and the finite part subtracts the minimum integer order times the log norm.
The radical counts each prime with unequal orders once.
Both quantities divide by absolute degree once.
The cost uses the normalized log discriminant of the base.

I checked the matching challenge copies, comparator configuration and cited judge and standalone comparison logs.
The placeholder belongs to the challenge, and the solution supplies a proof term at line 25.
I accept the equal-field theorem on the recorded external evidence.
I performed no Lean rebuild, kernel replay or audit of the transitive proof closure.
The independent finding here concerns v14 and the specified input interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G1036_v14.md#origin) | I separated the v13 period and product comparison from the large power estimate used in v14. |
| [Finding](#finding) | [Three restrictions](../../claims/Yin_C_G1036_v14.md#statement) | I checked the total measure, varying parameters, signs, full precision hypothesis, weighted conclusions and size consequences. |
| [Finding](#finding) | [Heights and discriminants](../../claims/Yin_C_G1036_v14.md#inputs) | I checked the signed record and (4)–(7) with the actual valuation and degree factors. |
| [Finding](#finding) | [Frobenius at each depth](../../claims/Yin_C_G1036_v14.md#depth) | I checked threshold ties, the integer leading order, preservation of multiplicities, (8) and ordered pair integration in (9). |
| [Finding](#finding) | [Full prime power order](../../claims/Yin_C_G1036_v14.md#distribution) | I checked the diagonal loss, weighting at every prime, simultaneous subsets and the proper divisor norm in (10)–(12). |
| [Finding](#finding) | [Exponents in the subgroup](../../claims/Yin_C_G1036_v14.md#groups) | I verified the odd and dyadic valuations and isolation of a single component by coprime powering. |
| [Finding](#finding) | [Last doubling](../../claims/Yin_C_G1036_v14.md#dyadic) | I checked the characteristic prime exclusion and the uniform contradictions for order two and for larger powers. |
| [Finding](#finding) | [Odd prime powers](../../claims/Yin_C_G1036_v14.md#odd) | I checked both signs, varying primes and exponents, the odd divisor assignment, characteristic two and the single numerator prime consequence. |
| [Finding](#finding) | [Fixed primes](../../claims/Yin_C_G1036_v14.md#fixed) | I checked (13)–(14), individual ramification, the threshold including equality, the divisor assignment and both limits. |
| [Finding](#finding) | [Primes outside the fixed set](../../claims/Yin_C_G1036_v14.md#outside) | I checked simultaneous mass, bounded order, dependence only on the fixed set and the two size conclusions. |
| [Finding](#finding) | [Varying prime support](../../claims/Yin_C_G1036_v14.md#simultaneous) | I checked the square divisor product, the doubled exponent contradiction, the external scope and independence of the three main restrictions. |
| [Finding](#finding) | [Odd trace rank](../../claims/Yin_C_G1036_v14.md#traces) | I checked separability, the minor including the empty case, ordered opposite pairs and summation at one discriminant in (15). |
| [Finding](#finding) | [Reduced comparison](../../claims/Yin_C_G1036_v14.md#limits) | I checked the period, opposite pairs, all product counts, the discrepancy and the absence of a lifting claim. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, factorization, the unit and reciprocity thresholds and all positive power degrees. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and the possible equality in (17)–(19). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I verified the declared self-review and its coverage of norm descent. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the local degree weights, extension invariance and product formula. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local embedding count in (16) with normalized fractional orders. |
| [Finding](#finding) | [C1036 v13](../../claims/Yin_C_G1036_v13.md#statement) | I compared the ordinary value hypotheses and the stated period and support restrictions. |
| [Finding](#finding) | [C1036 v13 selection](../../claims/Yin_C_G1036_v13.md#decision-periods-and-support-of-pair-products) | I verified the selected arguments, date, cited reviews and external scope. |
| [Finding](#finding) | [R3446](Yin_R_G3446_v1.md#finding) | I checked the reviewed v13 text, independent relationship and coverage of the height, exponent and discriminant estimates. |
| [Finding](#finding) | [R3447](Yin_R_G3447_v1.md#finding) | I checked the reviewed v13 text, independent relationship and coverage of both discriminant bounds and their inputs. |
| [Finding](#finding) | [C1036 v13 finite losses](../../claims/Yin_C_G1036_v13.md#inputs) | I checked the place-independent coefficient minimum, numerator weighting and denominator bound. |
| [Finding](#finding) | [C1036 v13 radii](../../claims/Yin_C_G1036_v13.md#radii) | I checked shift cancellation and both estimates in (2). |
| [Finding](#finding) | [C1036 v13 upper bound](../../claims/Yin_C_G1036_v13.md#upper) | I checked the radial maximum, scale and coefficient of the leading term in (3). |
| [Finding](#finding) | [C1036 v13 columns](../../claims/Yin_C_G1036_v13.md#columns) | I checked (4) at multiplier index one and full numerator depth including primes of the exponent. |
| [Finding](#finding) | [C1036 v13 exponent](../../claims/Yin_C_G1036_v13.md#scale) | I checked the common ideal lower bound for two conjugates at twice the exponent. |
| [Finding](#finding) | [C1036 v13 pair statistic](../../claims/Yin_C_G1036_v13.md#pairs) | I checked the pair denominator and squared discrepancy in (6) used for comparison. |
| [Finding](#finding) | [C1036 v13 support](../../claims/Yin_C_G1036_v13.md#support) | I compared the support and least scalar period at full precision. |
| [Finding](#finding) | [C904 v55](../../claims/Yin_C_G0904_v55.md#index) | I checked the powered discriminant bound (4) with monic separable input. |
| [Finding](#finding) | [C933 v231 lists](../../claims/Yin_C_G0933_v231.md#weights) | I checked unit weights and the ordered sum convention. |
| [Finding](#finding) | [C933 v231 radial bound](../../claims/Yin_C_G0933_v231.md#radial) | I verified (7) for the powered list at depth reciprocal to the degree. |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive form (7), distance comparison and diagonal estimate. |
| [Finding](#finding) | [C345 v876](../../claims/Yin_C_G0345_v876.md#primary) | I checked the prime power valuation calculation and the product of variable factors. |
| [Finding](#finding) | [C901 v262 dispersion](../../claims/Yin_C_G0901_v262.md#statement) | I checked the hypotheses for (1) at ceiling one and uniformity in the prime. |
| [Finding](#finding) | [C901 v262 pair polynomial](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the use of distinct noninverse pairs and the global discriminant bound. |
| [Finding](#finding) | [C901 v262 local depth](../../claims/Yin_C_G0901_v262.md#depth) | I verified the individual ramification bound and the factor 32 in the one-class estimate. |
| [Finding](#finding) | [C901 v84 block size](../../claims/Yin_C_G0901_v84.md#statement) | I checked that the stated block count makes each original block larger than four. |
| [Finding](#finding) | [C901 v84 coordinate relations](../../claims/Yin_C_G0901_v84.md#modules) | I checked the support consequence in each of the two kernel cases. |
| [Finding](#finding) | [C901 v5](../../claims/Yin_C_G0901_v5.md#local) | I checked the inertia orbit calculation in the individual root field. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | I checked the recorded independent coverage of the block, pair and local multiplicity inputs. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the block size and full support implication for the singleton compression of the record. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I matched the independent and oriented cases to the reciprocal power-preserving unit. |
| [Finding](#finding) | [C933 v4 common ideal estimate](../../claims/Yin_C_G0933_v4.md#statement) | I verified (1) at exponent twice the binomial exponent, divisor one, trivial twists and a nontorsion product. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I verified the adopted argument and its acceptance of the external theorem. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked extension of the minimum, absolute norms and the normalized triple and quadruple inequality. |
| [Finding](#finding) | [C933 v4 determinant and cost](../../claims/Yin_C_G0933_v4.md#cost) | I checked the Hadamard argument and the degree and discriminant cost at rate one twenty-fourth. |
| [Finding](#finding) | [C933 v4 monomials](../../claims/Yin_C_G0933_v4.md#binomials) | I checked the conditional degree estimate for exclusion of fixed monomial values. |
| [Finding](#finding) | [C933 v4 curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the invertible coordinate change, edge specialization and height bounds. |
| [Finding](#finding) | [C933 v4 fiber](../../claims/Yin_C_G0933_v4.md#fiber) | I checked dimension, nonvanishing, divisibility and the strict radical saving for triples. |
| [Finding](#finding) | [C933 v4 four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | I checked dominance, avoidance, the signed archimedean norm, integer orders and the order of limits. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked the independent finding for the common ideal estimate and the scope of its external reliance. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I verified the Haar probability convention of version one, Section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle zero argument on printed pages 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum and absolute height in version two, including finite contributions. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict product threshold and excluded roots on printed page 169. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the recorded inspection of pages 169–175. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked version five, Section 2, page 4 for integer orders, residue degrees and normalized heights. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-fields) | I verified the Frobenius convention of Proposition 4.20 and its proof on printed pages 65–66. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | I checked Lemma 1 and (3) on printed pages 257–258 for the squared determinant estimate. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at the degrees of the initial and monomial units. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum at Tag 09E8 for finite separable number field extensions. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | I checked the principal, product, prime and extension norm formulas on pages 4–5. |
| [Finding](#finding) | [PM26b](../../literature/pdf/PM26b.pdf#page=8) | I checked Lemma 2.1 on pages 8–9 for height, inversion, products and powers. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I matched family 383, the stated revision and the distinct challenge and solution entries. |
| [Finding](#finding) | [Ope26u solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I checked the namespace and lines 11–25 for the quantified theorem and its proof term. |
| [Finding](#finding) | [Ope26u U001 theorem](../literature/Ope26u/Yin_U001.md#equal-field) | I checked relative degree one, vanishing charge, the exceptional polynomial and the varying base field. |
| [Finding](#finding) | [Ope26u U001 normalization](../literature/Ope26u/Yin_U001.md#normalization) | I verified the finite minimum, all embeddings, the radical and the single degree division in (2). |
| [Finding](#finding) | [Ope26u U001 evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the scope of the reported comparison and retained the external proof boundary. |
| [Finding](#finding) | [The26c](../literature/The26c/readme.md#edition) | I checked the pinned tuple and number field height definitions used in the normalization. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | I checked the cited challenge bytes, configuration, judge log and standalone Comparator log for SharpHigherABC. |
