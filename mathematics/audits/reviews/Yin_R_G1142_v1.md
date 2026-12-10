---
author: Yin
---

# Review of angular displacement on divisible powers of a reciprocal unit

<a id="finding"></a>
## Displacement, periodic comparison and exceptional roots and exponents

On 2026-12-10 at 10:08 UTC a reviewing agent for Yin independently examined the four mathematical sections of [the fixed claim](../../claims/Yin_C_G0916_v1.md#displacement).
The reviewer took no part in developing the argument and received the fixed claim and its direct references without exploration notes, proof-generation discussions, author explanations or prior review conclusions.

For each nonzero root \(z=e^t\omega\), expanding the squared distance yields the stated identity.
Away from the finitely many projected angles, taking the logarithm of the distance ratio gives \(t/2\) plus a nonnegative term.
The sum of the \(t/2\) terms vanishes because \(P\) is monic with \(|P(0)|=1\).
The radial correction is therefore nonnegative almost everywhere and its integral is \(m(P)\) by Jensen's formula applied to \(P\) and \(P^\circ\).
Adding this correction inside a positive part costs at most its integral, even when a multiplier has boundary zeros.

For a root at angle \(y\), the boundary logarithm has coefficient \(-e^{-2\pi iny}/(2|n|)\) at nonzero frequency \(n\) and has zero constant coefficient.
Both signs of the frequency contribute to Parseval's identity, giving the factor \(1/2\) in (2) for any two finite multisets, including empty lists and repeated entries.
Each removed root can increase the upper bound for the positive integral by at most \(\kappa\).
The retained sum has positive integral at most half its \(L^2\) norm.
For a sorted list of \(s\) angles, the Bernoulli polynomial formula for the energy depends on \((x_j-x_i)^2-(x_j-x_i)\) for \(i<j\), including when \(x_i=x_j\).
Completing the square around \(j/s\) leaves the variance over the common shift and the regular-grid energy \(\pi^2/6\), also for \(s=1\).
Consequently \(\|g_U\|_2^2=\pi^2(V+1/12)\).
The power-orbit lower bound for \(A(P_a)\) now gives (1) by taking the positive part before squaring.
The root-mean-square displacement in units of \(1/s\) is \(\sqrt V\), so \(q=o(J)\) preserves linear growth for fixed \(p\) and bounded \(m_a\).

A monic integral divisor \(H\) of the complete grids has integer power sums by Newton's identities, and \(B/H\) is a permissible cyclotomic multiplier with all remaining multiplicities.
After projecting the input, the logarithm of the product with this multiplier equals the full grid logarithm plus the difference of retained root logarithms and one signed logarithm for each deletion.
Each sign has positive integral \(\kappa\).
The complete grid logarithms have mean zero, and a single grid has positive integral \(\kappa\) by invariance under powering.
For grid lengths \(L_i,L_j\), the coincident positive frequencies are the multiples of their least common multiple.
Their cosine inner products give \(\pi^2\gcd(L_i,L_j)^2/(12L_iL_j)\), including equal lengths.
Taking half the resulting \(L^2\) norm gives the second candidate for \(G\), and the retained difference costs at most \(E(U,W)/(2\sqrt2)\).
The stated multiplier form of the power-orbit inequality therefore gives (3) simultaneously for every model, including choices depending on the exponent.
For distinct prime periods the off-diagonal sum is at most \((\sum_i1/L_i)^2=O(r)\), since \(L_i\ge i+1\) in increasing order.
Thus \(G=O(\sqrt r)\), and the hypotheses on \(r,q,m_a\) and \(\deg C/d\) give the asserted lower bound on \(E(U,W)\).

For equal list lengths the difference of the point measures is, up to a global sign, the derivative of the sum of oriented arc indicators.
Dividing its nonzero Fourier coefficients by \(2\pi i n\) yields variance \(E^2/(2\pi^2)\) for that sum.
If \(T\) is the unsigned coverage count, the square of the signed sum is at most \(T^2\le RT\) almost everywhere and \(\int T=\ell\).
This proves \(E/(2\sqrt2)\le(\pi/2)\sqrt{R\ell}\) with normalized length in turns.
For the grid divisor in the example, use shortest arcs for the retained pairs.
Any point covered by one of these arcs is within distance \(D/d\) of its starting grid point.
Spacing \(1/L\) then bounds the number of such starts by \(2LD/d+2\le 2KD+2\), and their total arc length is at most \(D\).
There are exactly \(2b\) deleted entries and \(\deg C=L-d\), so every term in the bound except \(2b\kappa\) stays bounded with the prescribed parameters.
As \(\kappa>0\), linear growth of \(\lambda_a\) forces the stated linear lower bound on \(b\), for every bijection.

Finally \(p^J\le N/(e+1)\) ensures at least \(\lfloor N/p^J\rfloor\ge e+1\) multiples in any interval of \(N\) consecutive positive integers.
At least one survives all \(e\) exclusions, and at that exponent \((v_p(a)+1)\log p\ge(J+1)\log p>\log(N/(e+1))\).
The choice precedes any root deletion or model choice.
Under failure of a positive gap the cited power-degree reduction supplies reciprocal units of arbitrarily small positive total measure with every power preserving degree.
Bounded-degree finiteness allows degrees at least four, and counting \(a\) in \((u/m_1,v/m_1)\) gives arbitrarily long windows in the fixed positive interval.
With \(e=o(N)\) their surviving lower bounds diverge, proving the conditional gap implication.

This review supports (1)–(3) and the stated consequences at the displayed uniformities.
The power-orbit estimates and the interval reduction were checked at their cited statements and applications.
Construction of a uniformly bounded model remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Angular displacement and periodic models](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G0916_v1.md#displacement) | All lists remaining after fewer than \(d\) deletions, normalized displacement and high-valuation lower bound. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative radial correction, exact integral, Fourier normalization, deletion cost and polygon identity. |
| [Finding](#finding) | [Periodic models](../../claims/Yin_C_G0916_v1.md#integer-models) | Integer divisors, signed deletions, grid covariance, distinct prime periods, oriented arcs and the bounded-spacing matching example. |
| [Finding](#finding) | [Exceptional exponents](../../claims/Yin_C_G0916_v1.md#exceptional-exponents) | Surviving exponents after arbitrary exclusions, uniformity over models and conditional gap implication. |
| [Finding](#finding) | [Polygon energy](../../claims/Yin_C_G0904_v240.md#polygon) | Sorted-angle energy at all cardinalities and with repetitions, regular-grid constant and earlier excess for shrinking measure. |
| [Finding](#finding) | [Powered boundary estimates](../../claims/Yin_C_G0911_v6.md#powers) | Equations (4) and (5), with the prime, degree, additive constants and multiplier dependence as used. |
| [Finding](#finding) | [Prescribed interval](../../claims/Yin_C_G0911_v1.md#window) | Power-degree reduction yielding long windows of reciprocal units under failure of a uniform positive Mahler gap. |
