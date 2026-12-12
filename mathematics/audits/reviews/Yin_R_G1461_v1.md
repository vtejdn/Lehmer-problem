---
author: Yin
---

# Angular separation for polynomials with several exterior roots

<a id="finding"></a>
## Independent whole-proof finding

An independent agent reviewed the [fixed claim](../../claims/Yin_C_G0917_v17.md#separation) for Sheng Yin at 2026-12-11T13:33 UTC.
The reviewer examined the statement and proof in isolation from their development, checked the cited mathematical inputs, and compared all five sections with the fixed claim before recording the finding.

For each matched pair, the oriented shortest arc with density \(i\,d\theta\) has the required difference of moments divided by \(n\), and its length is at most \(\pi/2\) times the chord length.
For the boundary logarithm, the Fourier coefficient of each factor uses its original direction and its radius folded into the unit disk.
Integration of the centered Poisson measures supplies the difference even on conjugate rays, while factors on the circle need zero correction.
The sum of all unsigned log radii of the two polynomials is at most \(4Jg\) by their unit constant terms, independently of either degree.
The constant \(w\) affects only the zeroth moment.
The reversed quotient has integral formal coefficients and constant term one, so successive Euler factor elimination and logarithmic differentiation give exactly the signed Möbius expression divided by \(n\).

The torus estimate gives \(g^{1/32}\le qg\ll_J g^\kappa\), because \(1/32-2J\kappa=\kappa\).
In the compactness argument, distinct nonzero \(Z_i\) separate the groups, and the distinct \(T_i\) in any surviving group separate their positive multiplicities.
The two Vandermonde determinants need only be nonzero at the proposed common zero of all sums, so no quantitative root spacing enters the compactness bound.
For the selected \(j,r\), the sum in (3) equals the ordinary exterior trace of \(A\) multiplied by \(e^{-gn_*}\).
The floor in \(m\) changes \(gn_*\) by \(O_J(qg+g)\) from \(3j\ell/(20J)\).
Consequently the assumed house gap suppresses the whole trace of \(B\) by the required constant factor before subtraction of the projected traces, whose combined modulus is at most \(2J\).
The phase factor in \(F\) cancels the shift \(r\phi/q\) on the progression, and the even \(q\) handles a negative real root with its correct sign.

The value \(|F(X)|\gg_J g^{-0.45}/\ell\) dominates the \(O_J(g^{-1/16}\ell^2)\) upper bound that would follow from \(|F''|\le\delta\) on \([0,X]\).
The separate bound up to \(2/\delta\) leaves a full backward interval before the first crossing.
Each term of \(x^3F''\) is a difference of terms proportional to \(e^{\lambda x}(\lambda^2x^2-2\lambda x+2)\).
The companion matrix estimate uses just the differential equation and its order, so coincident roots and the polynomial factors satisfy the same bound after scaling.
For \(t-1/\delta\le y\le t\), the backward supremum of \(|x^3F''(x)|\) is at most \(y^3\delta\), yielding \(|F'''(y)|\ll_J\delta^2\).
This supplies a one-sign curvature window of length \(\asymp_J1/\delta\) within the index range \(qk+r\le n_*\).
The consecutive increments span at most \(1/8\) and move by at least \(\delta/2\) at each step.
Removing the increments within \(\sqrt\delta\) of an integer and summing by parts on the remaining intervals bounds every normalized additive twist by \(O_J(\sqrt\delta)\).

Each squarefree divisor supported on primes common to \(q\) and \(qk+r\) divides \(r\) as well as \(q\).
Thus both exponents in the weighted pushforward are integers, and all those terms are moments of one measure of variation at most \(B_J L\).
For every proper divisor, the exponential correction after normalization costs \(O_J(g e^{gn_*/2})\) times its reciprocal, giving total radial error \(O_J(g^{0.15}\log(2n_*))\).
After the congruence restriction, every residual divisor \(e>1\) exceeds \(K\) and is coprime to \(qQ\).
There is at most one allowed class modulo \(Qe\), so summing the reciprocal weights gives the stated \(2/K\) main bound and endpoint error.
Even after multiplication by \(L\), the endpoint error tends to zero uniformly when \(L\le\epsilon_J\ell\).
The real moments therefore give a mean of modulus at least \(1/2\), whereas additive characters and the convolution exponential give \(O_J(g^{\kappa/4})\) after choosing \(\epsilon_J\).
These incompatible bounds establish both inequalities for every allowed cyclotomic correction.

Powering preserves integrality and multiplicities and gives the claimed \(g=bh\) and \(g_B=ah\), including the unit roots at \(a=0\).
In the odd-prime example the two roots on each ray match the two copies of the corresponding root of unity.
The boundary logarithm is the pullback of one fixed integrable logarithm by the circle power map.
The cited radical has degree \(2p\) over the rationals and fixed positive logarithmic Mahler measure, while its exterior count grows as \(p\).
The example and the lower bounds have the stated scope, and an unrestricted upper bound on the costs remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v17.md#separation) | Full hypotheses, both logarithmic lower bounds, power comparisons and the irreducible example. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0917_v17.md#trace) | Both measure constructions, uniform radial corrections and integral Euler coordinates. |
| [Finding](#finding) | [Offset](../../claims/Yin_C_G0917_v17.md#offset) | Uniform simultaneous approximation, collisions, offset and surviving signed growth. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v17.md#curvature) | First crossing, confluent differential equation, one-sign window and uniform twisted cancellation. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0917_v17.md#sieve) | Forced primes, shifted moments, proper-divisor estimates, progression counts and convolution contradiction. |
| [Finding](#finding) | [Angular measure formula](../../claims/Yin_C_G0917_v16.md#trace) | Oriented arc normalization and the single-factor Fourier coefficients. |
| [Finding](#finding) | [Progression estimates](../../claims/Yin_C_G0917_v16.md#progression) | Forward-difference summation and the primorial bound at the scales used here. |
| [Finding](#finding) | [Integral Euler coordinates](../../claims/Yin_C_G0917_v13.md#bands) | Integrality for quotients of reversed monic integral polynomials. |
| [Finding](#finding) | [Differential equation estimate](../../claims/Yin_C_G0904_v202.md#ode) | Endpoint derivative estimate through its companion matrix proof, including repeated roots. |
| [Finding](#finding) | [Irreducible example](../../claims/Yin_C_G0904_v240.md#example) | Exact rays, exterior count and irreducible radical family used in the house comparison. |
