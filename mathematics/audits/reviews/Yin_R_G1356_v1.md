---
author: Yin
---

# Independent review of short prime traces for Salem units

<a id="finding"></a>
## Affine independence, density bounds and the simultaneous cyclotomic kernel

A separate agent acting for Sheng Yin examined the four sections prepared for G0147 v103 and their fixed mathematical inputs on 2026-12-11 at 02:44 UTC.
The reviewer had previously reviewed the prime-comparison inputs in G0147 v95 and v100, took no part in developing the present arguments, and received their fixed text without development dialogue, author explanations or previous findings on this result.
The short trace obstruction holds for arbitrary real affine relations and gives the asserted rank and density estimates.
The simultaneous cyclotomic kernel has the stated degree minimum and the stated two-sided bounds on its initial centered \(L^1\) cost.

An automorphism fixing \(\lambda^j\) must preserve the modulus of its chosen \(j\)-th root \(\lambda\), whose modulus is unique among the conjugates of this Salem number.
Thus its stabilizer equals that of \(\lambda\), and the degree is preserved under every positive power.
If two distinct conjugates had torsion quotient, an automorphism sending the first to \(\lambda\) would send the second to a distinct conjugate with a common positive power, contradicting that uniqueness.
For the full signed factors the logarithmic derivative has coefficient \(-t(jn)\) at row \(n\).
After reflection the coefficient of the centered boundary logarithm at positive frequency \(n\) is \(-\widetilde t(jn)/(2n)\), by the reflected linear factor series and linearity for signed products.
Circle zeros and poles have integrable logarithms, and reflection before or after raising a parameter to \(j\) produces the same reflected parameter.
Consequently the absolute value of the reflected trace is bounded by \(2nY_j\).
At a prime output the only change from the unreflected list is the contribution from the exterior Salem root at each active \(e\).
Subtracting the shared \(t(mn)\) using \(\sum a_i=0\) gives the bound \(2rnK\) on the absolute signed exponential sum in (2) for every tested \(n\).

