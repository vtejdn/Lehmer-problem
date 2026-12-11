---
author: Yin
---

# Review of the signed arm bound and its reciprocal completions

<a id="finding"></a>
## Signed residues, bounded variation and sparse completion

At 2026-12-11T05:40 UTC, an agent for Yin independently reviewed the whole argument in G0147 v139.
The reviewer had no role in its development and received the fixed argument and the locations of its inputs without exploration notes, proof-development discussion, author explanations or earlier findings on this argument.
The stated bound on the sum of absolute arm weights follows uniformly from the logarithmic measure bound and the exterior-root count, including for a seed with a zero constant coefficient.
The trace and single-factor completion conclusions follow at their stated scopes.

At a nontrivial \(a\)-th root \(\zeta\), direct division by the derivative of \(z^a-1\) gives the residue \((1-\zeta)/a\).
This leaves precisely the primitive orbits with nonzero signed mass as simple poles.
Their shared monic denominator divides the lcm of the original integral denominators, and monic division preserves integrality after cancellation.
The moving zero of \(C(1-sS)\) has radial derivative \((\operatorname{Re}\zeta-1)\sigma_\zeta\) at \(s=0\).
For positive \(s\), real coefficients and the reversal identity restrict a circle zero to \(1\), since nonzero residues exclude every pole.
There is at most one such parameter, and the spatial derivative at its crossing is \(C(1)/2\).
Continuity of the roots, counted with multiplicity, therefore allows a change of at most one in the exterior count, including when \(s=1\) is the exceptional parameter.
Every negative primitive orbit away from \(1\) consequently has size at most \(k+1\).

Expanding the partial fractions at zero gives \(u_j-u_{j+1}\) with the displayed sign for every \(j\ge0\).
The exterior roots of the monic seed have modulus at most \(e^B\), so each reciprocal pole of \(G/G^*\) in the disk has modulus at least \(e^{-B}\).
After the stated Blaschke multiplication, circle zeros cancel by conjugation, and the maximum modulus principle applies even when the reversal loses its leading coefficient.
On the half-radius disk, \(\lvert z-b\rvert\ge e^{-B}/2\) and \(\lvert1-\bar b z\rvert\le3/2\).
The bound on \(S\), Cauchy's inequality and \(\lvert1-u_0\rvert\le e^B\) then control the moments through the fixed lcm \(M\).

In the weighted moment \(2(u_0-u_M)\), all potentially negative masses have multiplier zero.
On each primitive orbit outside \(\mu_M\), the power map is uniform on the primitive roots of order \(d/\gcd(d,M)>1\), and their mean real part is at most \(1/2\).
This bounds the mass outside \(\mu_M\) even for orders having individual points close to \(1\).
Subtracting that mass's moments leaves all \(M\) Fourier coordinates on \(\mu_M\) bounded, so inversion controls the total variation there as well.
I checked the probability normalization and the integer coset coefficients in Sanders's Theorem 1.1 in the local arXiv v5 edition, printed pages 1–2.
I used the theorem at statement level.
The integral moments have precisely the required algebra norm because their normalized Fourier transform recovers the masses up to inversion.
Averaging any coset term over units gives a single gcd orbit with the factor \(1/\varphi(m/g)\).
Inclusion–exclusion yields divisibility coefficients of total absolute value \(2^{\omega(m/g)}/\varphi(m/g)\le2\), including the zero residue class.
Möbius inversion on the divisors of \(N\) recovers the actual weights, giving the asserted bound independently of \(N\).

The nonempty membership patterns for \(t\) arms expand into at most \(\sum_{I\ne\varnothing}2^{t-|I|}<3^t\) full root groups before deleting \(1\).
Each group contributes either zero or at most \(j\) to trace \(j\), and the coefficient at infinity adds \(W\) to the first trace of the reduced denominator.
The cited positive star example has root between \(25k-1\) and \(25k\) at the seed stage, so its growing measure is consistent with this obstruction.
The comparison with the quartic criterion applies to its unbounded-seed-trace hypothesis.

Multiplication by \(R_0\) introduces only cyclotomic factors and gives the stated coefficient length because each of the \(t\) binomial factors has length two.
Reversal at the monic degree gives \(R_0^*=(-1)^tR_0\), and \(n\ge1\) gives a monic unit completion for either sign.
When its entire nontorsion divisor is \(Q^e\), the reversed bounded-length parent supplies one factor in v126, with bounded support size and \(m(Q^e)\) bounded by the logarithm of the parent's length.
The noncyclotomic unit \(Q\) has positive measure by Kronecker's theorem.
The logarithmic doubling series scales by \(e\), which preserves its first index and bounds the coefficient for \(Q\).
For the positive completion, evaluation at the Pisot root gives \((1-\theta)C(\theta)<0\), and monicity provides a real zero above \(\theta\).
For an output with one exterior root, its measure therefore bounds the input measure, as required.
The reviewed coefficient estimate covers the complete nontorsion part and extraction of one repeated irreducible factor when it constitutes that whole part.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed weights](../../claims/Yin_C_G0147_v139.md#weights) | Uniform hypotheses and conclusions, residues, cyclotomic reduction, integrality and reversal. |
| [Finding](#finding) | [Signs and moments](../../claims/Yin_C_G0147_v139.md#signs) | Exterior-root motion and endpoint, bounded orders of negative orbits, Fourier difference, Blaschke estimate and bounded low moments. |
| [Finding](#finding) | [Total variation](../../claims/Yin_C_G0147_v139.md#variation) | Primitive-orbit average, control on the finite exceptional group, Sanders normalization, unit averaging and recovery of the original coefficients. |
| [Finding](#finding) | [Trace and completion consequences](../../claims/Yin_C_G0147_v139.md#traces) | Pattern expansion, trace, corrected parent length, signs, genuine first index for a pure power, and comparison of positive exterior roots. |
| [Finding](#finding) | [Star residue argument](../../claims/Yin_C_G0147_v136.md#star) | Simple residues, zero velocities, reversal and the only possible crossing, with the signs checked anew for v139. |
| [Finding](#finding) | [Scaled positive seeds](../../claims/Yin_C_G0147_v138.md#seeds) | Common positive weight five and growing Pisot root in the example used for comparison. |
| [Finding](#finding) | [Finite-group Fourier algebra theorem](../literature/San20/Yin_U001.md#san20-u001) | Probability normalization, finite abelian group, integer values and uniform signed coset count in Theorem 1.1. |
| [Finding](#finding) | [Membership patterns](../../claims/Yin_C_G0147_v130.md#parts) | Exact expansion by nonempty intersections of full root groups at their gcd. |
| [Finding](#finding) | [Quartic test](../../claims/Yin_C_G0147_v133.md#poles) | Its bounded-measure sufficient construction assumes that the absolute first trace of its seeds grows without bound. |
| [Finding](#finding) | [Corrected sparse parent](../../claims/Yin_C_G0147_v126.md#coefficient) | Single reversed parent at doubling, bounded support and measure, normalized cyclotomic correction and the genuine first coefficient of the nontorsion divisor. |
