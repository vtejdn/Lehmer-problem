---
author: Yin
---

# Independent review of rational traces with one separated root in C998 v2

## Finding

At 2026-12-30T10:19 UTC I found no mathematical gap in (1) through (3) or their stated consequences under the hypotheses of [C998 v2](../../claims/Yin_C_G0998_v2.md#statement).
This finding covers the entire working file `mathematics/claims/Yin_C_G0998_v2.md` at SHA-256 `594058468AC255985A25941364E2950134A9B6482A7610CD5F181EF59E107183`, including the boundary example and the implication proposed for two roots.
Sheng Yin is the human author of this record.
I reviewed as a separately delegated agent in a fresh isolated context and took no part in developing the proof.
I received the fixed input, scope, task context and applicable rules without proposer dialogue or defenses.
I formed my findings from the candidate and the relevant mathematical bodies with assessment history withheld before consulting the earlier decisions, source evidence and review findings.
This is an intermediate proof review and gives no Task verdict.

### Inputs and rationality

The total logarithmic Mahler measure uses natural logarithms and includes the leading coefficient and every root multiplicity.
In bounded degree the coefficient bounds $e^\mu\binom dj$ give finiteness, so $d\to\infty$.
Irreducibility and positive measure exclude the fixed points of inversion, and inverse pairing gives even degree and the product with factors $1-\alpha_i z$.
For the strict records in C933 v35, below $\log 2$ a zero root or a proper positive-measure factor contradicts the strict drop, and both endpoint coefficients have modulus one.
The threshold in Smy71 applies eventually to the nonzero algebraic integer of positive measure and yields reciprocity with constant one.
For $K=\mathbb Q(\alpha)$ and $E=\mathbb Q(\alpha^n)$, all extensions of a fixed embedding of $E$ give the same modulus on $\alpha$.
Thus the unit $\gamma=\mathrm N_{K/E}\alpha$ has minimal polynomial of measure $\mu/[E:\mathbb Q(\gamma)]>0$, impossible in smaller degree even at equality with the record.
This verifies the initial hypotheses for those inputs.
Uniqueness and (H) are additional assumptions.

Extracting the term with index $j+t$ gives exactly $\binom{j+t}t\binom{d-j-t}{k-t}$ in (7).
Only moments through $k$ enter, so rationality of these moments makes $W$ rational even for complex weights with no algebraicity assumption.
The formal series $-zP'/P$ has integral coefficients and gives $T_j$ for $j>0$, while $T_0=d$.
For the power weights with $T_a\ne0$, $1\le |T_a|\le d e^{as}$ gives $\sum_i|u_i|\le d e^{as}$ and $|u_*|\ge1/d$.
Their moments are $T_{a+t}/T_a$ and their cost is at most $2\log d+a\mu$, so a fixed $C_0$ suffices under the stated growth bound.
The uniform weights satisfy (Q) already for $C_0=1$.

### Disk and binomial estimates

On the circle the reflected factors have moduli $|1-\bar c_i z|$ after the exterior moduli and the leading coefficient enter $e^{m(Z)}$.
The squared factor identity costs at most $(t_i+2/d)/2$ in each log upper bound and also holds at a boundary zero before taking logarithms.
The damped series converges absolutely and Cauchy–Schwarz uses the common weight $e^{-2j/d}/j$ with sum at most $\Lambda$.
There are at most $d$ factors, so the fixed displacement costs at most one in (4).
For $P$, reflection bounds each unequal root distance by $|1-\bar c_i c_j|$ times the two exterior factors.
With $\rho=e^{-1/d}$, smoothing costs $\log(1/\rho)$ per ordered unequal pair and the diagonal costs at most $d\Lambda$.
The integral discriminant has modulus at least one, yielding $E_d(c)\le 2(d-1)\mu+d-1+d\Lambda$ as in C345 v108 (3).
This proves (5) including the coefficient bound.
Since $e^{-s}\to1$, the logarithm about zero exists beyond radius $3/4$ eventually.
Its real part there has mean zero and positive part bounded by $O(B)$, giving $|a_j|(3/4)^j=O(B)$.
Both geometric sums at ratio $2/3$, including the derivative sum, give (6).

Uniqueness forces a real extremal root.
Changing its sign by $P(-z)$ preserves all power fields and multiplies the moment of order $t$ by $(-1)^t$.
The simultaneous substitutions give $\widetilde F_{-x}(z)=F_x(-z)$ and the scalar $(-1)^k\lambda$ for $Q(-z)$.
Coefficient signs preserve local maxima, reflection preserves each measure, and row and column signs preserve the Gram determinant.

In the binomial mixture the factorial integrals give $\Pr(V=k-t)=H_{jt}/\binom{d+1}k$, with $\binom{d+1}k/N=(d+1)/(L+1)\le2$.
For $p=1-e^{-s}$ and $a=kp/(L+2)$ the change of variable used to derive (8) absorbs the exponent $L+2$ and leaves $(1+a)^{-(L-j+1)}$.
Indeed $1-px\le e^{-px}$ and $(L+2)\log(1+ax)\le kpx$.
Eventually $L+2\le d$, $p\ge s/2$, $a\le1$ and $\log(1+a)\ge\eta s/4$.
Using $|T_t^u|\le e^{C_0B+st}$ proves (8) even at $j=0,L$.
For each remaining root, $s-\Delta\ge0$ controls all its powers through $k$ and the disk sum costs a factor $L+1$, giving (9).

### The leading coefficient and common divisors

With $\beta=e^s$, $r=\beta L/k$ and $b=\beta+r$, we have $1\le r\le2/\eta$, $b\ge2$ and $dr/b=L$.
The real and paired quadratic factors have nonnegative coefficients, including the deterministic factor $rz$.
After normalization each variable has second moment about one at most one, so independence gives variance at most $d$.
Logarithmic differentiation of $P(b)=b^dP(1/b)$ and (6) give mean $L+O(B)$.
The variance bound puts mass at least $3/4$ within $2\sqrt d$ of the mean, so some $j_0=L+O(B)$ has mass at least $3/(4(d+1))$.

C993 v1 (4) applies at power one with measure ceiling one.
Both members of an inverse pair give the same cosine and the limiting law has no atom at two, so the exceptional arc can have at most $\eta d/4$ roots eventually.
The arc contains both members of each nonreal conjugate pair that it meets.
Outside it, $\beta-\operatorname{Re}\gamma\ge\beta(1-\cos\delta)$ bounds both the linear coefficient and the constant term of every selected quadratic away from zero.
The bounds on $r$ and the root moduli then bound all adjacent ratios in either direction in terms of $\eta$, including those of the selected real factors.
Along the path to $L$, both the exponent and unused degree are at least $\eta d/2$ since $B=o(d)$.
Removing the exceptional degree leaves at least $\eta d/4$ units of each type, hence at least $\eta d/8$ choices of factor in either direction.
Each resulting choice has at most $d$ predecessors, so the loss per step is bounded in terms of $\eta$.
This verifies the adaptation of the adjacent count to quadratic factors and gives mass at least $e^{-O_\eta(B)}$ at $L$.

The identity $r^LP^{[L]}(\beta)=P(b)\Pr(Y=L)$, positivity, (6) and $b^d\ge N\beta^kr^L$ give (10).
By (Q) the combined ratio of the other terms to the leading contribution is at most $\exp(-k\Delta+O_{\eta,C_0}(B))$.
Since $B=o(A)$ and $A\le d\Delta$, this tends uniformly to zero even with arbitrary phases.
Thus (11) gives exact degree $L$.

After clearing rational denominators by $D$, the primitive polynomial $DW/g$ has finite maxima one and $g\le D|w_J|$.
The ratio of the last to the first nonzero coefficient cancels $D$ and $N$, proving (12) with no bound on denominators.
For $W_k/d$, taking $D=d$ gives the actual content $g_k$.

The binomial normalization follows by cancelling factorials in $H_{jt}\binom d{j+t}=N\binom Lj\binom kt$.
Reversing $q$ of length $d+1$ gives $v^*=D_0^*(E)q$ with reversal at the prescribed bound $k$ even if $T_k^u=0$.
Both shift products use indices through $j+2k\le d$ for $0\le j\le L-k$.
Commutation and reversal make $D_0^*(E)v$ symmetric on that interval.
For $J\ge k$ its first nonzero entry is $v_J$ at $J-k$ since $T_0^u=1$.
Hence $2(J-k)\le L-k$, and $J<k$ already gives $J\le d/2$.
This proves (2), and this shift argument alone allows $J=L$ when $k=L$.

### Recovering a block at the midpoint

The substitution $t\mapsto k-t$ in (7) reverses both binomial factors and uses $p_{d-j-t}=p_{j+t}$.
It gives $z^LF_x(1/z)=x^k F_{1/x}(z)$, so the normalized dominant term is $F_y/N$.
Reversal preserves the circle supremum even if a coefficient vanishes at an end.
Applying (9) before reversal gives (13) also for interior roots, without estimating powers of their inverses.
The reversed polynomial $U$ has exact degree $\ell=L-J$.

At $z=y+h$, the argument of $P$ is $y+h/(1+v)$, giving the factor $\binom{d-j}k/N$ in (14).
For $j\le d/4$ every factor of $\binom dj/\binom Lj$ is at most four.
The circle of radius $s/2$ around $y$ lies in the disk since $1-e^{-s}\ge s/2$.
For $j>\ell$ the Taylor coefficients of $U$ vanish.
On the smaller radius $s/32$, Cauchy's bound from (13) and (14) therefore costs $4^{-j}$ for the omitted terms through $d/4$.
The bound from (5) costs $16^{-j}$ above $d/4$.
The first sum decays faster than $e^{-\eta d\Delta/2}$ since $B=o(d\Delta)$ and $k\ge\eta d$, and the second decays exponentially in $d$ since $B=o(d)$ and $\Delta\to0$.
On the full disk the retained Taylor terms cost at most $e^{O(B)}(4/s)^\ell$, giving (16) also for $\ell=0$.

For $T=d\Delta s$, the identity $A=Ts/\log(2/s)$ gives $B=o(T)$ and $T=o(d)$.
The disk automorphism maps $|\zeta|\le1/128$ back within $2s/127$ of $y$.
On $|z|\le1/2$ the bounds $1-y^2\ge s$, $1-|z|^2\ge3/4$ and $|1-yz|\le3/2$ give $1-|\zeta|^2\ge s/3$.
The composition is holomorphic past the closed disk for each input since $y<1$.
For these $z$ with $1/128\le|\zeta|\le1$, the inner weight is $\log(1/|\zeta|)/\log128\ge s/(6\log128)$ by $-\log u\ge1-u$ for $u=|\zeta|^2$.
Inside the inner circle (15) applies directly.
Multiplying by the saving $\eta d\Delta/2$ gives $\rho_\eta T$, so (17) implies (18).

Under (17), $n=\lfloor\rho_\eta T/4\rfloor$ satisfies $B=o(n)$, $n=o(d)$ and $\ell=o(n)$ since $\log(4/s)\to\infty$.
For $\ell<j\le n$, the integer $p_j=[z^j]R$ has modulus at most $\exp((\log 2-2)\rho_\eta T/4)<1$.
Taking the last nonzero $p_{r_0}$ through $\ell$ leaves the full gap through $n$.
The $t=0$ term of $w_{r_0}$ is nonzero and the successive ratios $(k-a)/(d-r_0-a)$ are at most $k/(d-r_0)$.
Uniformly for $t>n-r_0$ and $r_0>0$, $x=t/r_0\to\infty$ gives $\log\binom{r_0+t}t/t\le\log(e(1+x))/x=o(1)$.
For $r_0=0$ the binomial factor is one.
Since $e^sk/(d-r_0)\le2/3$ eventually, the tail in (19) is bounded by $e^{O_{C_0}(B)}$ times a geometric tail beginning at order $n-o(n)$.
It tends to zero, forcing $w_{r_0}\ne0$ although $r_0\le\ell<J$.

The contradiction applies to any violating subsequence of choices, including $k=d/2$.
As $\log(4/s)\le2\log(2/s)$, it gives $s\ell>\rho_\eta A/8$ and (12) gives $\eta\rho_\eta A/32-O_{\eta,C_0}(B)$.
Absorption uses only $B=o(A)$, so $C_0$ can affect the starting point while the final lower constant depends only on $\eta$.

### Transfer to all places

Since $W$ is nonzero and rational of degree $L<d$, irreducibility over $\mathbb Q$ excludes every root of $P$ from its zero set.
Thus $Q_\sigma(\alpha)=\sigma(\lambda)\alpha^kW(\alpha)\ne0$ at every such root.
All embeddings preserve the low coefficients, the constant one and the degree bound, including a drop in degree by leading cancellation.
Only a field of definition of $\lambda$ is needed.

At a prime of ramification index $e$ and residue degree $f$, the weight $ef/[K:\mathbb Q]$ converts $-\operatorname{ord}_{\mathfrak p}(x)\log p/e$ to $-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p/[K:\mathbb Q]$.
Local degrees add correctly under extension, and the mean at infinity counts both embeddings of a complex pair.
For $\mathcal R=\operatorname{Res}(P,Q)$ the finite norm bound is $\|Q\|_v^d$ since $P$ is integral and every determinant term has $d$ coefficients of $Q$.
This also holds for $Q=1$.
Negating the finite sum by the product formula gives exactly (20).

In C933 v192 (6) and (9) take $X=P$, $Y=Q_\sigma$, $n=2d$, both auxiliaries equal to one and Taylor cutoff $k$.
The sum of degrees is at most $n$, the auxiliary costs vanish and $1\le k\le n$.
The logarithm of the quotient at zero has order at least $k$, so the Taylor energy is zero.
By centered Jensen the distinct interior depths are bounded by $\mu+m(Q_\sigma)$ with multiplicity allowed on the right, and circle roots give zero depth.
The resultant enters as $+2\log|\sigma\mathcal R|/n$.
Averaging with this sign and applying (20) costs at most $\mathfrak m_f(Q)$ on the right.
Since $2d/k\le2/\eta$, both parts of $M$ are nonnegative and $\mu\to0$, this yields (21) uniformly in the field.

For each minimizing list the undamped energy is $2d a_Z$ and the displacement cost in (4) is at most $a_Z/40$.
These estimates include an empty list.
Averaging the square roots by Cauchy–Schwarz, using (21) and adding the finite term gives $h_{\rm coeff}(P)+h_{\rm coeff}(Q)\ll_\eta 1+M+\sqrt{d\Lambda(1+M)}$.
At each place both maxima are at least one, so the difference costs at most their product times two at infinity and their product at finite places.
The shift preserves every maximum and the product formula cancels $\lambda$.
This proves (22) with no scalar restriction beyond $\lambda\ne0$ and algebraicity.
For $1+M\le d\Lambda$ the square root dominates the linear term and squaring gives (3).
For $1+M>d\Lambda$ the conclusion follows from $A=o(d)$.
Replacing $W_k/d$ by $W_k$ only rescales the scalar.

### Consequences and limits

C933 v186 (1) uses the same $d$ shifts in length $2d$ and subtraction $2\mu$.
In C933 v181 the even auxiliary integer is asymptotic to $(2/\mu)^{1/3}$ and the next log ratio is at most $G$, yielding the coefficient $1/512-o(1)$ in the lower bound.
C345 v989 (9) at width $d$ and absolute discriminant at least one give $G\le\Lambda+(2-2/d)\mu$.
Thus $G\to\infty$ and $\Lambda/G$ is bounded below away from zero.
After division by $G$, (3) gives a lower bound for $M/G$ of the form $c_\eta(A/B)^2\Lambda/G-1/G$, which diverges however slowly (H) holds.
For a Salem input $s=\Delta=\mu$ and the Gram bounds give $\mu\gg\Lambda^{-3}$, hence $\log(2/\mu)=O(\log\Lambda)$.
Consequently $A/B\gg\sqrt d/(\Lambda^{10}\log\Lambda)\to\infty$ and (1) gives $h_{\rm coeff}(W)\gg_\eta d\mu^3/\log(2/\mu)$.

For $1+z^d$ with $d$ a power of two, only the two endpoint terms survive, giving $N(1+x^kz^L)$.
The rotated roots have $T_k=0$ for $0<k<d$, so $W_k=g_k=dN$.
The integral output $1+z^k+z^d$ has zero finite cost and circle supremum at most three, and at $2k=d$ the displayed factorization puts every root on the circle.
The input has zero measure, equal moduli and degree loss at power $2d$.

For the two-root question the reversed trace divided by $Ne^{ks}$ has the specified pair with phases $e^{\pm ik\theta}$ and reciprocal arguments $y,\bar y$.
The other terms together have maximum coefficient modulus at most $\exp(-\eta cds+O(B))$, negligible against a uniform $e^{-o(ds)}$ since $B=o(ds)$.
The proposed inequality would therefore bound the maximum coefficient modulus of $W_k$ below by $Ne^{ks-o(ds)}$ and guarantee nonvanishing.
For $W_k/d$ the shift argument still gives $J\le d/2$, and the moment bound for (8) needs only the largest modulus.
Comparing the maximum with the first nonzero coefficient then gives at least $\eta\delta ds/4-o(ds)$ in logarithmic height since $L-J\ge\delta d$ and $\log d=o(ds)$.
The pair estimate itself remains open.
Likewise $A=o(d)$ leaves the earlier linear trace question open.
For algebraic $Q\ne P$ of degree at most $d$ with $Q(0)=1$, C993 v2 (3) gives $\operatorname{ord}_0(P-Q)\ll d(1+\mathfrak m(Q))/G$.
This precludes agreement to a fixed positive fraction of $d$ with height $o(G)$ even along a subsequence.
The candidate proves the stronger divergence of $\mathfrak m(Q)/G$ for the specified quadratures under (H) and supplies no general construction or separation theorem for strict records.

### Evidence and source limits

I found adequate local source evidence for the uses above.
I accepted Den09 v1, Section 1, for the total root formula, BGH21 v5, Section 2, for local normalization, and Hay59, Part I, Section 1.2, (1.2), for the centered formula including circle zeros.
The candidate avoids the scalar height error recorded for Den09 and uses the centered formula supported by the Hay59 proof despite the defective general display.
I checked the recorded Smy71 threshold and JT26 resultant convention at the earlier interfaces.
C345 v940 proves the finite annulus inequality by rational slopes, and [R1883](Yin_R_G1883_v1.md#source-completeness-and-prior-evidence) records the source check for analytic functions on annuli.
I used these retained inspections without re-auditing the original publications.

I checked the selected proved decisions and the relevant independent findings for the ten cited Claim versions.
With LF line endings and one final newline, the mathematical bodies preceding assessment history reproduce the working digests in [R2845](Yin_R_G2845_v1.md#finding), [R2835](Yin_R_G2835_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2213](Yin_R_G2213_v1.md#finding), [R2222](Yin_R_G2222_v1.md#finding), [R2309](Yin_R_G2309_v1.md#finding), [R2323](Yin_R_G2323_v1.md#finding), [R2831](Yin_R_G2831_v1.md#finding) and [R1883](Yin_R_G1883_v1.md#finding).
For C345 v108 I checked the discriminant argument directly and compared the dated finding and binding in [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) without assuming byte identity.
I also checked the supporting interfaces for the two Gram bounds, the free displacements and the valuation weights against [R2306](Yin_R_G2306_v1.md#finding), [R2286](Yin_R_G2286_v1.md#finding), [R2314](Yin_R_G2314_v1.md#finding) and [R2203](Yin_R_G2203_v1.md#finding).
These earlier results enter at the indicated scopes only.
I did not repeat the complete earlier proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C998 v2 statement](../../claims/Yin_C_G0998_v2.md#statement) | I checked all hypotheses, (Q), (H), (1) through (3), uniformity, the comparison with G and the Salem case. |
| [Finding](#finding) | [C998 v2 context](../../claims/Yin_C_G0998_v2.md#origin) | I checked the connection to the earlier trace question and the agreement estimate. |
| [Finding](#finding) | [Disk estimates](../../claims/Yin_C_G0998_v2.md#disk) | I checked reflection, damping, the discriminant, the analytic logarithm and (4) through (6). |
| [Finding](#finding) | [Binomial average](../../claims/Yin_C_G0998_v2.md#upper) | I checked signed reflection, the mixture law and the uniform bounds (7) through (9). |
| [Finding](#finding) | [Last coefficient](../../claims/Yin_C_G0998_v2.md#leading) | I checked concentration, the count for both factor degrees, dominance and (10) through (11). |
| [Finding](#finding) | [Content and reversal](../../claims/Yin_C_G0998_v2.md#content) | I checked (12), rational denominators, the two full shift windows and the bound on J. |
| [Finding](#finding) | [Derivative recovery](../../claims/Yin_C_G0998_v2.md#reverse) | I checked reversal before estimation, the binomial ratio and both Taylor ranges in (13) through (16). |
| [Finding](#finding) | [Integer coefficients](../../claims/Yin_C_G0998_v2.md#gap) | I checked (17) through (19), the interpolation weight, rounding, integer vanishing and the uniform contradiction. |
| [Finding](#finding) | [Absolute height](../../claims/Yin_C_G0998_v2.md#places) | I checked coprimality at every embedding, the signed resultant, the energy estimate and both cases after (22). |
| [Finding](#finding) | [Cyclotomic example](../../claims/Yin_C_G0998_v2.md#boundary) | I checked the exact trace, its content, the output heights and the failed hypotheses. |
| [Finding](#finding) | [Two-root question](../../claims/Yin_C_G0998_v2.md#limits) | I checked the proposed implication, its smaller range of indices and the limits of the conclusions. |
| [Finding](#finding) | [C998 v1 definitions](../../claims/Yin_C_G0998_v1.md#statement) | I matched the subset coefficient and both polynomial heights in (1) and (2). |
| [Finding](#finding) | [C998 v1 trace](../../claims/Yin_C_G0998_v1.md#trace) | I checked the integral coefficient formula and the scale of the open question. |
| [Finding](#finding) | [C998 v1 difference](../../claims/Yin_C_G0998_v1.md#disk) | I checked (8) for distinct constant-one polynomials over a common field. |
| [Finding](#finding) | [C998 v1 example](../../claims/Yin_C_G0998_v1.md#boundary) | I checked the endpoint extraction before summing over the roots. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the exact strict decrease in (9), unit endpoints, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C904 v279 heights](../../claims/Yin_C_G0904_v279.md#statement) | I matched the projective maximum at each place and scalar invariance. |
| [Finding](#finding) | [C904 v285 heights](../../claims/Yin_C_G0904_v285.md#statement) | I matched (1) with the absolute Mahler height for one variable including denominators. |
| [Finding](#finding) | [C933 v186 determinant](../../claims/Yin_C_G0933_v186.md#statement) | I checked the assumptions and both bounds in (1) at length twice the degree. |
| [Finding](#finding) | [C345 v108 discriminant](../../claims/Yin_C_G0345_v108.md#phases) | I checked the reflected list and the damping in (3) for the stated integral input. |
| [Finding](#finding) | [C993 v1 hypotheses](../../claims/Yin_C_G0993_v1.md#statement) | I checked the measure ceiling and the power degree requirement. |
| [Finding](#finding) | [C993 v1 phases](../../claims/Yin_C_G0993_v1.md#angles) | I checked (4) at power one and the continuous majorant for the exceptional arc. |
| [Finding](#finding) | [C993 v1 adjacent sizes](../../claims/Yin_C_G0993_v1.md#count) | I checked how the linear count changes for factors of degree two. |
| [Finding](#finding) | [C993 v1 concentration](../../claims/Yin_C_G0993_v1.md#entropy) | I compared the concentration argument with the quantitative transfer over a distance of order B. |
| [Finding](#finding) | [C345 v940 interpolation](../../claims/Yin_C_G0345_v940.md#rates) | I checked finite three-circle convexity for the holomorphic composition on the annulus. |
| [Finding](#finding) | [C933 v192 conventions](../../claims/Yin_C_G0933_v192.md#statement) | I checked the positive logarithm integral for the two constant auxiliaries. |
| [Finding](#finding) | [C933 v192 pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked the factor inequality, (6), the free minimizers and the common parameter twice the degree. |
| [Finding](#finding) | [C933 v192 Taylor comparison](../../claims/Yin_C_G0933_v192.md#taylor) | I checked (9) with zero Taylor energy, unit auxiliaries, distinct depths and the signed logarithm. |
| [Finding](#finding) | [C993 v2 finite places](../../claims/Yin_C_G0993_v2.md#resultant) | I checked (6) with common divisor one, including a constant second polynomial. |
| [Finding](#finding) | [C993 v2 averaging](../../claims/Yin_C_G0993_v2.md#transfer) | I checked the coprime specialization and the order of averaging before bounding the energy. |
| [Finding](#finding) | [C993 v2 agreement](../../claims/Yin_C_G0993_v2.md#statement) | I checked the first unequal coefficient bound (3) and its consequence on every subsequence. |
| [Finding](#finding) | [C933 v181 normalization](../../claims/Yin_C_G0933_v181.md#statement) | I checked the lengths, auxiliary even integer and normalized determinant in (7). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the final inequality using the upper bound on the next prediction ratio. |
| [Finding](#finding) | [C345 v989 shifts](../../claims/Yin_C_G0345_v989.md#statement) | I matched the Gram determinant with the specified shift count. |
| [Finding](#finding) | [C345 v989 upper bound](../../claims/Yin_C_G0345_v989.md#width) | I checked the discriminant and exponent in (9) at width equal to the degree. |
| [Finding](#finding) | [C933 v188 displacements](../../claims/Yin_C_G0933_v188.md#lists) | I checked the free-list estimates (6) and (7), including empty lists. |
| [Finding](#finding) | [C904 v275 local weights](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding and valuation factors in (16). |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 on total logarithms, probability measure and multiplicities. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed normalized height identification is unused. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked Section 2 on integer orders, residue degrees and the weighted convention. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2), the sign at the center and treatment of boundary zeros. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 in the record application. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 resultant product convention for a monic first polynomial. |
| [Finding](#finding) | [R1883 source check](Yin_R_G1883_v1.md#source-completeness-and-prior-evidence) | I checked the recorded annulus hypothesis and the attribution to McM25, Theorem 3.5. |
| [Finding](#finding) | [R2845 trace context](Yin_R_G2845_v1.md#boundary-and-trace) | I compared the content normalization and the distinction between the linear scale and the determinant scale. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conditional bounds with the unrestricted question on total logarithmic measure. |