Each active \(e\) satisfies \(1\le e\le W<\min_i p_i\).
An equality \(e p_j=e' p_i\) for different primes would force \(p_i\mid e\), so the signed integers \(\pm e p_j\) index distinct nodes.
Select \(|a_i|=1\) and the node \(\xi=\exp(Ep_i/x)\), whose signed amplitude has modulus \(|c_E|\ge1\).
The shift polynomial that kills the other \(D=2sr-1\) nodes has coefficient absolute sum at most \((1+e^{Wv})^D\).
Its value at \(\xi\) is bounded below in modulus by \((e^{-Wv}/x)^D\) times the product of the nonzero distances from \(Ep_i\) to the other integer labels.
There are at most two labels at each positive distance, giving the lower bound \(\lfloor D/2\rfloor!\lceil D/2\rceil!\) for that product.
The consecutive tested rows from \(n_0\) through \(n_0+D\) therefore bound the surviving term by \(2r(n_0+D)K(1+e^{Wv})^D\).
Since \(\xi^{n_0}\ge e^{Eu n_0}\), division gives the first bound in (1), and \(D!/\binom D{\lfloor D/2\rfloor}\ge(D/(2\mathrm e))^D\) gives the second.

On each dyadic interval intersecting the prime window, the binomial estimate bounds the sum of the prime logarithms by \(O_{u,v}(x)\), with each prime logarithm comparable to \(\log x\).
Thus for every subset the node count \(D\) is at most \(O_{u,v,W}(x/\log x)\), as \(s\le W\).
Taking the last tested row to be \(\lceil ux\rceil-1\) respects the strict endpoint, and leaves \(n_0=ux-D+O(1)>0\) uniformly for large \(x\).
The function \(d\log(2\mathrm e Bx/d)\) increases throughout this range for large \(x\), giving the asserted \(O_{u,v,W}(x\log\log(3x)/\log(2x))\) loss.
The additional logarithmic factor from \(2r(n_0+D)\) fits in this error.
In an affine relation (1) forces \(K>0\), so taking logarithms gives (3), also for the stated left side \(\log(1+K)\).
Subsets of zero or one column are affinely independent, and an affinely independent set of \(h\ge2\) columns has \(h-1\) linearly independent differences in its column span.
The real and rational ranks of this integral matrix agree.

For \(\beta<\beta'<\delta\le1\), the bound \(K_X\le X^{\beta'}\) makes \(\log(1+K_X)=o(x)\) uniformly when \(x\ge X^\delta/\max(1,v)\).
Since \(E\ge1\), (3) supplies affine independence throughout this range for all sufficiently large \(X\).
In particular the extra column needed to obtain rank \(r=\lfloor c\log X\rfloor\) costs one prime.
For \(b=Wv\), the log of the unfloored quantity required by the unrotated trace estimate is at least \((\delta-\beta'-bc)\log X-O(\log\log X)\).
Its positive margin ensures applicability, and \(Y_m\le mY_1\) costs at most \(\log m=O(\log X)\) when transferring the estimate back to \(Y_1\).
This gives the quadratic coefficient \(c(\delta-\beta')-bc^2\) uniformly over the indicated \(m\).
At \(m=1\) and \(\delta=1\), the strict hypothesis on \(H\) leaves an interval of \(c\)'s between the two roots after choosing \(\beta'\) close enough to \(\beta\).
On that interval the lower cost exceeds \(H\), so a subsequence with that many small primes is impossible.
Taking the smaller root and then decreasing \(\beta'\) proves the first bound of (4), including the case \(H=0\).
For \(\delta>\beta+2\sqrt{bH}\) below one, maximizing the quadratic in \(c\) gives a bound of \(O(\log X)\) exceptional primes for each \(m\le vX^{1-\delta}\).
Counting factorizations covers every small output having a prime factor at least \(X^\delta\), with multiple counting harmless for this upper bound.
At either endpoint \(b'X\), \(b'=u,v\), the smoothness parameter \(\log(b'X)/\log(X^\delta)\) tends to \(1/\delta\).
Subtracting the two asymptotics and decreasing \(\delta\) yields the second part of (4), including zero when \(\beta=H=0\).
On a subsequence realizing the lower original cost, a value at or above \((1-\beta)^2/(4b)\) already implies the inverse density bound because \(\delta_a\le1\).
Below this threshold, strict increase of \(\delta\mapsto\rho(1/\delta)\) on \((0,1]\) and (4) give \(\delta_a\le\beta+2\sqrt{bH}\) on that subsequence.
For the dyadic row \(W=3\), the fixed inequalities \(Y_k\le2L_k+\log2\) and \(2L_1\le Y_1+4\mu\) relate the genuine rates to both hypotheses on the logarithmic scales used here.
These sequence implications retain the hypothesis \(1/\log\lambda\to\infty\).

In the primitive-order coordinates, powering gives the output multiplicity \(a_g+(p-1)a_{pg}\) at \(p\nmid g\) and \(pa_{p^{j+1}g}\) at \(p^jg\) with \(j\ge1\).
Vanishing therefore excludes orders containing a squared prime of \(S\) and determines each remaining block from \(a_{hq}\) by multiplication by \(-(p-1)\) in each omitted coordinate.
These equations work in both directions for finite signed products, including \(p=2\).
Every divisor \(D\) of \(q\) contributes unsigned degree \(\varphi(h)\varphi(q)|a_{hq}|\), since \((h,q)=1\).
Half the divisors have each parity, and different \(h\)'s have disjoint orders.
This proves the equal degree totals for the reduced numerator and denominator, with the minimum attained by setting \(a_q=1\) in the \(h=1\) block alone.

In the finite binomial coordinates the corresponding equations are \(b_g=-p b_{pg}\) and \(b_{p^jg}=0\) for \(p\nmid g,\ j\ge2\).
If the least nonzero index \(h\) were divisible by \(p\in S\), either its multiplicity would vanish or the equation at \(h/p\) would yield a smaller nonzero index.
Thus \((h,q)=1\), and \(|b_h|=q|b_{hq}|\ge q\).
Only the binomial at \(h\) contributes to the \(h\)-th positive Fourier coefficient, giving the lower norm bound \(q/2\).
For the proposed \(J\), the coefficient at nonzero frequency \(n\) is \(-q/(2|n|)\) times \(\sum_{D\mid(n,q)}\mu_{\rm M}(D)\).
Squaring and summing both frequency signs gives \(q^2\pi^2\prod_{p\mid q}(1-p^{-2})/12\) with zero constant coefficient, yielding the upper bound for the infimum.
As a small case with \(S=\{2,3\}\), the binomial exponents of \(J\) at \(1,2,3,6\) are \(6,-3,-2,1\).
The primitive-order multiplicities are then \(2,-2,-1,1\), with degree four on each side, and either powering gives the identity.

Dilating the binomial indices by \(h\) prime to \(q\) preserves all the kernel equations.
Powering composes, so one prime divisor from \(S\) suffices to annihilate the added correction at an output \(k\).
Haar measure is invariant under circle dilation, and the correction has mean zero, so the reverse triangle inequality gives the asserted growth as \(|a|\) increases.
For any chosen finite set of rows one can take \(h\equiv1\bmod q\) greater than every tested \(mn\).
After powering at the base \(m\), the first possible contribution from a binomial at \(hD\) is at \(hD/\gcd(hD,m)\ge h/m>n\).
This preserves each requested trace row when the corresponding output is annihilated, while keeping the entire powered rational functions fixed on the chosen window.
The construction permits unrestricted finite signed cyclotomic corrections throughout.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Short prime traces](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Short prime traces](#finding) | [Affine relation cost](../../claims/Yin_C_G0147_v103.md#rank) | Salem degree preservation, reflected Fourier traces, cancellation of the common base and the interpolation constants in (1). |
| [Short prime traces](#finding) | [Independent differences](../../claims/Yin_C_G0147_v103.md#primes) | Prime count, uniform error for every subset, strict row cutoff and rational rank bound. |
| [Short prime traces](#finding) | [Salem density estimates](../../claims/Yin_C_G0147_v103.md#density) | Unrotated estimate at variable rank, floor condition, quadratic roots, smooth numbers, inverse density and dyadic row. |
| [Short prime traces](#finding) | [Cyclotomic kernel](../../claims/Yin_C_G0147_v103.md#kernel) | Necessity and sufficiency in both coordinate systems, reduced degrees, Fourier norm bounds, dilation and preservation of finite output and trace data. |
| [Short prime traces](#finding) | [Signed comparison input](../../claims/Yin_C_G0147_v100.md#dimension) | Unit and torsion-quotient conditions, shared comparison row and correction, budget, Haar norm and full powering. |
| [Short prime traces](#finding) | [Trace rank estimate](../../claims/Yin_C_G0147_v100.md#jets) | Truncated integral columns, rank hypothesis, explicit exponential cost, floor condition and passage to the original norm. |
| [Short prime traces](#finding) | [Reflected factor series](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflected root parameters, constant boundary contribution and positive Fourier coefficients in the presence of unit-circle roots. |
| [Short prime traces](#finding) | [Smooth-number asymptotic](../../claims/Yin_C_G0147_v9.md#smooth) | Moving endpoint parameters, Dickman continuity, strict decrease past one and the limit at infinity. |
| [Short prime traces](#finding) | [Dyadic norm comparison](../../claims/Yin_C_G0147_v95.md#conditioned) | Relating original and powered centered norms to the actual dyadic rates for a reciprocal degree-preserving unit. |
| [Short prime traces](#finding) | [Primitive-root fibers](../../claims/Yin_C_G0917_v7.md#precision) | Powering a primitive order prime to \(p\), at exact \(p\)-valuation one and at valuation at least two. |
