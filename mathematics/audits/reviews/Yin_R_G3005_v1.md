---
author: Yin
---

# Independent review of late Hankel rank and exponential approximation in C1006 v8

## Finding

I found **no mathematical gap** in (1), the consequence for recurrences, or (2) of [C1006 v8](../../claims/Yin_C_G1006_v8.md#statement).
For fixed $0<\delta\le1$ and $1/2<a<4/7$, the rank is $B+1$ eventually for every allowed $M$ along any sequence of shrinking strict records.
The error bound holds uniformly for the stated complex models, including $s=0$.
These are conditional restrictions on such records.
They supply neither a contradiction to their existence nor a construction of them.

At 2026-12-31T01:30 UTC I reviewed the entire working file `mathematics/claims/Yin_C_G1006_v8.md` with SHA-256 `0927CB8F7BF83FDEBE2C6F3C0E35EA8536D65C0FB42B98A3380FB6FD7C3DE494`.
Sheng Yin is the human record author.
I worked as a separately delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
The assignment supplied the objective, earlier adoption notices and the points to test.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, then compared the relevant fixed decisions, source evidence and earlier findings.
I used no development dialogue or author defense.
This review makes no adoption or Task decision.

### Which coefficients and which exponents enter the proof

At bounded degree the coefficient bounds $2\binom di$ at measure at most $\log 2$ give finiteness, so $d\to\infty$.
Removing a zero root preserves measure, and a proper factorization over the integers would supply a lower degree positive competitor by additivity and nonnegativity.
Primitivity and Gauss's lemma thus give irreducibility over the rationals.
A root is a nonzero nontorsion algebraic integer and eventually $e^\mu$ is below the positive root of $x^3-x-1$.
Smyth's strict inequality gives $P(z)=z^dP(1/z)$, hence $P(0)=1$.
The coefficient of $z^j$ in $T_P$ is $\sum_i\alpha_i^{-j}=t_j$ by inversion of this list.
It is integral by division at zero.
The matrix uses these power sums, and its entries have no asserted equality with the coefficients of $P$.

With $d$ rows available the factorization uses row exponents $0,\ldots,d-1$, the nonzero diagonal $\alpha_i^M$ and column exponents $0,\ldots,B$.
Separability and $B<d$ give the claimed Vandermonde ranks.
For the general case, failure of eventual uniformity allows one offending $M$ per member of a subsequence.
The interval for $c$ has length $(4-7a)/2>0$, with $3a-1>a$.
For $N=\lfloor d^c\rfloor$ this gives $B=o(N)$ and $N=o(d)$.
Voutier gives $\mu>2/\log^3(3d)$ in total measure, so $BL=o(N\mu)$ and $BL=o(M\mu)$ uniformly.

### From the late interval to the rational function in v4

A complex dependence gives a rational one by elimination on the integer matrix.
Trimming its extreme indices $i_0,i_1$ leaves agreement from $M+i_0$ through $3M-B+i_1$, which contains $[M+B,3M-B]$.
Both end coefficients of the trimmed relation are nonzero, giving a bilateral continuation, with the zero sequence for width zero.

For a minimal recurrence $g$ of degree $b>0$ on a continuation agreeing on $[l,u]$, the first square of size $b$ is invertible.
A dependence would give $b$ consecutive zeros of a shorter shift combination and hence bilateral vanishing.
The second square is the first times the companion matrix to power $q=u-l-2b+2$.
The last corner is exactly $u$.
In the determinant pencil any repeated choice of a root in two columns gives proportional columns.
The distinct choices cost at most $e^{u\mu}$ together per permutation, giving the length bound $2^b b!d^b e^{u\mu}$.
For primitive $a_g g$, multiplication modulo $X^q-Y$ has determinant $\pm a_g^q\prod_\gamma(Y-\gamma^q)$.
It survives every prime reduction because the multiplier stays nonzero and its roots are algebraic over the constant field, whereas $Y$ is transcendental.
This works also for $p\mid q$ and for coincident powers.
Primitivity makes the remaining scalar integral and nonzero.
Thus $m(\det(YH_0-H_q))\ge q\,m(a_g g)$ including $q\log a_g$.
For $l=M+B$, $u=3M-B$ one has $u/q=3/2+o(1)$.
The late shift gives $(3/2+o(1))\mu$ as the upper bound for the recurrence measure, forcing monicity and a unit constant and giving integrality in both directions.
Two positive measure factors counted with multiplicity would cost more than $2\mu$ by strict minimality.

For a squarefree layer of degree $h\le2B$, the reflected distance inequality loses at most $2h\,m(D_1)+h(h-1)|\log\rho|/2$ off the diagonal by the nonzero integral discriminant.
The diagonal contributes at most $h\log(1/(1-\rho))$.
Expanding the logarithms at $\rho=\exp(-\min(y,1/d))$ and applying Cauchy–Schwarz bounds the signed Poisson mean by $O(\sqrt B\,\ell_y)$ in v4 notation.
The complementary sum is bounded by $-\log(1-e^{-y})$.
Returning to the boundary at $y=1/d$ costs at most $h/(2d)$ in the upper bound, since $|1-rw|^2\ge r|1-w|^2$ for $|w|\le1$.
This also controls the averaged negative part by subtraction.
The boundary logarithm series converges in $L^2$ by square summability, so the factor calculation works at every fixed interior radius, including beyond the half disk used in C1004 v10.

With $p_0=\lfloor M/(10N)\rfloor$, rounding each multiplicity up after division by $p_0$ adds at most $B/p_0$ degrees beyond the radical, all cyclotomic.
The resulting $F$ has $\log\ell(F)\ll\sqrt B L+BN/d$.
For $B\le J\le N$ the primes of v4 give $1.12M<p(n+i)\le2.72M$ for $8J\le n\le16J$ and $0\le i\le B$.
They exceed $p_0$, so $f\mid F^p$ for the late minimal polynomial $f$.
The prime congruence of the traces and $F(E^p)\equiv F(E)^p$ on the integral continuation therefore give a common divisor of log size $\gg d/J$ in every entry of the indicated earlier minors.
Every row of a minor contributes this divisor to its determinant.
Expansion over distinct roots costs $O(L+\sqrt B L+BN/d)=o(d/N)$ per column and $(16J+B)\mu$ in total for root growth.
This uses $a/2+c<1$ and $a+2c<2$.
A nonzero minor therefore has size $O(J^2\mu/d)$.

Taking one more than the rank bound gives a rational relation on columns indexed from zero through $s=O(1+N^2/d)$ for each block.
The product of the resulting block relations adds degree $S=O((1+N^2/d)L)=o(B)$ since $2c-1<1-a<a$.
For each block the other shifts stay within $[8J,15J]$ on $[9J,14J]$, and $9(3/2)<14$ gives overlap.
Since $F(0)\ne0$, trimming loses at most $S$ starting indices and the continuation covers $[10B,14N]$.
The second pencil has $q\sim14N$, giving measure at most $(1+o(1))\mu$ and integral unit ends.
For the reversed minimal polynomial $D$ of degree $b\le B+S$, the excess degree $e$ over its radical satisfies $e\le B/p_0+S$.
Truncating $DT$ at $12B$ works because $10B+b\le12B$ and the recurrence gives zero coefficients from $10B+b$ through $14N$.
The resulting $A/D$ agrees through $14N$ and its coefficients from $10B$ onward equal the bilateral continuation by propagation.
Cancellation would contradict minimality on the tail and hence on the entire line.
The degree zero case gives a zero tail.
The polynomial $-D\theta P-AP$ is nonzero by separability and $\deg D<d$, so $14N<k\le d+12B$ and its first coefficient is $\Delta$.

### Agreement length, reduction modulo primes and the return to the late interval

I checked v4 (12) with an arbitrary divisor $m\mid k$ satisfying $m\le k/(10B)$.
For $3M/(2k)<p\le2M/k$ and $k/m-3B\le j\le k/m$, one has $mj\ge0.7k>10B$ eventually and $1.05M<pmj\le2M$.
Thus the early and late continuations at strides $m$ and $pm$ use actual agreed values.
Successive correction of the coefficients of $P$ by $(1-z^n)^{e_n}$ gives integral exponents and $t_j=\sum_{n\mid j}ne_n$.
Every new divisor at $pj$ carries $p^{1+v_p(j)}$.
The first $3B$ differences are therefore divisible by $p^{1+v_p(m)}$.
The product of the two monic integral characteristic polynomials for the stride powers has degree at most $3B$, so divisibility propagates to the last position.
The trace congruence at $k$ now gives $p^{1+v_p(m)}\mid\Delta$.
With $m=1$ the prime product gives $d\ll k(1+\log|\Delta|)$, using $M\asymp d$ also when $M/k$ stays bounded.

Put $K=(\sqrt B+e)L$, $H_A=\log^+\|A/d\|_\infty$ and $I=\int\log^+|R/d|\,d\nu$ as in v4.
The two groups of roots of $P(rz)$ give the half moment bound $1+2\sqrt2<4$ for $T/d$ by the positive real part of each normalized reciprocal sum, taking the principal square root and using Fatou.
Jensen on the discrepancy numerator divided by $z^k$ gives $\log|\Delta|\le L+I+O(1)$.
Subtracting the log moduli of $P,D$ in the disk adds their nonnegative Green functions to the upper bound with term $-ky$.
The mean per interior root of depth $v$ is $\min(v,y)$.
The half moment and concavity bound the Poisson mean of $\log^+|T/d|$ by $O(\ell_y)$, and each extra cyclotomic root costs $O(\ell_y)$.

Reversal after Poisson averaging gives $H_A\ll K+\sqrt{B(1+I)}$, with the truncation bound $O(B)$ available for large $I$.
At $y=C_2(H_A+K)/k$ the initial $k>14N$ puts $y$ in $[1/(3d),1]$ for fixed sufficiently large $C_2$.
The Green means and the half moment give bounded mean $\log^+|R/d|$ there.
The radial derivative of a linear log modulus has absolute angular mean at most one by the signed Poisson kernel formula.
Integrating away from the exceptional rays costs at most $(12B+b)y$ in returning to the boundary, including endpoint zeros.
The zero numerator gives $I=0$ directly.
Consequently $kI\ll k+BK+B^3/k$ after absorbing the square root term.
Here $BK=o(d)$ with power savings by $3a/2<1$, $2a+c<2$ and $a+2c<2$, and $B^3/k\ll B^3/N=o(d)$ by $c>3a-1$.
Combining with $d\ll k(L+I)$ yields $k\gg d/L$, then $I=O(1)$, $H_A\ll K$ and $|\Delta|\ll d$.

At $p\le X_0$ selection of multiples in $A/D$ modulo $p$ gives numerator $\mathcal C_p(AD^{p-1})$ over $D$.
Agreement through $\lfloor(k-1)/p\rfloor\ge100B-1$ forces the difference numerator of degree at most $14B$ to vanish.
Iteration at $p^j>12B+b$ with $D\mid D_0^{p^j}$ gives $\deg(D_0R)\le\deg D_0$ after reduction, including collisions of roots.
Thus the remainder on dividing $A$ by $D/D_0$ and all coefficients above $b$ vanish modulo each such prime.
Unit leading coefficient makes division compatible with reduction.
In the reversed division the reciprocal coefficients through $12B$ cost at most $\binom{12B+e-1}{e-1}$ for $e>0$ since all extra roots have modulus one.
The log cost $O(K+L+eL)=o(X_0)$ permits lifting by the product of primes in $(X_0/2,X_0]$.
Minimality forces $e=0$.
This gives v8 (3) and (5), using $\ell(F)\le(2B+1)\|F\|_\infty$ for the final numerator and denominator.
The case $R=0$ has denominator one.

### The noncyclotomic poles

Every positive measure factor of $D_0$ costs more than $\mu$, so there is at most one, counted with multiplicity.
A zero measure factor with unit ends has only roots of unity by finiteness of the integral powered lists in a bounded coefficient box.
On any infinite subsequence with a noncyclotomic factor $Q$, its unit ends give interior depth $m(Q)=m(D_0)$ strictly above $\mu$ and at most $(1+o(1))\mu$.
Voutier forces $\deg Q\to\infty$.
Thus v5 applies to this same $A_0,D_0,k$, with no differential equation hypothesis in the use of C1004 v5 (5).

I checked the passage from approximate counts to one exact alternative on the entire orbit.
The reflected energy at $\rho=1-1/d$ and the nonnegative pair losses together cost $O(BL)$ by the discriminant.
The smoothed numerator is at least $1/d$, so choosing one nearest neighbor per root costs $O(BL)$ in total positive log inverse distance.
The signed Poisson average of $\log|D_0|$ differs from its mean by at most $\sqrt{EL}$ for $|z|\le\rho$ with energy $E$.
For the derivative bound in C1007 v1, the real part of $J/(u+J)$ for a positive real part sum $J$ is at least $1/4$ on $|J|>u$ and has mean $J(0)/(u+J(0))$.
Splitting by root location gives the weak bound for $T/d$, and the Poisson density at most $2d$ gives log cost $O(L)$ after tail integration.
This proves the error term in v5 (9).

At depth cutoff $\eta=1/(BL^6)$, discarding shallow centers and those with a neighbor closer than $r_\beta=\exp(-Bh_\beta L^{12})$ costs $O(L^{-6}+L^{-11})=o(\mu)$.
The radius interval has length $r_\beta/8$ and at most $r_\beta/50$ is forbidden by the $P$ roots.
The chosen disks are disjoint and each isolates one denominator root.
Depths throughout them differ from the respective center depths by $O(e^{-L^6})$.
For a root of depth $v$ in either list, the Poisson sum over a center layer $[h,2h)$ is $O(B+\sqrt{BL}/h)$ by the reflected energy.
Within distance $h/4$ one has $v\asymp h$ and at most $O(\sqrt{BL})$ centers by this bound for $h\le B^{-1/2}$ and by total depth otherwise.
Each near term costs $O(BhL^{12})$ even at its own center's circle.
The far terms sum to $O(v(B+\sqrt{BL}/h))$ since $|z-\xi|^2\gg h^2+\Delta_\beta^2$ for the angular distance $\Delta_\beta$.
Summing layers and roots costs $O(B^{3/2}L^{14}\mu)=o(k\mu)$.

Discarding circles with Green supremum above $kh_\beta/4$ therefore loses $o(\mu)$ in depth.
Since $\sqrt B L=o(k\eta)$ the remaining integrals of $(T-R)/z$ divided by $2\pi i$ give $c_\beta-n_\beta$ of modulus at most $e^{-kh_\beta/3}$.
Disjointness gives $\sum n_\beta h_\beta\le\mu+o(\mu)$, so counts zero or one retain at least $(1/2-o(1))\mu$ in depth.
For $J=A_0(A_0+\theta D_0)$ its value there is $c_\beta(c_\beta-1)(\theta D_0(\beta))^2$.
A nonzero resultant over all conjugates of $Q$ would have log modulus at most $O(B^{3/2}L)+2\deg(D_0)m(Q)-(1/6-o(1))k\mu<0$, impossible for a nonzero integer.
Irreducibility forces one divisibility, also immediate for $J=0$.
Coprimality excludes $Q\mid A_0$ and simplicity gives weight one everywhere on $Q$.
When the factor is absent take $Q=1$.
Matching the residues $-\zeta c_\zeta$ leaves a constant by the degree bound, and evaluation at zero makes this constant vanish.

### The same cyclotomic sum in both circle tests and in the formal series

The remaining sum is $C=R-T_Q\in\mathbb Q(z)$.
Cyclotomic irreducibility gives complete primitive orders of total size at most $2B$, and the simple pole formula puts each weight in $\mathbb Q(\zeta)$ equivariantly.
The formal Euler calculation applies to $Q$ by its constant term one, also for $Q=1$.
Thus $v_j=[z^j]C$ is integral and $v_{pj}\equiv v_j\bmod p$ for every $j\ge1$ and prime $p\le X_0\gg d/(BL)$.
Here $[z^j]T_Q$ sums inverse powers of the roots of $Q$ and needs no reciprocity assumption on $Q$.

For $U=\exp(-\sum_{j\ge1}v_jz^j/j)$, the series $P/(QU)$ has constant one and negative Euler logarithmic derivative $T-R$.
In characteristic zero the first nonconstant term $b z^l$ of a unit contributes $-lb z^l$ at exactly the same order.
Hence $U\equiv P/Q\bmod z^k$ and the coefficients of $U$ through $k-1\gg d/L$ are integers.
This supplies the extra premise in v6 independently of any integrality of its weights.
The example $C=z^q/(1-z^q)$ for prime $X<q\le B$ in v6 illustrates the distinction since $[z^q]U=-1/q$ there.

For the first circle the available radii have length comparable to $L^2/\sqrt d$, and the forbidden intervals around all root moduli of $P,D_0$ have total length $O(d^{-3})$.
At the chosen $y_0$, the roots of depth at least $y_0/2$ number $O(1/y_0)$ and cost $O(L)$ each.
Shallower interior roots of depth $v$ have distance $\gg y_0$ and each costs $O(v/y_0)$ by the Green identity.
The combined bound $O(L/y_0)$ is $o(ky_0)$ since $ky_0^2\gg L^3$.
Also $\sqrt B L+\log d=o(ky_0)$, including the cost of restoring the factor $d$ in v8 (5).

At $y=1/B$, $k/B\gg d/(BL)$ dominates $\sqrt B L+\log d$ by $3a/2<1$.
The Green means give exceptional measure $O(B/k)$ at threshold $k/(2B)$.
Removing distances below $d^{-4}$ costs $O(d^{-3})$ more since each arc lies on a circle of radius at least $1/2$.
Thus $|E|\ll BL/d$.
On both good sets $|T-R|\le1$ and every fraction in $T,T_Q$ costs at most $d^4$ since $Q\mid D_0$.
The identity $C=T-T_Q-(T-R)$ gives both bounds with one fixed $C_0$ before any cyclotomic weight is known.

### Why the two estimates suffice in v6

The ordered prime divisor bound $n/\varphi(n)\le1+\log_2 n$ gives first $n\ll B^2$ and then $\sum n\ll BL$.
In the exterior Poisson estimate the factors $(z-\eta)/(z-R^2\eta)$ at radius $R=e^{-y}$ have modulus $1/R$ and cancel the poles.
Inversion gives an analytic function even at the inverted origin, and the continuous log majorant reproduces the boundary bound by the Poisson kernel.
At $\zeta$ the canceled factor supplies $1-R^2$ in recovering the weight.
Balancing the small denominator spacing with the large order count at $Z=(BL/w)^{1/3}$ gives the arc count in v6 (6).
Summing dyadic distance ranges at $y_0$ gives the uniform bound $O(d^{h_0}L^4)$ for $\log^+|c_\zeta|$, where $h_0=(2a-1/2)/3$.

For a largest nonconstant order $n$ and $p\nmid n$, write the period as $p^e M'$ with $p\nmid M'$.
Projection on the subsequence of stride $p^e$ merges precisely the orders $np^i$ present for $0\le i\le e$.
For $i>0$ the $\varphi(p^i)$ lifts have a common weight by maximality, so these terms disappear in differences.
Taking the gcd of the period and the lengths $M'$ obtained for all prime divisors of the period coprime to $n$ leaves a multiplier $D$ with $\log D=O(L^2)$ making every weight difference integral.
Reindexing the projection by $p$ modulo $M'$ and canceling $M'$ modulo $p$ after this multiplication gives $D(w_{pj}-w_j)\in p\mathbb Z[\zeta_n]$ at every indicated prime.

The stabilizer $H$ is the intersection of kernels of the characters with nonzero transform of $w$.
Each strict reduction at least halves the subgroup size, so $O(L)$ characters suffice.
For a nonprincipal chosen character, subtracting $w_1$ makes its transform times $D$ integral.
At $p\nmid n\varphi(n)$ with $\chi(p)\ne1$, the factor $1-\chi(p)^{-1}$ divides the order of the character value and is invertible modulo $p$.
Consequently the integer norm is divisible by $p^{[K:\mathbb Q]}$ in the cyclotomic field $K$ containing both the weights and the character values.
All conjugate weights obey the first circle estimate, giving $O(d^{h_0}L^5)$ exceptional primes up to $Y=\min(X_0,d)$.
The margin $(1-a)/2-h_0=(4-7a)/6>0$ permits counting products of two distinct surviving primes up to $\sqrt n$ when $n>X_0$.
These products are distinct modulo $n$ since they are distinct in $[1,n]$.
For $n\le X_0$ counting representatives up to $Y$ suffices.
Thus the index is $O(L^2)$.

If the mean $W_n$ of the positive log weights were $O(L^4)$, the norm of $D(w_u-w_1)$ on each outside coset would leave only $O(L^6)$ exceptional primes in total.
Equivariance makes that difference nonzero there.
For the centered coset indicator, an additive frequency of order $m$ has at least $\varphi(m)/[\Gamma:H]$ translates, canceling the index in Parseval.
Fourier inversion and the geometric interval sum give the uniform discrepancy $\sqrt n\,d^{o(1)}$.
Truncating inclusion and exclusion at $\lceil(\log L)^2\rceil$ costs $d^{o(1)}$ terms and a tail $o(YL^{-8})$ from the factorial bound with reciprocal sum $O(\log L)$.
The product $\prod_{p\in\mathcal P}(1-1/p)$ is at least $1/(1+|\mathcal P|)$ by ordering the primes.
Nonunit multiples have zero centered indicator and other multiples permute the cosets.
Thus the weighted count is $o(YL^{-6})$ by $a/2<1-a$, although all survivors lie in $H$ and a proper subgroup would give at least half the count $\gg YL^{-6}$.

On the second circle, averaging the nonzero grid differences for orders $m,l$ uses multiplicity $\gcd(m,l)$ and denominator $\operatorname{lcm}(m,l)$.
The distance sum after averaging is $O(L^3)$, and the averaged Poisson kernel is $O(L(1+B/m))$ with mass one.
From a uniform log bound $O(d^h L^4)$ the exceptional contribution costs $O(L^6(d^{h+a-1}+d^{h+2a-1}/m))$.
Hence orders above $d^s$ for $s=h+2a-1+\epsilon$ have mean $O(L^4)$.
The largest nonconstant order must remain below or at this cutoff, so all removed orders have individual log bounds $O(L^4)$.
Removal affects only the analytic sums and preserves these log bounds on the good sets since $By_0\to\infty$.
The retained spacing $d^{-2s}$ on the first circle gives new exponent at most $\max(0,2s-1/2)$.
Above $s=1/4$ the cutoff exponent decreases by at least $(8-14a)/3-2\epsilon>0$ for fixed sufficiently small $\epsilon$.
Finitely many steps force the impossible bound on $W_n$.
All weights are therefore constant and rational on each order.

Möbius inversion over multiples now gives rational binomial exponents supported on divisors of the orders.
Every index in this support is $O(BL)=o(d/L)$.
The product has the prescribed logarithmic derivative and constant term, so it equals $U$ formally.
Removing earlier integral factors preserves the integral prefix, and the coefficient at the next index $m$ is $-e_m$.
This proves integrality of every exponent and of every order weight, including signed products.
The empty set gives $U=1$.

### The full prime power and the hypotheses of v7

Now $P/(QU)\in1+z\mathbb Z[[z]]$ through every degree, so $\Delta=-k[z^k](P/(QU))$ and $k\mid\Delta$.
Returning to v4 (12) with $m=p^{v_p(k)}$ gives one further factor $p$ in $\Delta/k$ whenever $m\le k/(10B)$.
Three exceptional prime powers would have product greater than $(k/(10B))^3>k$ since $k^2/B^3\to\infty$.
They are coprime divisors of $k$, so at most two are lost.
If $d/k$ were unbounded, along a subsequence tending to infinity the remaining primes would give $\log|\Delta/k|\gg M/k\gg d/k$.
This contradicts $|\Delta|\ll d$.
This step uses the original late dependence for the very same $k,\Delta$.

Thus $k\ge\kappa d$ for fixed $\kappa>0$ on the tail.
The two length bounds give a fixed $K$ in v7 (2).
The squarefree integral $D_0$ has constant one, contains $Q$ and vanishes on all retained orders, with numerator $A_0$ integral.
Here $Q=1$ or $Q$ is irreducible noncyclotomic and squarefree with constant one, degree at most $2B$ and $m(Q)\le2\mu$ eventually.
There are at most $2B$ distinct torsion poles with real integral weights common on each order.
These verify all the hypotheses in v7 (1)–(2).

I checked the degree estimate before applying cancellation.
For $J$ the product of the normalized distinct cyclotomic factors, $D=QJ$ and $A=DR$ have degrees at most $4B$.
The same reflected discriminant estimate on $Q,J$ separately controls the denominator in the disk.
The boundary mean of $\log^+|R|$ is initially $O(\sqrt B L)$ by the given lengths and the nonnegative mean of $\log|D_0|$.
Reversal at depth $B^{-1/4}$ gives $\log^+\|A\|_\infty\ll B^{3/4}L$.
At a sufficiently large fixed multiple of $B^{3/4}L/k$ the Green means and the derivative estimate give mean positive logarithm $O(L)$ for $R$.
The return cost $O(B^{7/4}L/d)=o(1)$ uses the strict exponent $7a/4<1$.
Reversal at depth $B^{-1/2}$ now gives the error term $O(\sqrt B L)$ of v7 (10).

At $y=d^{-3/5}$ excluding the zero grid difference gives a fraction $O(HByL^2)=o(1)$ of nonisolated roots in each order for fixed $H$.
The Green exceptional set costs $O(1/(ky))$, spoiling at most $O(d^{1/5})$ disjoint arcs.
Each order above $d^{6/25}$ has $\gg d^{6/25}/L$ points.
The real part of each logarithmic derivative has absolute integral at most the degree by the two signed kernel formulas, including real part $-1/2$ almost everywhere at equality of radii for one root.
The retained central kernels have mass bounded below, and for each other source disjointness charges just one tail of mass $O(1/H)$.
The constant terms cost $O(By)S_c$.
Uniform weights per order therefore give (14) with a constant independent of $H$.

On the separated circle of depth $y_0\asymp L^2/\sqrt d$, inner roots have only nonpositive Fourier modes.
For positive mode $j$ the omitted reflected terms cost $m(F)/y_0$ at most, and the radial changes cost at most $2jm(F)e^{jy_0}$ for $F=P,Q$.
Since $jy_0=o(1)$ through $V_0=d^{3/10}$, the energy bound gives $|C_j|\ll\sqrt{jdL}$ there.
Divisor inversion costs $O(\sqrt{dL}\,V_0^{3/2})=O(d^{19/20}\sqrt L)=o(d)$ for $\sum_{m\le V_0}m|e_m|$.
For larger multiples the contribution to orders through $W_0=d^{6/25}$ costs at most $W_0\tau(v)^2$ per $|c_v|$ with $v>V_0$.
Its ratio to $\varphi(v)$ is $O(Ld^{-3/100})$ by the divisor estimate with exponent $1/20$.
Fixing $H$ large before taking $d$ large permits absorption of both tails and yields $S_c=O(d)$.

### The integral comparison and its supporting arguments

Normalize $\Psi_n=\Phi_n/\Phi_n(0)$, including $\Psi_1=1-z$.
The identity $c_n=\sum_{n\mid m}e_m$ gives $U=\prod_n\Psi_n^{c_n}=U_+/U_-$ with $\deg U_++\deg U_-=S_c$.
The polynomials $X=PU_-$ and $Y=QU_+$ are integral of constant one, with $d\le D_*=\max(\deg X,\deg Y)\le C_*d$ and $0<m(X)+m(Y)\le3\mu$.
Since $T_X-T_Y=T-R$, the first unequal coefficient of $X,Y$ has index $k$.
C345 v961 (2) takes this pair, degree bound $D_*$, order $k$, fixed fraction $\delta_*=\min(1,\kappa/C_*)$ and both approximating polynomials one with joint height zero.

I checked the comparison proof at this specialization.
Removing the normalized gcd preserves the order since it is a unit at zero.
The coprime pair $P_0,Q_0$ has nonzero integral resultant at its actual degrees.
For its common logarithmic norm $F$, the pairing of the smoothed differences $p_r-F_r,q_r-F_r$ is nonpositive by opposite monotonicity in their difference.
The reflected cross distances in C917 v87 (11) lose at most the smoothing parameter times the product of degrees in the log resultant estimate.
Uniform convergence of the common norm by coprimality and the lower limit of its nonnegative energy series give $2\mathcal D(F)\le(\deg P_0+\deg Q_0)\bar F$.

The disjoint ball selection for the crossing radius costs a summable $O(2^{-j}(j+1)^2)$ at scale $j$.
The Lipschitz majorant enlarges the crossing test by at most a factor three.
At depth $\epsilon s(t)$ its kernel retains mass at least $1-O(\sqrt\epsilon)$ by comparison on the arc of radius $\sqrt\epsilon\,s(u)$ about $u$.
Applying this to each nonnegative deficit from $F$, using the radial energy integral and the one-sided loss per factor, gives the signed transfer cost $O_{\delta_*}(\sqrt\epsilon(1+h))$ for joint height $h$.
At depths $sv$ with $1\le v\le2$, averaging the Green terms controls even a coincident radius by the integrability of the logarithmic singularity.
For large $D_*s$ and negligible normalized depth potential, the agreement term $-ksv$ forces the quotient close to one outside a set of $v$ of vanishing measure.
The complex kernel bound on compact subsets of $\Re v>0$ gives locally bounded normalized extensions, so subsequential analytic limits vanish on $[1,2]$ and at fixed $\epsilon$.
The crossing estimate integrates the exceptional angles, and taking $\epsilon$ then the continuation tolerance small absorbs the unknown height.
Adding back the gcd preserves the bound with total measure included.
This yields a fixed bound on the uncentered $L^1$ norm of $\log|X/Y|$.

I also checked the arithmetic implication in C147 v198.
If cancellation fails along a sequence with total measures $\mu_i\to0$, its integral formal binomial expansions have infinite support.
Dividing both polynomials by the same outer function with boundary modulus equal to the larger modulus yields bounded analytic pairs with common constant at least $e^{-(\mu_i+H)/2}$ for a fixed logarithmic norm bound $H$.
The coefficient induction fixes each occupied exponent before taking the ordered limit.
Translation trivial on earlier frequencies detects a new generator with coefficient bounded away from zero.
For each fixed prefix the regularized paired denominator factors are bounded by two and converge almost everywhere to one, so this test survives removal of the denominators even in a non-Archimedean order.
Continuity of translation in $L^2$ forces finite generation.
The reflected derivative cutoff costs bounded kernel norms by two summations by parts.
The correction through a fixed number of occupied indices on a fixed scale tends to zero by $\|D-1\|_2^2=e^{2\mu_i}-1$ in that proof.
Möbius inversion preserves the first occupied ranks, so the ordered Littlewood bound controls their harmonic sum.
After removal of the first finitely many factors this gives the growth bound in (6) and absolute convergence after each positive damping.
Jensen on finite ordered spectra passes to the bounded denominator by Fejér approximation and reverse Fatou.
The resulting uniform log norm gives a finite real measure with the symmetric divisor coefficients of v197 (6).

In v197 each noncentral row multiplied by its transverse coordinate is an integer Fourier–Stieltjes transform.
Infinite support would give a line with an infinite nonzero coset pattern, hence a nonzero periodic part after finitely many exceptions.
Common domination makes the difference in (7) periodic with a fixed period for all large eligible primes, by the lattice spacing $1/s$ there.
The new atoms would cost $(p-1)/p^2$ times a fixed positive mass on disjoint sets, contradicting finiteness.
Finite rows give integral Laurent coefficients before specialization.
Disintegration retains the absolutely continuous projection densities simultaneously at every positive index.
The off-diagonal block norms are $o(\sqrt N)$ pointwise by summability of the squared Taylor coefficients.
The determinant estimate then gives $|D_N|^{1/N}\to0$ almost everywhere, and Fatou with the integrable log majorant and successive Jensen inequalities forces eventual identical vanishing of the determinants.
A first recurrence failure would give a larger nonsingular leading square by the nonzero anti-diagonal.
Rationality with bounded degrees almost everywhere now bounds each row coefficient by $2D/l$ in the notation there.
Möbius inversion gives $4D/\sqrt l$ for the integral exponents, forcing finite support in every coordinate and contradicting the infinite tail.

Thus for sufficiently small total measure all noncyclotomic factors cancel with multiplicity.
The divisor $P$ of $X$ cannot divide $Y$ since $\deg Q<d$ and $U_+$ has only torsion roots.
This contradiction proves (1).

### Consequences and limits

For fixed $0\le a_0<4/7$ choose a fixed $a$ strictly between $\max(1/2,a_0)$ and $4/7$.
After trimming, padding a relation by zeros gives a nonzero dependence on the indicated rows because every corresponding translate lies in $[M,3M]$.
For (2) select a nonsingular integer minor on the first $B$ columns.
The model has rank at most $s$ even with repeated or zero nodes since every observed exponent is positive.
Expanding first in model and error columns forces at least $B-s$ errors.
Replacing surviving model columns by actual columns minus errors preserves that count.
For maximum error $\varepsilon\le1$ the distinct root expansion gives $1\le3^B B!d^B e^{3M\mu}\varepsilon^{B-s}$.
Using $B-s\ge B/2$ and $M\le d/\delta$ proves (2) with the stated dependence and no size assumptions on the nodes or weights.
Larger errors already satisfy it.
Neither endpoint for $a$ is asserted.
The comparison theorem is applied to initial coefficients of the cleared pair arising under the assumed dependence.
It supplies no general approximation to the initial coefficients of $P$ and no upper bound conflicting with the rank estimate.

### Evidence and source limits

I found the local source evidence sufficient for the uses below.
I checked the indicated statements and their applicability through the cited local inspections, without a new audit of the original publications or formal verification.
The measure is total with the leading coefficient retained, so the normalized height issue recorded for Den09 does not enter the calculation.
For boundary zeros I used Hay59's centered formula (1.2) with the recorded correction to the separate electronic display.
The interval prime products follow by subtraction at fixed ratios with modulus one and error exponent two in Ked07.
No effective threshold is required.
The cyclotomic substitution argument in v6 also proves the conjugacy used in v8 directly.

For C1006 v3 through v7, the mathematical prefixes through the final mathematical line with one terminal LF match the respective working digests in R2992, R2999, R3000, R3003 and R3004.
The corresponding prefix of C345 v961 matches both R2167 and R2168.
Those of C147 v197 and v198 match R1471 and R1472 respectively.
The prefixes of C1004 v2, C917 v87 and C345 v956 differ in digest from the working inputs in R2968, R1628 and R2164.
I checked the current primitive powering and Euler calculations, reflected pairing and radius arguments directly.
The separate row sum bound in C1004 v2 and the weighted length conclusion in C917 v87 are unnecessary here.
I used prior findings for comparison only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v8 origin](../../claims/Yin_C_G1006_v8.md#origin) | I separated the motivation for the four tests from the mathematical premises. |
| [Finding](#finding) | [C1006 v8 statement](../../claims/Yin_C_G1006_v8.md#statement) | I checked the strict record quantifiers, both bounds, the width consequence and the Vandermonde case. |
| [Finding](#finding) | [C1006 v8 poles](../../claims/Yin_C_G1006_v8.md#poles) | I checked the common rational function, residue signs, congruences and integral prefix. |
| [Finding](#finding) | [C1006 v8 circles](../../claims/Yin_C_G1006_v8.md#circles) | I checked both radii, all root exclusions and the uniform bounds for the same remainder. |
| [Finding](#finding) | [C1006 v8 arithmetic](../../claims/Yin_C_G1006_v8.md#arithmetic) | I checked the signed integers, divisibility by the entire index and proportional agreement. |
| [Finding](#finding) | [C1006 v8 exclusion](../../claims/Yin_C_G1006_v8.md#exclusion) | I checked all hypotheses of v7, the contradiction, padding and the approximation bound. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), finiteness, strict comparison, irreducibility and reciprocal unit normalization. |
| [Finding](#finding) | [C1006 v4 statement](../../claims/Yin_C_G1006_v4.md#statement) | I checked the precise dependence hypothesis, (1) through (5), the conditional gain and (6). |
| [Finding](#finding) | [C1006 v4 powers](../../claims/Yin_C_G1006_v4.md#powers) | I checked the bilateral extension and both shifted pencils including the leading coefficient. |
| [Finding](#finding) | [C1006 v4 radical](../../claims/Yin_C_G1006_v4.md#radical) | I checked the discriminant estimate and the logarithmic cost of the squarefree layer. |
| [Finding](#finding) | [C1006 v4 blocks](../../claims/Yin_C_G1006_v4.md#blocks) | I checked prime intervals, multiplicity rounding, minor size and overlap. |
| [Finding](#finding) | [C1006 v4 prefix](../../claims/Yin_C_G1006_v4.md#prefix) | I checked the second continuation, the truncation and the minimal denominator. |
| [Finding](#finding) | [C1006 v4 comparison](../../claims/Yin_C_G1006_v4.md#comparison) | I checked both strides, the endpoints and the exact modulus in (12). |
| [Finding](#finding) | [C1006 v4 circle](../../claims/Yin_C_G1006_v4.md#circle) | I checked the half moment, Jensen bound and positive Green corrections. |
| [Finding](#finding) | [C1006 v4 length](../../claims/Yin_C_G1006_v4.md#length) | I checked the radial return, absorption and the bounds on the index and discrepancy. |
| [Finding](#finding) | [C1006 v4 cartier](../../claims/Yin_C_G1006_v4.md#cartier) | I checked every small prime, iterated coefficient selection and the integral lift. |
| [Finding](#finding) | [C1006 v4 stride](../../claims/Yin_C_G1006_v4.md#stride) | I checked the two possible omissions and the prime product after division by the index. |
| [Finding](#finding) | [C1006 v4 approximation](../../claims/Yin_C_G1006_v4.md#approximation) | I checked the integer minor estimate for arbitrary complex exponential models. |
| [Finding](#finding) | [C1006 v5 statement](../../claims/Yin_C_G1006_v5.md#statement) | I checked the conditional dichotomy on the whole orbit of the unique factor. |
| [Finding](#finding) | [C1006 v5 scale](../../claims/Yin_C_G1006_v5.md#scale) | I checked total depths and the scale inequalities for the chosen exponent. |
| [Finding](#finding) | [C1006 v5 energy](../../claims/Yin_C_G1006_v5.md#energy) | I checked the pair losses, discriminant and nearest neighbor sum. |
| [Finding](#finding) | [C1006 v5 poisson](../../claims/Yin_C_G1006_v5.md#poisson) | I checked the signed Poisson term and the derivative tail estimate. |
| [Finding](#finding) | [C1006 v5 disks](../../claims/Yin_C_G1006_v5.md#disks) | I checked the discarded depth, separation and choice of radii. |
| [Finding](#finding) | [C1006 v5 green](../../claims/Yin_C_G1006_v5.md#green) | I checked near and far contributions in each layer and their sum. |
| [Finding](#finding) | [C1006 v5 counts](../../claims/Yin_C_G1006_v5.md#counts) | I checked the contour sign and the depth charged to counts of at least two. |
| [Finding](#finding) | [C1006 v5 resultant](../../claims/Yin_C_G1006_v5.md#resultant) | I checked the integral product over the entire orbit and the exclusive alternatives. |
| [Finding](#finding) | [C1006 v3 primes](../../claims/Yin_C_G1006_v3.md#primes) | I checked the signed Euler expansion for a unit series and the new divisors at a prime multiple. |
| [Finding](#finding) | [C1006 v3 shift](../../claims/Yin_C_G1006_v3.md#shift) | I checked the shifted square identity and the factor from primitive powering. |
| [Finding](#finding) | [C1006 v3 sublist](../../claims/Yin_C_G1006_v3.md#sublist) | I checked the Poisson extension of each reflected factor including a boundary root. |
| [Finding](#finding) | [C1006 v6 statement](../../claims/Yin_C_G1006_v6.md#statement) | I matched both controls and the additional integrality premise with the same sum. |
| [Finding](#finding) | [C1006 v6 orders](../../claims/Yin_C_G1006_v6.md#orders) | I checked the period, total order bound and the proof of primitive conjugacy. |
| [Finding](#finding) | [C1006 v6 poisson](../../claims/Yin_C_G1006_v6.md#poisson) | I checked cancellation at boundary poles and inversion of the exterior disk. |
| [Finding](#finding) | [C1006 v6 spacing](../../claims/Yin_C_G1006_v6.md#spacing) | I checked the arc count and the uniform individual exponent from the first circle. |
| [Finding](#finding) | [C1006 v6 projection](../../claims/Yin_C_G1006_v6.md#projection) | I checked merged fibers, the multiplier of differences and reduction at every eligible prime. |
| [Finding](#finding) | [C1006 v6 index](../../claims/Yin_C_G1006_v6.md#index) | I checked the character norms, exceptional count and products of distinct primes. |
| [Finding](#finding) | [C1006 v6 cosets](../../claims/Yin_C_G1006_v6.md#cosets) | I checked the norm averaged over conjugates and the uniform Fourier discrepancy. |
| [Finding](#finding) | [C1006 v6 sieve](../../claims/Yin_C_G1006_v6.md#sieve) | I checked the truncation tails and the contradiction for a proper stabilizer. |
| [Finding](#finding) | [C1006 v6 average](../../claims/Yin_C_G1006_v6.md#average) | I checked the grid multiplicities and the averaged exceptional contribution. |
| [Finding](#finding) | [C1006 v6 descent](../../claims/Yin_C_G1006_v6.md#descent) | I checked the positive decrement and preservation of the original arithmetic data. |
| [Finding](#finding) | [C1006 v6 integrality](../../claims/Yin_C_G1006_v6.md#integrality) | I checked inversion over multiples and the induction within the integral prefix. |
| [Finding](#finding) | [C1006 v6 limits](../../claims/Yin_C_G1006_v6.md#limits) | I checked the example showing why the extra series hypothesis matters. |
| [Finding](#finding) | [C1006 v7 statement](../../claims/Yin_C_G1006_v7.md#statement) | I matched the representation, signs, multiplicities and both fixed constants in (1) and (2). |
| [Finding](#finding) | [C1006 v7 factors](../../claims/Yin_C_G1006_v7.md#factors) | I checked normalized cyclotomic products and the initial boundary integral. |
| [Finding](#finding) | [C1006 v7 moments](../../claims/Yin_C_G1006_v7.md#moments) | I checked the squarefree estimates separately for each needed factor. |
| [Finding](#finding) | [C1006 v7 green](../../claims/Yin_C_G1006_v7.md#green) | I checked both derivative bounds, the return cost and the strict exponent restriction. |
| [Finding](#finding) | [C1006 v7 separation](../../claims/Yin_C_G1006_v7.md#separation) | I checked the uniform proportion of isolated roots after deleting equal grid points. |
| [Finding](#finding) | [C1006 v7 arcs](../../claims/Yin_C_G1006_v7.md#arcs) | I checked the exceptional arc count, central mass and the single tail cost per source. |
| [Finding](#finding) | [C1006 v7 fourier](../../claims/Yin_C_G1006_v7.md#fourier) | I checked positive modes, omitted interior roots and the frequency cutoff. |
| [Finding](#finding) | [C1006 v7 divisors](../../claims/Yin_C_G1006_v7.md#divisors) | I checked both inversions and the total contribution of large multiples to small orders. |
| [Finding](#finding) | [C1006 v7 comparison](../../claims/Yin_C_G1006_v7.md#comparison) | I checked the actual degree, initial coefficients and surviving irreducible factor. |
| [Finding](#finding) | [C1006 v2 minors](../../claims/Yin_C_G1006_v2.md#minors) | I checked proportionality of repeated root columns and the joint growth cost. |
| [Finding](#finding) | [C1004 v2 shift](../../claims/Yin_C_G1004_v2.md#shift) | I checked primitivity by reduction of the multiplication determinant at every prime. |
| [Finding](#finding) | [C1004 v2 classes](../../claims/Yin_C_G1004_v2.md#classes) | I checked formal correction of coefficients and the sign change for the negative Euler derivative. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I checked the polynomial hypotheses alone suffice for (5). |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the layer discriminant, radial smoothing and coefficient estimate. |
| [Finding](#finding) | [C1004 v10 height](../../claims/Yin_C_G1004_v10.md#height) | I checked the root formula in (5) and its direct extension to all interior points. |
| [Finding](#finding) | [C904 v334 smoothing](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected logarithm and square summability at a circle zero. |
| [Finding](#finding) | [C904 v337 derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment proof for both groups after rescaling the roots. |
| [Finding](#finding) | [C1007 v1 derivative](../../claims/Yin_C_G1007_v1.md#derivative) | I checked (2) for the polynomial derivative after division by the degree. |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | I checked the integral conclusion (2) with both approximation polynomials one. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the sign of the smoothed pairing and the radial energy identity. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the Lipschitz majorant and its first moment. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the mass lower bound and transfer of the signed logarithm. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | I checked the two denominator signs, averaged poles and analytic continuation. |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the order of the small constants and absorption of the height. |
| [Finding](#finding) | [C345 v961 integer](../../claims/Yin_C_G0345_v961.md#integer) | I checked removal of the gcd and the uncentered norm bound for the original pair. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I checked both Fourier signs in (3) for one entry on each side. |
| [Finding](#finding) | [C917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked the reflected cross resultant and (11) before removing smoothing. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | I checked the covering estimate for a finite positive measure including atoms. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | I checked the averaged Green singularity and one-sided cost per root. |
| [Finding](#finding) | [C345 v956 scale](../../claims/Yin_C_G0345_v956.md#scale) | I checked the real kernel bound on the selected range of radii. |
| [Finding](#finding) | [C345 v956 propagation](../../claims/Yin_C_G0345_v956.md#propagation) | I checked the complex kernel bound and continuation on compact subsets. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflected factorization and positive Fourier identity for the derivative. |
| [Finding](#finding) | [C147 v198 gap](../../claims/Yin_C_G0147_v198.md#gap) | I checked the small total measure criterion at a fixed logarithmic norm bound. |
| [Finding](#finding) | [C147 v198 pair](../../claims/Yin_C_G0147_v198.md#pair) | I checked the bounded pair, ordered limit and regularized removal of denominators. |
| [Finding](#finding) | [C147 v198 block](../../claims/Yin_C_G0147_v198.md#block) | I checked the cutoff norms and the error with fixed rank and scale before inversion. |
| [Finding](#finding) | [C147 v198 damping](../../claims/Yin_C_G0147_v198.md#damping) | I checked damping, Jensen and the finite signed measure used for cancellation. |
| [Finding](#finding) | [C147 v197 limit](../../claims/Yin_C_G0147_v197.md#limit) | I checked the passage to the compact dual and its Fourier conventions. |
| [Finding](#finding) | [C147 v197 lattice](../../claims/Yin_C_G0147_v197.md#lattice) | I checked the translation test for finite generation. |
| [Finding](#finding) | [C147 v197 slices](../../claims/Yin_C_G0147_v197.md#slices) | I checked the line reduction, periodic differences and disjoint mass contradiction. |
| [Finding](#finding) | [C147 v197 hankel](../../claims/Yin_C_G0147_v197.md#hankel) | I checked integral Laurent determinants, specialization and finite support. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked the Fourier normalization and Möbius inversion of the binomial logarithms. |
| [Finding](#finding) | [C147 v134 scales](../../claims/Yin_C_G0147_v134.md#scales) | I checked the fixed initial range estimate used for cofinality in the finite sum proof. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original normalization and the scope of the unrestricted question for context. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, Section 1, pages 1–2 for the total root formula including the leading coefficient. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the 12 April 2017 notes, pages 3 and 6–7, for primitive factors, integrality and irreducibility. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on page 169 at the strict multiplicative threshold for a nonzero algebraic integer distinct from one. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author version at individual degree at least two for nontorsion roots. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on primitive products over the integers. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the criterion on page 322 of arXiv v2 for zero measure with unit ends. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the recorded boundary zero convention. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Spring 2007 Theorem 4 on page 3 for modulus one and fixed ratio intervals. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked Section 2 of arXiv v1 for the resultant product and coefficient length conventions. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked Theorem 1.1(i) of arXiv v2 for ordered distinct frequencies, complex coefficients and one period. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | I checked published Section 12, (12.2) and Corollary 12.4, for integer transforms on discrete lattices and lines. |
| [Finding](#finding) | [Can63](../literature/Can63/Yin_U001.md#cantor-rationality) | I checked the attribution of the scalar determinant method on page 365 and the separate local parameter argument. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk kernel normalization on pages 12–15 at its recorded scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and reciprocity check at (9). |
| [Finding](#finding) | [R2992](Yin_R_G2992_v1.md#finding) | I compared the prime power calculation for a formal integral quotient. |
| [Finding](#finding) | [R2999](Yin_R_G2999_v1.md#finding) | I compared the reviewed recurrence, discrepancy and conditional stride conclusions. |
| [Finding](#finding) | [R3000](Yin_R_G3000_v1.md#finding) | I compared the reviewed orbit dichotomy and its stated hypotheses. |
| [Finding](#finding) | [R3003](Yin_R_G3003_v1.md#finding) | I compared the two controls and the separate premise for integer weights. |
| [Finding](#finding) | [R3004](Yin_R_G3004_v1.md#finding) | I compared the conditional absolute degree bound and the integral exclusion. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | I compared the fixed degree fraction and integral specialization. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I compared the cancellation argument for unequal degrees and the limits of the older evidence. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I compared the measure and lattice interfaces of the arithmetic theorem. |
| [Finding](#finding) | [R1471](Yin_R_G1471_v1.md#finding) | I compared the recorded source scope for the lattice and determinant arguments. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I compared the primitive powering calculation at its earlier revision. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | I compared the reflected root evaluation at its earlier revision. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | I compared the recorded scope of the earlier radius argument. |
