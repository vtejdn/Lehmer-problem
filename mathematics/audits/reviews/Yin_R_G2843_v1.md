---
author: Yin
---

# Negative Fourier weights of lifted traces modulo $5^d$

## Finding

At 2026-12-30T09:23 UTC I found no mathematical gap in the [statement of C992 v6](../../claims/Yin_C_G0992_v6.md#statement), its entire argument, both examples or its implications for the integral pencil.
I checked the working file of 30 December 2026 with SHA-256 `A8413679048D665ADCC4758D0D32912297122A677B71D4ADCA315B6D0F09FE5A`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the objective, the scope of delegation and the requested checks.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier review findings and local source evidence.
I received no development dialogue or author defense.
This review covers an intermediate Claim only.

### Hypotheses and the least period

The measure includes the leading coefficient and counts each root with multiplicity.
At bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, so shrinking positive records have degrees tending to infinity.
Strict improvement excludes a zero root and a lower-degree positive factor of no greater measure.
Below $\log 2$ the leading and nonzero constant coefficients have absolute value one.
For the monic minimizer Smyth's strict threshold applies eventually, and the absence of roots at $\pm1$ makes the inverse pairs distinct.
If $L=\mathbb Q(\alpha^n)$ is properly contained in $K_0=\mathbb Q(\alpha)$, the extensions of any embedding of $L$ give the same modulus on $\alpha$.
Thus for $\gamma=N_{K_0/L}\alpha$ one has $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$, counting each embedding of the norm field with that multiplicity.
The resulting lower-degree integral competitor contradicts strict improvement even at equality.
This checks the use of C933 v35 for every positive power.

Reciprocity gives integral bilateral power sums by the formal logarithmic derivative and inversion.
The leading and constant coefficients are one, making the shift invertible on blocks of length $d$, also modulo $D$.
The resulting finite orbit is periodic from the start.
Evenness permits a common choice on opposite classes, including the singleton at half an even period.
At zero $D>2d$ ensures that the prescribed lift is centered.

In C992 v4 the factors grouped by residue order $h$ are defined over $\mathbb F_5$ by Frobenius and are pairwise coprime with full multiplicities retained.
Solving for the product correction modulo each whole factor lifts the factorization one digit at a time.
The product of the other lifted factors acts invertibly on the component for $h$ by reduction modulo five.
Multiplying by its polynomial inverse there projects the trace congruence onto that component.
Its initial entry is its degree, strictly between zero and $5^d$ even when divisible by five.
A period must be divisible by $h$, since otherwise the shift polynomial for that period is invertible there.
The power $5^s\ge d$ absorbs every multiplicity in the reduction of $X^{h5^s}-1$.
Raising the resulting matrix congruence to successive fifth powers gives the period $h5^{s+d-1}$.
Taking the least common multiple establishes the asserted $N$ and $a\le s+d-1$.

### Depth of the second difference

For the period $T$, weighting the first $d$ trace differences by the coefficients of $P(X)/(X-x)$ gives $v(P'(x))+v(x^T-1)\ge d$.
For either exponent $w=T$ or $w=u$, choose a closest $w$-th root of unity $\omega$ to $x$ and put $c=v(x-\omega)$.
Even in a tie the other distances satisfy $v(x-\eta)\le v(\omega-\eta)$.
The derivative at $\omega$ therefore gives $v(x^w-1)\le c+v(w)$, and integrality gives $v(P(\omega))\ge c$.

For $\tau$ of order prime to five, the lifted residue minimal polynomial vanishes at both $\tau$ and $\tau^5$.
Removing the common coefficient power of five from a nonzero remainder gives a polynomial of smaller degree nonzero at both residues.
This proves equality of the valuations there and integer valuations in $\mathbb Z_5[\tau]$.
For $\omega=\tau$ it follows by the integral difference quotient that $v(P(x^5))\ge c$.
For $\omega=\tau\theta$ with $\theta$ of order $5^j$ and $j\ge1$, every primitive $\theta'$ of that order has $v(\theta'-1)=1/\varphi(5^j)$ by the geometric sum and $\Phi_{5^j}(1)=5$.
The remainder modulo $\Phi_{5^j}(1+Z)$ is nonzero since $P$ has no torsion root.
Its term valuations have distinct fractional parts, so the minimum is independent of $\theta'$.
Taking $\theta'=\theta^{1+5^{j-1}}$ preserves the order even for $j=1$ and yields $v(P(\theta^{5^{j-1}}x))\ge c$.

The distinct fifth powers and $m(P_5)=5\mu>\mu$ make $F=PP_5$ integral and squarefree.
In the first case $v(P_5'(x^5))\ge v(P'(x))$ by the fifth-power difference quotients.
In the second, differentiating the product over fifth roots gives $1+v(P_5'(x^5))$ as $v(P'(x))$ plus the valuations of the four other evaluations, one at least $c$.
Hence $v(P'(x))+c\le1+v(F'(x^5))$ in both cases.
Summing at the distinct $x^5$ uses at most $v(\operatorname{disc} F)$.
Squaring the product of the Vandermonde row bounds gives
$$
v(\operatorname{disc} F)\log 5\le 2d\log(2d)+12(2d-1)\mu
$$
since $m(F)=6\mu$.
For $w=T$ this proves the lower bound on $a$ in C992 v4, hence $a\ge s$ uniformly for large $d$.

Now $u\mid T$ and $\bar P\mid X^u-1$ give $\Delta\in5\operatorname{End}(\mathbb Z_5^d)$ in block coordinates.
Weighting $\Delta^2t$ by the same integral quotient isolates the nonzero $P'(x)(x^u-1)^2$, proving finiteness and (5).
Only the distance calculation above is needed at $u$.
It gives $2\le\ell\le 2s+2+2v(F'(x^5))$ for each $x$.
Averaging gives precisely the coefficients $4$ and $24$ in (3).
Since $5^s<5d$ and $\mu\le1$, we obtain $5^\ell\ll d^6$ and eventually $\ell<d$.
The first block gives integral coordinates for $\gamma=5^{-\ell}\Delta^2t$ with nonzero reduction.
The invertible recurrence rules out $d$ successive zeros modulo five, and $B\equiv I$ makes $u$ a period of that reduction.
Counting the blocks cyclically gives at least $u/d$ good classes.

### Mixed differences and phase

The binomial coefficient identity $\binom lj=(l/j)\binom{l-1}{j-1}$ gives the stated $V_l$.
Each correction has valuation at least $j-1-v_5(j)\ge1$ for $j\ge2$.
The commuting factors and $B^j\equiv I$ also for negative $j$ give (6) at every good starting point, with exact valuation $\ell+v(p)+v(q)$.
At shifts $K,1$ the period congruence implies $R\mid K$, and $a\le d-1+s$ gives $K\le5^{d-1}$.
For $p=5^{\lceil(d-\ell)/2\rceil}$ the second difference at shifts $p,p$ vanishes modulo $D$, giving the affine formula in both directions.
A slope repeats exactly at separations divisible by $R/p$.
As $R/p\mid p$, this gives $5^{\lfloor(d-\ell)/2\rfloor}$ slopes among the $p$ progressions of length $K/p$, including both parities of $d-\ell$.
The bound on $\ell$ gives the stated exponent $d/2+O(\log d)$ for the five-part of the stride.

If $R_m\nmid p$, the translation exponent $d-\ell-v(m)-v(p)-1$ is nonnegative.
The mixed difference times $m$ has valuation $d-1$ and its last digit is the fixed nonzero product of the unit parts of $m,p$ and $\gamma_{n_0}$ modulo five.
Translation therefore annihilates the correlation, also for negative $m$.
On the subgroup of multiples of $R_m$, taking $q=1$ in (6) makes each ratio constant in the base index for positive shifts.
At shift zero the ratio is one.
Composition gives a character with value one at zero.
With the positive exponent in the transform, grouping the squared modulus by the difference of the two indices gives $\widehat C$ with the factor $K^{-2}$ in the double sum.
The character sum is zero or $1/R_m$, and Parseval forces exactly $R_m$ nonzero coefficients, including the case $R_m=1$.
This also gives (7) since $\gcd(R,m)\le |m|$.

### Cubic identity and simultaneous negative samples

For the three permitted lifts, $(z-x)^3=z-x$ also at multiples of $T$.
The even moments of the odd weight vanish for powers zero and two.
Integration by parts gives $I_1=1/(2\pi)-2/(4\pi)=0$ and $I_3=-6/(2\pi)^3+12/(4\pi)^3=-9/(16\pi^3)$.
The constant grid coefficient differs from the integral by $O(D^{-1})$.
Both endpoint values vanish, so the two differences across the join cost $O(D^{-1})$ each and the mean absolute cyclic second difference is $O(D^{-2})$.
Division by $|1-e(m/D)|^2\ge16m^2/D^2$ gives the uniform coefficient decay.
The sum of $|m|^{-3/2}$ converges and $R\le D$, giving (8) at every frequency.

The signed expansion is $w_0z^3-3w_1z^2+(3w_2-w_0)z+w_1-w_3=0$.
Replacing the weights by their means over the continuous interval leaves $-I_3>0$.
Pairing opposite Fourier coefficients in the mean and using convolution for powers bounds the error by $O(R^{-1/2}(1+A_z)^3)$.
Thus $A_z\gg R^{1/6}$ uniformly as $R$ grows.

The phases $\xi^{-n_0}$ in $c_\chi$ are needed for the restriction to the chosen class.
The unphased sums $d_\chi$ use the class through zero and retain the signed mass.
Both vectors have Euclidean norm at most $3/2$.
Deleting $J$ costs at most $(3/2)\sqrt{|J|}$ in each estimate, and half the difference between absolute and signed mass gives (9).
For $|J|\le c^2R^{1/3}/144$ the combined loss is at most $cR^{1/6}/4$ before subtracting $d/D$ and halving.
The remaining negative mass is eventually at least $cR^{1/6}/4$.
Deleting every class with a negative weight of magnitude at least $cR^{1/6}/(8S)$ leaves at most $cR^{1/6}/8$.
Thus more than $c^2R^{1/3}/144$ distinct classes have such witnesses simultaneously.
Distinct $\xi^u$ force distinct $\xi^N$, which determine the full five-primary components since $5\nmid N$.
Taking $J$ empty for the mass and using $R\gg5^d/d^6$ gives both powers of $d$ and the factor $T/S$ in (1) and (2).

### Sparse traces

For $M=5^j$ the relative norm has two positive real images because $M$ is odd.
If the relative degree were smaller than $M$, their sum would be an integer strictly between two and three.
Hence the degree is $2M$, and powering the two root circles gives $2M/\gcd(M,n)$ distinct conjugates.
The fifth power loses degree and the fixed measure $\log\alpha$ already occurs in degree two.

Summation on each circle leaves precisely $M\tau_l$ at $Ml$, where $\tau_l$ is a unit at five.
The reduction is $(X+1)^{2M}$ and $(\alpha+1)^2=5\alpha$ gives the starting valuation $1/2$ for $\alpha^2-1$.
For $1/2\le v(x)<\infty$, the term $5x$ has strictly smallest valuation in $(1+x)^5-1$.
Prime-to-five powers and inversion preserve the valuation, giving the asserted formula for every nonzero signed exponent $r$ in $\alpha^{2r}-1$.
A period must be a multiple of $M$ and the remaining period must be even at precision $d-j$.
The difference at $2h$ has valuation $1+v(h)+v(l+h)$, with minimum $1+v(h)$ when $5\nmid l+h$.
At $l=-h$ the difference is zero and its valuation is infinite.
This yields $T=2\cdot5^{d-1}$.
For $h=5^{d-j-1}$ both $h$ and $2l+h$ are odd, so the sum at shift $h$ has valuation at least $1+v(h)$.
The centered lift is therefore antiperiodic at $T/2$, annihilating the entire pure five-power grid.
The exceptional fraction in either mean is $1/M$ because two is invertible modulo $M$.
At $u=10M$ the factor $(\alpha^{10}-1)^2$ has valuation three, giving exactly $\ell=j+3$ and $R=K/5$.
The module and phase arguments apply on the multiples of $M$ using this depth.

### Spectrum and prescribed residues

The cyclic inverse column and the rank-one determinant expansion give $c_\delta H+i\sum_{j=1}^T r_jX^j/D$ with $r_T=2g$.
The logarithmic measure includes $\log|c_\delta|$ and counts algebraic multiplicities.
For the deformation in C992 v1 the initial radial velocity of the zero at $\xi$ is $\delta b_\xi/(1+\delta^2)$.
The quotient by $H$ has imaginary part $\delta$ on the regular circle and extends with that imaginary part at zero weights.
Those zeros stay simple, the other grid points cease to be zeros for positive deformation parameter, and the leading and constant coefficients never vanish.
Continuity through collisions and reciprocation give exactly $k$ exterior eigenvalues.
This proves (10) for even real sequences with the prescribed initial value independently of trace congruences.

Expanding $W/\varphi(W)=\prod_{p\mid W}(1-1/p)^{-1}$ includes every $1/n$ for $n\equiv1\bmod10$ up to the largest chosen prime.
These partial sums diverge, so $\varphi(W)/W\to0$.
Also $\Lambda\equiv1\bmod W$, $5\nmid N$ and $N\asymp d^6$.
The symmetric smoothing factor has total coefficient sum one and radius $J$, giving the plateau on $[-J,J]$ and support within $[-3J,3J]$ after convolution.
Reduction of $s_\varepsilon/\Lambda$ at each $p\mid W$ distinguishes the two signs since $p$ is odd and $qW/p$ is a unit there.
The centers are nonzero and separated cyclically by at least $\Lambda$ modulo $N$.
This proves disjointness and avoidance of zero.
The common rounding rule, the even number of signs and the adjustment at zero preserve symmetry.
At most one translated entry contributes, with absolute value at most $(D-5)/2$ before adding $d$.
The resulting interval has width $D-5$, giving injectivity modulo $D$, and every entry differs from its centered residue by a multiple of $D$ of modulus less than $2D$.

Each $p\mid W$ occurs exactly once in $T$, so the signed translation product in (12) is nonzero exactly when all these primes divide the order.
At each test root the adjusted sum is affine in $t$ with slope one.
There are $d$ tests and $d+1$ choices, and rational coefficients extend simultaneous nonvanishing to all primitive roots of the selected orders by cyclotomic irreducibility.
The primitive order $T$ forces least period $T$, also modulo $D$ by injectivity.
The distinct orders give $S\ge\varphi(N)q$.
With $m'=\gcd(m,T)$ there is only the possible point one when $W\nmid m'$.
Otherwise the primitive $W$-component occupies fraction $\varphi(W)/W$ since $\gcd(W,m'/W)=1$.
The bound $1/S+\varphi(W)/W$ is uniform over all $m$, proving (13).

On $1\le |b|\le J$ the values $Df_j$ are integers and the changed central entry is absent.
The distinct classes have fraction $2^{2l}2J/N$, whose product with $d$ exceeds one already at $l=2$.
The quadratic mixed difference modulo $D$ is $2\sigma_\varepsilon5^{2s+1}p_1p_2$.
This suffices for both character cases with $R_*=q/5^{2s}\mid K$, and centering after adding $d/D$ preserves the cubic identity.
Since $R_*\gg D/d^2$, the signed bounds follow.
The progressions starting at $0,\ldots,d$ have the constant value $d$ because $\Lambda-3J>d$, so they fail the block property of actual traces.
A monic degree-$d$ recurrence would propagate the $d$ zero first differences forward and periodicity would force a constant sequence, contradicting least period $T$.

### Circle estimate and the integral pencil

The offsets $b_\varepsilon+b$ stay in $[0,N-1]$.
Only the block index wraps modulo $q$, so the polynomial factorization with $f_{j-l_\varepsilon}$ holds on the whole circle.
The baseline, rounding and single adjustment per coefficient cost at most $(2d+1)/D$.
Orthogonality and $T\ll d^6D$ give an $L^2$ error $O(d^4/\sqrt D)$.
Outside $|\theta|<d^{-3/2}$ the decay $\exp(-d^2/\pi^2)$ dominates $2^{2l}q(4J+1)$ since $2^{2l}\le W$.
Inside, the logarithm is $O_\eta(d)$ on an arc of length $2d^{-3/2}$.
For fixed $\eta$ the substitution error in the integral is bounded by the $L^2$ error divided by $\eta$.

The identity $Y=gH-D\mathcal F$ gives the sign $\delta-g/D$ in the quotient.
The three displayed factors majorize its modulus on both sides of $|H|=\eta$.
The constants of $S_\delta$ and $H$ are nonzero and the logarithmic singularities on the circle are integrable.
Power invariance reduces the last integral to the single zero of $1-X$, where the linear sine bound gives at most $\eta/2$ with probability arclength.
Taking $d$ to infinity first gives $\limsup\mathcal E_\delta\le\eta/2$ for every fixed $\eta>0$ below one.
This proves vanishing total expansion for the prescribed residues and leaves the product $k\log^+\rho(V)$ uncontrolled.

For actual traces, the formal logarithmic derivative and the final coefficient $r_T=d$ give $L/A=\sum_{n\ge1}(r_n-t_n)X^n/D$.
Congruence gives integral $L$, and conversely $A(0)=1$ makes integral $L$ imply all those congruences.
They would force $P(E)r=0$ modulo $D$ everywhere by periodicity, excluding the prescribed residues.
At an active $\xi$ one has $P(\xi)\ne0$ and $L(\xi)=Tb_\xi P(\xi)$, giving the lower bound for $|B_\pm(\xi)|/|P(\xi)|$.
The pole is simple after cancellation, so the logarithmic derivative has principal part $-1/(X-\xi)$.
Multiplying by $(1-X^m)X$ gives $m$ at $\xi^m=1$ independently of the size of the sample.

The common divisor has only simple torsion roots and unit endpoints after normalization.
Division preserves Gaussian integrality and constant one, leaves $P$ in the first entry and costs zero measure.
The relation $2A=B_++B_-$ survives with distinct lines since $L$ is nonzero at every root of $P$ and $L(0)=0$.
Both embeddings give the same positive sum $\mu+2m(B_+)$ and the coefficients have relative degree one over the cyclotomic field.
This checks the positive alternative in C978 v8 used by C992 v1.
For the upper bound in v1 the reflected kernel has positive real part in the disk and $\operatorname{Im}(W/P)=-g\operatorname{Im}K$ in the notation of that section.
The boundary factor is at most $|1+gK/(D\delta)|$ by Cauchy–Schwarz and $\operatorname{Re}K\ge0$.
Its logarithmic majorant has mean $\log(1+g/(D\delta))$ by centered Jensen, since the rational function has no open-disk zeros or poles and $K(0)=1$.

With $\delta=\sqrt{g/D}$, both $g/(D\delta)=\delta$ and $\log|c_\delta|$ tend to zero.
Substitution gives $\epsilon_1\le 3\mu+2\mathcal E_\delta+o(1)$ on shrinking records.
Thus $\mathcal E_\delta\ge\epsilon_1/2-o(1)$ there, and a vanishing upper bound along a subsequence of every hypothetical shrinking record sequence would yield a contradiction.
The count in (1) makes $\log^+\rho(V)=o(d^2 5^{-d/3})$ necessary for the stronger product test.
If $\mathcal E_\delta=o(\log(1/\mu))$, the upper bound gives $m(B_+)=o(\log(1/\mu))$.
In C992 v5 the support size called $N$ equals $S$ here, and $d\log5$ eventually exceeds any fixed multiple of $\log^2(2d)$.
Hence (3) there gives (13) on every grid.
The model proves compatibility of these numerical restrictions with small expansion.
The argument supplies no upper bound tending to zero for $\mathcal E_\delta$ on the actual traces.

### Evidence and limits

I checked the selected decisions and review coverage of the fixed input versions at the uses below.
With LF endings and one final newline before assessment history, the mathematical bodies of C992 v1, v4 and v5 and C933 v35 match the digests in R2829, R2833, R2834 and R1890 respectively.
I compared the earlier irreducible-reduction calculation with R1464 at its stated scope.
The C978 v8 body matches R2671, and its condition on C978 v7 is covered by the subsequent selection of R2670 for the same digest.
I used these established results at their checked interfaces without repeating their full upstream proofs.

I found the local source evidence sufficient for the cited uses.
I accepted the recorded measure and transform conventions, cyclotomic irreducibility over the rationals and centered Jensen with boundary zeros.
The latter uses the centered formula and proof recorded in Hay59 U001, which clarify the defective electronic theorem display.
I checked the strict reciprocity threshold, finite-field Frobenius, primitive products and determinant attribution where they enter the earlier arguments.
I did not inspect the original publications anew or conduct a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0992_v6.md#origin) | I checked the earlier three-choice test, moment estimate and scope of the comparison at irreducible reduction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v6.md#statement) | I checked the hypotheses, least period, lifts, Fourier normalization, all quantifiers in (1)–(4) and the scope of both examples. |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G0992_v6.md#depth) | I checked the module, quotient identity, both closest-root cases, derivative averaging, constants in (3) and density of good classes. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_G0992_v6.md#differences) | I checked the integral operators, (6), negative starting indices, divisibility of the period and the slope count for both parities. |
| [Finding](#finding) | [Correlation](../../claims/Yin_C_G0992_v6.md#phase) | I checked every nonzero harmonic, translation, character, support, coefficient size and (7). |
| [Finding](#finding) | [Cubic estimate](../../claims/Yin_C_G0992_v6.md#cubic) | I checked the signs, four integrals, grid error, cyclic differences, (8) and the sixth-root exponent. |
| [Finding](#finding) | [Simultaneous samples](../../claims/Yin_C_G0992_v6.md#signs) | I checked both restrictions, (9), the deletion threshold and separation of the five-primary components. |
| [Finding](#finding) | [Sparse traces](../../claims/Yin_C_G0992_v6.md#sparse) | I checked the norm, all power degrees, fixed measure, valuations, least period, antiperiod, phase means and depth. |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_G0992_v6.md#expansion) | I checked (10) for even real sequences, the scalar, direction of motion, fixed zeros and multiplicities. |
| [Finding](#finding) | [Prescribed residues](../../claims/Yin_C_G0992_v6.md#model) | I checked growth, the plateau, rounding, symmetry, disjoint translates, range and admissibility in (11). |
| [Finding](#finding) | [Surviving orders](../../claims/Yin_C_G0992_v6.md#orders) | I checked (12), the simultaneous choice, primitive orbits, both least periods and (13) for arbitrary grids. |
| [Finding](#finding) | [Translated progressions](../../claims/Yin_C_G0992_v6.md#slices) | I checked the fraction, mixed differences, centering, signed bounds and failure of the required recurrence. |
| [Finding](#finding) | [Expansion of the model](../../claims/Yin_C_G0992_v6.md#circle) | I checked the polynomial identity, coefficient errors, arc estimates, division by the grid factor and order of limits. |
| [Finding](#finding) | [Integral pencil](../../claims/Yin_C_G0992_v6.md#limits) | I checked integrality in both directions, sample values, simple poles, the radius condition and both implications for shrinking records. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the context of the pencil question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted alternatives with the intermediate conclusion. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), strict decrease, reciprocity, degree growth and the norm descent for every power. |
| [Finding](#finding) | [C147 v190 variation](../../claims/Yin_C_G0147_v190.md#variation) | I compared the autocorrelation method under irreducible reduction with the new module calculation. |
| [Finding](#finding) | [C992 v1 statement](../../claims/Yin_C_G0992_v1.md#statement) | I checked the lift conventions, rescaling of the weights and hypotheses of (3)–(6). |
| [Finding](#finding) | [C992 v1 trace series](../../claims/Yin_C_G0992_v1.md#period) | I checked the coefficient at the end of the period and the identity before imposing congruence. |
| [Finding](#finding) | [C992 v1 division](../../claims/Yin_C_G0992_v1.md#division) | I checked the common divisor, Gaussian integral normalization, surviving poles and three-line hypotheses. |
| [Finding](#finding) | [C992 v1 circle bound](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel, real ratios after multiplication by the imaginary unit and the logarithmic error in (5). |
| [Finding](#finding) | [C992 v1 determinant](../../claims/Yin_C_G0992_v1.md#matrix) | I checked the rank-one sign, final entry and cost of the scalar. |
| [Finding](#finding) | [C992 v1 crossings](../../claims/Yin_C_G0992_v1.md#crossings) | I checked (11), the radial derivative, simple fixed roots and reciprocation through collisions. |
| [Finding](#finding) | [C992 v1 moments](../../claims/Yin_C_G0992_v1.md#mass) | I checked the earlier dependence of the count on the measure as context only. |
| [Finding](#finding) | [C992 v1 test](../../claims/Yin_C_G0992_v1.md#limits) | I checked the quantifiers for the proposed sufficient estimate and its stronger product form. |
| [Finding](#finding) | [C992 v4 period bounds](../../claims/Yin_C_G0992_v4.md#statement) | I checked (3) for the least period at the stated exponential modulus and bounded measure. |
| [Finding](#finding) | [C992 v4 power sums](../../claims/Yin_C_G0992_v4.md#pencil) | I checked integrality and the invertible bilateral recurrence. |
| [Finding](#finding) | [C992 v4 primary factors](../../claims/Yin_C_G0992_v4.md#components) | I checked the projections, repeated roots, least common multiple and upper bound for the exponent of five. |
| [Finding](#finding) | [C992 v4 distances](../../claims/Yin_C_G0992_v4.md#contact) | I checked which steps of (10)–(13) require a trace period and both transfers at the shorter stride. |
| [Finding](#finding) | [C992 v4 discriminant](../../claims/Yin_C_G0992_v4.md#depth) | I checked squarefreeness, the derivative identity, valuation loss and the constants in (14). |
| [Finding](#finding) | [C992 v5 grid theorem](../../claims/Yin_C_G0992_v5.md#statement) | I checked (3) with the actual support size and modulus growth hypothesis. |
| [Finding](#finding) | [C992 v5 samples](../../claims/Yin_C_G0992_v5.md#reduction) | I checked the simple-pole value after cancellation on an arbitrary grid. |
| [Finding](#finding) | [C992 v5 large moduli](../../claims/Yin_C_G0992_v5.md#periods) | I checked the subsequence argument and the comparison of the two denominators in (2) and (3). |
| [Finding](#finding) | [Three-line theorem](../../claims/Yin_C_G0978_v8.md#statement) | I checked normalization, the maximum over embeddings, relative degree one and the positive alternative used in C992 v1. |
| [Finding](#finding) | [Extraction decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | I checked the later selection supporting the condition in R2671. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | I checked the scope of the earlier irreducible-reduction phase calculation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the record reduction and the all-power degree assertion. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked coverage of the integral pencil, circle estimate, determinant, signs and conditional test. |
| [Finding](#finding) | [R2833](Yin_R_G2833_v1.md#finding) | I checked coverage of the trace components, both distance cases and discriminant bounds. |
| [Finding](#finding) | [R2834](Yin_R_G2834_v1.md#finding) | I checked coverage of the changed sampling grid, pole identity and large-modulus condition. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the reviewed three-line statement and the stated condition on the extraction. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked the identity and coverage of the extraction used in R2671. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, §1, pp. 1–2 for probability arclength, natural logarithms, leading coefficient and multiplicities. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked arXiv v5, §1, pp. 1–2 for averaging on the group and summation on the dual. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded first proof of Theorem 5.10, Kea Books edition, pp. 83–84 for all the positive orders used in (12). |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4 for nonzero center values and boundary zeros. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pp. 169–175 and the endpoint qualification. |
| [Finding](#finding) | [Hun74 Frobenius](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked the recorded statement of Lemma 5.5 and Proposition 5.10 over the prime field for the component decomposition. |
| [Finding](#finding) | [Hun74 primitive factors](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 over the integers for the normalized common divisor. |
| [Finding](#finding) | [KS20 determinant](../literature/KS20/readme.md#rank-one) | I checked the attribution on page 4 of the preprint and the separate column expansion in C992 v1. |
