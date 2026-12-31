---
author: Yin
---

# Independent review of the late Hankel rank bound in C1006 v8

## Finding

At 2026-12-31T01:28 UTC I found **no mathematical gap** in the [fixed candidate](../../claims/Yin_C_G1006_v8.md#statement).
I checked the entire working file `mathematics/claims/Yin_C_G1006_v8.md` with SHA-256 `0927CB8F7BF83FDEBE2C6F3C0E35EA8536D65C0FB42B98A3380FB6FD7C3DE494`.
The eventual full column rank, the exclusion for every fixed smaller exponent and the approximation bound hold along the stated shrinking strict records, uniformly for the indicated integers $M$.
This finding concerns an intermediate implication and gives no Task verdict.

I acted for Sheng Yin as a separate Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed candidate, the questions to challenge, the main agent's startup information and the adoption status of earlier inputs.
I formed my first findings from the candidate and the requisite mathematical passages with assessment histories withheld.
I then compared the fixed input decisions, source records and the earlier review evidence identified below.
I used no development dialogue, author defense or parallel review.

### What the late dependence supplies

A failure of uniform eventual rank allows a subsequence with a single offending $M$ chosen for each member.
Bounded degree and bounded measure bound every integral coefficient by the root formula, so $d$ tends to infinity.
Strict decrease rules out a zero root and any factorization with a factor of lower degree and positive measure, since integral factors have nonnegative measure.
The monic irreducible polynomial has no torsion root, and $e^\mu$ is eventually below Smyth's threshold.
Reciprocity gives $P(0)=1$ and identifies the inverse powers in $T_P$ with the stated power sums, including multiplicities.
The interval for $c$ has length $(4-7a)/2>0$, so $c$ can be fixed using $a$ alone.

I checked the production of the rational function in v4 under these assumptions.
Elimination gives a rational dependence, and trimming its extremes leaves a bilateral extension on the asserted inner interval, including the zero sequence for width zero.
A singular initial square of size equal to the minimal recurrence degree $b$ would propagate a shorter annihilating relation in both directions.
For two squares separated by $q$ the powered primitive polynomial retains its leading factor $a_g^q$ because multiplication by $a_g g(X)$ modulo $X^q-Y$ stays invertible over each residue field of rational functions in $Y$.
In the mixed determinants proportional columns discard repeated roots, so the measure cost is $u\mu$ for the whole term with upper index $u$.
This gives v4 (7), with the integral leading multiplier included.
Voutier's bound $\mu\gg L^{-3}$ makes $BL=o(N\mu)$ for $N=\lfloor d^c\rfloor$.
The two applications with last indices $3M-B$ and $14N$ give the respective factors $3/2+o(1)$ and $1+o(1)$ times $\mu$ and force integral recurrences with unit ends.
Two factors of positive measure counted with multiplicity would already cost more than $2\mu$.

For the intervening construction, $p(n+i)$ stays between $1.12M$ and $2.72M$ throughout the prime blocks of v4.
The multiplicity rounding gives $f\mid F^p$, so every entry of the earlier minor is divisible by the entire prime product.
Its logarithm is $\gg d/J$ uniformly since $M/N\to\infty$.
The reflected squarefree estimate uses the nonzero integral discriminant, and repeated cyclotomic factors add $O(BN/d)$ to the logarithm of the length.
Thus $L+\sqrt B L+BN/d=o(d/N)$ in v4 (11), forcing the asserted minor bound.
The auxiliary relations together shift the indices by $O((1+N^2/d)L)=o(B)$ and the intervals $[9J,14J]$ overlap.
The recurrence on $[10B,14N]$ therefore makes truncation of $DT$ at $12B$ sufficient.
Cancellation in this denominator would shorten the bilateral recurrence by backward propagation.
The numerator $-D\theta P-AP$ is nonzero by irreducibility and $\deg D<d$.

Let $m$ be a positive divisor of $k$ with $m\le k/(10B)$ and take a prime $3M/(2k)<p\le2M/k$.
The last $3B+1$ indices ending at $j=k/m$ have $mj\in[0.7k,k]$ and $pmj\in(1.05M,2M]$.
Here $k>14N$ already suffices to use the earlier bilateral sequence at $mj$ and the late one at $pmj$.
The Euler exponents of $P$ give $p^{1+v_p(m)}\mid t_{pmj}-t_{mj}$ since every newly occurring divisor contains this prime power.
At the first $3B$ indices $u_{mj}=t_{mj}$.
The two stride matrices have monic integral characteristic polynomials of total degree at most $3B$, so forward propagation gives the same divisibility for $t_{pk}-u_k$.
Subtracting the congruence at $k$ proves v4 (12) even when $p\mid k$.

Taking $m=1$ first gives $d\ll k(1+\log|\Delta|)$, with bounded $M/k$ immediate.
In the notation of v4 the circle mean for the numerator after removing $z^k$ gives $\log|\Delta|\le L+I+O(1)$.
For the uniform half moment bound, each nonempty group of inside or outside fractions reduces, up to sign and the constant term, to an average with positive real part and value one at zero.
Its analytic square root has real part at least its modulus divided by $\sqrt2$.
The factor logarithms extend by Poisson averaging even at boundary zeros by square summability of their Fourier coefficients.
The mean Green cost per interior zero is the minimum of its depth and the test depth.
Reversing the numerator after averaging at depth $v$ costs at most $12Bv$, giving $H_A\ll K+\sqrt{B(1+I)}$.
At depth $C(H_A+K)/k$ the negative order term absorbs the boundary bound.
Returning to radius one costs at most $(12B+b)$ times this depth because for each linear factor the absolute value of the real part of its Euler logarithmic derivative has mean at most one.
Consequently $kI\ll k+BK+B^3/k$.
The inequalities $a+2c<2$, $2a+c<2$, $3a/2<1$ and $3a-c<1$ give a strict power saving in $BK+B^3/N$ relative to $d$.
This proves $k\gg d/L$ and then $I=O(1)$ and $|\Delta|\ll d$ before any divisibility by $k$ is needed.

For $p\le X_0$ the agreement through $\lfloor(k-1)/p\rfloor\ge100B-1$ exceeds the reduced numerator degree bound $14B$ for the Cartier difference.
Pulling out $D(z^p)$ and then iterating with $D_0^{p^j}$ gives divisibility by the repeated part $D_2$ modulo each prime, including collisions after reduction.
Division by its unit leading coefficient and expansion of the reversed reciprocal with unit modulus roots cost $O(K+L+eL)=o(X_0)$ in logarithmic size.
The primes above $X_0/2$ through $X_0$ force the remainders and excessive coefficients to vanish over the integers.
Minimality now removes $D_2$, giving the squarefree denominator, v4 (5) and the all-index congruences for the same $R$.
Fourier integration costs a length factor of at most $2B+1$ for each polynomial.

### Removing the possible nontorsion factor

On any subsequence with this factor, strict decrease gives $\mu<m(Q)$ and v4 gives $m(Q)=m(D_0)\le(1+o(1))\mu$.
Both ends of $Q$ have modulus one, so its interior depths sum to $m(Q)$.
The hypotheses of v5 include the numerator length just verified and require only $k\gg d/L$.
I checked the reflected distance loss in v5 (6) by summing over ordered pairs and using the integral discriminant.
It bounds the sum of the positive logarithms of inverse nearest distances by $O(BL)$ even with coincident reflected points.
The derivative distribution estimate for $P$ applies with either sign, and its Poisson average of $\log(1+|T|/d)$ is $O(L)$ since the kernel is bounded by $2d$ on the indicated disk.

With $\eta=1/(BL^6)$, discarding shallow and insufficiently separated centers costs $O(L^{-6}+L^{-11})=o(\mu)$ in depth.
The forbidden radii have total length at most $r_\beta/50$ inside an interval of length $r_\beta/8$.
The selected disks are disjoint and lie inside radius $1-1/d$.
For an interior root of depth $v$ the near centers in a layer of depth $h$ have $v\asymp h$ and number $O(\sqrt{BL})$, using the reflected Poisson count for $h\le B^{-1/2}$ and total depth otherwise.
At far centers the Green terms sum to $O(v(B+\sqrt{BL}/h))$ in that layer.
Summing the near and far bounds over the layers and roots costs $O(B^{3/2}L^{14}\mu)=o(k\mu)$.
The surviving contours give $c_\beta-n_\beta$ upon integration of $(T-R)/z$ with the usual factor $1/(2\pi i)$.
Disjointness bounds the depth of centers with $n_\beta\ge2$ by $\mu/2+o(\mu)$.
The gain in the logarithm of the resultant with $A_0(A_0+\theta D_0)$ is therefore at least $(1/6-o(1))k\mu$ if the resultant is nonzero.
This dominates its possible cost $O(B^{3/2}L)+2N m(Q)$, where $N=\deg D_0$ here.
The resultant must vanish by integrality, and coprimality forces $Q\mid A_0+\theta D_0$, giving weight one on every conjugate.

If this factor is absent, $Q=1$ gives $T_Q=0$.
In both cases the fraction at $\zeta$ has residue $-\zeta c_\zeta$ and the residual polynomial is constant by the degree bound and zero by evaluation at zero.
Cyclotomic irreducibility gives complete primitive orders, and the residue formula over the rationals gives equivariance.
The formal Euler product of $Q$ yields integral coefficients of $T_Q$ with the prime congruences at every index, without requiring reciprocity of $Q$.
Subtracting from $R$ gives exactly v6 (1) for $C$ with $X=X_0\gg d/(BL)$.

### The same sum on both circles

The exclusion of root moduli costs $O((d+2B)d^{-4})$ in radius against an available interval of length comparable to $L^2/\sqrt d$.
On a surviving circle at depth $y_0$, the roots of depth at least $y_0/2$ number $O(1/y_0)$ and cost $O(L)$ each.
For each shallower interior root of depth $v$, the squared distance identity gives a Green term $O(y_0v/y_0^2)$.
The total $O(L/y_0)=O(\sqrt d/L)$ and the error $O(\sqrt B L)$ are both $o(ky_0)$ because $ky_0\gg\sqrt d L$.
This absorbs the factor $d$ in v8 (5) as well.

At $y=1/B$, $k/B\gg d/(BL)$ dominates $\sqrt B L+\log d$ by $3a/2<1$.
The mean bound and nonnegativity give measure $O(B/k)$ where the Green sum exceeds $k/(2B)$.
A disk of radius $d^{-4}$ cuts an arc of normalized length $O(d^{-4})$ on this circle by the chord bound.
The union with the Green exceptional set therefore has measure $O(BL/d)$.
On each required set the discrepancy has modulus at most one and every fraction in $T$ or $T_Q$ costs at most $d^4$ because $Q\mid D_0$.
Hence $C=T-T_Q-(T-R)$ satisfies (6) and (7) with one fixed exponent, for example $C_0=6$ eventually.
These arguments also apply when the cyclotomic sum is empty.

### The stabilizer and its denominator in v6

I examined the obstruction in which a large period has many prime divisors outside the largest order $n$ with nonconstant weights.
The bound $n/\varphi(n)\le1+\log_2 n$ first gives $n\ll B^2$ and then $\sum_m m\ll BL$ over the orders.
For a prime $p\nmid n$, write $T_{\rm per}=p^e M'$ for the original period, with $p\nmid M'$, and put $w_j=c_{\zeta_n^j}$ for $j\in\Gamma_n$.
In the projection of $v_{p^e j}$ to frequency $u$ modulo $n$, the root of order $n$ contributes $w_{p^{-e}u}$.
Orders $np^i$ with $1\le i\le e$ contribute $\varphi(p^i)b_{np^i}$ when present, independent of $u$ by maximality.
No other order contributes because taking the power $p^e$ removes precisely the prime part of each order.
Thus $M'$ clears every difference of weights at order $n$, including for primes above the congruence cutoff.
The full period also clears these differences.
Bézout therefore gives the denominator $D=\prod_{q\mid n,\ q\ {\rm prime}}q^{v_q(T_{\rm per})}$ of v6 (9).
Each prime power here divides some order and there are $O(L)$ primes, so $\log D=O(L^2)$.

For $p\le X$ prime to $n$, multiplication by $p$ permutes the classes modulo $M'$.
Subtracting the projections at $u$ and $p^{-1}u$ with $u=p^{e+1}j$ gives $M'(w_{pj}-w_j)\in p\mathbb Z[\zeta_n]$.
After scaling by $D$ one can cancel $M'$ modulo $p$ because the scaled difference is integral and $p\nmid M'$.
Equivariance makes $w_u=w_1$ equivalent to membership in the stabilizer $H$ by applying each embedding to this equality.

For a nonprincipal character with nonzero Fourier sum, $\beta_\chi=D\sum_j(w_j-w_1)\chi(j)$ is a nonzero algebraic integer in $\mathbb Q(\zeta_{n\varphi(n)})$.
Translation multiplies the sum by $\chi(p)^{-1}$.
For $p\le X$ with $p\nmid n\varphi(n)$ and $\lambda=\chi(p)^{-1}\ne1$, let $r$ be the order of $\lambda$.
Then $1-\lambda$ divides $r$ in the cyclotomic ring since $\sum_{i=0}^{r-1}(1-\lambda^i)=r$.
As $p\nmid r$, the projection congruence implies integrality of $\beta_\chi/p$.
Every embedding permutes the weights and sends the character values to numbers of modulus one.
Thus the logarithmic cost per embedding is at most $\log(2D\varphi(n))+\max_j\log^+|w_j|$.
The norm is divisible by $p$ to the full field degree, canceling the degree in this estimate.

Fourier inversion identifies $H$ with the intersection of kernels in the nonzero spectrum.
Each strict reduction decreases the intersection size by a factor of at least two, so $O(L)$ characters suffice.
In v6 let $R=e^{-y}$ denote the test radius and $b$ the number of retained roots.
The exterior estimate in v6 (5) costs $by$ on the boundary since $|z-R^2\eta|=R|z-\eta|$ there, and the inverted function is regular at zero.
At $y_0$ the separated small denominators and the full grids of larger orders give the arc count by taking $Z=(BL/w)^{1/3}$ for arc length $w$.
Summing the logarithmic distance losses in dyadic ranges gives $O(d^{h_0}L^4)$ with $h_0=(2a-1/2)/3$.
The number of exceptional primes through $Y=\min(X,d)$ is therefore $O(d^{h_0}L^5)$ including the prime divisors of $n\varphi(n)$.
Here $h_0<(1-a)/2$ exactly for $7a<4$.
For $n\le X$, counting primes by class gives $|H|\gg n/L$.
For $n>X$ the exceptions are $o(\sqrt n/L)$ and $\sqrt n=o(Y)$.
Products of pairs of distinct remaining primes up to $\sqrt n$ give distinct integers in $[1,n]$ prime to $n$, so $|H|\gg n/L^2$.

### Excluding a proper stabilizer and descending

Write $W_m$ for the mean of $\log^+|c_\zeta|$ over primitive roots of order $m$.
For each coset $uH\ne H$, the same nonzero algebraic integer $D(w_u-w_1)$ is divisible by all the primes in that coset through $Y$.
Its mean logarithmic cost is at most $\log(2D)+2W_n$ by permutation of the conjugates.
Thus $W_n\ll L^4$ would leave $O(L^6)$ exceptional primes including the prime divisors of $n$.
For the centered coset indicator the additive Fourier energy is at most $n^2/I$ with $I=[\Gamma_n:H]$.
A nonzero frequency of order $m$ has at least $\varphi(m)/I$ translates with the same coefficient because units lift from $m$ to $n$.
The geometric interval sum and $\tau(n)=d^{o(1)}$ then give the uniform error $\sqrt n\,d^{o(1)}$ in v6 (14).
Inclusion and exclusion through $\lceil(\log L)^2\rceil$ primes has $d^{o(1)}$ terms and error $o(YL^{-8})$ by the factorial bound with reciprocal sum $O(\log L)$.
The sifted count is $\gg YL^{-6}$ by the ordered product bound.
A divisor sharing a prime with $n$ contributes zero and a unit translates the coset, so the centered sum is $o(YL^{-6})$ by $a/2<1-a$.
Every survivor belongs to $H$, forcing a sum at least half the sifted count when $I\ge2$ and giving the contradiction.

On the second circle the full grids of orders $m,l$ give $\gcd(m,l)$ occurrences of each difference at denominator $\operatorname{lcm}(m,l)$.
Omitting zero differences bounds the distance sum per pair of grids by $O(mlL/B)$ and the average over the primitive roots of order $m$ after summing in $l$ by $O(L^3)$.
The averaged Poisson kernel has integral one and supremum $O(L(1+B/m))$ by retaining multiples of $m$ on the full grid.
With $\delta'=a-1/2$ and a current logarithmic bound $O(d^h L^4)$, the exceptional cost in v6 (17) is $O(L^6(d^{h+a-1}+d^{h+2\delta'}/m))$.
Above $d^s$ for $s=h+2\delta'+\epsilon$ this gives $W_m\ll L^4$.
The largest nonconstant order must consequently lie below or at the cutoff eventually.
Every order removed is constant there, so its individual logarithmic costs are $O(L^4)$.
The bound $R/(1-R)\le B$ at both radii bounds the removed sum by $2B^2\exp(O(L^4))$.
Only the analytic sum changes, preserving all the arithmetic projections on the original sequence.
Spacing $d^{-2s}$ now gives the new exponent at most $\max(0,2s-1/2)$.
Since $1/2-h_0-4\delta'=(8-14a)/3>0$, choosing $2\epsilon$ below this margin gives a fixed positive decrement until $s\le1/4$.
Only finitely many uniform estimates are combined, and the resulting $W_n\ll L^4$ is impossible.
Constancy on each order implies rationality by the full embedding action.

