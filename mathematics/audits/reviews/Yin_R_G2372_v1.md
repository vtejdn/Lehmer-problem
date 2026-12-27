---
author: Yin
---

# Independent review of two-power sampling and the two minimum lengths

## Finding

I found no mathematical gap in the [statement and proof of C943 v4](../../claims/Yin_C_G0943_v4.md#statement) at the input scopes below.
The width estimate holds for individual rows, the transfer is uniform at each fixed law in both stated ranges, and the torsion example attains both claimed minima.
The simultaneous upper construction in (11) remains open.
This intermediate review makes no Task decision.

I completed this review for Sheng Yin (Yin) at 2026-12-27T20:00 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in proof development and received no development dialogue or author defense.
I checked the entire 35,004-byte working file with SHA-256 `38C38DDDA334A3C97C9D0E97C89A32AF52AA3CB3B854112C161CB7E583278350`.
I formed my first findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories and selectors withheld.
I then compared the fixed input decisions, review findings and source evidence with the uses identified below.

### Records and the length cutoff

The ceiling $\log 2$ gives finitely many integer coefficient lists in each bounded degree by the bounds $2\binom ji$ at degree $j$.
Failure of the unrestricted gap would therefore force infinitely many strict decreases with degrees tending to infinity.
Below the ceiling, both nonzero endpoint coefficients have modulus one after removable zero roots are excluded by strictness.
Additivity and nonnegativity force irreducibility, positive measure excludes torsion and Smyth's strict threshold gives reciprocity on the tail.
If $L=\mathbb Q(\alpha^a)$ were a proper subfield of $K=\mathbb Q(\alpha)$, the extensions of each embedding of $L$ would give equal moduli for the images of $\alpha$.
Thus for $\gamma=N_{K/L}\alpha$ one has $[L:\mathbb Q(\gamma)]m(P_\gamma)=\mu$, contradicting strict decrease at degree $d$.
Equality of the fields gives the full distinct list of conjugates at every positive power.
The unit norm and the centered Jensen formula give $\sum t_j^+=\sum(-t_j)^+=\mu$, with zero contribution from circle roots, so $m(P_a)=a\mu$ and the mean of $|t_j|$ is $2h$.

If an annihilator has bounded length, its nontorsion part is divisible by the primitive minimal polynomial of $\alpha$.
C345 v1004 gives a positive lower bound depending only on that length, contradicting $\mu\to0$.
In the alternative C944 v6 application the term bound is fixed along a putative bounded subsequence, the ratios are rational and the primitive integer coefficient height is the logarithm of the maximum modulus.
Degree preservation gives $l=1$ and $\log D\sim\log d$ there, so (1) forces that modulus to grow at least as a positive power of $d$ even with vanishing subsums.
Either argument gives $\lambda_*(P)\to\infty$.
The growing range retains its own strict cutoff $s^2<\lambda_*(P)$.

### Width and the two scores

For (S) the unit and power hypotheses suffice without reciprocity.
The extreme coefficient of $R_B$ is nonzero, its length is at most $s^2$, and the positive differences of occupied exponents give at most $\binom{s}{2}$ gaps starting from zero.
For each nonempty positive tail $T_i$ the substitution $z\mapsto z^k$ preserves its length and prevents vanishing at $\alpha$ by the strict cutoff.
Thus $T_i(\alpha^k)$ is a nonzero algebraic integer and its absolute norm is at least one.
Inside the circle the logarithmic bound uses $m_i k t_j$ and outside it the remainder uses $m_{i-1} k t_j$, also valid at $t_j=0$.
Indeed the exterior upper bound for the modulus is $(1+s^2)\exp(x(R_B(\alpha_j^k))+m_{i-1}kt_j)$.
The nonnegative sum of the tail logarithms is at most
\[
 d\big(\log(1+s^2)+2A_k(B)\big)-(m_i-m_{i-1})k\mu .
\]
Summing the resulting gap bounds gives the lower estimate.
The direct bound $s^2 e^{kW|t_j|}$ gives the upper estimate after halving the positive logarithm and averaging.
For width zero the score is $\log s$ and the left side of the lower estimate vanishes.

Zeroing exceptional scores removes exactly $\lambda q(\mathcal E)$ from the finite cost and at most that amount from the circle cost at the same law.
This gives the direction of (T).
Translating each remaining row leaves both products and the circle modulus invariant, and the original count vectors still impose the means.
The scalar map $r\mapsto\log\max(1,r)$ is 1-Lipschitz, so the reverse triangle inequality gives the same bound for $x$ on the complex plane.
At $v=W|t_j|\le1$ the product change is at most $s^2(e^{2v}-1)$, with $(e^2-1)/2<4$ after using the chord and the factor $1/2$.
For $v>1$ the larger score is bounded by $\log s+v/2\le4s^2v$.
Since every retained width is at most $a/h$, averaging the maximum error costs $8s^2a$ independently of tuple size.

### Uniform comparison

Strict exceedance allows the pointwise minimum at zero or a score, with measurable tie breaking and a finite linear program for each finite envelope choice.
Moving all scores by at most $\eta$ allows a threshold increase of $\eta$ in either direction.
The empirical optimum is thus 1-Lipschitz in the maximum norm and bounded by $\lambda$.
The quantile grid in C943 v3 bounds the expected supremum of the distribution error by $1/m+\sqrt{(m+1)/(4R)}$ through monotonicity and the sum of the grid variances.
This includes atoms and unbounded ranges of finite score lists.
Applying it at each point of both measures costs $2\epsilon_{R,m}$.

For $J=Rs$ signed summands the coordinate Lipschitz constant is $2\pi$ in turns, including repeated exponents and constant dummy scores.
The product of normalized Fejér kernels costs at most $2\pi J(1+\log M)/M$ for each measure by the first moment bound.
There are fewer than $(2M)^J$ characters with coefficient moduli at most $\lambda$.
Substitution gives $|n|h\le aJM$ and all exact zero frequencies cancel before estimating the rest.
For $n>0$ the product $\prod_{i\ne j}|\alpha_i^n-\alpha_j^n|$ over ordered pairs is the absolute value of the nonzero integer discriminant of $P_n$.
In the reflected calculation of v3 the diagonal costs at most $d\log(d+1)$ and damping costs $d-1$.
Keeping the first nonnegative series term and undoing the radial contraction adds at most $2n\mu/d$ to the damped bound after normalization, giving precisely $E_d(nh)$.
Conjugation handles negative frequencies.
These estimates give (9) independently of $q$, the support size and the absolute location of every row.

At fixed $s,\lambda$ the record limit comes first, then the kernel limit, then the empirical limit with $m=\lceil R^{1/3}\rceil$.
In (2) put $L=\min(\log d,\log k)$.
With the displayed growing choices the empirical error is $O((\log s)^{-1/3})$ and the kernel error is $O(\log J/J)$.
Here $s^2a=O(s^4/\sqrt k)=o(1)$ and $\log(\lambda(2M)^J)=o(L)$.
Since $JM=J^3$, we get $aJM\le\exp(-L/2+o(L))$.
The decreasing function $(1+\log(d+1))/d$ costs at most $\exp(-L+o(L))$.
Thus $E_d(aJM)\le\exp(-L/4+o(L))$, enough even after summing all characters.
Uniformity permits the final infimum over laws.

### Intervals, divergence and the number of factors

The limits $h\sqrt k\to0$ and $s^3/\sqrt k\to0$ justify rounding both lengths and give $hL_\pm\to0$.
At $L_-$ the upper estimate gives $\log s+\sqrt k/2\le\sqrt k$ eventually.
At $L_+$ the proportion of offsets splitting a retained row is at most $W/L_+\le a/(hL_+)=O(1/s)$.
Averaging selects one offset before any envelope is chosen.
Returning $s e_i$ with probability $b_i/s$ preserves the entire conditional mean $b$ and uses the permission to exceed original multiplicities.
An exceptional row already pays the full penalty, so the possible increase comes only from the other split rows.
Summing counts within an interval gives its mass $p(I)$ and, for positive mass, the required conditional means $sp_i/p(I)$.
The conditional programs share one envelope and (3) concerns the longer length only.

Both minima exist by positive integer length, and further binomial multiplication is allowed up to sign for either choice.
Thus (10) holds even for varying completions.
For $k>1$ the different measures distinguish the two irreducibles, and additivity gives $(1+k)\mu\to0$.
Divisibility gives $\Lambda\ge\lambda_*(P)$ and the coefficient mean gives both evaluations in (4), with no corresponding implication for quadratic products.

I checked the constant-entry case of C943 v1 used in v3.
For samples of bounded joint height, the division test and the squared norm estimate for the mean of the kernels give a uniform bound $b$ on the number of denominator labels at each position.
Independent groups of $b+1$ draws would produce too many distinct labels if the uncovered mass exceeded the chosen tolerance at a position.
Hence a probability above $1/2$ of low height yields one product fixed before averaging, forcing $s\le L_*+s/4$, impossible for $s>4L_*/3$.
The constants depend only on the height bound.
For individual height at most $K$, each reciprocal binomial logarithm has tail at most $e^{-y}$, giving the uniform integral cost $\delta(1+\log(1/\delta))$ per factor on a set of mass $\delta$.
For envelope integral at most $H$, fix $r=r(H+1)$ first and then take $\delta(H,K)$ as in v3.
The sampling obstruction gives $(\log s+K/\delta)e\ge K(1-2^{-1/r})-H$ for the ordinary mean violation $e$.
Taking the lower limit in $s$ before increasing $K$ proves (9a) uniformly.
This uses the constant-entry multiplier and the binomial minimum alone.
Now (T) forces divergence of the finite cost.
The proposed $k=\lfloor\mu^{-1/2}\rfloor$ tends to infinity with $k\mu\to0$.
The proposed $s$ satisfies (2) since $\sqrt L(\log L)^5=o(L)$ and $\lambda_*(P)^{2/3}<\lambda_*(P)$ eventually.
A single pair satisfying (11) would give bounded cost by the union bound.

For (12) the two copied portions of the final coefficient list are disjoint since $T_r+1\ge T_{j-1}+1+n_j$.
If $2n_j>T_{j-1}$, their preimages cover all $T_{j-1}+1$ positions by integrality, contradicting strict improvement over the shorter prefix.
Iteration yields the stated width even for $r=0$.
The initial widths $d,2d$ give the claimed sufficient condition for v3 (10) by bounding the weighted truncated distance by $hT_r$.
No growth bound on $r$ follows.

### Torsion orders and exact minima

Every common prime divisor of two orders would divide $L$ in the construction of (13).
Each order is one modulo $L$, so no such prime exists.
The orders lie between $N_t$ and $2N_t$ and are prime to $t$.
Reduction modulo $L$ and the size bound give $b_0+\sum_{i=1}^t b_i=0$, and successive division and reduction modulo $R$ give $b_i=0$ for every $i$.
Consequently the digits $0,1,2$ give distinct exponents in $F_t$ and length $4^t$.
The nonidentity grids are disjoint, simple, inversion invariant and permuted by powering.
Their geometric sums give the stated monic reciprocal polynomial and all roots in both products have modulus one.
The double zeros of $F_t$ give the mean and derivative identities by linearity.

For a putative shorter binomial completion the Euler derivatives at one give an invertible Vandermonde system if $r\ge w$, forcing $r<w<4^t$.
This bounds the dimension in (14) independently of the sizes of the extra exponents.
A nonzero intersection in (15) makes the projected basis rows dependent.
A minimal dependent family of size $v$ gives integral coefficients by maximal minors, including the single zero projection with coefficient one.
Independence before projection gives a nonzero combination supported on the first $t+1$ coordinates with entries bounded by $v!(2t)^v\le H_t$.
Its numerical value is zero, contradicting (13).

Thus the initial directions extend to a basis of the quotient by $V$.
Clearing denominators preserves its kernel.
Every collision in the expanded identity persists, and distinct numerical powers stay distinct since $V\subseteq\ker\pi$.
In particular $\ell(G^\sharp)=\ell(G)$.
At $X_i=1$ the squared factor kills both the right side and its derivative.
The remaining Laurent ring is a domain and the multiplier involving only $X_0$ survives, giving both vanishing conditions on $G^\sharp$.

The slice equations exclude one or two occupied exponents.
Four or more slices suffice by induction from the integral base case.
For three slices every coefficient triple is an integer multiple of one primitive kernel generator by Bézout's identity.
All three coordinates are nonzero and sum to zero, so the sum of their absolute values is even and at least four.
The common integral polynomial inherits the other vanishing conditions, proving the bound $4^t$ and hence binomial minimality.
For the cyclotomic minimum the squared lcm binomial is an allowed completion of length four.
Two cancelling units at distinct exponents have nonzero Euler derivative, and three cancelling units have two values linearly independent over $\mathbb R$.
A vanishing Euler derivative in the latter case forces all three exponents equal, impossible with consistent signs.
One term cannot vanish, so the lower bound is exact.

### Comparison on all torsion roots

The second-power exception disappears since $A_t(B)\le\log s\le\sqrt t$ eventually.
For a nonzero substituted frequency divisible by $n_i$, comparability bounds the quotient by $2tU$.
Subtracting this multiple uses coefficients bounded by $(1+2t)U$, so (13) forces the representation onto that single index.
Summing the complete grids and subtracting one point per grid gives (17) with denominator $\sum_i(n_i-1)$.
The original digits give $U=2JM$, so the same kernel and empirical estimates give (18).
At fixed sizes the grid limit precedes the other limits.
In the growing range $J\log(2M)=o(\log t)$ implies $JM=t^{o(1)}$, hence $2(1+2t)JM\le H_t$ eventually and the last error is $t^{-1+o(1)}$.
For the maximum of a fixed tuple, the same coordinate bound and range $[0,\log s]$ suffice directly, including $s=1$.
Binomial minimality supplies (9a) for $F_t$ and (6) transfers divergence.
The degree of $F_t$ is $2(d_t+t)$, the lists coincide up to permutation and every base root has a length-two annihilator.
The example tests reducible measure-zero inputs with binomial minimality.
It supplies neither shrinking positive records nor a shortest cyclotomic completion of growing length.

### Source evidence and limits

I found the direct source identifications adequate for these uses.
I matched the proof prefixes through the last sentence and one line feed of C943 v1, C943 v3, C933 v35, C345 v1004 and C944 v6 to the digests in R2351, R2362, R1890, R2347 and R2359 respectively.
I used R2351 for the underlying pair and torsion divisor inputs, including its direct check of the forward pair estimate.
I used the total logarithmic convention of Den09 and the centered corollary (1.2) of Hay59 with nonzero center value.
Division by degree enters $h$ only.
The strict multiplicative inequality in Smy71 applies to the monic irreducible minimizer with root different from zero and one.

For C345 v1004 I used the first assertion of Theorem A on page 2 of Nguyen-Dang, Hexagon 2612.05226v1, at the scope assembled in R2347.
It concerns each fixed irreducible Laurent input free of torsion factors over $\mathbb Q$, permits nonprimitive columns and removes torsion after specialization.
The finite parent lists at bounded length allow separate thresholds.
The positive measure estimate uses Dob06 for the whole short multiple and the Lawton limit for a fixed polynomial.
I matched the digests of Ser26 U001 and ND26 U001 through U005 to R2334, R2337, R2340, R2338, R2339 and R2341 respectively.
R2341 treats the earlier theorems as hypotheses.
The complementary checks cover the asymmetric bound, single-orbit ramification with C940 replacing the defective critical-radius induction, the discriminant and cover estimates and the common plane.
The extra rational scalar claim in JP18 is unused.

For the alternative C944 v6 argument I retained the separate inputs on varying fields, plane construction and relative ramification used by R2359.
The rational-base height estimate uses the absolute constant justified in AD07 U001.
Both length arguments retain the two-step Witt specialization at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the reported external kernel checks and the assumed correspondence of the export to that release.
J218 checks references only.
I used the cited local source inspections and fixed reviews at their recorded scopes.
I did not re-audit the original source proofs, compile formal code, repeat kernel checks or verify the export independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0943_v4.md#origin) | I checked the role of the common center in the earlier comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0943_v4.md#statement) | I checked all hypotheses, quantifiers, both ranges and both minima. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0943_v4.md#powers) | I checked the fields, total measures and both length arguments. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0943_v4.md#width) | I checked every tail norm, the gap sum and both estimates in (S). |
| [Finding](#finding) | [Scores](../../claims/Yin_C_G0943_v4.md#scores) | I checked the exceptional costs, shifts and simultaneous bound (8). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0943_v4.md#comparison) | I checked (9), both limit orders and uniformity before minimization. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0943_v4.md#intervals) | I checked both lengths, the offset, conditional means and (3). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0943_v4.md#application) | I checked (4), (10), divergence and the sufficient condition (11). |
| [Finding](#finding) | [Factor count](../../claims/Yin_C_G0943_v4.md#factors) | I checked the end coefficients, strict prefix comparison and (12). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0943_v4.md#orders) | I checked (13), coprimality, the lists and all multiplicities. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0943_v4.md#lifting) | I checked the minors, quotient, length preservation and differentiation. |
| [Finding](#finding) | [Slices](../../claims/Yin_C_G0943_v4.md#slices) | I checked the three-slice case and both sharp bounds in (5). |
| [Finding](#finding) | [Full grids](../../claims/Yin_C_G0943_v4.md#grids) | I checked (17), (18), both ranges of (6) and fixed tuple maxima. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0943_v4.md#limits) | I checked the degree, annihilator and scope of the torsion example. |
| [Finding](#finding) | [C943 v3](../../claims/Yin_C_G0943_v3.md#statement) | I matched the costs, (9a) and the earlier hypothesis (10). |
| [Finding](#finding) | [Row laws](../../claims/Yin_C_G0943_v3.md#means) | I checked the signs, admissible counts and finite support. |
| [Finding](#finding) | [Pointwise minimization](../../claims/Yin_C_G0943_v3.md#duality) | I checked (13) with strict exceedance and measurable ties. |
| [Finding](#finding) | [Phase bound](../../claims/Yin_C_G0943_v3.md#records) | I checked the discriminant estimate (26) at every nonzero frequency. |
| [Finding](#finding) | [Empirical estimate](../../claims/Yin_C_G0943_v3.md#finite) | I checked (28) for arbitrary finite score laws. |
| [Finding](#finding) | [Product kernels](../../claims/Yin_C_G0943_v3.md#rate) | I checked the angular terms of (28a) after individual translations. |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G0943_v3.md#tails) | I checked (29) and (30) with the order of the two limits. |
| [Finding](#finding) | [C943 v3 decision](../../claims/Yin_C_G0943_v3.md#decision-common-law-and-finite-test) | I confirmed the selected evidence for these inputs. |
| [Finding](#finding) | [C943 v1](../../claims/Yin_C_G0943_v1.md#statement) | I matched the constant-entry multiplier and (4)–(5). |
| [Finding](#finding) | [Fractions](../../claims/Yin_C_G0943_v1.md#fractions) | I checked the bounded binomial presentation used for rows. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0943_v1.md#division) | I checked the common residue for the strict kernel test. |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G0943_v1.md#frequencies) | I checked the uniform count at each position. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0943_v1.md#product) | I checked simultaneous clearing with repeated factors. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0943_v1.md#sampling) | I checked the independent groups and the product fixed before averaging. |
| [Finding](#finding) | [C943 v1 decision](../../claims/Yin_C_G0943_v1.md#decision-lists-and-independent-samples) | I confirmed the selection for the sampling input. |
| [Finding](#finding) | [C943 v2](../../claims/Yin_C_G0943_v2.md#statement) | I checked the geometric-sum comparison as context only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, reciprocity and the relative norm. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the evidence selected for strict records. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked the first conclusion of (3) for nontorsion roots. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0345_v1004.md#source) | I matched the precise premise (4) and its inspection limits. |
| [Finding](#finding) | [Test line](../../claims/Yin_C_G0345_v1004.md#line) | I checked the order of the fixed-input choices. |
| [Finding](#finding) | [Finite parents](../../claims/Yin_C_G0345_v1004.md#descent) | I checked dependence on the original length bound. |
| [Finding](#finding) | [Positive measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the whole short multiple and fixed specialization limit. |
| [Finding](#finding) | [Length consequence](../../claims/Yin_C_G0345_v1004.md#poles) | I checked the bounded subsequence contradiction. |
| [Finding](#finding) | [C345 decision](../../claims/Yin_C_G0345_v1004.md#decision-uniform-divisors-and-binomial-multiples) | I confirmed the supporting source findings. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I checked the alternative use of (1) with fixed term count. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the degree comparison on strict records. |
| [Finding](#finding) | [Coefficient height](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the minimal sublist and primitive coefficient conclusion. |
| [Finding](#finding) | [C944 decision](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I confirmed the reviewed inputs for this alternative. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted domain and normalization only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the total logarithmic integral and root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and circle zeros. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict inequality on page 169. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor and the torsion criterion. |
| [Finding](#finding) | [Dob06 U001](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked the collected term count for the whole polynomial. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the recorded scope of Theorem 14. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#rational-base) | I checked the auxiliary field and absolute constant. |
| [Finding](#finding) | [ND26 limits](../literature/ND26/readme.md#independent) | I matched the section reviews and their qualifications. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the asymmetric input and its dependence on Witt vanishing. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002) | I checked the scope of the orbit argument. |
| [Finding](#finding) | [Local evidence](../literature/ND26/Yin_U002.md#nd26-u002-local-sources) | I checked the supplementary source scope for the finite places. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003) | I checked the cover and discriminant input scope. |
| [Finding](#finding) | [Local discriminant](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the integral lattice comparison in (4.4). |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004) | I checked the scope of the simultaneous plane assertion. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005) | I identified the hypotheses left to the earlier sections. |
| [Finding](#finding) | [Theorem A](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the first assertion and the order of torsion removal. |
| [Finding](#finding) | [Assembly inputs](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I checked the separate support required by the descent. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001) | I checked the identity of the two-step input. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build and correspondence assumptions. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I checked what the recorded traversal establishes. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the closed-disc replacement for (3.11). |
| [Finding](#finding) | [Che09b U001](../literature/Che09b/Yin_U001.md#increment) | I checked which earlier zeros the printed step omits. |
| [Finding](#finding) | [JP18 U001](../literature/JP18/Yin_U001.md#scalar) | I verified the scope of the unused scalar assertion. |
| [Finding](#finding) | [R2351](Yin_R_G2351_v1.md#finding) | I used the pair and torsion divisor checks for the constant-entry argument. |
| [Finding](#finding) | [R2362](Yin_R_G2362_v1.md#finding) | I matched the coverage of (9a), (26), (28) and (28a). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the coverage of strict records and all powers. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the combined source scope supporting length escape. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked the alternative height argument and its assumed inputs. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I identified the relative estimate used through C944 v5. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked the scope of the extension to varying coefficient fields. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I identified the geometric width and plane construction used in v6. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I checked the coverage of the varying-field degree estimate. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the limits of the Witt transcription and export comparison. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the scope of (2.1) given that transcription. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I checked independent coverage of the closed-disc count. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I checked the replacement used for single-orbit ramification. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I checked coverage of the relative discriminant and cyclic covers. |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I checked the geometric scope for the common plane. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I checked the conditional scope of the final assembly. |
