---
author: Yin
---
# Independent review of short integer relations in a Mahler-measure interval

<a id="finding"></a>
## The two relation bounds and the exceptional-prime estimate

At 2026-12-10T08:45 UTC a reviewer for Yin examined all five mathematical sections of the fixed Claim.
The reviewer took no part in its development and received only the fixed Claim, the scope of the review, the applicable rules and access to the cited mathematical inputs.
No development discussion, drafts, author explanations or earlier reviews of this Claim entered the inspection.

For the first condition, inclusion-minimality guarantees that the upper block at each cut has nonzero value even after the smallest exponent of that block is removed.
Its integral norm has absolute value at least one.
The factors at expanding embeddings contribute \(|\beta_i|^{-(n-\deg f)}\) to its upper bound, so each gap costs at most \(d\log L_0/m(\beta)\).
The gaps telescope to the span, and every occupied integral coefficient costs at least one unit of length.
This verifies (2), including a relation translated from negative exponents.
The cited [successive-gap estimate](../literature/AD22/Yin_U001.md#lacunary) uses the same product-formula step.

Preservation of degree gives \(m(\beta^p)=p\,m(\beta)\), which exceeds \(\log L_0\) at the stated threshold.
If the compressed polynomial \(H\) vanished there, monic division and additivity of logarithmic Mahler measure would give \(m(\beta^p)\le m(H)\le\log L_0\).
Consequently both \(P(\beta^p)\) and \((H/P)(\beta^p)\) have nonzero integral norms.
Dividing by the absolute norm of the latter can only decrease the upper bound, even for a cofactor of positive measure.
Taking the product of \(\ell(H)\max(1,|\beta_i|)^{p\deg H}\) and inserting (2) yields (1) with exactly the claimed normalization.

For the rationally dependent support, scalar extension preserves the rank \(s-1\) of its columns because the \(d\) embeddings identify the extended field algebra with \(E^d\).
The signed minors of independent rows therefore give a nonzero multiple of the primitive kernel vector.
A Bézout combination of its coordinates expresses the multiplier as an algebraic integer.
For the largest coordinate, averaging the logarithmic determinant bound over \(\operatorname{Gal}(E/\mathbb Q)\) contributes at most \(a_s m(\beta)/d\) for each of the \(s-1\) rows, while the averaged logarithm of the multiplier is nonnegative.
This bounds the largest coefficient by \((s-1)!\exp((s-1)a_s m(\beta)/d)\).
Multiplication by \(s\), followed by \(a_s\le Cd\), proves the stated uniform integral length bound.

If the two conditions cover the interval, a single prime above the fixed threshold works for every eligible unit and meets the hypothesis of the [prescribed-interval criterion](../../claims/Yin_C_G0911_v1.md#window).
Conversely, failure of either asserted divergence supplies an infinite subsequence with one finite bound on the relevant quantity.
With \(u=t\) and \(v=t+1\), the corresponding relation estimate bounds the normalized log resultant at one fixed prime, contradicting the divergence on every subsequence of the [simultaneous sequence](../../claims/Yin_C_G0911_v1.md#simultaneous).
The convention of infinite span for a missing relation preserves this implication.

For the last estimate, the distinct positive heights \(h(\alpha)\) and \(p h(\alpha)\) for the exceptional primes force all the corresponding minimal polynomials to be distinct irreducible factors of \(F\).
Their degrees give \(d+\sum d_p\le\deg F\), and the polynomial \(X^p-\alpha^p\) over \(\mathbb Q(\alpha^p)\) gives \(d_p\ge d/p\).
These two inequalities prove (3) even when a power loses degree.
The chosen finite set contains a nonexceptional prime \(p>L\), for which reduction modulo \(p\) places \(F(\alpha^p)\) in \(p\mathbb Z[\alpha]\).
Its nonzero norm is divisible by \(p^d\).
The archimedean upper bound then gives the claimed minimum, strictly positive because the set is finite and each of its primes exceeds \(L\).
The comparisons accurately describe [Mignotte's minimal-polynomial bound](../literature/Mig78/Yin_U001.md#proposition-5-length) and the [cyclotomic-cofactor estimate](../../claims/Yin_C_G0221_v1.md#short-annihilator-degree-cost).

All five sections pass at their stated scope.
The interval criterion and the simultaneous sequence serve as fixed inputs.
Coverage of every eligible unit by the proposed relations remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Window theorem](../../claims/Yin_C_G0912_v1.md#window) | Both alternatives, uniform threshold, normalized resultant and conditional gap. |
| [Finding](#finding) | [Span compression](../../claims/Yin_C_G0912_v1.md#compression) | Minimal subsum, integral norm at every gap, nonvanishing and cofactor division. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0912_v1.md#coefficients) | Rank, primitive minors, Galois averaging and uniform integral length. |
| [Finding](#finding) | [Divergence of relation complexity](../../claims/Yin_C_G0912_v1.md#escape) | Both divergence statements on the prescribed simultaneous sequence. |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G0912_v1.md#exceptional) | Sum of reciprocal primes, full-degree count and measure bound with degree loss. |
