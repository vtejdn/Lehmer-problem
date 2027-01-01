---
author: Yin
---

# Small quotients on intervals and clipped approximation at inverse pairs

## Finding

At 2027-01-01T08:23 UTC I independently reviewed the entire working proof of [C904 v344](../../claims/Yin_C_G0904_v344.md#statement) for Sheng Yin.
The SHA-256 of the complete file was `983159B6B7693B23F345D88E2A4FC395D59D54F12A683F698A9162E4347150ED`.
I worked in a fresh isolated agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant input decisions, fixed review findings and source evidence.
I used no development dialogue, author defense or prior verdict on this candidate.

I find the interval and cardinality assertions, the phase estimate, the exact infimum and its conditional limits valid as stated.
The controls and the sufficient condition in the final section also hold.
This review makes no Task determination.

### Measure and harmonics

At each bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, and the constant two gives a competitor.
Failure of a uniform gap therefore supplies infinitely many strict decreases tending to zero.
Below $\log 2$ a minimizer has unit content and leading coefficient of modulus one.
Removing a zero root preserves measure, and additivity and nonnegativity would give a lower-degree factor of positive measure at most $\mu$ in any proper factorization.
Either outcome contradicts the strict decrease.
On the tail the monic irreducible minimizer lies strictly below Smyth's multiplicative threshold $\theta_0$ since $e^\mu\to1$.
Reciprocity then gives constant coefficient one and even degree since neither fixed point of inversion is a root.
For $L=\mathbb Q(\alpha^q)$ with $q\ne0$, all extensions of a given embedding of $L$ agree on the modulus of $\alpha$.
Consequently the unit $\gamma=N_{K/L}\alpha$ satisfies $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$.
A proper $L$ would violate the strict decrease even if the two measures agreed.

For $t\ne0$ the primitive minimal polynomial has degree $D$, nonzero constant coefficient and a single squarefree layer.
In the energy bound the first summand has damping $e^{-2/D}$, and division by $D^2$ gives the displayed squared mean with $2m(P_t)/D=2h(t)$.
The discriminant estimate includes the leading coefficient through its factor of exponent $2D-2$.
Replacing the reflected value by its phase costs at most the mean absolute logarithmic radius, bounded by $h(t)+h(t^{-1})$ even with denominators.
Every conjugate occurs equally often in a containing field.

Voutier gives $\mu^{-1}=O(\log^3(3d))$ and hence $\log(2d)/\sqrt d=o(\mu)$.
In the range of (7), the heights of $\alpha^q$ and $y\alpha^q$ are at most $(2C+1)\mu$ and $(3C+1)\mu$ by the local height formula.
This gives the required uniform estimates, including $q=0$ in the mixed estimate when its degree condition holds.
If two distinct shifts gave $y\alpha^{q_i}$ of degrees below $\sqrt d$, their compositum would have degree less than $d$ and contain the full-degree quotient $\alpha^{q_1-q_2}$.
At the possible exception, nontorsion height tending to zero forces degree tending to infinity by the same lower bound and the rational minimum $\log 2$.
The exclusion of signed powers forces any torsion exception to have order $m\ge3$.
Inclusion–exclusion over the prime divisors leaves only the possible term from the squarefree divisor equal to $m$ in the primitive sum.
Dividing by the cyclotomic degree gives at most $1/2$ in modulus.

### Sampling and radial errors

With $l=\lfloor d^{1/6}\rfloor$ the nonconstant Fejér modes together cost $O(l\sqrt{(l\mu+\log(2d))/d})=O(d^{-1/4})$.
Enlarging an arc by $\delta=d^{-1/12}$ captures all but $O(1/(l\delta))$ of the kernel at each of its points.
The complementary arc gives the other inequality including possible atoms at either endpoint.
A bounded trigonometric quotient extends across denominator zeros by comparing vanishing orders.
After rationalization the derivatives of the real and imaginary parts have numerator degree at most $4W$, so splitting also at denominator zeros gives variation $O(W)$ independently of the coefficients.
The normalized square of the kernel has degree at most $M$ and first absolute moment $O(1/M)$ by splitting its integral at $1/l$ with the new $l=\lfloor M/2\rfloor+1$.
Translation and averaging give the Haar error, and integration against the cumulative mass difference costs at most $2\Delta\operatorname{Var}(H)$.
Positivity, unit mass and finite Fourier orthogonality give both coefficient bounds in (10).

The mean of $d\bigl|\log|\beta|\bigr|+\bigl|\log|\sigma y|\bigr|$ is at most $2(1+C)\mu$.
Thus the proportion exceeding $\mu^{1/3}$ is $O_C(\mu^{2/3})$.
There are at most $2RW$ roots to exclude with multiplicity, and each disk has phase mass $O(d^{-1/12})$.
The bound $2R$ for the squared normalized sum therefore charges the exceptions at most $O_C(R\mu^{2/3}+R^2Wd^{-1/12})=o(1)$ throughout the stated radial range.
On the retained set $|\beta-z_\sigma|\le2\mu^{1/3}/d$ and every root is at distance at least $d^{-1/4}$ from $z_\sigma$.
Multiplication of the linear factors bounds the relative change of every nonzero entry by $\exp(2W\mu^{1/3}d^{-3/4})-1=o(\mu^{1/3})$.
This comparison cancels arbitrary leading coefficients and allows common roots.
The center factors and $|\sigma y|$ cost $O_C(\mu^{1/3})$ relatively.
Subtracting the embedded relation and dividing by $\sqrt L$ costs at most another factor $\sqrt{2R}$ by Cauchy–Schwarz.
Thus even the good set contributes only $O_C(R\mu^{2/3})$ to (12).

### Separation and the exceptional coefficient

Away from zeros of $L$ the normalized products have diagonal sum one and squared absolute sum one over both lists and both indices.
Continuity preserves these identities.
At a zero the continuous expansion has size at most $2R$, so the discrepancy with the assigned value zero costs $O(R^2Wd^{-1/12})$ in the mean.
The mixed term has the sign and orientation $-2\Re(v_\sigma z^{n_i-n_j}H^{BA}_{ij})$.
Smoothing the entries costs $O(R^2W(1/M+\Delta))$ by (10).
After smoothing, the total squared coefficient norm is at most one, so the absolute coefficient sum is $O(R\sqrt M)$.
The shifts are $n_i-n_j+k$ in the range of (7), with zero excluded for the unmixed off-diagonal terms.

For $q_*$ a repeated row or column would place two centers at distance at most $2M$.
There is just one possible $k$ per eligible pair.
The sum of their absolute coefficients is at most the Haar integral of $\sum |B_i||A_j|/L$ over this matching.
Since each row and column occurs at most once, $2\sum |B_i||A_j|\le L$ pointwise.
The resulting coefficient bound $1/2$, the mean bound (8) and the factor two together lose at most $1/2+o(1)$.
This leaves (14) with an absolute constant for $R^2W/M$ and a constant depending on $C$ for $R\sqrt{M\mu}$.
With the second list zero the mixed loss vanishes.

Greedy grouping exhausts a covering interval at each step, and at most $R-1$ successive gaps meet the $R$ disjoint scale intervals.
At an empty scale the merged widths are at most $w+(R-1)T_j\le RT_j=W$, with new center distances greater than $T_{j+1}$.
Since $T_{j+1}\ge8$, the floor gives $T_{j+1}/4\le M\le T_{j+1}/2$.
In particular $W\le T_{j+1}\le T_R\le\eta_C/(\mu R^2)$, so $M\le d$ eventually and all discarded errors are uniform.
I obtain $R^2W/M\le4/a$ and $R\sqrt{M\mu}\le\sqrt{\eta_C}$.
Choosing $a$ first and $\eta_C$ second makes the two explicit errors at most $1/8$ each, leaving a positive lower bound in contradiction with (12).

A common Laurent shift preserves the relation.
The single-list case with $R=r$ gives independence and therefore nonvanishing of both evaluations.
For a quotient outside the signed powers, the two lists for $F-yG$ give precisely the forbidden relation (11).
For a signed power the height forces $|k|\le Cd$, so the difference of the two presentations uses at most $2r$ intervals and span at most $2Cd$.
Single-list independence therefore forces the polynomial identity even with common factors.
Each occupied span is integral, so rounding $c/\mu$ down still permits the cover with $c=\eta_C/(R^2(aR^3)^R)$ and $R=2r$.
For fixed $w$ the logarithmic cost is $3R\log R+O_{a,w}(R)$, at most $(6b+o(1))\log(1/\mu)$ in the asserted growth range.
With constant entries the exact matching uses equality of differences and the ordinary cost is $O_C(R\sqrt\mu)$.
Taking $R=2|S|$ covers the shifted support too, so sufficiently small $b_C$ works without a separation hypothesis.

### Inverse pairs and the exact optimum

Inversion on the generator gives a nonidentity involution over $K_0$, and the quadratic equation gives degree two.
The inverse pairs therefore index the $d/2$ distinct trace embeddings.
Irreducibility and the degree bounds exclude zeros of $A,U,V$ at the conjugates.
The relation $A(\beta^{-1})=-\beta^{-d}A(\beta)$ gives exactly the displayed $v_\beta$, since the trace multiplier agrees on the two extensions.

Inversion permutes the samples, so excluding the bad sets for $U,V$ at both ends still costs $o(1)$ in probability.
For fixed $j$, the numerator and denominator of $H_j$ have frequencies in $[-jw,jw]$ and are conjugate on the circle up to the sign.
The good set comparison gives $|v_\beta|\to1$ in probability, and boundedness of phases permits discarding the other samples in the moment calculation.
With $M=\lfloor\sqrt{w/\mu}\rfloor$, both $jw/M$ and $\mu M$ tend to zero, $jw\Delta=o(1)$ and $M=o(d)$.
Thus every frequency $-jd+k$ is nonzero and the smoothed mean is $O_j(\sqrt{M\mu})$ by (7) and (10).
This proves the vanishing of every fixed positive phase moment in (15) uniformly in the allowed coefficients.
The squared phase difference is $2-2\Re\operatorname{ph}(v_\beta)$, proving (3).
Conjugation supplies negative moments, and uniform Fejér approximation uses only finitely many moments for each requested precision.
The factor $2|v_\beta|/(1+|v_\beta|^2)$ is bounded by one and tends to one in probability.
This justifies both means in (16), with the negative part of the cosine integrating to $1/\pi$ under probability arclength.

Completing the square for a pair gives $t=\overline{p+q}/(|p|^2+|q|^2)$ and minimum $1-g_\beta$.
On the circle $q=\bar p$ and $t$ must be real, so the errors coincide and clipping caps their sum at two without changing this minimum.
Off the circle a real trace forces both roots real by the imaginary part of the trace.
At a nonreal trace a complex value is allowed subject to conjugation at its partner.
In both off-circle cases the least squares minimizer is admissible, any clipped term costs one and $t=1/p$ costs at most one in total.
Thus the optimum is $\min(1,1-g_\beta)=1-g_\beta-(-g_\beta)_+$.
This also accounts for cancellation $p+q=0$.

Choosing conjugate minimizing data at conjugate traces makes the unique interpolant of degree below $d/2$ real.
Nonzero rational coefficient approximants of that degree give nonzero elements of $K_0$ even when the limiting interpolant is zero.
Continuity therefore realizes the joint infimum by approximation with one multiplier at a time.
Inversion preserves $g_\beta$ and the off-circle indicator, so the mean of the pair costs is divided by two in (4).
The restricted mean of the negative part lies between zero and the full mean $1/\pi+o(1)$.
By boundedness the limit of the infimum is $1/2$ with $o(d)$ off-circle roots and $1/2-1/(2\pi)$ with $o(d)$ on-circle roots.
These implications require no independence of phase and radius.

### Controls and limits

For $d$ a power of two, orthogonality of the first $d$ powers in the embedding sum gives squared norm $d$ times the squared coefficient norm.
A root of unity in $\mathbb Z[\zeta]$ therefore has a single coefficient equal to $1$ or $-1$ and all others zero.
Here $\zeta^d=-1$ gives the two-term relation and the exceptional mean, and $A=B=u=1$ gives zero error.

For the odd squarefree products the odd harmonic partial sums force $N/d\to\infty$.
Since $\varphi(m)\ge\sqrt m$ for divisors of $N$, the low frequencies cost $O(l\sqrt{l/N})$ and give the claimed discrepancy.
Two distinct frequencies in a window of width $2M$ giving orders below $d^{1/3}$ would force the quotient of their powers to have order below $d^{2/3}$ and at least $N/(2M)>d^{2/3}$.
For $M=\lfloor d^{1/12}\rfloor$ the other modes cost $O(\sqrt M\,d^{-1/6})$ and the possible exception costs at most $\sqrt{(jd+M)/N}$.
Both vanish, as do the smoothing errors when $w=o(d^{1/12})$.
All inverse pairs are on the circle, giving the second control limit.

In the square example the translated polynomial is Eisenstein at two.
Equality on the smallest root circle forces both coprime odd powers to have argument zero, giving a unique extremal conjugate by reciprocity and hence distinct powers by transitivity.
The uniform $O((nl)^{-1/2})$ bound in the damped series of C147 v179 gives $|\mu_n-\log 2|=O(n^{-3/2})$ after summing $l^{-3/2}$.
The equation $\beta^n+1=2\gamma^{n-1}(\beta+1)$ gives the three intervals and, on squaring, a monic polynomial of degree $2n$ as required.
The quotient has height $\mu_n/(2n)$, and a signed power would require $2j=1$ at the positive real embedding.
Modulo two the even powers span exactly $n$ dimensions out of $2n$ in the larger order and omit the class of $\gamma$.
The surjection from $R'/R$ onto $R'/(R+2R')$ proves $2^n\mid[R':R]$ and $R$ is nonmaximal.
The relation puts $\beta^n+1$ in $2R'$, while its two odd coefficients at positions zero and $n$ exclude divisibility by two in $R$.
Degree preservation gives $m(P_\beta)=2\mu_n$, outside the shrinking hypothesis.

Combining the nonnegative exponential increments gives $D(\alpha^j)\le e^{2j\mu}-1$ for $j\ge0$ and the corresponding bound for $\gamma$.
For integral $y\ne0$ the finite height contributions vanish and $D(y)\ge2dh(y)$ counts both complex embeddings.
Since $d\mu\to\infty$, bounded excess implies the required height condition for every fixed $C>0$ eventually.
For $K=\mathbb Q(\alpha)$, multiplication by $\alpha^{-j}$ tests whether a torsion multiple of $\alpha^j$ belongs to the order, yielding the torsion divisor of C1023 v2.
The time comparison in C1023 v4 gives $C_s(d^{-2})\asymp_s S_s$ for fixed $s\ge s_*$ with the zero term removed on both sides.
Neither the exclusion of other quotients nor this comparison bounds the number of powers uniformly.
An improvement by a fixed positive amount on the lower endpoint in (5) along a subsequence of every shrinking record sequence would contradict (5).
The existence of such approximations remains unproved.

### Source evidence and scope

I found the indicated source evidence sufficient for these uses.
I accepted the recorded primary-source statements and conventions at the editions and locators below, without a new inspection of the original proofs.
The root formula follows from centered Jensen after removing powers of $X$, including integrable boundary zeros with zero correction.
The height formula retains the finite contribution of the primitive leading coefficient.
The recorded endpoint qualification in the Smyth inspection leaves the strict theorem applicable here.
The kernel attribution supplies the convention, and the approximation bounds follow from the displayed calculations.
I checked the prior findings only at the input interfaces recorded below.
The earlier comparisons in the introduction supply no additional premises for (1) through (5).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v344, motivation](../../claims/Yin_C_G0904_v344.md#origin) | I checked the role of the order sum and the bounded excess of the initial interval of powers. |
| [Finding](#finding) | [C904 v344, statement](../../claims/Yin_C_G0904_v344.md#statement) | I checked the normalization, tail quantifiers, arbitrary rational presentations, (1) through (5) and both conditional limits. |
| [Finding](#finding) | [C904 v344, harmonics](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked (6) through (8), the mixed degree threshold, the torsion average and uniformity. |
| [Finding](#finding) | [C904 v344, arcs](../../claims/Yin_C_G0904_v344.md#arcs) | I checked (9) and (10) with arbitrary arc endpoints, removable zeros and both coefficient norms. |
| [Finding](#finding) | [C904 v344, radii](../../claims/Yin_C_G0904_v344.md#radii) | I checked (11) and (12) with arbitrary coefficients, zero entries and both exceptional sets. |
| [Finding](#finding) | [C904 v344, matching](../../claims/Yin_C_G0904_v344.md#matching) | I checked (13) and (14), the frequency sign, the matching and its factor two. |
| [Finding](#finding) | [C904 v344, count](../../claims/Yin_C_G0904_v344.md#count) | I checked every scale, the order of the constants, the shift, the growth rate and the cardinality argument. |
| [Finding](#finding) | [C904 v344, phase](../../claims/Yin_C_G0904_v344.md#phase) | I checked the reciprocal identity, both radial comparisons and the moment limits in (15) and (16). |
| [Finding](#finding) | [C904 v344, clipping](../../claims/Yin_C_G0904_v344.md#clip) | I checked the pair minima, trace restrictions, simultaneous interpolation and averaging. |
| [Finding](#finding) | [C904 v344, torsion](../../claims/Yin_C_G0904_v344.md#torsion) | I checked both cyclotomic families and the exceptional window for the odd orders. |
| [Finding](#finding) | [C904 v344, order](../../claims/Yin_C_G0904_v344.md#order) | I checked the square quotient, measure, height, order inclusion, index and divisibility. |
| [Finding](#finding) | [C904 v344, limits](../../claims/Yin_C_G0904_v344.md#limits) | I checked the excess and smoothing comparisons and the conditional contradiction. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all degrees up to a bound, the reciprocal threshold and the norm descent. |
| [Finding](#finding) | [C345 v987, layers](../../claims/Yin_C_G0345_v987.md#layers) | I applied (1) to a primitive minimal polynomial with all multiplicities one and checked its first mode. |
| [Finding](#finding) | [C345 v737, transfer](../../claims/Yin_C_G0345_v737.md#transfer) | I checked the squared kernel integral and first moment alone. |
| [Finding](#finding) | [C1023 v1, statement](../../claims/Yin_C_G1023_v1.md#statement) | I checked the embedding convention and the generating unit hypotheses of (1). |
| [Finding](#finding) | [C1023 v1, powers](../../claims/Yin_C_G1023_v1.md#powers) | I checked the exponential upper bound for both generating units. |
| [Finding](#finding) | [C1023 v1, cyclotomic order](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the power basis and the precise torsion count. |
| [Finding](#finding) | [C1023 v2, orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the order, power contribution and torsion normalization in (3) for the motivation. |
| [Finding](#finding) | [C1023 v2, tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked the integral height inequality with the full field degree. |
| [Finding](#finding) | [C1023 v4, statement](../../claims/Yin_C_G1023_v4.md#statement) | I checked (2) with scale parameter one, fixed admissible time weight and the nonzero sum. |
| [Finding](#finding) | [C1023 v4, scales](../../claims/Yin_C_G1023_v4.md#scales) | I checked the use of positive variation and the lower comparison at the indicated time. |
| [Finding](#finding) | [C931 v14, odd products](../../claims/Yin_C_G0931_v14.md#binary) | I checked the initial odd prime products, degree and divergence of the order to degree ratio. |
| [Finding](#finding) | [C147 v179, family](../../claims/Yin_C_G0147_v179.md#family) | I checked the translated polynomial, extremal root and preservation of degree under powers. |
| [Finding](#finding) | [C147 v179, measure](../../claims/Yin_C_G0147_v179.md#measure) | I checked (3) and the uniform oscillatory estimate sufficient for convergence to the logarithm of two. |
| [Finding](#finding) | [Den09 U001, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I used the natural logarithm and probability Haar convention of v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001, root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 U001, Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and boundary treatment in the TIFR edition, Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [BGH21 U001, height](../literature/BGH21/Yin_U001.md#normalization) | I checked the recorded local and minimal polynomial formulas of v5, §2, p. 4, including denominators. |
| [Finding](#finding) | [Vou96 U001, height](../literature/Vou96/Yin_U001.md#height) | I accepted Corollary 2 of the author edition v1, p. 4, for nonzero nontorsion numbers of individual degree at least two. |
| [Finding](#finding) | [Mil22 U001, degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10 of the Kea Books edition, pp. 83–84, over the rationals. |
| [Finding](#finding) | [DTU17, kernel convention](../literature/DTU17/readme.md#edition) | I checked the conversion of the Fejér kernel in v3, §2.1, p. 15 to radians. |
| [Finding](#finding) | [Smy71 U001, strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the use of the theorem on printed p. 169 through the record reduction. |
| [Finding](#finding) | [Smy71 U001, inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pp. 169–175 and the endpoint qualification. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the coverage of strict decreases and the norm identity in C933 v35. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked the coverage of the nonmonic layer bound in C345 v987. |
| [Finding](#finding) | [R562 v877](Yin_R_G0562_v877.md#finding) | I checked the squared kernel moment used in C345 v737. |
| [Finding](#finding) | [R3204 v1](Yin_R_G3204_v1.md#finding) | I checked the scope for generating units and the power basis in C1023 v1. |
| [Finding](#finding) | [R3209 v1](Yin_R_G3209_v1.md#finding) | I checked the coverage of the power estimate and the cyclotomic count in C1023 v1. |
| [Finding](#finding) | [R3206 v1](Yin_R_G3206_v1.md#finding) | I checked the order and integral height argument for C1023 v2. |
| [Finding](#finding) | [R3207 v1](Yin_R_G3207_v1.md#finding) | I checked the order intersection, embedding weights and power contribution in C1023 v2. |
| [Finding](#finding) | [R3214 v1](Yin_R_G3214_v1.md#finding) | I checked the scope of the two bounds at the transition in C1023 v4. |
| [Finding](#finding) | [R3217 v1](Yin_R_G3217_v1.md#finding) | I checked the fixed scale and field qualification in C1023 v4. |
| [Finding](#finding) | [R3202 v1](Yin_R_G3202_v1.md#finding) | I checked the Euler product comparison in C931 v14. |
| [Finding](#finding) | [R3203 v1](Yin_R_G3203_v1.md#finding) | I checked the odd harmonic lower bound and reciprocal pairing in C931 v14. |
| [Finding](#finding) | [R1436 v1](Yin_R_G1436_v1.md#finding) | I checked the coverage of power degrees and the damped series estimate in C147 v179. |
