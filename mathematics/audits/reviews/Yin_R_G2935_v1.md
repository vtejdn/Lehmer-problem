---
author: Yin
---

# The height correction for the inverse under a common unit adjustment

## Finding

I found no mathematical gap in the full [C992 v22 argument](../../claims/Yin_C_G0992_v22.md#statement), including the trace application and the simultaneous choice of the parameter for each fixed input.
The correction in (2) counts each distinct pole once.
Both inverse costs in (7) have this correction when the starting polynomial is nonconstant.

I performed this initial independent review for Sheng Yin at 2026-12-30T18:05 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G0992_v22.md` at SHA-256 `62BF847C092CA3081BD247333B1999465B365A0C5FFE87CA79CF13244DCC1E58`.
The assignment supplied the review questions, the objective and earlier adoption metadata.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then checked the applicable input decisions, earlier findings and local source evidence.
I used no development dialogue or author defense.
This review concerns the intermediate Claim only and gives no Task verdict.

### Existence and distribution over the fixed field

For every $c$ choose a nonzero $d_c\in\mathcal O_K$ with $d_cc\in\mathcal O_K$.
Apply C992 v20 (1) to the entire list of pairs $(d_c,d_cc)$.
Subtracting the order of $d_c$ from the resulting minimum gives (1), including $c=0$.
Under further extension each finite order scales by the relative ramification index, so the equality also descends to $K(\theta)$.
Its right side is finite, which excludes $\theta=-c$ and the corresponding equality under every embedding.
Taking tolerances tending to zero produces a sequence of positive heights without a degree restriction.

Put $N=[K(\theta):K]$.
Bounded $N$ along a subsequence would bound the rational degree and the product $\prod_\alpha\max(1,|\alpha|)$ over the rational conjugates.
The elementary symmetric functions would then bound all coefficients of the monic integral minimal polynomials.
The finite list so obtained has positive minimum height among its nontorsion units by the finite power argument in C933 v238.
Thus $N$ tends to infinity.
Over each embedding $\sigma$ of $K$ the $N$ extensions give the distinct roots of the embedded relative minimal polynomial, and any larger ambient field repeats each extension equally often.
For $A_\sigma=N^{-1}\sum_i|s_i|$ the unit norm gives $\mathbb E_\sigma A_\sigma=2h(\theta)$.
Since $K$ is fixed, each $A_\sigma$ tends to zero.

For $0<b<1$ the series is absolutely summable for each finite list.
Integrating the two displayed exponential functions up to $\min(s_i,s_j)$ gives $e^{-k|s_i-s_j|}$.
Hence each angular quadratic form is nonnegative separately over each $\sigma$.
Off the diagonal set $w=e^{-|s_i-s_j|}u_i\bar u_j$.
The identity $|1-bw|^2-b|1-w|^2=(1-b)(1-b|w|^2)$ and $|1-w|=e^{-\max(s_i,s_j)}|x_i-x_j|$ give exactly the stated upper bound.
The ordered sum of log distances is the log modulus of the relative polynomial discriminant.
The coefficients of the relative minimal polynomial are algebraic integers in $K$ because they are symmetric functions of integral roots, and separability makes the discriminant nonzero.
The norm of the discriminant therefore gives a nonnegative mean log modulus over $K$.
Only the mean needs this sign.
The normalized sum of the off-diagonal maxima is at most $2A_\sigma$, giving the mean error $4h(\theta)$, and the diagonal contributes $-\log(1-b)/N$.

For fixed $k$ the normalized quadratic form differs from the squared phase mean by at most $2kA_\sigma$.
Keeping its term in the nonnegative series bounds the upper limit of the mean squared phase coefficient by $-k\log b/(2b^k)$.
Letting $b$ increase to one proves vanishing at every fixed embedding.
The convolution kernels have mass one and vanishing mass off every neighborhood of one, giving uniform approximation on the circle.
For any cutoff $\delta>0$ the exceptional fraction with $|s_i|>\delta$ is at most $A_\sigma/\delta$, and the logarithmic growth term there costs at most a constant times $A_\sigma$.
Uniform continuity on the remaining annulus followed by $\delta\downarrow0$ proves the required extension to continuous tests of logarithmic growth.

### Clearing the poles and computing the sign

At $z_0=-\sigma c$ the polynomial $P(z_0,X)$ is $B_c^\sigma(X)\prod_{a\ne c}(\sigma a-\sigma c)$.
It is nonzero by injectivity and the hypotheses on the numerators.
A nonzero coefficient stays nonzero nearby.
Away from the poles the positive lower bound for $|Q|$ locally permits even an identically zero specialization of $P$.

For a normalized linear factor $aX+bY$ with $b\ne0$, centered Jensen at radius one gives $\log\max(|a|,|b|)$, including a boundary root.
For $b=0$ the modulus on the circle is $|a|$.
The product of any limiting tuple of normalized linear factors is a nonzero homogeneous polynomial.
Convergence to a nonzero form therefore bounds the scalar above and away from zero in modulus along the extracted subsequence.
The sum of the factor means and log scalar modulus has the same limit on every such convergent subsequence, including when a factor becomes constant at $Y=1$.
This verifies the lower bound for (3) through degree drops.
For $0<\delta\le1$ the upper comparison $\log(|P(z_0,X)|+\delta)$ lies between the integrable log modulus and a bounded function.
Dominated convergence gives the matching upper bound.
At infinity the polynomial upper bound and the monic $Q$ give the claimed growth.
On the parameter circle the only singularities left after subtracting $\log|Q|$ are integrable logarithms at its simple boundary zeros.

For $L$ containing $K,\theta$, the embedding mean of $\log|\tau(\theta+c)|$ equals the log absolute norm divided by $[L:\mathbb Q]$.
The fractional ideal norm uses the signed sum of the integer exponents times $\log N\mathfrak p$.
By (1) these are the nonpositive exponents $\min(0,\operatorname{ord}_{\mathfrak p}c)$, giving $-h_{\rm fin}(c)$ in (4), also zero for $c=0$.
Thus subtracting the sampled log denominator adds $\sum_c h_{\rm fin}(c)$.
The limiting mean of $U_\sigma$ equals the boundary mean of $I(F_z^\sigma)$ plus the boundary mean of $\log|Q|$.
The latter contributes $\sum_c\mathbb E_\sigma\log^+|\sigma c|$ by the linear factor formula.
Together these give precisely (2), with both complex embeddings counted and the parameter fixed under the action on the data.

### The two inverse costs

At $\eta^{-1}$ the inner geometric sum in (5) equals $T$ for $\xi=\eta$ and zero otherwise.
Thus every class has a nonzero indicator $R_c$ and their sum is one by the degree bound.
All $T$ distinct points annihilate $(e-c)R_c$, giving divisibility by $G=1-X^T$.
Splitting $e+z$ as in (6) gives the positive sign of $G B_z$.
Each numerator for $D_z$ is nonzero, and each quotient numerator for $B_z$ is nonzero when $E$ is nonconstant since $K[X]$ has no zero divisors.
This verifies the simple poles after grouping repeated grid values.
For constant $E$, including $E=0$ and all cases with $T=1$, the single indicator is one and $B_z$ vanishes.

Adding the order of $a$ to (1) at $c=E(\xi^{-1})/a$ gives exactly the minimum of the orders of $a$ and $E(\xi^{-1})$.
The adjusted value is nonzero and divides $a$ locally everywhere.
The ratios interpolated by $D_\theta$ are integral, so Fourier inversion suffices away from the primes of $T$.
At those primes $a$ is a unit and all adjusted values are units.
Evaluation over the fraction field computes the multiplication determinant on the free cyclic quotient as their product, a local unit even if grid points coalesce after reduction.
The adjugate gives integrality there, and interpolation gives uniqueness below degree $T$.
Multiplying (6) by $a$ gives the quotient $C_\theta=aB_\theta$, integral by division with leading coefficient $-1$.
The second limit in (7) measures $C_\theta/a$.
Applying (2) to each applicable list gives (7) with each distinct $c$ counted once, including a possible zero of height zero.

### The original costs and the trace lower bound

For (8) the embedding of the parameter ranges over all extensions of the embedding of the fixed field.
In the first cost the bound on compact parameter sets is a constant plus $\log^+|1/G|$, integrable even at the boundary roots.
This proves continuity by dominated convergence, and the additional $\log^+|z|$ gives the global growth bound.
The second cost retains all $T$ summands with their multiplicities and has the same continuity and growth by the triangle inequality.
Both tests therefore use the relative convergence just proved.

The two comparisons of C992 v21 hold for every starting lift in the stated class.
The two directions of the triangle inequality for the first cost give an absolute change at most $\log 2+h(\theta)+\int\log^+|1/G|\,d\nu\le 2\log 2+h(\theta)$ since $G$ has mean log modulus zero and $|G|\le2$.
For the second, the two averages inside the logarithm after removing the constant one differ by at most $|\tau\theta|$.
Restoring one bounds their ratios in either direction by $1+|\tau\theta|$, giving an absolute change at most $\log 2+h(\theta)$.
Neither estimate requires small initial cost.

C992 v10 (12) in [the period argument](../../claims/Yin_C_G0992_v10.md#period) gives the full-grid congruence, and (13) in [the cited values argument](../../claims/Yin_C_G0992_v10.md#values) describes the reduced numerator on the support.
On that support $E(\xi^{-1})=T w_\xi$ and $U(\xi^{-1})=D_\xi w_\xi$ have the same unit test above $p$ since $D_\xi\mid T$ and $p\nmid T$.
Off the support the original values vanish.
Indeed all visible residues are $T$-th roots by the period condition, and distinct reduction and the geometric sum give $E(\xi^{-1})\equiv T m_{\bar\xi}$ in the residue field at every prime above $p$.
Exactly $r$ grid values are local units there.

When $r>0$, at each such prime at least one distinct $c$ has order $-\operatorname{ord}_{\mathfrak p}p$.
The choice may vary with the prime.
Summing nonnegative finite height contributions over the distinct values gives at least $[K:\mathbb Q]^{-1}\sum_{\mathfrak p\mid p}\operatorname{ord}_{\mathfrak p}(p)\log N\mathfrak p=\log p$.
For $0<r<T$ the two kinds of residues force nonconstancy, so both nonnegative boundary terms in (7) leave this lower bound intact.
For $r=T$ that argument forces no nonconstancy.

For each fixed input all applicable costs converge along the same admissible sequence, so the largest of the finitely many required thresholds suffices for its chosen tolerance.
This yields a separate parameter for each input with no uniform rate supplied as the data vary.
The lower bound concerns the limits and gives no such bound for an arbitrary single inverse.
The comparison and limit arguments provide no starting lift of small cost on a shrinking sequence.

### Input evidence and limits

The pre-assessment mathematical bodies of C992 v20, v21 and v10 and C933 v238 and v236, with one final newline, match the digests in [R2931](Yin_R_G2931_v1.md#finding), [R2934](Yin_R_G2934_v1.md#finding), [R2871](Yin_R_G2871_v1.md#finding), [R2911](Yin_R_G2911_v1.md#finding) and [R2908](Yin_R_G2908_v1.md#finding), respectively.
I checked the selected decisions and those findings only for the interfaces used here.
The local source inspections below support the conventions and the centered Jensen formula at the stated scope.
Bil97 supplies the full orbit convention, while the relative averaging and the unbounded tests are justified in C992 v22 itself.
The centered Hay59 formula and the boundary-zero analysis resolve the display issue recorded for the electronic edition.
I found no unresolved source dependency for this argument and did not independently audit the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v22 context](../../claims/Yin_C_G0992_v22.md#origin) | I checked the scope of the two pole corrections and the interpretation of distribution over a fixed embedding. |
| [Finding](#finding) | [C992 v22 statement](../../claims/Yin_C_G0992_v22.md#statement) | I checked all fixed data, the admissible sequences, (1), the limit (2) and the singular parameters. |
| [Finding](#finding) | [Relative distribution](../../claims/Yin_C_G0992_v22.md#distribution) | I checked degree growth, averaging over extensions, positivity, the discriminant sign and the logarithmic tails. |
| [Finding](#finding) | [Continuity](../../claims/Yin_C_G0992_v22.md#continuity) | I checked (3), nonzero specializations at poles, degree drops and both bounds for continuity. |
| [Finding](#finding) | [Height correction](../../claims/Yin_C_G0992_v22.md#product) | I checked the fractional ideal norm in (4), the boundary integral and the sign of the correction in (2). |
| [Finding](#finding) | [Inverse identity](../../claims/Yin_C_G0992_v22.md#inverse) | I checked the class indicators, division, local integrality, uniqueness and both limits in (5)–(7). |
| [Finding](#finding) | [Trace application](../../claims/Yin_C_G0992_v22.md#trace) | I checked (8)–(9), the visibility cases, separate tolerances, both cost comparisons and their limits. |
| [Finding](#finding) | [C992 v20](../../claims/Yin_C_G0992_v20.md#statement) | I checked that the simultaneous linear forms give positive arbitrarily small heights and all required local equalities after clearing denominators. |
| [Finding](#finding) | [C933 v238](../../claims/Yin_C_G0933_v238.md#layers) | I checked the finite power argument for positivity of the height of every nontorsion unit. |
| [Finding](#finding) | [C933 v236](../../claims/Yin_C_G0933_v236.md#radii) | I checked the exponential kernel and squared modulus comparison independently of orbitwise vanishing assumptions. |
| [Finding](#finding) | [C992 v21 hypotheses](../../claims/Yin_C_G0992_v21.md#statement) | I checked the modulus, field, grid, coefficient range and normalizations of both original costs. |
| [Finding](#finding) | [C992 v21 inverse](../../claims/Yin_C_G0992_v21.md#finite) | I checked the minimum ideals and the local determinant argument for the degree-restricted inverse. |
| [Finding](#finding) | [C992 v21 comparisons](../../claims/Yin_C_G0992_v21.md#circle) | I checked both absolute changes for any starting lift and the same adjustment. |
| [Finding](#finding) | [C992 v10 trace data](../../claims/Yin_C_G0992_v10.md#statement) | I checked the coefficient congruences, visibility, period, weights and support conventions. |
| [Finding](#finding) | [C992 v10 full grid](../../claims/Yin_C_G0992_v10.md#period) | I checked the reduction of the grid and the count of local units at each prime in (12). |
| [Finding](#finding) | [C992 v10 reduced values](../../claims/Yin_C_G0992_v10.md#values) | I checked the unit factors relating the reduced numerator in (13) to the original values and the role of omitted frequencies. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the arXiv v5 Section 2 conventions for integer exponents, absolute ideal norms and degree-normalized height in (1), (4) and (9). |
| [Finding](#finding) | [Bil97](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the published Theorem 1.1 orbit convention and the scope of its bounded continuous tests. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the arXiv v2 Section 9 discriminant product for monic polynomials and the ordered log sum. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 Section 1 Haar normalization, logarithmic integral and leading coefficient term. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked TIFR Part I Section 1.2 formula (1.2) for the linear factors and the integrable boundary zeros of the denominators. |
