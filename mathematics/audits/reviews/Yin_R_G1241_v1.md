---
author: Yin
---

# Review of growing power ranges at vanishing archimedean measure

At 2026-12-10T17:26 UTC the reviewer completed the independent review of the four sections of registered G0910 physical version 6 and the interfaces listed below.
The reviewer worked on other Salem families with integral coefficients and did not develop this one-prime-denominator construction or its all-pairs extension.
The inputs were the proposed mathematical text and the relevant fixed results, without the development discussion of version 6.

<a id="finding"></a>
## Frequency signs, one-prime perturbations and the range at the actual measure

The Fourier interaction is positive for every pair of distinct powers on the same probability distribution.
The density has integral one, is even and stays between \(1/2\) and \(3/2\) for sufficiently small fixed positive \(\epsilon\) since its sum is finite.
Every listed frequency has exactly one chosen prime divisor greater than \(H\), because its other factor is an integer between one and \(H\).
If both \(ak\) and \(bk\) occur, the prime distinguishing \(ak\) divides \(k\), since it cannot divide \(a\), and it therefore distinguishes \(bk\) as well.
Each such block has only two different positive frequencies, with Fourier coefficients \(+\epsilon/2,-\epsilon/2\).
For the chosen pair the term at \(k=r_{a,b}\) contributes \(\epsilon^2/(4r_{a,b})\), and any hits from blocks attached to other pairs with the same reduced ratio contribute with the same sign.
Integrating the locally integrable circle logarithm against the finite Fourier expansions justifies the sum without pointwise convergence at its singularities.

The off-diagonal terms from two independent samples have bounded second moments because integer multiplication preserves an upper bound on their densities and the log kernel is square-integrable.
Evenness gives the same mean for each of the four sign choices.
Only \(O(m^3)\) ordered pairs of off-diagonal terms share indices, so the variance after normalization by \(m^2\) tends to zero.
The same-index terms in a mixed product have nonzero multipliers \(a-b\) and \(a+b\), and the discriminant uses only distinct copies, with multiplier \(2a\) at equal sample index.
Bounded expected absolute logarithms make these \(O(m)\) terms negligible in probability on the \(m^2\) scale.
For fixed \(H\) a finite intersection therefore preserves the positive lower bounds for all mixed products and finite negative lower bounds for all powered log discriminants.

Every \(a\le H\) is coprime to \(L\) and \(n=1+LmH!\), and \(\gcd(L,n)=1\).
Thus powering preserves each regular polygon's full multiplicity and merely raises its parameter to the indicated exponent.
Two degree-\(L\) polygons at parameters \(u,v\) have absolute resultant \(|u-v|^L\), and a single polygon on the unit circle has discriminant modulus \(L^L\).
Their product formula gives \(2Lm\log L+L\log|\operatorname{disc}F_{[a]}|\) for \(V_{[a]}\), including all pair interactions with their required multiplicities.
The analogous two polygons of \(U\) have mixed log resultant at least \(-O_H(n)\) and log discriminant \(2n\log n-O_H(n)\) by the fixed interval for \(\phi\).
Across the two polygon sizes the absolute resultant is a single \(|u^L-v^n|\), so each comparison contributes \(O(m)\) terms with uniformly integrable negative parts.
For fixed compact conjugates of \(Q\) the same logarithmic integrability applies, and its off-circle conjugates eventually have powered modulus tending to zero or infinity at the long polygon evaluation.
The finitely many self-comparisons of \(Q\) have no zero: its powered minima retain degree from the unique exterior conjugate and have distinct exterior roots.
Markov's inequality permits a simultaneous loss at most \(Lm\) in all cross terms with probability tending to one, after incorporating their bounded multiplicities.
For any fixed \(\eta>0\) with \(C_H\eta<1\), \(2Lm\log L-C_HLm^2\ge Lm\log L\).
The discriminants therefore exceed one, and the positive mixed term of order \(Lm^2\) dominates the losses \(O_H(n+Lm)\).
The degree is comparable to \(Lm\) for fixed \(H,Q\) and large \(L\), so all normalized log resultants eventually exceed any fixed \(T\).

