---
author: Yin
---

# Independent review of simultaneous deletion in C933 v194

## Finding

At 2026-12-27T14:52 UTC I found no mathematical gap in the [statement and proof of C933 v194](../../claims/Yin_C_G0933_v194.md#statement), including (1) through (29) and the final sufficiency statements.
The lower bounds hold with the stated restrictions on the two classes of mixtures and with the indicated additional hypotheses for angular moments.
The approximation problem needed to contradict those bounds remains open.
This finding concerns the intermediate Claim only and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I checked the entire 51,412-byte working file `mathematics/claims/Yin_C_G0933_v194.md` at SHA-256 `767FCBBE51895FDF7C9938EF3BC2B5223798B1B9F480B9742E2F675D4AA4F3C3`.
I received the fixed input, the original question, the requested checks and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
The candidate itself mentions the adoption of v192 and identifies R2323 in its provenance.
I opened the input decisions, earlier findings and local source inspections only after forming my findings.
I used no development dialogue or author defense.

### Records and normalization

For $m(P)\le\log 2$ the bound $2\binom ji$ on the coefficient of index $j-i$ in degree $j$ gives finiteness at bounded degree.
The constant polynomial two supplies an initial competitor.
Thus failure of the gap gives infinitely many strict decreases to zero among all integer polynomials.
Below $\log 2$ a minimizer has unit leading coefficient up to sign, and removing a zero root or selecting a proper factor of positive measure would violate the strict decrease.
The root product then gives a unit constant coefficient.
Smyth's strict threshold applies to the monic irreducible minimizer eventually, and inversion has no fixed root, so $P(0)=1$ and $d$ is even.

For $K_0=\mathbb Q(\alpha)$ and $L_0=\mathbb Q(\alpha^a)$, every extension of a given embedding of $L_0$ gives the same modulus on $\alpha$.
For $\eta_0=\mathrm N_{K_0/L_0}\alpha$ and each embedding $\tau$ of $L_0$ this gives $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\eta_0|$.
The minimal polynomial of $\eta_0$ therefore has positive measure $\mu/[L_0:\mathbb Q(\eta_0)]$.
A proper subfield would give a competitor of lower degree even in the equality case.
This verifies distinctness for every positive exponent, including composite exponents.
Inversion permutes the powered list, so the normalized inverse root product $P_a$ is its monic irreducible polynomial and has measure $a\mu$.

At length $2d$ there are $d$ shifts and the excess per degree is $G$.
In v181 (7) the next prediction excess is at most $G$ by nesting, so an even parameter asymptotic to $(2/\mu)^{1/3}$ gives the stated factor $1/512$.
C345 v989 (9) at width $d$ gives $G\le\ell+(2-2/d)\mu$ since the absolute discriminant is at least one.
Thus $G\to\infty$ and $d/G\to\infty$.
For any fixed $K\ge1$, eventually $2\le n=\lceil Kd/G\rceil\le (K+1)d/G\le d/2$, as required also by (23).

### The two projections and the positive terms

Summing the $j$th powers of all $u$th roots of unity gives $u\mathbf1_{u\mid j}$.
Divisor inversion gives the formula for $R_m(j)$ and multiplicativity in coprime orders.
At indices prime to $\mathcal H$, the supported factor of the order contributes exactly its Möbius value, including one at order one.
For the remaining order $b$, multiplication of an index by any supported integer leaves its gcd with $b$ unchanged.
This proves both parts of (4), with $V=v$ on the retained indices and $v_{aj}=v_j$ on the full comparison interval.
The latter identity is needed only for the collapsed list.
Conversely the orders prime to $\mathcal H$ realize every such list.
For infinite data the finite squarefree sum at each $b$ precedes absolute summation by $\varphi(b)|c'_b|$.
Truncation preserves the budget and suffices at each finite cutoff.

Choosing one prime factor per extra divisor can only shrink the retained set, and repeated choices count once.
The second mixture class permits choosing all these primes odd.
The Fourier multiplier of $A_p$ retains exactly the multiples of $p$.
Expanding $(I-A_p)/(1-1/p)$ gives the identity minus the mean over the $p-1$ nonidentity rotations.
The product of these labels has order $r_T$ and runs through its primitive orbit once, giving (6) even for an empty set of primes.
Both $\delta^{-1}$ and the absolute mean operator norm of the projection are at most $2^k$.

Raising $\eta\beta^a=\xi\gamma^e$ to a common multiple $m$ of the rotation orders produces a common root of $P_{ma}$ and $P_{me}$.
Irreducibility and the measures force $a=e$, so distinctness gives $\beta=\gamma$ and $\eta=\xi$.
There is no torsion root since $\mu>0$.
A whole orbit of rotations gives a polynomial with rational algebraic integer coefficients and constant term one.
The torsion products split into normalized cyclotomic factors, so their cancellation leaves $L_P$ in $p_+$ with coefficient one.
Each subset in (6) contributes at most $(1+2D)d$ in absolute weighted degree and $M$ in weighted measure before cancellation.

For $T_a$, the preimage product is $1-\gamma^a z$ for each factor and the coefficient at $j$ is $a\widehat g(aj)$.
This gives the bounds $a$ on absolute mean and $\sqrt a$ on the Fourier seminorm, with square integrability preserved by finite summation.
The three maps in $\mathcal W_0$ recover a primitive orbit by squaring at odd order, negated squaring at twice an odd order and negation at orders divisible by four.
They include orders one and two.
The two squaring terms on a powered list have exponent at least two.
Negation could return $P$ only from the absent positive label $(1,-1)$.

For an odd $p\in T$, a prescribed nonidentity component has exactly $p-2$ nonidentity predecessors under the nonidentity translations.
This gives coefficient one in $C_p$ and norm at most two, including $p=3$.
A return to $P$ would require $a=1$ and $T=\{p\}$, whose negative sign in (6) excludes it from $p_+$.
Every nonempty even subset contains an odd prime.
In the second mixture class the positive higher powers occur only at odd cardinalities and every chosen prime is odd.
In the first class (7) reproduces the required higher powers from $L_P$ itself, also when the only prime is two or the prime set is empty.
Its other outputs from powered lists have exponent at least two.

Raising labels to powers coprime to a common order permutes each orbit.
Multiplication, powering and subtraction of the specified copies preserve equal coefficients on each remaining primitive orbit.
Consequently $(\mathcal W-I)p_+$ consists of $-L_P$ and nonnegative multiples of logarithms of integral polynomials coprime to $P$.
Rotations preserve degree and measure, while $T_a$ preserves degree and multiplies measure by $a$.
The extra sum (7) costs at most $2^k\sum_{a\ge2}a|t_a|$ in operator bounds and measure multiplier and occurs only in the first class.
Thus the comparator degree is $O_{D,k}(d)$ and the measure is $O_{D,k}(1)$ in both classes.
The unprojected v192 (2) applies after negation, with zero signed correction and unit auxiliaries.
Testing with the transformed trial gives (8) in the required direction.

### The signed difference and the cutoff

For rational data a common denominator $s$ clears the orbit coefficients.
The two products after cancellation are coprime and integral with constant term one, so their absolute resultant is at least one, also with a constant side.
At $n'=\Lambda s d$ their combined degree is at most $n'$ and their measure sum is $O_{D,k}(s)$.
The first inequality of v192 (7) bounds $\mathcal I_{n'}(L_X)$ by four times the sum of the two displaced energies there.
The second controls that sum after dropping the nonnegative resultant term.
The normalization permits unequal degrees and empty lists.

Every trial for $sp_+$ is $s$ times a trial for $p_+$, giving cost factors $s$ and $s/\Lambda$.
For the difference $s f/\delta$ these factors are $s/\delta$ and $s/(\Lambda\delta^2)$.
Dividing by $s$ and absorbing the bounded loss as $G\to\infty$ gives (5) uniformly in denominators.
Approximating the magnitudes of $t_a$ for $a>1$ and of the collapsed coefficients from below preserves all budgets and signs.
Finite logarithmic sums converge in absolute mean, and the triangle inequality gives the required Lipschitz bound for the infimum.

For positive $j$ the coefficient of $\log|1-\gamma z|$ is $-(\gamma/\max(1,|\gamma|)^2)^j/(2j)$, including boundary bases by radial convergence in square mean.
Thus projection of the two lists gives exactly $-(X_j-v_j)/(2j)$ on the surviving frequencies and zero on the others.
The kernel in v183 (14) has degree $2\lfloor(n+1)/2\rfloor-2<n$, mass one and multipliers bounded by one.
Its absolute mean error applies to every root list, including projected circle roots, by the logarithmic second difference estimate.
Convolution commutes with the projection, so the cost is $O_{D,k}(d/n)$ and the factor four in $\mathcal D$ cancels the Fourier denominator's factor four.
This proves (13).
One can choose a common $K$ after allowing for the bounded angular loss and then reduce $\epsilon$.

### Energy on multiples and the angular change

Folding commutes with powering.
The polynomial $P_{ar}$ is primitive with one squarefree layer of degree $d$ and constant term one.
C345 v987 (1) bounds its damped energy by $d(2ar\mu+\lambda(ar))$.
For $ru<n$ the removal of damping costs at most $e^{2(n-1)/(rd)}$, and the frequency weight contributes $1/r$.
This proves the individual bound in (9) for every $a$, even outside a prescribed mixture.
The full radicand is nonnegative by that energy estimate.
Using $\lambda(ar)\le1+\ell$ before splitting the square root, then applying Minkowski, gives $H_r(n)\ll_D B+\ell/r$.
Cauchy–Schwarz gives $B\le(1+D)M$, and the first mixture class gives both stronger bounds stated after (3).
At $r\ge n$ the progression is empty, while extending the original list through $j=d$ costs at most $e^2$ in (10).

Every divisor of an index in $J$ remains in $J$, including when the two sets of primes overlap.
In the squared norm of the extension $(u_b)_{b\in I}\mapsto(u_{j^\circ})_{j\in J}$ the coefficient relative to $1/b$ is the sum of $1/a$ over $ab\in J$ with $a$ supported on $\mathcal H$.
Its maximum is attained at $b=1$.
Removing the identity preimage subtracts one, proving both exact norm assertions.
Writing $j=pu$ also gives the direct $\rho$ bound on the removed part of $v$.
The triangle inequality now gives (11), and summing (9) over the removed progressions gives (12).
For $\rho\le1$ the product estimate gives $W-1\ll\rho$.
The original cost condition implies this range for sufficiently small $\epsilon$.

At the chosen cutoff the smoothing loss is at most $c_0G/4$.
I obtain (14) by subtracting $\Delta(X)$ before dividing by $\sqrt W$.
The smallness bound makes this subtraction at most $\sqrt{c_0dG}/4$ and leaves a positive uniform lower bound after squaring.
Dividing the first sum at $n$ by $n$ gives the second bound, and monotonicity applies to fixed data for all larger allowed $N$.
For a single further $q$ with the original list, v192 (4) applies directly to the collapsed weights with empty integral family and unit auxiliaries.
The set avoiding multiples of $q$ itself is closed under divisors.
Under $h\mu+\rho\ell=o(G)$ we have $W=1+o(1)$ and $\Delta(S)=o(\sqrt{dG})$, preserving $c_{\ast}$ and $c_{\ast}/K_0$ up to vanishing errors at the same rounded cutoff.

The divided differences of the powers are algebraic integers.
The squared product is the rational discriminant quotient and is nonzero by distinctness.
Hence its absolute value is at least one, so $\lambda(u)\le\lambda(1)$.
Using (13) with the original list, zero correction and no fixed deletions together with (9) at $r=1$ gives $G\ll\mu+\ell_P$.
This justifies recovering $\rho\le1$ with the revised cost even when $\ell_P$ is smaller than $\ell$.
A strict saving depends on the discriminant.

For $P_a$ the sum of absolute logarithmic moduli is $2a\mu$.
The centered change in v186 (5) therefore gives $\|e\|_1\le2M$ and the coefficient $-(Y_j-X_j)/(2j)$.
In $\mathcal L_n e$ a contributing $a$ divides $j$ and every supported divisor of $j/a$ occurs in the inner sum since $j<n$.
Möbius inversion leaves only $a=j/j^\circ$, giving $(j^\circ/j)\widehat e(j^\circ)$.
Applying the fixed projection last leaves the lifted angular error plus $X_j-X_{j^\circ}$ on $J$.
The absolute mean costs at most $2^{k+1}ML_{\ast}e^{2\rho}$ by the squarefree count and the reciprocal sum.
This proves (15), including the case $L_{\ast}\le1+h$ when distinct pairs have product at least $n$.

Changing the genuine list to angles directly in (5) costs $O_{D,k}(1)$, giving the second application of (14).
With at most $R$ off-circle occurrences, the pointwise change is at most $(1+D)R$ because the phases agree.
The removed harmonic weight is $O(\rho\ell)$, which yields (16) and the asserted alternative for $R=O(\sqrt d)$ when $hB+\rho\ell=o(G)$.

### Weighted and prime power deletions

For $r_s=a_sb_s$ the valuation hypothesis forces $(m,j)=(m,j/a_s)$ on the specified multiples, including shared prime factors of $a_s$ and $b_s$.
The argument only needs equality of the two comparison values there and agreement with the desired correction wherever residual weight is positive.
For $u=x-v$ the norm on the removed weight is at most $\sqrt{E(x)}+\sqrt\kappa\,\|u\|_J$ by convexity and the substitution $j=a_s i$.
Dividing by $\|u\|_J\ge c_1\sqrt{dG}$ before subtracting squares leaves a fixed positive fraction when $\kappa\le1-\eta$ and $E(x)/(dG)$ is sufficiently small.
The second squared bound follows by division by $n$.
Normalized covering weights are bounded by $\lambda_s$, and division takes multiples of $r_s$ to multiples of $b_s$ with weight factor $1/a_s$.
These give both bounds in (18).

The local column at exponent $e_p$ equals minus the sum of the lower columns when $p^{e_p}\nmid j$, and higher columns vanish there.
Expansion preserves the retained values and gives the collapse (1) at $e_p=1$.
The resulting comparison is invariant under truncation of each valuation at $e_p-1$.
Only primes with $p^{e_p-1}\mid b$ can occur in an extra preimage factor of a retained $b$.
Their geometric series bound the relative weight by $e^{2\rho_0}$, and the excess over one is at most $2e^{2\rho_0}\sum_{p\in T_b}1/p$.
Thus the two squared costs use $H_{p^{e_p}}$ and $H_{p^{e_p-1}}/p$, giving (19) with the stated separate bound on $\rho$.

The difference $A_{p^{e_p-1}}-A_{p^{e_p}}$ selects valuation exactly $e_p-1$ on $j/a$ when $p\mid a$.
For the other primes $I-A_{p^{e_p}}$ selects the upper bound.
These conditions determine a unique $a$ and cost at most $2^h$ in absolute mean, giving the angular version with $2^h M=o(G)$.
For the alternative using $R$, the removed harmonic weight and the excess preimage weight each cost $O_{\rho_0}(\ell\sum_p p^{-e_p})$ by the same two progression bounds.

### Finite extension and approximation

The retained set contains one and is closed under divisors.
At a prime with $v_p(L)=e-1$ the substitution costs $p^{e-1}\le\varphi(p^e)$, with equality allowed at two.
Multiplicativity and collection therefore preserve all retained values without increasing charge, also for absolutely summable collapsed lists.
Every order dividing $L$ is already prime to $\mathcal H$.
For any extension $y$ the coefficients in (20) give $\sum_{u\mid j}u b_u(y)=y_j$ on the divisors of $L$.
Equal finite dimensions imply invertibility, and a bounded charge sublevel in the coefficient space is compact.
This proves existence and the minimum formula, including $L=1$.
Setting the unused $b_u$ to zero fits the data by divisor closure and costs at most $\sum u|b_u|$ since $\sum_{m\mid u}\varphi(m)=u$.
For $x=S$ and $h\mu+\rho\ell=o(G)$, a bounded ratio of the minimum to $d$ on a subsequence would contradict (2) at a fixed budget once $NG/d\to\infty$.

In (21) the exact finite identity of C147 v265 uses $K=N-1$.
At unequal valuations the local sum cancels, and at equal valuation $h$ it equals $p^h/(1-1/p)$.
The exponent bound in $L'$ includes the last possibly nonzero term, and $N=2$ uses the empty product.
Expanding the square proves the isometry with weight $1/j$.
The full reconstruction follows from the same identity and pairing the omitted terms with a unit vector gives (22) by Cauchy–Schwarz.
Collapse cannot increase charge since $|\mu_{\rm Mob}(a)|\le\varphi(a)$.

For $d/G\le N\le d$ the Euler product contains the harmonic sum through $N-1$, which is $\gg\ell$ eventually.
Equation (10) at one and $\sum_{m\le\sqrt d}\varphi(m)\le d$ give the linear bound for the restricted orders.
The inequality $(u-v)_+\le u^2/(4v)$ gives the other bound $\|x\|_{I_N}^2/(4\tau)$ for $\tau>0$, with zero coefficients at vanishing transforms.
Taking $\tau=\ell$ gives a second absolute degree allowance.
At the associated cutoff (2) bounds the actual error from below and hence forces the upper estimate in (22) to be large.
The direction of (22) leaves the general approximation problem unresolved.

### Radial energy on a progression

I checked (23) for real $m=n/r>1$ and all positive exponents $a$.
The folded Poisson measure of $P_{ar}$ has total mass $d$, total depth $2ar\mu$ and maximum depth $ar g$.
After smoothing its coefficient at $-u$ is $e^{-su}S_{aru}$, including contributions from circle points.
The dyadic scales start at $1/m\ge2/d$.
One exponential supplies $e^{-2u/d}$ and $\sum_s su e^{-su}$ is uniformly bounded by splitting at $su=1$.
Parseval, nonnegative summation and the single layer estimate give (24).

On any selected shallow sublist $W_0\ll\delta_0 F_{1/m}$ by comparability of depths between $1/m$ and $2/m$.
Below density $2d$ one factor is bounded by $O(\delta_0 d)$ and the other has integral at most $2ar\mu$.
Above it the squared density is bounded by four times its squared deviation.
This gives the two terms in the bound for $\|W_0\|_2^2$.
For $|y_i|\le h_i^b$, the smoothed sum is bounded pointwise by $\delta_0^{b-1}W_0$ and removing its smoothing below $m$ costs at most $e$ in norm.
The power series triangle inequality then costs $O(\sqrt m\,\|W_0\|_2(m\delta_0)^{b_0-1})$ since $m\delta_0\le1$ and the factorial series converges.
Squaring gives the exponents $2b_0-1$ and $2b_0$ in (25).

For deeper roots the damped squared norm extends to all frequencies before expansion into pairs.
Absolute convergence follows from the exponential damping.
At most $4d\,ar\mu$ ordered pairs contain a depth above one, and their presence implies $nag>m$, allowing the full logarithmic cost.
For the other pairs let $s/2<h_i\le s$ for the larger depth.
After writing both differences as integrals, the sum $\sum_{u\ge1}u z^u=z/(1-z)^2$ in the integrand has modulus bounded by a constant times $((2/m+x+y)^2+|t|^2)^{-1}$.
Integration at zero angular distance costs $O(\log(2ms))$ and at distance at least $s$ costs $O(s^2/|t|^2)$.
This gives (26), with $ms<2nag$ and $s\le2$ supplying the smaller logarithm in (23).

For $h_l\le s$, the kernel of depth $s+h_l$ controls the angular fraction after multiplication by $s$.
Each summand in $F_s(t)$ is comparable to its value at $\theta_i$ within distance $s$, also for depths above four.
Integrating on these arcs gives the bound by $\int N_s F_s$.
On $F_s\le2d$ this costs $O(ds k_s)$ and on the complement $N_s\ll sF_s$ gives $O(s\|F_s-d\|_2^2)$.
Now $\sum s k_s\le2\sum h_i$ and (24) sum the bounds, and division by $r$ restores the original weights.
If $nag\le C$ on the support, Minkowski gives angular cost $O_{D,C}(d(B+\ell/r))$.
Keeping the logarithm on each removed progression and at $r=1$ gives the more general sufficient condition following (23).

### Two choices of primes

In (27) either house hypothesis implies $ng=o(1)$.
The ratios of the two terms of $P_0/C$ to $n$ are $O(\sqrt{\mu G})$ and $O((G^2\ell/d)^{1/3})$, both vanishing, while $P_0/\sqrt n\to\infty$.
The coefficient below the leading one in C911 (3) gives $T_{pu}-T_u\in p\mathbb Z$ for every $u$.
An exterior occurrence has the interior mate of the same phase, giving differences $2\sinh(jh_i)$ and $2(\cosh(jh_i)-1)$ times that phase to power $j$.
Thus $|T_j-S_j|\ll j\mu$ below $n$.
Applying (10) at $p$ for $pu$ and at one for $u<n/p$ gives the displayed trace estimate.
Here $n\mu=o(\sqrt{dn\mu})$, and for $p\ge P_0$ the two square roots divided by $p$ are at most $1/C$ and $C^{-3/2}$.
A sufficiently large absolute $C$ therefore forces equality of the traces.

Both series meet the coefficient bound in (25) on the exterior sublist with $\delta_0=g$.
The squared errors are $O(d((ng)^{2b_0-1}\mu+(ng)^{2b_0}(\ell+\mu)))=o(dG)$ with $b_0=1,2$ respectively.
Below $n$ the large prime progressions are disjoint, and the factorial estimate gives $\sum_{\sqrt n<p<n}1/p\le4$.
Primes at least $n$ do not affect the extension map at the cutoff.
That bounded map fixes the traces, so its difference from the identity on the selected moments costs $o(\sqrt{dG})$.
The remaining map has the same error bound by (12) or (23).
Composing the two bounded maps proves the assertion with collapse at the entire enlarged family.

For (29), through $a\le d/\gamma$ the individual estimate and (23) cost $O(d\ell^{b-1}(\ell+a\mu))$.
The weighted constant sum is $O(1/\gamma)$ and the weighted $a\mu$ sum is $O(\mu\log(1+d)/\gamma^2)=O(\ell/\gamma)$.
Beyond this range the trivial moment bound $d$ and the tail $O(1/(d\gamma))$ cost $O(d\ell/\gamma)$.
The weighted coefficient sum is at most $2(1+D)$ in each specified class, so the resulting $E_j$ controls all its mixtures at once.

For fixed $\gamma$ and $y$, distinct primes at least $\sqrt n$ have disjoint progressions below $n$, so at least half the primes cost at most twice the mean.
Here $b=2$ controls both lists and $b=1$ gives the folded selection.
The removed energy is $O_D(c_2dG)$, and $\rho\le h/y\ll c_2\gamma G/\ell^b$ makes the repeated retained contribution the same order by (29).
The choice precedes the correction and extra deletions.
The prime count at modulus one gives $|\mathcal P|\asymp y/\ell$ uniformly since $\log y\asymp\ell$ throughout the interval.
Even the allowance at $\gamma=\mu$ and $b=2$ divided by $G/\mu$ is $\gg\mu^2y/\ell^3\to\infty$ since $\mu\gg\ell^{-3}$ and $y\gg\sqrt{d/\ell}$.
Integer rounding thus preserves the divergence.
For a prescribed family, each of its primes in $J$ requires its own covering divisor in (18), leaving its measure cost in that estimate.

### Evidence and limits

I checked the cited decisions and the applicable findings at their actual interfaces.
The first 39,624 bytes of v192 match the SHA-256 in R2323 exactly.
The mathematical bodies through their last lines with a single final LF also reproduce the recorded review digests for C933 v35, v177, v178, v180, v181, v183, v186 and v188, C345 v987 and v989 and C147 v255 and v265.
I used the separate coverage of the determinant bound in R2306 and checked the current substitutions in the boundary and energy arguments.
I found the local source evidence sufficient for these uses.
Den09 v1 supplies total logarithmic measure with probability Haar normalization, and Hay59's centered formula includes boundary zeros.
The height wording flagged in Den09 and the electronic display issue in Hay59 do not affect those formulas.
Bell's 2017 notes give the primitive orbit and integrality, with irreducibility accepted at statement depth.
I checked the recorded Smyth threshold, discriminant and resultant conventions and Kedlaya's Spring 2007 Theorem 4 at modulus one.
The latter supplies an asymptotic at statement depth and gives no numerical threshold here.
I did not re-audit the original publications or the full proofs of all earlier Claims.

The final contradiction test requires an upper estimate on the same records with the same admissible data at the indicated cutoff.
The alternative $NG/d\to\infty$ eventually includes that cutoff for any fixed $D,k$.
The original cost bound alone has yet to supply the extra angular hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v194 Scope](../../claims/Yin_C_G0933_v194.md#origin) | I distinguished the role of v192 from the new comparison and the open question. |
| [Finding](#finding) | [C933 v194 Statement](../../claims/Yin_C_G0933_v194.md#statement) | I checked (1) through (3), the two mixture classes, the moving data and the order of quantifiers. |
| [Finding](#finding) | [C933 v194 Collapse](../../claims/Yin_C_G0933_v194.md#orbits) | I checked (4), its converse and convergence after grouping. |
| [Finding](#finding) | [C933 v194 Rotations](../../claims/Yin_C_G0933_v194.md#rotations) | I checked (5) and (6), the selected primes, disjointness and absolute budgets. |
| [Finding](#finding) | [C933 v194 Positive terms](../../claims/Yin_C_G0933_v194.md#positive) | I checked the operators, all sign and parity cases, integral grouping and (7) through (8). |
| [Finding](#finding) | [C933 v194 Signed pair](../../claims/Yin_C_G0933_v194.md#pair) | I checked cancellation, common normalization, the resultant and real approximation. |
| [Finding](#finding) | [C933 v194 Powered lists](../../claims/Yin_C_G0933_v194.md#cost) | I checked the damping, discriminant sign, individual powers and endpoints in (9) and (10). |
| [Finding](#finding) | [C933 v194 Extension](../../claims/Yin_C_G0933_v194.md#lift) | I checked the exact norms, error terms, common cutoff and single divisor constants in (11) through (14). |
| [Finding](#finding) | [C933 v194 Discriminants](../../claims/Yin_C_G0933_v194.md#deficit) | I checked divisibility and the recovery of the reciprocal sum bound. |
| [Finding](#finding) | [C933 v194 Angular lists](../../claims/Yin_C_G0933_v194.md#angular) | I checked the two orders of projection, the squarefree count and (15) and (16). |
| [Finding](#finding) | [C933 v194 Weighted deletion](../../claims/Yin_C_G0933_v194.md#cover) | I checked the invariant values, convexity, change of index and (17) and (18). |
| [Finding](#finding) | [C933 v194 Prime powers](../../claims/Yin_C_G0933_v194.md#powers) | I checked the column substitution, truncated valuations and both angular extensions under (19). |
| [Finding](#finding) | [C933 v194 Finite extension](../../claims/Yin_C_G0933_v194.md#orders) | I checked charge reduction, the inverse, attainment and divergence in (20). |
| [Finding](#finding) | [C933 v194 Approximation](../../claims/Yin_C_G0933_v194.md#transform) | I checked (21) and (22), both choices of coefficients and the direction of the error estimate. |
| [Finding](#finding) | [C933 v194 Progression energy](../../claims/Yin_C_G0933_v194.md#radial) | I checked (23) through (26), dyadic summation, both depth ranges and the angular consequences. |
| [Finding](#finding) | [C933 v194 Large primes](../../claims/Yin_C_G0933_v194.md#large) | I checked (27), trace equality, both series and composition at the cutoff. |
| [Finding](#finding) | [C933 v194 Selection](../../claims/Yin_C_G0933_v194.md#selection) | I checked (28) and (29), uniformity within each class, the prime count and the diverging ratio. |
| [Finding](#finding) | [C933 v194 Limits](../../claims/Yin_C_G0933_v194.md#limits) | I checked the sufficiency test and the cost of covering prescribed primes. |
| [Finding](#finding) | [C933 v192 Boundary and folded estimates](../../claims/Yin_C_G0933_v192.md#statement) | I checked (1), (2) and (4) with the actual comparator and auxiliary restrictions. |
| [Finding](#finding) | [C933 v192 Three maps](../../claims/Yin_C_G0933_v192.md#torsion) | I checked primitive orbits and the positive comparison used in the boundary estimate. |
| [Finding](#finding) | [C933 v192 Pair inequalities](../../claims/Yin_C_G0933_v192.md#pair) | I checked (7) for the integral pair at a common degree bound. |
| [Finding](#finding) | [C933 v192 Scaling](../../claims/Yin_C_G0933_v192.md#weights) | I checked (13), normalized cancellation and uniformity in the denominator. |
| [Finding](#finding) | [C933 v192 One projection](../../claims/Yin_C_G0933_v192.md#rotations) | I checked the empty comparator hypothesis for deletion of a single divisor. |
| [Finding](#finding) | [C933 v192 Fourier convention](../../claims/Yin_C_G0933_v192.md#fourier) | I checked inversion, the factor two and the projected trial. |
| [Finding](#finding) | [C933 v192 Single cutoff](../../claims/Yin_C_G0933_v192.md#cutoff) | I checked the rounded left endpoint and monotonicity in (4). |
| [Finding](#finding) | [C933 v192 Decision](../../claims/Yin_C_G0933_v192.md#decision-signed-cyclotomic-comparisons) | I checked the selected scope and evidence for the v192 inputs. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction from all integer polynomials and the norm descent. |
| [Finding](#finding) | [C933 v178 Full powers](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the degree, measure and distinctness assertions for all exponents. |
| [Finding](#finding) | [C933 v178 Prime asymptotics](../../claims/Yin_C_G0933_v178.md#primes) | I checked the prime count used on the moving intervals. |
| [Finding](#finding) | [C933 v183 Gram determinant](../../claims/Yin_C_G0933_v183.md#statement) | I checked the length and normalization at twice the degree. |
| [Finding](#finding) | [C933 v183 Functional](../../claims/Yin_C_G0933_v183.md#approximation) | I checked (10) with real trials and the Fourier energy convention. |
| [Finding](#finding) | [C933 v183 Kernel](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked (14) for the logarithms of both lists including circle roots. |
| [Finding](#finding) | [C933 v186 Growth](../../claims/Yin_C_G0933_v186.md#statement) | I checked both bounds in (1) on shrinking records. |
| [Finding](#finding) | [C933 v186 Angular change](../../claims/Yin_C_G0933_v186.md#density) | I checked the absolute mean estimate (5) for each power and the use of (8) in v192. |
| [Finding](#finding) | [C147 v7 Divisor formula](../../claims/Yin_C_G0147_v7.md#sampling) | I checked inversion for the full primitive sum. |
| [Finding](#finding) | [C147 v10 Local values](../../claims/Yin_C_G0147_v10.md#characters) | I checked multiplicativity and the three prime power cases. |
| [Finding](#finding) | [C345 v987 Damped energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for one squarefree layer at the original degree parameter. |
| [Finding](#finding) | [C147 v265 Orthogonality](../../claims/Yin_C_G0147_v265.md#transform) | I checked (18) for every finite cutoff including the empty prime product. |
| [Finding](#finding) | [C147 v255 Poisson measures](../../claims/Yin_C_G0147_v255.md#density) | I checked the folded points and boundary masses before smoothing. |
| [Finding](#finding) | [C911 v1 Trace congruence](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at every positive index for the coefficient below the leading one. |
| [Finding](#finding) | [C917 v3 Radial pairs](../../claims/Yin_C_G0917_v3.md#trace) | I checked equal phases and the two differences from actual traces. |
| [Finding](#finding) | [Den09 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient and unit circle convention in Section 1. |
| [Finding](#finding) | [Bel17 Primitive orbits](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization, degree, integrality and the irreducibility statement on pages 3 and 6–7. |
| [Finding](#finding) | [Ked07 Primes](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 at modulus one for the asymptotic count. |
| [Finding](#finding) | [Smy71 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 in the record reduction. |
| [Finding](#finding) | [Smy08 Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the root product convention in Section 9. |
| [Finding](#finding) | [JT26 Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient and absolute value convention in Section 2. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered sign and boundary zero convention used in v192. |
| [Finding](#finding) | [C933 v181 Prediction](../../claims/Yin_C_G0933_v181.md#linear) | I checked the passage from (7) to the lower bound in v186. |
| [Finding](#finding) | [C345 v989 Width](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) with $d$ shifts for the upper bound in v186. |
| [Finding](#finding) | [C933 v188 Displacements](../../claims/Yin_C_G0933_v188.md#lists) | I checked the free lists in v192 (6) at the common normalization. |
| [Finding](#finding) | [C933 v177 Evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked (3) at interior and reflected roots in the pairing. |
| [Finding](#finding) | [C933 v180 Density bound](../../claims/Yin_C_G0933_v180.md#weights) | I checked the displacement penalty used by v186. |
| [Finding](#finding) | [R2323 Boundary evidence](Yin_R_G2323_v1.md#finding) | I checked the exact v192 input and the coverage of the boundary, pair and folded estimates. |
| [Finding](#finding) | [R2306 Prediction evidence](Yin_R_G2306_v1.md#finding) | I checked the independent coverage of v181 (7). |
| [Finding](#finding) | [R2307 Kernel evidence](Yin_R_G2307_v1.md#finding) | I checked the coverage of v183 (10) and (14). |
| [Finding](#finding) | [R2309 Growth evidence](Yin_R_G2309_v1.md#finding) | I checked the scope for v186 (1), (5) and (8). |
| [Finding](#finding) | [G0002 Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the scope of the final sufficiency implication for unrestricted total measure. |
