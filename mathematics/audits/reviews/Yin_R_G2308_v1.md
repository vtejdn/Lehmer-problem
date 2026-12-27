---
author: Yin
---

# Independent review of the two bounds for polynomial quotients in C933 v182

## Finding

At 2026-12-27T11:58 UTC I found no mathematical gap in the [two bounds](../../claims/Yin_C_G0933_v182.md#statement), the exact weighted infimum, the discriminant identity or the stated applications to shrinking records.
I reviewed all 32,222 bytes of the working file `mathematics/claims/Yin_C_G0933_v182.md` at SHA-256 `6566122C2D43236F23AD9DC696E8745B207EAAB9C62A7A18B29D3EB370A6E1FF`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, review instructions, original question and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, without proposer dialogue or defenses.
I then compared the relevant decisions, source evidence and the applicable findings in R2303 and R2305.
This review covers the whole intermediate argument at that digest and makes no Task determination.

### Normalizations and the exact logarithmic infimum

Irreducibility in characteristic zero and the constant term give distinct nonzero roots, and reciprocity pairs them without fixed points.
Reflection can identify interior points, while a zero of $x_{ij}$ requires the same circle root at both indices.
Thus removing one factor suffices for positivity in every row, and $x_{i,(r)}>0$ for $2\le r\le d$.
Maximizing the product replaces the smallest entries below $1/d$ first, giving the asserted adjacent differences of the $C_r$, including the constant tail.
For every fixed family and $0<p<1$, the simple circle roots give an integrable majorant for $Y^p$ proportional to $|P|^{-p}$.
Monomial shifts preserve $J$ because the product of the root moduli is one, and monic division gives the positive integral resultant for each integral nonmultiple.

For (6) the interior logarithm pairs with the geometric series for $K_a$.
For a factor with a circle zero, radial approximation converges in $L^2$ by the square summability of $1/m$, and the limit agrees almost everywhere with the boundary logarithm.
This suffices against each fixed bounded kernel.
After shifting, the degree is the span and the leading coefficient cancels against its $d$ copies in $J$.
For each exterior zero $\rho$ the factors $|\rho|^d$ in the two products cancel by real reciprocity.
The charge per zero is therefore $g_b(u_\rho)/d$.
The maximum modulus principle for $P/D_b$ puts a finite minimum of $g_b$ on the circle away from the zeros of $P$, and the zero boundary mean of $g_b$ gives $\eta_b\le0$.
These steps require no symmetry of the list.

For the integral infimum, conjugation invariance makes a minimizing pair have equal charges.
Rational traces in $(-2,2)$ avoiding the finite set of forbidden traces give the desired limiting quadratic, also at a double limiting root $1$ or $-1$.
Degree zero uses a constant.
In odd degree at least one reflected zero is real in $[-1,1]$, and a nonzero rational root approaching a real minimizer realizes that additional charge in the limit.
The real minimum is finite since $P(0)=1$.
Mixing the adjacent even spans realizes any prescribed real mean in the limit, and the sign of $\eta_b$ gives the infimum under the cap $H$.
The radial square identity gives $\eta_b\ge-\sum_i h_i/2$ and hence exactly the penalty $n\sum_i h_i/(2d)$.

### Integral upper bounds

In the random polynomial, $\mathbb E[A(z)A(\bar z)]=0$ removes the cross term after taking real coefficients.
The empty set supplies nondegenerate end coefficients, and reversal at grade $d$ supplies $|\beta_i|^d m_i$ for an exterior evaluation.
A real coordinate of variance at least half the second moment suffices for the logarithmic lower bound even for a Gaussian supported on a line.
The evaluations need no joint independence.
Summing the expected logarithms gives $d^{-1}\mathbb E\log J(G)\ge\mu+d^{-1}\sum_i\log m_i-O(1)$.
On the circle the direct and reversed variances agree, and conjugation preserves Haar probability.
The $p$-moment bound controls the positive logarithm of the norm, while $\log|G(0)|-\mu$ controls its negative tail.
Jensen's inequality and the span term $+\mu$ thus leave the single $-\mu$ in (9).
A realization with $\Phi_p(G)\le\mathbb E\Phi_p(G)+1$ admits rational approximations preserving both ends and all nonzero evaluations.
The fixed integrable majorant is a constant times $|P|^{-p}$, and clearing denominators changes the log norm and the normalized log resultant equally.

Truncation at $dt$ costs $O(t)$ in the integral of the normalized sum of squares.
The union bound for discarded entries and Markov's inequality at $t^2$ each cost $O(1/t)$.
Integration gives (10), and the ordered expansion counts each distinct subset of size $j$ at least $j!$ times.
This proves (3) with the actual cutoff $\min(r,d)$, including $r=1$.
For $p=1/r$ and $r>d$, the margin $1-d/r\ge1/r$ suffices for (4).

For $2\le r\le d$ a replacement is needed only if $i$ was omitted from the first $r$ entries and $x_{i,(r)}<1/d$.
Then $x_{i,(r)}\le x_{ii}\le2x_{i,(r)}$, so the product loses at most a factor two.
If a retained off-diagonal entry does not give the required diameter directly, $x_{ii}\ge x_{i,(r)}$ and $x_{ij}\ge x_{ii}/2$ for the other retained indices.
Thus $D(I_i)\ge x_{i,(r)}/2$ even with ties, so $\ell(I_i)\le L_{i,r}+\log 2$ and averaging the logarithmic loss gives (11).
Smaller subsets use the moment of order $1-1/r$.
A subset containing a distance at least $1/d$ contributes to the bound $Z_0^2 Z^{2r-2}$ for the sum of squares, with Hölder exponents $2r$ and $2r/(2r-1)$ after taking the power $1/(2r)$.
For the remaining region $x_{jk}\le y_j+y_k$ forces at least one distance to be at least $D(I)/2$.
The distribution bound $O(ru)$ for the minimum gives a cost at most
$$
 \frac{cr}{d(1+\ell(I))}
 \left(r+\log^+\frac{2}{dD(I)}\right)
 \le \frac{c' r^2}{d}.
$$
Here splitting the decreasing integrand at $D(I)/2$ gives the first term even if the split lies above $1/d$.
There are at most $d$ distinct selected sets of size $r$, so (9) yields (4) with the claimed $rV_r$ and $O(r\log(2r))$ error.

For (5) the second weight $\theta-\delta$ makes $\sum_j\lambda_j p/p_j=1$.
Hölder's inequality therefore gives $\log\|Y\|_p\le\sum_j\lambda_j\log\|F_j/P\|_{p_j}$, and the two linear charges use exactly the same weights.
The excess over $C_s$ is $\delta\bar L_{m+1}$ before the errors from (3).
The chosen $\delta$ bounds this excess by one, and $(1-\theta)\bar L_{m+1}\le C_s+1$ gives the stated fixed-$p$ error.

### The pointwise estimate and the lower bound

With $\alpha=1/d$, the fully replaced product is $\prod_j\max(x_{ij},\alpha)$.
The exponent $a=2\alpha+h_i+h_j$ costs at most $a/2$ per ordered pair in comparing this product with the smoothed one.
After division by $d$ the cost is at most two in general and at most one for $v=w$.
The interior logarithmic series is a sum of squares, giving $C_d\ge-1$.
For the Poisson square the coefficient ratio to the logarithmic series is $2\alpha m e^{-2\alpha m}\le1$.
Thus both inequalities in (12) hold for every allowed selection, including coincident points.

In (13), positive $L$ puts all first $R$ distances at most $\alpha e^{-L}$, and $L\ge L_{i,R+1}$ puts every remaining one at least $\alpha e^{-L}$.
At $L=0$ the first $\min(R,d)$ entries use $\max(x,\alpha)$, and $R>d$ forces $L=0$.
This accounts for exactly $RL$ and avoids dividing by a zero diagonal.
For $x\le\alpha$ the lower bound for $\mathcal B$ is at least $8/(125\alpha)>1/(16\alpha)$, enough for $\log(1+1/T)$.
For $x>\alpha$, (8) bounds the logarithmic increase by $h(1-|u|^2+h)/(2x^2)$.
The denominator in $\mathcal B$ is at most $25x^2$ and its numerator is at least $(1-|u|^2+\alpha)/2$, giving the stated constant $25$.
Averaging costs $O((C_d+3)/T)$ by (12).
Choosing one kernel per row before averaging gives total displacement at most $1/T$ for every selection and charges only the mean span in (15).

Convolution contracts relative entropy by convexity applied to the ratio with weights proportional to the kernel times $\phi$.
Averaging subtracts $E(\phi)$ from the mean row entropy on the original side and $E(\phi')$ on the smoothed side.
This gives the direction in (16), with $E(\phi')\le\log(C_d+3)$ by convexity of the square and (12).
A single scale costs at most $\log(1+4\alpha/h)$ since $1-e^{-2h}\ge h$ on the range used.

For $N_i\ge2$ the floor in the scale count enforces $L_{it}\le L_{i,R}-\log T$.
Consequently $1-|w_i|\le x_{i,(R)}\le h_{it}$, so $1-|b_{it}|$ lies between $h_{it}/2$ and $2h_{it}$ and $|b_{it}|\ge e^{-1/2}/2$.
Splitting the geometric scales at $x=|z-\zeta_i|$ bounds the two sums of $1/h_{it}$ and $h_{it}/x^2$ by $O(1/x)$ in total.
After division by $N_i$, integrating the logarithm uses $\int K_{b_{it}}\log x\,d\nu=\log(1-|b_{it}|)$.
This leaves the full $-\log N_i$ in the entropy upper bound.
Testing $q_i'$ against $K_{\rho\zeta_i}$ gives the opposite bound $\log\alpha-2\log(6\alpha)=\log d-\log36$ since the smoothed centers are $\rho b_{it}$.
The two $\log d$ contributions cancel.

Jensen's inequality under $\phi\,d\nu$ subtracts $sE(\phi)$, giving (17).
Off the integers the remaining term $(R-s)\bar L_R$ interpolates $C_R$ to $C_s$.
At $s=R$ the linear scale term vanishes.
The floor bound gives $1+L_{i,R}\le2N_i(1+L_{i,R+1}+\log T)$ even when $N_i=1$.
Taking logarithms and using $\bar L_{R+1}=C_R-C_{R+1}\le C_R+1$ recovers $sV_R$ up to the stated error.
Indeed $3\le T=3+C_d+H/d\le3+C_R+H/d$, so both rational losses are bounded and every remaining logarithm is $O(\log(3+C_R+H/d))$ with an absolute constant.

### The discriminant and shrinking records

In (18) the singleton $\{i\}$ proves $\Lambda_{i,r}\ge0$.
Across the circle the scaled distance is exactly $x_{ij}$, and on the same side its square is $x_{ij}^2-(1-|w_i|^2)(1-|w_j|^2)$.
Thus $g_{ij}\ge0$ in every case.
The ordered sum gives $\log|\operatorname{disc}P|$ once and counts each $e_i$ exactly $2(d-1)$ times.
This verifies the signs and the factor $2(1-1/d)$, with the same interpolation for $\Lambda$ as for $C$.

Bounded degree and bounded measure give only finitely many integral coefficient lists.
Strict decrease excludes zero roots and a positive-measure factor of smaller degree.
Below $\log 2$ the leading and constant coefficients have absolute value one, and the irreducible polynomial has no root at zero or one.
Thus Smyth's strict threshold gives reciprocity and constant coefficient one on the shrinking tail.
For $K=\mathbb Q(\beta)$ and $D=\mathbb Q(\beta^e)$ all extensions of a fixed embedding of $D$ give the same modulus for $\beta$.
The norm to $D$ thus has positive total logarithmic measure $\mu/[D:\mathbb Q(\mathrm N_{K/D}\beta)]$.
A proper subfield would contradict strict decrease even at equality.
The prime count at modulus one gives $p_S\sim S\log S\sim k^2\log k$ and $H/d\sim k^4\log k/2$.

For prescribed fixed $p$ a saving in $Q_s$ makes the constructed upper error $O_p(\log(3+\tau))=o(\tau)$.
In reverse, $C_R\le Q_s$ permits the logarithmic loss to be evaluated at $Q_s$.
For $s=o(k)$ the derivative of $f_s$ is positive throughout the indicated half-line and the loss at its left endpoint is $O(s\log k)=o(\tau)$.
This avoids any prior upper bound on $Q_s$.
For an exponent free to vary, $pk\to\infty$ gives $R=o(k)$, and choosing $p=1/(2r)$ in (3) for $r=o(k)$ costs only $O(r)$ and gives span $d\le H$.
The same substitutions preserve fixed choices when $r$ or $p$ is fixed.
Monotonicity of the norm on Haar probability allows a larger fixed exponent giving a saving to be decreased into $(0,1)$.

In v180 the normalized resultant $R$ equals $\mathcal J$ here.
The determinant length is $H$ and $n\le H$ implies the required $n=O(H)$.
At $T=\tau$ in v180 the ratio $p\tau/\log(2H/d)\sim pk/4$ diverges, and the extra $\mu$ in (8) of v180 is $o(\tau)$.
Thus (19) matches (10) of v180 with its entire resultant term.
Given (19), testing the single numerator from (3) forces $C_r\ge(1-o(1))\tau$ for $r=o(k)$, with only fixed $r$ covered by the fixed-exponent premise alone.
The equivalences precede this conditional use.
No arithmetic saving on every hypothetical shrinking sequence, bound on the uncorrected norm after scaling, or unrestricted Mahler gap follows from this comparison alone.

### Source evidence and review limits

I checked the selected decisions of C917 v5 and C933 v35, v172, v176, v177, v178 and v180 at the interfaces below.
The first 29,896 bytes of v178 and 14,347 bytes of v180 match the respective candidate digests in R2303 and R2305, with only a blank line before the appended assessment histories.
R2303 covers the first determinant estimate in (A), and R2305 checks the transfer to (10) given that estimate.
I checked the match of these inputs and the conditional deduction in v182 without repeating the full determinant proofs.
The cited source units support the conventions and the two external statements used for records at the passages below.
I used their retained evidence and did not reinspect the originals or independently audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v182 statement](../../claims/Yin_C_G0933_v182.md#statement) | I checked all hypotheses, the admissible families and the quantifiers and errors in (1) through (5). |
| [Finding](#finding) | [C933 v182 method](../../claims/Yin_C_G0933_v182.md#origin) | I checked how displaced evaluations and omitted factors enter the two directions. |
| [Finding](#finding) | [C933 v182 logarithmic mean](../../claims/Yin_C_G0933_v182.md#weighted) | I checked (6) through (8), both parities, the symmetry condition and real mean spans. |
| [Finding](#finding) | [C933 v182 common polynomial](../../claims/Yin_C_G0933_v182.md#trial) | I checked real projection, reversal, expected logarithms and integral approximation in (9). |
| [Finding](#finding) | [C933 v182 inverse moments](../../claims/Yin_C_G0933_v182.md#moments) | I checked the truncation, tail integration and subset count giving (10) and (3). |
| [Finding](#finding) | [C933 v182 integer inverse exponent](../../claims/Yin_C_G0933_v182.md#critical) | I checked the diameter, weight loss in (11) and all three integral estimates for (4). |
| [Finding](#finding) | [C933 v182 two numerators](../../claims/Yin_C_G0933_v182.md#interpolate) | I checked the exponents and the dependence on the distance to the adjacent integers in (5). |
| [Finding](#finding) | [C933 v182 smoothing](../../claims/Yin_C_G0933_v182.md#smooth) | I checked both contractions in (12) and the uniform lower bound on the fully replaced cost. |
| [Finding](#finding) | [C933 v182 pointwise estimate](../../claims/Yin_C_G0933_v182.md#rows) | I checked each distance range and the averaged error in (13). |
| [Finding](#finding) | [C933 v182 displacements](../../claims/Yin_C_G0933_v182.md#scales) | I checked admissibility of every scale and the original degree normalization in (14) and (15). |
| [Finding](#finding) | [C933 v182 entropy](../../claims/Yin_C_G0933_v182.md#entropy) | I checked contraction, the geometric sum and the smoothed entropy lower bound in (16). |
| [Finding](#finding) | [C933 v182 lower bound](../../claims/Yin_C_G0933_v182.md#lower) | I checked (17), interpolation and the recovery of the logarithmic scale count at integer endpoints. |
| [Finding](#finding) | [C933 v182 discriminant](../../claims/Yin_C_G0933_v182.md#disc) | I checked both nonnegative deductions, ordered multiplicities and interpolation in (18). |
| [Finding](#finding) | [C933 v182 saving criteria](../../claims/Yin_C_G0933_v182.md#records) | I checked the prescribed, freely chosen and varying exponent statements and the implication from (19). |
| [Finding](#finding) | [C933 v182 scope](../../claims/Yin_C_G0933_v182.md#limits) | I checked which arithmetic upper bound remains missing and why clearing denominators preserves only the corrected comparison. |
| [Finding](#finding) | [C933 v172 Poisson formula](../../claims/Yin_C_G0933_v172.md#fibers) | I checked the Fourier series and interior logarithmic evaluation used in (6), (12) and convolution. |
| [Finding](#finding) | [C917 v5 boundary logarithm](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the square-integrable series for a factor with a circle zero in (6). |
| [Finding](#finding) | [C933 v177 radial identity](../../claims/Yin_C_G0933_v177.md#complement) | I checked the identity with radial multiplier $e^{-h}$ in (8) and the pointwise estimates. |
| [Finding](#finding) | [C933 v177 resultant](../../claims/Yin_C_G0933_v177.md#product) | I compared the half-span cost in (8) of v177 with (7) and (15) here. |
| [Finding](#finding) | [C933 v176 logarithmic series](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the ordered energy expansion (5) at the contracted list in (12). |
| [Finding](#finding) | [C933 v176 relative entropy](../../claims/Yin_C_G0933_v176.md#entropy) | I checked the contraction argument behind (9) for the row mixtures used in (16). |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum over all lower degrees, reciprocity and the norm descent. |
| [Finding](#finding) | [C933 v178 power degrees](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the strict record reduction and agreement of the two Gram normalizations. |
| [Finding](#finding) | [C933 v178 arithmetic parameters](../../claims/Yin_C_G0933_v178.md#statement) | I matched the lengths, growth scale and first inequality of (A) used by v180. |
| [Finding](#finding) | [C933 v178 last prime](../../claims/Yin_C_G0933_v178.md#primes) | I checked the modulus-one asymptotic in (9) and the resulting relative length. |
| [Finding](#finding) | [C933 v180 family convention](../../claims/Yin_C_G0933_v180.md#statement) | I matched the weights, mean span, quotient and normalized resultant in the determinant comparison. |
| [Finding](#finding) | [C933 v180 varying exponent](../../claims/Yin_C_G0933_v180.md#growth) | I checked the substitution of the record parameters into (7) and (8). |
| [Finding](#finding) | [C933 v180 quotient bound](../../claims/Yin_C_G0933_v180.md#records) | I matched (10) to the premise (19), including the allowable family and exponent ranges. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the one-variable root formula and Haar normalization in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic specialization of the absolute resultant in arXiv v1, Section 2. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict threshold on printed p. 169 to the monic irreducible minimizers in v35. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the specialization of Theorem 4, Spring 2007, printed p. 3, at modulus one for v178. |
| [Finding](#finding) | [R2303 arithmetic review](Yin_R_G2303_v1.md#finding) | I checked the reviewed v178 digest and coverage of the lower estimate at length $H$ in (A). |
| [Finding](#finding) | [R2305 transfer review](Yin_R_G2305_v1.md#finding) | I checked the v180 digest and the stated dependence of (10) on v178 (A). |