The comparison blocks have constant terms one and zero coefficients from index one through \(L-1\).
Reciprocity moves the resulting prefix of \(QUV\) to its leading end, and the unit-triangular lift transfers it to the first \(L-1\) nonleading trace coefficients.
For \(L>h\) these coefficients fix the first \(h\) power sums by Newton's identities, including when the reference polynomial has smaller degree than the prefix.
In that case its reciprocal series is padded by zero coefficients, and its logarithmic derivative still gives the same power sums.
The open root, measure, discriminant and resultant constraints are finite at each chosen degree.
The dense ring \(\mathbb Z[1/q]\) permits approximation while fixing the leading prefix, including rational prefix coefficients whose denominators are powers of \(q\).
After fixing all nonconstant entries, one may place the trace constant at valuation \(-J\) with \(J\) coprime to the trace degree \(g\) and so large that the other coefficients lie strictly above the endpoint segment of its Newton polygon.
The numerator restriction prime to \(q\) still gives a real mesh tending to zero.
Every root of the trace has valuation \(-J/g\), forcing a monic rational factor to have degree divisible by \(g\).
A real embedding at a compact trace root makes the discriminant \(x^2-4\) negative, so the inverse quadratic lift is irreducible of degree \(2g\).
The single positive exterior root again gives degree preservation at every power.
The nonintegral trace constant precludes an integral monic lift since the reverse triangular calculation would make the trace polynomial integral.
Clearing the monic rational minimum primitively therefore costs a positive power of \(q\) in the leading coefficient and at least \(\log q\) in logarithmic Mahler measure.

In the seed polynomial the \(\ell\) zeros of \(C_\ell\) are the distinct values \(2\cos((2j-1)\pi/(2\ell))\) for \(1\le j\le\ell\).
The extra root at two is simple with derivative two.
A sufficiently small subtraction \(q^{-J}\) moves that root to the right of two while the other \(\ell\) roots stay simple and compact.
Arbitrarily large \(J\) coprime to \(\ell+1\) give the same valuation and nonsquare arguments, also for \(q=2\).
The unperturbed lift is exactly \((z-1)^2(z^{2\ell}+1)\), whose power sums are two up through \(h_j<\ell\) because the regular \(2\ell\)-gon contributes zero there.
The perturbing monomial of index \(\ell+1\) preserves this prefix.
The exterior trace tends to two, so its lifted positive logarithmic measure \(\mu_0\) can be chosen below \(1/j\) before any power range is set.

With \(H=\lceil4/\mu_0^2\rceil\) fixed, the construction permits \(d>j\) and \(1/d<\mu_0/2\).
The final \(\mu_j\) therefore lies strictly between \(\mu_0/2\) and \(3\mu_0/2\), tends to zero, and satisfies \(\mu_j^{-2}<H\).
Both the actual power range and the target \(B_j+\log(2/\mu_j^2)\) lie within the preselected bounds.
For a fixed positive interval and finite prime set, \(a<v/\mu_j\) implies \(pa<\mu_j^{-2}\) eventually for every prime in that set.
As \(p^{1+v_p(a)}\le pa\) at each comparison, subtraction of the stated arithmetic floor still leaves a divergent excess, uniformly in these windows.
The usual local coefficient congruence applies at \(p\ne q\) because the coefficient map is integral and the base congruence \(t^p=t\) holds in the residue field \(\mathbb F_p\).
All absolute-value inequalities hold also for exponents involving \(q\).
On the window the sum of the two archimedean logarithmic measures is at most \((1+p)v\), and the powers are coprime.
The signed-count inequality hence forces divergence of the arc root-mean-square, and the correction inequality at \(k=\lfloor Cd\rfloor+1\) forces divergence of the logarithmic error for every real approximant of degree at most \(Cd\).
The estimates pertain to the monic one-prime-denominator model at its archimedean measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Power ranges at the final measure](../../claims/Yin_C_G0910_v6.md#range) | All pair and discriminant inequalities, exact prefix, window consequences and denominator cost. |
| [Finding](#finding) | [Frequency blocks](../../claims/Yin_C_G0910_v6.md#frequency) | Unique large prime per support frequency, all ratio coincidences and the positive interaction. |
| [Finding](#finding) | [Simultaneous amplification](../../claims/Yin_C_G0910_v6.md#amplification) | Same-index and independent-index kernels, full powered polygon products, discriminants, prefix and one-prime perturbation. |
| [Finding](#finding) | [Small trace seed](../../claims/Yin_C_G0910_v6.md#seed) | Compact and exterior roots, coprime valuation denominator, trace prefix and noncircular order of quantifiers. |
| [Finding](#finding) | [Circle logarithm and sampling](../../claims/Yin_C_G0910_v5.md#energy) | Fourier normalization, logarithmic integrability and second-moment inputs. |
| [Finding](#finding) | [Polygon blocks](../../claims/Yin_C_G0910_v5.md#blocks) | Binomial discriminants, coprime cross evaluation, uniform density and negative-part bounds. |
| [Finding](#finding) | [One-prime perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Dense coefficient neighborhoods, irreducibility from the valuation segment and a compact trace embedding. |
| [Finding](#finding) | [Signed arc inequality](../../claims/Yin_C_G0911_v16.md#counts) | Applicability to monic rational reciprocal powers and the root-mean-square consequence. |
| [Finding](#finding) | [Correction inequality](../../claims/Yin_C_G0911_v15.md#correction) | Degree-normalized logarithmic error bound for real trace polynomials. |
| [Finding](#finding) | [Local coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Integral coefficient map and its local contraction at comparison primes away from \(q\). |
