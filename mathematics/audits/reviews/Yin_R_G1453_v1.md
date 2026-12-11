---
author: Yin
---

# Review of the explicit gaps for Pisot returns and integral moments

<a id="finding"></a>
## The numerical bounds hold for both signs and every positive delay

At 2026-12-11T12:34 UTC an agent for Yin independently checked the complete statement and proof of G0147 v186.
The reviewer received the candidate and the requested scope, had no role in developing the proof, and consulted no development discussions, author explanations or prior findings on this candidate.
The four estimates and the example of arbitrarily small Salem-orbit mass hold with the positive rate \(\mu=\operatorname{arcosh}(1+t/2)\) in the deformation statement.

For either choice of \(F\), changing the common sign gives \(F(0)\le 1/(16\mu)\) in the range that requires proof.
Continuity and eventual growth give the starting level even when the coefficient is arbitrarily small.
The interval for the unit second differences ends at distance at most \(1/\mu+2\) from that level, and \(e^{9/8}<4\) gives both curvature bounds.
The range of the first differences enlarged by \(\delta=\sqrt{\mu}/4\) at each end has length at most \(1/4+2\delta<1\), for every additive twist.
Spacing by \(\mu/16\) leaves at most \(1+32\delta/\mu\) discarded terms.
On each remaining block the reciprocal difference factor moves monotonically on a vertical line, so its endpoint contributions and total variation sum to at most \(1/\delta\).
Even allowing three blocks, the normalized sum is at most \(\sqrt{\mu}(20+\sqrt{\mu})/(1-\mu)<32\sqrt{\mu}\).
The absolutely convergent convolution exponential has the asserted moments for complex measures and variation at most \(e^{2\pi V}\).
Integrating the twisted sums and using integrality gives the squared constant \(2^{-10}\) and exponent \(-4\pi V\).
Either excluded large-parameter case already gives its respective entry in the minimum.

At the origin the even second difference of \(H\) is \(2H(1)=B\).
The multiplier identity \((-u-t)u/(u+t)=-u\) makes the remainder a bilateral homogeneous solution, and evenness identifies its two coefficients.
The minimum of \(1/(u+t)\) is \(1/(4+t)\), attained only at \(-1\).
At \(B=4\) the exceptional sequence has \(H(n)=1-(-1)^n\), which verifies the converse for every \(t>0\).
For \(B\ge4\) outside this case one has \(0<2A\le B\) and \(V=B-2A\).
For \(B\ge1\), \(\mu\le1/16\) implies \(t\le\mu^2\cosh\mu<1/128\), hence \(\lvert A\rvert\le B/2\) and \(V\le B+t\).
The inequality \(4\pi t<\log 2\) accounts for the loss of one power of two when \(A\) may be negative.
The estimates \(2\cosh\mu-2\ge\mu^2\) and \(8\pi<37\log 2\) give the strict dyadic comparisons in the claim.

Damping the reciprocal summand gives exactly one exterior root by Rouché's theorem before taking the limit.
Continuity then bounds its limiting multiplicity by one.
Conjugation and reciprocity supply a simple real pair when \(M>1\).
For \(z=-x\) with \(0<x<1\) the strict inequality \((r+x)/(1+rx)>x\) excludes the negative pair for both signs, including constant Blaschke factors.
The disk pole \(r=1/\theta\) of \(F\) cannot be a return zero because \(f,f^*\) are coprime.
The resulting interior fixed point of \(h\) is \(1/M\).
Conjugation to zero preserves the angular derivative at a boundary fixed point, and the additional finite Blaschke factors give derivative strictly greater than one whenever \(N+\deg f-1\ge2\).
Each circle pole of \(J\) therefore has positive kernel weight, and the factor \(2+t-z-z^{-1}\) removes the real pair and is positive on the circle.
Cancellation at zero uses only \(J(0)=1\), also at delay one.
After subtracting the boundary kernels the real part vanishes on the circle, which proves the required positive definiteness with mass \(2K(0)\).