### The first discrepancy and the signed product

For the formal series $U$ of v8, $T_{P/(QU)}=T-R$.
Its order $k$ first gives $U\equiv P/Q\bmod z^k$, so the prefix through $k-1$ is integral.
Möbius inversion in v6 supports the rational binomial exponents on indices at most $O(BL)=o(k)$.
After earlier factors are removed, the next coefficient is the negative of its exponent, proving integrality by induction.
The quotient $P/(QU)$ now has integral coefficients at every index, so $\Delta=-k[z^k](P/(QU))$ is a nonzero multiple of $k$.

Use the stride calculation above with $m=p^{v_p(k)}$.
Three excluded prime powers would force $k>(k/(10B))^3$, impossible since $k^2/B^3\to\infty$.
Each remaining prime divides $\Delta/k$.
If $d/k$ tends to infinity on a subsequence, the log prime product in $(3M/(2k),2M/k]$ is $\gg M/k$, with only $O(\log(2M/k))$ lost to the omissions.
This contradicts $\log|\Delta/k|\le\log(d/k)+O(1)$ and gives a fixed proportional agreement.

I checked v7 for $Q=1$ and for the one surviving irreducible $Q$.
The common presentation has the required lengths and $m(Q)\le2\mu$.
For this application v8 (5) already gives the interior error estimate in v7 (10) after restoring $\log d$, since the cyclotomic roots contribute no interior Green terms.
At $y=d^{-3/5}$ the fraction of nonisolated roots of any one order is $O(HByL^2)=o(1)$ for the fixed separation parameter $H>4$ of v7.
Only $O(1/(ky^2))=O(d^{1/5})$ isolated arcs can lose over half their length, negligible against $\varphi(n)\gg d^{6/25}/L$ for every large order.
The real part of each unit weight fraction is half the centered Poisson kernel.
The central mass on each surviving arc is bounded below absolutely, and disjointness bounds all other integrals per pole by $O(1/H)$ plus $O(By)$ for the constants.
The radial real part bound for $T,T_Q$ therefore gives v7 (14) with coefficient independent of $H$.

