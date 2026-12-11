---
author: Yin
---

# Review of logarithmic separation for Salem powers

<a id="finding"></a>
## Both corrected distances have a logarithmic lower bound

At 2026-12-11T12:16 UTC an agent for Yin independently checked the statement and complete argument of G0917 v16.
The reviewer received the fixed text and its review scope, had no part in developing the proof, and consulted neither development discussion nor earlier findings on this candidate.
The two inequalities hold uniformly in the degree, cyclotomic corrections and exponents under the stated conditions on \(\beta\) and \(\Delta\).

With the positive Fourier convention, \(i\,d\theta\) on an oriented arc from \(y\) to \(x\) has coefficient \((e^{inx}-e^{iny})/n\).
An arc of length at most \(\pi\) costs at most \(\pi/2\) times its chord.
On the boundary, a root of angle \(\phi\) and folded radius \(r\) contributes \(r^ne^{in\phi}/n\) to the coefficient of minus twice its logarithm.
The expansion extends in \(L^1\) to \(r=1\), so common roots, multiplicities and arbitrary real centering cause no difficulty.
Projection of the signed real pairs adds \(2(e^{-n\alpha}-e^{-n\beta})/n\) to the folded coefficient, with the same sign at \(\alpha=0\).
The integrated Poisson measures supply exactly this difference at variation cost \(2\Delta\).

The full powered lists give monic integer polynomials by symmetry in the roots of the original polynomial.
Their reversed quotient, including both corrections, has integral series coefficients and constant coefficient one.
Successive elimination of the lowest positive terms gives integral Euler exponents, and logarithmic differentiation followed by inversion gives their stated divisor formula.
The exterior and interior exponentials contribute \(F(n)-F(-n)\) after division by \(n\).
The endpoint inequalities for \(F(X)\) give \(X\asymp H\log H\) throughout \(H^{-2}\le\Delta\le H^{-1}\).
For \(h\ge2\) the Hölder bound for \(F(n/h)\) is at most \(\sqrt{\Delta F(n)}=O(H^{-1/4})\), and the divisor weights sum to \(O(\log H)\).
The omitted main-row term \(F(-n)\) is at most \(\Delta\), furnishing (1).

Each divisor \(h>1\) of a selected row exceeds \(K\) and is coprime to \(Q\).
Summing the progression count with weight \(1/h\) up to \(X+H\) gives the mean bound \(2/K+O(Q\log H/H)\), including the endpoint errors.
With \(K=\lceil1000(1+L)\rceil\) the first term in the mean phase error contributes at most \(4\pi L/K\) after exponentiation.
The elementary bound on the primorial allows a fixed absolute \(\epsilon\) with both \(Q\le H^{1/16}\) and \(e^{2\pi L}\le H^{1/16}\) whenever \(L\le\epsilon\log H\) and \(H\) is sufficiently large.
All remaining errors in (1), averaged on the progression, then tend uniformly to zero.

On the interval extended by two units, at least half of \(F\) comes from \(u\ge\beta/2\), and \(F\asymp H^{1/2}\).
Hence each second difference of \(F\) lies between fixed positive multiples of \(\lambda=H^{-3/2}\).
Whatever the additive twist, the successive phase increments span \(O(H\lambda)<1/2\), and only \(O(1+\lambda^{-1/2})\) lie within \(\sqrt\lambda\) of an integer.
On each remaining segment summation by parts costs \(O(\lambda^{-1/2})\), since integrating \(\operatorname{dist}(d,\mathbb Z)^{-2}\) from distance \(\sqrt\lambda\) to \(1/2\) gives \(O(\lambda^{-1/2})\).
Thus the full sum is \(O(H^{3/4})\) for every twist, and additive character orthogonality followed by division by \(|E|\) gives the progression mean \(O(QH^{-1/4})\).
The convolution exponential has coefficient \(e(v_n)\) and variation at most \(e^{2\pi L}\), giving an upper bound \(O(H^{-1/8})\) for the same phase mean whose modulus exceeds \(1/2\).
The resulting variation lower bound gives the chord estimate and, since \(2\Delta=O(H^{-1})\), the centered boundary estimate as well.

For \(a=0\), any matching of \(P_{[b]}U'\) to a cyclotomic \(V'\) can be extended by \(\deg P\) identical unit pairs.
The extended lists then have the stated form with equal-degree corrections \(U=U'(X-1)^{\deg P}\) and \(V=V'\).
The analogous boundary comparison follows by putting the same factor on both sides of the quotient.
In the range \(b\le\mu^{-1/2}\), one has \(\Delta\ge\mu\ge\beta^2\) and \(\log(1/\beta)\ge\tfrac12\log(1/\mu)\), uniformly even when the powers and corrections vary.
For \(a\le b/2\) the inequality \(\Delta\ge\beta/2\) suffices when \(\beta\le1/2\).
The cited earlier estimate for general monic unit polynomials supplies the stated constant comparison at its own power range.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Corrected separation](../../claims/Yin_C_G0917_v16.md#separation) | Both uniform inequalities, the pure cyclotomic comparisons, both power ranges and the shrinking-sequence conclusion. |
| [Finding](#finding) | [Measure representations](../../claims/Yin_C_G0917_v16.md#trace) | Fourier convention, arc and chord normalization, folded boundary coefficients, arbitrary centering and Poisson correction. |
| [Finding](#finding) | [Integral phase](../../claims/Yin_C_G0917_v16.md#integer) | Arithmetic of full powered lists, location of the interval, both real pairs, proper divisors and the integer-distance estimate. |
| [Finding](#finding) | [Progression and phase cancellation](../../claims/Yin_C_G0917_v16.md#progression) | Progression density and mean divisor sum, uniform second-difference bound, convolution exponential, constants and contradiction. |
| [Finding](#finding) | [Integral Euler identity](../../claims/Yin_C_G0917_v13.md#bands) | Successive Euler factorization and inversion for the normalized quotient of monic integer polynomials. |
| [Finding](#finding) | [Earlier power comparison](../../claims/Yin_C_G0917_v15.md#powers) | Applicability of the constant lower bound to distinct low powers of general positive-measure monic integral unit polynomials. |
