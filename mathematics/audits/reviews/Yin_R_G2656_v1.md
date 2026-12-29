---
author: Yin
---

# Independent review of the reciprocal pair with persistent radial height

<a id="finding"></a>
## Uniformity in the radius and reciprocal completion

At 2026-12-29T11:56 UTC I completed an isolated independent review for Yin of the full statement and argument of [C974 v3](../../claims/Yin_C_G0974_v3.md#statement), before its assessment was added.
The SHA-256 of the reviewed file was 4D6629905523F7D5A9CE2B04BAC13D6FAB76266DEEB1A3A33C2E2BF57C60EBE8.
I had no role in developing the proof.
I formed and reported my initial findings from the claim and the relevant mathematical passages of C917 and C974 v1 before consulting dependency assessments and source records.
I received no earlier verdict or development discussion.

The argument establishes both comparisons in (1) for one pair per sufficiently large integer \(h\), uniformly on the whole closed interval \(1/2\le A\le h\).
In particular, for each fixed \(A\ge1/2\), the lower comparison at \(A\) divided by the upper comparison at \(1\) gives the same positive lower bound for all sufficiently large \(h\).
Taking the lower limit first in \(h\) and then in \(A\) preserves this positive bound.

The conjugate pairing gives real coefficients, and each factor with \(\gamma_j=1/\alpha_j\) has boundary modulus \(e^\delta\).
The positive part of \(\log|B|\) is bounded by \(\mu\), and Jensen at center value one bounds the integral of the negative part by that of the positive part even on a circle through the roots.
Expanding at zero gives the difference of the two exponentials in (3) with the same angular sum \(2^K\cos(n\theta)^K\) in both terms.
The cutoff cancels through degree \(q\) formally, while the mean of \(\Re T\) vanishes on every circle.

At the nearest integer to \(q/h\), the cosine expansion has error \(O(h^{-4})\) in the exponent and \(An_0/q\le1+o(1)\).
The Fourier coefficient \(D_h b_h(n_0/M)r^{n_0}/2\) therefore gives the required lower bound of order \(h^8\).
For (5), the Gaussian bound absorbs polynomial losses up to \(h/2\).
On the remaining positive support the logarithmic derivative of the exponential times the cosine power differs from \(h-x\) by \(O(x^3/h^8)=O(h^{-2})\), and the prefactor is bounded through order two by \(O(h)\).
The resulting \(L^1\) derivative bounds justify the varying symbols directly.
With mesh \(1/M\), the summed absolute second differences are at most \(\|b_h''\|_1/M\) by integrating against the translated triangular weights.
Splitting the kernel integral at \(1/M\) gives \(O(h)\), including the cost of removing its mean.
Poisson averaging contracts the norm of the real harmonic polynomial, so the upper estimate holds at both endpoints as well.
Multiplication by \(D_h/2\asymp h^7\) and (2) give the same order \(h^8\asymp\log q\) for the absolute logarithmic integral of \(F\).

For each fixed sufficiently large \(h\) the annulus avoids every zero of \(F\), allowing arbitrarily accurate relative approximation with a nonintegral rational coefficient at \(q+1\).
After \(p\) is fixed the reversed term tends uniformly to zero up to \(R<1\).
Rouché gives the count \(s\) at \(R\) and for the strict perturbations at radius one.
Any extra interior zero of the limit would violate the latter count on a smaller circle avoiding all zeros of the limit.
Thus Jensen adds the same \(s\log(1/R)\) to the two means at \(R\), even with unit roots in the limit.
The two logarithmic errors give \(4\mu/5\le m(p_D)\le6\mu/5\), with \(\mu\sim h^{10}e^{-h^2/2}\).

The finite set of torsion zeros of the nonzero Laurent difference permits arbitrarily large common multiples \(d\) as required.
At a root of \(Q\), either possible vanishing factor of \(P\) would force \(\zeta^d=1\).
The inequality \(D-\deg p>\deg p\ge q+1\) preserves the prescribed coefficients, and reversal gives monic reciprocal polynomials of even degree \(d\).
The two binomial factors cost \(O(1)\) on the chosen radii and have zero full logarithmic measure.
Jensen bounds the radial means between zero and the full measures, so the maximum identity gives the second comparison.
For \(N=q\), \(p=\Delta=1\) and small total measure, the earlier four-term bound has order \(\log q\) from \(\log(q^2/(q-1))\).
This comparison supplies no four-term relation or integrality beyond the first discrepancy.

I found no mathematical gap or unresolved source use at this scope.
I accepted the recorded measure convention, Jensen, Poisson and Rouché statements after matching their hypotheses.
For \(k=\deg p\) and \(a(z)=z^kp(1/z)\), the construction is \(z^{D-k}a+a^*\) with a monic rational seed.
Hironaka's integer-seed formula supplies attribution only.
I used the existing source inspections without rereading the originals or auditing their proofs, and checked only the cited formulas and methods of the earlier claims.
This review covers the intermediate claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0974_v3.md#statement) | All pair hypotheses, uniform comparisons, iterated lower limits and scope of the comparison. |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G0974_v3.md#roots) | Depth, multiplicities, (2)–(3), formal cancellation and full mean. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0974_v3.md#size) | Both bounds in (4), derivative estimates (5), sampling, Poisson averaging and transfer to the logarithm. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0974_v3.md#completion) | Approximation, counts, positive small measure, reciprocity, coprimality, prefix and both radial integrals. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural log integral with probability arclength and unit roots, without denominator clearing. |
| [Finding](#finding) | [Four-term bound](../../claims/Yin_C_G0974_v1.md#test) | Order of the right side of (1) at the specified parameters only. |
| [Finding](#finding) | [Constant-one factors](../../claims/Yin_C_G0917_v95.md#cutoff) | Factor formula and boundary normalization with repeated roots. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [Second differences](../../claims/Yin_C_G0917_v25.md#interpolation) | Summation by parts with the new derivative bounds proved in (5). |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Reproduction and positivity with mass one for continuous harmonic data. |
| [Finding](#finding) | [Salem–Boyd construction](../literature/Hir06/Yin_U001.md#hir06-u001) | Construction attribution and limits on external root results. |
| [Finding](#finding) | [Seed convention](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Published page 504, equation (4), with reversal as on page 497. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparisons on the three circles with multiplicities. |