Expanding \(J=(1+z)/(1-z)-2zK^0/(1-z)^2\) gives the deformation with \(B=2K^0(0)\), including the constant term \(2K(0)=B+t\).
The pole of \(K^0\) at \(1/M\) excludes \(A=0\), since bounded coefficients would give convergence throughout the disk.
At \(N\ge2\) the germ gives \(B=2\), including linear seeds of both signs.
At \(N=1\) the matching sign gives \(B=2(q+1)\).
For the other sign, a positive conjugate at or below \(1/\theta\) would give absolute norm below one except at the reciprocal quadratic endpoint.
The sign of \(f\) at \(1/\theta\) thus agrees with that at zero, and the opposite-sign monic return has a zero above \(\theta\).
The classical least Pisot number is the positive zero of \(x^3-x-1\) and exceeds \(5/4\), so this case gives more than the claimed logarithmic bound.
At degree one and delay one direct expansion gives the two stated quadratics.
A reciprocal Pisot minimum has degree two and integral trace at least three, giving \(M=\theta>2\) for each delay and sign.
The smallest-Pisot theorem was used at statement scope.

For the disk-measure version, dividing imaginary parts by \(e^{n\mu}\) forces the exterior coefficient to be real.
The Poisson probability of each interior point has its prescribed nonnegative moments, and the boundary point masses extend this moment map to the closed disk without increasing variation.
For every \(B>0\), \(B e^{-4\pi B}\le 1/(4\pi e)\), so the exponential term in (5) is admissible even when \(B<1\).
The matched kernel identities give nonzero exterior weight, integral moments including order zero, and total variation \(2(q+1)\).
For the example the unit constant makes the companion matrix invertible modulo \(m\), hence the power traces are periodic from the origin and satisfy the same congruences at negative indices.
The even correction has real, reciprocal Fourier coefficients of modulus at most \((m-1)/m\).
Adding one to each such coefficient gives strictly positive weights and adds the integral moment \(h\mathbf 1_{h\mid n}\).
No Salem conjugate is a root of unity, so the orbit mass is exactly \(d/m\).
Taking \(m\ge d\) shows that a rate gap depending only on the restriction of orbit mass to at most one would bound all Salem numbers away from one.
The construction imposes no bound on the total torsion mass.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [One real frequency](../../claims/Yin_C_G0147_v186.md#gap) | Both exponential phases, arbitrary signed coefficient size, every real twist, block estimates, convolution exponential and all constants in (1). |
| [Finding](#finding) | [Positive deformation](../../claims/Yin_C_G0147_v186.md#deformation) | Bilateral solution, positive measure, signed coefficient, uniqueness and converse at \(B=4\), (2), (3) and the weaker bound for every positive integer \(B\). |
| [Finding](#finding) | [Pisot returns](../../claims/Yin_C_G0147_v186.md#returns) | Every positive delay and both signs, exterior root and reciprocal partner, angular derivatives, kernel normalization, integral germ, exceptional seed types and both bounds in (4). |
| [Finding](#finding) | [Unrestricted torsion](../../claims/Yin_C_G0147_v186.md#torsion) | Complex disk measures, (5), matched integral weights, periodic residual correction with positive reciprocal weights and the scope of the orbit-mass obstruction. |
| [Finding](#finding) | [Boundary poles](../../ledger/Yin_L_G0462_v114.md#positive) | Angular derivative and positive kernel argument, checked after changing both delay and sign. |
| [Finding](#finding) | [Pisot sign](../../claims/Yin_C_G0147_v76.md#completion) | Nonreciprocal nonlinear root ordering and the least-Pisot lower bound for the opposite sign. |
| [Finding](#finding) | [Matched weights](../../claims/Yin_C_G0147_v177.md#weights) | Positivity of the exterior and interior weights, inversion symmetry and total mass. |
| [Finding](#finding) | [Matched integral moments](../../claims/Yin_C_G0147_v178.md#returns) | Doubled weights, their positive-index integral moments and the zeroth moment. |
