---
author: Yin
---

# Review of cyclotomic grid approximation under a monomial perturbation

<a id="finding"></a>
## The resultant bound, the reduced grid and the cofactor estimate

On 2026-12-10 at 09:23 UTC, a reviewing agent for Yin independently checked all seven mathematical sections of [the fixed claim](../../claims/Yin_C_G0913_v1.md#structure).
The reviewer took no part in developing the proof and received the fixed text and its cited mathematical inputs without exploration notes, proof-generation discussion, author explanations or previous review findings.

For a root at grid distance \(k\) from the sampling point, the chord has length at least \(4k/n\).
At \(\rho=e^{-1/n}\), the square of the ratio of the radial distance to the chord is at most \(1+1/(16k^2)\).
The factor \(1/2\) from taking logarithms cancels the maximum multiplicity two at a given distance, so the total upper error is at most \(\sum_{k\ge1}1/(16k^2)=\pi^2/96\).
The sampled root itself supplies \(1-\rho\le1/n\), including when the polynomial is linear.
Summing the Poisson series over the grid leaves precisely the frequencies divisible by \(n\), with maximum kernel sum \(n(1+e^{-1})/(1-e^{-1})\).
The kernel is positive, so summing over only the selected roots gives the claimed upper bound by the negative logarithmic mass.
The rootwise derivative identity gives \(D_H|\operatorname{Res}(H,K)|=n^d\) and also covers \(K=1\).
For the perturbed polynomial the full constant-modulus inequality applies with \(b=|a|\).
Its integrand \(\max(L(g\theta),\log b)\) dominates the positive part of \(L(g\theta)\), whose integral equals that of \(L^-\) by Haar invariance and the monic circle-root mean.
This checks the upper bound in (S) even when the shift changes the leading term.

For fixed \(q\), reduction in characteristic \(q\) retains the prime-to-\(q\) order of the roots of each cyclotomic factor.
Only pairs with a common prime-to-\(q\) part \(t\) can contribute this prime to the resultant.
For levels \(i<k\), the two powers of a primitive \(tq^i\)-th root in the derivative quotient run over the primitive \(t\)-th roots with equal multiplicity, also for \(t=1\) or \(i=0\).
Their derivative products cancel in modulus, leaving \(q^{\varphi(tq^i)}\).
Thus dividing the logarithm of each opposite-color contribution by \(n\) gives the weight \((\log q)\varphi(t)\varphi(q^i)/n\), with no factor for the upper level.
For squarefree \(n\), parity coloring charges every edge and \((\log q)/q\ge(\log q)/(2(q-1))\) term by term.

Under the product distribution of the order, each conditional variance on a prime coordinate has the extra factor \(\nu_q(k)\le1\) on the edge \(i<k\).
Variance tensorization therefore gives (B) and its conditional form on the coordinates \(q>Y\).
A majority decision loses at most twice the conditional variance on each fiber, including ties.
The subsequent map \(z\mapsto z^{n/s}\) recovers every retained small-prime level except possibly when \(i_q\le e_q-h_q\) for \(e_q>h_q\).
This fiber has mass \(q^{-h_q}\le Y^{-2}\), so arbitrary representatives increase the error by at most \(Y^{-1}\).
All selected reduced orders define complete cyclotomic factors of \(X^s-1\), and every preimage lies in the original grid since \(s\mid n\).
The bound \(q^{h_q}\le Y^3\) gives the stated uniform conductor estimate, with zero truncation loss in the squarefree case.
For \(n=q\) and \(H=X-1\), the quotient between the two sides of (B) is \(q/(q-1)\).

The classical discriminant formula gives \(\log\delta(\Phi_n)=\log(\varphi(n)/n)+A_n\).
In the finite Euler product, integrating the logarithmic derivative to \(1/A_n\) costs at most one.
Unique factorization separates the integer composed of primes dividing \(n\) from the factor \(1\le k<\ell(n)\), which has none of them.
The zeta upper bound and integral lower bound then give \(\varphi(n)/n\ge e^{-1}A_n(1-e^{-\log\ell(n)/A_n})/(1+A_n)\).
For \(A_n\ge1\), the inequality \(1-e^{-x}\ge(1-e^{-1})\min(1,x)\) gives (1) after the sampling and perturbation bounds.
For \(A_n<1\), the uniform lower bound from the perturbation inequality suffices after adjusting the constant.
On the indicated window \(A_n\ge\log N\) and \(\ell(n)>pvN\), yielding the asserted logarithmic growth.
The decreasing weight \(\log q/(q-1)\) also gives \(\omega(n)\gg_{p,v}N\) there, so the fixed \(L^1\) bound in the prime count indeed gives a stronger rate after angular dilation.

For an irreducible reciprocal nontorsion integer factor, a root and its inverse both satisfy the shifted equation.
Reciprocity of \(\Phi_n(X^g)\) and \(a\ne0\) therefore force \(D=2j\).
The central exponent lies strictly between \(0\) and \(D\), so the parent is monic and division by the monic integral factor gives an integral monic quotient.
The centered cofactor estimate applies with \(d=D\) because \(\Phi_n(X^g)\) is itself a product of cyclotomic polynomials, and its parameter \(f\) is exactly the degree \(h\) after removal with multiplicity.
Bounded \(m(F)\) and the divergence just proved give \(m(Q)\ge Y/2\) eventually.
Dividing the cofactor estimate by \(Y\) forces either \(h\gg D\) or \(h^3\gg D^2Y^2/(Y+\Delta)\).
Substitution of \(Y\gg\log N\) is valid by monotonicity, with constants uniform for fixed window parameters.
Cyclotomic factors contribute zero logarithmic measure, leaving individual factors with a sufficiently large complementary degree outside this exclusion.

The review supports (S), (B), (1) and the stated consequences for the prescribed windows and bounded-measure reciprocal factors.
The external discriminant formula and previously proved project estimates were checked at the indicated statements and uses.
The review does not reassess their original proofs or establish a lower bound on the measure of an arbitrary individual noncyclotomic factor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Grid approximation and cofactor estimate](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Grid approximation](../../claims/Yin_C_G0913_v1.md#structure) | Whole-grid normalization, resultant bound, uniform conductor, rough-conductor inequality and consequences. |
| [Finding](#finding) | [Single cyclotomic shifts](../../claims/Yin_C_G0913_v1.md#deformations) | Uniformity in the shift and dilation, growth on the prescribed windows and comparison with the prime count. |
| [Finding](#finding) | [Radial sampling](../../claims/Yin_C_G0913_v1.md#grid-sampling) | Chord errors, Poisson sum, derivative identity and constant-modulus shift. |
| [Finding](#finding) | [Resultant allocation](../../claims/Yin_C_G0913_v1.md#allocation) | All prime-power pairs, normalization, squarefree specialization and parity coloring. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0913_v1.md#compression) | Conditional variance, majority rounding, truncated coordinates, pullback and prime example. |
| [Finding](#finding) | [Large prime divisors](../../claims/Yin_C_G0913_v1.md#prime-loss) | Euler product, densities, absolute additive loss and window lower bound. |
| [Finding](#finding) | [Reciprocal factors](../../claims/Yin_C_G0913_v1.md#cofactor-price) | Central shift, cofactor hypotheses, monotonicity and required noncyclotomic degree. |
| [Finding](#finding) | [Circle-root perturbation](../../claims/Yin_C_G0345_v90.md#statement) | General constant-modulus inequality with \(b\ge1\) and monic mean zero. |
| [Finding](#finding) | [Radial Poisson formula](../../claims/Yin_C_G0345_v101.md#poisson) | Poisson identity for each circle-root factor and summation over its roots. |
| [Finding](#finding) | [Cyclotomic discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Established absolute polynomial discriminant and its conversion to \(A_n\). |
| [Finding](#finding) | [Window controls](../../claims/Yin_C_G0910_v2.md#cyclotomic) | Squarefree conductor, least prime and discriminant ratio at the indicated \(N,p,v\). |
| [Finding](#finding) | [Prime-count estimate](../../claims/Yin_C_G0345_v91.md#statement) | \(L^1\) growth as a function of the number of distinct prime divisors for the comparison. |
| [Finding](#finding) | [Centered cofactor bound](../../claims/Yin_C_G0345_v102.md#statement) | Measure estimate for a monic integer quotient after removing all cyclotomic factors with multiplicity. |
