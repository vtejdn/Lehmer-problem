---
author: Yin
---

# Independent review of signed cyclotomic corrections in C933 v192

## Finding

At 2026-12-27T13:58 UTC I found no mathematical gap in the [statement and proof of C933 v192](../../claims/Yin_C_G0933_v192.md#statement), including (1) through (20) and the final sufficiency assertions.
The estimates are uniform over the stated choices at fixed bounds.
For ordinary sums with comparators the distinct interior depth bound (3) is an additional hypothesis.
Deletion of multiples requires an empty comparator family, and the angular assertions require $A=C=1$ throughout.
The construction of any of the proposed upper estimates remains open.
This intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development.
I checked the entire 39,624-byte working file `mathematics/claims/Yin_C_G0933_v192.md` at SHA-256 `4CC6BC4E6E3B801DD78744A0353B8727CA45D57145E7095320DD17DA83A65BB3`.
I received the fixed target, the mathematical question, the requested checks and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then checked the applicable input decisions, review findings and local source evidence.
I used no development dialogue or author defense.

### Records, powers and determinant scale

At a fixed degree bound the coefficient bounds at multiplicative measure at most two give finiteness, and the constant two is available.
Failure of the gap for all nonzero integer polynomials therefore forces strict decreases to zero.
Below $\log 2$ a minimizer has unit leading coefficient up to sign, and removing a zero root or taking a positive measure proper factor would contradict strict decrease.
Its nonzero constant coefficient has modulus one by the root product.
After choosing the monic sign, Smyth's strict threshold gives reciprocity eventually.
In the candidate's stated class, positive measure and irreducibility exclude every torsion root, so inversion pairs the roots without fixed points and $d$ is even.

For any positive integer $a$, put $K_0=\mathbb Q(\alpha)$ and $L_0=\mathbb Q(\alpha^a)$.
All extensions of each embedding of $L_0$ have the same modulus on $\alpha$.
Consequently $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau(\mathrm N_{K_0/L_0}\alpha)|$ for each embedding $\tau$ of $L_0$.
The minimal polynomial of $\eta=\mathrm N_{K_0/L_0}\alpha$ has measure $\mu/[L_0:\mathbb Q(\eta)]>0$, contradicting a strict record if $L_0$ is proper.
Full degree for every $a$ makes the powered conjugates distinct, including at composite exponents.
Their monic polynomial is irreducible of measure $a\mu$, so for $a\ge2$ it is coprime to $P$.
Reversing a monic integral nonmultiple preserves measure and gives the original root sums, since each root contributes $1-\alpha z$ and a zero root contributes the constant one.
Reciprocity prevents a new common root with $P$.
The powered example uses both $a\mu\le M$ and the joint degree budget.

There are exactly $d$ shifts at length $2d$.
The next logarithmic prediction excess lies in $[0,G]$ by nesting and the mean bound on each squared norm.
In v181 (7), with even integers asymptotic to $(2/\mu)^{1/3}$, replacing this excess by $G$ gives the stated coefficient $1/512$ after division.
In C345 v989 (9) the width $d$ and absolute discriminant at least one give $G\le\log(2d)+(2-2/d)\mu$.
Thus $G$ and $d/G$ both tend to infinity.

### A positive cyclotomic list

Squaring permutes primitive roots of odd order, negated squaring acts by squaring the odd part at order twice an odd number, and negation adds $m/2$ to a unit residue when $4\mid m$.
This covers $m=1,2$ and leaves a normalized integral quotient of degree $2\varphi(m)$ and measure zero.
Opposite roots of $P$ would coincide after squaring.
The other two transformed lists have irreducible polynomials of measure $2\mu$, giving disjointness from $P$ for all three transforms.

The family with positive weights in $(\mathcal W-I)p$ has weighted degree at most $(3+2D)d$, measure $5\mu$ and nonzero integral resultants with $P$.
Its centered difference is $(\mathcal W-I)p-4\mu$.
These are exactly the aggregate hypotheses for v186 (8), with no bound needed on the sum of weights.
The smoothed density has finite Fourier support, so its inverse frequency sum there also bounds the full sum.
Pairing against a real trial costs $O_D(\|f-v\|_1+\sqrt{G\mathcal D(v)/d})$ after subtracting the mean.
The lower bound $G/4$ forces one of the two costs in $\mathcal I_d$ to be at least a constant times $G$.
The two preimages of squaring give coefficient $2\widehat v(2j)$, hence operator bounds $2$ and $\sqrt2$ on the absolute mean and square root of the energy.
The bounds $6$ and $2+2\sqrt2$ for $\mathcal W-I$ therefore give (5) in the required direction.

### The reduced pair and the sign of its resultant

The free minimizations in v188 apply to each complex list separately.
The energy series is nonnegative, the linear penalty bounds sublevels and a diagonal diverges at the boundary.
For a list of length $h$ the derivative of the energy before division by $n$ is $h-\sum_j H_{ij}$ with $H_{ij}=(1-|\bar b_i b_j|^2)/|1-\bar b_i b_j|^2$.
The row sum is at most $h+100n$, with equality on positive displacements, which gives $s_i\le 2h/(100n)$.
The nearest point bound $K_{b_j}\le4H_{ij}$ and the weighted series estimate $(100n)^2\sigma_Z\le4na_Z(h+100n)$ give (6), also for zero displacement and empty lists.

The displaced logarithm has the same mean as $L_Z$, and the positive part of $L_Z-v_Z$ is bounded by $\sigma_Z/2$.
The three trials in (7) cost at most $2(\sigma_X+\sigma_Y)+3S\le4S$.
For the mixed term, applying v177 (3) to the conjugate reversal at $1/\bar\alpha_i$ adds $g\log|\alpha_i|$ for each exterior root.
Including $g\log|\operatorname{lc}(X)|$ gives exactly $g m(X)$.
Each mixed term contributes $+r/n$, and the Poisson evaluation in each self term contributes $-a_Z$.
The factor $(h+g)/n\le1$ multiplies nonnegative costs, so (8) survives cancellation of arbitrary degree.
The trial mean costs at most $m(X)+m(Y)+\|T-v\|_1$ because the density difference has mass $(g-h)/n$.
The two nonconstant frequency halves together cost at most $\sqrt{2S\mathcal D(v)/n}\le S/4+2\mathcal D(v)/n$.
This leaves $39/40-1/4>2/3$ and retains the signed $2r/n$ even when $r<0$.
A constant entry has empty list and resultant of modulus one.

### From a Taylor polynomial to the boundary

The Euler derivative preserves vanishing through degree $N-1$.
A surviving signed multiplicity $a$ at $x$ contributes $az/(z-x)$, so clearing an interior pole takes one disk factor regardless of $a$.
On the comparison circle the four groups count occurrences with multiplicity and have center values at most $3/2$ after division by $n$.
For the interior group the conjugation uses $\alpha/z=\alpha\bar z/r_0^2$.
The positive real part argument and $\int |T_V(r_0z)|^2\,d\nu\le NE$ give $\int f\,d\nu\ll1+NE/n^2$ without separation from that circle.

Removing $w^N$ and the poles gives an analytic rational function on the closed disk.
Any further zero at the center preserves the polynomial Poisson upper bound.
Restoration gives $-Ny$ and positive Green terms with total depth at most $B$.
For comparable depths, integrating the angular mean $\min(y,\lambda)$ divided by $y$ on $[\lambda/2,2\lambda]$ costs $\lambda(1/2+\log 2)$.
For separated depths the large parameters cost a strip of width $O(B/N)$, and the small ones use the crossing bound with masses $\lambda$.
In that bound disjoint selection at scale $2^j$ costs $O(2^{-j}(j+1)^2)$ times mass divided by threshold, summable even for coincident angles.
The same estimate applies to $f\,d\nu$ for $y\le1$, and the Poisson kernel is bounded for $y\ge1$.
The two thresholds $Ny/4$ leave decay $e^{-Ny/2}$ with $e^{Ns_0/2}\le e$, proving (11) after including the initial strip.
A zero remainder needs no exceptional set.

For each polynomial the interior intervals cost at most $3m(Z)/2$ and the displacement strips cost at most $\sigma_Z/J$ in kernel integrals.
Elsewhere the ratio of the two kernels is maximal at zero angle and bounded by $y_i/x_i\le3(1+J)$.
The later kernels sum to $n K_s^*\ast\phi_Z\le404n$.
The self estimate gives $a_Z\le809H(Z)+a_Z/40$ for either auxiliary.
The full cylinder integral of $|T_V|^2$ is $E/2$, and the regular region costs $O(n/N)$ in absolute mean for the remainder.
These estimates justify absolute integration of its real part.
Along every nonsingular ray the derivative in $s$ has a minus sign and the center difference is zero.
Using $\mathcal D(\operatorname{Re}V)=E$ gives (12), including $N=1$.
Fixing $J$ with $C_1C_3/J\le1/6$ in (7) leaves (9) with an absolute constant and unchanged coefficient $2/n$ on $r$.

### Rational and real weights

With $n=\Lambda kd$ every trial for $kf$ is $kv$ for a trial for $f$.
The error and energy costs scale by $k$ and $k/\Lambda$, giving both directions of (13).
Averaging near minimizers proves convexity, and the triangle inequality gives the stated Lipschitz bound.

After clearing denominators the inverse roots are algebraic integers by monicity of the reversals.
Cancellation preserves Galois invariance with constant terms fixed at one.
For inverse lists $\gamma,\delta$ the actual resultant is $\prod_{\gamma,\delta}(\delta-\gamma)$, so the reduced integral pair has $r\ge0$.
Every copy of $P$ survives because no denominator entry shares a root with it.
Each remaining numerator orbit of order $m$ has multiplicity between zero and $k\max(0,-c_m)$.
Consequently (5) applies to $L_X/k$ and (7) gives $4S\ge\mathcal I_n(L_X)\gg_D kG$.
This uses no sign hypothesis on the initial signed sum of logarithms of resultants.
The combined degree is at most $(1+D)kd$ and normalized cancellation only decreases the measure sum.
Dividing the second part of (7) by $k$ and allowing the auxiliary error $4L$ proves (2), since the bounded losses are absorbed eventually.

For ordinary sums $E=k^2\sum_{j<N}|u_j(t)|^2/j$ and $W\le k(\mu+M+2L)$.
The surviving interior points lie in the original union for $P,Q_i,A,C$, so $B\le\mu+\Delta+2L$ independently of $k$.
Thus $E/(nk)$ and $n(1+B)/(Nk)$ have the required factors $1/(\Lambda d)$ and $\Lambda d/N$ in (16).
The weighted budget alone gives no such estimate on the unweighted union when a positive weight is small.

For fixed data approximate each nonzero magnitude from below by positive rationals converging to it, restore its sign and keep zero entries zero.
Both budgets persist since every normalized measure is nonnegative.
The family defining $\Delta$ is unchanged, and the bound on $B$ uses this same union even if exact cancellations vary.
Finite linear combinations of integrable logarithms converge in $L^1$, and each finite Taylor sum converges termwise.
The bounds and starting thresholds are independent of the denominators, so these pointwise passages preserve uniform constants without interchanging an infimum and a limit.

### All rotation orders

For empty $Q_i$, the nonidentity product of rotations of $P$ is integral and coprime to $P$ by distinctness of the $q$-th powers.
Its weight $1/(q-1)$ pays degree $d$ and measure $\mu$.
The two cyclotomic lists together cost at most $2Dd$ after factoring into whole primitive orbits.
Thus (2) applies with parameter $1+2D$ to $U_{\mathrm{av}}=q\Pi_qU_0/(q-1)$.
Scaling by at most two costs at most four in the functional, and projection of the auxiliary difference costs at most $8L$ in absolute mean.
The rotated copies have pairwise disjoint simple root sets, so the sum of their distinct interior depths is $(q-1)\mu$, which can grow with $q$.

For (18) the argument estimates each rotation first.
The signed powers in the reduced quotient give $kU_\zeta$ with total degree at most $2k(d+\sum_m|c_m|\varphi(m))\le n$ before reduction.
The auxiliary products each have degree at most $2kDd$.
They enter only the Taylor comparison, giving $W\le k(2\mu+4L)$ and $B\le2\mu+4L$ even with shared roots.
The traces are $k(1-\zeta^j)u_j(t)$, so the multiples vanish and all other squared multipliers are at most $4k^2$.

The signed algebraic resultants of the normalized reduced pairs are nonzero algebraic integers.
Uniqueness of reduction makes their product over all nonidentity labels Galois invariant, including when those labels split into several orbits.
Taking the logarithm of the absolute value of this product gives $\sum_\zeta r_\zeta\ge0$.
The same $n$ in every copy of (9) permits discarding the averaged $2r_\zeta/n$ only after summation.
Convexity and (13) give $4\mathbb E S_\zeta\ge(k/\Lambda)\mathcal I_d(U_{\mathrm{av}})$.
Division by $k$ and the same finite approximation for each $q$ prove (18) uniformly, including $q=2$ and $q>d$.

### Reflected and angular sums, the cutoff and Euler exponents

For $\gamma=1/\alpha$ the folded base is $\overline{\alpha/\max(1,|\alpha|)^2}$.
Taking the real part of the logarithmic series yields the positive coefficient $-s_j(X)/(2j)$, including complex auxiliaries and boundary zeros by square summability and almost everywhere radial convergence.
For integral entries of constant term one, $\sum_\gamma|\log|\gamma||=2m(X)-\log|\operatorname{lc}(X)|\le2m(X)$.
The angular substitution therefore costs at most $2(\mu+M)$ before projection when $A=C=1$.
Neither this step nor the reflected comparison needs (3).

Projection deletes precisely the frequencies divisible by $q$, commutes with convolution and has absolute mean norm at most two.
The even kernel at $l=\lfloor(N+1)/2\rfloor$ has degree $2l-2<N$ and multipliers bounded by one in modulus.
Its first absolute moment is $O(1/l)$, and each circle logarithm has absolute mean second difference $O(|y|)$ at step $y$.
Summing the errors at total absolute weighted degree at most $(1+3D)d$ gives $O_D(d/N)$.
The factor four in $\mathcal D$ cancels the squared factor $1/2$ in the Fourier coefficient, giving (19).

With $K=4C_4$, eventually $2\le N_0\le(K+1)d/G\le d$ and $C_4(1+d/N_0)\le G/2$.
The first sum at $N_0$ is at least $dG/(2C_4)$.
Dividing by $N_0$ gives the second lower bound there, and monotonicity extends both to every larger allowed $N$.
Successive removal of binomials determines the integral Euler exponents uniquely by the negative of the next residual coefficient.
Formal logarithmic differentiation gives $t_j(P)=\sum_{m\mid j}me_m$.
When $q\nmid j$, every divisor of $j$ also avoids multiples of $q$.
Collecting the indicated binomials into cyclotomic factors costs at most $\sum_{m<N,\ q\nmid m}m|e_m|$ and cancels all retained traces.
Equality with $Dd$ would still be admissible, proving the strict lower bound (20).
Fixing arbitrary $D$ before passing along $NG/d\to\infty$ gives the stated uniform divergence.

The approximation criterion follows by taking a trial whose cost is at most $\mathcal I_d(U)+1$, since $G\to\infty$ and both costs are nonnegative.
Each proposed upper estimate would contradict the corresponding lower estimate on the same subsequence with the same fixed bounds.
The record reduction explains the sufficiency for the unrestricted question.

### Source evidence and review limits

I found the local source evidence sufficient at the stated interfaces.
Den09 v1, Section 1, supplies total natural logarithmic measure with probability Haar measure.
The normalized height wording flagged there is immaterial here.
The centered corollary (1.2) and the proof in the TIFR edition of Hay59 give the log modulus and the correct sign including boundary zeros despite the defective electronic Theorem 1 display.
I used JT26 v1, Section 2, for the resultant convention and Bell's 2017 notes, pages 3 and 6–7, for cyclotomic factorization, integrality and irreducibility.
The Bell inspection accepts irreducibility at statement depth.
I checked Smyth's recorded threshold for strict records and the prime estimate at modulus one used in the determinant bound.

The mathematical bodies of C933 v181, v183, v186 and v188 through their last mathematical lines with one final LF reproduce the digests in [R2306](Yin_R_G2306_v1.md#finding), [R2307](Yin_R_G2307_v1.md#finding), [R2309](Yin_R_G2309_v1.md#finding) and [R2314](Yin_R_G2314_v1.md#finding), respectively.
The determinant lower bound has separate coverage in R2306.
The current body of C345 v956 has a different digest from the working text in [R2163](Yin_R_G2163_v1.md#finding) and [R2164](Yin_R_G2164_v1.md#finding).
The current body of C917 v22 also differs in digest from both texts in [R1522](Yin_R_G1522_v1.md#finding).
I checked the present crossing and Poisson arguments and Euler recursion directly and compared their exact uses with [R2173](Yin_R_G2173_v1.md#finding) and [R2170](Yin_R_G2170_v1.md#finding).
I claim no byte identity for those two older inputs.
I did not re-audit the original publications or the complete proofs of all earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0933_v192.md#origin) | I checked the roles of the earlier comparisons and the order of transformations and averaging. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v192.md#statement) | I checked all hypotheses, the power and reversal examples, the joint budgets and the quantifiers in (1) through (4). |
| [Finding](#finding) | [Three transformations](../../claims/Yin_C_G0933_v192.md#torsion) | I checked the three classes of primitive orbits, disjointness for the original polynomial, the centered density test and (5). |
| [Finding](#finding) | [Coprime pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked the free lists, leading coefficients, unequal degrees, constant entries and signed pairing in (6) through (8). |
| [Finding](#finding) | [Taylor recovery](../../claims/Yin_C_G0933_v192.md#taylor) | I checked (9) through (12), simple poles, the exceptional area, radial integration and the absolute absorption constant. |
| [Finding](#finding) | [Clearing the weights](../../claims/Yin_C_G0933_v192.md#weights) | I checked normalized cancellation, the surviving numerator, both scalings in (13), the distinct union and the limits in (14) through (16). |
| [Finding](#finding) | [Boundary projection](../../claims/Yin_C_G0933_v192.md#rotations) | I checked the integral product, its coprimality, the projected budgets and the depth of the combined rotations. |
| [Finding](#finding) | [Ordinary sums after deletion](../../claims/Yin_C_G0933_v192.md#poles) | I checked the signed exponents, the common normalization in (17), auxiliary costs, convexity and uniformity of (18). |
| [Finding](#finding) | [Reflected and angular sums](../../claims/Yin_C_G0933_v192.md#fourier) | I checked complex conjugation, the angular restriction, projection, smoothing and the factors in (19). |
| [Finding](#finding) | [Cutoff and Euler product](../../claims/Yin_C_G0933_v192.md#cutoff) | I checked the rounding, both monotone sums, the strict bound (20) and uniform divergence over all rotation orders. |
| [Finding](#finding) | [Scope and sufficiency](../../claims/Yin_C_G0933_v192.md#limits) | I checked the separate sufficient upper estimates, near minimizers and the unresolved construction. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all degrees up to a bound, the reciprocal tail and the norm argument for every positive power. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | I checked full degree, separability, measure and coprimality of the powered root polynomials. |
| [Finding](#finding) | [C933 v183 determinant](../../claims/Yin_C_G0933_v183.md#statement) | I matched the shift count, Gram convention and normalized excess at twice the degree. |
| [Finding](#finding) | [C933 v183 approximation](../../claims/Yin_C_G0933_v183.md#approximation) | I matched the real trial space, absolute error and factor four in the positive frequency cost of (10). |
| [Finding](#finding) | [C933 v183 smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked the mean, parity, degree and uniform error per factor in (14), including circle roots. |
| [Finding](#finding) | [C933 v186 hypotheses](../../claims/Yin_C_G0933_v186.md#statement) | I checked the determinant bounds in (1) and the aggregate span, measure and resultant conditions in (2). |
| [Finding](#finding) | [C933 v186 density](../../claims/Yin_C_G0933_v186.md#density) | I checked the angular error in (5), the centered pairing and both bounds on the smoothed density in (8). |
| [Finding](#finding) | [C933 v186 context](../../claims/Yin_C_G0933_v186.md#corrections) | I checked the introductory comparison with the two different costs in the earlier binomial estimate. |
| [Finding](#finding) | [C933 v188 context](../../claims/Yin_C_G0933_v188.md#records) | I checked the earlier ordinary sums for a single nonmultiple as context for the weighted lists. |
| [Finding](#finding) | [C933 v188 minimization](../../claims/Yin_C_G0933_v188.md#lists) | I checked (6) and (7) for freely displaced complex lists with degree at most the common parameter. |
| [Finding](#finding) | [C933 v188 pairing](../../claims/Yin_C_G0933_v188.md#pairing) | I checked the two orders of evaluation and the change from equal total degree to a common upper bound. |
| [Finding](#finding) | [C933 v188 area](../../claims/Yin_C_G0933_v188.md#area) | I checked the logarithmic circle estimate and the disk factors in (11) and (12) with one factor per distinct pole. |
| [Finding](#finding) | [C933 v188 strip estimate](../../claims/Yin_C_G0933_v188.md#strip) | I checked (13) per root with an absolute constant uniform in the strip parameter. |
| [Finding](#finding) | [C933 v188 boundary recovery](../../claims/Yin_C_G0933_v188.md#transfer) | I checked radial integration and the error in (14) before absorption of the displacement cost. |
| [Finding](#finding) | [C933 v177](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked (3) at interior and boundary points, including the conjugate reversal for an exterior evaluation. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the single factor reflection and the positive frequency series through boundary zeros. |
| [Finding](#finding) | [C345 v956 Poisson bound](../../claims/Yin_C_G0345_v956.md#radial) | I checked the polynomial majorant for the analytic numerator after removing poles and powers at zero. |
| [Finding](#finding) | [C345 v956 crossing bound](../../claims/Yin_C_G0345_v956.md#radius) | I checked (3) for finite positive measures, including coincident atoms and the zero measure. |
| [Finding](#finding) | [C917 v236](../../claims/Yin_C_G0917_v236.md#area) | I checked (11) in cylinder coordinates at the threshold $Ny/4$ for a finite list of positive depths. |
| [Finding](#finding) | [C917 v96](../../claims/Yin_C_G0917_v96.md#contact) | I checked the normalization and cancellation of integral factors and the decrease of both absolute budgets. |
| [Finding](#finding) | [C345 v962 resultants](../../claims/Yin_C_G0345_v962.md#resultants) | I checked the Galois action on normalized reduced pairs and the product over rotation labels. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | I checked the integral recursion and finite truncation of the formal Euler product. |
| [Finding](#finding) | [C345 v962 degree test](../../claims/Yin_C_G0345_v962.md#indices) | I compared the earlier cost of removing indices with (20) for the original polynomial. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the v1 total root formula, Haar probability and the natural logarithm. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with constant term one, interior multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive orbit description, degree, integrality, irreducibility and divisor product for every positive order. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the leading coefficient power and root multiplicities in the absolute resultant for complex entries. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#linear) | I checked the lower bound deduced from (7) with an even parameter and the next prediction excess bounded by the average. |
| [Finding](#finding) | [C345 v989](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) with $d$ shifts using the nonzero integral discriminant. |
| [Finding](#finding) | [C933 v183 length](../../claims/Yin_C_G0933_v183.md#length) | I checked the upper control on the displacement minimum used in the density estimate. |
| [Finding](#finding) | [C933 v178 prime sums](../../claims/Yin_C_G0933_v178.md#primes) | I checked the prime asymptotics used for the determinant scale and the normalization of the joint lower bound. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the eventual monic irreducible minimizers. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the statement of Theorem 4 at modulus one for the prime count used in the determinant input. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the discriminant with the squared Vandermonde determinant in absolute value for the monic input. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the total logarithmic infimum and unrestricted degree in the final conditional implication. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the polynomial domain, leading coefficient, multiplicities and zero roots as mathematical context. |
