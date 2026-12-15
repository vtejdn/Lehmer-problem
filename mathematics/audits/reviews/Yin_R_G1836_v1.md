---
author: Yin
---

# Independent review of signed cancellation for unions of primitive orders

<a id="finding"></a>
## The estimates and the conditional gap for the whole difference hold

At 2026-12-15T09:30 UTC I found the full statement and argument of [G0345 v934](../../claims/Yin_C_G0345_v934.md#statement) supported, including (1)–(39), the examples and the limits on their use.
The constants multiplying \(NH\) and \(\log(2+H)\) can be absolute.
Only the power loss requires a constant depending on \(\varepsilon\).
The gap is uniform for each fixed pair \(A,C_0\) in (2).
I found no unresolved mathematical premise at this scope.
There are qualifications below about the graph argument in the two KMY25 preprints and the normalization printed in Mon10.

Yin is the human record author.
I was a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer defense or earlier verdict on this candidate.
I received the assignment, fixed path and digest, Task and execution context, questions and source locators.
Before inspection I verified that the 49,554-byte working file without a decision append had SHA-256 `D9D5341ADE82E117679EEF9B512147DB3BDA84B6FDBDF99CAEB68A7AC2FEDBEE`.
I read the applicable rules and Task materials, the fixed argument, the original finite estimates and the necessary mathematical inputs.
I formed my first findings before reading the earlier Claim assessments, project review conclusions and the source finding on zero weights.
I then compared the relevant findings and bindings, checked the attribution and revisited the affected source passages.
I found no local `mathematics/erratum.md` or applicable objection in the maintenance list.
This review makes no adoption or completion decision.

### Parameters, support and the use of KMY25

Reversal fixes each product, since its constant term is one and inversion permutes its roots with multiplicity.
The multiplicity of \(z-1\) is even on each side, hence also in the gcd.
Cancellation preserves the delay, quotient and measure, and \(D-\ell<D\) gives the asserted leading term after reduction.
The two root multisets then have disjoint support, with nonzero integral signed weights constant on each primitive orbit.
This includes the single point at order one and permits \(Y=1\).
The means of the two logarithms vanish on the circle with probability arclength, so \(\|f\|_1=2H\).

I checked (1.3), (2.1)–(2.2), Theorem 2 and its remark, (5.1)–(5.2) and Propositions 7.1–7.3 in the August author manuscript and arXiv v2.
When \(a\le1/(2Q)\), setting \(\psi(q)=aq\) at the selected orders and zero elsewhere through \(Q\) gives disjoint interiors for the numerator intervals at each denominator.
The pieces at zero and one for \(q=1\) form a single circle arc.
Extending \(\psi\) by \(1/2\) above \(Q\) gives divergence without changing the finite sum.
Thus \(\Psi(Q)=2aN=2t\), and the variance has the required linear term even for small positive mean.
In particular, at \(\Psi<1\) the last estimate \(R'\le\Psi^{1+\eta/2}\) on p. 11 alone would be too weak.
On that same tail \(D(q,r)\ge2^I\ge1\), so its defining sum there is bounded by \(\Psi^2\le\Psi^{1+\eta}\) for the exponents used here.

For larger radii the propositions on p. 10 explicitly allow arbitrary nonnegative \(\psi\).
The ordered pair weight is \(m_qm_r\), with \(m_q=a\varphi(q)\), whereas the product of the two means is \(4m_qm_r\).
The two arguments of the maximum in (5.1) both equal \(aqr\) on the support.
Division by \((q,r)\) gives \(U\), and exactly the primes with unequal valuations divide \(J\).
The strict cutoff \(p>b\) and the complementary \(p\le b\) agree with (5.2).
The source parameters \(y,t,s,C\) are respectively \(y,b,h,C_1\) where present.
The ranges include one and both exceptional thresholds include equality.
Returning to the notation \(t=Na\) of v934, for edge mass \(E\) the initial graph quality is \(E^{2+\tau}/t^{2+2\tau}\).
Thus the graph exponent is \(\eta_0=\tau/(2+\tau)\), and a prescribed decay constant at the level of edge mass is multiplied by \(2+\tau\) at the level of quality.
The free decay parameter permits this scaling.
Taking the proposition at \(\eta_0<\eta\) to power \(\alpha=(1-\eta)/(1-\eta_0)\) and \(E\le t^2\) to power \(1-\alpha\) gives \(1-\eta\) on \(y\) and \(1+\eta\) on \(2t\).
Starting at \(C_1/\alpha\) in the proposition retains the desired decay.
This avoids any comparison in the wrong direction for small \(t/y\).

The isolated zero-mass vertex in v934 violates Lemma 10.1(a) and deletion leaves quality one, already maximal at fixed empty prime data.
The strict step on p. 23 fails for that vertex.
For each graph here, deleting zero-weight vertices on both sides at the outset preserves both masses and every weighted edge sum.
Zero edge mass is immediate.
Otherwise a failing vertex on positive support has relative mass \(0<x<1\), since a sole vertex sees the full average neighborhood mass.
Writing \(\gamma=(1+\tau)/(2+\tau)\), deletion retains strictly more than \(1-\gamma x\) of the edge mass.
The fixed-data quality ratio therefore exceeds \((1-\gamma x)^{2+\tau}/(1-x)^{1+\tau}\ge1\) by the tangent bound for the concave power.
Definition 4 keeps all later vertices in this support, including the use of Lemma 10.1 in Lemma 14.2 and the maximal subgraph in Lemma 8.6.
The alternative finite positive-weight limit in v934 also preserves every selected pair condition.
This qualification applies to the variance argument as well as (4).

In both preprints the valuation assertions in Proposition 8.1(e) and Lemma 13.2(a)(v) print the unprimed vertex sets.
The remark on p. 13 specifies the vertices of the subgraph, the constructions on pp. 30–32 take subsets of the indicated valuation classes, and property (d) on p. 19 uses precisely those retained vertices.
I used only that scope.
I accept the stated finite estimates with the preceding checks of applicability and the affected graph steps.
I did not audit the entire graph iteration, compare the journal text or rely on an almost-everywhere conclusion.
Liu26, Problem 1, supplies attribution for the zero-weight issue.
The KMY25 unit points back to the candidate for the strict inequality, so it supplies no independent proof of that step.

### Counting overlaps at every radius

For unequal valuations \(i>j\), fixing the lower-level numerator leaves exactly one unit at level \(i\) if \(p\nmid n\), and none otherwise.
For equal positive valuations \(i\) the two counts are \(p^{i-1}(p-1)\) and \(p^{i-1}(p-2)\) according as \(p\mid n\) or not.
Normalizing by \(\varphi(p^i)\varphi(p^j)/p^{\max(i,j)}\) verifies (5) by the Chinese remainder theorem, including \(p=2\), \(j=0\) and the empty product.
Summing the triangular overlap over integer translates is exact even at \(a=1/2\).
Disjointness is needed only for translates of a single arc.
The zero lift gives exactly \(2t\) after summation.
The other lifts occur in opposite pairs and vanish for \(U\le1/2\).

The equal-valuation factors have nonnegative coefficients with local mean one and coefficient sum \(p/(p-1)\).
A prime above \(2U\) can contribute only its constant term to the truncated divisor sum.
The integral of \(W\) is \(2a^2L\), and the endpoint loss in a right sum at any positive integral step is at most \(2a\).
The two divisor variables used together in (8) are coprime, so the main term gains \(\varphi(J_b)/J_b\) and the error costs at most \(2^{\omega_b}\mathcal P(2U)\) copies of the endpoint loss.
With the two signs and the factor in (5) this gives exactly (10).
Dropping all unequal-valuation restrictions gives (11), including \(I_{qq}\le4m_q^2\).
The elementary Euler product bound uses \(p^{1/\log x}\le e\) for \(p\le x\), which suffices for the exponent six in (9).

In one interval \(aq,ar\ge1/4\) give \(J\le16U^2\), so the three losses have combined exponent at most \(5\eta/10\) on \(U\).
For separated orders, in the band \(Y_0/2<U\le Y_0\) the ordinary pairs cost at most three powers \(Y_0^{\eta/8}\) in the error, and \(A_b-1=O(1/Y_0)\).
In both calculations Proposition 7.1 leaves a summable \(Y_0^{-\eta/2}\) after division by \(t^{1+\eta}\).
With \(b=4Y_0^2\), Proposition 7.3 at \(\kappa=\eta/16,\ C_1=2\) gives \(b^{-2}\) for many small primes.
Proposition 7.2 at \(h=2Y_0,\ C_1=2\) gives \(e^{-4Y_0}\) for the intermediate range.
When \(j\le L_b<j+1,\ j\ge4\), moving to \(be^{j/4}\) removes at most \(1+j/4\), leaving at least one.
The choice \(h=1,\ C_1=2\) then dominates \(e^{2(j+1)}\) from (11) with a summable remainder after extracting \(e^{-b}\).
All ranges include the first band and exhaust the pairs with positive overlap away from the zero lift.
The ordinary main terms total at most \(4t^2\).
Subtracting the squared mean gives the first inequality of (3), and subtracting the diagonal gives the second.

### Gaps, multiplicities and the derivative

On the middle halves of the selected gaps the deviation at radius \(s/4\) is \(T/2\) on a set of measure at least \(E_s/2\).
This gives (12), also with the singleton convention.
The two geometric sums in (13) converge for \(0<\beta<1\) by choosing \(\eta<1-\beta\).
Each ordered pair counted in (14) contributes at least \(v\) to the factorial moment, and \((Nv)^2\le(Nv)^{1+\eta}\) there.

I checked MV86, printed pp. 311–312 and 331–332, including the passage from the even moment estimate to Corollary 1.
For \(P_0=\varphi(q)/q\) and fixed \(\gamma=A+1>1\), the upper bound is \(\varphi(q)P_0^{-\gamma}\) up to a constant depending on \(\gamma\).
The sum includes the gap to \(q+1\).
In §8, \(h=\lfloor y/2\rfloor\) and an even moment order \(k\) with \(k/2+1>\gamma\) give an integrable tail beyond \(4/P_0\).
I accept the corollary without a new proof audit of the moment theorem.
Dividing by \(q^\gamma\) gives \(O_A(m_0^{-A})\) for the maximizing orbit, also directly for \(q=1\).
Subdivision can only decrease this sum, giving \(E_s\ll_A(m_0s)^{-A}=(K/T)^A\).

**Source qualification.**
The unaveraged display at the top of Mon10, printed p. 8, lacks the factor \(\varphi(q)\) relative to MV86.
For primes \(q\) the sum is \(q-2+2^\gamma\), while \(P_0^{-\gamma}\) stays bounded.
The average on the preceding page and the sum in the display must be distinguished.
The candidate takes its bound from MV86 and uses Mon10 only for comparison, so (15) is unaffected.

The radial expansion at one root converges in \(L^1\) by domination near zero by a constant plus \(\lvert\log|x|\rvert\).
Translation and conjugation give both signs in (16), with no squarefree restriction on an individual root.
The zero Fourier mode is killed by \(\widehat\rho(0)=0\).
This also makes \(F_0'\) continuous at zero, so there is no point mass in \(F_0''\).
The triangular weights in the second differences sum to \(v\).
Consequently the kernel is bounded by \(C\min(v^{-2},\|x\|^{-2})\), of integral \(O(1/v)\).
In (18) the loss is at most twice the sum of pairwise minima since one may pair every other summand with a largest one.
At each positive integer level the surviving points form complete orbits.
Twice the unordered count equals the ordered count in (14), giving total loss \(O(\sqrt{2c}\sum_jN_j)\) at \(v=c/N\).
A fixed sufficiently small \(c\) leaves at least half the total variation, which before this loss is \(\deg X+\deg Y\ge D\).
Convolution in (17) now gives \(D\ll NH\).

The signed residues in (19) are \(b_\theta e(\theta)\).
Their multiplicities enter linearly, while the poles themselves are simple.
The values at zero and infinity are \(\ell\) and \(-\ell\).
From \(U_{T_0}=\deg T_0-2J_{T_0}\) one gets \(2G=U_X-U_Y\).
Each \(1+U_{T_0}/(Dy)\) has real part at least one inside, with mean boundary logarithm at most \(1/y\).
The boundary threshold \(Dy\) for either sum costs at most \(2/(y\log2)\) in measure.
The resulting exponential tail proves (20) for every fixed finite \(p\).
For a gap at least \(1/2\), (12) bounds \(N\) unless it is already one.
Jensen at zero then gives \(\int u_-\le\int V+\log D-\log\ell\ll\log(2+H)\).

### Harmonic measure and all poles of the composed function

In (21) the half-plane, square and two fractional transformations give a conformal bijection onto the sphere cut along the complementary arc.
The center maps to \(e(\theta)\) with derivative of modulus \(8A_0B_0/(A_0+B_0)\asymp d\).
On the boundary \(\xi=iy\) has Cauchy scale \(\xi_0\).
Both preimages of \(y^2=(t+A_0)/(t-B_0)\) contribute, giving density
\[
 \frac{\sqrt{A_0B_0}}{\pi |t|\sqrt{|(t+A_0)(t-B_0)|}}
\]
with respect to \(dt\).
The Jacobian \(\pi(1+t^2)\) cancels the cosine factors in (23).
The resulting probability has no atoms and at worst inverse square root singularities at the two slit tips.
Even a boundary zero or pole there gives an integrable product with the logarithm.
On \(r<x<g\) the denominator is \(O(s^2)\) and the numerator is \(\gg\sqrt{ds}\), giving (24).

Multiplication by \(z\) removes the center pole with value of modulus \(|b_\theta|/(D|Z'(0)|)\).
A preimage of infinity contributes no pole.
For a backward pole at distance \(0<v<d\), write \(a_*=\xi/\xi_0\in(0,1)\).
Then \(|z|=(1-a_*^2)/(1+a_*)^2\) and
\(1-a_*^2=h(1/A_0+1/B_0)/(1+h/B_0)\ge h/(2A_0)\).
This gives (25), uniformly for \(d\le r\).
Conformality preserves the simple order.
Jensen for the reduced rational numerator and denominator adds interior zero terms and subtracts interior pole terms from the center logarithm.
Boundary terms contribute zero to those sums.
Dropping the zero terms therefore gives exactly the upper bound (26) with one \(\log(Cd/v)\) per other interior pole.
The reversed map is holomorphic with the opposite orientation on the arc.
Since \(2r\le g\), the two portions cover the gap up to null endpoints, at cost \(O(s\sqrt{s/d})\).

For each orientation the chosen endpoints are \(s\)-separated.
In (28) the sine factors at \(x+r\) or \(x+d\) remain comparable to their arguments through \(1/2+1/16\).
The near integral of the \(p'\)-th power is \(O_p(d^{1-p'})\) per endpoint because \(1<p'<2\).
The near translates have bounded overlap.
The far sum has supremum \(O(1/s)\) and integral at most \(M_s\), giving the stated \(p'\)-power bound.
Hölder with (20) gives (29) and then (30).

At \(d=s/8\) the disjoint \(v\)-neighborhoods see at least \(1+n_\theta(v)\) points at radius \(2v\).
For \(Nv\le1\) the factorial moment controls \(2v\sum n_\theta(v)^2\).
For \(Nv>1\) the mean \(4Nv\) integrated on length \(2vM_s\) accounts for the first term of (31), with the variance bounding the remainder.
Both Cauchy–Schwarz bounds give the same second term \(\sqrt{E_sT}(Nv)^{\eta/2}\).
Summing at \(2^{-j}d\) pays the logarithm in (26) by two geometric series, proving (32) without a minimum distance loss.

At \(p=16\) with the fixed exponent \(1/16\) in (12), the sum of (30) for \(d=s/8\) is \(O(\log(2+H))\), since \(Dd\ll HT\).
The two ranges of (32) give \(O_\eta(T)\) below one and \(O_\eta(T^\eta)\) above, costing \(O_\eta(Z_0^{2\eta})\) up to the cutoff.
For \(T\ge B^2\) even equal orders have separation at least \(1/(BN)\) between distinct points.
Taking \(d=1/(8BN)\) removes all extra poles, and the remaining sum costs at most a constant times \(\log(2+H) B^{9/16-162/256}\).
For \(T\ge K^2\), (15) gives \(E_s\ll T^{-3}\) and both terms in (32) are summable.
Taking \(\eta=\min(1/16,\varepsilon/2)\) only in the pole estimates keeps the logarithmic coefficient in (33) absolute.

### Extraction at the largest order

The norm estimate in G0345 v109 applies to a finite real sequence.
Indeed \(T_{p^k}-p^{-1}T_{p^{k-1}}\) cancels the indices below valuation \(k\) and acts by \(I-p^{-1}D_p\) after division of the surviving indices by \(p^k\).
The inverse series costs at most \((1-1/p)^{-1}\), giving one factor \((p+1)/(p-1)\) per distinct prime.
The finite Möbius expansion of v94 gives \(a_{mu}\) from exactly \(q=mq'\) with \(u\mid q'\) and weight \(h_q\mu_{\rm M}(q'/u)\).
This is linear in the signed multiplicities, even at order one and when \(m,q'\) share primes.
It proves (35) with cost at most \(\lambda^2\) for \(m\mid Q\).

For (36) I checked the v91 test on the squarefree product actually needed.
Among \(k\) primes the selection gives \(s\asymp k^{1/3}\) large primes either separated by factors of four or in a relative interval of width \(1/(4s)\).
In the latter case the odd signed count differs from the scaled reciprocal sum by at most \(1/4\).
The singleton terms in the bounded imaginary-part test give at least \((\varphi(n)/n)\sqrt{s}/2\), while all higher odd terms cost \(O((\varphi(n)/n)s^{3/2}/k^2)\).
The totient lower bound with loss \(1/24\) leaves exponent \(1/8\).

The choice \(k=\max(k_0,1+\lceil(2H\lambda^2/c_1)^8\rceil)\) gives \(c_1 k^{1/8}>2H\lambda^2\) and \(k\ll((1+H)\lambda^2)^8\).
The interval for possible competitors below \(Q\) meets at most \(2+k(j+1)\) standard dyadic intervals on the positive integers.
If \(n\) is the product of \(k\) unmarked primes from \(\mathcal P_j\), a competing multiple \(q<Q\) of \(Q/n\) lies in this interval and satisfies \(Q/(Q,q)>1\) and \(Q/(Q,q)\mid n\).
Its marked prime would then divide \(n\), a contradiction even when \(Q\) has repeated prime factors.
The sole surviving multiplier has \(|h_Q|\ge1\), so (35) and (36) would give \(c_1k^{1/8}\le2H\lambda^2\).
Fewer than \(k\) unmarked primes remain, giving (37), with the case \(Q=1\) vacuous.

The reciprocal tail starting at \(j_0\) is \(O(wk(j_0+1)2^{-j_0})=O(1)\).
Equation (9) on the remaining primes gives \(\lambda\ll(1+\log(w(1+H)\lambda))^6\), hence \(\lambda\ll w(1+H)\).
Each interval based at \(Q/2^j\) meets at most two standard intervals, and \(\max_q\varphi(q)\ge Q/\lambda\).
This proves the bound for \(K\) in (34).
With \(\alpha=\min(1/4,\varepsilon/2)\), squaring the factor \(C'_\alpha w^\alpha\) in the product estimate leaves \((\log(2+H))^{2\alpha}\) with an absolute coefficient.
Taking the better bound with (33) yields the full minimum in (1).

### Cancellation, separation and scope

The identities \(A=-R_0G/F\) and \(A-G=-G/F\) identify the logarithm in (38) with \(\log|G|+f_+-\log|F|\) almost everywhere.
All three terms are integrable, also at coincident singularities.
In v901 (10) the inside roots give the conjugated disk sum on the boundary and the circle roots belong to the outside sum.
The two positive-real-part estimates give \(\int\log^+(|J_T|/D)\le\log 6\) for each of \(P,X,Y\), including constant \(Y\).
Thus the maximum costs at most \(\log D+\log3+3\log6\), cancelling the \(\log D\) in \(m(G)\).
The positive term \(\int V\) may be dropped in the lower bound.
The upper bound follows from \(|F|\le2\max(1,|R_0|)\).

In G0147 v204 (1) the integral pair is \((P,1)\), the correcting products are \(1,X\), the center is zero and \(\mu=m(P)\).
An exterior root survives because \(P\) is monic with positive measure and \(X\) has only circle roots.
I checked the separation argument through this use.
After common substitution removal, the discrepancy on an interior circle survives by Kronecker applied to inverse roots.
The prime blocks preserve the exponent partitions, and Meshulam's bound applies below the least prime divisor even for the prime powers.
With the notation of v204, \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\) under the proposed sparse bound.
For each proper divisor a missing prime kills the higher powered fibers by invariance at larger interior radii.
The first power survives the mixed difference.
This step requires no restriction on quotients of roots.
The integral first coprime coefficient is divisible by the row divisor, and the equal-degree rotated pair has combined measure below \(\log2\).
The coefficient bound gives a normalized row norm at least \(1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd exactly \(b\) with \(r\).
Thus the quadratic estimate controls all \(2^s-1\) rows together and contradicts the sparse bound via the normalized Turán–Nazarov estimate.
The v199 denominator separates nonzero integral polynomial combinations at their first nonzero coefficient.
In v203 the translate bound and simultaneous rounding yield integral lengths at most double exponential in the pair height, uniformly in degree.
Taking two logarithms gives v204 (1) with Haar probability, the normalization required by R1480.

Consequently \(c\log\log(1/m(P))\le2(H+\log2)\) for small positive measure.
Along a shrinking sequence \(H\to\infty\), and (2) with \(\varepsilon=1/(2(A+1))\) makes the loss in (1) sublinear.
The contradiction applies to every such subsequence, giving the full limit (39) separately for each fixed \(A\).
For a dense interval, summing \(q/\varphi(q)\) costs \(O(R)\) by the convergent product in the proof, so Cauchy–Schwarz gives \(|\mathcal Q|^2\ll N\) and bounded \(B\).
The other examples use \(K\le|\mathcal Q|\), or \(w=1\) for successive ratios at least two.
Taking \(\varepsilon=\delta/(A+1)\) gives the stated logarithmic loss.

For all orders in \([R,2R]\), the disjoint intervals about the smaller denominators give the stated \(1/(8R^2)\) times the totient sum as a lower bound for \(\int\operatorname{dist}(x,S)\,dx\).
The divisor identity for \(\varphi\) bounds the harmonic sum by that sum times \(\sum j^{-2}\).
Since the distance integral is \(\sum g^2/4\) and \(N\gg R^2\), the normalized second moment is unbounded, also on the indicated aligned products of even total degree.
This disproves the uniform endpoint extension of (13).
It has no implication against the Lehmer gap.

The exact pair \(X,F\) recovers \(P=XF\) coefficient by coefficient.
The argument therefore retains the full arithmetic input.
An uncontrolled nontorsion complement prevents transferring this lower bound to an individual factor.
The unrestricted simultaneous growth in (39) is left open.
Neither alternative of the common Task is established here.

### Source coverage and reuse

I checked the cited primary passages of KMY25, MV86 and Mon10 directly and the attribution in the retained Liu26 report.
I used the existing source inspections and exact earlier review bindings below for the other classical inputs at statement and applicability depth.
In particular Den09 supplies the Haar convention, Smy08 the explicit root product and Hay59 the centered Jensen signs.
I used the separate reviews of the earlier versions only for the indicated unchanged inputs.
Neither grid estimate nor the earlier small-radius application of KMY25 supplies the new variance, slit or extraction argument.
I found no circular reliance.
The comparison issue in Mon10 and the graph qualifications do not leave a missing source for the claimed bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v934](../../claims/Yin_C_G0345_v934.md#statement) | Entire reduced class, both signs, delay, reciprocal degree, total measure, (1)–(2), uniform constants and special cases. |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G0345_v934.md#orders) | Orbits, order one, N, Q, equal pairs in B, K, dyadic count w and the stated estimates. |
| [Finding](#finding) | [Origin and proof scope](../../claims/Yin_C_G0345_v934.md#provenance) | Prior grid and overlap comparisons, excluding their conclusions as premises. |
| [Finding](#finding) | [Arc variance](../../claims/Yin_C_G0345_v934.md#variance) | Mean and both assertions in (3) for every finite nonempty order set. |
| [Finding](#finding) | [KMY25 substitutions](../../claims/Yin_C_G0345_v934.md#kmy) | Small radii, divergence extension, all three weighted sums, parameters and interpolation in (4). |
| [Finding](#finding) | [Graph restriction](../../claims/Yin_C_G0345_v934.md#positive-support) | Failure with zero masses, preservation of weighted sums, strict increase on positive support and the finite limit. |
| [Finding](#finding) | [All numerator pairs](../../claims/Yin_C_G0345_v934.md#large-radii) | Local counts, periodization and diagonal, divisor expansion, Euler bound, main term and error in (5)–(11). |
| [Finding](#finding) | [One interval](../../claims/Yin_C_G0345_v934.md#one-interval) | Lower bound on both scaled radii, bound on J and the summable error using Proposition 7.1. |
| [Finding](#finding) | [All intervals](../../claims/Yin_C_G0345_v934.md#all-orders) | Four classes, moving cutoff, both exceptional estimates and summation with the exact diagonal. |
| [Finding](#finding) | [Gaps and pairs](../../claims/Yin_C_G0345_v934.md#gaps) | Middle halves, small scales, singleton, (12)–(14) and the exponent restriction. |
| [Finding](#finding) | [One orbit](../../claims/Yin_C_G0345_v934.md#totatives) | Actual MV86 normalization, cyclic last gap, subdivision, (15) and Mon10 comparison. |
| [Finding](#finding) | [Signed multiplicities](../../claims/Yin_C_G0345_v934.md#degree) | Fourier limit, zero mode, kernel norm, integer levels and absolute degree bound in (16)–(18). |
| [Finding](#finding) | [Boundary logarithm](../../claims/Yin_C_G0345_v934.md#derivative) | Residues, infinity, positive-real-part argument, integrability and every finite moment in (19)–(20). |
| [Finding](#finding) | [Slit domain](../../claims/Yin_C_G0345_v934.md#slit) | Large gap and singleton cases, conformal image, center and derivative in (21)–(22). |
| [Finding](#finding) | [Boundary probability](../../claims/Yin_C_G0345_v934.md#harmonic-measure) | Both signs of the Cauchy variable, Jacobian, endpoint singularities and (23)–(24). |
| [Finding](#finding) | [Jensen across the gap](../../claims/Yin_C_G0345_v934.md#poles) | Center removal, all other poles, boundary zeros, reversed orientation, (25)–(27) and gap coverage. |
| [Finding](#finding) | [Endpoint densities](../../claims/Yin_C_G0345_v934.md#density-sum) | Separation, near and far translates, Hölder exponents and both orientations in (28)–(30). |
| [Finding](#finding) | [Cost of nearby poles](../../claims/Yin_C_G0345_v934.md#near-pairs) | Factorial moment and variance ranges, disjoint neighborhoods and logarithmic summation in (31)–(32). |
| [Finding](#finding) | [Shorter gaps](../../claims/Yin_C_G0345_v934.md#cutoffs) | Fixed exponent in (30), variable exponent in (32), sums below one and up to the squared cutoff. |
| [Finding](#finding) | [Pairwise separation](../../claims/Yin_C_G0345_v934.md#pairwise) | Zero extra poles, derivative scale and exponent after summing from the square of B. |
| [Finding](#finding) | [Largest orbit](../../claims/Yin_C_G0345_v934.md#largest-orbit) | Sixth power tail, summability above the square of K and absolute logarithmic coefficient in (33). |
| [Finding](#finding) | [Largest order](../../claims/Yin_C_G0345_v934.md#dyadic-orders) | Signed extraction, prime selection and marking, implicit totient estimate, aggregation and (34)–(37). |
| [Finding](#finding) | [Exact difference](../../claims/Yin_C_G0345_v934.md#cancellation) | Both derivative identities, integrability, (38), cancellation of the degree term and both measure bounds. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G0345_v934.md#gap) | Actual separation inputs, subsequence quantifiers in (39), density, spacing and logarithmic loss. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G0345_v934.md#second-moment) | Disjoint intervals, harmonic sum, even degree example and failure of the endpoint extension. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v934.md#limits) | Recovery of the full difference, cyclotomic removal, individual factors and both unresolved Task alternatives. |
| [Finding](#finding) | [Aligned input](../../claims/Yin_C_G0345_v932.md#statement) | Common-factor reduction, conventions and alignment only. |
| [Finding](#finding) | [Translated coefficients](../../claims/Yin_C_G0345_v932.md#fourier) | Equation (4) for a single circle root and finite signed sums. |
| [Finding](#finding) | [Radial limit](../../claims/Yin_C_G0345_v91.md#fourier) | Integrable majorant, nonconstant frequencies and squarefree primitive sums. |
| [Finding](#finding) | [Single cyclotomic growth](../../claims/Yin_C_G0345_v91.md#statement) | First inequality with exponent loss 1/24 for a squarefree product of k primes. |
| [Finding](#finding) | [Odd signed sums](../../claims/Yin_C_G0345_v91.md#selection) | Separated and clustered alternatives and prime count. |
| [Finding](#finding) | [Bounded test](../../claims/Yin_C_G0345_v91.md#test) | Singleton sign, higher odd terms and the uniform totient ratio. |
| [Finding](#finding) | [Extraction inequality](../../claims/Yin_C_G0345_v109.md#statement) | Equation (1) for any finite real sequence, using the weaker cost W of the full extraction integer. |
| [Finding](#finding) | [Extraction operators](../../claims/Yin_C_G0345_v109.md#extraction) | Transfer averages, prime powers, inverse norm and composition. |
| [Finding](#finding) | [Möbius expansion](../../claims/Yin_C_G0345_v94.md#multiplicity) | Finite binomial coefficients and linear dependence on multiplicities. |
| [Finding](#finding) | [Degree convention](../../claims/Yin_C_G0345_v901.md#statement) | Alignment, constants at zero and the whole difference. |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one, including rational singularities. |
| [Finding](#finding) | [Boundary estimate](../../claims/Yin_C_G0345_v901.md#boundary) | Positive-real-part proof and (10) for every nonzero polynomial of degree at most D. |
| [Finding](#finding) | [Logarithmic separation](../../claims/Yin_C_G0147_v204.md#separation) | Equation (1) for the integral pair P and 1, correcting products 1 and X and center zero. |
| [Finding](#finding) | [Common substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Interior discrepancy, integral binomial correction and bounded removal operators. |
| [Finding](#finding) | [Exponent partitions](../../claims/Yin_C_G0147_v204.md#blocks) | Sublevel bound, deletion cost and simultaneous prime blocks. |
| [Finding](#finding) | [Orders on an interior circle](../../claims/Yin_C_G0147_v204.md#rotations) | Character support, mixed difference and invariance at larger radii. |
| [Finding](#finding) | [Power fibers](../../claims/Yin_C_G0147_v204.md#powers) | Proper divisors, first power, congruences and first coprime coefficient. |
| [Finding](#finding) | [Frequency rows](../../claims/Yin_C_G0147_v204.md#rows) | Rotated polynomials, simultaneous norm bounds and strict support contradiction. |
| [Finding](#finding) | [From support to separation](../../claims/Yin_C_G0147_v204.md#consequences) | Derivation of (1) from (2) only. |
| [Finding](#finding) | [Coefficient calculation](../../claims/Yin_C_G0909_v4.md#mixed) | Congruence, rotation normalization and boundary argument after the new noncancellation proof in v204. |
| [Finding](#finding) | [Quadratic estimate](../../claims/Yin_C_G0909_v4.md#operators) | Disjoint input frequencies and divisor weights for row-dependent rotations. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound in (1) for the equal-degree complex pair, allowing circle zeros. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) for nonzero integral polynomials with possible common factors. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficients, energy and separation by the first nonzero integer. |
| [Finding](#finding) | [Rounded digits](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and second and fourth moment estimates. |
| [Finding](#finding) | [Quantitative length](../../claims/Yin_C_G0147_v203.md#estimate) | Double exponential integer presentation with normalized arclength. |
| [Finding](#finding) | [Finite translates](../../claims/Yin_C_G0147_v203.md#shifts) | Exceptional set size, mass bound, termination and box size. |
| [Finding](#finding) | [Simultaneous rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy deficit, exact integral relation and length bound. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank restriction for comparison with full coefficient recovery. |
| [Finding](#finding) | [Coset comparison](../../claims/Yin_C_G0345_v932.md#grid) | Dependence on a complete coset and its period, for provenance. |
| [Finding](#finding) | [Density comparison](../../claims/Yin_C_G0345_v933.md#statement) | Dependence on the occupied fraction of a single grid, for provenance. |
| [Finding](#finding) | [Earlier overlap comparison](../../claims/Yin_C_G0917_v103.md#sources) | Disjointness at a common denominator and the earlier KMY25 parameters only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, integrable logarithms and additivity on nonzero polynomials. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322, total measure with leading coefficient and multiplicities, applied separately to rational numerator and denominator. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive factorization and integrality, including the inversion and constant signs checked in R1831. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered formula with integrable boundary singularities applied to both polynomials. |
| [Finding](#finding) | [KMY25 unit](../literature/KMY25/Yin_U001.md#kmy25-u001) | Edition, existing defect record and limits of the earlier application. |
| [Finding](#finding) | [Zero weights](../literature/KMY25/Yin_U001.md#defect) | Comparison with the independent check above, excluding reliance on the link back to v934. |
| [Finding](#finding) | [Earlier positive support](../literature/KMY25/Yin_U001.md#application) | Scope of the v103 application only. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 on monic reversals in v204. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the prime interval in v204. |
| [Finding](#finding) | [MV226 edition](../literature/MV226/Yin_U001.md#mv226-u001) | Version 1.0, Section 3, for the inverse-root argument only. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral polynomial with nonzero constant term and roots in the closed disk. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for imaginary exponents and measurable sublevel sets. |
| [Finding](#finding) | [Mes06](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 on the dual group below the least prime divisor, including prime powers. |
| [Finding](#finding) | [KMY25 author edition](../literature/KMY25/readme.md#author-version) | August 2024 edition and matching printed and PDF pages. |
| [Finding](#finding) | [KMY25 v2 edition](../literature/KMY25/readme.md#arxiv-version) | arXiv version identity and bounds on the earlier comparison. |
| [Finding](#finding) | [KMY25 author, p. 1 (author manuscript)](../../literature/pdf/KMY25--author-2024.pdf#page=1) | Title, authors and date of 21 August 2024. |
| [Finding](#finding) | [KMY25 author, p. 2 (mean)](../../literature/pdf/KMY25--author-2024.pdf#page=2) | Equation (1.3) and the factor two. |
| [Finding](#finding) | [KMY25 author, p. 3 (finite variance)](../../literature/pdf/KMY25--author-2024.pdf#page=3) | Section 2, divergence convention, (2.1)–(2.2), Theorem 2 and its small-mean remark. |
| [Finding](#finding) | [KMY25 author, p. 7 (overlap method)](../../literature/pdf/KMY25--author-2024.pdf#page=7) | Equations (5.1)–(5.2) and Lemma 5.1, pp. 7–9, for comparison with the direct count. |
| [Finding](#finding) | [KMY25 author, p. 10 (weighted estimates)](../../literature/pdf/KMY25--author-2024.pdf#page=10) | Propositions 7.1–7.3, full weight and parameter ranges, and the reduction on pp. 10–13. |
| [Finding](#finding) | [KMY25 author, p. 11](../../literature/pdf/KMY25--author-2024.pdf#page=11) | Definition of the remainder for the generic pairs at small mean. |
| [Finding](#finding) | [KMY25 author, p. 13 (graph definitions)](../../literature/pdf/KMY25--author-2024.pdf#page=13) | Definitions 1–5 on pp. 13–14, including zero masses, quality and fixed-data maximality. |
| [Finding](#finding) | [KMY25 author, p. 15](../../literature/pdf/KMY25--author-2024.pdf#page=15) | Proposition 8.1(e) as printed and the retained valuation classes. |
| [Finding](#finding) | [KMY25 author, p. 16 (degree and mass)](../../literature/pdf/KMY25--author-2024.pdf#page=16) | Lemma 8.6, initial graph, (9.1) and the mass exponent in §9. |
| [Finding](#finding) | [KMY25 author, p. 19 (exceptional weights)](../../literature/pdf/KMY25--author-2024.pdf#page=19) | Graphs, retained valuations, (9.11)–(9.19) and the free decay parameters on pp. 19–22. |
| [Finding](#finding) | [KMY25 author, p. 22 (strict increase)](../../literature/pdf/KMY25--author-2024.pdf#page=22) | Lemma 10.1 and the proof of Lemma 8.6 on pp. 22–23. |
| [Finding](#finding) | [KMY25 author, p. 30 (valuation classes)](../../literature/pdf/KMY25--author-2024.pdf#page=30) | Lemma 13.2 and the proof of Proposition 8.1 on pp. 30–32 at the retained vertices. |
| [Finding](#finding) | [KMY25 author, p. 33 (further restriction)](../../literature/pdf/KMY25--author-2024.pdf#page=33) | Use of Lemma 10.1 in Lemma 14.2 and passage to Proposition 8.3 on pp. 33–35. |
| [Finding](#finding) | [KMY25 v2, p. 1 (version identity)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=1) | arXiv stamp of 20 September 2024. |
| [Finding](#finding) | [KMY25 v2, p. 2 (mean)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=2) | Equation (1.3), the identical normalization. |
| [Finding](#finding) | [KMY25 v2, p. 3 (finite variance)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=3) | Count, event equality, mean, Theorem 2 and remark. |
| [Finding](#finding) | [KMY25 v2, p. 7 (cutoffs)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=7) | Definitions of D, the reciprocal sum and the prime count. |
| [Finding](#finding) | [KMY25 v2, p. 10 (weighted estimates)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=10) | All three propositions, ordered weights, nonnegative functions and inclusive threshold inequalities. |
| [Finding](#finding) | [KMY25 v2, p. 11](../../literature/pdf/KMY25--arxiv-v2.pdf#page=11) | Definition of the remainder for the generic pairs at small mean. |
| [Finding](#finding) | [KMY25 v2, p. 13 (graph measures)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=13) | Definitions 1–6 on pp. 13–14 and the remark about the subgraph. |
| [Finding](#finding) | [KMY25 v2, p. 15 (valuations)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=15) | Proposition 8.1(e) and the distinction between original and retained vertices. |
| [Finding](#finding) | [KMY25 v2, p. 16 (degree and mass)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=16) | Lemma 8.6, the initial measure and the conversion from (9.1). |
| [Finding](#finding) | [KMY25 v2, p. 19 (retained vertices)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=19) | Property (d) and the initial graph for Proposition 7.2. |
| [Finding](#finding) | [KMY25 v2, p. 22 (graph qualification)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=22) | Proposition 7.3 comparison, Lemma 10.1 and the deduction of Lemma 8.6 on pp. 22–23. |
| [Finding](#finding) | [KMY25 v2, p. 30 (valuation scope)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=30) | Constructed subgraphs in Lemma 13.2 and Proposition 8.1, pp. 30–32. |
| [Finding](#finding) | [KMY25 v2, p. 33 (positive support)](../../literature/pdf/KMY25--arxiv-v2.pdf#page=33) | Further use in Lemma 14.2. |
| [Finding](#finding) | [MV86, PDF p. 2 (residue convention)](../../literature/pdf/MV86.pdf#page=2) | Printed pp. 311–312, complete period, density and unnormalized moments. |
| [Finding](#finding) | [MV86, PDF p. 3 (Corollary 1)](../../literature/pdf/MV86.pdf#page=3) | Printed p. 312, cyclic gap sum at exponent A plus one. |
| [Finding](#finding) | [MV86, PDF p. 22 (proof of Corollary 1)](../../literature/pdf/MV86.pdf#page=22) | Printed pp. 331–332, §8, (34)–(36) and summation of the upper tail. |
| [Finding](#finding) | [Mon10, PDF p. 6 (comparison)](../../literature/pdf/Mon10.pdf#page=6) | Printed pp. 7–8, §3, averaged moment and mean gap. |
| [Finding](#finding) | [Mon10, PDF p. 7 (normalization qualification)](../../literature/pdf/Mon10.pdf#page=7) | Printed p. 8, first gap sum, excluded as a proof input. |
| [Finding](#finding) | [Liu26](../../literature/pdf/Liu26/math2025-0161.html#problem-1) | Version 1, Problem 1, identification and attribution of the zero-weight example and support restriction only. |
| [Finding](#finding) | [R0562 v91](Yin_R_G0562_v91.md#cyclotomic-monomial-growth) | Fourier limit, prime selection and single-orbit growth. |
| [Finding](#finding) | [R0562 v94](Yin_R_G0562_v94.md#weighted-cyclotomic-products) | Finite Möbius expansion including order one. |
| [Finding](#finding) | [R0562 v109](Yin_R_G0562_v109.md#moving-conductor-extraction) | Real sequences and the prime-power operator norm. |
| [Finding](#finding) | [R1490 v1](Yin_R_G1490_v1.md#finding) | G0345 v901, (3) and (10), including circle roots and constants. |
| [Finding](#finding) | [R1831 v1](Yin_R_G1831_v1.md#finding) | Reduced alignment, translated Fourier coefficients, normalization sources and the same separation substitution. |
| [Finding](#finding) | [R1481 v1](Yin_R_G1481_v1.md#finding) | G0147 v204 through (1), including the replacement noncancellation proof and its inputs. |
| [Finding](#finding) | [R1480 v1](Yin_R_G1480_v1.md#finding) | Quantitative length with Haar probability only. |
| [Finding](#finding) | [R1473 v1](Yin_R_G1473_v1.md#finding) | Height, common analytic denominator and rounding moments. |
| [Finding](#finding) | [R1162 v1](Yin_R_G1162_v1.md#finding) | Complex first-coefficient estimate and boundary zeros. |
| [Finding](#finding) | [R1171 v1](Yin_R_G1171_v1.md#finding) | Congruence and joint operator calculation, excluding the earlier orbit restriction as a premise. |
| [Finding](#finding) | [R1667 v1](Yin_R_G1667_v1.md#finding) | Earlier finite overlap parameters and graph exponent conversion only. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Scope of the rational observation restriction only. |
| [Finding](#finding) | [R1833 v1](Yin_R_G1833_v1.md#finding) | Single-grid comparison and squarefree scope of the earlier primitive sum. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and completion criteria for scope comparison. |
| [Finding](#finding) | [Selected decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual Task and scope of the assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure, both alternatives and the distinction from a restricted gap. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common question only, with individual execution separate. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December allocation and full arithmetic observation requirement, for scope only. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Whole aligned products and separate factor limitation, for context only. |
