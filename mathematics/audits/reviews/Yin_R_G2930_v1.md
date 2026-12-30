---
author: Yin
---

# Independent review of the radial coefficient with arbitrary squarefree cyclotomic factors

## Finding

I found no mathematical gap in (1), (2) or the corresponding mean logarithmic residue estimates of [C933 v250](../../claims/Yin_C_G0933_v250.md#statement).
I reviewed the entire working file at 2026-12-30T17:29 UTC for Sheng Yin, the human author of this record.
The SHA-256 of all candidate bytes was `06A1D4A41E5F434D1BE03F9F62DDBE19028E494B37032D8E50F1B552E91285CC`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment gave the fixed input, the research setting, earlier adoption information and the points to test.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then compared the relevant decisions, earlier findings and source evidence with the uses below.
I had no proposer dialogue or author defense.
The continuation, common contract and question about residues in the opening paragraph provide context only.

### The two pairings

Every finite invariant set of units has product of modulus one.
At measure zero all moduli are therefore one, and the bounded integral coefficients of the polynomials on the lists of all powers force torsion.
Thus $d>0$ gives $\mu>0$, even when some nontorsion points have modulus one.
In the candidate's measure each sign contributes $1/2$ to the integral of $g$.
Integrating the intersections of the two tail intervals counts all ordered pairs, including the diagonal.
For $h=bN_V(\sigma,cv)$ and $k=|V|$, this gives
$$
  H\le \frac b2(\#\{|z|>1\}+\#\{|z|<1\})\le\frac{bd_V}{2},
  \qquad W=\frac{b^2 n k m(V)}{c\mu}r(V)
$$
where the counts are in $V$ and the formula for $W$ is for $d_V>0$.
Otherwise $h=0$.
Taking $h=g$ gives $1/n\le r\le\rho/2$, and Cauchy–Schwarz gives $H^2\le rW$ in every case.

For a disjoint part take $b=1/(\theta_i n)$ and $c=1$.
Then $2H_i\le\rho\le1$ and $W_i=Y_iZ_i r(U_i)$.
For a layer take $b=p/n$ and $c=p$.
Then $2H_j\le\rho x_j\le x_j$ and $W_j=y_jz_jr(F_j)$ whenever $d_j>0$.
The change of variable in this second integral removes one factor of $p$.
The respective averages of $h$ give $g$ by disjointness with weights $\theta_i$ and by counting each image $r_y$ times with weights $1/p$.
Both averages of $H$ therefore give the same full statistic $r$.

### The line and the prime scale

The score for fixed weights in C147 v277 is affine and nondecreasing in $r$, so the limiting supremum is convex and nondecreasing.
At zero $\theta-\sin\theta\cos\theta\sim 2\theta^3/3$ gives $K(0)=12^{-1/3}$.
At $1/2$ logarithmic differentiation gives $K'/K=2-16/(3\pi)<1/3$.
A tangent has slope at most $K'(1/2)$ and intercept at least $K(1/2)-K'(1/2)/2$ by convexity.
This gives the required ratio below $2/5$, with a constant support at zero.
At any subsequential limit of $r$, multiplying its support by a fixed factor slightly below one gives strict separation everywhere and arbitrarily small loss at that limit.

For each fixed shift $B$ admitting a failure, minimizing $d$ over all degrees gives (4) with that same $B$.
The Vandermonde bound gives $E\ge-2\mu$, so $B\to\infty$ forces $M_0\to\infty$, $s\to0$, $B=O(M_0)$ and $E=O(M_0)$.
Here $u=s\rho^3$, $t=\rho s^{1/3}$, $L_0\le L$ and $M_0=\rho L_0/t$.
On each fixed prime interval $p\asymp L/t^2$ we have $p\mu=O(\rho tL)=o(1)$.
A returning singleton set of size $k$ with $d'\ge\delta d$ has $d'<d$ by injectivity and the measure bound $\mu/p$.
Its fraction $\rho'=d'/k$ is at least $\delta\rho$, so its parameter $s'$ is at most $s(\rho/\rho')^4/p\le s$ eventually.
Consequently
$$
 k\mathcal M(s')\ge nM_0p^{1/3}(d'/d)^{4/3}(n/k)^{1/3}.
$$
This contradicts the uniform $O(nM_0)$ upper bound for $A_B$ from v239 (5), since $k\le n$.

If no fixed interval and subsequence give a positive lower bound on $1-s_p$, its supremum tends to zero on each such interval.
The count there is asymptotic to $3(b_0-a_0)t^{-2}/2$, so both estimates in v239 (11) follow directly.
This use starts at those estimates and requires no bound on the total collision entropy.
The merged first layers retain the orbit gain because an outgoing singleton orbit has image of the same degree and measure multiplied by $p$.
The ratio of the two measures determines $p$.
Reducing the symmetric functions modulo $p$ gives congruent orbit polynomials, so the resultant is divisible by $p$ raised to the orbit degree.
All other increments are nonnegative after summation over orbit pairs.
The radial comparison retains the full list with multiplicities.

Theorem 2 of C147 v277 applies to real $u$ uniformly in $r$.
Its support cutoff and coordinate equation bound $c_p$ by $O(t)$ even for $p/Z$ near zero.
Below $\alpha Z$ the losses weighted by $c_p^2$ and $c_p\log p/(L/t)$ have upper limits $O(\alpha)$ by the prime count.
Use (11) on the rest of the support first, then let $\alpha$ decrease to zero and apply v239 (8).
At depth $u/(nL)$ the smoothing and layer errors are $O(L)$ and the base terms are $O(\rho L)$.
They are negligible on the scale $\rho L/t$ since $t/\rho=s^{1/3}$.
The resulting lower bound contradicts failure by strict separation and $\rho L/t\ge M_0$, even if $L/L_0$ is unbounded.
This justifies selecting primes along a subsequence with $s_p\le1-\delta$.

### Splitting the original product

On a further subsequence with $s_p\ge\delta'>0$, the reciprocal sum on the proposed range is asymptotic to $(\log p)/8$.
In v247 (1) the quantity $X$ is $O(M_0)$ and $1+p\mu=O(1)$, so the absolute resultant at the chosen cut has logarithm $o(nM_0)$.
For a fiber of size $2\le l\le p^{1/4}$ take the Bézout root $\beta_y\in\mathbb Q(y)$.
The product $\prod_{z\in C_y,\ z\ne\beta_y}(1-z/\beta_y)$ lies in that field and has valuation $k/(p-1)$ with $1\le k\le l$.
Thus $e_y\ge(p-1)/l$.
At the same place every other inertia image gives $l(p-l)$ extra factors, each of valuation at least $1/\max(e_y,p-1)$ by v238 (9) and (10).
The resulting cost per original point is at least a constant times $p^{3/4}\log p$.
The ordered occurrences are distinct and the remaining factors are integral, including those from torsion.
The full product is a nonzero integer with log modulus at most $A(T)+2np\mu$.
Dividing by $d$ and the cost gives a lost fraction $O(t^{1/2}L^{-3/4})$.
This approximates the count of singletons and requires no estimate for their share of the measure.

Both actual $\theta_i$ now stay in a compact subinterval of $(0,1)$.
The fractions of the parts are $\rho/Z_i$ and their parameters are exactly $s\theta_iY_iZ_i^4$.
In the positive part of the logarithm removing $\log\theta_i\le0$ gives a lower bound.
The multiplier $\theta_i^{2/3}/\theta_i$ exceeds one by a fixed margin on this subsequence.
The weighted means of $Y_i,Z_i$ equal one at each step.
The finite average in v249 (2) applies separately at each step, even for changing weights and coordinates approaching zero.
The union adds the nonnegative degree entropy times $n$ and subtracts twice the log resultant.
The margin survives that error, proving $s_p=o(1)$ on the chosen sequence.

### The layer charges

We have $d_1\le d(1+s_p)/2<d$ eventually and $\mu_j\le p\mu<1$.
Multiplicity gives the three means one and the fraction $\rho x_j/z_j$ on each positive layer.
Substitution gives $z_j\mathcal M(s y_j(z_j/x_j)^4)/M_0=F_{L_0}(x_j,y_j,z_j)$.
The extension at $x_j=y_j=0$ allows every $z_j\ge0$, with nonnegative $A_B$ on these layers.
The added $Bn$ splits exactly and entropy concavity gives $nG_{\rm all}\ge dG_*$.
These facts justify all nonnegative terms on the left of (5).

For $q=\lambda r\le1/5$ the limiting Hessian in the last two coordinates in v249 has least eigenvalue at least $1/9$ at the common mean.
Continuity on the fixed positive box for sufficiently large $L_0$ gives the uniform local remainder.
Away from it the compact limit uses bounded $\lambda W$ on any subsequence with finite limiting excess, since the coefficient $F_{L_0}/(yz)$ stays positive and bounded below there.
In the large mean case of that limit the change from $2H\le 1$ to $2H\le x$ costs at most $|x-1|$ in the lower bound.
The global estimate also covers the truncated region, so no relation between $\log p$ and $L_0$ is needed.

Taking $Q_j$ to be the excess in v249 (1) gives
$$
 \overline Q=\bar P-1-q-c_0(V(y)+V(z))+CV
$$
since the linear deviations average to zero and the pairing adds $2q$ to $1-q$.
Failure implies $\bar P<1+q$, hence (5), $0<V\le2$ and $\overline Q=O(V)$.
Taking $c_0\le1/12$, the negative linear terms in $y,z$ bound their positive variation terms up to a constant.
Using $2H_j\le x_j$ and $x_j\le 2+\Psi(|x_j-1|)$ gives the stated upper bound on $P_j$.

The two drop estimates in v244 use monotonicity and mean one separately for each sequence.
Under reflection the drop index becomes $p-i$ and the point index becomes $p+1-j$.
The enlarged ranges on each side have distances from that end comparable to $m$, hence bounded multiplicity.
The sums of $D_j$, $Q_j/p$ and the normalized variations cost $O(V)$.
Each pair of fixed sizes has nonnegative total extra logarithm by Galois invariance and occurs in boundedly many intervals.
Thus $\sum E_I=O(V)$.
Summing the bound on $P_j$ over at most $3m$ terms and using $Bm n_{l+1}=Bn h_I z_{l+1}$ proves (7), with the shift allowed to grow.

For each image counted by $v_I$ the valuation bound before restricting sizes in v238 gives a cost at least
$$
 \frac{r_y(p-r_y)(e_y-1)}{\max(e_y,p-1)}\log p\gg m\sqrt p\log p .
$$
Indeed $m\le\min(r_y,p-r_y)$ and the larger size is at least $p/2$.
The Bézout root works throughout $r_y<p$, and the inertia orbit has size $e_y$ by the index of the stabilizer in the local tower.
Every remaining nonsingleton has $r_y\ge\sqrt p$ by the twist valuation.
For $l$ in this range the chords at $\sqrt p,p/2,p$ give
$$
 l\left(\log l-\frac{l-1}{p-1}\log p\right)\gg\min(l,p-l)\log p .
$$
This charge is available in $dG_*$ by concavity, with the additional singleton term $ds_p\log(p/x_1)$ from the relative entropies of the uniform fiber distributions against $(d_j/d)_j$.
For $x_1\le2$ that term pays for the singletons, and otherwise $V\ge x_1/(4p)\ge s_p/4$.
Each nontorsion image of size in $I$ contributes $m/d$ to its weighted drop, so
$$
 \sum_I h_I v_I\ll\frac{\mathcal B}{d\sqrt p\log p},
 \qquad
 \sum_I h_I u_I/\sqrt p\ll\frac{G_*}{\sqrt p\log p}+\frac{V}{\sqrt p}.
$$
Since $M_0/(\rho\sqrt p\log p)=O(L^{-1/2})$, (5) gives both estimates in (8) relative to $V$, however small $V$ becomes.

### Centers and the final limit

Outside the first left interval, the condition $e_y\le(p-1)/(2\sqrt p)$ gives the full cutoff weight of v243.
On either orientation the cutoff is at least $m/4$ on $I$, so each eligible nontorsion image contributes at least $m/2048$.
The equivariant construction gives invariant sets even though eligibility is tested at one place.
The powers are distinct in $F_{l+1}\setminus F_b$, which gives $d_i'\le d_{l+1}<d$ and $m(V_i)\le\mu\omega_I/p$.
There are $n\chi_I/p$ images there, each with weight at most $3m$.
This proves the two integrated count bounds.
The error in v243 (3) is $O(mn_{l+1})$ and the added shift costs $O(Bm n_{l+1})$, both covered by (7).

On the first left interval the singleton preimages $S$ map bijectively to $J=F_1\setminus F_2$.
Their nontorsion count is $ds_p$, their size is at most $n_1-n_3$ and their measure is $(\mu_1-\mu_2)/p$.
The ordered singleton contribution bounds $A(S)-A(J)$ by $\mathcal B_{0,3}$.
At depth $1/n_1$ the squared seminorm of the difference of the two indicators is bounded by twice the sum of their squared seminorms.
The nonnegative pair remainder on $J$ is bounded by that on $F_1$, and $A_4(F_1)\ge2n_1$ absorbs the size error.
The additional shift $(B-4)|S|$ is at most $(B-4)n_1$, giving (9) also here.

For $u_I>0$ the two count bounds and positivity of measure imply $\chi_I,\epsilon_I>0$.
Discarding fractions below $c_1\rho u_I/\chi_I$ loses at most $O(c_1dh_Iu_I)$ with a fixed constant.
When $c_1u_I/\chi_I\ge\epsilon_I^{1/4}$, each retained fraction $\rho_i'$ gives parameter at most $s\epsilon_I(\rho/\rho_i')^4\le s$.
Its logarithm of the reciprocal is at least $L_0$.
Using $N_i(\rho_i'/\rho)^{4/3}=(d_i'/\rho)(\rho_i'/\rho)^{1/3}$ in (4) gives the second alternative of (10).
The complementary strict inequality gives the first.
Both imply $h_Iu_I\ll(h_I+E_I)\epsilon_I^{1/4}$ by (7).

On active intervals outside the first left interval $l+1\gg\sqrt p$ gives $\epsilon_I\le1/(l+1)$.
Adding $s_p=o(1)$ separately yields $\sum h_Iu_I=o(1)$, hence $V=o(1)$ by (6) and (8).
Only now does $y_1/p\le V(y)+2/p$ give uniform smallness of $\epsilon_I$ including the first drop.
The intervals with $E_I>h_I$ cost $o(V)$.
For fixed $A_0$ the large changes of $y$ or $z$ cost $O(V/A_0)$ by convexity at zero.
On the rest the first alternative of (10) would force $1\ll A_0\epsilon_I^{1/4}$.
Cubing the second gives $u_I^4\ll A_0^2u_I^2/p$, so (8) pays $o(V)$ for fixed $A_0$.
The coefficient of $V/A_0$ is independent of $A_0$.
Choosing $A_0$ sufficiently large and dividing by $V>0$ gives the contradiction.

### Uniformity and limits

For (1) the shift for a fixed strict line disappears after division by $\mathcal M(s)$.
Compactness of the possible $r$ and continuity of $K$ exclude every sequence with fixed positive shortfall in these units.
For (2), on $\rho\ge\mu^{1/8}$ the error in (1) is uniform for $s\le\sqrt\mu$, and the correction in the coefficient is $O(1/\log(1/\mu))$ by boundedness of $\rho^{4/3}|\log\rho|$.
Below that threshold the entire proposed coefficient is $O(\mu^{1/6})$ and $E/M(\mu)\ge-2\mu/M(\mu)$.
The second error is additive in units of $M(\mu)$ and may exceed the displayed coefficient when $\rho$ tends to zero.

For every allowed numerator the product of its values at the roots is a nonzero algebraic integer in the coefficient field, since the roots are units and the list is invariant.
The product of absolute derivatives equals the absolute discriminant.
Arithmetic and geometric means followed by the coefficient field norm give the mean logarithmic lower bound $E(T)$ with no loss depending on the numerator.
Only residues at the roots of $T$ enter, and signed cancellation is outside this conclusion.
The coefficient pertains to the specified prime score.
This intermediate review makes no Claim adoption or Task decision.

### Input evidence

I compared C147 v277 and C933 v236, v237, v238, v239, v240, v243, v244, v246, v247, v248 and v249 with the reviewed inputs.
Their mathematical texts through one final newline before assessment history match the candidate hashes recorded respectively in [R2101](Yin_R_G2101_v1.md#finding), [R2908](Yin_R_G2908_v1.md#finding), [R2910](Yin_R_G2910_v1.md#finding), [R2911](Yin_R_G2911_v1.md#finding), [R2914](Yin_R_G2914_v1.md#finding), [R2915](Yin_R_G2915_v1.md#finding), [R2917](Yin_R_G2917_v1.md#finding), [R2918](Yin_R_G2918_v1.md#finding), [R2923](Yin_R_G2923_v1.md#finding), [R2924](Yin_R_G2924_v1.md#finding), [R2925](Yin_R_G2925_v1.md#finding), and [R2927](Yin_R_G2927_v1.md#finding).
I checked the local source records at the passages listed below and used Ked07 at modulus one with error exponent two at statement depth.
I did not re-audit the original literature proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v250 origin](../../claims/Yin_C_G0933_v250.md#origin) | I checked the roles of the nontorsion fractions and the separate equal layer weights. |
| [Finding](#finding) | [C933 v250 statement](../../claims/Yin_C_G0933_v250.md#statement) | I checked both uniform limits, the full radial statistic and the coefficient embedding average. |
| [Finding](#finding) | [C933 v250 count](../../claims/Yin_C_G0933_v250.md#count) | I checked the sign masses, the two scalar product bounds and both changes of scale. |
| [Finding](#finding) | [C933 v250 minimum](../../claims/Yin_C_G0933_v250.md#minimum) | I checked the supporting lines, the least count quantifier and the common shift in (3) and (4). |
| [Finding](#finding) | [C933 v250 prime](../../claims/Yin_C_G0933_v250.md#prime) | I checked uniform returns, the interval subsequence and the coefficient argument for changing fractions. |
| [Finding](#finding) | [C933 v250 cut](../../claims/Yin_C_G0933_v250.md#cut) | I checked the cut, the small fibers and the strict weighted gain at the actual parameters. |
| [Finding](#finding) | [C933 v250 layers](../../claims/Yin_C_G0933_v250.md#layers) | I checked the three means, the radial term, the zero layers and all terms of (5). |
| [Finding](#finding) | [C933 v250 intervals](../../claims/Yin_C_G0933_v250.md#intervals) | I checked (6) through (8), including the repeated products, the growing shift and both relative errors. |
| [Finding](#finding) | [C933 v250 centers](../../claims/Yin_C_G0933_v250.md#centers) | I checked the counts and costs in (9), the singleton case, both alternatives of (10) and the uniform limit. |
| [Finding](#finding) | [C933 v250 conclusion](../../claims/Yin_C_G0933_v250.md#conclusion) | I checked the order of summation and limits, the conversion to (2) and the residue estimate. |
| [Finding](#finding) | [C933 v246 statement](../../claims/Yin_C_G0933_v246.md#statement) | I compared the unit product hypotheses, the truncated scale and the earlier order bound. |
| [Finding](#finding) | [C933 v239 statement](../../claims/Yin_C_G0933_v239.md#statement) | I checked the normalization of the full statistic and distinguished the hypotheses of the earlier theorem. |
| [Finding](#finding) | [C933 v248 lines](../../claims/Yin_C_G0933_v248.md#lines) | I checked the support at both endpoints, the slope bound and the tail integral identities. |
| [Finding](#finding) | [C933 v249 statement](../../claims/Yin_C_G0933_v249.md#statement) | I checked the paired tangent inequality at each layer and its weighted consequence for the split. |
| [Finding](#finding) | [C933 v249 limit](../../claims/Yin_C_G0933_v249.md#limit) | I checked the fixed coordinate comparison and the use of the sign count bound. |
| [Finding](#finding) | [C933 v249 local](../../claims/Yin_C_G0933_v249.md#local) | I checked the compact parameter range and the positive curvature in the last two variables. |
| [Finding](#finding) | [C933 v249 uniform](../../claims/Yin_C_G0933_v249.md#uniform) | I checked the truncated and zero cases, the compact limit and the finite averaging argument. |
| [Finding](#finding) | [C933 v238 statement](../../claims/Yin_C_G0933_v238.md#statement) | I checked the measure and discriminant conventions for invariant sets of units. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked positivity, multiplicities and the entropy comparison with the nontorsion distribution. |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered integer products, the deficit identity and the Vandermonde bound. |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the restricted value group, inertia orbit, twist valuation and separate ordered occurrences. |
| [Finding](#finding) | [C933 v238 limits](../../claims/Yin_C_G0933_v238.md#limits) | I checked the algebraic integer product and embedding average for Laurent numerators. |
| [Finding](#finding) | [C933 v239 returns](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) with torsion and the nested set estimate used for singleton preimages. |
| [Finding](#finding) | [C933 v239 small](../../claims/Yin_C_G0933_v239.md#small) | I checked the definition of the nonsingleton fraction and the valuation bound for sizes up to $p^{1/4}$. |
| [Finding](#finding) | [C933 v239 merge](../../claims/Yin_C_G0933_v239.md#merge) | I checked the orbit increments, multiplicities and full radial term in (7) through (9). |
| [Finding](#finding) | [C933 v239 intervals](../../claims/Yin_C_G0933_v239.md#intervals) | I checked the prime density and logarithm on fixed intervals. |
| [Finding](#finding) | [C933 v239 coefficient](../../claims/Yin_C_G0933_v239.md#coefficient) | I checked the implication from (11) and the order of the two limits for the small primes. |
| [Finding](#finding) | [C933 v247 statement](../../claims/Yin_C_G0933_v247.md#statement) | I used the general estimate (1) with arbitrary torsion and a divergent reciprocal sum. |
| [Finding](#finding) | [C933 v247 kernel](../../claims/Yin_C_G0933_v247.md#kernel) | I checked the depth for the two nested layers and the sign of the cross pairing. |
| [Finding](#finding) | [C933 v247 layers](../../claims/Yin_C_G0933_v247.md#layers) | I checked the index choice and the completed resultant comparison. |
| [Finding](#finding) | [C933 v247 scale](../../claims/Yin_C_G0933_v247.md#scale) | I checked the valuation calculation restricted to nontorsion images at the new prime scale. |
| [Finding](#finding) | [C933 v246 layers](../../claims/Yin_C_G0933_v246.md#layers) | I checked the three sequences and the parameter of each smaller product. |
| [Finding](#finding) | [C933 v244 statement](../../claims/Yin_C_G0933_v244.md#statement) | I used the reflected interval definitions and their endpoints. |
| [Finding](#finding) | [C933 v244 intervals](../../claims/Yin_C_G0933_v244.md#intervals) | I checked the individual variation bounds and the multiplicity after enlargement. |
| [Finding](#finding) | [C933 v246 local](../../claims/Yin_C_G0933_v246.md#local) | I checked the change in the local costs with the new remainder and shift. |
| [Finding](#finding) | [C933 v246 split](../../claims/Yin_C_G0933_v246.md#split) | I checked the inertia and entropy bounds on both sides and the separate singleton cost. |
| [Finding](#finding) | [C933 v246 centers](../../claims/Yin_C_G0933_v246.md#centers) | I checked both integrated counts and the comparison for the first left interval. |
| [Finding](#finding) | [C933 v246 density](../../claims/Yin_C_G0933_v246.md#density) | I checked the cutoff for the retained fraction and the two powers in the alternatives. |
| [Finding](#finding) | [C933 v246 finish](../../claims/Yin_C_G0933_v246.md#finish) | I checked the relative summation when the total variation may approach zero. |
| [Finding](#finding) | [C933 v243 statement](../../claims/Yin_C_G0933_v243.md#statement) | I checked the local center estimates (1) through (3) with both endpoints and the actual width. |
| [Finding](#finding) | [C933 v243 weights](../../claims/Yin_C_G0933_v243.md#weights) | I checked the cutoff and eligibility for full weight at the chosen place. |
| [Finding](#finding) | [C933 v243 local](../../claims/Yin_C_G0933_v243.md#local) | I checked the restricted ordered pairs and the nonnegative increments on their orbits. |
| [Finding](#finding) | [C933 v243 kernel](../../claims/Yin_C_G0933_v243.md#kernel) | I checked the dependence of the cost on width, initial degree and powered measure. |
| [Finding](#finding) | [C933 v240 translation](../../claims/Yin_C_G0933_v240.md#translation) | I checked the separation estimate between distinct admissible centers. |
| [Finding](#finding) | [C933 v240 choice](../../claims/Yin_C_G0933_v240.md#choice) | I checked the invariant weight and uniqueness for a positive weight. |
| [Finding](#finding) | [C933 v240 fibers](../../claims/Yin_C_G0933_v240.md#fibers) | I checked the action of the inertia stabilizer on the exponents. |
| [Finding](#finding) | [C933 v240 products](../../claims/Yin_C_G0933_v240.md#products) | I checked why real increments can multiply nonnegative orbit sums. |
| [Finding](#finding) | [C933 v237 returns](../../claims/Yin_C_G0933_v237.md#returns) | I checked the prime congruence and resultant divisibility on an outgoing singleton orbit. |
| [Finding](#finding) | [C933 v236 radii](../../claims/Yin_C_G0933_v236.md#radii) | I checked the weighted kernel comparison for orbit weights and the nonnegative pair remainder. |
| [Finding](#finding) | [C933 v236 weights](../../claims/Yin_C_G0933_v236.md#weights) | I checked the rescaling by the free parameter and the uniform bounds for the prime sums. |
| [Finding](#finding) | [C933 v236 error](../../claims/Yin_C_G0933_v236.md#error) | I checked the smoothing costs and the terms involving the base. |
| [Finding](#finding) | [C147 v277 statement](../../claims/Yin_C_G0147_v277.md#statement) | I checked the formula for the coefficient and its continuous extension. |
| [Finding](#finding) | [C147 v277 score](../../claims/Yin_C_G0147_v277.md#score) | I used Theorem 2 for the real parameter and the full closed radial interval. |
| [Finding](#finding) | [C147 v277 proof](../../claims/Yin_C_G0147_v277.md#proof) | I checked the prime mass, the positive test and the common support cutoff. |
| [Finding](#finding) | [C147 v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | I checked the uniform coordinate bound at every atom. |
| [Finding](#finding) | [C147 v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | I checked the limiting coefficient at positive radius and at zero. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the total natural logarithmic measure in Section 1 of the first arXiv version. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute polynomial discriminant and (33) in Section 9 of the second arXiv version. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked monic resultant evaluation in Section 2 of the first arXiv version. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Theorem 5.10 in the Kea Books edition for conjugacy of primitive roots. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I used the inertia and valuation conventions of Tags 09EC, 09ED and 09E8 in the recorded snapshots. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used Theorem 4 on page 3 of the Spring 2007 lecture for the prime count at modulus one. |
