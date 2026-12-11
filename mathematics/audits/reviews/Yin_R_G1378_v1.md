---
author: Yin
---

# Independent review of the first doubling trace and finite cyclotomic tests

At 2026-12-11T04:29 UTC a reviewer for Yin independently examined all three sections of G0147 v125, the cited source units and the primary passages identified below.
The reviewer previously worked on filtered Salem traces in v117 and received the present claim after its proof was fixed.

<a id="finding"></a>
## The Salem traces, exterior reflection and both signs in the finite tests

I find (1)–(6) valid in their stated ranges.
The irreducible construction gives a formal first coefficient of unbounded magnitude as its exterior radius grows, with a first boundary Fourier coefficient tending to zero.
The fixed-radius construction makes that Fourier coefficient diverge with either sign along reducible polynomials.

I checked Corollary 9 and Lemmas 11–12 on pp. 8–10 of the retained McKee–Smyth preprint.
For \(q=2k\ge2\), the explicit common exponent contains both primes 2 and 3.
The other exponents are distinct odd primes coprime to it.
Lemma 12 chooses the smallest eligible primes, but its torsion exclusion uses only pairwise coprimality and the common-exponent property.
Two powered coordinates equal to one force the parameter to equal one, and on a constant-first-coordinate coset its \(e_1\)-st power is one, which forces a second powered coordinate to be one.
The pole of the bracket in (1) at one has residue \(-\sum_i1/e_i\), giving exactly \(q-1\) removable factors in the specialized numerator.
The monic interlacing numerator after division is cyclotomic-free and has degree \(2+\sum_i e_i-(q-1)>2\).
On pp. 23–24 of the retained Roy–Yatsyna preprint I checked the identification \(n=q-1\) and the condition \(n\ge10^4\) on Proposition 7.1 used for the prescribed-degree conclusion.

The first two nonconstant coefficients of the reversed monic polynomial are \(k-1\) and \(-1\).
Indeed the quadratic contribution from \((1-z)^{-(2k-1)}\) is \(k(2k-1)\), exactly canceled by the product of \(-kz\) with the linear term of that series.
Newton's identities give \(T_1=1-k\) and \(T_2=(k-1)^2+2\).
Thus \(D=k^2-k+2\), and the formal coefficient has sign \(-D\).
The exterior equation forces \(k<\tau-\tau^{-1}\), which bounds the possible \(D\) at bounded radius regardless of the other exponents.

For a conjugation-invariant root list the first Fourier coefficient of the boundary logarithm equals minus half the sum after reflection.
The exterior root therefore contributes \(\tau^{-2}-\tau^{-1}\) in the reflected doubling difference in place of \(\tau^2-\tau\).
The circle-root expansions converge radially in \(L^2\), hence also in \(L^1\), including when the quotient has a common boundary zero.
Substituting \(u=\tau-\tau^{-1}\) in (4) gives at \(u=k\) the positive residual \(4/(k^2+2+k\sqrt{k^2+4})\).
Summing over all integer exponents from three upward bounds \(u-k\) by \(\tau^{-3}/((1-\tau^{-1})(1-\tau^{-3}))\).
The lower bounds \(\tau>k\) and \(\tau>(1+\sqrt5)/2\) make this \(O(k^{-3})\) uniformly, and differentiation costs \(O(k)\) throughout the indicated interval.

For \(1\le a,b\le H\) both \(a\) and \(b\) avoid every odd prime in the construction, even when \(ab>H\).
The two primitive sums in each pair are \(\sigma\) and \((-1)^{ab}\sigma\).
Powering preserves the first conductor and takes the second bijectively to order \(2V_i\) or \(V_i\), with distinct odd parts throughout.
Any collision between powers of distinct seed conjugates would transport to a collision involving its unique largest conjugate, and a torsion power would force the seed itself to be torsion.
Every added conductor \(N\) after powering contains at least two primes exceeding \(m\).
I checked the theorem on p. 75 of Louboutin for \(N>m>1\) and the evaluation of \(\Phi_N(1)\) on p. 76 for \(m=1\).
The two large prime factors exclude every exceptional ratio \(N/m=p^j\), including when \(m\) shares a factor with \(N\).
Resultant multiplicativity then yields (6) for all three independent indices.
The added reflected coefficient is \(-r\sigma\) because the exterior pair is fixed.

At fixed nonzero Fourier frequency \(h\), once \(H\ge |h|\), the added projected moments have total modulus at most \(2r\) before normalization.
The fixed seed contributes at most its degree, while the added degree is at least \(2r(H-1)^2\).
The normalized moments therefore vanish along the stated diagonal, proving weak convergence by density of trigonometric polynomials.
Agreement of the odd traces holds in the indicated finite windows, hence eventually at each fixed odd exponent.
This construction leaves divergence on irreducible Salem minima of bounded exterior radius open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First two traces](../../claims/Yin_C_G0147_v125.md#trace) | Exponent choices, exact factor removal, full Salem minimum, degree, Newton sums, formal sign and exterior-radius restriction. |
| [Finding](#finding) | [Exterior reflection](../../claims/Yin_C_G0147_v125.md#reflection) | Boundary sign and normalization, unit roots, conjugate list, residual at \(k\), geometric tail and uniform derivative estimate. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0147_v125.md#tests) | Both prescribed signs, three independent indices, orbit distinctness, primitive resultants including index one, projected moments and reducibility. |
| [Finding](#finding) | [McKee–Smyth common exponent](../literature/MS05/Yin_U001.md#ms05-hypersurface-and-killer) | Number of powered coordinates, explicit composite even killer and scope of the constant-coordinate condition. |
| [Finding](#finding) | [Arbitrary eligible primes](../literature/MS05/Yin_U001.md#ms05-arbitrary-distinct-prime-construction) | Exact Salem polynomial, torsion exclusion, factor at one and degree for unrestricted distinct eligible primes. |
| [Finding](#finding) | [Roy–Yatsyna exterior equation](../literature/RY26/Yin_U001.md#exterior-root-measure-expense) | Section 7 parameter change and positive root equation, with separate prime-representation hypothesis for prescribed degrees. |
| [Finding](#finding) | [Reflected Fourier coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Constant exterior boundary modulus, first harmonic of the analytic outer logarithm and circle-root convergence. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Prime-power ratios for larger conductor and smaller index \(>1\), evaluation at one, absolute-value convention. |
| [Finding](#finding) | [Finite paired tests](../../claims/Yin_C_G0147_v48.md#prefix) | Earlier parity, prime-power exceptions and powered-orbit arguments used for comparison. |