On the first circle only roots outside the radius contribute to positive frequencies in $T$ and $T_Q$.
The omitted reflected terms cost at most $m(F)/y_0$, and restoring the retained terms costs at most $2jm(F)e^{jy_0}$ for $F=P,Q$.
The discriminant bound in v7 (5) then gives $|C_j|\ll\sqrt{jdL}$ through $d^{3/10}$.
Inversion of $C_j=\sum_{m\mid j}m e_m$ gives a total cost $O(d^{19/20}\sqrt L)$ through this cutoff.
The larger multiples contributing to orders at most $d^{6/25}$ cost $O(Ld^{-3/100})S_c$ by the two divisor counts in v7 (20).
Choosing $H$ first and then $d$ absorbs both errors in $S_c$, proving $S_c\ll d$.

The two products in v8 are the positive and negative parts in the normalized primitive factors $\Psi_n$, including $\Psi_1=1-z$.
Their degrees sum to $S_c$ even when the binomial presentation has cancellations.
For $X=P U_-$ and $Y=Q U_+$, both constant terms are one, $d\le D_*=\max(\deg X,\deg Y)\le C_*d$ and $0<m(X)+m(Y)\le3\mu$.
The same first discrepancy gives $z^k\mid X-Y$.
In C345 v961 (2) take both approximants equal to one, joint height zero, $q=k$ and the fixed fraction $\min(1,\kappa/C_*)$ for $k\ge\kappa d$.
Common factors can be removed at unit constant term, preserving the agreement and leaving a nonzero integral resultant.
The resulting cancellation forces $P\mid Y$, impossible by $\deg Q<d$ and the torsion roots of $U_+$.
This covers empty support as well.

