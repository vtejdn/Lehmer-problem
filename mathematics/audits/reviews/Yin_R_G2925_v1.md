---
author: Yin
---

# Independent review of the uniform radial coefficient for squarefree products of nontorsion units

## Finding

I find the full argument of [C933 v248](../../claims/Yin_C_G0933_v248.md#statement) valid at the stated scope, including the uniform error in (1) and the mean logarithmic bound for absolute residues.
The working file reviewed has SHA-256 **298513780E73314593F4FCA8669900E0FE26C4F6C5F77809555FD43B7DE1D529** over all its bytes.
I performed this review for Sheng Yin at 2026-12-30T17:18 UTC as an isolated agent with no part in developing the proof.
The assignment supplied the fixed candidate, review questions and administrative context including the reported adoption of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the input decisions, source evidence and earlier reviews with the interfaces used below.
I had no development dialogue or author defense.

### The coefficient and its supporting lines

A nonempty invariant set here gives a monic integral polynomial with unit constant term.
If its measure were zero, the moduli would all equal one, so the integral polynomials on the lists of all powers would have bounded coefficients at fixed degree.
The finite union of their root sets would force torsion.
Thus the positive and negative log radii each have total mass $\mu>0$ on the original list, with the corresponding assertion on every nonempty invariant subset.
The diagonal contributes $2\mu$ to the sum defining $r$, and the two strict sign counts together are at most $n$, giving $1/n\le r\le1/2$.
Integrating the two signed counts recovers $2\mu$, and integrating their squares counts each ordered pair over a length $J(s_x,s_y)$.
Cauchy–Schwarz applied pointwise with weights $m(U),m(W)$ therefore gives (4) with degree weights after division by $2n$.

Write $L=\log(1/\mu)$, $t=\mu^{1/3}$, $M=L/t$ and $Z=L/t^2$ for the small measure limit.
Theorem 2 of C147 v277 optimizes a score with a free real parameter and denominator $M(1+\sum c_p^2)$.
This use imposes no degree condition on powers of a root.
The score at fixed weights is affine in $r$ with nonnegative slope, so the limiting supremum is convex and nondecreasing.
I checked the normalization with $t^2\pi(bZ)\to 3b/2$ for fixed $b>0$ and $tL/M=t^2$, $\mu t^2 Z/M=t^4$.
In the limiting equation the density $g_0=3/2$ gives endpoint slopes $-g_0(1-2r)$ and $-g_0$.
The frequency satisfies $\omega^3=g_0^3(\theta-\sin\theta\cos\theta)$ and the value is $2rg_0/\omega^2$ for $r>0$.
At zero the linear profile and the expansion $\theta-\sin\theta\cos\theta\sim 2\theta^3/3$ both give $12^{-1/3}$.

Writing $D=\theta-\sin\theta\cos\theta$ gives $D'=4\sin\theta$ in the variable $r$.
Hence $K'(1/2)/K(1/2)=2-16/(3\pi)<1/3$, using the stated positive integral $22/7-\pi$.
For contact at $u>0$, convexity gives $K(u)\ge K(1/2)-(1/2-u)K'(1/2)$ and $0\le b\le K'(1/2)$.
Consequently $a=K(u)-bu>5K(1/2)/6$ and $b/a<2/5$.
The horizontal line works at zero.
Scaling a chosen line by $1-\epsilon$ for $0<\epsilon<1$ leaves a gap at least $\epsilon a$ throughout the interval, with $a$ here the original intercept.
Along any putative sequence with fixed coefficient loss, first take a limit of $r$, then choose this scaling so that the loss at the limit is smaller.
The constant in (3) is fixed for that line and $B/M\to0$ along the putative sequence.
This proves the required uniform implication from (3).

### The variation estimate

Put $d=\beta+q(1+\beta)$, with $0\le q\le1/5$.
The inequality $\langle g,h\rangle\le x$ and $f\ge0$ give the lower bound $-4x/5$ even at $y=e^L$.
For $c_0\le1/100$ the quantity $-d(y-1)+c_0\Psi(|y-1|)$ has an absolute upper bound since $d\ge1/3$ and $d$ is bounded for large $L$.
Outside the indicated interval for $x$, the ratio $\Psi(|x-1|)/(1+x)$ has a positive infimum, which also covers the simultaneous zeros.
Inside it and for $y\ge8$, the available decrease is at least $7(1/3-1/100)>(9/5)(11/10)$.

For $0<y\le8$ the square with coefficient $\lambda f/y$ leaves $xf-qy/f$.
For $0<y\le1/8$ the lower bound $9/5-1/80$ exceeds the upper bound $11/10+(1+q)\beta+1/100$ for the right side at large $L$.
On $[1/8,8]$ the function $f-qy/f$ has value $1-q$ and derivative $-d$ at one.
For its limit, multiplying the excess over the tangent by three gives
$$
 z^3-4+3/z-q(3z^4-4z^3+1)
 =(z-1)^2\bigl(z+2+3/z-q(3z^2+2z+1)\bigr),\qquad z=y^{1/3}.
$$
Thus the limiting excess is at least $(2+2\sqrt3-17/5)(y-1)^2/147$.
The uniform second derivative error costs $o(1)(y-1)^2$ after subtracting the respective tangents, since $f$ stays bounded away from zero there.
The term $(x-1)(f-1)$ costs at most half the remaining positive quadratic term plus $O((x-1)^2)$ by the uniform first derivative bound.
Here $(x-1)^2\le2\Psi(|x-1|)$ and $\Psi(|y-1|)\le(y-1)^2$.
This proves (5) with common positive constants, including $\lambda=0$.

### Minimality and the prime comparison

Fix the line throughout the contradiction.
For each failing $B$ the least degree is taken over all measures in $(0,1]$.
The squared Vandermonde bound gives $E\ge-2\mu$, so $B-2<\Phi(r)M$ forces $\mu\to0$, $B=O(M)$ and $E=O(M)$.
The endpoint $\mu=1$ cannot fail.
Equation (6) applies with this same $B$ to every smaller nonempty invariant set of nontorsion units of measure at most one, including layers with measure above $\mu$.

On a fixed positive interval of $p/Z$, one has $p\mu=O(tL)=o(1)$.
I read the return fraction in v248 as $|U_p|/n$, the normalization in v239 (11) for this class.
The returning singleton preimages map bijectively to $(\Omega\cap F_1)\setminus(\Omega\cap F_2)$, so their measure is at most $\mu/p$ and their degree is smaller.
For each intersection the union comparison gains twice a nonnegative log resultant between disjoint differences, and the union has size at most $2n$ and measure at most two.
The layer bounds and the kernel subtraction checked below give the cost $O(A(T)+3n)$ in v239 (5), including the extra product on the returning image pairs.
Adding $B|U_p|\le Bn$ costs $O(nM)$.
By (6) and $M(\mu/p)\ge p^{1/3}M$ this gives $|U_p|/n=O(p^{-1/3})$ uniformly.

If the fraction $1-s_p$ also vanished uniformly on every such interval, the two estimates in v239 (11) would follow by the prime count.
I checked the ensuing comparison independently of the entropy hypothesis used earlier in v239.
Combining the first layers by Euclidean length preserves total squared weight $nR$, where $R=1+\sum c_p^2$.
The coefficient increases between distinct orbits are constant on each orbit pair and multiply nonnegative log resultants.
For a singleton orbit mapping outside $\Omega$, Frobenius on symmetric functions gives congruent source and image polynomials modulo $p$ of the same degree $k$.
Evaluation gives a nonzero resultant divisible by $p^k$.
The ratio of their positive measures determines $p$ and the orientation, so the two ordered gains are counted once each even with coincidences between prime images.
The radial cost on the full power list saves $2\mu r\sum_{p,q} c_pc_q\min(p,q)$ after division by $n$, including equal primes.

The uniform support and coordinate equation in C147 v277 give $p\ll Z$ and $c_p\ll t$ even near zero.
Consequently $1\le R\ll1$, $C=1+\sum c_p\ll1/t$ and $H_1=1+\sum pc_p\ll L/\mu$.
Below $a_0 Z$ the upper limits of the sums of $c_p^2$ and $c_p\log p/M$ are $O(a_0)$.
On the remaining support the same sums weighted by the lost fraction tend to zero.
Taking $a_0\downarrow0$ after these bounds also removes the square root loss in v239 (8).
At depth $\mu/(nL)$ the diagonal and layer terms are $O(L)$, the mass term is $O(t/L)$ and the base cost $2\mu(C+H_1-1)$ is $O(L)$.
This gives $RE\ge RM(K(r)-o(1))$, contradicting the strict gap in (2).
It follows that a subsequence admits $p\asymp Z$ with $1-s_p\ge\delta>0$.

### The cut and the layer averages

For the selected prime, count each image $y$ in $r_y$ layers.
This gives $\sum n_j=n$ and $\sum\mu_j=p\mu$.
Completion of the larger fiber for each ordered pair of distinct images gives exponent $\min(r_y,r_{y'})$, completing the second at equality.
The extra factors on each invariant collection have a nonzero rational integer product.
Inside fibers the first entries multiply to a rational unit and the nontrivial quotients are equidistributed among primitive $p$-th roots by conjugacy.
The contribution to $\log\Delta(T)$ is therefore $\sum_y r_y(r_y-1)\log p/(p-1)$.
The mixture of uniforms of lengths $r_y$ with weights $r_y/n$ has probabilities $\pi_j=n_j/n$ and entropy at least $\sum_y r_y\log r_y/n$.
The chord inequality for $\log$ gives $G\ge0$, proving (7) since the $B$ terms sum exactly.
In particular $\mathcal B\le A(T)+2np\mu$.

In v247 the reciprocal sum over $p^{1/8}\le j\le p^{1/4}$ is asymptotic to $(\log p)/8$.
With $X=E+4+4p\mu$ and $H_j=A(F_j)+(4+4p\mu)n_j$, minimizing $jH_j$ there gives $jH_j\ll nX/\log p$.
The kernel used for this cut and for the two subset subtractions is positive semidefinite.
Indeed the functions $\sqrt{2k}e^{-k(s-u)}\mathbf1_{u\le s}$ in the variable $u$ have Gram kernel $e^{-k|s-s'|}$.
Applying angular phases and summing with coefficients $e^{-2kv}/k$ gives the real logarithmic form at depth $v$ by absolute convergence.
For $b'=e^{-2v}$ and $|\xi|\le1$, the difference $|1-b'\xi|^2-b'|1-\xi|^2=(1-b')(1-b'|\xi|^2)$ gives a nonnegative off-diagonal remainder.

At depth $1/n_l$ the form on $F_l$ is $O(H_l)$ and on $F_j\subseteq F_l$ it is at most $O(H_j)+n_j\log(n_l/n_j)$ when $l<j$ and $F_j$ is nonempty.
The sums are $O(nX)$ and $O(nX/\log p+n)$ since $n_j\log(n_l/n_j)\le n_l/e$.
The negative pairing of the difference with $F_j$ is bounded above by the second form plus the geometric mean of the two forms.
Completing across the cut counts each smaller image $r_y$ times below $j$.
Cauchy–Schwarz on the scalar bounds consequently gives cross log resultant $O(n(X/\sqrt{\log p}+X/\log p+\sqrt X+1+p\mu))=o(nM)$, also immediate for an empty side.
The valuation calculation below gives a cost $\gg p^{3/4}\log p$ per original point with $2\le r_y\le p^{1/4}$, so their count is $o(n)$.

If $s_p$ stayed bounded below along a further subsequence, the cut would therefore give two invariant sets of proportions bounded away from zero.
The union adds nonnegative degree entropy and subtracts twice the cross log resultant.
The shifts add exactly, and (4) retains the full linear radial term for the actual two measures.
Both measures are positive and at most $\mu$, with at least one at most $\mu/2$, giving the extra $(2^{1/3}-1)\min(|U|,|W|)/n$ after normalization.
This contradicts failure and proves $s_p=o(1)$ without any estimate on the measure of the moved points.

Now $n_j\le n_1<n$ and $\mu_j\le p\mu<1$ eventually.
The decreasing sequences have mean one and common zeros by positivity.
With the rescaled measure $n/(2\mu)$ times counting measure on the signs times $dv$, the tail at $pv$ in layer $j$ gives
$$
 \int h_j=\mu_j/\mu,\qquad
 \|h_j\|^2=\frac{n}{2\mu}\frac{p^2}{n^2}\frac{2n_j\mu_j}{p}r(F_j)
           =x_j y_j r(F_j)
$$
on nonempty layers.
The empty layers contribute zero and the multiplicities give $\sum h_j=pg$ pointwise, with $\int g=1$ and $\|g\|^2=r$.
Thus the mean pairing is $r$ and $h_j\le x_j$ on every layer.
On each nonempty layer $M(\mu_j)/M=f(y_j)$.
For the remainder in (5) I obtain the exact relation
$$
 \overline Q=\bar P-1-q-c_0W+C_0V,\qquad
 \overline Q+c_0W+\sum_j D_j+\frac{nG+\mathcal B}{a n M}< C_0V .
$$
This forces $V>0$ even in the possible limiting regime $V\to0$.
In particular an entirely full collection of fibers cannot give a failure.

### Local costs and ramification

The separate sequence estimates in v244 use only monotonicity and mean one.
The condition $\bar P\le1$ from that version is unnecessary here.
Telescoping to the middle and applying Jensen with weights proportional to $2^{-k/2}$ charges scale $m$ at most $O((m/p)\sum_{k\ge0}2^{-k/2})$ in the bound for $V$.
The reflections are $p-i$ for drops and $p+1-j$ for layers.
The enlarged ranges on the left lie in $[m/4,4m]$ and reflection gives bounded multiplicity on the right as well.
Groups of at least $m/8$ indices next to the endpoints control $h_I\Psi(\omega_I)$ and $h_Ix_{l+1}$ by the one-sided deviations, including truncated intervals.

Solving (5) with its remainder for $P_j$ costs at most $Q_j+(1+2\lambda)x_j+O(1)$ by the uniform upper bound on the $y$ terms.
Since $x_j\le2+\Psi(|x_j-1|)$, summing over at most $3m$ layers gives the required local cost.
Each pair of exact sizes defines an invariant collection with nonnegative total extra logarithm and is charged at most the multiplicity of the first size.
Together with the inequality for $\overline Q$, this proves $\sum E_I\ll V$.
The additional charge is $Bmn_{l+1}=Bn h_I x_{l+1}$.
The endpoint estimate and $B/M\le\sup\Phi+2/M$ absorb it in (10) with a constant independent of $B$.

At one place above $p$, normalize $v(p)=1$.
For $k=r_y<p$ the product of the entire fiber is fixed over $\mathbb Q(y)$ and its $p$-th power is $y^k$.
Bézout gives an equivariant unit $\alpha_y$ in that field with $\alpha_y^p=y$.
The inertia orbit has size $e_y$ by the ratio of inertia orders in the tower, since the finite residue fields are separable.
For inertia $\tau$ the difference $\alpha_y-\tau\alpha_y$ has positive depth.
Simultaneous $p$-th powering raises finite positive depth $d'$ to at least $\min(1+d',pd')$.
Powers with exponent $p^{fj}$ for the residue degree $f$ agree with $\alpha_y$ modulo the maximal ideal of its own field, and their conjugates obey the corresponding bound.
Comparing after sufficiently many powers gives depth at least $1/e_y$ for the original difference.

The nontrivial cyclotomic differences have depth $1/(p-1)$ since their ratios are units and their product is $p$.
Thus each of the $e_y-1$ other inertia images gives $k(p-k)$ added factors of depth at least $1/\max(e_y,p-1)$.
These ordered occurrences are disjoint as the first image varies and the remaining factors are integral.
The full product is a nonzero integer, so these depths times $\log p$ bound $\mathcal B$ from below even for a selection depending on this place.
For $2\le k<p$ the product of the nontrivial $1-x/\alpha_y$ over the fiber lies in $\mathbb Q(y)$ and has depth $k'/(p-1)$ with $k'=k$ or $k-1$.
Hence $e_y\ge(p-1)/k$.
For $2\le k\le p^{1/4}$ this gives the stated cut cost per point since $(p-k)(e_y-1)/\max(e_y,p-1)\ge p/(4k)$ eventually.
Above the index threshold in v248 the ratio $(e_y-1)/\max(e_y,p-1)$ is at least $1/(4\sqrt p)$ eventually.
Since $k(p-k)\ge mp/2$, this pays $\gg m\sqrt p\log p$ per image contributing $m/n$ to $h_Iv_I$.

The remaining nonsingletons have $k\ge\sqrt p$.
The chords on $[\sqrt p,p/2]$ and $[p/2,p]$ give $k(\log k-(k-1)\log p/(p-1))\gg m\log p$ for these images.
The entropy of the mixture exceeds the mean component entropy by the mean relative entropy against $\pi$, including $s_p\log(1/\pi_1)$ from singletons.
This controls them when $x_1\le2$.
Otherwise $\Psi(x_1-1)\ge x_1/4$ and $s_p\le x_1/p$.
Both sums in (11) are consequently $O(V(M/(\sqrt p\log p)+p^{-1/2}))=o(V)$.

### Selected centers and the first drop

Away from the first left interval, each image counted by $u_I$ has inertia stabilizer acting by at least $(p-1)/e_y\ge2\sqrt p$ multipliers about $\alpha_y$.
Here inertia acts through all multipliers on the primitive root by its depth and degree.
In v240 the affine commutator gives translations of symmetric difference cost at most four times the original distance.
The normalized nonzero frequency sums of the subgroup are at most $1/2$ by orthogonality and constancy on its cosets.
Thus the mean translated distance for size $k$ is at least $k(1-k/p)$, giving the separation of competing centers used in v243.
The cutoff at both ends is 1-Lipschitz and each of its three entries is at least $m/4$ on the assigned block, also after reflection.
The weight is therefore at least $m/2048$ for these images.
The equivariant selection uses all positive weights, so the sets are invariant even though low ramification at a single place can vary within an orbit.

I checked the localized comparison with both sizes strictly inside the endpoints.
The coefficient after subtraction at a shift is the intersection count minus $l$.
For positive coefficients and comparable truncated sizes the squared difference of adjusted square roots is at most $3(33/32)^2D/(4(511/512))$, where $D$ is the size of the symmetric difference.
Adding at most $D/32$ for the center discrepancy leaves at most $D$.
A ratio at least two allows the product of the square roots alone, and nonpositive coefficients are already dominated.
Across the upper endpoint the interior weight is at most $s(1-s/(b-l))$ for truncated size $s$.
The increments are constant on orbits of ordered pairs and shifts, and each orbit has nonnegative log sum by the nonzero integer product after division by units of total log modulus zero.
At $N=n_{l+1}>0$ the squared residual weights plus integrated cardinality sum to $\sum_{j=l+1}^b n_j$, cancelling the $\log N$ term.
The depth $1/N$, the absolute log moment bound $2p\mu$ for the images and $n_j\log(N/n_j)\le N/e$ give the error $(b-l)N(3+2p\mu)$ of v243 (3), with the empty case immediate.

The centers are distinct nontorsion units with powers in $F_{l+1}\setminus F_b$.
Each set has size at most $N<n$ and measure at most $\mu\omega_I/p$, and its integrated size is between $nh_Iu_I/2048$ and $3mN$.
Positive $u_I$ forces $\omega_I>0$.
Since $\omega_I\le p$, the gain in (6) is at least $(p/\omega_I)^{1/3}$ in units of $M$.
On the upper side, replacing layer deficits by $A_B$ increases the bound and shifting the centers costs at most $3BmN$.
The original error is at most $15mN$ eventually.
Equation (10) pays for both uniformly as $B\to\infty$.

At the first left interval the singleton preimages $S$ map bijectively to $J=F_1\setminus F_2$.
Thus $|S|=nh_Iu_I<n$ and $m(S)=(\mu_1-\mu_2)/p\le\mu\omega_I/p$.
The extra product on distinct pairs in $J$ charges at most $\mathcal B_{0,3}$ by invariance of the complement.
For the subtraction at depth $1/n_1$, the quadratic form on the difference of indicators is at most twice the sum of the forms and the nonnegative remainder on $J$ is bounded by the one on $F_1$.
The diagonal, depth, change of degree term and log radii cost $O(n_1)$ in total since $m(F_1)\le1$.
The identical calculation at depth $1/n$ applies to the nested intersections in the return argument.
Here $A_+(F_1)\ge2n_1$ absorbs the error for shift four and $(B-4)|S|\le(B-4)n_1$ pays for the change of shift with the same uniform comparison.
Applying (6) when $S$ is nonempty now gives the first estimate in (12) on every interval.

### Relative errors and conclusion

For $u_I>0$ off the first left interval, $l+1\gg\sqrt p$ by the lower size bound on the left and reflection on the right.
Thus $\omega_I/p\le1/(l+1)=o(1)$ there.
With $V\le2$, $\sum h_I\le2$ and $\sum E_I\ll V$, summation gives $\sum h_Iu_I=o(1)$ including the singleton term $s_p$.
Equation (11) then gives $V\ll\sum h_I z_I=o(1)$.
Hence $W=o(1)$ and $y_1/p\le W+2/p=o(1)$, completing the maximum bound without assuming it for the first drop.

Use $\Psi(u+v)\le2\Psi(u)+2\Psi(v)$.
The $v_I$ terms cost $o(V)$ and the $u_I$ terms on $E_I>h_I$ cost at most a constant times $(\max_{u_I>0}\omega_I/p)^{1/3}\sum E_I=o(V)$, with zero for empty support.
On the remaining intervals convexity gives cost $O(W/A_0)$ when $\omega_I\ge A_0u_I$.
Otherwise cubing gives $u_I^2\ll A_0/p$ and hence $\Psi(u_I)\ll\sqrt{A_0}\,u_I/\sqrt p$.
Division by $V>0$ gives $1\le C/A_0+o_{A_0}(1)$ with $C$ independent of $A_0$ and $B$.
Choosing $A_0>2C$ before letting $B\to\infty$ yields the contradiction.

For a coprime Laurent numerator the product of its values is a nonzero algebraic integer in the coefficient field since the roots are units.
Each embedding permutes the denominator roots upon extension, so the averaged log modulus of this product is nonnegative by the integer norm.
The arithmetic and geometric mean inequality and the absolute derivative product $\Delta(T)$ give the asserted lower bound $E(T)$ before the additional averaged norm term.
Only the roots of $T$ enter this sum.

### Evidence and limits

I found the local source evidence sufficient for the uses listed in the bindings.
I used Ked07 at modulus one with error exponent two at statement depth, with no effective threshold.
I checked the local deductions from the recorded field and valuation facts and did not re-audit the original source proofs.
For the checked interfaces the mathematical prefixes through one final newline before assessment history match the candidate hashes in [R2101](Yin_R_G2101_v1.md#finding), [R2908](Yin_R_G2908_v1.md#finding), [R2910](Yin_R_G2910_v1.md#finding), [R2911](Yin_R_G2911_v1.md#finding), [R2914](Yin_R_G2914_v1.md#finding), [R2915](Yin_R_G2915_v1.md#finding), [R2917](Yin_R_G2917_v1.md#finding), [R2918](Yin_R_G2918_v1.md#finding), [R2921](Yin_R_G2921_v1.md#finding) and [R2924](Yin_R_G2924_v1.md#finding).
These checks concern C147 v277 and C933 v236, v237, v238, v239, v240, v243, v244, v245 and v247 respectively.
The changed estimates in v248 are covered by the present review.
Optimality concerns the specified prime score.
Integrality of the nonzero discriminant gives $E(T)\le\log n$, which still permits shrinking measure as $n$ grows.
The residue estimate leaves signed cancellation open.
This intermediate review makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v248 origin](../../claims/Yin_C_G0933_v248.md#origin) | I checked which earlier results supply the conventions and the prime score. |
| [Finding](#finding) | [C933 v248 statement](../../claims/Yin_C_G0933_v248.md#statement) | I checked the full product class, uniform coefficient, minimum and averaged absolute residue bound. |
| [Finding](#finding) | [C933 v248 lines](../../claims/Yin_C_G0933_v248.md#lines) | I checked both endpoints, the slope ratio, the uniform implication and the partition inequality. |
| [Finding](#finding) | [C933 v248 tangent](../../claims/Yin_C_G0933_v248.md#tangent) | I checked (5) over its full domain with absolute constants and simultaneous zeros. |
| [Finding](#finding) | [C933 v248 failure](../../claims/Yin_C_G0933_v248.md#failure) | I checked least degree at each fixed shift, returns and selection of a prime on a fixed interval. |
| [Finding](#finding) | [C933 v248 cut](../../claims/Yin_C_G0933_v248.md#cut) | I checked the choice of cut and the gain for the two actual measures. |
| [Finding](#finding) | [C933 v248 layers](../../claims/Yin_C_G0933_v248.md#layers) | I checked (7)–(9), including the scaled tails, multiplicities and first variation. |
| [Finding](#finding) | [C933 v248 transfer](../../claims/Yin_C_G0933_v248.md#transfer) | I checked all local costs in (10)–(12), including the shift, ramification, entropy, centers and first drop. |
| [Finding](#finding) | [C933 v248 conclusion](../../claims/Yin_C_G0933_v248.md#conclusion) | I checked division by positive variation, the order of limits and the residue consequence. |
| [Finding](#finding) | [C147 v277 statement](../../claims/Yin_C_G0147_v277.md#statement) | I checked the definitions of the radial statistic and the coefficient. |
| [Finding](#finding) | [C147 v277 score](../../claims/Yin_C_G0147_v277.md#score) | I checked Theorem 2 for real parameters and arbitrary finite nonnegative prime weights. |
| [Finding](#finding) | [C147 v277 proof](../../claims/Yin_C_G0147_v277.md#proof) | I checked the common finite support bound and prime rescaling. |
| [Finding](#finding) | [C147 v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | I checked the uniform coordinate bound and limiting normalization. |
| [Finding](#finding) | [C147 v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | I checked the limiting value for the sine and linear profiles. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked positivity, layer counts and the entropy mixture. |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered product identity, invariant restrictions and the Vandermonde bound. |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit index and the two depth estimates for fibers of size below the prime. |
| [Finding](#finding) | [C933 v238 limits](../../claims/Yin_C_G0933_v238.md#limits) | I checked the product inequality and the field norm for Laurent numerators. |
| [Finding](#finding) | [C933 v239 statement](../../claims/Yin_C_G0933_v239.md#statement) | I checked the range of the statistic and the full nontorsion normalization. |
| [Finding](#finding) | [C933 v239 returns](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) and the subtraction of nested invariant sets. |
| [Finding](#finding) | [C933 v239 small](../../claims/Yin_C_G0933_v239.md#small) | I checked the denominator in the nonsingleton fraction. |
| [Finding](#finding) | [C933 v239 merge](../../claims/Yin_C_G0933_v239.md#merge) | I checked (7)–(9) allowing common images at different primes. |
| [Finding](#finding) | [C933 v239 intervals](../../claims/Yin_C_G0933_v239.md#intervals) | I used the count and scales on fixed positive prime intervals. |
| [Finding](#finding) | [C933 v239 coefficient](../../claims/Yin_C_G0933_v239.md#coefficient) | I checked the argument from (11) onward with independently established losses. |
| [Finding](#finding) | [C933 v243 statement](../../claims/Yin_C_G0933_v243.md#statement) | I checked (1)–(3) with the actual endpoints, place and measure drop. |
| [Finding](#finding) | [C933 v243 weights](../../claims/Yin_C_G0933_v243.md#weights) | I checked the cutoff at both ends and equivariance. |
| [Finding](#finding) | [C933 v243 local](../../claims/Yin_C_G0933_v243.md#local) | I checked the pair coefficients and the invariant products after subtraction. |
| [Finding](#finding) | [C933 v243 kernel](../../claims/Yin_C_G0933_v243.md#kernel) | I checked the width error in (3) and the cancellation of the degree logarithm. |
| [Finding](#finding) | [C933 v244 statement](../../claims/Yin_C_G0933_v244.md#statement) | I checked the drop intervals, reflected endpoints and numerical hypotheses. |
| [Finding](#finding) | [C933 v244 intervals](../../claims/Yin_C_G0933_v244.md#intervals) | I checked both sequence bounds and the overlap of the enlarged ranges. |
| [Finding](#finding) | [C933 v244 exclusion](../../claims/Yin_C_G0933_v244.md#exclusion) | I checked the summation with the new variation bound and a fixed threshold. |
| [Finding](#finding) | [C933 v245 statement](../../claims/Yin_C_G0933_v245.md#statement) | I checked the product conventions and the range of the measure function. |
| [Finding](#finding) | [C933 v245 parameters](../../claims/Yin_C_G0933_v245.md#parameters) | I checked (4) and additivity under a general shift. |
| [Finding](#finding) | [C933 v245 intervals](../../claims/Yin_C_G0933_v245.md#intervals) | I checked (6) and the charging of ordered size pairs in (7). |
| [Finding](#finding) | [C933 v245 indices](../../claims/Yin_C_G0933_v245.md#indices) | I checked the arithmetic and entropy bounds in (8)–(10) with the new error estimate. |
| [Finding](#finding) | [C933 v245 centers](../../claims/Yin_C_G0933_v245.md#centers) | I checked the integrated cardinality and the measure gain off the first left interval. |
| [Finding](#finding) | [C933 v245 singleton](../../claims/Yin_C_G0933_v245.md#singleton) | I checked (12) and the change from the fixed shift to the growing shift. |
| [Finding](#finding) | [C933 v245 conclusion](../../claims/Yin_C_G0933_v245.md#conclusion) | I identified the numerical inputs needed for the contradiction with a different mean score. |
| [Finding](#finding) | [C933 v247 statement](../../claims/Yin_C_G0933_v247.md#statement) | I checked the cut hypotheses and both conclusions of (2). |
| [Finding](#finding) | [C933 v247 kernel](../../claims/Yin_C_G0933_v247.md#kernel) | I checked the common depth for the two sets in each pairing. |
| [Finding](#finding) | [C933 v247 layers](../../claims/Yin_C_G0933_v247.md#layers) | I checked minimization against reciprocal weights and the cross resultant. |
| [Finding](#finding) | [C933 v247 scale](../../claims/Yin_C_G0933_v247.md#scale) | I checked the scale and the count with exponents one eighth and one quarter. |
| [Finding](#finding) | [C933 v236 radii](../../claims/Yin_C_G0933_v236.md#radii) | I checked the damped kernel and the weighted radial inequality. |
| [Finding](#finding) | [C933 v236 weights](../../claims/Yin_C_G0933_v236.md#weights) | I checked the uniform bounds for the three prime sums. |
| [Finding](#finding) | [C933 v236 error](../../claims/Yin_C_G0933_v236.md#error) | I checked the smoothing, base and layer costs at nontorsion fraction one. |
| [Finding](#finding) | [C933 v237 returns](../../claims/Yin_C_G0933_v237.md#returns) | I checked the congruence and the resultant for a singleton orbit in (3). |
| [Finding](#finding) | [C933 v240 translation](../../claims/Yin_C_G0933_v240.md#translation) | I checked the separation estimate for distinct centers. |
| [Finding](#finding) | [C933 v240 choice](../../claims/Yin_C_G0933_v240.md#choice) | I checked uniqueness of the positive center under the modified cutoff. |
| [Finding](#finding) | [C933 v240 fibers](../../claims/Yin_C_G0933_v240.md#fibers) | I checked the multiplier subgroup and the choice of a unit origin. |
| [Finding](#finding) | [C933 v240 products](../../claims/Yin_C_G0933_v240.md#products) | I checked the orbit sums for real coefficient increases. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of the v1 preprint for the monic total logarithmic measure. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the recorded discriminant formula and (33) from Section 9 of the v2 preprint. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I used Section 2 of the v1 preprint for evaluation of a monic resultant. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used Theorem 4 on page 3 of the Spring 2007 lecture for the count at modulus one. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Theorem 5.10 on pages 83–84 of the Kea Books edition for primitive roots over the rationals. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I used the 15 October 2026 records of Stacks tags 09EC, 09ED and 09E8 for inertia and the restricted value group. |
