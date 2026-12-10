---
author: Yin
---

# Review of the moving doubling term for opposite signs of a Salem unit

<a id="finding"></a>
## Opposite limits for the term at \(k=d-3\)

At 2026-12-10T08:37 UTC, a reviewer for Yin independently examined the entire [fixed argument](../../claims/Yin_C_G0905_v3.md#sign-data) and its direct inputs.
The reviewer had no role in developing the argument and consulted the fixed proof and its mathematical dependencies without exploration notes, proof-development discussion, author explanations or previous findings on this claim.

The [Salem family](../../claims/Yin_C_G0905_v2.md#family) has a unique exterior root and its reciprocal as the unique interior root for every \(n=60h+8\), including \(h=0\).
Negating the whole list preserves irreducibility, reciprocity and logarithmic measure because the degree is even.
The unique exterior root changes sign, so the lists are distinct.
If two conjugates had equal positive powers, an automorphism of the splitting field taking the first to the exterior root would take the second to a distinct root of the same modulus.
This proves degree preservation for every power.
Negation commutes with reflection and odd powers, which gives all of the stated distance and moment identities, including the unaltered odd resultants and the factor \((-1)^k\) for the doubling product.
The power orders themselves agree for the two generators, so the [bounded power indices](../../claims/Yin_C_G0909_v2.md#primitive-salem) apply to both.

For positive sign, the [doubling identity](../../claims/Yin_C_G0905_v2.md#signed-resultant) gives the absolute norm \(2^d(n-7)^2\).
For negative sign, multiplication in \(\mathbb Z[X]\) gives \(g^2 f(-X^2)-f^2g(-X^2)=-2\Phi_{12}\Phi_{30}\).
The denominator \(-(\alpha^2+1)f(\alpha)^2\) in \(P_n(-\alpha^2)\) cancels the minus sign.
I checked the three cyclotomic norm evaluations at orders \(4,12,30\) by taking the resultants with \(P_8\), obtaining \(9,9,1\).
At every such root of unity \(z\), the equalities \(z^{60}=1\) and \(z\ne1\) give \(P_n(z)=P_8(z)\).
The norm of \(f(\alpha)\) has absolute value one by the same positive-sign input.
Both signed products are positive because the nonreal factors pair with their conjugates and each real squared argument lies in a region of positivity of the corresponding polynomial.
Thus the normalization by \(d\) leaves a logarithmic difference \(2\log(n-7)/d\to0\).

For the [phase grid](../../claims/Yin_C_G0905_v2.md#phase-grid), \((n+1)t_\ell=2\pi\ell+\psi(t_\ell)+t_\ell\).
The periodic term is bounded, so evaluating the smooth function \(z^{-j}H(z)^j\) on the grid changes its regular-grid sum by \(O_j(1)\).
The same error covers the regular-grid quadrature, the deleted root \(1\), the two reflected real roots and the replacement of \(n+1\) by \(d\).
This establishes the claimed moment limit for each fixed \(j\).
In the circle annulus, the two interior poles give only negative powers, leaving the pole at \(\theta\) to supply the coefficients of the three required positive powers.
Expanding \(f(\theta+y)H(\theta+y)=g(\theta+y)\) successively through the \(y^2\) term gives the coefficients \(A,B,C\), with \(C=(40\theta^2-14\theta+4)/529\).
Extracting orders \(1,2,3\) from the corresponding exterior principal parts and reducing modulo \(X^3-X-1\) gives the numerators \(9+3\theta-2\theta^2\), \(465+132\theta-433\theta^2\) and \(22525+17981\theta-27704\theta^2\) over \(23,23^2,23^3\), respectively.
The enclosure \(1.32<\theta<1.33\) certifies signs \(+,-,-\).
The doubling product therefore reverses sign at the odd frequency \(n-1\), and the tripling product has the same negative limit after division by \(d^2\) on each list.

In the [finite-band weight](../../claims/Yin_C_G0909_v1.md#finite-band), the substitution \(t=r^d\) gives exponents \(-3/d\) and \(2+3/d\) after the differential is included.
For \(d\ge10\), differentiating in \(k/d\) costs at most \(2t^{-1/2}|\log t|\), which is integrable at zero.
At \(k/d=1\) the integrand is the derivative of \(t/(1+t^2)\), giving \(d w_{k,2d}=1/2+O(d^{-1})\).
I find the respective limits \(c_1c_2/2=-0.04667217937\ldots\) and \(-c_1c_2/2\) with the stated \(d^{-1}\) normalization of the mixed term.
All four sections hold with the cited inputs at their stated interfaces.
The conclusion concerns one frequency along a family with limiting logarithmic measure \(\log\theta>0\).
The sign of the complete sum and the behavior on a sequence whose measures tend to zero remain open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Opposite limits](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Opposite limits](#finding) | [Two signs of the Salem unit](../../claims/Yin_C_G0905_v3.md#sign-data) | The family, distinct conjugate sets, degrees, order indices, distances and parity identities. |
| [Opposite limits](#finding) | [Doubling resultants](../../claims/Yin_C_G0905_v3.md#two-resultants) | Exact signed norms for every \(h\ge0\) and their normalized limits. |
| [Opposite limits](#finding) | [Reflected moments](../../claims/Yin_C_G0905_v3.md#moving-mode) | Sampling error, Laurent coefficients and the limiting doubling and tripling products. |
| [Opposite limits](#finding) | [Weighted term](../../claims/Yin_C_G0905_v3.md#weighted-term) | The finite-band weight, both signed limits at \(k=d-3\) and the scope of the resulting example. |
