---
author: Yin
---

# Review of prescribed trace prefixes at every power in a moving window

At 2026-12-10T17:50 UTC the reviewer completed an independent examination of the two sections of G0910 physical version 10, checked their uses of the fixed one-prime perturbation and finite-list amplification, and confirmed that the registered text matched the reviewed candidate.
The reviewer previously examined version 5 and developed the late-block and quartic results cited for comparison from versions 8 and 9.
The reviewer did not develop the interpolation or moving-window argument of version 10 and first received its complete text for this review.

<a id="finding"></a>
## Exact interpolation and the window at the final measure

The two assertions hold with the prescribed denominator prime, arbitrary finite prefix and arbitrarily large degrees.
For a monic reciprocal block of degree \(2r\), let \(b_0=1\) and let \(b_i\) denote its \(i\)-th descending coefficient.
Newton's recursion \(b_i=-i^{-1}\sum_{j=1}^i b_{i-j}v_j\) gives exactly the specified first \(h\) power sums and makes every \(b_i\), \(1\le i\le h\), tend to zero when the fixed total trace deficit is divided by \(M\to\infty\).
Here the deficit subtracts both \(\rho^k\) and \(\rho^{-k}\), with their multiplicities one.
With \(r=h+1\) the top \(h\) coefficients and their reciprocal copies leave just the coefficient at degree \(r\) free.
At zero coefficients the \(r\) folded roots are \(2\cos((2j-1)\pi/(2r))\), \(1\le j\le r\), all distinct and interior.
Opposite signs at the endpoints of \(r\) disjoint intervals about them persist in a real coefficient neighborhood and account for all \(r\) roots.
Choosing \(M\) distinct central coefficients in a sufficiently small interval makes the compact blocks pairwise disjoint because their differences are nonzero multiples of \(z^r\).
Folded roots are also disjoint across blocks, since a shared folded value determines the same reciprocal pair.
The added radial pair yields a single folded root \(\rho+\rho^{-1}>2\).
The power sums add under multiplication of the polynomials, and Newton inversion returns the prescribed descending coefficients on their product.

If the trace degree is \(g=Mr+1\), the contribution of its \(i\)-th descending coefficient to the \(i\)-th descending lift coefficient is one, and all preceding contributions are integral binomial multiples.
The first \(h\) folded coefficients consequently lie in \(\mathbb Z[1/q]\) and fixing them preserves the lifted prefix exactly.
The constant is free since \(g>h\).
After choosing the other free coefficients by real approximation in \(\mathbb Z[1/q]\), one can make the constant's valuation \(-J\), with \((J,g)=1\), while preserving the real neighborhood.
The numerators prime to \(q\) have bounded gaps, and \(J\) can exceed all thresholds that put the previously fixed coefficients strictly above the chord from \((0,-J)\) to \((g,0)\).
Each resulting folded root has valuation \(-J/g\), so the constant valuation of a monic factor of degree \(s\) would be \(-sJ/g\), excluding every proper factor over \(\mathbb Q_q\).
An interior real conjugate makes the inverse quadratic's discriminant negative under one embedding, so the lift has degree \(2g\).
Its coefficients cannot all be \(q\)-integral by the inverse triangular change, and the ring contains no other denominator primes.
There is precisely one exterior root, and each embedding fixing a positive power of it preserves its modulus and hence the root itself.
Small neighborhoods preserve the strict tolerance on \(\log\lambda\) even for \(\rho\) arbitrarily close to one.

For the special prefix, \(1-2z+z^2\) gives the generating function \(-z((1-z)^2)'/(1-z)^2=2z/(1-z)\).
This gives the integer two at every prescribed positive index, including those above two.
The interpolated seed has at least one strictly upper-semicircle root and meets the other hypotheses of the fixed amplification assertion.
Preserving \(hH\) sums then preserves each \(t_k(P_{[a]})=t_{ak}(P)\) in the sampled rectangle, also for the general prescribed prefix.
Taking the amplification threshold \(T=B\) gives the strict normalized mixed resultant bounds for all distinct ordered exponents \(a<b\) and discriminant bounds for all single exponents on the same final polynomial.
The seed tolerance \(\delta/2\) and the added error less than \(1/d<\delta/2\) give the claimed final measure tolerance.
The genuine denominator in the amplified polynomial follows from its new single-slope perturbation.

For stage \(j\), local boundedness and compactness give a finite supremum of \(F\) on the full closed interval \([\mu_{0,j}/2,3\mu_{0,j}/2]\), without any monotonicity or continuity of \(F\).
Its ceiling \(H\) is at least two and is selected before the seed and amplifier, with the stage parameters \(h_j,B_j\) fixed.
The positive final measure lies in the interval, so every integer exponent allowed by the actual final measure is covered, and \(\mu_j\to0\).
The arbitrary-degree conclusion allows \(d_j>j\) as well.
For \(a\mu_j<v\), \(7a<7v/\mu_j\le\mu_j^{-2}\) eventually, which includes both \(6a,7a\) and gives the stated traces throughout each fixed window.
The comparison with the quartic theorem requires its fixed degree, and the late-block criterion requires a degree-dependent sample.
The new examples have a single genuine denominator prime, whose removal from the monic rational polynomial by primitive denominator clearing multiplies its multiplicative Mahler measure by \(q^J\) for some \(J\ge1\).
This review checked the stated arithmetic and amplification interfaces and their application, without redoing the earlier probabilistic amplification proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prescribed coefficients at a chosen radius](../../claims/Yin_C_G0910_v10.md#interpolation) | Newton recursion, compact blocks, exact prefix preservation, one-prime approximation, irreducibility, radial tolerance and all-power degree. |
| [Finding](#finding) | [All powered traces and resultants on the final window](../../claims/Yin_C_G0910_v10.md#window) | General and integer prefixes, simultaneous pair and discriminant bounds on one input, arbitrary locally bounded range and fixed-window example. |
| [Finding](#finding) | [One-prime rational perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Approximation after fixing the prefix, valuation inequalities, denominator persistence and inverse quadratic. |
| [Finding](#finding) | [Finite-list amplification](../../claims/Yin_C_G0910_v6.md#amplification) | Hypotheses on the seed, exact inherited prefix, actual error in measure, joint resultant and discriminant outputs. |
| [Finding](#finding) | [Late-block cutoff](../../claims/Yin_C_G0910_v8.md#block) | Degree dependence in the comparison. |
| [Finding](#finding) | [Quartic moving window](../../claims/Yin_C_G0910_v9.md#powers) | Fixed-degree restriction in the comparison. |
