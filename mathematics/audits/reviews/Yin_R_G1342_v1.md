---
author: Yin
---

# Review of signed power comparisons on a window

On 2026-12-11 at 01:11 UTC, a separate agent reviewed the three fixed sections of G0147 v89 for Yin, including the corrected locator for degree-preserving descent.
The reviewer did not develop the argument and received the fixed text and its direct inputs without author explanations, exploration notes or previous findings on this proof.

<a id="finding"></a>
## The product of the prime powers gives the stated tails and trimmed means

For the exponent \(kq\) in v87, take \(s=qk_S\) and \(r=k/k_S\).
These factors are coprime, \(\operatorname{rad}(s)=q\), and \(A(s)=\sigma(q)/q\).
Every term of the Möbius sum has the form \(b^{-1}T_{q/b}T_k f\) up to sign, with \(b\mid q\).
Its norm is at most \(Y_k/(kb)\) by contraction, also for a signed correction since the powered logarithm identity holds almost everywhere in \(L^1\).
Multiplying the lower bound of v87 by \(2kq\) therefore gives the term \(qk_S\), the exponential cost \(Wk\mu\sigma(q)\), and the subtractions \(1+2kq|M|\) in (1).
The nonzero signed comparison assumption is preserved and the correction is powered from its base at every step.
For \(k\mu\le v\), \(1+2kq|M|+2\sigma(q)Y_k\le[1+2\sigma(q)(1+Wv)](1+Y_k)\).
This gives the same \(A_q k_S\) for the pointwise infimum over all allowed comparisons.

For a threshold \(y=x/A_q\), the free exponents on the last \(s-1\) primes have \(\gg_q(\log y)^{s-1}\) choices and product at most \(\sqrt y\).
Completing with the least adequate power of the first prime keeps the product in \([y,p_1y)\), with distinct primes ensuring distinct products.
For each product \(m\), counting multiples of \(md\) for \(d\mid q\) with Möbius signs gives \(H\varphi(q)/(qm)+O(2^s)\) independently of the starting point of the interval.
Choosing the upper threshold constant small enough absorbs the error for every chosen \(m\).
The classes have distinct exact prime parts, so their counts add and give (2), including \(s=1\).

For the trimmed estimate \(Q\le T/2\) implies \(D\ge Q\) and \(H/m\ge2(h+1)\) for every divisor \(m\) of \(Q\).
The clipped summand is at least \(A_q(k,Q)\), and at least \(H/m-1-h\ge H/(2m)\) multiples of \(m\) survive any deletion.
The resulting sum \(\sum_{m\mid Q}\varphi(m)/m\) is exactly the product in (3).
The original divisor argument in the one-prime comparison uses its own statistic and serves as the comparison for the logarithmic power.
Clipping \(Z_k-1\) instead costs at most one per surviving index.
For the increasing product of primes, the modulus-one prime number estimate gives \(\log\sigma(q)=y+o(y)\) and \(s\sim y/\log y\).
For fixed \(\epsilon>0\), eventually \(\sigma(q)\le\ell\), so the logarithmic cost of \(A_q/2\) is \(O_{W,v}(\ell)\).
Each of the \(s\) factors contributes at least \(\ell-\log(s\log y)-O(1)\) after taking logarithms, uniformly over the primes concerned.
As \(s\sim(1-\epsilon)\log\ell/\log\log\ell\), division by the proposed scale and then taking \(\epsilon\) to zero proves (4).

The algebraic identity for the two squared moduli applies off their finite zero sets for each \(p,k\), with integrable logarithms.
Its integral and the triangle inequality give \(2L_{p,k}+\log 2\ge Y_k(P_p/P_1)+2k\mu\).
Also \(2L_{p,k}\ge(p+1)k\mu\).
For each degree the Gram form with the sum of the squared moduli as weight is positive definite, and the prediction quotient minimizes the squared norm over polynomials normalized at zero.
Jensen bounds this minimum below by the geometric mean of the weight, with the same conclusion for degree zero and for common circle zeros of the two powers.
Thus each log quotient bounds both \(\log2\) and \(Z_k-1\), which gives the factor \((\log2)/(1+\log2)\) after minimizing over the permitted primes and sections.
Clipping preserves this comparison up to the same constant, rescaling the threshold in (2) changes only fixed constants, and a fixed factor disappears in the normalized logarithm in (4).
The corresponding transfer for \(L_{p,k}\) on \(k\mu>u>0\) uses its positive lower bound there.
The cited descent selects replacement units of no greater positive measure whose powers retain degree, reciprocal once the measure is sufficiently small.

For the shrinking-window density, \(\log \sigma(q)\sim y=\tfrac14\log D_0\) gives \(q/H\le H^{-1/2}\) and \(\kappa\sigma(q)\le1\) eventually.
By partial summation at modulus one, \(\sum_{p\le y}1/p=\log\log y+C+o(1)\), hence \(q/\sigma(q)\gg1/\log y\).
The exact residue density for avoidance of all primes from \(y^a\) to \(y\) tends to \(a\) by the same estimate and the convergence of \(\sum_p p^{-2}\).
The incomplete period costs \(O(q/H)\) in proportion.
Every other index has \(k_S\ge y^a\), proving (5) simultaneously with an eventual exceptional proportion below \(\eta\).
For the last restriction on the full positive window, squarefree \(k\) give \(k_S\le q\), and \(q^2e^{-Wuq}\) is bounded.
Counting the remaining prime squares after a fixed cutoff has a normalized endpoint error \(O_{u,v}(\sqrt\mu)\) since the window length is asymptotic to \((v-u)/\mu\).
This checks the restriction on the certificate, while the actual norms on those indices remain undetermined.
The accepted prime number theorem was checked at statement and applicability depth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Simultaneous valuation product](../../claims/Yin_C_G0147_v89.md#product) | Exact coprime factorization, contraction, constants in (1), permitted corrections and the common infimum. |
| [Finding](#finding) | [Tails and trimmed means](../../claims/Yin_C_G0147_v89.md#tails) | Exact valuation counts, arbitrary deletion and cap, prime-dependent cutoffs, product estimate and limiting constant in (4). |
| [Finding](#finding) | [Power and prediction windows](../../claims/Yin_C_G0147_v89.md#powers) | Transfers to all finite prediction sections and rates, shrinking-window density, degree-preserving selection and the squarefree scope limitation. |
| [Finding](#finding) | [Signed Möbius difference](../../claims/Yin_C_G0147_v87.md#row) | Unconditional inequality before the original-norm restriction, with its full powering, nonconstant comparison and normalized averaging maps. |
| [Finding](#finding) | [Earlier trimmed logarithm](../../claims/Yin_C_G0917_v5.md#window) | Comparison only with one-prime valuation levels, an original interval denominator and arbitrary deletions. |
| [Finding](#finding) | [Prime number estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Accepted modulus-one prime count and partial summation for the prime sums and prime products in (4) and (5). |
| [Finding](#finding) | [Dyadic rate identity](../../claims/Yin_C_G0147_v58.md#limit) | The pointwise hyperbolic cosine identity and its integral, extended directly to the two full powers in the claim. |
| [Finding](#finding) | [Finite prediction ratio](../../claims/Yin_C_G0147_v87.md#determinants) | The Gram determinant variational identity and Jensen estimate, with the same argument for arbitrary output primes and degree zero. |
| [Finding](#finding) | [Degree-preserving descent](../../claims/Yin_C_G0911_v1.md#digits) | Selection of a degree-preserving unit of no greater positive measure and eventual reciprocity on small-measure sequences. |
