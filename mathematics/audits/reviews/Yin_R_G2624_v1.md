---
author: Yin
---

# Independent review of the coefficient bound from signed angular counts

<a id="finding"></a>
## The sharp constant, fixed lengths and full power lists

At 2026-12-29T09:19 UTC I found the full argument of [C967 v3](../../claims/Yin_C_G0967_v3.md#statement) valid at SHA-256 `28CB64650D45DC904189CE1896014207616BD3DA61E611143D997D54B3EFAA17`.
Sheng Yin is the human record author.
I reviewed the fixed text in an isolated agent context, with no role in proof development and no development discussion or author defense.
I reported my initial finding from the proof and its direct mathematical inputs before reading earlier assessments, reviews or source inspection conclusions.

### Radial projection

The coefficient of degree \(b\) in \(U zR'/R\) is \(bc\) because \(U(0)=1\) and all lower coefficients of \(zR'/R\) vanish.
The individual logarithmic derivatives contribute \(-m_\alpha\alpha z/(1-\alpha z)\) before multiplication by \(U\), giving (2) for arbitrary signed multiplicities.
Subtracting the series at \(\alpha\) and \(\xi\) gives the displayed difference quotient in the claim.
For an exterior parameter, removing its one factor from \(U\) leaves boundary modulus \(e^M/|\alpha|\) and changes the denominator to \(1-\rho\xi z\).
Thus multiplication by \(|\alpha-\xi|\) gives the same \(e^M(1-\rho)\) as for an interior parameter.

Truncating \(1/(1-\xi z)\) after \(b\) terms leaves the required coefficient unchanged even at a circle root.
The truncated polynomial has squared norm \(b\) for probability arclength.
After multiplication by \(V\), projection onto degrees below \(b\) can only decrease the norm.
Cauchy–Schwarz against the reversed powers gives exactly the asserted error, also for \(b=1\).
For \(t>0\) the square of the radial weight equals \((1-\rho^{2b})\tanh(t/2)/b\), and the weight is at most \(1-\rho\le t\).
At \(t=0\) the displacement vanishes.
For each normalized polynomial, Jensen's formula counts every exterior parameter with multiplicity and gives zero contribution from circle parameters.
Unit leading modulus gives zero sum of logarithmic radii, hence total absolute sum twice the logarithmic measure.
Cancellation and counting distinct points give \(M\le m\) and \(E_b\le2m\).

### Arc counts and normalization

Take cumulative counts up to but excluding the moving endpoint, grouping all equal directions.
Zero total mass gives a periodic primitive with oscillation \(\Delta\), since every half-open arc count is an endpoint difference.
Reflection reverses the endpoint convention, which preserves the supremum by a small shift of both endpoints for finite support.
Periodic integration by parts includes any jump at the origin and gives (3) with the stated sign and unnormalized radians.

The coefficients of the normalized squared geometric sum are \(1-|j|/b\) for \(|j|<b\).
Convolution at \(1/w\) therefore bounds \(f\) by \(e^M\) on the circle, and \(f\) has strictly positive frequencies.
The harmonic extension of the absolute real part dominates both signed real parts and is continuous on the closed disk by the summable Fourier bounds.
Its composition with \(\zeta f\) is harmonic inside and continuous up to the boundary, so its integral in radians equals \(2\pi(2e^M/\pi)\).
Rotating (3) and using the centered bound \(\Delta/2\) gives the factor \(2\) in (1).
The alternating example has jumps \(k,-k\) spaced \(1/(2b)\) turns apart and coefficient \(-2k\), proving sharpness in (1) and equality in the second bound of (5) at that spacing.

For any real centering, (2) and (3) imply \(2\pi|\int N f\,d\nu|\ge e^M\lambda\).
For every polynomial \(Q\) with only positive frequencies and \(|\zeta|=1\), the mean of \((\zeta Q)^2\) is zero, so \(\|\Re(\zeta Q)\|_2^2=\|Q\|_2^2/2\).
Together with the supremum bound on \(f\) this gives both constants in (4).
For \(w=e^{i\theta}\), translation gives
\[
 \int D_y w^k\,d\nu=-2i\sin(\pi k y)\int N w^k\,d\nu .
\]
Throughout \(0<y<1/b\) each multiplier \(k\sin(\pi b y)/(b\sin(\pi k y))\) in \(H_y\) lies in \((0,1]\) by monotonicity of \(\sin x/x\) on \((0,\pi)\).
The top coefficient is one, so Parseval bounds the squared remainder norm by \(e^{2M}-1\).
After rotation the full polynomial has real part of norm at most \(e^M/\sqrt2\) in \(L^2\), while the split at \(w^b\) gives at most \(2/\pi+\sqrt{e^{2M}-1}/\sqrt2\) in \(L^1\).
Dividing the lower bound \(e^M\lambda\sin(\pi b y)/\pi\) by these quantities proves (5), including the trivial case \(\lambda=0\).

### Near equality and the power comparison

At \(y=1/(2b)\) the two errors in replacing \(c\) by \(-\pi\int D_y w^b\,d\nu\) total at most \(e^M E_b+\pi\Delta_y\sqrt{e^{2M}-1}\).
This is \(o(|c|)\) under the three stated sequence hypotheses, with \(\Delta_y>0\) eventually.
For \(h=\cos(b\theta-\arg c)\) the weighted distance equals \(2/\pi+\int hD_y/\Delta_y\,d\nu=o(1)\).
The exceptional set \(|h|\le\eta\) has measure \(2\arcsin(\eta)/\pi\) for every positive integer \(b\) and every phase.
The unweighted distance is at most two there, so the claimed limit allows arbitrary variation of \(b\).

For all positive integers \(a\) and primes \(p\), full powering retains multiplicities and gives distinct measures \(a\varepsilon,pa\varepsilon\) when \(\varepsilon>0\).
The integral coefficient map for powering by \(p\) has coordinates \(x_j^p+pH_j(x)\) by reduction of elementary symmetric functions.
It preserves integral inputs modulo \(p\) and adds one digit to congruences modulo \(p^u\) for \(u\ge1\) by binomial expansion.
Starting at exponent \(a/p^{v_p(a)}\) gives the required \(p^J\) divisibility even with collisions.
Reversal preserves coefficientwise divisibility, and division by a series of constant term one preserves the first nonzero coefficient of the reversed difference.
Cancellation preserves the projected signed sums, so (2) yields
\[
 b e^M\lambda\le
 \left|\sum_{k=1}^b u_{b-k}(s(pk)-s(k))\right|
 \le e^M\left(\sum_{k=1}^b|s(pk)-s(k)|^2\right)^{1/2}.
\]
Thus the norm and maximum bounds use \(b\lambda\) and \(\sqrt b\,\lambda\), with \(\lambda\ge(e^{-m}p^J-2m)_+\).
Centering arcs and reversing the sign of the count difference preserve the norms in the earlier pair estimate.
The sine dominates \(2by\) up to \(1/(2b)\), where the second bound in (5) gives the stated asymptotic since \(M\le m\to0\) and \(p^J\ge2\).

### Evidence and limits

I checked the relevant inputs and scopes in [R1162](Yin_R_G1162_v1.md#finding), [R1173](Yin_R_G1173_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding).
The comparison with [R2620](Yin_R_G2620_v1.md#finding) concerns only distinct counting in the earlier three-fiber test.
I accept Jensen's formula for the normalized polynomials at the recorded source scope below.
I did not re-audit external proofs, unrelated parts of earlier claims or the development history.
The equality example uses only roots of unity and leaves sharpness for full powers of positive measure open.
This finding concerns the intermediate claim alone and gives no completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0967_v3.md#question) | Angular projections, distinct counting and freedom from conditions on the third fiber. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0967_v3.md#statement) | All normalized rational functions with zero total signed multiplicity, (1), radial weights, unit leading moduli and sharpness. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0967_v3.md#radial) | Coefficient (2), one factor per distinct exterior parameter, finite truncation and the error for each radius. |
| [Finding](#finding) | [Arc counts](../../claims/Yin_C_G0967_v3.md#angular) | Half-open endpoints, centering, (3), Fejér mean and harmonic majorant with its boundary limit. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0967_v3.md#norms) | Both bounds in (4) and (5), all indicated lengths, translation sign and probability normalization. |
| [Finding](#finding) | [Near equality](../../claims/Yin_C_G0967_v3.md#extreme) | Equality example and phase-sensitive convergence for every sequence under the three hypotheses. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0967_v3.md#dyadic) | Every positive exponent and prime, collisions, both frequency bounds, pair comparison and small-measure limit. |
| [Finding](#finding) | [Underlying question](../../tasks/Yin_T_G0002_v1.md#contract) | Original domain and total logarithmic measure convention only. |
| [Finding](#finding) | [Three fibers](../../claims/Yin_C_G0967_v1.md#bound) | Distinct zeros and poles and odd orders in the third fiber for comparison only. |
| [Finding](#finding) | [Coefficient method](../../claims/Yin_C_G0917_v5.md#coefficient) | Blaschke boundary modulus, coefficient indexing and Fejér averaging. |
| [Finding](#finding) | [Power lists](../../claims/Yin_C_G0917_v5.md#powers) | Reversal, divisibility, unequal measures and absolute logarithmic radii. |
| [Finding](#finding) | [Angular band](../../claims/Yin_C_G0917_v6.md#angular-band) | Trace convention, frequency range and both previous constants. |
| [Finding](#finding) | [Pair comparison](../../claims/Yin_C_G0917_v6.md#pair-variance) | Signed counts in turns, previous quadratic estimate and its endpoint. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) for all full lists and exponent valuations. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient polynomials and the gain of one digit for arbitrary multiplicities. |
| [Finding](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula for constant-one polynomials including circle roots. |
