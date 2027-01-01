---
author: Yin
---

# Independent review of prescribed coefficients and cyclotomic values in C1038 v2

## Finding

I found no mathematical gap in the two constructions, the simultaneous inequalities or the sharp integrality thresholds of [C1038 v2](../../claims/Yin_C_G1038_v2.md#statement).
For each fixed admissible prescription the argument gives both choices under their respective hypotheses at every sufficiently large allowed $D$.
Clearing the denominator in the rational example yields a primitive integer polynomial of total logarithmic Mahler measure $J\log\ell+\nu$.
This finding concerns the intermediate claim only and makes no Task decision.

I conducted the review at `2027-01-01T19:28` UTC as an isolated agent for Sheng Yin, the record author, with no role in developing the proof.
I checked the entire working candidate `mathematics/claims/Yin_C_G1038_v2.md` of SHA-256 `FC68E2D889F1203F60562881D505E48A4596C1A06BD39C2F7B847C415BBF6578`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable fixed input decisions, earlier findings and local source records.
I received no proof-development dialogue or author defense.
I checked the changed estimates and the dependence of the adjusted angles directly.
The earlier reviews concern their own inputs, including the earlier frequency scale and the earlier choice of a residue after sampling.

### Prescriptions and signs

The trace is injective on the half-circle in turns, and each inverse pair of primitive roots off the endpoints gives one factor $X(X+X^{-1}-a_\theta)$.
The descending triangular expansion of the paired cyclotomic polynomial therefore recovers a monic integral trace factor.
Orders one and two each contribute one linear trace factor.
Evaluation at the simple roots of each modulus proves (2) equivalent to (3) for the residue condition, including both endpoints where the trace map itself is ramified.
For $D\ge h$ every power in the proposed representative has nonnegative exponent.
With one trace root above two and all others in $(-2,2)$ the signs at $2,-2$ are respectively negative and $(-1)^D$.

I read the even integer $L$ in the binomial example as positive, as required by the finite divisor set, the polynomial $X^L-1$ and the index of $W(L)$.
For $a\mid L$ and $z^{L/a}=1$, multiplying $P(t)$ over $t^a=z$ gives $P_{[a]}(z)$ because $2D$ is even.
The prescribed product is $(-2)^a((-1)^{a-1}z)^D=-2^az^D$ for odd $D$.
This verifies the residue and both signs in (7), with $z=-1$ available when $2a\mid L$.
For $D\equiv1\bmod L$ the remainder at the original level is $-2X$.
In particular $W(L)=L\log2$ forces the stated powers $L^{3/20}$ and $L^{1/10}/\tau(L)$ in the two lower bounds for the error constants after multiplication by $\log2-\nu$.

### Frequencies and uniform errors

The coefficient of $z^i$ in the formal logarithm of the reversed monic polynomial is $-s_i/i$, giving a triangular equivalence through $K$.
For $K=0$ the auxiliary condition $b_1=0$ is allowed in both constructions and supplies the trace sum used later.
In (8) the radial series has terms $-\rho^j\cos(2\pi jt)/j$ by the power series for the logarithm.
The cited C1036 v9 section supplies the integrable majorant and the fourth moments.
The link label also credits that section with the radial expansion, which is absent there.
The elementary series above supplies that step.
Integration for $\rho<1$ and passage to the limit against the bounded density give exactly the coefficients in (8).

At each specified point $q\theta$ is integral, so the frequencies $qm$ add $\Lambda$ to the scaled potential.
There are exactly $\lfloor N\gcd(k,q)/k\rfloor$ contributing indices for the single power $k$.
The floor loss is at most $\Lambda\min(k/N,q)\le\Lambda\sqrt{kq/N}\le\sqrt{k}$.
Expanding $\gcd(a,q)$ into totients gives (10), including $j=1$.
For $p^{b-1}\mid q$ and $p^b\nmid q$ a single frequency at $q$ would give $0-\Lambda p^{b-1}$ in the divisor difference at $p^b$.

For the quadratic terms the paired instructions use at most $2Q^2 BQ^\eta/(Z_\eta i^\eta)$ at index $i$ in the notation of v1.
This leaves positive mass for the single index.
The diagonal uses $i=kj$ and a mixed ratio uses $t=gj$ in v1 (10), giving the two sums in v1 (11).
Their tails are bounded by $A+B$, so after weighting by $M^{-3/4}$ only finitely many pairs need a truncation choice for tolerance $\delta/8$.
The central binomial lower estimate at $8P_0$ loses $O(\sqrt{P_0}\log^2 P_0)$ from higher prime powers, and the dyadic upper estimate at $P_0$ costs at most $4P_0\log2$.
Thus the prime count dominates any fixed multiple of $H$, even after discarding at most $q$ unpaired primes.

Each pair contributes zero to $\sum u_p/p$ and $2\lambda/H$ to $d\sum u_p^2/p$.
Congruence modulo $q$ gives equal cosines for the two primes at every node for either assigned index.
For each sign the density and potential multipliers are respectively $O(\sqrt{P_0/(dH)})$ and $O(\sqrt{d/(HP_0)})$.
Let $S$ be the sum of squared multipliers of the independent signs.
The squared widths sum to $4S$, so Hoeffding's two tails give $2\exp(-u^2/(2S))$ for $S>0$.
When $S=0$ the sum vanishes.
The density exponent at $1/4$ grows at least as a fixed positive multiple of $(\log d)/\kappa$.
The potential exponent at $C_{\rm t}\log d$ grows at least as a fixed positive multiple of $\kappa C_{\rm t}^2\log d$.
This permits the stated order of choices and a joint union bound on the grid.
The derivatives cost $O(d^2)$, hence at most $O(d^{-1})$ in extending from the grid.
Orthogonality gives squared deviation $O(P_0/d+d^{-2})$ in $L^2$.

Below the cutoff in (13) an unmatched prime would survive in the reduced ratio.
For a shared prime the summation index is divisible by it, giving exactly the assigned mass terms, and the initial block costs $O(d^{-1})$ after scaling.
Above the cutoff $M\mid pi$ requires $p\mid M$ since $M>T$ and $p>T$.
The unique large prime leaves at most two terms, giving $O(d^{3/8})=o(M^{3/4})$ there.
In the low linear sum each pair of primes cancels since $k\mid pi$ then means $k\mid i$.
For $k\ge P_0$ its scaled size is $O(d^{11/16})=o(k^{17/20})$.

### One sample for all powers

The four signs for distinct sampled indices contribute twice the kernel in v1 (19).
Reflection gives its product average $-2T_{rs}$, so the independent product contributes $-4n^2T_{rs}/d$ before the copy subtraction.
The actual same-index terms have multiplier $r+s$ and also $r-s$ when nonzero, each twice.
Their normalized means tend uniformly to zero by the $L^2$ bound against $w-1$, as do the residual radial means after extraction.
For $r>s$ the four real comparisons have larger log radii $\mu$ times $r,r,s,-s$, and at equality only the two distinct ordered pairs remain.
Including both directions against the circle gives $(2n(r+s)+2M)\mu/d=g_d(r,s)\mu$.

For copies in the same interval and $r\pm s\ne0$, multiplication by $M\ge n$ gives bounded density.
For $M<n$ the averaged probability of distance below $u$ is $O(\min(1,un/M)(u+M/n))=O(u)$ by conditioning on the other point and using its necessary location.
This permits uniform truncation of the logarithmic tail and replacement of a copy by its partner at fixed powers.
For the equal-power difference the density at scale $k/n$ and the upper chord bound give $-\log^+(n/k)+O(1)$.
At fixed $k$ the average of $|2nl_i-1|$ and that of $\|f_i-1\|_1$ tend to zero by the integral of $|w-1|$.
The bounds $2nl_i\ge2/3$ and $f_i\le3$ control respectively the change of log length and the error in the integral of $\log|v-v'|$, whose absolute row integrals are bounded.
The uniform double integral equals $2\int_0^1(1-x)\log x\,dx=-3/2$.
The subtracted mean thus adds $\log n-\log k+3/2-\log\pi$ up to $o(1)$ since $2n/d=1-2/d$.
Pointwise convergence and the uniform $O(1+\log M)$ remainder imply the weighted uniform limit in (14).

For the residuals centered in both coordinates, averaging with independent diagonal copies bounds the sum of fourth moments by $O(n^2)$.
A singleton index vanishes by conditioning, so fixing one factor leaves $O(n^2)$ completions in the fourth power.
The arithmetic mean bound on products gives $O(n^4)$ before division by $d^4$.
At fixed powers continuous truncation has vanishing oscillation on all cell rectangles and the product average density controls the squared truncation error even after centering.
Only identical or reversed pairs contribute to the variance, giving $o(n^2)$ before division.
The remaining one-coordinate terms have total individual fourth moments $O(n)$ after extraction of deterministic terms.
The omitted conditional projections cost $O(\log(2n))$ each by the density bound $3n$ and the exponential logarithmic tail.
The two full projections use opposite orders of the multipliers.
For $s<P_0$ each prime term in $J_{rs}$ has denominator $j=pi/s\ge P_0$ since $s\mid i$.
The bound $O(d^{-1}+Hd^{-5/16}/P_0)=O(d^{-11/16}\log d)$ and its reversal give variance contribution $O(nd^{-11/8}\log^2 d)=o(1)$ after division at fixed powers.
The upper range uses at most two terms for the large multiplier and gives fourth moment $O(n^2d^{-5/4})=O(d^{3/4})$.
Counting $2M-1$ pairs leaves a summable $O(M^{-2})$ below the cutoff and total $O(d^{3/4}/P_0)=o(1)$ above.
This proves the simultaneous assertion with room for the truncation and the factor $(2n/d)^2$.

For $k<n$ only $O(k)$ strata meet the near regions in v1 (15).
Subtracting $\log(k/n)$ there gives an exponential lower tail, and each distance band $l/n$ farther out has $O(k)$ oscillations of size $O(1/l)$.
For $k\ge n$ the bounded average density suffices.
Independence gives fourth moment $O(k^2)$ and a summable $O(k^{-6/5})$ failure bound at a fixed large multiple of $k^{4/5}$.
The same reasoning with one shifted singularity gives bounded centered fourth moments at each prescribed node.
The triangle inequality in $L^4$ covers coinciding endpoint shifts.
The identity for the trace difference gives two shifted logarithms per pair and hence the scaled potential in (16).
The first $K$ sums have the prescribed expectations and variance $O_K(1/n)$ by stratum oscillation.
The retained probability is at least $1-1/4-1/8-o(1)$.
In (15) the remaining costs are bounded by the initial $K$ discrepancies, $2|\log(1-e^{-\mu})|$, the floor error and one unit for the uniform prime error on the stated scale.
Thus $C_{\rm lin}$ can be fixed before $J_0,q,\Lambda,N$.

### Exact adjustment and independence

The recurrence for $C_i$ converts the block sum errors to ordinary trace power sum errors by a fixed unit triangular map.
The block size is fixed and its original sums are bounded, so the top $K$ coefficients change by $O(n^{-1/3})$.
The remaining $h$ coefficients have the fixed invertible evaluation matrix on degrees zero through $h-1$.
At each node just one factor of the original block $H_0$ has size comparable to $n^{-m_\theta}$, and (16) and nonvanishing of $R$ preserve this order for the value of $H_1$ in (17).
Both block polynomials approach the same simple real model with coefficient error $O(n^{-1/3})$.
Their derivatives near each limiting root are bounded above and away from zero with the same sign.
This gives the two-sided trace displacements from the nodes and hence (18), including the square root conversion at the endpoints.
There the prescribed signs preserve the side of the old trace root.
At an interior node the new root may cross the node.

For each of the three blocks the scaled logarithmic part of a node column has one entry $m_\theta/(n(t-\theta))+O(1/n)$ and the rest are $O(1/n)$.
On each fixed side the leading entry stays bounded away from zero under segment averaging.
The upper right block is $O(1/n)$ and the lower right block tends to the evaluation matrix of the successive derivatives $C_k'$ times nonzero column factors $y'(\beta)$.
Distinct interior traces make this matrix invertible.
The bounded lower left block therefore permits uniform inverse bounds for the averaged matrices as well.

Conditioning on the original samples outside a spare block $B$ makes $\Psi(B)+\Psi(Y_1)$ constant on the retained event by the prescribed log moduli and power sums.
Subtracting this identity for two outcomes on the same sides gives both Lipschitz bounds, including the inverse bound needed for preimages.
On each of at most $2^h$ parts the image has diameter $O(1/n)$.
A cube of side $u$ has preimage of volume $O(u^m)$, and the original density is at most $(3n)^m$.
Keeping the restricted measure unnormalized therefore gives marginal densities $O(n)$ and $O(n^2)$ by integration over the remaining short coordinates.
For one unchanged partner we can always choose the disjoint spare block.
Integrating first in a coordinate with nonzero multiplier costs length at most $2u$ in a turn, and the other moved coordinate has support length $O(1/n)$ under this conditioning.
Thus the failure probability in (19) is bounded by a constant times $\sum_{M\ge1} n^2 M n\,n^{-5}(1+M)^{-4}=O(n^{-2})$ for both lists together.

For arbitrary support the simple roots vary locally in $C^1$ by adjoining the polynomial value to the parameters and applying Taylor's inverse theorem.
All denominators in (17) are nonzero locally and the new traces lie in the open trace interval.
The constraint identities hold locally before the probability restriction, justifying the differentiation in the free variables.
Where a partial derivative of a proposed relation is nonzero, its prescribed rational level has isolated points on that coordinate line, hence measure zero by integration.
For a relation with nonzero coefficient vector $u$ on the moved angles, the row $u^t D\Psi(Y_1)^{-1}$ is nonzero.
A logarithmic derivative with nonzero coefficient has a pole unique to its node, including at a doubled endpoint.
When all logarithmic coefficients vanish, orthogonality makes every nontrivial linear combination of the remaining sines nonconstant.
For fixed $Y_1$ the derivative equality is consequently an equation for a nonconstant rational function of $e(t_i)$ with finitely many solutions.
The joint absolute continuity of $(Y_1,t_i)$ follows by conditioning with the spare block disjoint from $i$ and integrating in $t_i$.
This excludes the critical set as well.
A countable union handles all rational right sides and all integer vectors, after absolute values eliminate the exterior exponent.

### Protected and unprotected orders

For $k\le n^{1/12}$ and $h_\theta\mid k$, subtracting the two small-angle expansions cancels $\log(2\pi k)$ and gives $\gamma_\theta$ for the pair with error $O(k^2/n^2)$.
The factor two counts the two neutral roots even at orders one and two.
If $h_\theta\nmid k$ the starting node phase has distance at least $1/h_\theta$ from the integers, giving error $O(k/n)$ for fixed data.
This includes odd powers at $1/2$.
For the other moved angles the quadratic irrational bound follows by factoring $k^2\beta^2-u^2$ with fixed denominator.
The whole segment remains at distance at least $c_\beta/(2k)$ after multiplication since $k^2n^{-1/3}=o(1)$.
The resulting $O(k^2n^{-1/3})$ tends uniformly to zero.
Above this range (19) bounds each changed logarithm by $O(\log(2k))$, and (18) bounds every $\gamma_\theta$ independently of $n$.

In the paired sum the interactions within the moved block cost $O((\log n+\log(2M))/d)$.
Against the real roots the extracted log radii stay fixed and the bounded residuals cost $O_\mu(1/d)$ in total change.
For $M\le n^{1/12}$ each moved phase shifts by $O(n^{-1/4})$.
The preimage of the exceptional arc has length $O(n^{-1/8})$ in $O(M)$ intervals, so at most $O(n^{7/8}+M)$ old partners require the logarithmic bound (19).
After division their cost tends to zero, and away from them the derivative gives $O(n^{-1/8})$ per term.
For larger $M$ the $O(n)$ changed terms cost $O(\log n+\log(2M))=o(M^{3/4})$ after division.
These estimates justify (20) for both orders of the multipliers.

The two units beyond $C_{\rm lin}$ allow successive transfers in (21).
Since $\tau(j)^2j^{-3/20}\to0$, $J_0$ can be chosen using $\mu/2$ before fixing $q$, then $\Lambda$, then $N$.
Large constants in (18) and the movement errors change only the eventual degree threshold in this step.
The divisor transform of $\mathbf1_{h_\theta\mid k}$ is $\mathbf1_{j=h_\theta}$, including when several points have the same order.
Thus no size bound relative to $\Lambda$ on an individual $\gamma_\theta$ is required for an unprotected order.
There the term $\nu\varphi(j)$ dominates the error above $J_0$ and the term $\Lambda\varphi(j)$ does so through $J_0$.
At a protected order the product identity gives $W_j(1)=\sum_{\operatorname{ord}\zeta=j}\log|P(\zeta)|$.
The phase $\zeta^D$ has modulus one, so this is exactly (1), counting each interior trace twice and each endpoint once.
The simple factors of $\Phi_j(X^r)$ have orders $b$ with $b/\gcd(b,r)=j$, including $rj$, proving all single-product inequalities once (21) holds.
The bound on $W(k)-k\nu$ in (5) follows because $\Lambda q$ and the sum of the absolute displacement corrections are bounded for fixed data.

### Rational approximation and the exact denominator

Clipping at $-E\log d$ costs $O(d^{-E})$ in the circle integral and leaves variation $O_E(\log d)$.
Summed over reflected strata the point versus mean errors are bounded by that variation.
A fixed number of moves costs a further $O_E(\log d)$ and the real factors stay a fixed positive distance from the circle.
Together with (12) this proves both sides of (22), with equality of the clipped and actual logarithms at the separated points.

For $D>h+K$ the descending substitutions, monic division and conversion to $1,C_1,C_2,\ldots$ preserve the fixed common denominator bound on the leading block in both directions.
In particular the constant coordinate remains free even in characteristic two.
A prime $p\ne\ell$ outside the divisors of the cleared Bézout constant gives a unit residue.
For the GS20 estimate on $\mathbb F_p$ with $K$ coefficients and modulus $\bar V$, the principal contribution to the degree-weighted count is $p^D/(p^K\Phi(\bar V))+O(1)$, where $\Phi$ counts residue units.
The imprimitive Euler factors have reciprocal roots of modulus at most one and the nonprincipal error is $O((K+h)p^{D/2})$.
Proper powers cost at most $\sum_{i\le D/2}p^i\le2p^{D/2}$.
This proves uniform positivity for the changing prefix even with repeated factors in $\bar V$.
The same triangular operations give the compatible quotient prefix.

The spacing $p\ell^{-b}$ and the bounded trace basis give total error $O(d\ell^{-b}+\ell^{-J})=O(d^{-a-3})$ in (24).
The final term preserves reduction, residue and prefix.
It alone has valuation $-J$ at degree $h$ in $F$, since the fixed denominators divide $\ell^b$ eventually and $V$ is monic.
The lift preserves the exact denominator and the cleared leading coefficient leaves only $\ell$ as a possible content prime, excluded by exactness.
Fourier integration on the circle bounds every coefficient and $\ell^J\le\ell^3d^{2a+8}$.

For any unprotected order both root differences in each trace factor are nonzero.
A nontrivial root of unity reducing to one has pure $\ell$-power order by applying the geometric sum to its prime-to-$\ell$ part.
For order $\ell^j>1$ all primitive powers give the same valuation by the geometric sum for exponents prime to $\ell$, and their product of differences from one has valuation one by Bel17, Theorem 9.
The common valuation is $1/\varphi(\ell^j)$.
Thus $0\le v_\ell(V(\zeta+\zeta^{-1}))\le 2h/(\ell-1)$, counting repeated endpoint factors even for $\ell=2$.
When $J-b>2h/(\ell-1)$ the added term strictly dominates every other term at every such place.
This proves (25) for arbitrary gaps in the specified order set.

### Roots, height and unbounded powers

The vectors in (19) include differences of distinct angles and twice a single angle.
The resulting separation from each other, their reflections and the endpoints is more than sufficient for the disjoint intervals of radius $d^{-2000}$.
At their endpoints (22) with $E=2001$ preserves the opposite signs under (24) for $a>C_{2001}+2$.
After choosing $D-1$ distinct interior trace roots the remaining linear factor is real.
The first coefficient fixes the trace sum, so the last trace is $2\cosh\mu+O(d^{-1999})>2$ and all roots are simple.
Since $2\sinh\mu>0$, the same error order with a $\mu$-dependent constant controls $\nu-\mu$.

Minimum coefficient valuations add at $p$ by reduction of scaled factors in a polynomial domain.
Both monic factors in a putative factorization would therefore reduce with degrees intact.
Irreducibility of $\bar F$ rules this out.
Every trace field has an embedding taking its generator into $(-2,2)$, where the discriminant of the lift is negative.
Thus the lift doubles the degree.
Transitivity in the characteristic zero splitting field sends any chosen representative to the exterior root and its inverse to the interior root.
All other representatives then have modulus one, forcing the chosen exponent in a torsion relation to vanish.
This proves joint independence for the rational choice and excludes all unwanted collisions under powering.

Through $d^{100}$ the largest combined multiplier is at most $2d^{100}$, so (19) gives chords $\gg d^{-405}$ before movement.
Their changes are $O(d^{-1900})$.
The residual radial ratios are at most $e^{-\mu/2}$ along the perturbation, and the log radii and residual logarithms change by $O_\mu(d^{100-1999})$.
Even $O(d^2)$ such terms cost $o(1)$, including the required change of main terms at this precision.

The primitive minimal polynomial gives $h_{\rm abs}(x)=(J\log\ell+\nu)/d=O(\log d/d)$ for every root.
Outside the omitted case $x=y$ and $r=s$, the exponential of the logarithmic form differs from one by joint independence, with exponent $r-s$ for the same root and $r+s$ for its inverse.
The integer correcting the angle may itself be zero.
After combining repetitions, at most three arguments including the permitted $-1$ generate a field of degree $D'\le d^2$.
The modified argument heights are bounded since the principal logarithms have magnitude at most $\pi$ and the absolute heights are bounded.
The integer coefficients have magnitude at most $2M+1$, and division by their gcd cannot increase the maximum, so the modified form height is $O(\log(2M))$.
The theorem constant is $O(d^{10}\log(2d))$.
The chord is at least $2/\pi$ times the absolute reduced angle and at most two, giving the claimed loose $d^{18}$ factor also for a single power.
The real contributions after extraction have bounded residuals per term for fixed $\mu$.
The errors in $W$ and $Z$ are therefore $O(d^{19}\log(2t))$ with $t=k$ or $M$.
For $t>d^{100}$ even division by $t^{3/4}$ gives $O(d^{-56}\log d)$ uniformly, absorbing the remaining bounded terms and $\log(t/n)$ where applicable.
This verifies (6) and (21) on the rational orbit with the original $\gamma_\theta$.

### Inverting the paired products

Write $\mu_0=\mu/2$ and first subtract $(\nu-\mu_0)g_d$ from the array.
Scaling both powers by $a$ preserves the reduced ratio, multiplies $g$ and $g_d$ by $a$ and inverts the leading term to $\mu_0g_d\varphi(j)$.
The error costs at most $\delta\tau(j)(jM)^{3/4}\le\mu_0M\varphi(j)/16$ with the v1 choices.
For $j>1$ one factor $1-p^{-\eta}\le\eta\log p$ controls the mixed correction.
Two distinct primes bound the diagonal correction by $8\eta\log^2 j$, and the transform of $\log a$ vanishes there.
At $j=p^b$ the diagonal loss is at most $\log p$.
The exceptions to $\log p\le\mu_0 k\varphi(j)/2$ are finite by the totient bound, and for each the combined correction tends to $7\log p$ as $\eta$ decreases to zero.
All these restrictions are compatible with positive remaining masses.
At $j=1$ the bounded supremum of $\log k-\mu_0 k/2$ gives the diagonal margin for large $n$.
For unequal powers the bonus is at least $B/2$ when $M\le Q$ and $\log M\le\mu_0 M/2$ above $Q$.

Using $g_d\ge15(r+s)/16$ for $d\ge16$ and restoring $(\nu-\mu_0)g_d\varphi(j)\ge0$ gives lower bounds $k\mu_0\varphi(j)$ on the diagonal and $3(r+s)\mu_0\varphi(j)/4$ off it.
For $j=1$ the mixed bound also reaches $\log M+\mu_0 M/4$.
The inverse and identical partners are disjoint, and the total log modulus of all roots is zero.
Their contributions are therefore exactly the two $W$ terms there, with $W(0)=0$ solely for the omitted discriminant diagonal.
The leading subtraction is $2M\nu\varphi(j)/d$ and the remaining absolute cost is $O(\tau(j)(2Mj)^{17/20}/d)=O(M\varphi(j)/d)$ uniformly.
This leaves strict positivity and the mixed $\log M$ margin in (5).
Multiplication by $d$ recovers the complete comparisons, and summing positive increments over divisors greater than one proves strict increase under further common powers.

### Sharp thresholds and scope

When $h\le D$ and (26) holds, the integral ends determine the entire monic trace quotient of degree $D-h\le K$ by integral triangular operations.
Adding the integral trace remainder after multiplication by $V$ gives integral $F$ and hence integral $P$.
For $h>D$ the trace remainder already equals $F$.
Below (26) one may correct any integral initial choice in degrees below $h$, then add a nonintegral multiple of $V$ without reaching the prefix.
This also gives integral ordinary remainders by (3).

For the ordinary test $X$ is a unit modulo $Q_{\mathcal E}$ over the integers and monic reduction preserves integrality.
Thus the middle polynomial $B_0$ has integral remainder, which equals it under (27).
If (27) fails while (26) holds, counting the two possible endpoint contributions forces $h=D-K$, both endpoints and degree $m_0=2D-2K-2\ge2$.
The modulus is anti-reciprocal with zero middle coefficient.
Symmetry at the two extreme positions of $B_0$ gives $2c=U_0(0)$, so an odd constant produces exactly the obstruction stated.
Reflection of the upper half of $Q_{\mathcal E}/2$ cancels its top part on subtraction and leaves integral lower coefficients by anti-reciprocity.
This works already at $m_0=2$, with $B_0=(X^2+1)/2$.
For $K=D-1$ the ordinary inequality is automatic since the modulus has positive degree, and (26) holds as $h\ge1$.
These sharpness examples concern coefficient constraints alone.

For the comparison in C910 v15 the squarefree divisor expansion gives $\sum_{n\le T}n/\varphi(n)=O(T)$ since $\sum_p1/(p(p-1))$ converges.
Cauchy–Schwarz on the $\gg T$ integers prime to a denominator prime in $(T/2,T]$ gives a totient sum $\gg T^2$.
Distinct roots of those orders stay distinct after reduction, so integral evaluations would give too many zeros of a nonzero reduced polynomial for sufficiently large $T/\sqrt d$.
Here the prescriptions remain fixed as the degree grows.
One may decrease $\mu$ along a diagonal sequence, and one may force a nonintegral coefficient in the real construction by extending the prefix.
The rational construction pays the entire denominator contribution upon clearing.

### Source coverage

I found adequate evidence for the mathematical inputs at the cited interfaces.
I used the local inspections identified below and did not re-audit the original publications or formalize the proof.
Den09 supplies the normalized integral, and the root sum follows from the centered Hay59 formula after removing a monomial at zero, with integrable boundary zeros contributing no correction.
The ordered distances use the monic conventions in the Smy08 and JT26 records.
I checked the Bel17 factorizations, the Hoe63 width conversion and the GS20 counting deduction at the uses above.
I accept the recorded Taylor inverse theorem, Mil22 orbit statement, primitive character estimate in GS20 and Baker–Wüstholz bound in Wus02 at statement scope.
The earlier signed permutation result is contextual only.
The joint independence here follows separately for each construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1038_v2.md#origin) | I checked which prescriptions precede sampling and which earlier results serve as comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1038_v2.md#statement) | I checked the quantifiers, signs, field conditions, reciprocal lift, independence and all conclusions (1) through (6). |
| [Finding](#finding) | [Binomial products](../../claims/Yin_C_G1038_v2.md#signs) | I checked the positive even modulus, parity, powered residues, (7) and dependence of constants on the interval. |
| [Finding](#finding) | [Single sums](../../claims/Yin_C_G1038_v2.md#linear) | I checked the prefix equivalence, radial integration and the floor and divisor identities (8) through (10). |
| [Finding](#finding) | [Prime frequencies](../../claims/Yin_C_G1038_v2.md#primes) | I checked positivity, mass, cancellation, the two simultaneous sign estimates and uniformity of (11) through (13). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1038_v2.md#sample) | I checked the ordered mean, diagonal constant, residuals, projections and simultaneous probability in (14) and its application. |
| [Finding](#finding) | [Joint event](../../claims/Yin_C_G1038_v2.md#events) | I checked (15) and (16), the shifted singularities, the power sums and the independence of the initial error constant from later choices. |
| [Finding](#finding) | [Exact equations](../../claims/Yin_C_G1038_v2.md#solve) | I checked the block selection, coefficient inversion, node interpolation, side choices and both displacement scales in (17) and (18). |
| [Finding](#finding) | [Conditional densities](../../claims/Yin_C_G1038_v2.md#density) | I checked the averaged matrices, both spare blocks, restricted marginals and the simultaneous bound (19). |
| [Finding](#finding) | [Arbitrary relations](../../claims/Yin_C_G1038_v2.md#independence) | I checked differentiability, absolute continuity, the derivative equation, the critical set and all torsion relations. |
| [Finding](#finding) | [Movement errors](../../claims/Yin_C_G1038_v2.md#transfer) | I checked (20) and (21) in both power ranges, including endpoint multiplicity, exceptional partners and the order of choices. |
| [Finding](#finding) | [Circle precision](../../claims/Yin_C_G1038_v2.md#circle) | I checked clipping, variation, reflected strata and both bounds in (22) after the moves. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G1038_v2.md#mesh) | I checked the arithmetic prefix, prescribed reduction, mesh error, content, coefficient bounds and every place in (23) through (25). |
| [Finding](#finding) | [Roots after rounding](../../claims/Yin_C_G1038_v2.md#roots) | I checked the sign intervals, exterior trace, irreducibility, joint independence, measures and transfer through the finite cutoff. |
| [Finding](#finding) | [Unbounded powers](../../claims/Yin_C_G1038_v2.md#large) | I checked the absolute and modified heights, nonzero forms, angular conversion, real contributions and uniform errors beyond the cutoff. |
| [Finding](#finding) | [Primitive products](../../claims/Yin_C_G1038_v2.md#inversion) | I checked the protected values, cancellation at every other order, full increments, excluded pairs and all three margins. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G1038_v2.md#threshold) | I checked (26) and (27), both equality cases, the parity obstruction and examples with the specified ends. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1038_v2.md#limits) | I checked the diagonal sequence, integral representatives, comparison with individual evaluations and primitive measure. |
| [Finding](#finding) | [C1038 v1 products](../../claims/Yin_C_G1038_v1.md#statement) | I checked the ordered products, complete comparisons and primitive increments carried into v2. |
| [Finding](#finding) | [C1038 v1 parameters](../../claims/Yin_C_G1038_v1.md#plan) | I checked the divisor and totient estimates, weaker single bound and parameter choices at half the prescribed logarithm. |
| [Finding](#finding) | [C1038 v1 inversion](../../claims/Yin_C_G1038_v1.md#inversion) | I checked (7) through (9), the finite prime power exceptions, diagonal case and both removed sets. |
| [Finding](#finding) | [C1038 v1 masses](../../claims/Yin_C_G1038_v1.md#profiles) | I checked positivity, the reduced ratios and the weighted finite truncation in (10) and (11). |
| [Finding](#finding) | [C1038 v1 frequencies](../../claims/Yin_C_G1038_v1.md#density) | I checked the pair assignments and divisibility arguments in (12) through (14) with the new scale. |
| [Finding](#finding) | [C1038 v1 sampling](../../claims/Yin_C_G1038_v1.md#sampling) | I checked the conditional laws and reflection identity used before adjustment. |
| [Finding](#finding) | [C1038 v1 moments](../../claims/Yin_C_G1038_v1.md#linear) | I checked the absolute constants in (15) and (16) using only the two density bounds. |
| [Finding](#finding) | [C1038 v1 means](../../claims/Yin_C_G1038_v1.md#means) | I checked the kernel, copy subtraction and same-index terms in (19) and (20) with the new density limit. |
| [Finding](#finding) | [C1038 v1 deviations](../../claims/Yin_C_G1038_v1.md#deviations) | I checked the centering and projection decomposition for (21) and (22) and recomputed the exponents. |
| [Finding](#finding) | [C1038 v1 simultaneous choice](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the countable union and the error allocation for the new cutoff. |
| [Finding](#finding) | [C1036 v10 distances](../../claims/Yin_C_G1036_v10.md#statement) | I checked the monic ordered conventions with the division by degree in v2. |
| [Finding](#finding) | [C1036 v10 primes](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the interval estimate at the changed lower endpoint. |
| [Finding](#finding) | [C1036 v10 copies](../../claims/Yin_C_G1036_v10.md#means) | I checked the estimate (12) used in v1 for the ordinary strata with one sample each. |
| [Finding](#finding) | [C1036 v10 centering](../../claims/Yin_C_G1036_v10.md#large) | I checked the singleton count and reversed projections behind the v1 calculation. |
| [Finding](#finding) | [C1036 v9 logarithms](../../claims/Yin_C_G1036_v9.md#average) | I checked the radial majorant, zero mean and uniform fourth moments supporting (8) and the sampling limits. |
| [Finding](#finding) | [C910 v14 coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | I checked the trace recurrence and the logarithmic coordinates before rescaling. |
| [Finding](#finding) | [C910 v14 comparison](../../claims/Yin_C_G0910_v14.md#interpolation) | I checked that the earlier integral residue was chosen using sampled values. |
| [Finding](#finding) | [C910 v14 clipping](../../claims/Yin_C_G0910_v14.md#potential) | I checked the separated lower and global upper bound method, including the new range of clipping depths. |
| [Finding](#finding) | [C910 v15 comparison](../../claims/Yin_C_G0910_v15.md#statement) | I checked the earlier protected orders and the single denominator prime in the comparison. |
| [Finding](#finding) | [C910 v15 approximation](../../claims/Yin_C_G0910_v15.md#mesh) | I checked the bounded basis and mesh argument with the present unit residue and localized prefix. |
| [Finding](#finding) | [C910 v15 local values](../../claims/Yin_C_G0910_v15.md#valuation) | I checked the root differences, valuation normalization and dominance for the arbitrary order set. |
| [Finding](#finding) | [C910 v15 lift](../../claims/Yin_C_G0910_v15.md#roots) | I checked the root count, nonsquare argument and finite perturbation method. |
| [Finding](#finding) | [C910 v15 logarithmic forms](../../claims/Yin_C_G0910_v15.md#large) | I checked the change from the earlier conductor calculation to single powers and two-root ratios. |
| [Finding](#finding) | [C910 v15 finite detection](../../claims/Yin_C_G0910_v15.md#detection) | I checked the separate rational criterion by counting distinct reduced roots of unity. |
| [Finding](#finding) | [C984 v5 context](../../claims/Yin_C_G0984_v5.md#statement) | I checked the stated all-monomial and signed group scope solely for the introductory comparison. |
| [Finding](#finding) | [C1036 v3 prime estimates](../../claims/Yin_C_G1036_v3.md#primes) | I checked the elementary prime power count and dyadic estimate underlying the interval bound. |
| [Finding](#finding) | [C147 v7 totient sum](../../claims/Yin_C_G0147_v7.md#sampling) | I checked the squarefree divisor expansion used in the separate detection criterion. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded Jensen deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zero treatment in Part I, pages 3–4. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive factors and integrality on pages 3 and 6–7 and the prime power value at one in Theorem 9 on page 8. |
| [Finding](#finding) | [Hoe63 U001](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked Theorem 2, page 16, (2.6), for independent signs, both tails and zero widths. |
| [Finding](#finding) | [GS20 U001 characters](../literature/GS20/Yin_U001.md#hayes-characters) | I checked the v2 Section 2.1 classes and the imprimitive qualification for (2.9), including repeated factors. |
| [Finding](#finding) | [GS20 U001 count](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | I checked the deduction from (2.4), (2.6) and (2.9) on pages 7–9 for a varying prefix and fixed unit residue. |
| [Finding](#finding) | [Mil22 orbit](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded 2022 book statement of Remark 3.14 on page 46 for the splitting field over the rationals. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and degree divisor in arXiv v2, pages 322–327. |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked Section 5, pages 5–6, for the permitted arguments, field degree, both modified heights and theorem constant. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute monic discriminant convention in Section 9 behind C1036 v10. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant product and multiplicity convention in the record for v1, Section 2, behind C1036 v10. |
| [Finding](#finding) | [R1663 v1 on TayInv](Yin_R_G1663_v1.md#source-findings-and-limits) | I checked the recorded Taylor Theorem 1, page 1, interface for a continuously differentiable square map with invertible derivative. |
