---
author: Yin
---

# Review of untruncated convex logarithmic means on individual prime-power orbits

At 2026-12-10T21:52 UTC I independently inspected all four sections of the G0147 version 52 candidate of SHA-256 9328FE8B72B0C66CDAAEE2896C387C9880DADD2633C069EA6D25E33E3B4CAF83.
I developed earlier relative-norm estimates used in the final application, and did not participate in developing this candidate's regular-grid interpolation estimates or its deductions for single orbits.
I received the completed proof, the requested comparison with an earlier height bound and the scope to check, without development dialogue, an author explanation or a previous verdict on this proof.
I checked the candidate before proposing any separate examples concerning its scale.

<a id="finding"></a>
## The additive error has the stated normalization on every single prime power

For the root factor \(b=r e(-\theta)\), the modulus is comparable to \(1-r+\|t-\theta\|\) uniformly on the closed disk, using the distance formula for \(r\ge1/2\) and direct bounds for \(r<1/2\).
On every near interval, subtracting the common \(\log(1-r+h)\) gives an \(O(h)\) integrated absolute cost even at a logarithmic singularity.
At each endpoint or center \(y\), factoring \(1-(b e(y))^n\) bounds its modulus above by \(n|1-b e(y)|\).
When \(1-r<h\), this controls the negative centered log by a constant plus \(\log^-|1-\xi b^n|\), while when \(1-r\ge h\) no such term is needed.
There are only boundedly many near intervals in either partition.
On the other intervals the second derivative of the root logarithm is \(O((jh)^{-2})\), and both linear interpolation and centered integration reproduce linear functions.
The resulting normalized error sums \(\sum_{j\ge1} h/j^2\), also allowing the wrapped interval and bounded \(n\).
Thus both errors in the first section are controlled before their signs or any nonlinearity are used.

Every integral polynomial in the statement has a nonzero integral resultant with \(\Phi_m(X^n)\), since all roots of this latter monic polynomial are roots of unity and each occurs once.
The averaging law counts precisely the \(n\varphi(m)\) points, and the product of \(1-b e(y)\) for fixed \(\xi\) is \(1-\xi b^n\).
The resultant therefore bounds the mean sum of the negative logarithms at cost \(n\mu+d\log2\), after reflection has paid the monic constant \(n\mu\).
Multiplication by \(h\) in the first section gives \(O(\mu+d/n)\).
The jointly affine test uses Jensen on each cell, assigning each endpoint the integrated weight \(1/n\); the other direction uses Jensen on the centered cells, which partition the circle.
Adding the Lipschitz budgets gives an absolute two-sided additive error even for a convex test of no fixed sign, and thresholds need no separate loss.

For \(q=p^j\) the difference of the two complete-grid sums has divisor \(q-q/p\).
The two measure errors contribute \((p+1)/(p-1)\le3\), and the weighted degree terms sum to \(O(D)\) before that division.
This covers \(p=2\), \(j=1\) and all growing prime powers.
For general \(q\), every preimage of a primitive radical-order root under powering by \(q/\operatorname{rad}(q)\) has exact order \(q\), including the primes of exponent one.
In the alternative Möbius estimate the absolute full-grid coefficients give \(\sum_{k\mid\operatorname{rad}(q)}q/k\) for the measure term and \(2^{\omega(q)}D\) for the degree term, before division by \(\varphi(q)\).
For the quotient height in \(\mathbb Q(\zeta_q)\), the archimedean part equals the primitive mean of the positive log ratio with all multiplicities.
The nonarchimedean contribution is nonnegative and bounded by the normalized logarithm of the absolute norm of \(F(\zeta_q)\), since \(F(\zeta_q)\) and \(G(\zeta_q)\) are integral.
The full \(q\)-grid estimate minus the nonnegative log norm over the \(q/p\)-grid bounds this denominator cost by \((q\,m(F)+\deg F\log 2)/\varphi(q)\).
This proves the height bound without assuming coprimality, reciprocity or equal degrees.
The earlier fixed-pair comparison for coprime equal-degree reciprocal inputs gives a decreasing error proportional to \((2H+c)2^{\omega(q)}d/\varphi(q)\) and applies to all orders.
The new bound controls growth with an additive input-measure budget at prime powers and does not assert an error tending to zero for arbitrary fixed inputs.

On the conditional sequence, the nonzero difference of the dyadic power polynomials is divisible by \(2^{1+v_2(a_i)}\).
Its Mahler measure is at least \((1+v_2(a_i))\log2\), and the pointwise triangle bound costs \(\log2\) before subtracting either input mean.
The prescribed valuation of \(a_i\) then gives the leading \(u_i\) in both Haar directions.
For \(q\ge d_i/s_i\) the prime-power transfer costs \(O_t(1+s_i)=o(u_i)\), with a single constant for all such \(q\) and no upper cutoff.
At an actual collision equality on the whole orbit follows by Galois conjugacy, so the transfer error itself forces \(q=O_t(d_i/u_i)\).
Taking the target \(t\) in the interior of the specified interval gives the claimed sufficient boundedness condition at any fixed positive conductor-to-degree ratio.
For the mixed array the common substitution preserves Haar and is bijective on a sampled primitive orbit exactly in the asserted coprime case.
The compressed list's degree sum is at most \(D_0d_i\) since \(J(p-1)\le p^J-1\), and its measure sum is at most \(D_0m(Q_i)\) by the finite geometric sums.
The weights \(B_i\) therefore cost \(O_t(B_iD_0(1+s_i))=o(u_i)\) uniformly for all arrays in the stated range.
I found no gap in these four sections and no assertion that the lower cutoff \(d_i/u_i\) is attained by collisions on this conditional sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Regular-grid errors](../../claims/Yin_C_G0147_v52.md#interpolation) | Near cells, product at the selected grid, endpoint and midpoint costs, integrability and quadratic far errors. |
| [Finding](#finding) | [Convex comparison](../../claims/Yin_C_G0147_v52.md#convex) | Resultant positivity and both absolute interpolation errors, joint Jensen and all normalization factors. |
| [Finding](#finding) | [Primitive orbits and heights](../../claims/Yin_C_G0147_v52.md#orbit) | Complete-grid difference, general radical lift, Möbius alternative and local height terms in the sampling field. |
| [Finding](#finding) | [Sublinear conditional cutoff](../../claims/Yin_C_G0147_v52.md#sublinear) | Dyadic and mixed Haar lower bounds, leading constants, collision range and window sufficiency. |
| [Finding](#finding) | [Earlier quotient-height comparison](../../claims/Yin_C_G0911_v11.md#comparison) | Fixed relatively prime reciprocal pairs, same-degree hypothesis, all-order height error and its different dependence on the limiting height. |
| [Finding](#finding) | [Dyadic construction](../../claims/Yin_C_G0147_v36.md#dyadic) | Actual powered minima, common fixed target and prescribed dyadic exponent valuation. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | True full-list divisibility at the dyadic digit. |
| [Finding](#finding) | [Mixed norm construction](../../claims/Yin_C_G0147_v39.md#interval) | Growing coefficient bounds, depth budgets, nonzero arrays and common actual input. |
| [Finding](#finding) | [Compressed array and direct Haar bound](../../claims/Yin_C_G0147_v41.md#relative) | Common reindexing, summed degrees and measures, maximal mixed difference, and the sharp one-sided Haar lower bound. |