### Rank, errors and scope of the inputs

The contradiction proves (1) even for $2M<d$.
With at least $d$ rows the Vandermonde factorization works since all roots are distinct and nonzero and $B<d$ eventually.
Padding after choosing $\max(1/2,a_0)<a<4/7$ excludes each stated smaller width.
For (2) a nonsingular integer minor on the first $B$ columns has modulus at least one.
The model has rank at most $s$, including zero or repeated nodes and the empty model.
For error $\varepsilon\le1$, expanding by columns and replacing surviving model columns by actual columns minus errors leaves at least $B-s$ errors per term.
Distinct actual roots cost at most $e^{3M\mu}$ together, so $1\le3^B B!d^B e^{3M\mu}\varepsilon^{B-s}$.
Here $B-s\ge B/2$ and $M\le d/\delta$, giving the required constant independently of the nodes and weights.

I found no unresolved source issue at the interfaces checked.
I used the local source inspections at their recorded editions and checked the hypotheses and conventions without reopening original publications or reviewing their proofs anew.
In particular the measure includes the leading coefficient, Voutier bounds the total logarithm, and the fixed ratio prime products use Kedlaya at modulus one with error exponent two.
Bell's primitive orbit statement suffices, and v6 also proves it locally.
The mathematical texts of v4 through v7, ending with one LF before the assessment material, match the respective working digests in R2999, R3000, R3003 and R3004.
I checked the primitive determinant and Euler identity in the current C1004 v2 directly, independently of its row sum estimate.

