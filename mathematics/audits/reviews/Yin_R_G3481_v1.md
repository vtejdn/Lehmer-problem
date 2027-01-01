---
author: Yin
---

# Individual denominators and the cost of a long recurrence in C1039 v12

## Finding

At 2027-01-01T22:30 UTC I found **no mathematical gap** in the statement and complete intermediate proof of [C1039 v12](../../claims/Yin_C_G1039_v12.md#statement), including (2) through (6).
The SHA-256 of the entire working file was `4D8F63E94C833A7455A721DF39C7C19249E8F9B1F6561C90CAE0C6801A77C0DE`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment identified the adoption of v10 and mentioned the clarification at the center.
I formed my initial findings from the candidate and the relevant mathematical sections of its fixed inputs with assessment histories withheld.
I then compared the applicable decisions, earlier findings and local source inspections with the arguments used here.
I drew no conclusion about Task completion.

### The restrictions on a list

The measure is the natural logarithm of the full multiplicative measure, including the leading scalar and multiplicities.
Removing a power of the variable preserves the integral, and the centered Jensen corrections cancel exactly the negative logarithms of the remaining root moduli.
For the list, the monic product of $P$ and $X^M-1$ gives a forward recurrence from index zero even for an occupied zero node, with $0^0=1$.
Thus rationality of the moments gives a common denominator for each finite list.
Allowing that integer to vary with the list is essential.

Monicity and $\mu>0$ give at least one exterior root.
The backward block ending at $N$ uses the powers $0,\ldots,b-1$ of the distinct inverses of those roots, so the inverse matrix bounds the scaled weights $\gamma_i$ independently of the torsion set.
This uses the calculation of v10 one index earlier, and a zero node affects only the bounded closed disk part.
The identity $\bigl|w-|w|\bigr|^2=2|w|(|w|-\Re w)$ and $\Re a_0=1$ give the claimed variation error.
If all scaled weights vanished in the limit on a subsequence, the closed disk mass and its modulus-weighted $N$-th moment would both tend to one.
The weighted sum of $|1-y^N|^2$ would tend to zero by $|y|\le1$.
Cauchy–Schwarz then makes the closed disk moments at $1$ and $N+1$ differ by $o(1)$, contradicting $a_1=0$ and $c\ne0$.
Hence $\max_i|\gamma_i|$ has positive lower limit.
The forward Vandermonde block starting at $N+J$ has exterior maximum at least $\min_i|x_i|^J\max_i|\gamma_i|$ divided by a fixed inverse norm.
Choose a fixed $J$ making this exceed three.
Eventually the closed disk contributes less than two in modulus and $J+b-1<N$.

### Counting the nonzero terms

After zero weights are removed, the germ $Q_*/D_*$ has constant one and first positive term $z^N$.
This gives a polynomial $R_*$ with constant one and the expansion (7), since the reciprocal germ has no positive powers below $N$.
An occupied zero node contributes the constant factor one to $D_*$.
At every zero of $D_*$ the unique surviving summand of $Q_*$ is nonzero, and $Q_*,R_*$ have no common zero.

I checked the extension of v8 directly.
With its idempotent $E=uv^*$ and diagonal $X$, the rank-one determinant factor is $1-(Y-1)(Q_*/D_*-1)$, using $I-zX$ invertible near zero.
Multiplying by $D_*$ gives $Q_*-Yz^N R_*$ without inverting $X$.
For $V>1$ the two exceptional singular values of $I-E+YE$ are $r,r^{-1}$ with $r\ge1$ and $r-r^{-1}=|Y-1|\sqrt{V^2-1}$ by the trace and determinant of its squared modulus.
At $V=1$ the weights are positive after zeros are discarded, and the factor is unitary.
On the exterior degree counting expanding eigenvalues, triangularization and submultiplicativity bound their product in modulus by $e^\mu r$, taking $r=1$ in the unitary case.
The singular products allow zero entries, the empty product is one, and only the occupied distinct exterior nodes can charge the first factor.
For each phase the mean logarithm is therefore between zero and $\mu+\log r$.
Subtracting the logarithm from a fixed upper bound on the two circles gives a nonnegative measurable function of finite integral by Tonelli.
In the reverse order the linear phase mean is $\log\max(|Q_*|,|R_*|)$ even if one of the values vanishes.
This proves $0\le J_*\le L$ with the stated angular cost.

The boundary log maximum is continuous by coprimality.
Exponentiating its analytic Poisson integral gives a nonvanishing common denominator with value $e^{J_*}$ at zero and log modulus equal to the Poisson extension.
Uniform radial convergence of that extension and the maximum principle give both disk bounds, including when a polynomial vanishes on the circle.
Averaging a bounded disk function over the $j$-th roots of unity and applying Schwarz at zero after a disk automorphism in the variable $z^j$ gives the coefficient bound $1-e^{-2J_*}$, with the constant case immediate.
Integrating on increasing radii gives the same bound on the sum of squared moduli of the positive-index coefficients of $A$.

The distinct differences $j_k-j_i$ use each coefficient of $A$ of positive index at most once in the convolution for $u_k$.
The two coefficient terms cost at most $2e^{J_*}(1-e^{-2J_*})=4\sinh J_*$ and the remaining sum costs at most $\sqrt{e^{2J_*}-1}\sqrt{S_{k-1}}$.
The cross term is bounded by $\delta^2/\eta+\eta\beta^2 S_{k-1}$.
Summing the resulting geometric recursion and substituting back gives $|u_k|\le U\rho^{k-1}$.
Writing $T=\log(1/\mu)$, the allowed range of $L$ gives $U=4\mu\sqrt{1+T}(1+O(\mu))$ and $\log\rho=\mu(1+1/T)+O(\mu^2)$ uniformly.
Thus $a=\log(1/U)\sim T$ and $b_0=\log\rho\sim\mu$.
For $n=\lceil a/b_0\rceil$ the strict inequality $(n-1)b_0<a$ holds also at integral $a/b_0$.
The large observation forces more than $n$ nonzero terms.
Each of the first $n$ has modulus below one and reduced denominator at least its reciprocal modulus.
The sum of their log denominators is at least $na-n(n-1)b_0/2\ge na/2\ge a^2/(2b_0)$.
These errors depend only on $\mu$ once $L\le\mu+\mu^2$.
Failure of simultaneous thresholds for fixed $P,c$ would give violating lists with $N\ge l$ and $V\le1+1/l$ for every $l$, contradicting the sequence argument.

### The fixed window and the quantitative obstruction

From here $P=D$ is irreducible and reciprocal, with simple nonzero roots and no torsion root since $\mu>0$.
In the convolution at $N+k$, every original contribution contains $D(1/x)=0$.
The remaining terms have the phase $z^{-N-k}$ at $z=\zeta^{-1}$ and are bounded in sum by $V\|D\|_\infty$ in modulus.
For negative indices in its domain the convolution vanishes exactly on $d-N<k<0$, since $h_{N,d-N}=D_da_0=1$.
At indices zero and one the values are $1,D_1+c$.

Poisson mass at $\bar y$ has moment $\bar y^j$ by the two geometric series, with a point mass for $|y|=1$.
The modulus-weighted sum over the closed disk dominates $\sigma_N$, has mass tending to one and has each fixed positive moment tending to zero by the low moments, the variation error and exponential exterior decay.
Conjugation handles the negative moments.
The normalized kernels in (10) have unit mass and vanishing mass outside each fixed neighborhood of one, which proves uniform approximation of continuous functions by their averages.
This gives (9) for nonnegative tests.

For each fixed Laurent polynomial the factor $z^{-N}$ drops out of the absolute bound, and (9) applies to $|DT|$.
A diagonal limit therefore satisfies (11) also for tests with negative indices.
Using the conjugate coefficient test there gives $\sum_{k=0}^l|h_k|^2\le\|D\|_2(\sum_{k=0}^l|h_k|^2)^{1/2}$ by orthogonality.
For finite support, testing with translated Fejér kernels gives $|H|\le|D|$ pointwise on the circle, including the zeros of $D$.
If $D$ divided $H$, continuity would bound the quotient there by one, although its constant and linear coefficients alone have squared sum $1+|c|^2$.

Failure of a uniform window for a fixed $Q$ would give arbitrarily long windows with $N\to\infty$ and $V\to1$ by diagonal selection.
Every fixed nonnegative coefficient of the convolution then eventually lies in the same closed lattice with spacing $1/(q\operatorname{lcm}(1,\ldots,Q))$, where $q=\operatorname{den}(c)$.
The square sum bound forces finite support of the limit, and the lattice makes it rational.
One neutral zero forces divisibility by irreducibility, proving (3).

For the long recurrence every limit of the first $K+1$ coefficients extends by zeros and obeys (12).
Remainders modulo $D$ depend continuously on these coefficients, so infinitely many divisible $H_N$ would yield a divisible limit.
For each neutral $\lambda$, every power of two $m$ in $[\sqrt{R_N},R_N]$ eventually exceeds $K$ and tests only $|k|<m$.
This avoids $d-N$ and keeps every $k>K$ in the zero interval.
The coefficient of $z^{-k}$ in the translated kernel is $(1-k/m)\lambda^k$ for $0\le k\le K$.
The loss after summation is $O_{P,K}(\sum_m1/m)=O_{P,K}(R_N^{-1/2})$ by boundedness of the coefficients.
For $u=|z-\lambda|>0$, summing $\min(mu,4/(mu))$ on the two sides of $mu=1$ bounds $|D|T_N$ uniformly, with value zero at $\lambda$.
It tends uniformly to zero away from any fixed arc about $\lambda$.
A continuous majorant of that arc in (9) gives arbitrarily small limiting mass as the arc shrinks.
This justifies (13) with a vanishing right side even though the test varies.
There are $(\log R_N)/(2\log 2)+O(1)$ terms, giving (14) at every neutral root.

The prescribed prefix supplies all indices below $N$ needed to make $B_NH_N$ integral.
Multiplication on the free module $\mathbb Z[z]/(D)$ has integer determinant, equal over $\mathbb C$ to the product of the evaluations by the invertible evaluation matrix.
Irreducibility and eventual nondivisibility exclude zero at every root.
The $d-s$ remaining values of $H_N$ are bounded for fixed $P,K$.
Thus $(\log R_N)^s/B_N^d\le(\log R_N)^s\prod_{D(\lambda)=0}|H_N(\lambda)|=o(1)$, proving the divergence in (4).

### The target and the exact recovery of the moments

Conjugation makes $C$ real and reflection replaces each exterior factor by one of modulus $|1-xz|/|x|$ on the circle.
The product $A_*$ has linear coefficient $D_1+C$.
The disk function of v10 divided by its value $E^{-1}$ at zero has derivative $c-C$ and the strict squared modulus margin $(E^2-1)(1-t^2)$ after clearing its denominator.
At $c=C$ this function and every Taylor truncation equal one.
For $|t|<1$ uniform truncation through at least the linear term preserves a strict margin, and the neutral factors cancel in $f=H/D$.
For $s=0$ the positive minimum of $|D|$ permits rounding the higher coefficients while retaining half the margin for every prime.
The sign choice for $1/q$ works even at $C=0$ or $|C|=2\sinh\mu$ by superadditivity of $\sinh$ and the strict upper bound on $1/q$.

For $\|f\|_\infty\le a<1$ the infinite Poisson expression is at least $(1-a)/(1+a)$, and truncating after $m$ loses at most $2a^{m+1}/(1-a)$.
The margin permits one $m$ depending on $P,c$ alone.
Geometric expansions on the two sides of the circle give exponentially summable Laurent coefficients with a suitable exponential weight, preserved under products.
Real coefficients follow by conjugation symmetry.
Finite truncation and rounding in $\mathbb Z[1/p]$ preserve positivity in (15) with a fixed common exponent $e_{\rm grid}$.

Nontorsion gives a positive minimum of $|1-\lambda^i|$ over all neutral roots and $1\le i\le s$ when $s>0$.
Two excluded grid sizes for one $\lambda$ would give $|1-\lambda^i|<2\kappa_P$ for a difference $1\le i\le s$.
Thus the $s+1$ choices suffice for all $N$, with $|z-\lambda|\ge\kappa_P/M$ by factoring the difference of powers.
When $s=0$ the first size suffices.
Uniform Laurent approximation for fixed $j$ leaves the nonconstant $y$ frequencies at $\pm\ell N+O(1)$, strictly away from multiples of $M$ eventually.
The positive grid for $W$ has mass tending to one and the required limiting low moments.
The change to $W_N$ costs at most twice the mean error in (17) in total variation.
Solving on the original roots for orders zero through $d-1$ gives exact initial moments and correction weights $o(1)$ by the fixed inverse matrix.

For $n\ge d$ the original weights disappear from the recurrence.
Because the coefficients are real and $D(1/z)=z^{-d}D(z)$, clearing the conjugate term gives exactly $z^{d-N}F_N(1/z)$ in (18).
Every Laurent coefficient belongs to $B_N^{-1}\mathbb Z$, since $q\mid B_N$ and $e_N\ge e_{\rm grid}$.
The uniform grid mean selects the sum over the residue class of $n$ modulo $M$ with no leftover factor $1/M$.
The initial $d$ values are integers and $D_0=1$, so induction proves exact rationality and the same clearing integer at every order, including beyond the interval with no aliasing.

Up to $N+\lfloor N/2\rfloor$ the possible exponent differences are bounded by $(m+5/2)N<M$ eventually.
The reflected term lies below zero, and the other harmonics lie beyond the interval on either side.
At $n=d$ the term $D_da_0$ accounts for the entire right side $D_d$, and induction gives zeros through $N-1$.
The next block reads off $F_N$, giving (19), $a_N=1$ and $a_{N+1}=c$.

The $d+M$ distinct nodes give a unique solution in the splitting field from the first $d+M$ rational moments.
Every embedding over $\mathbb Q$ acts there by an automorphism and permutes the paired nodes and weights by uniqueness.
The exterior subset need only be preserved by complex conjugation in the analytic construction.
The orbit of any original root under the full group consists of all roots of $P$.
The positive lower bound for $\max_i|\gamma_i|$ therefore implies nonvanishing at every original root eventually.
This argument permits signed grid weights and complex original weights and imposes no positivity condition at the embeddings.

### Simultaneous returns and changes of scale

With $s=0$ the rounded polynomial $H$ and the maximum of the two fixed exponents give (17) exactly.
For $s>0$ the prescribed integer exponent gives $B_N\ge4^r$ even if $p$ divides $q$.
Rounding $H$ costs $O_{P,c}(1/B_N)$ and preserves its first two coefficients.
Taking $l=O_{P,c}(r+1)$ for the Laurent approximation and rounding all $2l+1$ coefficients of $T$ costs $O_{P,c}((r+1)4^{-r})$ including truncation.
Two of the $Q_i^s+1$ multiples of the vector of angles of the neutral roots raised to $K_0$ lie in the same box, with positive index difference at most $Q_i^s$.
Multiplication of that difference by $K_0=l+2$ gives the required $k_i$ simultaneously for all neutral roots, with no restriction on repetitions between scales.
The polynomial $1-U_N$ starts at degree at least $K_0$, so $(1-U_N)DT$ starts at degree at least two.
The formula $U_NH_0+(1-U_N)DT$ keeps the first two coefficients and a single clearing integer because $D,U_N$ are integral.
The bound $t_{i+1}\le t_i/2$ gives $r=O(1+\log\log N)$, hence $r K_0\lceil\log N\rceil^s=o(N)$ and the degree requirement follows.

Simplicity bounds $1/|D|$ by a constant times one plus the sum of the inverse distances to the neutral roots.
At distance in $[v,2v]$ from any such root, counting $O(1+Mv)$ grid points costs $O(1+1/(Mv))$ in the mean inverse distance.
For $v\ge\kappa_P/M$ this is bounded uniformly.
The thresholds start in order since $K_0Q_1^{s+1}=o(N)$ and the $Q_i$ decrease weakly.
On the $i$-th interval, $k_i u\le1/Q_i$ and the return error is at most $2\pi/Q_i$.
Including the other factors gives a bound of order $2^r/Q_i$ for $|U_N|$.
The first logarithmic length is $O_{P,c}(t_1)$, and each later one is $(s+1)\log(Q_{i-1}/Q_i)=O_P(t_i)$ since $\log\lceil t_{i-1}\rceil\le t_i+1$.
Thus even with the additive one in the interval estimate each interval costs $O_{P,c}(2^r)$.
The outer region costs $O_{P,c}(2^r(1+\log(r+1)))$ since $2\le t_r<e^2$ gives $Q_r\le8$.
This proves (20) for every large $N$, including a transition where a new last logarithm equals two.
The error identity then costs $O_{P,c}((r+1)2^{-r})$ in mean.
Since $r+1=\log^*N$ eventually, the nondecreasing exponents in (5) work along all integers.

### Lattice rounding and the matching interval

For the separate construction (6), the tail infimum increases weakly to infinity even for oscillating $\omega$.
Eventually the least allowed exponent exceeds $e_{\rm grid}$, so $\omega_0(N)L^{s/d}\le B_N<p\,\omega_0(N)L^{s/d}$ with $L=\log N$.
Here $K=\max(d+1,\deg H)$ is fixed independently of $p,\omega$.

Evaluation of the block of degrees $2$ through $d+1$ is invertible over the reals because division by $z^2$ leaves degree below $d$ and the omitted conjugate values are determined.
For nonzero integer coefficients the same division and irreducibility exclude vanishing at any root.
The product of absolute values over all $d$ embeddings of the field generated by one root is at least one by the integral determinant already checked.
Each nonreal pair contributes two real coordinates to the covolume and two equal moduli to the product.
Scaling the neutral coordinates multiplies both the covolume and the product by $L^s$.
Each scaled modulus is bounded by the Euclidean vector norm, so every nonzero vector has norm at least $L^{s/d}$.

The Euclidean unit ball is a full-dimensional symmetric convex body containing the cube of side $2/\sqrt d$.
Minkowski's upper product bound gives $\prod_i\lambda_i\le d^{d/2}L^s|\det V_0|$ for the successive minima of this full-rank lattice.
Dividing by the first $d-1$ lower bounds gives $\lambda_d=O_P(L^{s/d})$.
The $d$ independent vectors suffice for real coordinates, since rounding these coordinates lands in their integer span inside the lattice and costs at most half the sum of their lengths.

With $E_0$ equal to the rounded higher terms minus their original values, subtraction of the target from the lattice point gives
$$
S_LV_0 n-B_NS_L(V_0 b-v(E_0))=B_NS_Lv(F_N-H).
$$
This checks the sign and includes an empty higher block or zero padding.
Undoing $S_L$ costs at most one in norm for large $N$.
The fixed inverse of $V_0$ and $v(E_0)=O_{P,c}(1/B_N)$ give coefficient errors $O_{P,c}(L^{s/d}/B_N)$, while the neutral value errors gain $1/L$.
On a small arc the polynomial difference varies from its central value by at most the coefficient bound times $O_{P,c}(|z-\lambda|)$ because the degree is fixed.
Dividing by $D$ cancels this distance for the variation term, and the central error pays only $O_P(1+\log M)$ by the grid estimate.
Away from these arcs $|D|$ has a positive minimum.
Since $\log M=L+O_{P,c}(1)$, the mean error is $O_{P,c}(1/\omega_0(N))$.
The coefficient support in (19) now gives the recurrence through $\lfloor N/2\rfloor$.
Here $R_N=\lfloor N/2\rfloor$ eventually, so (4) and (6) agree on the power of the logarithm and allow the stated arbitrarily slow divergence.
The return construction in (5) has no such fixed degree restriction.

### Inputs and scope

I checked the mathematical uses of the fixed sections listed below and compared them with the relevant decisions and review passages after my initial inspection.
The pre-assessment texts of v8 and v10 through their final prose newlines reproduce the corrected and clarified body hashes in their respective decisions.
The locator issue in [R3470](Yin_R_G3470_v1.md#finding) and [R3471](Yin_R_G3471_v1.md#finding) leaves the Tonelli proof available in v8.
I checked the disk and criterion uses against [R3476](Yin_R_G3476_v1.md#finding) and the constant case in [R3477](Yin_R_G3477_v1.md#finding) against the clarified v10 text.
I verified the exterior norm and common analytic denominator directly, independently of historical digest differences for C934 v9 and C147 v199.
The earlier reviews supply context for these interfaces only.

I used the cited local source inspections at their recorded editions and accepted the centered Jensen formula, Tonelli's theorem, the finite splitting field orbit statement and Minkowski's upper product inequality at statement scope.
The Hay59 centered formula and boundary argument address the defective electronic theorem display, and Tao11 Theorem 1.7.15 supplies both orders of nonnegative integration.
The height wording flagged in Den09 has no role.
The Wiener, Poisson, Fejér and resultant references identify the estimates or conventions calculated in the proof.
I did not reopen the external originals or independently audit their original proofs.

For the comparison with C933 v35, the coefficient bound at multiplicative measure at most two gives finite degree minima, and failure of a gap forces infinitely many strict decreases to zero.
Below $\log 2$ a minimizer at a strict decrease can be made monic, has no zero root and is irreducible by integral factorization and additivity.
I accept Smyth's recorded strict threshold on those minimizers once their multiplicative measure is below the real root greater than one of $X^3-X-1$.
The exclusions of zero and one hold, and the coefficient lemma endpoint noted in the source inspection does not enter this application.
This yields reciprocal records without requiring a neutral root.
The individual costs in (2) count repetitions, and (5) can use only the primes of $q$ and one chosen prime.
The chosen $q$ and the starting indices depend on the input.
The uniform denominator question of v10 remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1039_v12.md#origin) | I checked which comparisons with v8 and v10 enter the proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v12.md#statement) | I checked the normalization, finite recurrence, quantifiers, (1) through (6) and signed choice of the rational departure. |
| [Finding](#finding) | [Large observation](../../claims/Yin_C_G1039_v12.md#growth) | I checked both Vandermonde blocks and the contradiction if all exterior contributions vanish. |
| [Finding](#finding) | [Individual costs](../../claims/Yin_C_G1039_v12.md#count) | I checked (7), the zero node, the phase estimate, normalization, recursion, integer ceiling and uniform errors in (2). |
| [Finding](#finding) | [Limiting tests](../../claims/Yin_C_G1039_v12.md#limit) | I checked the convolution endpoints, positive domination, diagonal extraction and (8) through (12). |
| [Finding](#finding) | [Window and recurrence](../../claims/Yin_C_G1039_v12.md#window) | I checked the common lattice, both diagonal arguments, translated kernels, (13) and (14) and the nonzero integral determinant. |
| [Finding](#finding) | [Strict target](../../claims/Yin_C_G1039_v12.md#target) | I checked reflection, the center, strict truncation, rounding off the circle and the positive margin in (15). |
| [Finding](#finding) | [Grid and embeddings](../../claims/Yin_C_G1039_v12.md#grid) | I checked (16) through (19), low moment correction, variation, every residue class, exact denominators and the full Galois orbit. |
| [Finding](#finding) | [Simultaneous returns](../../claims/Yin_C_G1039_v12.md#returns) | I checked the case with no neutral root, the exponent, the boxes, cancellation of low powers and the degree estimate. |
| [Finding](#finding) | [Neutral arcs](../../claims/Yin_C_G1039_v12.md#scales) | I checked (20), grid counts, all changes of scale, the outer region and the mean error in (5). |
| [Finding](#finding) | [Long recurrence construction](../../claims/Yin_C_G1039_v12.md#rounding) | I checked the tail infimum, real evaluation lattice, minima, signed target, coefficient and value errors and the length and cost in (6). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1039_v12.md#limits) | I checked the comparison with degree records, the distinct costs being bounded and the restrictions on positivity and uniformity. |
| [Finding](#finding) | [C1039 v8 decision](../../claims/Yin_C_G1039_v8.md#decision-first-term-and-first-departure) | I checked the corrected body and the recorded scope of the projection estimate. |
| [Finding](#finding) | [C1039 v8 hypotheses](../../claims/Yin_C_G1039_v8.md#statement) | I checked the original nonzero node assumption and the variation cost at one embedding. |
| [Finding](#finding) | [C1039 v8 series](../../claims/Yin_C_G1039_v8.md#series) | I checked the generating function, coprimality and the order of the numerator at zero. |
| [Finding](#finding) | [C1039 v8 phase](../../claims/Yin_C_G1039_v8.md#phase) | I checked (8) and (9) with complex weights of sum one and the extra zero singular value. |
| [Finding](#finding) | [C1039 v8 normalization](../../claims/Yin_C_G1039_v8.md#coefficients) | I checked division by one analytic function and both normalized constant terms. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I checked the clarified body and the extent of the earlier disk and denominator conclusions. |
| [Finding](#finding) | [C1039 v10 hypotheses](../../claims/Yin_C_G1039_v10.md#statement) | I checked the limit convention, the interior realization and the single prescribed denominator. |
| [Finding](#finding) | [C1039 v10 exterior block](../../claims/Yin_C_G1039_v10.md#necessary) | I checked the backward estimate shifted from the last observation to the preceding one. |
| [Finding](#finding) | [C1039 v10 disk](../../claims/Yin_C_G1039_v10.md#disk) | I checked the parameter and the scaled rational function at all interior points. |
| [Finding](#finding) | [C1039 v10 center](../../claims/Yin_C_G1039_v10.md#rational) | I checked the constant case and the scope of the previous rational realization. |
| [Finding](#finding) | [C1039 v10 criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked the sign, strict rounding and the remaining uniformity requirement for all inputs. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | I checked the square Vandermonde identity attributed there to Kra99 (2.1) and its use on distinct complex nodes. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#slice) | I checked the simultaneous disk bounds and the coefficient estimate at each positive index for complex functions. |
| [Finding](#finding) | [C904 v282 decision](../../claims/Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | I checked the scope of the separate boundary logarithm verification recorded there. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the Poisson moments at a conjugated point and the point mass convention. |
| [Finding](#finding) | [C904 v148](../../claims/Yin_C_G0904_v148.md#dispersion) | I checked the box count for a simultaneous return with arbitrary angle relations. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the reduction to strict irreducible reciprocal degree records for the scope comparison. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | I checked the exterior norm calculation underlying the singular product bound. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#phase) | I checked the unitary case used for comparison in v8. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked common Poisson normalization in the presence of circle zeros. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#gap) | I checked only the rotation average giving the coefficient bound. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm convention in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient after removing monomials. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the application of the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [ABS17](../literature/ABS17/readme.md#edition) | I checked the attribution of Wiener's estimate at §2, (2.11), journal p. 159. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the unit disk kernel and mass convention on printed pp. 12–15. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the qualitative Fejér approximation in Exercise 26 of 6 April 2009. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic first argument in the resultant convention of arXiv v1, §2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Kea Books edition, Theorem 3.10 and Remark 3.14, pp. 44–46, for the splitting field of the full node set. |
| [Finding](#finding) | [Hen02 hypotheses](../literature/Hen02/Yin_U001.md#hen02-u001) | I checked full rank, symmetry, convexity and the covolume convention for the Euclidean ball. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 of math/0204158v1, p. 2, the successive lengths and the cube bound for the ball. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pp. 169–175 and the qualification on the coefficient lemma. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 for the records in C933 v35. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked preliminary Theorem 1.7.15 on pp. 200–201 for the nonnegative phase integral in v8. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product property of Lemma III.6.11 for the integral factor reduction. |
