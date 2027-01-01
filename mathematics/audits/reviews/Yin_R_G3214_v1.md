---
author: Yin
---

# Independent review of Gaussian variation in C1023 v4

## Finding

At 2027-01-01T07:45 UTC I found no mathematical gap in (1)–(3) for all orders or in the sharper estimates, (4) and the gap equivalences for the order family specified in [C1023 v2](../../claims/Yin_C_G1023_v2.md#orders).
The continuous and dyadic total variations each have the asserted main term for both $B_s$ and $C_s$.
The positive variation in the first line of (1) has only an upper estimate.
This finding covers the complete intermediate argument at the working revision of [C1023 v4](../../claims/Yin_C_G1023_v4.md#statement) with SHA-256 `7A47384BB8272B3882CDB5B1E3206A2C9C7D1F609AD5535F5E5F21DFA0AA395E`.
It makes no Task determination.

Sheng Yin is the human record author.
I reviewed the proof in a fresh isolated agent context and took no part in its development.
I formed my first findings from the supplied question, the fixed candidate and the relevant mathematical arguments of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, local source evidence and the selected findings at the interfaces described below.
I received no proof-development dialogue or author defense.

### Periodization and differentiation

The invertible embedding matrix in v1 gives a full lattice, and each complex block has squared norm $2|\sigma_v x|^2$.
Thus its excess is twice the one-embedding excess and the sum of the block dimensions is $d$.
With Gaussian scale $\sqrt t$ and shift $-y$ in C926 v5, multiplication by $t^{-d/2}$ leaves the Fourier coefficient $V^{-1}e^{-\pi t\|\xi\|^2}$ and the character $e^{-2\pi i\langle\xi,y\rangle}$.
The one-dimensional transform at precision $1/t$ supplies the factor $\sqrt t$ in each coordinate before normalization.
Integration against $W_s$ gives (5) by nonnegativity in space and absolute summability against $\|W_s\|_1$ in frequency.
Evenness makes the Fourier coefficients real without any positivity assumption on them.
For each fixed order and $0<t\le M$, the bound $e^{sd}\exp(-s\|\iota x\|^2/(1+sM/\pi))$ dominates each convolution.
Continuity under Gaussian rescaling and summation therefore give $1+S_s$ and $S_s$ at zero.
On compact positive time intervals the differentiated kernels have summable Gaussian majorants after convolution, and the same domination with polynomial factors holds on the dual lattice.

Direct differentiation gives $\partial_t g_t=\Delta g_t/(4\pi)$.
On a slice with interior interval $(-h,h)$, the jump of $\partial_i W_s$ at each endpoint is $-2shW_s$ there.
The Gaussian boundary terms from two integrations by parts have these signs, and tangency contributes no jump.
The remaining second derivative is zero inside and $(4s^2 y_i^2-2s)W_s$ outside.
Summing the upper bounds costs at most $4s^2(d+D)W_s$, which is at most $4s^2(d+1/(e(s-s')))W_{s'}$.
This proves (6) after convolution and summation over nonzero points.
The spatial origin term decreases by rescaling against $g_1$, so $(B_s')_+\le(C_s')_+$.

### Small times and changes of weight

The noise has variance $t/(2\pi)$ in each coordinate.
Write $\Delta=s-r_0$ and choose $0<\eta<\Delta$.
For $u\ge1+\kappa\sqrt t$ the Gaussian square gives $b^{-1}\log H_{b,s}\le-s(u^2-1)+(s^2/\pi)tu^2$.
The ratio $tu^2/(u^2-1)$ is at most $t+\sqrt t/(2\kappa)$.
Once the error is at most $\Delta(u^2-1)/4$, subtracting $\eta\log u\le\eta(u^2-1)/2$ from the remaining decay leaves at least $\Delta(u^2-1)/4\ge\Delta\kappa\sqrt t/2$.
For $u\le1-\kappa\sqrt t$, the inequality $-\eta\log u\ge\eta\kappa\sqrt t$ suffices for $c\le\eta\kappa$.
In the intervening range $8/\sqrt{2\pi}>1+\sqrt2$ ensures excess at least $2\sqrt t$ on the event of probability $p$ in the proof.
For $2s\sqrt t\le1$ this gives $H_{b,s}\le1-ps\sqrt t$.
Taking $(\eta+3r_0)\kappa\le ps/4$ and $c\le ps/4$ covers $b\le2$ because $b(c+(\eta+3r_0)\kappa)\le ps$.
All constraints permit fixing $\kappa$ and then $c>0$ before shrinking $t_*$.
Independence gives the product in (7) with the extra factor $|\mathrm N_{K/\mathbb Q}x|^{-\eta}\le1$ for every nonzero element of the order.

In the determinant argument of v2 the normalized pair distances multiply over all places and pairs to $\exp(-(N-1)\sum_i\ell_K(x_i))$.
The other infinite places cost at most $N^{(d-f)N/2}$ by the normalized row lengths, and the finite factors are at most one.
The choice $N-1=\lceil4d\log(2d)\rceil$ gives $N^{-(d-f)/(N-1)}\ge e^{-1}$, excluding $N$ points in a cell with diameter $\exp(-(2H+2)/f)$ at length at most $H$.
This includes $d=1$.
Integrality removes the finite height terms, giving $D\ge2\ell_K$ and the summable ratio $e^{-2(r-1)}$ in (9).
The weights satisfy $1<r<r_0<s'<s$.
Hölder with $\gamma=\epsilon/2$ gives (10) since $(d\log(2d))^{\epsilon/2}\ll d^\epsilon$ and $S_s\ge w_R\ge2$.
Taking common smaller constants for (7) at $s$ and $s'$ gives (11).

### The sharper comparison for records

Here the linked hypotheses are $K=\mathbb Q(\alpha)$, $d=\deg P$ and $\mathbb Z[\alpha]\subseteq R\subseteq\mathcal O_K$ for a strict record with $0<\mu<\log\theta_0$.
The minimum over competitors of degree at most $d$ gives $\lambda=\mu$ by $\ell_K(x)=[K:\mathbb Q(x)]m(P_x)$.
For independent elements the published AD99 bound at rank two gives $\lambda\ell_K(x)\ge c_{\rm prod}(2)d/(\log(3d))^{212}$ since the simultaneous degree is at most $d$.
For a dependent element with $x^a=\zeta\alpha^b$, $a>0$ and coprime exponents, the Bézout combination in v2 has length $\lambda/a$, forcing $a=1$.
The remaining weighted tail is $O_q(d\log(2d)e^{-2(q-1)L})$, uniformly bounded at each fixed $q>1$ because $L\ge V_d$ grows faster than $\log(2d)$.
The unit constant term puts $\alpha^{-1}$ in $R$, so $\zeta\alpha^j\in R$ holds exactly for $\zeta\in W_K\cap R$.
The disjoint cosets therefore have size $w_R$ in the order even when $w_R<w_K$.

Reciprocity pairs the costs for opposite powers.
For the profile in v2, $2t\le F(t)\le e^{2t}-1$ gives $0<i_q\le I_q(F)\le1/q$ with $i_q$ independent of the record.
The two monotone sums bracket the integral with mesh $\mu$, giving $Z_q\ge I_q(F)/\mu-1$ already from the powers.
Together with $Z_q\ge1$ this implies $1+1/\mu\le(1+2/i_q)Z_q$.
The upper sum and bounded complementary tail give the reverse comparison up to a constant.
Multiplying by the same $w_R$ at both weights proves $S_{r_0}\ll_{s,\epsilon} S_s$.
If containment alone were read to include proper extensions of $\mathbb Q(\alpha)$, the comparison following (10) would lack the cited premise, since then $\ell_K(\alpha)=[K:\mathbb Q(\alpha)]\mu$.
My finding on the sharper conclusions is confined to the linked family.

### Counting points and bounding the long tail

The norm and the arithmetic-geometric mean inequality give separation $\sqrt d$ for differences of distinct points.
Scaling by $r\sqrt d$ and lifting to the hemisphere leaves separation at least $1/r$.
The squared projection of the sum of $m>0$ cap points is at least $m^2(1-\beta/r^2)$, and the squared norm is at most $m^2-m(m-1)/(2r^2)$.
Hence $(1-2\beta)m\le1$, giving nine at $\beta=4/9$.
Projection onto the equator and $\omega_{d+1}\le2\omega_d$ give cap probability at least $(\sqrt\beta/r)^d/(2(d+1))$.
Averaging proves (12), also for $d=1$.
For $a=\pi d/T$ the integral of each point's indicator against $2ar e^{-ar^2}$ gives its exact Gaussian weight.
The count vanishes below one, so the upper integral from zero gives $18(d+1)(a\beta)^{-d/2}\Gamma(1+d/2)$.
At $p=d/2\ge1/2$ the rescaled gamma integrand is bounded by $(u e^{1-u})^{1/2}$, integrable at both ends.
This leaves the factor $p(p/e)^p$ up to an absolute constant and gives (13).

The two limiting block masses per coordinate are $2$ and $\sqrt{2\pi}$.
Both $\sqrt T$ and $\sqrt{2\pi e\beta}$ exceed their maximum since $T>2\pi$ and $4e/9>1$.
The origin in Gaussian duality contributes the first ratio in (14) and (13) gives the second, with the polynomial prefactor absorbed by reducing the exponent.
For $\xi\ne0$, the integral from $T$ to infinity of $\pi\|\xi\|^2 e^{-\pi t\|\xi\|^2}$ equals $e^{-\pi T\|\xi\|^2}$.
Thus summing absolute derivatives is justified there, and dominated convergence gives the limiting constant mode $\widehat W_s(0)/V$.
The spatial origin term is at most $t^{-d/2}\|W_s\|_1$ and has total variation from $T$ equal to its value there, at most $B_s(T)$.
Both limits equal the same exponentially small constant mode.

### Order of the cutoffs

Dividing a block by $\sqrt b$ gives the variance $t/(2\pi b)$ and restores the factor $b$ in the exponent in v3.
I checked the tangent estimate with $3/2<k<5/3$ and the endpoint bounds $99/100$ and $114688/115425$.
For the disk the second logarithmic derivative of the optimized majorant is $7/(2n^2)+1/(2(n+k)^2)>0$, so the endpoint check suffices.
Interpolation at $4/8192$ gives the stated extra power with log bound $-447/409600<-1/8192$ for radii at least one.
Below one the alternatives in v3 give $Q(-1)$ or $e^{-1/8192}$.
The two outer radius estimates and the bounded time derivative on the intervening compact interval give a fixed $T>2\pi$.
For positive lower time $\delta_0$ the two exterior integrals are bounded by $1/q$ and $\pi/(2q)$ at weight $q$.
The density bound and compact radius cutoff therefore allow a fixed $q_0$ for (15).
The height partition costs at most $32e^{2H+2}$ cells of occupancy at most $6d\log(2d)$, giving the factor $192e^4/(1-e^{-1/8192})$ after summing shells.
At least $d/2$ places contribute the fixed saving $\rho'<1$.

The choice of $\delta_0$ uses (7) only at weights $3,2$.
One can then fix $q_0\ge3$ and take $s_*$ large enough for (14) and $s_*\ge2q_0$ since $s'\ge s/2$ for every allowed $\epsilon$.
Only then is $t_1\le\delta_0$ needed for the chosen $s,\epsilon$.
On $[t_1,\delta_0]$ the comparison with $C_3$ leaves $S_2 e^{-c d\sqrt{t_1}}$.
This and (15) absorb the derivative factor $d$ on the finite interval up to $T$.
Equation (14) handles the infinite remainder.

### Improper integrals, signed differences and scales

With $v_0=d\sqrt u$, integrating $d e^{-c d\sqrt t}$ from $u$ to infinity gives $2e^{-cv_0}(v_0/c+1/c^2)/d$.
This proves (17) including convergence at zero.
On every compact positive interval the functions are continuously differentiable, so integrating $|F'|=2(F')_+-F'$ gives (16).
The positive integral is finite and both endpoint values exist, so monotone passage in the absolute integral proves full convergence with value $F(0)-\widehat W_s(0)/V+2\int_0^\infty(F')_+\,dt$.
The constant mode fits the error in (1) since $S_s\ge2$.
Fixing $\epsilon=1/2$ in the sharper weight comparison retains the full factor $d^{-1}$ in (17) for the record family.

Each dyadic difference of $B_s$ uses two absolutely convergent positive-time Fourier series.
The absolute value encloses the sum of their signed differences.
Finite consecutive sums of these absolute values lie between the absolute endpoint difference and the corresponding integral of $|F'|$, also for $C_s$.
Exhausting the integers proves convergence and the same two-sided estimate without interchanging an absolute frequency sum at zero with the scale limit.
For $C_s$, (16) bounds the tail variation by $C_s(u)$ plus twice the positive tail.
Since $d^{-1}(1+d\sqrt u)\le1+\sqrt{t_1}$ on the short interval, this and (11) give (18).
Above $t_1$ the exponential estimate applies directly.
At $t_d$ the short-time exponential becomes $(2d)^{-c\sqrt{c_{s,A}}}$, so an exponent greater than $A+3$ absorbs (9).
For (4) division by $S_s\ge2$ and the sharper comparison leave a bound tending to zero whenever $d\sqrt{t_0}\to\infty$ and $d\to\infty$.

The positive variation bounds $C_s(a/d^2)$ from above by $S_s$ plus the error in (1).
For $D(\iota x)\le d$ the norm is at most $\sqrt{2d}$, and the expected squared Gaussian displacement is $a/(2\pi d)$.
Cauchy–Schwarz bounds the expected increase in $D$ by $2\sqrt{a/\pi}+a/(2\pi d)$.
Convexity of $z\mapsto e^{-sz}$ retains a uniform positive fraction at fixed $s,a$.
The excluded mass is at most $e^{-(s-2)d}S_2=o(S_s)$ by (9), proving (2).

### Division by torsion and the gap

For either total variation, division by $w_R$ gives $Z_s(R)+O_s(Z_s(R)/d)$ on the record family for $C_s$, with an additional $1/w_R$ for $B_s$.
The error term is eventually smaller than $Z_s(R)/2$, and (9) controls bounded degrees uniformly.
The two constant factors in (2) also survive division by $w_R$.
The strict minima argument uses the coefficient bound $2\binom ji$ through the ceiling $\log 2$ with the leading coefficient included.
Failure of the full gap therefore forces strict drops to zero in unbounded degrees, giving irreducible monic units by additivity and the constant coefficient bound.
Smyth's strict inequality applies below $\theta_0$ in multiplicative measure.
Along those records the lower bound $I_s(F)/\mu-1$ diverges, while a positive gap bounds the powers and the complementary tail uniformly.
This checks both directions for the total natural logarithmic measure, including constants, content and repeated roots.

For $d=2^j$ with $j\ge1$, the degree of the primitive $2d$-th root is $d$ and orthogonality gives squared norm $d\sum_l m_l^2$.
The lattice points on the sphere of squared radius $d$ are exactly the $2d$ signed basis vectors, all torsion.
The separated Gaussian comparison in v1 thus gives $1\le S_s/(2d)\le1+O_s(de^{-sd})$.
Taking $\epsilon=1/2$ in (1) gives limit one for both total variations divided by $2d$ and limit zero for the normalized positive variation.
For the absolute Fourier comparison I checked the loss $3b$ in the translated factor and the maximum $16e^{18s}/3$ of $e^{6s}z^{2/3}-z/6$ on $z\ge0$.
These give a nonnegative product with gain at least $(1+c_s)^{d/2}$ at zero, with $c_s$ as in v1.
The finite Fejér means are bounded by the absolute frequency sum because the multiplier lies in $[0,1]$.
Even omitting the constant mode costs only the exponentially small term in (14).
Summing the absolute differences separately for each nonzero frequency would recover its full absolute coefficient by telescoping the Gaussian multipliers.
This explains the loss on the cyclotomic family and leaves the critical signed sum uncontrolled independently of $S_s$.

### Source evidence and review scope

The local source records support the conventions and established inputs at the scopes bound below.
I accept AD99 Theorem 1.6 at fixed rank two, Smy71 under its strict threshold and the cyclotomic degree formula at the recorded statement and applicability scopes.
I checked the local height and root formulas, including the leading term and boundary zeros, and the determinant calculation independently of the numerical counting theorem in LM04.
The sentence about positive rationals there supplies no premise.
I found no unresolved source issue affecting these uses.
I used the retained inspections and did not re-audit the original publications.

After my mathematical checks I compared the relevant findings for v1 in [R3204](Yin_R_G3204_v1.md#finding) and [R3209](Yin_R_G3209_v1.md#finding), for v2 in [R3206](Yin_R_G3206_v1.md#finding) and [R3207](Yin_R_G3207_v1.md#finding), and for v3 in [R3210](Yin_R_G3210_v1.md#finding) and [R3211](Yin_R_G3211_v1.md#finding).
I also checked the periodization passage in [R1584](Yin_R_G1584_v1.md#finding) and the strict minima passage in [R1890](Yin_R_G1890_v1.md#finding).
Those comparisons concern the fixed inputs only.
The present finding supplies no degree-independent bound for the normalized weight and selects no Claim assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v4, statement](../../claims/Yin_C_G1023_v4.md#statement) | I checked (1) through (4), their quantifiers, both functions, both total variations and the linked record family. |
| [Finding](#finding) | [C1023 v4, heat](../../claims/Yin_C_G1023_v4.md#heat) | I checked (5) and (6), the zero limit, differentiation, boundary signs and the spatial origin. |
| [Finding](#finding) | [C1023 v4, small](../../claims/Yin_C_G1023_v4.md#small) | I checked the three radius ranges, the simultaneous constants in (8) and the norm product in (7). |
| [Finding](#finding) | [C1023 v4, weights](../../claims/Yin_C_G1023_v4.md#weights) | I checked (9) through (11), including the order of the four weights and the record comparison. |
| [Finding](#finding) | [C1023 v4, caps](../../claims/Yin_C_G1023_v4.md#caps) | I checked separation, lifting, cap occupancy, cap area and the uniform gamma estimate in (12) and (13). |
| [Finding](#finding) | [C1023 v4, large](../../claims/Yin_C_G1023_v4.md#large) | I checked both strict ratios in (14), the constant mode, the limit and the integrated frequency tail. |
| [Finding](#finding) | [C1023 v4, middle](../../claims/Yin_C_G1023_v4.md#middle) | I checked (15), the choice of cutoffs, the intermediate interval and the variation identity (16). |
| [Finding](#finding) | [C1023 v4, scales](../../claims/Yin_C_G1023_v4.md#scales) | I checked (17) and (18), both improper endpoints, the dyadic series, the two tails and the lower bound in (2). |
| [Finding](#finding) | [C1023 v4, limits](../../claims/Yin_C_G1023_v4.md#limits) | I checked division by the order torsion, the gap implications, bounded degrees and the cyclotomic limit. |
| [Finding](#finding) | [C1023 v4, origin](../../claims/Yin_C_G1023_v4.md#origin) | I checked the stated cost of the absolute Fourier estimate as context for the signed differences. |
| [Finding](#finding) | [C1023 v1, statement](../../claims/Yin_C_G1023_v1.md#statement) | I matched the embedding, block weights, Fourier convention and normalized order sum. |
| [Finding](#finding) | [C1023 v1, lattice](../../claims/Yin_C_G1023_v1.md#lattice) | I checked full rank, Gaussian summability and finiteness of the torsion subgroup. |
| [Finding](#finding) | [C1023 v1, cyclotomic](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the power basis, exact torsion count and the limit in (4). |
| [Finding](#finding) | [C1023 v1, period](../../claims/Yin_C_G1023_v1.md#period) | I checked finite Fourier means and their limit in the comparison by absolute values. |
| [Finding](#finding) | [C1023 v1, factor](../../claims/Yin_C_G1023_v1.md#factor) | I checked the positive translated factor and its gain at zero. |
| [Finding](#finding) | [C1023 v1, fourier](../../claims/Yin_C_G1023_v1.md#fourier) | I checked the exponential lower bound used in the cyclotomic comparison. |
| [Finding](#finding) | [C926 v5, gaussians](../../claims/Yin_C_G0926_v5.md#gaussians) | I matched the Gaussian scale and the dual in the full real span. |
| [Finding](#finding) | [C926 v5, duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked the periodization identity at a general shift and at zero. |
| [Finding](#finding) | [C589 v1, Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | I checked the one-dimensional Gaussian transform used in periodization. |
| [Finding](#finding) | [C914 v26, Fourier coefficient](../../claims/Yin_C_G0914_v26.md#uniform) | I checked the unfolding of the Gaussian coefficient on a fundamental cell. |
| [Finding](#finding) | [C1023 v2, statement](../../claims/Yin_C_G1023_v2.md#statement) | I checked the degree multiplier in the height and the threshold for independent elements. |
| [Finding](#finding) | [C1023 v2, orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the generating field, the range of orders, the torsion divisor and (3) and (4). |
| [Finding](#finding) | [C1023 v2, count](../../claims/Yin_C_G1023_v2.md#count) | I checked the determinant bound, the partition and the exponent in (5). |
| [Finding](#finding) | [C1023 v2, direction](../../claims/Yin_C_G1023_v2.md#direction) | I checked rank two separation and the classification of dependent elements. |
| [Finding](#finding) | [C1023 v2, tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked the integral height comparison, the complementary sum and the powers lying in the order. |
| [Finding](#finding) | [C1023 v2, integral](../../claims/Yin_C_G1023_v2.md#integral) | I checked both uniform integral bounds and the lower sum error. |
| [Finding](#finding) | [C1023 v2, gap](../../claims/Yin_C_G1023_v2.md#gap) | I checked the two implications for total logarithmic measure. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima reduction, unit property and reciprocal threshold. |
| [Finding](#finding) | [C1023 v3, statement](../../claims/Yin_C_G1023_v3.md#statement) | I matched the variance in (1), the common time and the absolute endpoint above the threshold. |
| [Finding](#finding) | [C1023 v3, tail](../../claims/Yin_C_G1023_v3.md#tail) | I checked the tangent bound and the interval for its slope. |
| [Finding](#finding) | [C1023 v3, bounds](../../claims/Yin_C_G1023_v3.md#bounds) | I checked the one-dimensional and two-dimensional maxima and their strict margins. |
| [Finding](#finding) | [C1023 v3, scaled](../../claims/Yin_C_G1023_v3.md#scaled) | I checked the interpolation and the power of the radius below one. |
| [Finding](#finding) | [C1023 v3, extensions](../../claims/Yin_C_G1023_v3.md#extensions) | I checked both outer ranges and the positive extension past the endpoint. |
| [Finding](#finding) | [C1023 v3, weighted](../../claims/Yin_C_G1023_v3.md#weighted) | I checked the uniform approximation for a fixed positive lower time. |
| [Finding](#finding) | [C1023 v3, sum](../../claims/Yin_C_G1023_v3.md#sum) | I checked multiplication over places and the uniform height sum in (6). |
| [Finding](#finding) | [G0002, contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original question with the total measure used in the two gap implications. |
| [Finding](#finding) | [BGH21, normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degrees and the minimal polynomial formula in v5, Section 2, page 4. |
| [Finding](#finding) | [AD99, inspection scope](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published edition and inspection scope on pages 145–148. |
| [Finding](#finding) | [AD99, product of heights](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked Theorem 1.6 for two independent numbers with the simultaneous degree. |
| [Finding](#finding) | [LM04, Theorem 1](../literature/LM04/Yin_U001.md#lm04-u001) | I checked the comparison with Theorem 1 on page 279 at the trivial multiplier. |
| [Finding](#finding) | [LM04, Vandermonde determinant](../literature/LM04/Yin_U001.md#vandermonde) | I checked the source of the determinant method on pages 284–285. |
| [Finding](#finding) | [LM04, rational](../literature/LM04/Yin_U001.md#rational) | I checked that the sentence on page 277 has no role in the height calculation. |
| [Finding](#finding) | [Smy71, inspection scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the inspection of pages 169–175 and its endpoint qualification. |
| [Finding](#finding) | [Smy71, reciprocity theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the hypotheses and strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Mil22, cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the degree of a primitive root of unity. |
| [Finding](#finding) | [DTU17, edition](../literature/DTU17/readme.md#edition) | I matched the Fejér kernel index and angle on page 15 of v3. |
| [Finding](#finding) | [Smy08, height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked multiplicities, leading coefficient and the distinction between height and total measure. |
| [Finding](#finding) | [Den09, Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral convention in v1, pages 1–2. |
| [Finding](#finding) | [Den09, root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction after removal of zero roots. |
| [Finding](#finding) | [Hay59, centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the integrable boundary terms on pages 3–4. |
