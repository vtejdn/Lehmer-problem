---
author: Yin
---

# Local valuations and the Mahler measures of Frobenius eliminants on a Salem progression

On 2026-12-10T09:25 UTC, a reviewer for Yin independently examined the complete fixed arguments in the two claims identified below.
The reviewer had no role in developing either proof and received the fixed texts and the scope of the assignment without development discussion, exploration notes, author explanations or prior findings on either result.
The supporting claims supplied the indicated family, norm and window statements at their stated scope.

<a id="local-finding"></a>
## Local slopes and the contribution of each new root

The local growth and finite valuation formulas hold with the stated first dyadic exception and with the full multiplicities of the reference polynomial.
At a prime of good reduction, Frobenius permutes the full residue list, so the two powered lists have the same multiplicities \(m_c\) and supply exactly \(\sum_c m_c^2\) ordered matches.
For a matching unit \(w\) in the unramified field, \(v_p(w-1)\ge1\).
For odd \(p\) this is strictly above the binomial threshold \(1/(p-1)\).
At \(p=2\), the increment at the first square is \(v_2(w+1)\), and \(w^2\equiv1\bmod4\) puts all later increments above the threshold.
The absolute heights exclude roots of unity among the mixed ratios, so cyclotomic factorization and divisor inversion apply to the integer products with these multiplicities.
With the stated ceiling for \(j\), each multiple of \(bp^j\) reaches the cap \(N\), and \(bp^j\le bpN^{1/\kappa_b}\) gives precisely the constant in the interval estimate.

For the Salem family a collision of powers of two distinct conjugates could be carried by a Galois automorphism to a collision involving the unique largest modulus, which is impossible.
For \(\ell\ne p\) the map \(x\mapsto\zeta x^p\) has \(p\) distinct preimages of each pole of \(g/f\), all in the punctured affine line.
For \(\ell=p\), invariance of the pole divisor under multiplication by \(\zeta\) forces \(f(\zeta X)=\zeta^3 f(X)\), including when a pole is repeated.
The constant and linear terms force \(\zeta=1\).
These checks isolate every exceptional matching pair, including its target, in a finite set that can be held at its reference value by congruences.
The two leading coefficients of \(W_8\) are \(-8,-9\), so the multiple-root test works in every characteristic.

At a reference residue, its order divides \(n-8\), and the \(\ell\)-power divisor \(\ell^s>11\) forces the order of vanishing of \(X^{n-8}-1\) there to exceed the full degree of \(T_8\).
Thus each residue multiplicity is preserved, including the simple removed root \(1\), where \(P_n(1)\equiv-1\bmod\ell\).
In a splitting field of \(P_8\), take \(k\) large enough that \(k>2v_\ell(T'_8(\xi_i))\) and \(k-v_\ell(T'_8(\xi_i))\) exceeds every required separation and mixed valuation.
The order congruences hold simultaneously for every \(\xi_i\) modulo \(\ell^k\), keeping the derivatives congruent and giving distinct Hensel lifts this close to their respective roots.
Integral powers preserve this precision, hence the mixed valuations of the entire reference sublist agree term by term.
Counting the lifted roots above each residue with its multiplicity exhausts every reference residue class.

Each remaining simple root lifts in an unramified extension and has just one ordinary Frobenius partner.
The coefficient of \(X\) in \(U_p\) is \((-1)^{p-1}\), and the signed dyadic numerator divided by two has coefficient \(-1\) there.
The denominators at either signed evaluation are units because the nonreference residue and its Frobenius image differ from \(1\) and \(f\) is nonzero there.
Factoring \(P_n\) at the positive evaluation and also at the negative evaluation over the dyadic field isolates that same partner.
It gives \(v_p(w-1)=1\) and, at two, \(v_2(w+1)=1\), so all prime-to-\(p\) cofactors and all subsequent powers give \(1+v_p(a)\) exactly.
The error after division by \(d\) is a fixed reference correction divided by \(d\) on each finite list.
Choosing the degrees after the lists gives the diagonal limit, and a fixed base \(p\) converts a uniform additive error to a uniform relative error that survives truncation.
The argument covers prescribed exponent intervals, while the measure of these starting units tends to \(\log\theta>0\).

<a id="global-finding"></a>
## The full norm and its part above the cutoff

The simultaneous progression limit, the limit \(m(E_k)/k\to\log\theta\), and both conclusions for the contribution above a growing prime cutoff follow under the stated quantifiers.
Eliminating \(z^n\) leaves the denominator \((z^p-1)f(z)^p\) at each root.
Interchange of monic resultants and the unit norm of \(f(z)\) leave exactly the factors \(|P_n(\omega)|\) at the \(p\)-th roots of unity.
The factor at one is \(n-7\), and all other factors are fixed and nonzero on the refined progression.
In the numerator the leading coefficient of \(E_p\) contributes \(d\log|c_p|\).
At an exterior root of \(E_p\), vanishing of \(f\) would put its \(p\)-th power among conjugates of the same positive height, and the reciprocal argument excludes vanishing of \(g\) at an interior root.
For a circle root other than one, \(P_8(\rho)=0\) would make \(\rho^p\) either \(1\) or a conjugate of \(\rho\), both impossible.
Unbounded gaps of a convergent subsequence of simultaneous circle powers give a return to the identity inside every prescribed progression.
Thus every such root contributes \(o(d)\), and the root at one, with any fixed multiplicity, does as well.

