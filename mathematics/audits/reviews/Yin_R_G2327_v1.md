---
author: Yin
---

# Independent review of the sparse support bound, Salem determinant and rounding of power weights

## Finding

At 2026-12-27T14:46 UTC I found no mathematical gap in the three results of [C917 v244](../../claims/Yin_C_G0917_v244.md#statement) under their stated hypotheses.
The support estimates (4) and (5), the family and formula (6), and the estimates (9) and (10) with their budget conclusions are supported.
This finding covers the entire working candidate at SHA-256 `D8B114BA207F3CEF9CDC63A745FA6FAA2AB1453AB08B1DC0A490DED11B823DAF`.
It makes no assessment selection or Task verdict.

I was the isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the proof.
I received the fixed file, digest, stated research question and requested checks.
I formed my initial findings from the candidate and the relevant mathematical sections of its local inputs with assessment histories withheld.
I then checked the applicable input decisions, review findings and source units.
I used no development dialogue, author defense or prior verdict on this candidate.

### Full powers and the two lengths

Reversing the full monic polynomial on the powers gives $F_j$ with constant coefficient one, even for a nonreciprocal $P$.
Symmetry gives integrality, and each original occurrence contributes $j\log^+|\beta|$ to the sum of interior depths.
Thus $m(F_j)=j\mu$ and $t_n(F_j)=t_{jn}(F_1)$ without any assumption about distinct powers.
The replacement $F_1=P$ uses reciprocity and constant coefficient one.

The coefficient map for squaring the roots is coordinatewise squaring plus twice an integral polynomial map, by reduction of the elementary symmetric functions modulo two.
The first application fixes the input modulo two and each subsequent application increases the congruence depth by at least one.
For $b=2^v$ this gives $F_{2b}\equiv F_b\bmod 2^{v+1}$ after reversal.
Division by $F_b$ gives $1+2bT$ with integral $T$ of zero constant term.
For $k\ge1$ the multiplier of $T^k$ is $2^k\prod_{i=0}^{k-1}(1-ib)/k!$, of valuation $k-v_2(k!)\ge1$ at two.
At every odd prime the recursion for the constant-one root divides by a unit.
This checks the orientation of the quotient and integrality for every dyadic level, including collisions.
The identities for $F_j$ hold for every positive integer exponent.
The proof of integrality for $Y_b$ and the separation $2a\le b$ in the two-level estimate use the specified dyadic levels.

For an exterior root of largest modulus the degree $e$ of its minimal polynomial lies in $[2,d]$ by the rational root test.
Voutier gives the lower bound on $e$ times its absolute logarithmic height.
Additivity and nonnegativity on the remaining integral factors give $\mu>2/\log^3(3d)$.
Together with $b\le Kh/(2\mu)$ this proves (11) even if $b$ grows faster than any power of $d$.

A strict decrease excludes a zero root and every proper factor of positive measure.
Below $\log 2$ the endpoints are units, and Smyth's strict threshold gives reciprocity eventually.
If $L_0=\mathbb Q(\alpha^n)$ were proper in $\mathbb Q(\alpha)$, all extensions of a given embedding of $L_0$ would have equal modulus on $\alpha$.
The relative norm $\gamma$ would then have total logarithmic measure $\mu/[L_0:\mathbb Q(\gamma)]>0$ at smaller degree, contradicting strict decrease.
These facts supply the hypotheses of C933 v186 (1).
At length $2d$ the next centered log ratio in C933 v181 is at most $G$, so (7) there gives the lower constant $1/512$ after even rounding of $(2/\mu)^{1/3}$.
At width $d$ the absolute discriminant is at least one, and C345 v989 (9) gives the upper bound $\log(2d)+(2-2/d)\mu$ after centering.

At the first dyadic crossing, $u\le b\mu<2u$ eventually, so $2u/K\le h<4u$ and at most $4K/3$ occurrences reach $3g/4$.
Since $b\to\infty$, (2) holds eventually.
Both $b$ and $G$ diverge and are $O_u(\log^3(3d))$.
Either prescribed length therefore enters $[1,d]$ and gives a support product at least of order $N/\log(2d)$, exceeding every fixed power of $\log(2d)$.

### Contour and truncation

For $k$ distinct points at depths at least $s/2$, the excluded radii in units of $r$ cost at most $k\eta/(2(k+1))$.
The reverse triangle inequality gives (13) on the remaining circle, and $2\eta\le s/4$ for large $d$.
The disk excludes zero and contains only points of depth at least $3s/4$.
For a shallower point with $u_y<s/2$, alignment maximizes the reciprocal factor and $v-u_y\ge s/4$.
Integrating the decreasing function $\coth$ over the interval of length $u_y$ in the logarithmic hyperbolic sine difference costs at most $u_y(1+8/s)$.
Each deep point costs at most $s+\log(8(k+1)/\eta)$.
Summation with $k\le2S/s\le2C_0d$ gives (14), including the cost $s$ from the radius $r$.

The positive sign of $T$ subtracts $e_j$ from the logarithmic sums, giving agreement modulo $z^N$ after exponentiation.
Inversion preserves this agreement for units and permits $p\ge q$ with the corresponding swap.
The $q$ successive gaps from zero to the appended $N$ sum to $N$.
Truncation strictly below the right endpoint $n$ leaves denominator degree $m$ and agreement modulo $z^n$.
After the possible swap, $p,q$ count terms below $N$ and the truncations below $n$ have counts $t\le p$ and $q_0\le q$.
Both truncated polynomials retain their constant term.
This includes the single gap for $q=1$ and the empty comparison at $N=1$.

The product of the Euler operators kills every surviving numerator monomial, and each factor preserves $(z^n)$.
The product rule in (15) differentiates all earlier rational factors, so $J_i$ is single valued with pole order at most $i$ at each distinct interior zero even before cancellation.
In particular $J_t=O(z^n)$.
The four possible full lists have total absolute weighted degree at most $4d$, and the corrections contribute at most $3Dd$.
Summing the depths of all occurrences before weighting gives $S\le6b\mu+2L\le3Kh+2L$.
Consequently (17) holds with $k=O(1)$.

### The bounds on the last derivative

Avoiding the moduli of at most $(4+2D)d$ roots removes $O_D(d^{-4})$ from a radial interval of length $d^{-2}$.
Cyclotomic roots stay on the unit circle regardless of their orders.
The remaining annulus gives $|R|\ll d^6+d^{E+1}$, using $|\partial T|\le d^{E+1}$.
With $B_*=\max_j|v_j|r^j\ge1$, the initial bound is $qB_*r^{-m}$.
Each Cauchy step costs at most $td^5$ for the Euler derivative, and multiplication by $R-\ell_i$ also costs only a fixed power of $d$.
After filling the removable singularities, $z^{-n}\mathcal B^tJ_t$ is holomorphic through the outer circle.
There $\rho^{-n}\le\exp(O(1/d))$, while on $\Gamma$ the restored factor costs at most $r^n e^{2n\eta}$.
Thus the net radial factor in (18) is $r^{n-m}$.

The center $x=\beta_0^{-2b}$ supplies at least one enclosed occurrence.
Every enclosed occurrence from $F_{2b}$ comes from a root counted in (2), even if several have the same image.
All other full lists have indices at most $b$ and depths at most $h/2$.
Cyclotomic roots are excluded, and zeros or poles from $A/C$ add the integer $l_A-l_C$ even at a collision.
Hence the fractional part of the exponent comes from $\sigma\xi l/b$ with $1\le l<b$.
In particular $|1-\omega|=2\sin(\pi l/b)\ge4/b$ for either sign.
Since $f_i=\mathcal F J_i$ with rational $J_i$, every intermediate derivative has this same multiplier and single-valued modulus on the contour.

The number of deep occurrences is bounded by $2(6b\mu+2L)/h$ and each has absolute exponent at most one.
The distance ratio for each is at most $1+16(k+1)$ by (13).
The other roots satisfy $|z/y|\le e^{-h/4}$, so their weighted logarithmic derivatives and the correction contribute $O((d+d^{E+1})\eta)$ to the variation.
This proves (20) uniformly for $h\ge h_0$.

Starting each circuit at a maximum of $|f_{i-1}|$ makes the endpoint difference of $z^{-\ell_i}f_{i-1}$ equal to its initial value times $\omega-1$.
The modulus ratio raised to $\ell_i$ stays bounded since $\ell_i\le d$ and $d\eta\le1$.
The length divided by the minimum modulus is at most $4\pi\eta/(1-2\eta)$, with the factor $r$ canceled.
Iteration therefore costs at most $(C_1 b)^t$.
For coefficient extraction the polynomial in $\partial$ projects onto $v_i z^i$ exactly.
Each of the $q_0-1$ steps on shrinking disks costs at most $(1+2\eta)q_0/\tau+d$ because the Euler factor cancels the scale $r$ and the index differences are nonzero integers.
The empty product uses the maximum modulus principle.
This recovers the same $B_*$ at cost $\exp(O(q\log(2d)))$ even for unrestricted coefficients.

Combining the two bounds and (11) gives $hN/q\le h(n-m)\ll p(h+\log(2d))$.
Bounded degrees are covered by $pq\ge1$ and $Nh/(h+\log(2d))\le d$.
Subtracting the comparisons at $b$ and $a$ cancels any common unit germ and leaves the approximant $U_b/U_a$.
The quotient of corrections satisfies (1) with $2D,2L$, and $2d^E\le d^{E+1}$.
This proves (5) with (2) imposed only at $b$.

### The Salem family and both ends of the Gram matrix

For the positive sign in C345 v682 the phase derivative is at most three, giving $d-1$ simple circle roots for $d\ge4$.
The real exterior root in $(3/2,2)$ tends to two by its equation.
Its unit norm forces the inverse into its orbit, and a quadratic orbit would have nonintegral trace strictly between two and three.
The torsion calculation leaves just $z-1$ at the specified even indices, so the remaining factor is exactly $P_d$.
For any Salem number, transitivity sends a hypothetical collision of two conjugates under the same positive power to one involving the unique exterior conjugate.
Their moduli would have to agree, which rules out the collision.
This proves degree preservation for every positive integer power.
For $P_d$ we have $g=\mu>\log(3/2)$ and exactly one exterior occurrence, giving (2) at every dyadic $b\ge2$.

The column differences use $z^jB$ for $0\le j\le d-2$.
The final degree is $2d-1$, and the largest lag $d-2$ is below the first cross lag $d-1$ of the two coefficient pairs.
Thus the Gram block has diagonal $10$, adjacent entries $-4$ and determinant $(8^d-2^d)/6$ by the stated recurrence.
The cross term at $j=0$ includes the coefficient at degree $d$ and equals $1+2+2=5$.
For $1\le j\le d-2$ only $-1+2=1$ remains, including at the last shift.
The boundary values $x_0=1$ and $x_d=0$ give precisely the first right side $5$ and last right side $1$.
The displayed solution gives $\sum_{i=1}^{d-1}x_i=(d-1)/2$ and $4x_1=3-3/(2^d-1)$.
Subtracting their sum from $d+1$ gives the factor in (6), and $G\to\log 8-2\log 2=\log 2$.
As a separate check, exact elimination on the original Gram matrices at $d=4,6,10,12$ gave $476,67600,626873600,51547995136$, respectively.

The correction has $H(1-2z)=\log 2$ since its modulus is at least one on the circle.
The quotient $B/(1-2z)$ gives the asserted agreement through degree $d-1$.
The resulting $t_j(P_d)=2^j-1$ gives the displayed fractional power through $j<N$ when $2b(N-1)<d$.
Here $h\ge4\log(3/2)$, so (5) forces $p_ap_b\gg d/\log^{B_0+1}(2d)$ for $N\ge d/\log^{B_0}(2d)$ and a common denominator.
This excludes two polylogarithmic numerators on that interval even with independent corrections.
The family itself has positive limiting measure.

### Isolating and rounding the weights

For a Salem input, inversion preserves the full list and $F_a$ is the monic minimal polynomial of $\lambda^a$.
It has degree $d$, measure $a\mu$ and a single simple interior zero $e^{-a\mu}$.
Different measures give coprimality with $P$ for every integer $a\ge2$.
Combining identical exponents leaves distinct interior points, so $\Delta=\sum_{a\in I}a\mu$ independently of the weights.
The weighted measure budget alone would allow tiny weights on deep points.

The signs in $Z$ give $\partial Z/Z=-\sum_{j\ge1}t_j(Z)z^j$ near zero, so adding the finite polynomial makes $R=O(z^N)$.
One Blaschke factor per distinct interior location removes the pole of every simple fraction there.
The absolute weighted degree is at most $(1+3D)d$ and $S\le\mu+\Delta+2L$ counts points before cancellation.
On the outer circle each canceled fraction has modulus at most $(1-\rho)^{-1}$, as does each term from a root on or outside the unit circle before weighting.
Applying the maximum modulus principle after dividing by $z^N$ gives (22).

Uniformly in $a$, $2\mu\le s=a\mu\le M$ and $s\gg\log^{-3}(3d)$.
Thus (13) puts $\Gamma$ inside $\rho=1-d^{-2}$ eventually, and the other listed Salem points, including $e^{-\mu}$, are at least $e^{-M}\mu>2\eta$ away from its center.
The auxiliary roots can be arbitrarily close.
The integral of $R(z)\,dz/z$ divided by $2\pi i$ equals $-\lambda_a+l_A-l_C$, counting all auxiliary multiplicities, with zero contribution from the polynomial.
Substituting (14) and $|z|^N\le e^{-Ns+2N\eta}$ into (22) gives $\max_\Gamma |R|\le\exp(-Ns+O_{D,M,L,E}((1+1/s)\log(2d)))$.
The integer $l_A-l_C$ thus witnesses (9) by the length estimate, with constants independent of $a$ and $\kappa$.

The lower bound on $N\mu$ is of order $d/\log^4(3d)$ for fixed $\kappa$, dominating the uniform $O(\log^4(3d))$ error and $\log(d(1+|I|))$ since $|I|\le M/(2\mu)$.
The total rounding error in the weights is $o(1)$.
Integrality then gives $\sum n_a\le\lfloor D\rfloor$, with degree and weighted measure increases bounded by $d$ and $M$ times that total error, respectively.
Dropping zero weights can only decrease the distinct depth.
For $j<N'$ the factor $d e^{ja\mu}$ leaves at least $\epsilon Na\mu\ge2\epsilon N\mu$ of decay, proving (10) after absorbing the prefactors.
An empty family gives zero change.
By (12), lengths comparable to $d/G$ satisfy the length condition in (8) for some fixed positive $\kappa$.
Using C933 v192 (4) after rounding still requires the shortened length to reach its integer cutoff for the enlarged bounds.
For the last germ of (3) the weight $1/b$ gives weighted measure $2\mu$ while the distinct Salem depth remains $2b\mu$.

### Source evidence and limits

I found the local source evidence sufficient at the interfaces below.
I used Den09 v1 for the total logarithm, Hay59 for the centered real formula including boundary zeros, Bel17 for primitive roots and degree, and Smy08 v2 for the Salem convention.
The height wording flagged in Den09 and the electronic display issue in Hay59 do not enter the calculation.
I accepted Voutier's Corollary 2 and Smyth's strict threshold at the recorded statement scope.
I checked the disk factor directly from the difference of squared moduli.
I used the recorded prime estimate at modulus one in checking the determinant scale.
I did not inspect the original publications or independently audit their complete proofs.

The mathematical prefixes through the last content line with one final LF reproduce the recorded review digests for C933 v178, v181, v183, v186 and v192, C917 v25 and v243, C933 v35 and C345 v989.
I could not reproduce the original candidate digests in [R1497](Yin_R_G1497_v1.md#finding) and [R1653](Yin_R_G1653_v1.md#finding) from the current pre-assessment text of C858 v4 and v25.
I checked the witness-one calculation and the pole removal directly on the present texts and claim no historical byte identity for those two inputs.
The earlier period and boundary integral results provide context only.
The sparse bound leaves open the dispersed case at the first dyadic level of bounded positive powered measure.
The rounding result concerns full intervals of ordinary sums for powers of one Salem number.
It supplies no unrestricted determinant bound or resolution of the absolute gap question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0917_v244.md#origin) | I checked the roles of the earlier gap and period arguments as motivation for the two tests. |
| [Finding](#finding) | [Sparse comparison](../../claims/Yin_C_G0917_v244.md#statement) | I checked (1) through (5), the full-power conventions, uniformity in the dyadic order and the two record lengths. |
| [Finding](#finding) | [Exact family](../../claims/Yin_C_G0917_v244.md#family) | I checked the allowed degrees, power degrees, determinant, limit and corrected agreement in (6). |
| [Finding](#finding) | [Power weights](../../claims/Yin_C_G0917_v244.md#weights) | I checked the three budgets, exponent range, quantifiers and conclusions in (7) through (10). |
| [Finding](#finding) | [Full powers and length](../../claims/Yin_C_G0917_v244.md#inputs) | I checked reversal, integrality, the bound for the root order and both uses of (12). |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0917_v244.md#circles) | I checked the excluded lengths, deep point distances and shallow point estimate in (13) and (14). |
| [Finding](#finding) | [Gap and differential operator](../../claims/Yin_C_G0917_v244.md#gap) | I checked the error sign, inversion, both truncations, ideal preservation and the pole orders in (15) and (16). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0917_v244.md#upper) | I checked the annuli, Cauchy losses, multiplicity charges and radial factor in (17) and (18). |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_G0917_v244.md#continuation) | I checked (19) and (20) for every germ and intermediate derivative with collisions and auxiliary poles. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0917_v244.md#lower) | I checked the circuit integrals, coefficient extraction, cancellation of the normalization and the common denominator argument. |
| [Finding](#finding) | [Gram calculation](../../claims/Yin_C_G0917_v244.md#calibration) | I checked the cofactor, exterior root, column endpoints, recurrence, Schur complement and Taylor interval. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0917_v244.md#residues) | I checked the comparator hypotheses, (22), separation and the signed integral including coincident auxiliary roots. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0917_v244.md#rounding) | I checked uniform decay, integer and measure budgets, the shorter interval and the cutoff condition. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v244.md#limits) | I checked the restrictions on the exterior roots, denominator, power weights and moment list. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at two with exponent $b$ and all multiplicities retained. |
| [Finding](#finding) | [C917 v25](../../claims/Yin_C_G0917_v25.md#mixed) | I checked (16) and the quotient direction in the prime power application. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the constant witness $1$, binomial valuations and recursion away from two. |
| [Finding](#finding) | [C933 v183](../../claims/Yin_C_G0933_v183.md#statement) | I matched the Gram determinant and its centering at twice the degree. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum, reciprocity threshold and norm descent for every positive exponent. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#statement) | I checked the hypotheses and both inequalities in (1) for the stated shrinking sequences. |
| [Finding](#finding) | [C917 v243 context](../../claims/Yin_C_G0917_v243.md#statement) | I compared the older boundary integral estimate and its hypotheses with the stated motivation. |
| [Finding](#finding) | [C917 v243 truncation](../../claims/Yin_C_G0917_v243.md#gap) | I checked the gap selection and annihilation after the exponential correction. |
| [Finding](#finding) | [C858 v25 context](../../claims/Yin_C_G0858_v25.md#periods) | I checked the period comparison as motivation only. |
| [Finding](#finding) | [C858 v25 disk estimate](../../claims/Yin_C_G0858_v25.md#derivative) | I checked the pole removal and maximum principle calculation behind (3) and its uses here. |
| [Finding](#finding) | [C345 v682 cofactor](../../claims/Yin_C_G0345_v682.md#statement) | I checked the positive sign and the allowed congruence classes. |
| [Finding](#finding) | [C345 v682 roots](../../claims/Yin_C_G0345_v682.md#roots) | I checked the phase count, Salem signature, limiting root and torsion classification. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the powered minimal polynomial, coprimality, measure and Gram conventions. |
| [Finding](#finding) | [C933 v192](../../claims/Yin_C_G0933_v192.md#statement) | I matched (1), (3) and (4), the ordinary sums, the joint degree and the distinct interior depths. |
| [Finding](#finding) | [C933 v192 cutoff](../../claims/Yin_C_G0933_v192.md#cutoff) | I checked the integer length requirement for reuse after enlarging the fixed bounds. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of the v1 source record for Haar probability and the total logarithmic root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) in the TIFR edition, Part I, Section 1.2, page 4, including boundary zeros. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive roots, degree and integrality recorded for pages 3 and 6 of the April 2017 notes. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the v2 Section 8 convention for the unique exterior conjugate, reciprocal pair and degree. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the recorded statement of Corollary 2 in the author manuscript, pages 3–4, and its conversion to total measure. |
| [Finding](#finding) | [Smy71 U001 disk factors](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked the Section 3 disk factor and its modulus for each distinct interior point. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 as used in the record reduction. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding factor in (17) and (18) used by C933 v35. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#linear) | I checked the coefficient in (7) and the deduction of the lower bound for the centered determinant. |
| [Finding](#finding) | [C345 v989](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) at width equal to degree with the nonzero integral discriminant. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the Spring 2007 Theorem 4 statement on page 3 at modulus one for the prime sums in the determinant input. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the recorded coverage of C933 v186 (1) and its two determinant inputs. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the coverage of the ordinary comparator hypotheses and the threshold used after rounding. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the recorded witness calculation and the historical digest for C858 v4. |
| [Finding](#finding) | [R1653](Yin_R_G1653_v1.md#finding) | I compared the recorded distinct pole calculation and the historical digest for C858 v25. |
