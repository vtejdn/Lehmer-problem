---
author: Yin
---

# Independent review of the discriminant estimate with an unrestricted cyclotomic factor

## Finding

I found no mathematical gap in (1) or (2) of [C933 v246](../../claims/Yin_C_G0933_v246.md#statement).
The constant in (1) can be chosen independently of the degrees, the coefficients, the nontorsion fraction and the coincidences under powers.
The conclusion for residues concerns the mean of the logarithm of the full sum at the roots of $T$.

I performed this review for Sheng Yin at 2026-12-30T17:07 UTC as a separate agent in an isolated context with no role in the proof or its development.
I checked the entire working version of C933 v246 with SHA-256 `1C33CB3079B6EDF77C1DE305BF64EA80D6A15BE31C7EFA6A0D67945C56E1377B`.
The assignment identified earlier adoptions and called attention to the tangent inequality, varying proportions and endpoint estimates.
I formed my initial finding from the fixed proof and the cited mathematical sections before opening any assessment history, source audit or prior review.
I then checked the input decisions, the relevant portions of R2911, R2914, R2917 and R2918 and the cited source evidence at the uses below.
I used the established inputs at their indicated scope and did not re-audit the original literature proofs.
This review covers the intermediate theorem only.

### The uniform tangent bound

Write $B=x^{4/3}y^{-1/3}z^{-1/3}$ and use $H$ from the proof.
For $x$ outside $[1/2,2]$, $\Psi(|x-1|)$ dominates $1+x$ up to an absolute factor, and the negative linear terms in $y,z$ absorb their large positive variations when $c_0\le1/12$.
This also covers $(0,0,z)$ for every $z\ge0$.
For $x$ inside the interval and $L_0$ large, the right side of (3) is bounded above by $6-(y+z)/4$, so either large coordinate suffices.

On the remaining positive rectangle $H\ge1-(5\log100+4\log2)/L_0$.
In the direction $(yu,zv)$ the first derivatives of $B,H$ are $-B(u+v)/3$ and $-(u+4v)/L_0$.
The second derivatives are $B((u^2+v^2)/3+(u+v)^2/9)$ and $(u^2+4v^2)/L_0$.
This reproduces the Hessian in the proof, with the mixed product bounded in modulus by $2\sqrt{34}(u^2+v^2)/(3L_0)$ after division by $B$.
For large $L_0$ the lower bound is uniform along the segment from $(1,1)$ to $(y,z)$ since $B$ is bounded below and both coordinates are at most $100$.
At $(1,1,1)$ the gradient is $(\alpha,-\beta,-\gamma)$.
Along $(x,1,1)$ the second derivatives needed for Taylor expansion are uniformly bounded, so the two mixed errors cost $O((x-1)^2)$ after reserving half the positive quadratic remainder.
Here $(x-1)^2\le2\Psi(|x-1|)$ and $\Psi(s)\le s^2$, which proves (3) through the full stated domain.

### Minimality and the prime choice

The squared Vandermonde bound gives $A_+(V)\ge4k-2(k-1)m(V)\ge2k$ for $k=|V|\ge1$ and $m(V)\le1$.
A nonempty invariant set containing a nontorsion unit has positive measure by the finite power argument.
Thus failure along $c\downarrow0$ forces $cM_0>2$ and $s\to0$, and minimization over the positive integer $d$ gives (4) with the same $c$ for every smaller positive count and every total degree.
In particular $\rho$ may vary throughout the argument.
We have $u=\rho^3s$, $t=\rho s^{1/3}$, $L\ge L_0$ and $M_0=\rho L_0/t$.
Ked07, Theorem 4 at $q=1$ with error exponent $2$, gives a count asymptotic to $Z/\log Z$ on $[Z,2Z]$.
Here $\log Z=2L/3+\log L$, so the count is asymptotic to $3/(2t^2)$ and $p\mu\le2\rho tL=o(1)$ uniformly.

For the returning singletons, v239 (5) and $A_+(T)\ge2n$ give $A_+(U_p)\ll A_+(T)$.
The bijective image lies in $\Omega$, so $m(U_p)\le\mu/p$ excludes the possibility of retaining all $d$ nontorsion roots.
If $d'\ge\delta d$ along any choice of primes, then $\rho'\ge\delta\rho$ and the new argument of $\mathcal M$ is at most $s(\rho/\rho')^4/p\le s$ eventually.
The logarithm in $\mathcal M$ is therefore at least $L_0$.
The identity
$$
 |U_p|(\rho'/\rho)^{4/3}
 =n(d'/d)^{4/3}(n/|U_p|)^{1/3}
$$
gives the claimed gain of at least $p^{1/3}\delta^{4/3}$ against the same $cnM_0$.
This proves the uniform return estimate.

If the minimum singleton fraction stays positive along a subsequence, every prime there has an escaping fraction at least some fixed $\delta>0$.
The estimate in v239 (7) applies to these primes with no hypothesis on the collision statistic.
In its derivation the coefficient gain is constant on orbit pairs, the singleton power orbit has unchanged degree and the positive measure ratio fixes the prime and orientation.
The congruence of the orbit polynomials modulo $p$ gives the factor $p$ per source point in the resultant, even if different primes share an image.
With constant weights $\epsilon t$ on the interval, rationalization gives $g_p\ge\delta/(2\sqrt2)$ once $R\le2$.
The depth $v=u/(nL)$ lies in $(0,1/n]$, and $nvC^2=O(t/L)$, $\sum c_p^2\log p=O(\epsilon^2 L)$ and $\log(2/(nv))=O(L)$.
Expanding $2\mu C H_1$ costs $O(\rho L)+O(\epsilon^2\rho L/t)$, and the radial subtraction is nonpositive.
Fixing $\epsilon$ sufficiently small in terms of $\delta$ and then using $t/\rho=s^{1/3}\to0$ leaves $E(T)\gg_\delta\rho L/t$.
This contradicts $E(T)+4<cM_0$ and proves $s_p=o(1)$ for the minimizing prime.

### Layer accounting and separate variation bounds

Each fiber has a single torsion type and $d_1/d\le s_p+(1-s_p)/2<1$ eventually.
The three sums of the unscaled layer quantities are $d,p\mu,n$, respectively, by counting each image with its multiplicity.
Every layer is invariant, consists of units and has measure at most $p\mu\le1$.
For $d_j>0$, substitution of $\rho_j=\rho x_j/z_j$ gives
$$
 z_j\mathcal M(\mu_j/\rho_j^4)/M_0
 =x_j^{4/3}y_j^{-1/3}z_j^{-1/3}
   (1-L_0^{-1}\log(y_jz_j^4/x_j^4))_+ .
$$
For $d_j=0$ the measure vanishes and $P_j=0$ even if $n_j>0$.
This proves $D_j\ge0$ in all cases.

Completing the larger fiber for each ordered pair gives exponent $\min(r_y,r_{y'})$, and completion of the second at equality preserves invariance.
The extra product on each invariant collection is a nonzero integer.
The within-fiber term is $\log p$ times $\sum_y r_y(r_y-1)/(p-1)$ by the unit product and conjugacy of primitive quotients.
Hence v238 (6) adds $\mathcal B$ and the total entropy excess to the sum of the layer deficits.
The shift by four per root is additive, and entropy concavity for the two torsion types leaves at least $dG_*$.
This yields (5), in particular $\bar P<1$.
Averaging (3) cancels the three linear terms, proving (6) with $V>0$ and $V\le p^{-1}\sum_j(x_j+1)=2$.
The mean of $Q_j$ is $\bar P-1+C_0V$, and $x_j\le2+\Psi(|x_j-1|)$ gives the stated upper bound on $P_j$.

The two parts of v244 (2) each follow for a single nonnegative nonincreasing list of mean one.
For $x$ the distance from the middle value is bounded by the sum of drops over successive dyadic scales on the same side.
Jensen with weights proportional to $2^{-k/2}$ and $\Psi(as)\le a^2\Psi(s)$ for $a\ge1$ gives coefficient $O(\sum_{k\ge0}h_I2^{-k/2})=O(h_I)$ for a fixed drop block after averaging.
Jensen also controls the distance of the middle value from one.
Reflection takes points to $p+1-j$ and drops to $p-r$.

For either $w=y$ or $w=z$, the difference $w_{a+1}-w_b$ is at most $(w_{a+1}-1)_++(1-w_b)_+$.
Each positive part is controlled on at least $m/8$ neighboring indices in $J_I$ by monotonicity, including the endpoint itself.
Thus $h_I\Psi(w_{a+1}-w_b)$ is bounded by a constant times the sum of $\Psi(|w_j-1|)/p$ there.
The first endpoint similarly gives the bound on $h_Iz_{a+1}$.
These arguments use neither agreement of the zero positions across lists nor a comparison of $\log p$ with $L_0$.
The enlarged ranges on the left lie in $[m/4,4m]$ and their reflections have the same multiplicity bound.
This includes $[1,3]$ and $[p-2,p]$ at $m=1$.
Grouping the extra products by the two exact sizes allows this overlap bound to be applied to nonnegative sums.
Together with (5), (6) and the mean of $Q_j$ this gives $\sum_I E_I\ll V$.
Summing $D_j+P_j/p$ over $a<j\le b$ and using $mn_{a+1}=nh_Iz_{a+1}$ and $cM_0>2$ gives (8).

### The two estimates in (9)

At the chosen place the inertia orbit has size $e_y$ by the ratio of the absolute and relative inertia orders.
For $r_y<p$ the product of the fiber is fixed over $\mathbb Q(y)$ and has $p$-th power $y^{r_y}$.
Bézout gives a unit $\beta_y$ there with $\beta_y^p=y$.
The depth bound in v238 (9) uses $1/e_y$ from the restricted field, since simultaneous powering raises positive depth and sufficiently large residue-field powers return both elements modulo that depth.
Together with $v(1-\zeta)=1/(p-1)$ for nontrivial $p$-th roots, this gives the lower bound $1/\max(e_y,p-1)$ for each extra difference against a distinct inertia image.
This step applies also to $p/2<r_y<p$.
There are $(e_y-1)r_y(p-r_y)$ ordered occurrences for the fixed first image.
On the part counted by $v_I$, $r_y(p-r_y)\ge mp/2$ and $(e_y-1)/\max(e_y,p-1)\gg p^{-1/2}$ eventually.
The integral remaining factors allow the valuation to be charged to the full integer product even though the selected images depend on the place.
As $h_Iv_I$ counts $m/d$ per such image, (5) and (6) give the first estimate in (9) using
$$
 \frac{M_0}{\rho\sqrt p\log p}\ll\frac{L_0}{L^{3/2}}\longrightarrow0 .
$$

For $2\le r_y<\sqrt p$ the product of the nontrivial factors $1-x/\beta_y$ in the fiber has valuation $k/(p-1)$ in $e_y^{-1}\mathbb Z$ with $1\le k\le r_y$.
Thus $e_y\ge(p-1)/r_y$ excludes these sizes from $u_I$.
In the mixture for $\pi$, each uniform component has nonnegative relative entropy since $\sum_{j\le r_y}\pi_j\le1$.
Singletons contribute $s_p\log(1/\pi_1)$ to this part.
The concave difference $\log r-(r-1)\log p/(p-1)$ is bounded below by a positive constant times $\log p$ at $\sqrt p$ and $p/2$, and vanishes at $p$.
The two chords therefore give at least a constant times $m\log p$ after multiplication by $r$ on the remaining nonsingleton blocks.
Dividing by $\sqrt p$ and using the same displayed limit yields their part of the second estimate.
If $x_1\le2$, $\pi_1\le2/p$ gives the same estimate for singletons.
If $x_1>2$, then $V\ge(x_1-1)^2/(px_1)\ge s_p/4$.
This proves the required relative smallness even when $V$ tends to zero.

### Centers at both ends and the proportion retained

When $u_I>0$ away from the first left block, every counted size is at least $\sqrt p$.
On the left this implies $m>\sqrt p/2$, and on the right $a\ge p/4$.
Thus $a+1\gg\sqrt p$ even for the final right block.
Both orientations have $0\le a<b\le p$ and $b-a\le3m$.
On the left $r(1-r/p)\ge m/2$, $r-a\ge m/2$ and $b-r\ge\min(m,p/4-1)\ge m/4$ eventually.
Reflection preserves the first expression and exchanges the endpoint distances.
The weights in v243 (1) therefore give at least $m/2048$ for each image counted by $u_I$, with upper bound $3m$ on the whole open interval.

The centers are distinct equivariant units with the torsion type of their powers.
Integrating the two counts thus gives the lower bound from $du_I/p$ eligible images and the upper bound from $n_{a+1}-n_b=n\chi_I/p$ total images.
Each set has nontorsion count at most $d_{a+1}<d$.
Its measure is at most $(\mu_{a+1}-\mu_b)/p=\mu\omega_I/p$ by v243 (2).
For $b=p$ this removes the full fibers as required.
In v243 (3) the error is at most $5(b-a)n_{a+1}$ since $p\mu\le1$.
Adding four times the integrated total count costs $O(mn_{a+1})$, so (8) gives the upper bound in (10).

At the first left block the power map is a bijection from $S$ to $J=F_1\setminus F_2$.
Hence $|S|\le n_1-n_3$, its nontorsion count is $ds_p=dh_Iu_I<d$ and $m(S)=(\mu_1-\mu_2)/p\le\mu\omega_I/p$.
The singleton pair contribution is exactly $\log\Delta(J)-\log\Delta(S)$, bounded above by $\mathcal B_{0,3}$ by invariance of the complement.
At depth $1/n_1$ the kernel in v239 is positive semidefinite by the convergent series in v236, and $|1-b\xi|^2-b|1-\xi|^2=(1-b)(1-b|\xi|^2)\ge0$ for the damping factor $b$ and ratio $\xi$ there.
The diagonal is $\log n_1+O(1)$ and the depth cost is at most $n_1$.
The sum of the absolute values of the maxima costs at most $2n_1\sum_{x\in F_1}\bigl|\log |x|\bigr|=4n_1\mu_1$, and $k\log(k/n_1)+4k=O(n_1)$ uniformly for $0\le k\le n_1$.
The form on the difference of indicators is at most twice the sum of their forms, and the nonnegative pair costs for $J$ are bounded by those for $F_1$.
Absorbing $O(n_1)$ into $A_+(F_1)$ proves the claimed bound for $A_+(J)$, including empty $F_2$.
This proves (10) at $a=0,b=3$ as well.

For $u_I>0$ the lower count in (10) and positivity of measure imply $\chi_I,\omega_I>0$.
Discarding sets below the stated proportion removes at most $O(c_2dh_Iu_I)$ weighted nontorsion points, so one absolute choice of $c_2$ suffices.
Put $\epsilon_I=\omega_I/p\le1$.
If $c_2u_I/\chi_I\ge\epsilon_I^{1/4}$, every retained set has positive measure at most $\mu\epsilon_I$ and $m(V_\ell)/\rho_\ell^4\le s$.
Thus its logarithmic factor is at least $L_0$ and its power factor gains at least $\epsilon_I^{-1/3}(\rho_\ell/\rho)^{4/3}$.
Using
$$
 N_\ell(\rho_\ell/\rho)^{4/3}
 = (d_\ell/\rho)(\rho_\ell/\rho)^{1/3}
$$
and the retained count gives the lower bound in the proof.
All discarded $A_+$ terms are nonnegative.
Comparison with (10) yields the second alternative of (11), and failure of the threshold gives the first.
Raising the second bound to the power $3/4$ and using $\chi_I\ll1+E_I/h_I$ gives (12) in either case.

### Uniform smallness and the final contradiction

For every contributing block other than the first left one, $\epsilon_I\le y_{a+1}/p\le1/(a+1)\ll p^{-1/2}$.
Consequently (12) bounds the sum of $h_Iu_I$ by $s_p+O(p^{-1/8})(1+V)=o(1)$.
Here the first term uses only the prime selection.
Since $\sum h_Iv_I=o(V)$ and $V\le2$, (7) now gives $V=o(1)$.
Only at this point do we need the first layer bound $y_1/p\le V(y)+2/p=o(1)$, which establishes (13) for every block.

The contribution from $v_I$ is $o(V)$ by (9), and on $E_I>h_I$ the contribution from $u_I$ is $O((\max_I\epsilon_I)^{1/4}\sum_I E_I)=o(V)$.
Among the remaining blocks, those with $\max(\omega_I,\chi_I)\ge A_0u_I$ cost $O(V/A_0)$ by convexity and (7).
When $\omega_I,\chi_I<A_0u_I$ we have $u_I>0$ and the first alternative of (11) fails eventually for each fixed $A_0$.
Cubing the second gives $u_I^4\ll\omega_I\chi_I/p\le A_0^2u_I^2/p$, so $\Psi(u_I)\le u_I^2\ll A_0u_I/\sqrt p$.
The second part of (9) makes this sum $o(V)$ for fixed $A_0$.
The inequality $\Psi(u_I+v_I)\le2\Psi(u_I)+2\Psi(v_I)$ now gives $1\le C/A_0+o_{A_0}(1)$ after division by $V>0$, with $C$ absolute.
Choosing $A_0>C$ before the limit gives the contradiction, uniformly in the original fraction.

For (2), the arithmetic and geometric mean inequality gives $E(T)+n^{-1}\log|\prod_x F^\sigma(x)|$ as a lower bound for each logarithm.
The roots are units, so the Laurent evaluations are integral and their product belongs to the coefficient field by invariance.
Coprimality makes that product nonzero, and extending the embeddings permutes the roots, so the mean log product is nonnegative by the integer norm.
There is no term for a possible pole at zero.
The fourth power of $\rho$ gives a sufficient scale, and $E(T)\le\log n$ still allows shrinking measures as the degree increases.
No optimality or Task conclusion follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison scope](../../claims/Yin_C_G0933_v246.md#origin) | The comparison uses the hypotheses of v236 and v242 only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v246.md#statement) | I checked (1) and (2) for every stated squarefree unit product and every allowed numerator. |
| [Finding](#finding) | [Three parameters](../../claims/Yin_C_G0933_v246.md#tangent) | I checked the truncated logarithm, the uniform Hessian estimate and the zero extension in (3). |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0933_v246.md#selection) | I checked minimality in the nontorsion count, uniform returns and the weighted prime argument. |
| [Finding](#finding) | [Layer counts](../../claims/Yin_C_G0933_v246.md#layers) | I checked the three means, the changing fraction, the defect identity and the strict positivity of variation. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0933_v246.md#local) | I checked the separate drop estimates, enlarged ranges and the sums of local errors in (7) and (8). |
| [Finding](#finding) | [Inertia and entropy](../../claims/Yin_C_G0933_v246.md#split) | I checked both relative estimates in (9) including singletons and sizes near the full fiber. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0933_v246.md#centers) | I checked both counts, the measure and the shifted deficit in (10) for both orientations and the exceptional singleton block. |
| [Finding](#finding) | [Nontorsion proportion](../../claims/Yin_C_G0933_v246.md#density) | I checked the retained counts, the power of the changing fraction and the order of smallness estimates in (11) through (13). |
| [Finding](#finding) | [Summation and residues](../../claims/Yin_C_G0933_v246.md#finish) | I checked the two limits, the embedding average and the scope of the conclusions. |
| [Finding](#finding) | [v238 conventions](../../claims/Yin_C_G0933_v238.md#statement) | I checked the monic measure, discriminant and empty set conventions. |
| [Finding](#finding) | [v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked the power multiplicities, positivity criterion and entropy mixture in (3) through (5). |
| [Finding](#finding) | [v238 extra products](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered product identity (6), invariant subcollections and the Vandermonde bound (7). |
| [Finding](#finding) | [v238 local estimates](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit count, (9) and (10) and the extra factors before the size restriction in (8). |
| [Finding](#finding) | [v238 residues](../../claims/Yin_C_G0933_v238.md#limits) | I checked the product of derivatives and the coefficient field norm for Laurent numerators. |
| [Finding](#finding) | [v239 notation](../../claims/Yin_C_G0933_v239.md#statement) | I checked the scaling of the prime interval and the sign of the radial statistic. |
| [Finding](#finding) | [v239 returning points](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) with torsion points and the kernel calculation for subtracting nested sets at the first layer. |
| [Finding](#finding) | [v239 combined weights](../../claims/Yin_C_G0933_v239.md#merge) | I checked (7) and the lower bound in (8) for a positive escaping fraction with possible intersections. |
| [Finding](#finding) | [v239 prime count](../../claims/Yin_C_G0933_v239.md#intervals) | I checked the specialization to the interval from Z to twice Z. |
| [Finding](#finding) | [v239 error estimates](../../claims/Yin_C_G0933_v239.md#induction) | I checked the smoothing and radial errors with fixed small weights. |
| [Finding](#finding) | [v243 center estimate](../../claims/Yin_C_G0933_v243.md#statement) | I checked all hypotheses and the use of (1) through (3) with the open interval and the width error. |
| [Finding](#finding) | [v244 intervals](../../claims/Yin_C_G0933_v244.md#statement) | I checked the partition and reflection of the indices used in (2). |
| [Finding](#finding) | [v244 convexity](../../claims/Yin_C_G0933_v244.md#convex) | I checked the scaling, monotonicity and two-term bound for the variation function. |
| [Finding](#finding) | [v244 separate estimates](../../claims/Yin_C_G0933_v244.md#intervals) | I checked the proof of (2) separately on each list, including distinct zero positions and the one-sided endpoint estimate. |
| [Finding](#finding) | [v236 kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked the depth, positivity and off-diagonal comparison used through v239. |
| [Finding](#finding) | [v236 comparison](../../claims/Yin_C_G0933_v236.md#statement) | I checked the preserved power degree hypothesis of the distinguished factor for context. |
| [Finding](#finding) | [v242 comparison](../../claims/Yin_C_G0933_v242.md#statement) | I checked the prime occupation restriction for context. |
| [Finding](#finding) | [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the recorded prime count at modulus one with a fixed error exponent greater than one. |
| [Finding](#finding) | [Den09, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable natural logarithm convention used through v238. |
| [Finding](#finding) | [Smy08, Section 9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute discriminant and (33) used in v238. |
| [Finding](#finding) | [Mil22, Theorem 5.10](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the conjugacy of primitive roots used in the within-fiber product of v238. |
| [Finding](#finding) | [The26b, Tags 09EC, 09ED and 09E8](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia and restricted valuation conventions in v238. |
| [Finding](#finding) | [JT26, Section 2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic evaluation convention for the orbit resultants in v239. |
| [Finding](#finding) | [R2911](Yin_R_G2911_v1.md#finding) | I compared the prior scope for completed products and inertia with the use of v238 here. |
| [Finding](#finding) | [R2914](Yin_R_G2914_v1.md#finding) | I compared the prior scope for the nested sets and prime weights with the use of v239 here. |
| [Finding](#finding) | [R2917](Yin_R_G2917_v1.md#finding) | I checked the prior scope for the center weights and interval error in v243. |
| [Finding](#finding) | [R2918](Yin_R_G2918_v1.md#finding) | I checked the prior scope for the reflected endpoint estimates in v244. |