I checked the integral specialization of C345 v961 and traced its common energy, variable radius and bounded logarithmic ratio inputs at the indicated passages.
In particular the smoothed bilinear term is nonpositive by opposite monotonicity, the Lipschitz radius retains kernel mass $1-O(\sqrt\epsilon)$, and the resulting bound controls the uncentered $L^1$ norm required in C147 v198.
I checked the ordered coefficient and lattice arguments there through the exclusion of infinite support, using the recorded ordered Littlewood and integer Fourier–Stieltjes statements.
This review uses cancellation alone and leaves the separate uniform exponent count for finite products and other applications of those earlier claims outside its scope.
I made no assessment of whether shrinking strict records exist or admit a competing upper bound on this rank.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v8 origin](../../claims/Yin_C_G1006_v8.md#origin) | I treated the opening as provenance for the synthesis. |
| [Finding](#finding) | [C1006 v8 statement](../../claims/Yin_C_G1006_v8.md#statement) | I checked the quantifiers, normalization, rank, widths and error bound. |
| [Finding](#finding) | [C1006 v8 poles](../../claims/Yin_C_G1006_v8.md#poles) | I checked the choice of exponents, the pole decomposition and the integral prefix. |
| [Finding](#finding) | [C1006 v8 circles](../../claims/Yin_C_G1006_v8.md#circles) | I checked both uniform bounds for the same sum and the size of the exceptional set. |
| [Finding](#finding) | [C1006 v8 arithmetic](../../claims/Yin_C_G1006_v8.md#arithmetic) | I checked the full congruence range and the passage from integral weights to proportional agreement. |
| [Finding](#finding) | [C1006 v8 exclusion](../../claims/Yin_C_G1006_v8.md#exclusion) | I checked the signed degree, cancellation, padding and integer minor argument. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease, unbounded degree, irreducibility, unit ends and reciprocity. |
| [Finding](#finding) | [C1006 v3 primes](../../claims/Yin_C_G1006_v3.md#primes) | I checked the signed logarithmic derivative and the new divisors of a prime multiple. |
| [Finding](#finding) | [C1006 v4 statement](../../claims/Yin_C_G1006_v4.md#statement) | I checked (1) through (5), the conditional gain and the separate full rank estimate. |
| [Finding](#finding) | [C1006 v4 powers](../../claims/Yin_C_G1006_v4.md#powers) | I checked the shifted squares, the leading multiplier and integral continuation. |
| [Finding](#finding) | [C1006 v4 radical](../../claims/Yin_C_G1006_v4.md#radical) | I checked the squarefree discriminant and Poisson bounds. |
| [Finding](#finding) | [C1006 v4 blocks](../../claims/Yin_C_G1006_v4.md#blocks) | I checked prime divisibility of minors and the overlapping intervals. |
| [Finding](#finding) | [C1006 v4 prefix](../../claims/Yin_C_G1006_v4.md#prefix) | I checked truncation, minimality and the finite discrepancy. |
| [Finding](#finding) | [C1006 v4 comparison](../../claims/Yin_C_G1006_v4.md#comparison) | I checked all stride indices and the propagated prime powers in (12). |
| [Finding](#finding) | [C1006 v4 circle](../../claims/Yin_C_G1006_v4.md#circle) | I checked the half moment, Jensen inequality and normalized Green estimate. |
| [Finding](#finding) | [C1006 v4 length](../../claims/Yin_C_G1006_v4.md#length) | I checked the absorption yielding the initial agreement and discrepancy bounds. |
| [Finding](#finding) | [C1006 v4 cartier](../../claims/Yin_C_G1006_v4.md#cartier) | I checked iteration, coefficient costs and lifting through colliding reductions. |
| [Finding](#finding) | [C1006 v4 stride](../../claims/Yin_C_G1006_v4.md#stride) | I checked division by the first index and the bound of two omissions. |
| [Finding](#finding) | [C1006 v4 approximation](../../claims/Yin_C_G1006_v4.md#approximation) | I checked the expansion for arbitrary complex exponential models. |
| [Finding](#finding) | [C1006 v5 statement](../../claims/Yin_C_G1006_v5.md#statement) | I verified the hypotheses of the dichotomy on the subsequence with a nontorsion pole. |
| [Finding](#finding) | [C1006 v5 scale](../../claims/Yin_C_G1006_v5.md#scale) | I checked strict minimality, radial mass and exponent margins. |
| [Finding](#finding) | [C1006 v5 energy](../../claims/Yin_C_G1006_v5.md#energy) | I checked the reflected energy and total separation loss. |
| [Finding](#finding) | [C1006 v5 poisson](../../claims/Yin_C_G1006_v5.md#poisson) | I checked the boundary logarithm and the estimate on the smaller disk. |
| [Finding](#finding) | [C1006 v5 disks](../../claims/Yin_C_G1006_v5.md#disks) | I checked discarded depth and simultaneous contour separation. |
| [Finding](#finding) | [C1006 v5 green](../../claims/Yin_C_G1006_v5.md#green) | I checked summation over near and far centers in each layer. |
| [Finding](#finding) | [C1006 v5 counts](../../claims/Yin_C_G1006_v5.md#counts) | I checked the residue sign and the surviving depth with counts zero or one. |
| [Finding](#finding) | [C1006 v5 resultant](../../claims/Yin_C_G1006_v5.md#resultant) | I checked the integer product and the alternative selected by coprimality. |
| [Finding](#finding) | [C1006 v6 statement](../../claims/Yin_C_G1006_v6.md#statement) | I matched all arithmetic, analytic and prefix hypotheses to the same remainder. |
| [Finding](#finding) | [C1006 v6 orders](../../claims/Yin_C_G1006_v6.md#orders) | I checked the order sum and conjugacy of primitive roots. |
| [Finding](#finding) | [C1006 v6 poisson](../../claims/Yin_C_G1006_v6.md#poisson) | I checked exterior regularity, inversion and extraction of a weight. |
| [Finding](#finding) | [C1006 v6 spacing](../../claims/Yin_C_G1006_v6.md#spacing) | I checked the two arc counts and the initial exponent. |
| [Finding](#finding) | [C1006 v6 projection](../../claims/Yin_C_G1006_v6.md#projection) | I checked the merged orders, the denominator and prime divisibility. |
| [Finding](#finding) | [C1006 v6 index](../../claims/Yin_C_G1006_v6.md#index) | I checked character selection, divisibility in the enlarged field and both index bounds. |
| [Finding](#finding) | [C1006 v6 cosets](../../claims/Yin_C_G1006_v6.md#cosets) | I checked the conjugate average, additive orbits and the interval estimate. |
| [Finding](#finding) | [C1006 v6 sieve](../../claims/Yin_C_G1006_v6.md#sieve) | I checked the truncated counts and the contradiction for a proper subgroup. |
| [Finding](#finding) | [C1006 v6 average](../../claims/Yin_C_G1006_v6.md#average) | I checked both primitive averages and the exceptional cost in (17). |
| [Finding](#finding) | [C1006 v6 descent](../../claims/Yin_C_G1006_v6.md#descent) | I checked the fixed decrement and preservation of the arithmetic input. |
| [Finding](#finding) | [C1006 v6 integrality](../../claims/Yin_C_G1006_v6.md#integrality) | I checked finite inversion and the length needed for integer exponents. |
| [Finding](#finding) | [C1006 v7 statement](../../claims/Yin_C_G1006_v7.md#statement) | I checked the presentation, absolute degree conclusion and exclusion. |
| [Finding](#finding) | [C1006 v7 factors](../../claims/Yin_C_G1006_v7.md#factors) | I checked the primitive factors and their normalization at zero. |
| [Finding](#finding) | [C1006 v7 moments](../../claims/Yin_C_G1006_v7.md#moments) | I checked the squarefree moment estimate for the low frequencies. |
| [Finding](#finding) | [C1006 v7 green](../../claims/Yin_C_G1006_v7.md#green) | I checked the derivative and Green bounds for the presentation in v8. |
| [Finding](#finding) | [C1006 v7 separation](../../claims/Yin_C_G1006_v7.md#separation) | I checked the count of nonzero grid differences for every order. |
| [Finding](#finding) | [C1006 v7 arcs](../../claims/Yin_C_G1006_v7.md#arcs) | I checked loss of arcs, central mass and the uniform tail estimate. |
| [Finding](#finding) | [C1006 v7 fourier](../../claims/Yin_C_G1006_v7.md#fourier) | I checked the effect of interior poles on positive frequencies. |
| [Finding](#finding) | [C1006 v7 divisors](../../claims/Yin_C_G1006_v7.md#divisors) | I checked the two cutoffs, large multiples and absorption. |
| [Finding](#finding) | [C1006 v7 comparison](../../claims/Yin_C_G1006_v7.md#comparison) | I checked both cleared products and the fixed fraction of their maximum degree. |
| [Finding](#finding) | [C1006 v2 minors](../../claims/Yin_C_G1006_v2.md#minors) | I checked proportional columns in the determinant expansion. |
| [Finding](#finding) | [C1006 v3 shift](../../claims/Yin_C_G1006_v3.md#shift) | I checked the companion matrix orientation and powering. |
| [Finding](#finding) | [C1006 v3 sublist](../../claims/Yin_C_G1006_v3.md#sublist) | I checked Poisson averaging of each linear factor. |
| [Finding](#finding) | [C1004 v2 shift](../../claims/Yin_C_G1004_v2.md#shift) | I checked primitivity of the powered polynomial in every characteristic. |
| [Finding](#finding) | [C1004 v2 classes](../../claims/Yin_C_G1004_v2.md#classes) | I checked the Euler identity with the sign used here. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I used only the polynomial hypotheses for (5). |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected distance and squarefree layer estimate. |
| [Finding](#finding) | [C1004 v10 height](../../claims/Yin_C_G1004_v10.md#height) | I checked (5) by factors at the interior radii needed here. |
| [Finding](#finding) | [C904 v334 smoothing](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected Fourier formula at circle zeros. |
| [Finding](#finding) | [C904 v337 derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment for scaled polynomials. |
| [Finding](#finding) | [C1007 v1 derivative](../../claims/Yin_C_G1007_v1.md#derivative) | I checked the weak estimate at the degree of the record. |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | I checked (2) for approximants both equal to one. |
| [Finding](#finding) | [C345 v961 integer](../../claims/Yin_C_G0345_v961.md#integer) | I checked removal of a common divisor and the small measure threshold. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the sign and passage to the common boundary energy. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the Lipschitz majorant and its first moment. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the mass retained at the variable radius. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | I checked propagation on the compact disk for the normalized Poisson integral. |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the order of the two small parameter choices. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I checked the normalization with both Fourier signs. |
| [Finding](#finding) | [C917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked the crossing estimate and (11) at unit weights. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | I checked the covering estimate for a positive measure. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | I checked the integrated Green cost and the one-sided estimate. |
| [Finding](#finding) | [C345 v956 scale](../../claims/Yin_C_G0345_v956.md#scale) | I checked the real kernel bound on the test segment. |
| [Finding](#finding) | [C345 v956 propagation](../../claims/Yin_C_G0345_v956.md#propagation) | I checked compact bounds for the holomorphic kernel. |
| [Finding](#finding) | [C147 v198 gap](../../claims/Yin_C_G0147_v198.md#gap) | I checked the cancellation conclusion at bounded uncentered logarithmic norm. |
| [Finding](#finding) | [C147 v198 pair](../../claims/Yin_C_G0147_v198.md#pair) | I checked passage to bounded densities and removal of finite denominators. |
| [Finding](#finding) | [C147 v198 block](../../claims/Yin_C_G0147_v198.md#block) | I checked the fixed prefix and scale in the ordered coefficient estimate. |
| [Finding](#finding) | [C147 v198 damping](../../claims/Yin_C_G0147_v198.md#damping) | I checked local finiteness, damping and recovery of the symmetric divisor array. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflected factors and the logarithmic germ identity. |
| [Finding](#finding) | [C147 v197 limit](../../claims/Yin_C_G0147_v197.md#limit) | I checked stabilization of relations and passage to Haar measure. |
| [Finding](#finding) | [C147 v197 lattice](../../claims/Yin_C_G0147_v197.md#lattice) | I checked the translation test for finite generation. |
| [Finding](#finding) | [C147 v197 slices](../../claims/Yin_C_G0147_v197.md#slices) | I checked periodic atomic parts and the disjoint mass requirements. |
| [Finding](#finding) | [C147 v197 hankel](../../claims/Yin_C_G0147_v197.md#hankel) | I checked the integral Laurent determinants and finiteness of the support. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm including leading coefficient and multiplicities. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked primitive factorization, integrality, irreducibility and conjugacy. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the retained source inspection. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked reciprocity below the strict multiplicative threshold. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content rule over the integers. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the zero measure criterion with nonzero constant term. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the individual nontorsion degrees. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula including integrable boundary zeros. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 at modulus one for fixed ratio intervals. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the absolute resultant and coefficient conventions. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked the ordered inequality for arbitrary coefficients on integer frequencies. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | I checked Corollary 12.4 on the discrete lattice and cyclic rows. |
| [Finding](#finding) | [Can63](../literature/Can63/Yin_U001.md#cantor-rationality) | I checked the methodological attribution for the parameterized determinant argument. |
| [Finding](#finding) | [R2999](Yin_R_G2999_v1.md#finding) | I compared the digest for the mathematical text of v4. |
| [Finding](#finding) | [R3000](Yin_R_G3000_v1.md#finding) | I compared the digest for the mathematical text of v5. |
| [Finding](#finding) | [R3003](Yin_R_G3003_v1.md#finding) | I compared the digest for the mathematical text of v6. |
| [Finding](#finding) | [R3004](Yin_R_G3004_v1.md#finding) | I compared the digest for v7 and checked the Euler identity qualification. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I checked the input revision qualifications for the energy and radius estimates. |
