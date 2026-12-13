---
author: Yin
---

# Independent whole-proof review of the window average in C0917 v117

<a id="finding"></a>
## Finding on the lower bounds and sufficient tests

**I recommend acceptance of (1)–(7) and the three sufficient tests at their stated scopes.**
I found no mathematical gap, incorrect constant or unresolved necessary premise.
The common correction can vary with the input.
The quadratic bound permits a growing number of distinct deletions, while the finite interpolation bound holds uniformly for each ordered pair of distinct window primes.
None of the tests supplies its own upper bound.
This finding makes no Claim or Task decision.

At 2026-12-13T09:25 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed assignment without proposer discussion, defense or a prior verdict.
I checked the entire [working candidate](../../claims/Yin_C_G0917_v117.md#statement), lines 1–187, 10,732 bytes, SHA-256 `7ED476AFC1E26368B276B5C2B51D7FB7EE7A1AD7AFD06B611AB1C66EC075655F`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The hash identifies the candidate separately from that base.
I formed my findings from the text, rules, mathematical dependencies and source evidence before consulting the earlier project findings identified below.

### Common coefficients and linked corrections, lines 7–86

The comparison with [C909 v3](../../claims/Yin_C_G0909_v3.md#spectrum) concerns counting each sampled frequency once per distinct prime divisor in the window.
Its norm hypothesis, prime range and concentration conclusion play no role here.
For v117 the primes are in the half-open interval \((Y,2Y]\), and the prime estimate below ensures \(k\to\infty\).

In [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) one can first cancel common factors and normalize the order-one factor to \(1-z\).
Inverting the factorization of \(1-z^i\) by exact orders gives a finite integral list and the constant term fixes the sign.
The formal identity
\[
 -[z^n]\log(A_0/B_0)=(Ja)_n
\]
also follows by factoring the original products into linear factors and summing their signed power coefficients divided by \(n\).
There are \(\deg A_0+\deg B_0\) such terms before cancellation, including repetitions, even for equal products.
The other \(d\) terms come from the full reflected list, each with modulus at most \(1/n\).
Thus \(|y_n|\le D/n\), including empty corrections, and the finite product defining \(u\) preserves square summability since each \(D_l\) is an isometry on \(\ell^2\).
This gives finiteness for each input with no size restriction on the correction.

For \(l\mid pn\), the part with \(p\mid l\) is indexed by \(l=ph\) with \(h\mid n\).
The remaining \(l\) are precisely the divisors of \(n\) prime to \(p\).
Subtracting \(Ja/p\) therefore leaves \(J a^{(p)}-D_p J a^{(p)}/p\), since the second term removes exactly the harmonics divisible by \(p\).
This works at every \(p\)-valuation of \(n\).
For \(C(z)=\prod_i(1-z^i)^{a_{pi}}\), the correction is
\[
 -\frac1p[z^n]\log\!\left(\frac{C(z)^p}{C(z^p)}\right).
\]
Splitting the signs produces admissible products for v116 with no degree bound required.
The trace contribution is \(s_{pn}/(pn)-s_n/(pn)\), confirming both the sign and the full division by \(p\) in (4).

The identity \(T_pD_p=I\) gives \(T_pK_p y=x_p\).
For each prime \(l\ne p\), \(l\mid pn\) if and only if \(l\mid n\), so \(D_l\) commutes with \(T_p\).
On applying \(R_S\), factors indexed by \(S\) reduce to the identity because \(R_SD_q=0\) for \(q\in S\).
All remaining dilations commute with the projection.
Writing \(\mathcal B=\mathcal P\setminus(S\cup\{p\})\) proves \(R_ST_pu=K_{\mathcal B}R_Sx_p\).
Insertion by \(D_p\) reads the original coefficient at \(n=pm\) and imposes the exclusions on \(m\), equivalently on \(n\) since \(p\notin S\).
Thus (5) keeps every positive \(p\)-valuation and prescribes the discarded entries as zeros.

### Uniform operator bounds and exact changes of cutoff, lines 88–98 and 121–126

For the test at \(m\ge l\), put \(b=\lfloor m/l\rfloor\).
Lift an interpolating measure at \(b\) uniformly over the \(l\)-th roots and scale it by \(lb/m\le1\).
The coefficient at \(lj\le m\) becomes \((lj/m)w_j\) and all nonmultiples vanish.
For \(m<l\) the zero measure works.
Conversely the pushforward by \(z\mapsto z^l\) of any feasible measure for \(D_lw\) at \(lj\) has at \(i\le j\) the prescribed \((i/j)w_i\).
Taking the separate infima and maxima proves
\[
 W_N(D_lw)=W_{\lfloor N/l\rfloor}(w)\qquad(N\ge l).
\]
No common interpolant or attainment is assumed.
For real \(T\ge l\), \(B_T(D_lw)=B_{T/l}(w)\), with zero below \(l\).
Since \(B_t(w)=(\lfloor t\rfloor/t)B_{\lfloor t\rfloor}(w)\) for \(t\ge1\), this gives contraction for \(A_H^{1/2}\) and equality for \(A_\infty\).

The geometric inverses are finite on each prefix and consistent under restriction.
On either norm their product and the forward product cost at most
\[
 Q_{\mathcal P}=\prod_{l\in\mathcal P}(1-1/l)^{-1}
 \le\exp\!\left(\sum_{Y<l\le2Y,\ l\ {\rm prime}}\frac1{l-1}\right)
 \le \exp\!\left(\frac{\lfloor2Y\rfloor-\lfloor Y\rfloor}{\lfloor Y\rfloor}\right)
 \le e^2\qquad(Y\ge1).
\]
Here \(1+1/l\le(1-1/l)^{-1}\) and \(-\log(1-1/l)\le1/(l-1)\).
Taking suprema of the prefix inequalities proves (6) at infinite horizon as well.
Transfer from \(R_Sx_p\) to \(R_ST_pu\) thus retains at least \(e^{-2}\) of the interpolation lower bound and \(e^{-4}\) of the quadratic lower bound.

### Projected estimates used from v116

I checked [v116](../../claims/Yin_C_G0917_v116.md#statement), lines 1–267, SHA-256 `8C61C5AADA70C8F174A03CBC2ACE394A7E798BDEF55B44288613E6285D658575`, including its proofs, before comparing the matching [R1705 finding](Yin_R_G1705_v1.md#finding).
Its independent coverage applies to this exact text.
The supplied v116 text has no selected assessment.
A decision using v117 should identify v116 (2), (3) and (8) at the scopes below.
Their mathematical support is present independently of a later selection.

* With \(c=a^{(p)}\), the formal Euler recursion gives integral \(f_i\) for \(F_1\).
  In \(t_{pn}-t_n\) for the unreflected traces \(t_j=\sum_{i\mid j}i f_i\), the surviving divisors of \(pn\) contain its full \(p\)-part.
  Division by \(pn\) yields \(K_pJ(f_{p\cdot})\).
  Reflection replaces an exterior \(\beta\) by \(1/\bar\beta\) and commutes with powering.
  Thus in v116 notation \(X=R_Sx_p\) and \(X+\rho=K_{S\cup\{p\}}Je\) with the signed integral list \(e=R_S(f_{p\cdot}+c)\).
  At a deleted index the surviving cofactor still carries a deleted prime, proving the zero there.
  Rotations of a different conjugate's \(p\)-th power cannot yield the chosen maximal base, since clearing the root of unity would contradict preservation of degree at that power.
  The coefficient of this base in \(n\rho_n\) is \(p^{-1}\prod_{q\in S}(1-1/q)>0\).
  The resulting interior pole forces unbounded \(\rho\) for each input.
  Bounded octave mass of \(e\) would bound \(X+\rho\) by summing \(1/l\) against the octave masses over \(2^j\le l<2^{j+1}\), impossible since \(X\) is bounded.
  Neither crossing needs a uniform residue estimate.

* Put \(L=2^{|S|}\), \(\delta=L(p+1)\mu\).
  Expanding the rotation differences counts \(L\) copies before cancellation, with unweighted depth \(\delta\) using the total measure.
  For the multiplier \(D\) of v116 (6), the factors with \(m u_i\ge1\) give \(\|D-1\|_2^2\le(e^2-1)\delta\) for \(\delta<1\).
  After multiplication by \(D\) clears the poles, the weighted sum of their logarithmic derivatives divided by \(m\) costs at most \(e^\delta\#\{i:m u_i\ge1\}/m\le e\delta\) by the unit integrals of the Poisson kernels.
  For \(m u_i<1\), the two modulations at \(\pm m\) give \(e^{nv}+e^{-nv}\) after scaling by \(e^{mv}\) for \(0\le v\le u_i,\ 1\le n\le m\).
  Integration costs at most \(2e\sum_i u_i\) before the derivative cutoff.
  Its compact symbol has derivative of bounded variation, so the kernel has uniformly bounded integral by two differences.
  This proves the \(O(\delta)\) estimate even for complex rotations.

* For the interpolation bound only \(|S|=1\) is needed.
  With \(V_0=\delta^{-1/2}\) and \(1+W_\infty(X)\le V_0\), take the first octave of mass exceeding \(V_0\), ending at \(M\).
  Otherwise the required divergence is already available.
  The earlier columns have norm \(O(V_0)\) after weighting by \(n/m\) through \(m\le M\), by the \(O(\sqrt{i/T})\) bound on the column at \(i\) in octave \(I_T\) and two geometric sums.
  The analytic extension of v105 (3) costs \(O(W_\infty(X))\) by summing the separate measures with factors \(\lfloor m2^{-j}\rfloor/m\).
  Rotation differences cost at most two.
  At \(M\) the last coefficient of v116 (7) isolates \(h_\omega(M)e_M\) up to \(O(V_0)\), since \(D(0)=1\) and the earlier part pairs with \(D\) of bounded quadratic norm.
  The crossing forces \(e_M\ne0\), hence \(\mathbb E h_\omega(M)=1\) and \(|e_M|\ll V_0\).
  Undoing multiplication costs \(O(\sqrt\delta V_0)=O(1)\).
  Averaging preserves \(X+\rho\), and inversion gives \(W_M(Je)\ll1+W_\infty(X)\).
  The largest octave mass is comparable to \(V_0\), so v109 (1) applies with logarithmic argument \(\tfrac12\log(1/\delta)+O(1)\).
  Its rate divided by \(\Psi(\log(1/\delta))\) tends to \(2^{-1/10}\).

* For the energy estimate the chosen rotations can depend on the retained index \(m\).
  The normalized chord at two is one and at odd \(q\) is \(\cos(\pi/(2q))\), with product bounded below since the deficits sum absolutely and each factor is positive.
  Thus the factor \(L\) on earlier entries cancels on division by \(|h_\omega(m)|\gg L\).
  At deleted indices the left side in v116 (9) vanishes.
  Up to the first \(H\) with \(B_H(\rho)\ge K=\delta^{-1+\eta}\), the earlier squared sum in (9) is bounded by \(K\).
  Hence \(\max_{n\le H}|\rho_n|\ll\delta^{\eta/2}\) and the overshoot is \(O(\delta^\eta)\).
  If \(A_H(X)\le K\), inversion gives \(A_H(Je)\ll_{Q_0}K\) and v88 (1) gives mass \(O_{\eta,Q_0}(K^{1+\eta/8})\) on each octave through \(H\).
  The column at \(i\) pairs with \(\rho\) at cost at most \((i/H)\lfloor H/i\rfloor\max_{n\le H}|\rho_n|\), and has squared norm at most \((i/H)(1+\log(H/i))\).
  Deleting harmonics only lowers these absolute upper bounds.
  Splitting at \(\lceil4\log_2 K\rceil\) octaves gives relative correlation error
  \[
    O_{\eta,Q_0}\!\left((1+\log K)\delta^{\eta(3+\eta)/8}
       +K^{-3/2+\eta/8}\sqrt{1+\log K}\right)=o_{\eta,Q_0}(1).
  \]
  Expanding \(B_H(X)\) gives the claimed lower bound, and \(A_H(X)>K\) suffices directly.
  There is no dependence on the number of primes beyond \(\delta,Q_0\), or on the size of \(H\) or the correction.

### Original degree and pair bounds, lines 100–126

For \(S=\{q\}\) with \(p\ne q\), a term \(\pm\lambda^n/n\) of \(y\) gives \(\pm((\lambda^p)^n-\lambda^n)/(pn)\) in \(x_p\).
Deleting multiples of \(q\) subtracts the average over the \(q\) rotations, of total absolute weight at most that of the initial list.
Consequently \(R_qx_p\) has weight at most \(4D/p\).
Even if splitting \(a^{(p)}\) gives a different degree, this representation uses the original presentation.

Write \(t=\log(1/(Y\mu))\).
Here \(2Y\mu\le\delta=2(p+1)\mu\le6Y\mu\), so \(\Psi(\log(1/\delta))/\Psi(t)\to1\) uniformly as \(t\to\infty\).
Use the infinite-horizon consequence of v116 (2) with its cutoff factor fixed at one.
For any \(|\lambda|\le1\) the density \(m^{-1}\sum_{n=1}^m\lambda^n z^n\) has \(L^1\) norm at most \(m^{-1/2}\) by orthogonality on probability arclength.
Thus \(4D/p\ge W_\infty(R_qx_p)\gg\Psi(t)\to\infty\) uniformly.
For each fixed \(c_0>0\), \(N=\lceil c_0D\rceil\) eventually satisfies \(N\ge p\) and \(H=\lfloor N/p\rfloor\ge c_0D/(2p)\).

In v116 (8) the low frequencies for \(m>H\) use the measure at \(H\) with symbol \((H/m)\chi(n/H)\).
For the rest the smooth positive bands at \(2^jH\) after division by \(n\) cost \(O(1/(2^jH))\) each.
Rotation and Poisson convolution preserve the bound for all \(\lambda\), including pure rotation at modulus one, and the derivative cutoff costs a bounded factor.
This [tail argument of v106](../../claims/Yin_C_G0917_v106.md#application) gives
\[
 W_\infty(R_qx_p)\ll W_H(R_qx_p)+4D/(pH),\qquad 4D/(pH)\le 8/c_0 .
\]
The bounded loss is absorbed by the divergent rate.
Applying (5), (6) and the exact dilation formula gives the first bound of (3).
For the second, v116 (3) with \(Q_0=e^2\) gives \(A_\infty(R_qx_p)\ge(1-o_\eta(1))(6Y\mu)^{-1+\eta}\).
The quadratic transfer and dilation preserve this lower bound up to the absolute factor above.
This use requires the full list and supplies no assertion at the finite \(N\) for the quadratic norm.

### Averaging, lines 128–157

For a fixed \(n\), the probability that \(p\mid n\) and all \(q_i\nmid n\) is exactly \(\theta_n(1-\theta_n)^r\) under independent uniform sampling with replacement.
The same \(u\) is used for every tuple, so summing the nonnegative expectations gives (7).
Conditional on \(p\), the probability that none of the \(q_i\) equals \(p\) is \((1-1/k)^r\ge1-r/k\ge1/2\), including \(r=k/2\) when integral.
Every other tuple has zero list.
When no \(q_i\) equals \(p\), repetitions among the \(q_i\) leave a set of size \(1\le s\le r\).
Each distinct \(q_i\) is deleted once, \(Q\le e^2\), and \(\delta=2^s(p+1)\mu\le3\cdot2^rY\mu\).
These upper bounds permit the same smallness threshold for every tuple at fixed \(\eta\).

For all sufficiently small \(2^rY\mu\), take the factor \(1-o_{\eta,Q_0}(1)\) in v116 (3) at least \(1/2\).
Since \(n/T\le1\) on the prefix and \(-1+\eta<0\), the surviving tuples satisfy
\[
 \|Z\|_2^2\ge A_\infty(Z)\ge
 \tfrac12 e^{-4}3^{-1+\eta}(2^rY\mu)^{-1+\eta}.
\]
Thus (2) holds, for example with constant \(e^{-4}3^{-1+\eta}/4\) beyond that threshold.
This uses a lower bound for each list before averaging and never moves a supremum through an expectation.
At \(r=1\) the \(k^2\) ordered choices include the zero diagonal, giving \(v(n)(k-v(n))/k^2\).
Both endpoint weights vanish for every allowed \(r\).

### Unrestricted implication and the concrete test, lines 159–187

If the unrestricted gap fails, take polynomials \(F\) with positive total logarithmic measures tending to zero.
Eventually \(M(F)<2\).
After removing zero roots, the absolute content of \(F\) and the moduli of the leading and constant coefficients of its primitive irreducible factors are positive integers bounded by \(M(F)\), hence all one.
Constants and monomials alone then have zero logarithmic measure.
Some factor has positive measure at most \(m(F)\) by additivity and nonnegativity, giving a nontorsion unit.
For a power lowering degree, put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^a)\), \(e=[K:L]>1\), \(\gamma=N_{K/L}\alpha\), \(f=[L:\mathbb Q(\gamma)]\).
Every embedding of \(L\) has \(e\) extensions with equal absolute values on \(\alpha\).
Multiplying the root contributions gives \(M(\alpha)=M(\gamma)^f\), and the norm is a unit of degree \(d/(ef)<d\).
Iteration terminates with all positive powers preserving degree and \(0<\mu\le m(F)\).
This is an existence reduction and requires no reciprocity or preservation of the original polynomial.

It suffices to obtain one test on a subsequence of every such shrinking family.
For fixed \(0<\eta<1\), the first test would force \(E_r(u)(2^rY\mu)^{1-\eta}\to0\), contrary to (2).
The second would force the selected pair's \(A_\infty\) times \((Y\mu)^{1-\eta}\) to tend to zero, contrary to (3).
The window, common correction, allowed \(r\) and selected pair may vary with the input, with \(c_0>0\) fixed for the third test.
For the third test, averaging rotations of an interpolating measure projects onto multiples of the prime with cost at most one at each cutoff.
The complement has cost at most two.
The product kills \(g\) on the tested prefix, hence the selected list has \(W_N\) at most \(2W_N(u-g)\), regardless of the other entries of \(g\).
Even bounded error suffices since \(\Psi(t)\to\infty\).
These implications establish sufficiency only.

I checked [Ked07, Spring 2007, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) directly on [printed page 3](../../literature/pdf/Ked07.pdf#page=3).
At modulus and residue one, with \(A=3\) and auxiliary parameter one, subtraction gives
\[
 k=\int_Y^{2Y}\frac{dx}{\log x}+O(Y/\log^3Y)\sim Y/\log Y .
\]
The count excludes the lower endpoint and includes the upper one.
At \(Y=\mu^{-1/2}\), \(r=\lfloor\frac14\log_2(1/\mu)\rfloor\) grows like a constant times \(\log Y\), hence eventually \(1\le r\le k/2\).
The floor gives \(\mu^{1/4}/2<2^rY\mu\le\mu^{1/4}\), proving the stated exponent \(-(1-\eta)/4\).
For \(\theta_n\ge\sigma\) the weight is at most \((1-\sigma)^r\).
There is no uniform bound here for the corresponding unweighted mass or a sufficient upper estimate for the remaining sum.

### Dependency evidence, source completeness and limits

I found adequate identification and support for the mathematical inputs used here.
I accept the modulus-one prime count at statement and application scope.
I used [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) for the total root-product convention, without any normalized height assertion.
The Fourier calculation for one polynomial density uses only orthogonality of its finitely many monomials.
I found no circular dependence on v117 or on an unrestricted gap.

For the two integer estimates underlying v116 I checked the arguments at the required scopes and used the existing independent coverage of their earlier inputs.

* [v109 (1)](../../claims/Yin_C_G0917_v109.md#statement) is uniform in the prefix length and signed list.
  In its notation \(X=L^{1/10}\), the wide band costs \(O(X^3/(\log L)^2)\) while the initial dimension is \(O(X^3)\).
  The logarithmic covering cost \(O(X^6\log(2L)+X^{10}/(\log L)^3)\) is \(o(L)\).
  The final fixed band would require \(X/\log L\ll X/(\log L)^2\).
  The auxiliary prime exclusions in this argument impose no exclusions on the window of v117.
  I used [R1691](Yin_R_G1691_v1.md#finding) for the unchanged supporting estimates, including its [source qualifications](Yin_R_G1691_v1.md#source-completeness-and-prior-evidence) on one-sided damping and [Sanders v5](../literature/San20/Yin_U001.md#local-regularity).
  In particular the corrected spectral threshold and the translated restriction remain part of that evidence.
* [v88 (1)](../../claims/Yin_C_G0917_v88.md#statement) applies to the zero extension of the signed prefix, which leaves \(Je\) unchanged through \(H\).
  The smooth parts separate distinct occupied targets, and reduced fractions separate the tests for one target.
  The resulting subpower loss for \(s\) occupied entries gives \(s^{1-\theta}\ll_\theta B_H(Je)\) when \(s>0\).
  Taking \(\theta/(1-\theta)\le\eta/8\) gives the needed mass exponent, with empty support immediate and a factor at most two on flooring real endpoints.
  I used [R1636](Yin_R_G1636_v1.md#finding) at this prefix scope.

The proof bodies through lines 274 of v109, 238 of v105 and 360 of v106 match the digests in R1691, [R1689](Yin_R_G1689_v1.md#finding) and [R1690](Yin_R_G1690_v1.md#finding).
For v88 through line 422, omitting only the two attribution lines 84 and 276 in memory reproduces the R1636 digest.
I compared the coordinate and reduction arguments with [R1383](Yin_R_G1383_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and the [R0515 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
I checked the descent directly above.
I did not re-audit the external proofs, perform proof-assistant verification or determine effective thresholds.
The finding covers the fixed mathematics and its actual interfaces, with no conclusion on later revisions or completion of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v117 statement](../../claims/Yin_C_G0917_v117.md#statement) | Entire fixed statement, total normalization, parameter ranges, quantifiers, conclusions and limits. |
| [Finding](#finding) | [v117 transform](../../claims/Yin_C_G0917_v117.md#transform) | All of (1)–(3), common correction, degree, summability, weights, ordered pairs and variable deletion count. |
| [Finding](#finding) | [v117 identities](../../claims/Yin_C_G0917_v117.md#identity) | Complete proof of (4)–(6), prime powers, substituted correction, prescribed zeros and uniform product bounds on both norms. |
| [Finding](#finding) | [v117 pairs](../../claims/Yin_C_G0917_v117.md#pairs) | Entire proof of (3), original root weight, uniform growth, floor and ceiling, tail absorption, pushforward, lift and energy scaling. |
| [Finding](#finding) | [v117 average](../../claims/Yin_C_G0917_v117.md#average) | (7) and entire proof of (2), collisions, repetitions, endpoints, depth, tuple-dependent scales and uniform lower constant. |
| [Finding](#finding) | [v117 criteria](../../claims/Yin_C_G0917_v117.md#criteria) | Full reduction, all three subsequence tests, unrestricted approximation off the selected indices, prime asymptotic, concrete exponent and limitations. |
| [Finding](#finding) | [C917 v116 statement](../../claims/Yin_C_G0917_v116.md#statement) | All-power degree hypothesis, traces, operators and both lower estimates used by v117. |
| [Finding](#finding) | [v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | (1)–(3) with the actual linked correction, singleton interpolation and arbitrary distinct deletions excluding the sampled prime for energy. |
| [Finding](#finding) | [v116 integral coordinates and pole](../../claims/Yin_C_G0917_v116.md#pole) | (4)–(5), signs, projection, residue and existence of crossings. |
| [Finding](#finding) | [v116 rotations](../../claims/Yin_C_G0917_v116.md#rotations) | (6), depth before cancellation, complex rotations, derivative and absolute constants. |
| [Finding](#finding) | [v116 interpolation](../../claims/Yin_C_G0917_v116.md#weighted) | Infinite-horizon consequence of (2), mass crossing, analytic extension, coefficient recovery and dilation contraction. |
| [Finding](#finding) | [v116 cutoff](../../claims/Yin_C_G0917_v116.md#cutoff) | (8) for the alternative representation by the original common root list. |
| [Finding](#finding) | [v116 energy](../../claims/Yin_C_G0917_v116.md#energy) | (9) and (3), variable sets with bounded product, crossing, prefix estimates and both relative errors. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial inversion, normalization at zero and the divisor convolution allowing cancellation. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Unit factor selection below total logarithmic measure \(\log 2\) only. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), degree decrease, unit and positive measure preservation in existence scope. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4, printed page 3, prime count at modulus one, exponent three and endpoint subtraction. |
| [Finding](#finding) | [C909 v3](../../claims/Yin_C_G0909_v3.md#spectrum) | Introductory comparison of frequency counts only. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | (7) at the single prime with \(j=b=p\) in v116. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures and positive coefficients through each cutoff. |
| [Finding](#finding) | [v105 analytic extension](../../claims/Yin_C_G0917_v105.md#bands) | (3) for the weighted crossing in v116. |
| [Finding](#finding) | [v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Real and integer quadratic endpoints. |
| [Finding](#finding) | [v106 tail](../../claims/Yin_C_G0917_v106.md#application) | Smooth low and high frequency estimates behind v116 (8). |
| [Finding](#finding) | [v109 integer bound](../../claims/Yin_C_G0917_v109.md#statement) | (1) at the first large octave in v116, with the quantitative rate uniform in length. |
| [Finding](#finding) | [v88 prefix bound](../../claims/Yin_C_G0917_v88.md#statement) | (1) for every earlier octave with exponent parameter \(\eta/8\). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic Mahler measure and probability convention only. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Individual research context only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain for the sufficient implications only, without completion review. |
