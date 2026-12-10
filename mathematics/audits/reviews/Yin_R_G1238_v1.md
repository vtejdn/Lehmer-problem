---
author: Yin
---

# Review of the sharp error rate for approximating genuine power quotients

At 2026-12-10T17:22 UTC the reviewer independently examined the two sections of the fixed text prepared for G0911 physical version 18.
The reviewer previously audited the fixed pole estimates and separated samples in version 17, and did not develop the multiplier or the new lower estimate.
The inputs were the text under review and its displayed mathematical dependencies, without the development discussion for the new result.

<a id="finding"></a>
## Amplification, separated samples and all approximation degrees

The normalized integral lower bound (1) holds with absolute constants.
The evenness of \(U_{M-1}^2\) turns the square-root substitution into a polynomial of degree \(M-1\) in \(s\), including \(M=1\), when the multiplier is constant.
At \(s=0\) its value after division by \(M\) is \(M\), and at \(0<s\le1\) the two sine bounds give both \(H_M(s)\le M\) and \(H_M(s)\le1/(Ms)\).
The geometric mean of those bounds proves \(\sqrt{s}H_M(s)\le1\).
The monomial shift clears all negative frequencies of \(H_M(|F|^2/L^2)\) and leaves its circle modulus unchanged.
Hence \(\|HF\|_\infty\le L\) while every selected zero of \(F\) has multiplier modulus \(M\).
Since \(F\ne0\), \(L>0\).
The shifted numerator has minimum exponent at least zero and maximum exponent at most \(K+2(M-1)D+D+K=n\).
These shifts use the integer degree and frequency budgets explicitly specified in the final text.
The value of \(Q\) at each sample depends only on \(HG\), whereas \(|Q|/L\le|G/F-T|\) holds at every point where \(F\ne0\).
Other poles and common zeros remove only finitely many boundary points from this comparison.

The Laurent polynomial \(1+|Q|^2/L^2\) is strictly positive on the circle.
Using its actual Fourier degree and taking the exterior zeros in conjugate-reciprocal pairs produces a zero-free closed-disk factor \(P\) of degree at most \(n\), with the positive scalar fixed by evaluation on the circle.
A positive constant has a constant factor.
Thus \(u=\log|P|\) is harmonic with nonnegative boundary values, and \(u(a_j)\ge J=\log(1+\gamma^2 M^2)/2\).
The single exterior-factor ratio at radius \(1-\eta\) is at least \(1-\eta/2\), so its logarithmic loss summed over all factors is at most \(n\eta\) when \(\eta\le1/2\).
At \(\eta=\min(1/2,J/(2n))\) this leaves \(u((1-\eta)a_j)\ge J/2\), including when \(J\ge n\).
At radius at least one half each Poisson density is \(O(\eta/(\eta^2+t^2))\) at circular distance \(t\).
Separation bounds the number of sample points in each width-\(\delta\) distance band by an absolute constant, including the first band wrapping at zero.
The first band costs \(O(1/\eta)\) and the others cost \(O(1/\delta)\) by comparison with the integral of the decreasing majorant.
Poisson integration of the nonnegative \(u\) therefore yields (1), since the target integral dominates \(2\int u\) and \(1/\eta=2\max(1,n/J)\).
This argument permits arbitrarily large and small \(\gamma\), a single sample, and all Laurent coefficients.

For \(N=60j+8\) the reference polynomial is the irreducible Salem minimum of degree \(d=N+2\), and distinct positive powers in the comparison have disjoint root lists of full degree by height and degree preservation.
The common factor \(z-1\) introduced in \(F,G\) has no effect on the quotient almost everywhere.
Version 17 selects an arc avoiding one and all the powered circle zeros of the finitely many nonzero eliminants.
Its phase count supplies \(h\gg_S d\) points with separation \(\gg_S1/d\), at which every \(|G|\gg_S1\) while \(L\le6\).
Thus one positive \(\gamma\) and one lower separation constant work for all \(p\in S\), including composite exponents.
The lower estimate for Laurent polynomials applies to the subspace of real trace polynomials, since a trace monomial of degree \(j\) has all its Laurent frequencies in \([-j,j]\).

With \(x=K/d,\ M=\max(1,\lfloor x\rfloor)\), \(J\asymp_S\log(2+x)\).
For \(x<2\) both sides are bounded above and below by positive constants depending on \(S\), and for \(x\ge2\) one has \(x/2\le M\le x\).
The degree \(n=(2M-1)(d+1)+2K\) is comparable to \(d(1+x)\), including \(K=0\).
Since \(J\ll_S1+x\), the denominator of (1) is \(O_S(d(1+x)/J)\), giving the required squared-logarithm lower bound after taking the infimum.
For \(x\ge1\), \(1/x\) and \(1/(1+x)\) are comparable, so the upper bound follows from the construction of version 17.
For \(0\le x<1\), \(T=0\) is admissible and \(\log(1+|G/F|^2)\le\log(1+6^{2p})+2\log^-|F|\) almost everywhere.
Jensen's formula and monicity give \(m(F)\ge0\), including the case of circle zeros, so \(\int\log^-|F|\le\log6\).
The required profile is bounded away from zero in this last range.
Together the two bounds give the correct order for every integer degree, with constants uniform over the finite power set and all sufficiently large delays in the specified progression.
Choosing the power separately on each row preserves the same two inequalities.
The domain uses a fixed finite \(S\) and a family of fixed positive limiting measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Amplification and separated samples](../../claims/Yin_C_G0911_v18.md#sampling) | Chebyshev multiplier, polynomial degrees, outer factor and Poisson sum with both radial regimes. |
| [Finding](#finding) | [Powered approximation rate](../../claims/Yin_C_G0911_v18.md#powers) | Whole claimed Salem progression range, finite simultaneous choice, all integer degrees and both bounds. |
| [Finding](#finding) | [Negative plastic sampling and upper estimate](../../claims/Yin_C_G0911_v17.md#plastic) | Normalization, common separated compact sample, coefficient norms, spectral factor and large-degree upper estimate. |
| [Finding](#finding) | [Genuine minimal polynomials](../../claims/Yin_C_G0905_v3.md#sign-data) | Irreducible Salem sequence, full degree at each positive power and fixed positive limiting logarithmic measure. |
