---
author: Yin
---

# Independent review of the first dyadic discrepancy order

At 2026-12-11T03:50 UTC a reviewer for Yin checked the four sections of the fixed G0147 v118 candidate and the stated dependency interfaces.
The reviewer did not participate in developing this proof and received the fixed submission and scope without proof-generation discussion, author explanations or earlier findings about it.

<a id="finding"></a>
## The extremal order, bounded-window examples and conditional coefficient obstruction

The half-degree bound, sharp leading constant, exact shifted order, first-trace equivalence and implication for the unrestricted gap are supported on their stated domains.

Since \(F_1(0)=F_2(0)=1\), formal division by \(F_1\) and taking the logarithm preserve the leading nonzero coefficient and its index in \(F_2-F_1\).
The measures \(\mu\) and \(2\mu\) force a nonzero difference.
Inversion of the roots preserves both full lists, and the even degree and unit product give symmetric coefficient arrays, even when a full power has repeated roots.
The first discrepancy is consequently at or before \(h=d/2\).
For the exterior shifts \(h\pm2\) both odd, the product \(P(w)P(-w)\) at \(w^2=z\) has initial coefficient \(-9\) at \(h-2\); the initial coefficient of \(P(z)\) there is \(-3\).
Thus the order \(h-2\) and coefficient \(-6\) are exact.

Translation gives reduction to \(z^{2h}\) modulo three and constant \(-6\), verifying Eisenstein for both families.
The positive solution has \(\cosh(ha)=1+3\cosh(ja)\).
The derivative \(j\tanh(ja)-h\coth(ha/2)\) is strictly negative for \(a>0\) since \(j<h\).
Equality in the two modulus estimates requires simultaneously \(h\arg z,2j\arg z\in2\pi\mathbb Z\); coprimality forces a single positive maximizing conjugate.
Galois transitivity therefore excludes any collision after any positive power.

At \(a=3/h\), \(\cosh 3>4\) gives the asserted upper house bound for large \(h\), and reciprocity supplies the matching radial bound at every root.
At each fixed nonzero Fourier frequency, the normalized angular moment differs by \(o(1)\) from the vanishing normalized power trace, with negative frequencies obtained by conjugation.
The limiting Haar share of \(\cos(j\theta)\ge1/2\) is \(1/3\), so at least one quarter of the \(2h\) roots eventually satisfy the test.
Taking real parts of the reciprocal equation gives \(|a_z|\ge\operatorname{arcosh}(5/2)/h\) there.
Using \(\mu=\frac12\sum |a_z|\) gives exactly the claimed positive lower endpoint.
The upper endpoint and the centered norms follow from coefficient lengths \(10,100\), the nonnegative mean log modulus of a constant-one polynomial, and the \(L^1\) power contraction.
These are bounds on the actual uncorrected row and on each fixed powered output.

When \(3\nmid mp\), powers of three return to one modulo \(2mp\) infinitely often.
For \(j=1\), the trace at \(h-1\) is \(3(h-1)\), and all positive earlier traces vanish.
Since \(p\ge2\), only \(2mpn\) reaches this index at \(n=(h-1)/(2mp)\), including when \(p=2\) makes two intermediate indices coincide.
This verifies the sign and the factor \(-6mp\), as well as the original-row coefficient \(-6\) at \((h-1)/2\).
The bounded positive interval for \(mp\mu\) allows dependence on the prescribed fixed \(m,p\).

The weighted first-coefficient estimate uses total polynomial measure \(3\mu\) and two weights of magnitude one.
Negation preserves all power degrees and sends \(T_1\) to \(-T_1\) while fixing \(T_2\).
The maximizing sign therefore detects \(|T_1|+|T_2|\) at index one whenever either is nonzero.
In the converse direction, bounding \(T_2\) uses the true minimum of the square and the separate doubled measure interval, so the equivalence is correctly quantified over every compact positive interval.
For arbitrary first indices the failure of the unrestricted gap supplies all-power degree-preserving reciprocal units of arbitrarily small positive measure by the cited descent.
The first dyadic \(n\) raising that measure to at least \(u\) gives a minimum of measure in \([u,2u)\), with \(n\to\infty\).
The coefficient congruence at \(p=2\) has modulus \(2^{v_2(n)+1}=2n\) and applies also to the constant-one orientation by reversal.
At least one coefficient differs because the powered measures differ, so the first such coefficient has magnitude at least \(2n\).
This proves the implication from a bound covering *all* first indices on a single dyadic window.
The growing order on the explicit families is unconditional; their coefficient \(-6\) does not provide conditional coefficient divergence by itself.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First index](../../claims/Yin_C_G0147_v118.md#order) | Symmetric difference, formal log coefficient, upper bound and exact \(h-2\) example. |
| [Finding](#finding) | [Positive window](../../claims/Yin_C_G0147_v118.md#window) | Eisenstein, unique maximal conjugate, all-power degrees, angular equidistribution, explicit measure and norm bounds. |
| [Finding](#finding) | [Two powers](../../claims/Yin_C_G0147_v118.md#second) | Progression, initial zero interval, surviving trace, coefficient and fixed-parameter scope. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0147_v118.md#coefficient) | Weighted estimate, signed first traces, each direction of the compact-window equivalence and the all-indices dyadic implication. |
| [Finding](#finding) | [Dyadic row](../../claims/Yin_C_G0147_v95.md#conditioned) | Uncorrected reciprocal-unit row and its centered circle norm in the all-power setting. |
| [Finding](#finding) | [Earlier full-degree family](../../claims/Yin_C_G0917_v8.md#example) | The \(j=1\) input and its all-power mechanism; the progression in the new shifted estimate is checked separately. |
| [Finding](#finding) | [Power averaging](../../claims/Yin_C_G0147_v87.md#row) | The factor \(k\) in the centered \(L^1\) estimate for the signed row. |
| [Finding](#finding) | [Weighted coefficient](../../claims/Yin_C_G0147_v95.md#weighted) | First Taylor coefficient bound with measures counted once and weights \(1,-1\). |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Reciprocal all-power reduction below the nonreciprocal floor, preservation after powering and modulus \(2n\). |
