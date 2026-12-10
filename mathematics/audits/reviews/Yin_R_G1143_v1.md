---
author: Yin
---

# Review of angular counting entropy and circular transport

<a id="finding"></a>
## Endpoint bounds, total transport and the separation for a fixed multiplier

An independent agent reviewed the first version for Yin at 2026-12-10T10:10 UTC and checked the [complete second version](../../claims/Yin_C_G0917_v2.md#entropy) at 2026-12-10T10:12 UTC.
The reviewer was outside the development of the argument, received the first fixed text without development discussion or previous findings, and compared the two fixed versions to verify the endpoint correction and its consequences.
The second version proves (1)–(6) and the asymptotic separation for the specified multiplier.

**Entropy.**
The Poisson integral of a nonzero nonnegative function has positive real part throughout the disk, so the analytic logarithm of \(G/a\) has argument in \((-\pi/2,\pi/2)\).
Evaluating the mean of \(G\log(G/a)\) at the center shows that \(\int v\arg G=\int u\log(|G|/a)\) at every radius.
The upper bound \(|\arg G|\le\pi/2\) gives the lower bound in (1).
For the reverse bound the angular defect satisfies \(|v|(\pi/2-|\arg G|)\le u\), and \(u\log(|G|/u)\le |v|\).
Substitution gives \((\pi/2-1)\int|v|\le\int u\log(u/a)+a\).
The function \(x\log(x/a)\) extends continuously at zero and is bounded for \(0\le x\le\|U\|_\infty\).
Dominated convergence therefore passes its integral to the boundary, while the Poisson multipliers give \(L^2\), hence \(L^1\), convergence of \(v\) to \(\mathcal H U\).
The zero part of a signed function contributes zero, and centering by \(c\) has no effect on its transform.
For the displayed step function \(a=1/\log B\) and \(E(U)=\log(B\log B)/\log B\), as required.

**Projection and counting.**
The one-root identity gives \(|z-r\omega|\ge\sqrt r\,|z-\omega|\) on the circle.
The factors \(\sqrt r\) have product one, and Jensen's formula gives mean \(m(P)\) for the resulting nonnegative log difference.
At nonzero frequency \(k\), multiplication of \(2\pi i k\widehat F(k)\) by the logarithmic kernel coefficient \(-1/(2|k|)\) gives exactly \(-\pi i\operatorname{sgn}(k)\widehat F(k)\).
The zero coefficients agree, and the logarithmic singularities are square integrable.
Thus the reference-grid comparison costs \(\pi\|\mathcal HF\|_1/2\) in the upper bound for the positive part, proving (3).
An oscillation bound \(b\) permits a nonnegative shift bounded by \(b\), with entropy at most \(a\log(b/a)\le b/e\).
The lower bound for a nonnegative shift concerns the difference of the two logarithms.

**Transport.**
Shortest arcs in any matching give an integer crossing flow with the prescribed divergence, and flows with that divergence differ by a constant on the circle.
Integrating the absolute net flow costs at most the sum of arc lengths.
Conversely an integer median of the original count gives an integer minimizing flow, whose decomposition into paths gives a matching after cancellation of common atoms and removal of cycles.
This proves the cost formula for atoms of mass one, so no factor \(D^{-1}\) occurs.
The range of \(F\) has length at most \(D\), and the two shifted masses \(a_\pm\) sum to \(w\).
Concavity gives \(\sum_\pm a_\pm\log(D/a_\pm)\le w\log(2D/w)\), including the zero terms by continuity.
Together with \(A(X-1)\le\log 2\) this gives (4), and the fixed-input resultant bound applies to every allowed \(C\) since \(1+(\deg C+2)/d=(D+2)/d\le\Lambda+1/2\).
For large \(J\), (5) and \(w\le D\) give \(J\ll D\) and \(w>0\).
If \(y=J/w>1\), then \(y\le C\log(2eDy/J)\).
Using \(\log y\le y/(2C)+O_C(1)\) yields \(y\ll_C\log(2+D/J)\).
For \(w\ge J\), (6) follows from \(\log(2+D/J)\ge\log2\).

**The integer family.**
The shift \(P_n(1+X)\) is Eisenstein at \(3\), and the cited unique extremal conjugate excludes collisions in every powered conjugate list.
The two-variable specialization in the cited construction has positive limiting logarithmic measure and a uniform coefficient-length bound after multiplication by \((1-X)^2\).
Here \((1-X)^2P_n=1-3X^{n-1}+4X^n-3X^{n+1}+X^{2n}\), so the sector count and its complementary-arc bound give \(O(1)\) discrepancy after removing the double root at one.

For an order-\(j\) grid the exact discrepancy on \([0,t)\) is \(\lceil jt\rceil-jt\).
Away from \(jt\in\mathbb Z\) it equals \(1/2-B_1(jt)\), while at \(jt\in\mathbb Z\) the latter is one larger.
At \(t=0\) this difference accumulates \(N\) times in the sum, invalidating the original pointwise uniform remainder for the stated representatives. [First version](../../claims/Yin_C_G0917_v1.md#separation)
The second version confines the identity to the complement of the finite union of grid endpoints, and the exact grid count verifies it there. [Revised argument](../../claims/Yin_C_G0917_v2.md#separation)
Changing values on this finite set preserves the mean, entropy, Fourier coefficients and all \(L^p\) norms used in the proof, including the essential supremum.
Off that set, the phase discrepancies of \(P_n\) and of the reference grid contribute a bounded error after centering.
The covariance of the centered sawtooth dilates is \(\gcd(j,k)^2/(12jk)\), by their Fourier coefficients on common frequencies.
Its nonnegative off-diagonal terms and its diagonal give the stated \(L^2\) lower bound for the counting function and hence, with factor \(\pi\), for the log difference.
The Fourier tails beyond \(N^2\) sum to \(O(1)\) in \(L^1\) by the triangle inequality and the root-mean-square tail bound.
On the remaining frequencies the geometric-sum \(L^1\) bound \(O(\log(2N))\) and the sum of the reciprocal frequencies give \(O(\log^2(2N))\).
The essential supremum is \(O(N)\), so entropy contributes at most \(O(\log^3(2N))\), also when either part has mass below one since \(-x\log x\le1/e\) there.
Since \(\log^3(2N)=o(\sqrt N)\), this is a strict separation for the chosen \(C_N\) on actual minima of unbounded degree.
Their positive lower measure bound keeps the lengths of their power windows bounded, and \(C=1\) already gives bounded discrepancy for this family.

The circular transport identity has an earlier discrete probability formulation in Rabin, Delon and Gousseau, §2.2.2, equation (10).
The second version cites Essén, Shea and Stanton's treatment of the \(L\log L\) conjugate-function inequality as background for (1).
Both source identifications apply with the stated scopes, and the local proof derives its constants and unit-mass convention directly. [Circular transport formula](https://arxiv.org/abs/0906.5499) and [conjugate-function inequalities](https://www.numdam.org/item/10.5802/aif.1896.pdf)

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Entropy estimates](../../claims/Yin_C_G0917_v2.md#entropy) | Analytic mean identity, constants, boundary limits, signed parts and classical background. |
| [Finding](#finding) | [Projected angular counts](../../claims/Yin_C_G0917_v2.md#angular) | Radial inequality, Fourier multiplier normalization, oscillation and scope of the lower bound. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G0917_v2.md#transport) | Unit-mass circular matching, entropy at a median, degree restriction, inversion and cited transport formula. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v2.md#separation) | Corrected almost-everywhere representation, square norm, entropy and fixed-multiplier scope. |
| [Finding](#finding) | [Divisible exponent](../../claims/Yin_C_G0911_v6.md#powers) | Multiplier degree factor and same-exponent quantifier. |
| [Finding](#finding) | [Reciprocal family](../../claims/Yin_C_G0915_v1.md#counterexample) | Irreducibility, input degree and positive compact measure range. |
| [Finding](#finding) | [Degree preservation](../../claims/Yin_C_G0915_v1.md#powers) | Unique extremal conjugate and singleton power fibers. |
| [Finding](#finding) | [Sector estimate](../../claims/Yin_C_G0879_v1.md#angular-count) | Five-term polynomial and removal of the endpoint double root. |