For large \(k\) the circle triangle inequality gives the upper bound \((k+1)m(f)+\log2\).
On each closed interior annulus the coefficients multiplying the two \(k\)-th powers converge uniformly to \(-1\) and \(1\) before subtraction.
The larger modulus therefore gives the pointwise logarithmic limit outside the zero set of the nonzero real polynomial \(|f|^2-|g|^2\).
For a set of area \(s\le\pi\), the integral of one negative logarithmic factor is bounded by \(\int_0^\infty\min(s,\pi e^{-2t})\,dt=s(1+\log(\pi/s))/2\).
At most \(6k\) factors and an integral leading coefficient of modulus at least one give the stated constant \(3\) after division by \(k\).
This proves uniform integrability even when zeros move into the annulus.
Monotonicity of the circular logarithmic means bounds the normalized annular integral by \(m(E_k)/k\).
Taking the annular limit after the lower limit in \(k\) yields \(m(f)\), since the maximum of the two logarithms is continuous near the circle and they agree on it.

At each cutoff the same progression controls all primes in the two finite lists, and the archimedean subsequence within it permits an arbitrarily large degree after both lists are fixed.
The total finite reference correction is therefore \(o(1)\) after division by \(d_i\), uniformly at that stage.
Subtracting the finite part gives \(m(E_p)-\log p\) for every fixed prime.
For the moving prime, the full logarithm divided by \(p_i d_i\) tends to \(\log\theta>0\), whereas the part below or at the cutoff, with that normalization, tends to zero.
This proves the ratio limit and leaves the uniform fixed-prime measure-window question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Local finding](#local-finding) | independently reviewed |
| [Global finding](#global-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Local finding](#local-finding) | [Ordered local slopes](../../claims/Yin_C_G0906_v2.md#local-slope) | Good reduction, dyadic first increment and primitive factors. |
| [Local finding](#local-finding) | [Collision moment](../../claims/Yin_C_G0906_v2.md#collision-moment) | Cap, ceiling and interval count. |
| [Local finding](#local-finding) | [Salem progression](../../claims/Yin_C_G0906_v2.md#salem-template) | Exact finite valuation statement with all tests fixed in advance. |
| [Local finding](#local-finding) | [Exceptional residues](../../claims/Yin_C_G0906_v2.md#residue-tests) | All residue characteristics and the signed tests. |
| [Local finding](#local-finding) | [Reference lifts](../../claims/Yin_C_G0906_v2.md#lifting-template) | Repeated reductions, Hensel precision and every remaining pair. |
| [Local finding](#local-finding) | [Normalized limit](../../claims/Yin_C_G0906_v2.md#finite-place-limit) | Uniformity, fixed-base exponentiation, truncation and scope. |
| [Local finding](#local-finding) | [Mixed resultants](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Noncollision and full-list divisibility. |
| [Local finding](#local-finding) | [Primitive factors](../../claims/Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Divisor inversion with residue-order multiplicities. |
| [Local finding](#local-finding) | [Irreducible family](../../claims/Yin_C_G0905_v2.md#family) | Degree, exterior conjugate, separability and limiting measure. |
| [Local finding](#local-finding) | [Signed doubling](../../claims/Yin_C_G0905_v3.md#two-resultants) | Negative dyadic numerator. |
| [Local finding](#local-finding) | [Unconditional moment](../../claims/Yin_C_G0911_v3.md#critical-window) | Single-prime logarithmic comparison. |
| [Local finding](#local-finding) | [Gap equivalence](../../claims/Yin_C_G0911_v3.md#critical-gap) | Scope of actual power-orbit measure windows. |
| [Global finding](#global-finding) | [Eliminant limits](../../claims/Yin_C_G0905_v4.md#eliminant-limit) | The finite list of primes, progression and unrestricted integer-power limit. |
| [Global finding](#global-finding) | [Resultant evaluation](../../claims/Yin_C_G0905_v4.md#resultant-evaluation) | Denominator, off-circle roots and simultaneous circle recurrence. |
| [Global finding](#global-finding) | [Large powers](../../claims/Yin_C_G0905_v4.md#large-power-cost) | Planar uniform integrability, constants and the boundary limit. |
| [Global finding](#global-finding) | [Prime tails](../../claims/Yin_C_G0905_v4.md#escaping-finite-primes) | Diagonal sequence, fixed-prime tails and moving-prime ratio. |
| [Global finding](#global-finding) | [Irreducible family](../../claims/Yin_C_G0905_v2.md#family) | Root locations and convergence of the logarithmic Mahler measure to \(\log\theta>0\). |
| [Global finding](#global-finding) | [Unit norm](../../claims/Yin_C_G0905_v2.md#signed-resultant) | Unit norm of \(f(z)\) in the denominator. |
| [Global finding](#global-finding) | [Finite valuation formula](../../claims/Yin_C_G0906_v2.md#salem-template) | Formula at \(a=1\) on every required finite list and availability of larger finite exponent lists. |
| [Global finding](#global-finding) | [Fixed-prime window](../../claims/Yin_C_G0911_v1.md#window) | Fixed prime set and a uniform upper bound over inputs in a measure interval. |
