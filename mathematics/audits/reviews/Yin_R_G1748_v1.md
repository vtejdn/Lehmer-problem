---
author: Yin
---

# Independent review of the three auxiliary estimates in G0917 v157

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1), (2) and (3) at their stated scopes.**
I found no mathematical gap or unresolved proof premise in the [fixed candidate](../../claims/Yin_C_G0917_v157.md#statement), including the proposed exponent in (3).
This finding makes no adoption decision.

At 2026-12-13T11:51 UTC I reviewed the file with SHA-256 `D983428F18608A9633E1D22F5942F5FBF962226C41B82C81774FA050627A5271` for Yin, the human record author.
I worked as a separate reviewing agent outside proof development, with the fixed text, the review brief, local rules and relevant mathematical inputs, without proposer discussion.
I checked the arguments and the premises of the cited calculations directly before comparing prior project findings.
I used the existing source inspections for attribution and comparison at the scopes below.

### Weighted power sums

Take the maximum of the ratio in (1), with the constant omitted, over each admissible window.
The denominator is positive.
Failure of a common positive lower bound gives data and windows with these maxima tending to zero.
Here \(m\) counts integers, and \(J<m\) gives no windows.
For fixed \(m,\delta,J\) only finitely many \(r\) and windows are possible, so one subsequence fixes both.
A further common subsequence suffices for all the indicated limits by compactness of the extended nonnegative line and the unit circle in a finite product.
This requires no compact range for the original weights or radii.

Write \(B(k)=\sum_i b_i(k)\).
The limiting shares sum to one.
Finite positive limiting radius ratios define equivalence classes by multiplication, and the zero and infinite ratios order distinct classes.
If \(j\) is present at \(k\), then \(b_i(k)/b_j(k)\le B(k)/b_j(k)=O(1)\).
For \(i\) in a lower class, multiplication by \(|z_i/z_j|\to0\) gives \(b_i(k+1)/b_j(k+1)\to0\), hence zero share at \(k+1\).
Thus \(l_k\le h_k\le l_{k+1}\) and \(\sum_k(h_k-l_k)\le s-1\).
There are at most \(s-1\) mixed orders, and two orders occupied by the same class alone force the same occupancy throughout the intervening interval.
If every such block were shorter than its class size, there would be at most \(s-1+\sum_j(r_j-1)=r-1<m\) orders.

In a qualifying block choose \(i_0\) present at one order \(k_0\).
For each label in its class,
\[
 \frac{|w_i|}{|w_{i_0}|}
 =\frac{b_i(k_0)}{b_{i_0}(k_0)}
  \left|\frac{z_{i_0}}{z_i}\right|^{k_0}
\]
has a finite limit, possibly zero.
Consequently the class mass divided by \(b_{i_0}(k)\) is bounded at every order of the block.
Its share of \(B(k)\) tends to one, so \(B(k)/b_{i_0}(k)\) stays bounded and the entire outside mass on the reference scale tends to zero.
This justifies taking the limit of the complex sums on that scale even when different classes exchange dominance elsewhere.

The bases \(\lim z_i/|z_{i_0}|\) in the class are finite and nonzero.
The coefficients \(\lim w_i/|w_{i_0}|\) satisfy the closed sector inequality, with modulus one for the reference coefficient.
After merging coincident bases the reference group has real part at least \(\delta\), including for exact repetitions or collisions only in the limit.
For \(q\le r_j\) distinct merged bases \(x_a\), the first \(q\) vanishing equations starting at \(K\) have determinant
\[
 \prod_a x_a^K\prod_{a<b}(x_b-x_a)\ne0.
\]
They force every coefficient to vanish, a contradiction also for \(q=1\).

The constant is existential and the chosen order can depend on the data and window.
At \(\delta=0\) the coefficients \(\mathrm i,-\mathrm i\) at the same node would cancel identically.
Even with unit coefficients and \(m=r=2\), the nodes \(1,\exp(\pi\mathrm i/K)\) give ratios \(0,\sin(\pi/(2K))\) at \(K,K+1\), precluding uniformity in \(J\).

### Discrete variance

Each finite list has positive normalizing sum at every real \(t\).
Differentiating gives \(p_i'=(a_i-A)p_i\) and \(A'=\sum_i p_i a_i^2-A^2=V\).
The moving-center term in \(V'\) is \(-2A'\sum_i p_i(a_i-A)=0\).
The remaining third centered moment has absolute value at most \(V\) since \(|a_i-A|\le1\).
Thus \(e^t V(t)\) is nondecreasing, including when all depths coincide.

Put \(u=\min(1,b)\).
For \(0\le x\le u\), \(V(t_n+x)\ge e^{-x}V(t_n)\ge V(t_n)/e\).
The cells have disjoint interiors even at equality in the spacing condition.
Integrating gives
\[
 \frac{u}{e}\sum_n V(t_n)
 \le\int_{\bigcup_n[t_n,t_n+u]} V(t)\,dt\le1
\]
by monotonicity and the range of \(A\).
This works in any sample order, including negative times and the empty sample, with no bound on multiplicities or weight ratios.
The weights and depths are fixed across the samples of each tilt.
The differentiation in [v124](../../claims/Yin_C_G0917_v124.md#variation) uses \(t=Tx\), as also checked in [R1721](Yin_R_G1721_v1.md#finding).
Its particular grid and cell comparison are unnecessary here.

### Residue classes and repeated differencing

The integers \(l\) with \(a+dl\) in the interval form a consecutive block of size at most \(R\).
The chain rule gives \(Q^{(k)}=d^k P^{(k)}(a+dl)\), with constant sign by continuity and the positive lower bound.
For every indicated positive integer modulus and every representative,
\[
 \frac{97k}{300}\le b'\le\frac{2k}{3},
 \qquad
 \frac{97k/300-1}{k-2}\le\theta\le\frac{2k/3-1}{k-2}.
\]
The lower endpoint increases from \(47/200\) at \(k=6\) and the upper decreases from \(3/4\).
In particular \(1/5\le\theta\le4/5\), \(\rho<\theta\) and \(R^\theta/2\le D\le R\) for large \(R\).

With zero extension, summing \(\sum_{j=0}^{D-1}u_{l+j}\) over all \(l\) gives exactly \(D\sum_l u_l\).
Cauchy–Schwarz on at most \(2R\) positions and expansion give
\[
 \frac{|\sum_l u_l|^2}{R^2}
 \le \frac{2}{D}+\frac{4}{RD^2}
 \sum_{h=1}^{D-1}(D-h)\left|\sum_l u_{l+h}\overline{u_l}\right|.
\]
This proves (4) even for support shorter than \(D\).
The [C927 v4 calculation](../../claims/Yin_C_G0927_v4.md#differences) averages a fixed number of shifts on a fixed summation window.
Here zero extension avoids any boundary loss for growing \(D\).
At each stage the diagonal and all \(h<R^{\theta-\rho}\) together cost \(O(D^{-1}+R^{\theta-\rho}/D)=O(R^{-\rho})\) in the normalized square.

Set \(p=k-2\) and \(\Delta_h Q(x)=Q(x+h)-Q(x)\).
After each correlation the support is the interval where all subset shifts belong to the initial block.
All steps are positive, so it suffices to keep both \(x\) and \(x+\sum h_i\) in the original transformed interval.
This also keeps every intermediate point of the integration box in the real domain.
For retained steps the final phase \(F=\Delta_{h_p}\cdots\Delta_{h_1}Q\) satisfies
\[
 F''(x)=\int_{\prod_i[0,h_i]}Q^{(k)}(x+t_1+\cdots+t_p)\,dt_1\cdots dt_p.
\]
There is no sign cancellation or factorial loss.
With \(\mu=\lambda'\prod_i h_i\), we have \(\mu/C\le |F''|\le C\mu\) and
\[
 R^{-1-p\rho}\le\mu\le R^{-1}
\]
because \(p\theta=b'-1\).
The same \(\mu\) works throughout each individual interval.

For the [v134 estimate](../../claims/Yin_C_G0917_v134.md#cancellation), conjugate if necessary to take \(F''>0\).
On \(N\le R\) successive integers the increments \(v_l=F(l+1)-F(l)\) have spacings in \([\mu/C,C\mu]\) by integration over a unit square.
This needs no monotonicity of \(F''\).
Only \(O_C(1+N\mu)\) integers lie at distance at most one from the range of the increments, each accounting for \(O_C(\mu^{-1/2})\) increments within \(\sqrt\mu\).
The remaining increments split into \(O_C(1+N\mu)\) runs between consecutive integers.
On each run \(1/(\mathrm e(v)-1)\) has supremum and total variation \(O(\mu^{-1/2})\), since the derivative is bounded by a constant times the inverse squared distance to the integers.
Telescoping the phase differences by summation by parts, with at most one final term left over, costs \(O_C(N\sqrt\mu+\mu^{-1/2})\) in total.
An empty sum is zero and a singleton satisfies the bound trivially.
Thus even on shortened intervals the sum divided by \(R\) is
\[
 O_C\!\left(R^{-1/2}+R^{-1/2+p\rho/2}\right)
 =O_C(R^{-2/5}),
\]
since \(p\rho<1/10\).

Let \(M_j\) be the largest absolute sum divided by \(R\) after \(j\) retained steps, taking zero for an empty family.
Then \(M_p\ll_C R^{-2/5}\) and \(M_j^2\ll R^{-\rho}+M_{j+1}\) for \(j<p\).
Starting with \(2/5>\rho\) and taking \(p\) successive square roots gives \(M_0\ll_{k,C}R^{-\rho/2^p}\).
This verifies \(\epsilon_k=1/(10k\,2^{k-2})\) uniformly in the interval, residue, modulus, scale and phase under the given bounds.
The normalization is by \(R\) throughout, with no assertion of a relative saving on every short block or uniform exponent for unbounded \(k\).

### Source completeness and scope

The [MV25 inspection](../literature/MV25/Yin_U001.md#mv25-u001) confirms the comparison on printed p. 350.
Theorem K.3 normalizes the largest radius to one and takes the minimum modulus of partial coefficient sums in descending modulus order.
Corollary K.4 restores the largest radius raised to the selected power by rescaling.
The partial sum factor can be small relative to the weighted mass in (1), even for positive weights and equal radii with a small first weight.
The comparison supplies no premise for (1).

For attribution I used the inspection of [Tao08b, Lemma 1, (3) and proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/) in [R1519](Yin_R_G1519_v1.md#finding) for consecutive shifts.
The [v18 calculation](../../claims/Yin_C_G0917_v18.md#curvature) identifies [Graham and Kolesnik, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8).
I compared [R1501](Yin_R_G1501_v1.md#finding), [R1502](Yin_R_G1502_v1.md#finding) and [R1730](Yin_R_G1730_v1.md#finding) for that identification and the increment argument.
Here the real twice continuously differentiable phase has lower scale \(\mu/C\) and ratio bound \(C^2\).
The fixed-scale proof above covers that ratio directly without v134's preliminary dyadic partition or v18's short increment range.
I found no outstanding source issue at these uses.
I did not re-audit the original works or rely on any earlier verdict for the new estimates.

The [v150 restriction](../../claims/Yin_C_G0917_v150.md#statement) bounds the number of retained labels.
Replacing it by an arc hypothesis is motivation.
In particular (2) bounds the number of samples with variance above any threshold \(\eta>0\) by \(e/(\eta\min(1,b))\) for each tilt, so finitely many such exceptional counts can be added.
Applying this to actual groups and verifying sector and derivative bounds for a progression require separate arguments.
This review covers neither a downstream application nor completion of the [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v157 statement](../../claims/Yin_C_G0917_v157.md#statement) | All three estimates, data, quantifiers, normalizations and dependence of constants. |
| [Finding](#finding) | [v157 power sums](../../claims/Yin_C_G0917_v157.md#powers) | Whole proof of (1), including simultaneous limits, class count, reference scale, collisions and shifted determinant. |
| [Finding](#finding) | [v157 variance](../../claims/Yin_C_G0917_v157.md#variance) | Whole proof of (2) for arbitrary positive masses and separated real samples. |
| [Finding](#finding) | [v157 differences](../../claims/Yin_C_G0917_v157.md#differences) | Whole proof of (3) and (4), all residue and step ranges, real domains, terminal estimate and exponent. |
| [Finding](#finding) | [v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Differentiation of tilted masses and their mean only. |
| [Finding](#finding) | [C927 v4 shifts](../../claims/Yin_C_G0927_v4.md#differences) | Shift averaging and correlation expansion only, with the finite support version checked in (4). |
| [Finding](#finding) | [v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | Second derivative estimate on one interval, including the fixed-ratio extension and endpoint costs. |
| [Finding](#finding) | [v18 curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Increment method and second derivative attribution only. |
| [Finding](#finding) | [MV25 comparison](../literature/MV25/Yin_U001.md#mv25-u001) | K.3 normalization and K.4 rescaling at statement scope only. |
| [Finding](#finding) | [v150 context](../../claims/Yin_C_G0917_v150.md#statement) | Bounded retained label hypothesis only. |
