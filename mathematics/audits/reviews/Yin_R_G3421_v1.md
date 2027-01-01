---
author: Yin
---

# Independent review of integral ends and simultaneous monomial estimates in C1038 v3

## Finding

I found no mathematical gap in the full [statement and proof of C1038 v3](../../claims/Yin_C_G1038_v3.md#statement), including the uniform estimates in (2) and (3).
For each fixed $0<\mu<1/10$, prime $p$ and $0<\xi<1/4$, the threshold for even $d$ works for every allowed modulus and reduction.
The integers in the two reciprocal blocks depend on the choices.
The primitive integer measure is $d^9\log p+\sigma$, so this finding concerns the intermediate rational construction and gives no Task verdict.

I completed the mathematical review at `2027-01-01T19:18` UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1038_v3.md` with SHA-256 `CF389A0D36CD46D038A911E3B17505272C77931FDAD13FF74816A6D4EEC1CFD8`.
I first formed findings from the candidate and the relevant mathematical arguments of its fixed inputs with assessment histories and prior findings withheld.
I then checked the applicable input decisions, review evidence and local source inspections.
I received no proof-development discussion or author defense.

### Reductions and prescribed moments

The contribution of $X^b(X+X^{-1})^{b-i}$ starts at $X^{d-i}$ with coefficient one.
Successive subtraction recovers the trace coefficients over any residue ring, including at the middle coefficient, and preserves every prefix.
For $m_0=1$ the initial prescription is empty.
The binomial lower bound for $\vartheta(8x)$ and dyadic upper bound $4x\log 2$ for $\vartheta(x)$ give $\gg x/\log x$ primes in $(x,8x]$.
With $x=\log^2 d$ this exceeds the $O_p(\log d)$ exclusions by more than four.
The product of the four chosen primes is $O(\log^8 d)$, giving $m_1\le d^{\xi/16}$.

For degree $k\ge2$ the union of the fixed sets of the first $k-1$ Frobenius powers has size at most $\sum_{i=1}^{k-1}q^i<q^k$ in $\mathbb F_{q^k}$.
An orbit of length $k$ supplies the irreducible factor and avoids both branch traces.
The short factors can be chosen distinctly since $q\ge7$ and the long degrees grow.
The third reduction leaves odd lengths $b-2$ or $1,b-3$ beside the quadratic.
At the fourth prime the split and nonsplit trace counts away from $\pm2$ are $(q-3)/2$ and $(q-1)/2$ by inversion on $\mathbb F_q^\times$.
The remaining degree $h$ is $b-1$ for even $b$ and $b-2$ for odd $b$.
For $x$ of this odd degree the extension over its trace has degree dividing $h$ and at most two, hence degree one.
This gives a degree $h$ trace orbit with both lifts in $\mathbb F_{q^h}$.

The product of summation indices $u$ in (4) has weight $u^{-1}\sum_{l\mid u}\mu_{\rm M}(l)$ in the recovered linear mean, leaving exactly $T_k$.
The negative logarithmic derivative in (5) gives the coefficient $-i$ of $A_i$.
The prescribed progression therefore allows rounding within $im_1/2$ regardless of the previous coefficients.
Changing the frequencies $kj\le K$ costs at most $km_1/2$ each in that mean.
With $\epsilon=\xi/200$ the prime product bound gives $\tau(k)\ll_\epsilon k^\epsilon$ and $\varphi(k)\ge k/\tau(k)$.
Consequently $T_k\ll L R^{2\epsilon}$ on its support.
The two exponents in the bound for $C_d$ before the logarithmic loss are at most $-1/2-7\xi/8+\epsilon$ and $-1/2-15\xi/16$.
Both give (6), including $R C_d=o(1)$.

### The two frequency ranges

The fixed instructions of v1 are feasible after shrinking $\eta$ so that $8/\eta>2Q^2 BQ^\eta$.
This leaves positive mass at each index after at most two occurrences per reduced pair.
The diagonal rule sums over $i=kj$ and the mixed rule over $t=\gcd(r,s)j$.
The tails are bounded by $A+B$ before division by $M^{3/4}$, leaving finitely many convergent sums to meet the tolerance $\delta/8$.
The prime supply at $P_0=d^{2/3}$ dominates any fixed multiple of $H_0\sim P_0/\log^2 d$.

Each pair contributes zero to $\sum u_q/q$ and $2\lambda/H_0$ to $d\sum u_q^2/q$.
Its amplitudes are $O(\sqrt{P_0/(dH_0)})=O(d^{-1/2}\log d)$.
The squared sign multipliers sum to $O(d^{-1/3})$, so the twenty-fourth moment is $O(d^{-4})$ by pairing equal signs in the expansion.
The threshold $d^{-1/24}$ on $d^2$ points costs $O(d^{-1})$ in probability.
The high frequency derivative is $O(d^{5/6}/\log d)$, and (6) bounds the low part directly.
This gives an even density uniformly tending to one.

For $M<P_0$ an unmatched large prime survives reduction of the ratio, since the low block and all instruction indices are smaller than that prime.
A common prime gives $k\lambda/i$ on the diagonal and $-\lambda/j$ for a pair of instruction indices $rj,sj$ off the diagonal.
The low block costs $O(d C_d^2\log(2R))=o(1)$ in the scaled quadratic sum.
For $M\ge P_0$, divisibility $M\mid qi$ forces the unique large prime $q$ into $M$, leaving at most two terms.
Thus $d|T_{rs}|\ll\log^2 d=o(M^{3/4})$.

For $k<P_0$ the linear contribution at index $i$ requires $k\mid i$ and cancels by the first identity in (7).
For $k\ge P_0$ the scaled bound $O(\sqrt d\log d)$ is $o(k^{17/20})$ since $17/30>1/2$.
In the absolute sum of (8) the high indices for $s<P_0$ have denominator at least $q$, giving $O(H_0d^{-1/2}\log d/P_0)=O(d^{-1/2}/\log d)$.
Adding $C_d\log(2R)$ still gives $o(d^{-1/2})$.
At $s\ge P_0$ at most two terms remain, giving $O(d^{-1/2}\log d)$.

### Simultaneous sampling

The average stratum law has density $2w$ on the half circle, and its symmetrization has density $w$.
The individual densities are bounded by $3n$ on intervals of length $(1+o(1))/(2n)$.
The squared chord identity $|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2$ supplies an integrable fourth power bound for the logarithms and permits the radial limit.
It gives the linear mean with multiplier $-(d-2)$ and the paired projection $J_{rs}$ in the candidate.

The four signs for distinct samples contribute twice the paired kernel, giving $-4n^2T_{rs}/d$ before subtracting independent copies on each common stratum.
The real leading terms give $(2n(r+s)+2M)\mu/d=g_d(r,s)\mu$.
The remaining terms between real roots cost $O_\mu(1/d)$, and the radial remainders against circle roots and actual same-index terms have vanishing normalized means by uniform convergence of $w$ and the zero circle means.
For the copies at $r\pm s\ne0$, the small-distance probability averaged over strata is $O(u)$ by bounded density for $M\ge n$ and by $O((u+M/n)\min(1,un/M))$ otherwise.
This permits truncation and coalescence at fixed powers.
For the equal-power difference the mean is $-\log^+(n/k)+O(1)$ by the density bound at scale $k/n$ for $k<n$ and bounded density for $k\ge n$.
At fixed $k$ the rescaled chord is asymptotic to $(\pi k/n)|v-v'|$, with rescaled densities tending uniformly to one.
The double integral of $\log|v-v'|$ on the unit square is $-3/2$, giving the correction $\log n-\log k+3/2-\log\pi$ after subtraction.
The factor $2n/d$ costs $O(\log(2n)/d)$ here.
The remaining $O_\mu(1+\log M)$ errors vanish at fixed powers, hence uniformly after weighting by $M^{-3/4}$.

For the doubly centered kernel the sum of individual fourth moments is $O(n^2)$ by the bounded average product density.
Singleton indices vanish, leaving at most four indices and $O(n^2)$ completions of a fixed factor, hence fourth moment $O(n^4)$ before division.
Continuous truncation in $L^2$ gives vanishing average second moment at fixed powers, and only identical or reversed pairs contribute to the variance.
The omitted projections cost $O(\log(2n))$ each by the exponential logarithmic tail.
For the independent projections (8) gives vanishing divided variance at fixed powers and divided fourth moments $O(1)$ below $P_0$ and $O(\log^4 d)$ above it, including equality in the latter range.
The one-sample terms have summed fourth moments $O_\mu(n)$ before centering.
With $2M-1$ pairs per level the fourth moment bounds give a summable $O_\delta(M^{-2})$ below $P_0$ and total $O_\delta(\log^4 d/P_0)$ above.
Since $4n^2/d^2\to1$, the instruction error and deviation each cost at most $\delta/8$ in the weighted norm and the vanishing errors fit inside the remaining $\delta/4$.

For the single sum, at $k<n$ there are $O(k)$ near intervals with bounded centered moments after shifting by $\log(k/n)$, and $O(k)$ intervals per distance band with oscillation $O(1/l)$ in band $l\ge2$.
At $k\ge n$ the average law bounds the summed moments by $O(n)$.
Independence gives fourth moment $O(k^2)$ and the threshold proportional to $k^{4/5}$ costs a summable multiple of $k^{-6/5}$.
This gives probability at least $3/4$ for (9) with the rounding error and bounded real correction included.
For (10) the mean is $nc_k$ and the exponential moment bound gives two-sided failure at most $2\exp(-d\log^2 d/(8n))$ per frequency at deviation $\sqrt d\log d$.
This survives the union through $d^{1000}$.

### Exact correction and conditional slices

Each component of $f$ has derivative bounded by $4\pi$.
Independence gives $\mathbb E\|E\|^2=O(K/d)$, so a fixed large constant gives $\Pr(\mathcal E)\ge7/8$.
Multiplication by the component index and addition of the real pair recover $s_m$ in expectation.
The reserved strata are separated by order $d/K$ intervals.
Sine orthogonality gives singular values $4\pi\sqrt{(K+1)/2}$ at $y$, and $\sup\|f''\|=O(K^{3/2})$ gives (12) by the sum of squared column norms.
Moving the initial reserved vector by $O(\sqrt K/d)$ to $y$ costs $O(K/d)$ in its image.
Varying two free samples over their whole strata costs $O(\sqrt K/d)$.
Thus if $\mathcal E$ occurs anywhere in that rectangle the residual at $y$ is uniformly $O(\sqrt{K/d})$ there.

The inverse derivative at $y$ reduces this to $O(d^{-1/2})$.
On a ball of a sufficiently large fixed multiple of this radius the iteration has derivative $O(K/\sqrt d)=o(1)$ and maps the ball into itself.
The center displacement is at most half the radius and the solution lies in the interior for large $d$.
The same small perturbation gives inverse norm $O(K^{-1/2})$ throughout, so the fixed solution varies smoothly across the rectangle.
The ball preserves distinct interior reserved coordinates because $K/\sqrt d\to0$.
Equation (11) imposes all the desired traces and (5) then forces the prescribed coefficients.

For $v_I=0$ the linear preimage on the full circle has length $2\lambda$ and the remaining density costs $O(d)$.
This also covers every vector before correction.
For $v_I\ne0$, orthogonality in $G'$ gives $B_*\gg\|w_*\|\gg K^{-1/2}$ by the derivative norm and integrality of $v_I$.
Cauchy–Schwarz on the differentiated cosine coefficients gives $\|G''\|_\infty\ll K^{3/2}B_*$.
Evenness and the spacing of the reserved strata give two adjacent free intervals within $O(1/d)$ of a maximum, including at a boundary.
Since $K^{3/2}/d=o(1)$, the signed lower bound $3B_*/4$ holds on both.

Fix a pair and condition only on the other original samples.
On any segment $u+v'=\text{constant}$ meeting the choice event, (11) holds smoothly throughout.
Differentiation in $u$ gives $\|\dot z\|\ll K^{-1/2}K^{3/2}|u-v'|\ll K/d$.
The total change of $z$ is $O(K/d^2)$, so the transpose equation and (12) bound the change of $w_*$ by $O(K^2/d^2)\|w_{*,0}\|$.
The resulting change of $G'$ is $O(K^{7/2}/d^2)B_{*,0}=o(B_{*,0})$.
Multiplying the twice differentiated constraint by the current $w_*^{\mathsf T}$ gives $\ddot V=-G'(u)-G'(v')-\sum_jG'(z_j)\dot z_j^2$ as in (16).
The first two terms have the same sign and the last sum has modulus $O(B_{*,0}K^2/d^2)$.
Thus $\ddot V$ has constant sign and modulus at least $cK^{-1/2}$ over the whole segment.

For $|\ddot V|\ge\beta$ with fixed sign, monotonicity of $\dot V$ bounds the length where $|\dot V|\le\sqrt{\beta\lambda}$ by $2\sqrt{\lambda/\beta}$.
Each of the two remaining monotone pieces costs at most this much for an interval of length $2\lambda$.
There are $O(dA)$ integers, giving total length $O(dA K^{1/4}\sqrt\lambda)$ in $u$.
The Jacobian is one, the sum coordinate has width $O(1/d)$, the original joint density is $O(d^2)$ and there are at most $n$ choices of pair.
Thus $\Pr(\mathcal E,\operatorname{dist}(V,\mathbb Z)<\lambda)\ll d^3 A K^{1/4}\sqrt\lambda$.
Using the original product density here avoids any assumption on a density conditioned on success or on a selected pair.
The vector count $(2dA)^r$ and $\lambda=(dA)^{-10r}$ leave $O(d^{-1}K^{1/4}\sum_{A\ge1}A^{-3})=o(1)$ after geometric summation.
The chord inequality gives (13) for both lists, so the intersection with (9), (10) and the paired estimates has probability at least $5/8-o(1)$.

### Stability and primitive products

The support one and two cases of (13) give logarithmic costs $O(\log(2dk))$ and $O(\log(2dM))$, including the combined multipliers up to $2M$ when nonzero.
Inverting the corrected single sums gives $Lj^\epsilon$ through $R$ and a possible loss $O(Lj^{3\epsilon})$ above $R$.
The ratio of $\tau(j)j^{17/20}$ to $\varphi(j)$ is $O(j^{-3/20+2\epsilon})$.
Through $R$ the rounding and replacement errors relative to $Lj^\epsilon$ are $O(d^{-\xi/16}+d^{-\xi/8}\log d)$, and $L$ absorbs the finitely many small orders.
Above $R$ even $Lj^{-1+4\epsilon}$ is $O(d^{-3\xi/8+4\epsilon(a+\xi/2)})=o(1)$ and $\log d\ll_\xi\log(2j)$.
These estimates give (17) with room for $\mu\varphi(j)/2$.
The simple preimages of primitive roots have orders $l$ with $l/\gcd(l,r)=j$ and total degree $r\varphi(j)$, proving (18).

Terms among reserved labels cost $O(K^2\log(2dM)/d)$, including same-label terms, and the real interactions have unchanged leading moduli and bounded remainders.
For each fixed reserved angle the integral in the stability estimate is that of the paired sum $U(rt-su)+U(rt+su)$.
Reflection is essential for (8) to bound this integral on the half circle.
The cutoff at $-100\log(2dM)$ leaves the sampled values unchanged and costs $O((2dM)^{-90})$ in the bounded average law by the logarithmic tail.
The variation bound $O(s\log(2dM))$ controls the sum of oscillations on the strata for every fixed angle, even one chosen from the samples.
Omission of $K$ intervals adds $O(K\log(2dM)/d)$ to the average.
The supremum bound takes over above $M=d$.
After weighting and summing, $K d^{-1/2}\log d$, $K^2d^{-1}\log d$ and $K d^{-3/4}\log d$ all vanish.
This gives the remaining $\delta/2$ of the paired tolerance.
Changing $K$ terms preserves (10), and the same exponential estimate for imaginary parts gives a single choice of signs in (20) preserving (13).

Under common scaling the leading term inverts to $g_d(r,s)\mu\varphi(j)$ with $g_d\ge15(r+s)/16$.
The error costs at most $\mu M\varphi(j)/16$ by v1 (4).
For $j>1$ one prime factor bounds the transformed mixed bonus in modulus by $B\eta\log j$, and two distinct factors bound the diagonal loss by $8\eta\log^2 j$.
At $j=q^t$ the diagonal correction combined with $-\log q$ is at least $-\log q$ and tends to $7\log q$ as $\eta$ decreases to zero.
Only finitely many $(k,j)$ violate $\log q\le\mu k\varphi(j)/2$.
At order one, $\log n$ absorbs $A$ and the bounded supremum of $\log k-\mu k/2$.
The mixed bonus is at least $B/2$ for $M\le Q$, while $\log M\le\mu M/2$ above $Q$.
This verifies the mixed margins $3\mu(r+s)\varphi(j)/4$ and $\log M+\mu M/4$ at their respective scopes and the diagonal bound $\mu k\varphi(j)$.

Removing inverse and identical indices costs the transforms of $W(l(r+s))$ and $W(l|r-s|)$ divided by $d$, with the second absent at equality.
The real main terms total $2M\mu\varphi(j)/d$.
The remaining cost is $O((1+L)\tau(j)(2Mj)^{17/20}/d)=o(M\varphi(j))$ since $K(m_1+\log d)=O(L)$.
This proves both margins in (19).
Adding the corresponding positive primitive single sums back to $dB_j$ recovers the complete increments, with no identical index in a discriminant.
Summing increments over divisors gives strict growth under a further nontrivial common power.
For prime powers $q^i,q^l$ with $i<l$ the mixed logarithm is at least $dl\log q\ge d(i+1)\log q$.

### Rational approximation and signed action

The product and quotient gaps from (13) give trace separation at least $d^{-40}$ for two distinct circle labels.
The square gap gives distance at least $(2d)^{-10}/2$ to each of $\pm1$ before squaring for the branch traces.
Together with $2\cosh\mu>2$ this suffices for $d^{-60}$ throughout.
The first $K<b$ trace coefficients already have the required integral values and residues.
For every remaining coefficient the numerator is prescribed modulo $m_1$ after multiplication by the unit $p^J$, and independently modulo $p$.
The mesh is $pm_1p^{-J}$.
The fixed coefficients clear to multiples of $p$ and only the constant trace numerator survives, with residue one.
This gives exactly $p^J P\equiv X^b\bmod p$.
The central coefficient forces denominator $p^J$, and the cleared leading coefficient excludes every other common prime divisor.

On the endpoints of radius $e^{-d^7}$ the other $b-1$ factors each have modulus at least $d^{-61}$.
The error $O_p(bm_1 5^b p^{-d^9})$ is smaller than $e^{-d^7}d^{-61(b-1)}$.
Opposite signs give all $b$ roots in disjoint intervals with the same positions relative to $\pm2$.
The inverse trace derivatives are $O(d^{30})$ on the circle intervals and $O_\mu(1)$ at the exterior trace.
Thus the angle and logarithm changes are at most $e^{-d^6}$, in particular $|\sigma-\mu|<1/d$.

At each auxiliary prime the splitting field is finite Galois over $\mathbb Q$ and the base ring $\mathbb Z_{(q)}$ is a discrete valuation ring.
Monicity and $q\ne p$ give integral roots there, and squarefreeness away from the branch traces separates their reductions.
The finite residue extension is separable, so the decomposition group surjects onto its Galois group and a lift acts on the roots as residue Frobenius.
The $b$-cycle and the $(b-1)$-cycle give double transitivity on pairs.
An odd common multiple of the other cycle lengths at the third prime leaves a transposition on pairs.
Conjugation supplies all transpositions in the projection.
At the fourth prime the odd power $h$ fixes both lifts throughout the long orbit and any extra split pair, and reverses just the nonsplit linear pair.
Its conjugates generate the entire inversion kernel.
The group preserves inversion, so this kernel and the full projection give all signed permutations and transitivity on roots.

Irreducibility follows, and a torsion monomial divided by its image under one inversion would make $x_i^{2v_i}$ torsion at a nonzero entry.
Transitivity and the exterior root preclude this.
Distinct roots therefore remain distinct at every common positive power, giving degree $d$ for each such power.

### Uniform monomial theorem and the final bounds

The signed representatives satisfy C984 v4 (1) with a fixed constant since the error through $d^{1000}$ is $O(d^{1001}e^{-d^6})$ and (20) already saves one logarithm.
For $A\le e^{d^4}$ the logarithm of $2\pi r A e^{-d^6}(dA)^{10r}$ is at most $-d^6+O(d^5)$ uniformly for $r\le d$.
This leaves the margin to $12r\log(dA)$.
For larger $A$ the principal logarithms corrected by $-2k\log(-1)$ give a nonzero purely imaginary form $\Lambda$ of modulus at most $\pi$ with coefficients $O(dA)$.
There are at most $b$ algebraic arguments different from zero and one, including the allowed argument $-1$.
Their field has degree $D\le d!$.
The absolute height $(d^9\log p+\sigma)/d$ gives modified heights $O_p(d^8)$ and the primitive coefficient height gives $h'(L)=O(\log(dA))$.
For $t\le b$ arguments, the factor $18(t+1)!t^{t+1}(32D)^{t+2}\log(2tD)$ has logarithm $O(d^2\log d)$ since $\log D=O(d\log d)$.
The product of the modified argument heights adds at most $O_p(d\log d)$ to that logarithm.
The chord lower bound $2|\Lambda|/\pi$ therefore gives the second branch $e^{d^3}\log(dA)$ of C984 v4 (2).

I checked the monomial estimate with its parameter $s=\mu$, so $s/2\le\sigma\le2s$ eventually.
Restriction from the splitting field gives each embedding of $\mathbb Q(Y)$ the same number of extensions, even for repeated exponents.
Uniform signed permutations thus give exactly the required mean, and the real position and sign yield $\mathbb E\log^+|Y|=\sigma\sum_i|v_i|/d$.
Changing any initial representative only changes an exponent sign.

Write $Q'=j\|v\|_\infty$ and let $R'$ count occupied positions.
For $Q'>d^{40}$ one has $H/\tau(j)\gg_\mu (Q')^{9/10}/d$ using the divisor estimate with exponent $1/20$.
This dominates $O(R'\log(dQ'))$ through $e^{d^4}$ and $O(e^{d^3}\log(dQ'))$ beyond it, uniformly in the divisor and support.
A nonzero real exponent leaves normalized radius at most $e^{-\mu/2}$.
For $Q'\le d^{40}$ and $R'\ge3$, the doubled frequencies in the conditional cosine moments are at most $2d^{140}$.
Through $200\log d$ occupied positions the three free labels give $O(d^{-3/2}\log^6 d)$ after subtraction of coincidences.
The two-label bound $O(d^{-1}\log^4 d)$ when the real position is occupied has weight $R'/b$.
For longer vectors the conditional squared cosine averages are $1/2+o(1)$ after exposing up to $\lfloor100\log d\rfloor$ labels, giving $O(d^{-20})$ from the factor $4/5$ per draw.
The radial cutoff $d^{-12}$ leaves a negligible tail past $d^{100}$ and costs $O_\mu(d^{-6})$ away from the small arc.
On the arc of chord radius $d^{-6}$ the normalized geometric sum of length $\lfloor d^6/4\rfloor$ has modulus at least $3/4$.
Its second moment bounds the probability by $O(d^{-3/2}\log^6 d)$.
Using the first separation bound on that arc when the radius equals one gives total relative error $O_\mu(d^{-1/2}\log^7 d)$ since $\tau(j)/\varphi(j)$ is bounded.
This verifies the uniform asymptotic in precisely the stated ranges.

One occupied coordinate with exponent one gives $W_j(1)$ after multiplication by $d$.
Two coordinates give the ratio $x^r/y^s$ by sign symmetry, and the logarithm from $y^{s\varphi(j)}$ averages to zero.
There are $4b(b-1)$ ordered choices, so $B_j$ multiplies the mean by $4b(b-1)/d=d-2$.
This gives the factor $1-1/b$ in the large range.
For $j=1$ in this range, $M>d^{40}$ implies $\log M=o(M)$ uniformly.

At $j\le d^{40}$ for $W_j(1)$ and $Mj\le d^{40}$ for $B_j$, every circle divisor term has original distance at least $d^{-820}$ and change $O(d^{40}e^{-d^6})$.
Real terms after extracting the larger modulus have distance at least $1-e^{-\mu/2}$, with both logarithmic changes $O_\mu(d^{40}e^{-d^6})$.
Even $d^2j$ terms give $o(1)$, leaving the coefficients $\mu/4$ and $\mu/16$ in (2) from (18) and (19).
The same order factorization gives every $W_j(r)$.
At support one the mean is at least $\mu r\varphi(j)/(4d)$.
At support two it is at least $\mu M\varphi(j)/(4(d-2))$.
Since $\sigma<2\mu$ and $2M\ge r+s$, both imply $H/16$.

### Source scope and arithmetic limitation

I checked the cited decisions and the relevant scopes of [R3418](Yin_R_G3418_v1.md#finding), [R3419](Yin_R_G3419_v1.md#finding), [R2709](Yin_R_G2709_v1.md#finding) and [R2710](Yin_R_G2710_v1.md#finding) after my initial findings.
The clustered example in C984 v4 and the special degrees in v5 supply no hypothesis here.
The present construction establishes the two fixed-list hypotheses directly for every sufficiently large even degree.
C910 v15 supplies a comparison with fixed initial data, and no protected root-of-unity values are assumed here.

I found the recorded source evidence sufficient for the uses below.
I accepted the residue surjectivity of The26b, Tags 09EC and 09ED, the height normalization of Smy08, arXiv v2, (3)–(5), and the logarithmic form bound of Wus02, §5, pp. 5–6, at their inspected statement scopes.
I checked the product conventions and the deduction of the root formula from the centered Jensen formula including circle zeros.
I used the local source inspections without rereading the originals or auditing the 1993 Baker–Wüstholz proof.

Every root of unity is a unit at every place over $p$, so (1) gives $v_p(P(\zeta))=-J$ when $v_p(p)=1$, including at one.
Only the monic measure $\sigma$ tends to zero when $\mu$ decreases and the degrees are chosen successively large.
The leading coefficient of the primitive integer polynomial contributes $J\log p$ in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1038 v3](../../claims/Yin_C_G1038_v3.md#statement) | I checked all parameters, simultaneous conclusions, reductions and normalizations in (1) through (3). |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1038_v3.md#origin) | I distinguished the two comparisons from the estimates used in the proof. |
| [Finding](#finding) | [Local conditions](../../claims/Yin_C_G1038_v3.md#local) | I checked triangularity, the prime supply, both parities and the four factor patterns. |
| [Finding](#finding) | [Frequency choices](../../claims/Yin_C_G1038_v3.md#density) | I checked (4) through (8), the rounding bound, the sign choice and both frequency ranges. |
| [Finding](#finding) | [Sample selection](../../claims/Yin_C_G1038_v3.md#sampling) | I checked the means, fluctuations, simultaneous tolerances and (9) and (10). |
| [Finding](#finding) | [Exact constraints](../../claims/Yin_C_G1038_v3.md#correction) | I checked the solution of (11), the bound (12) and smooth dependence on the two free variables. |
| [Finding](#finding) | [Constrained separation](../../claims/Yin_C_G1038_v3.md#separation) | I checked (13) through (16), including the full segments, curvature, densities and countable sum. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_G1038_v3.md#stability) | I checked (17) through (20), truncation, primitive margins and the fixed signs. |
| [Finding](#finding) | [Rounding and group](../../claims/Yin_C_G1038_v3.md#mesh) | I checked the preserved prefix, central residue, trace intervals, signed action and degrees. |
| [Finding](#finding) | [Monomial transfer](../../claims/Yin_C_G1038_v3.md#transfer) | I checked both separation ranges, all support sizes, divisor errors and embedding multiplicities. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G1038_v3.md#limits) | I checked the diagonal sequence, valuations and growing primitive measure. |
| [Finding](#finding) | [C1038 v1 products](../../claims/Yin_C_G1038_v1.md#statement) | I checked the definitions and the precise complete comparisons (1) through (3). |
| [Finding](#finding) | [Error scales](../../claims/Yin_C_G1038_v1.md#plan) | I checked the divisor bounds, ordered logarithms and the tolerances in (4) and (6). |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G1038_v1.md#inversion) | I checked the constants, prime power cases, order factorization and exclusions in (7) through (9). |
| [Finding](#finding) | [Quadratic instructions](../../claims/Yin_C_G1038_v1.md#profiles) | I checked both rules, positivity of the remaining masses and the smaller truncation error. |
| [Finding](#finding) | [Paired primes](../../claims/Yin_C_G1038_v1.md#density) | I checked the paired signs, cancellation and quadratic identity with the new number of primes. |
| [Finding](#finding) | [Stratum laws](../../claims/Yin_C_G1038_v1.md#sampling) | I checked the conditional densities, symmetrization and linear mean. |
| [Finding](#finding) | [Single sums](../../claims/Yin_C_G1038_v1.md#linear) | I checked the uniform fourth moment and simultaneous probability in (15) and (16). |
| [Finding](#finding) | [Paired means](../../claims/Yin_C_G1038_v1.md#means) | I checked the projection and the copy correction including the diagonal constant in (19) and (20). |
| [Finding](#finding) | [Centered sums](../../claims/Yin_C_G1038_v1.md#deviations) | I checked the residual and projection bounds in (21) and (22) with the new coefficients. |
| [Finding](#finding) | [Uniform choice](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the countable union and the weighted tolerance after adjusting the large range. |
| [Finding](#finding) | [C1036 v9 measure](../../claims/Yin_C_G1036_v9.md#statement) | I checked the natural logarithm, leading coefficient and multiplicities. |
| [Finding](#finding) | [Radial logarithms](../../claims/Yin_C_G1036_v9.md#average) | I checked the integrable majorant and uniform moment bound. |
| [Finding](#finding) | [C1036 v10 products](../../claims/Yin_C_G1036_v10.md#statement) | I checked the ordered distance conventions for monic lists. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the binomial and dyadic estimates at both scales used here. |
| [Finding](#finding) | [Copy probabilities](../../claims/Yin_C_G1036_v10.md#means) | I checked the nonzero multiplier estimate (12) on strata of scale $1/n$. |
| [Finding](#finding) | [Ordered centering](../../claims/Yin_C_G1036_v10.md#large) | I checked the two conditional projections and the fourth moment count. |
| [Finding](#finding) | [C1036 v3 binomial bounds](../../claims/Yin_C_G1036_v3.md#primes) | I checked the estimates on the prime weight used for the interval count. |
| [Finding](#finding) | [C984 v4 theorem](../../claims/Yin_C_G0984_v4.md#statement) | I checked (1) and (2) on the perturbed representatives and the full range and normalization of (3). |
| [Finding](#finding) | [Large parameters](../../claims/Yin_C_G0984_v4.md#large) | I checked the real position, divisor inversion and relative error in both regimes. |
| [Finding](#finding) | [Signed moments](../../claims/Yin_C_G0984_v4.md#moments) | I checked the short and long supports and the doubled frequencies in (5). |
| [Finding](#finding) | [Logarithmic limit](../../claims/Yin_C_G0984_v4.md#singularity) | I checked radial truncation, the exceptional arc and the summed relative error. |
| [Finding](#finding) | [C984 v5 comparison](../../claims/Yin_C_G0984_v5.md#statement) | I checked the earlier norm comparison and its restriction on degrees. |
| [Finding](#finding) | [Approximation estimates](../../claims/Yin_C_G0984_v5.md#approximation) | I checked the finite field construction and root bounds at the modified modulus. |
| [Finding](#finding) | [Signed action](../../claims/Yin_C_G0984_v5.md#group) | I checked the projection, kernel, torsion consequence and powers with the new reductions. |
| [Finding](#finding) | [Separation estimates](../../claims/Yin_C_G0984_v5.md#separation) | I checked both exponent regimes and the dependence on the number of logarithms. |
| [Finding](#finding) | [Embedding means](../../claims/Yin_C_G0984_v5.md#norms) | I checked the constant extension count and the ordered distinct-pair factor. |
| [Finding](#finding) | [Finite transfer](../../claims/Yin_C_G0984_v5.md#transfer) | I checked the divisor formula and the logarithmic perturbation at the cutoff. |
| [Finding](#finding) | [C910 v15 context](../../claims/Yin_C_G0910_v15.md#statement) | I checked the fixed trace and specialization lengths in the comparison only. |
| [Finding](#finding) | [Angle correction](../../claims/Yin_C_G0910_v15.md#large) | I checked the principal logarithm correction and chord conversion used in C984 v5. |
| [Finding](#finding) | [C910 v13 conventions](../../claims/Yin_C_G0910_v13.md#notation) | I checked the exact-order divisor formula away from zeros. |
| [Finding](#finding) | [Divisor bounds](../../claims/Yin_C_G0910_v13.md#identities) | I checked the interior series and the two elementary divisor estimates. |
| [Finding](#finding) | [C975 v2 convention](../../claims/Yin_C_G0975_v2.md#integer) | I checked the homogeneous definition specialized at second argument one. |
| [Finding](#finding) | [C147 v225 comparison](../../claims/Yin_C_G0147_v225.md#proof) | I compared the numerical resultant bound in (9) for powers of one prime. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the hypotheses for residue Frobenius lifts at the four auxiliary primes. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and the absolute height used in the logarithmic form. |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the admissible arguments, field, nonvanishing, two modified heights and dimension factor. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv v1, §1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the one-variable formula with boundary zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula in Part I, (1.2), pp. 3–4. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the ordinary cyclotomic factorization and degrees on pp. 3 and 6–7. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic discriminant convention in arXiv v2, §9. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant product and multiplicities in arXiv v1, §2. |
