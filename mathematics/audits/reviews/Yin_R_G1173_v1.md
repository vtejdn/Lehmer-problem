---
author: Yin
---

# Review of the angular trace band and the two-scale pair count

At 2026-12-10T12:30 UTC an agent outside the development of this proof independently examined the two sections prepared for \(G0917\), physical version 6, and the cited coefficient and power interfaces in physical version 5.
The reviewer received the complete mathematical text without the author's derivation dialogue or a prior review of either section.
At 2026-12-10T12:33 UTC the reviewer compared the registered physical version 6 with that input and confirmed byte-for-byte identity, including both sections and their anchors.

<a id="finding"></a>
## Trace frequencies, pair weights and deleted window indices

The two angular estimates (1) and (2), the necessary condition (3) and the truncated lower bound (4) hold under the stated assumptions.
All roots of the power polynomials enter with their multiplicities.
The comparison of variances uses two arc lengths on the same list of arguments of the \(a\)-th powers.

### The coefficient and the band endpoint

The two reverse polynomials have constant coefficient one and full degree because all root parameters are nonzero.
Their measures are \(a\varepsilon\) and \(pa\varepsilon\), so positive seed measure guarantees a first unequal coefficient \(c\) at \(1\le r\le d\).
Reversal retains the integral power congruence, so \(p^{1+v_p(a)}\) divides the nonzero integer \(c\).
In the coefficient identity, the normalized Wronskian coefficient is bounded by \(e^M\) using the two factors' \(L^2\) norms.
The other term is the negative of the sum of \(T_r\) for the reflected parameters of \(G\) minus that for \(F\).
The polynomial \(T_r\) has Lipschitz constant \(e^M\) on the disk, by the cited Fejér bound on its derivative.
For each parameter \(\gamma\) its reflected radius is \(e^{-|\log|\gamma||}\).
Moving it to the circle therefore costs at most \(|\log|\gamma||\).
The log radii on each full list have sum zero since \(|P(0)|=1\), hence their absolute sum is twice the powered measure for that list.
The total error in the difference of the two \(T_r\)-sums is at most \(2Me^M\).

The directions of the \(G\) parameters are the \(p\)-th powers of the directions of the \(F\) parameters, including repeated values.
Consequently the difference of their sums on the circle is \(r^{-1}\sum_{k=1}^r u_{r-k}(s(pk)-s(k))\).
Its modulus is at least \((p^J-e^M-2Me^M)_+=e^M\Lambda\).
Parseval for \(U=B_F B_G\) gives \(\sum_{j=0}^{r-1}|u_j|^2\le e^{2M}\), since its boundary modulus is \(e^M\).
Cauchy–Schwarz leaves the factor \(r\) in the Euclidean lower bound for the trace vector.
Its maximum coordinate is at least \(1/\sqrt r\) times that norm.
Complex conjugation permutes each root list, making the traces real, although the estimate only needs their moduli.
These steps also cover \(r=1\) and \(\Lambda=0\).

### Counts on the two scales

The mean of \(A_y\) is \(dy\).
For \(0<y\le1/2\), the measure of the intersection of two possible-start arcs is \((y-\rho)_+\), including coincident arguments and antipodal arguments.
Half-open endpoints have no effect on the integral.
Expanding the square gives the stated ordered-pair sum less \(d^2y^2\), with \(dy\) contributed by the diagonal before centering.
Distinct indices at the same argument are also counted.

For \(k\ne0\), the interval indicator has Fourier coefficient of modulus \(|\sin(\pi k y)|/(\pi|k|)\).
The two argument lists therefore give the same factor times \(|s(pk)-s(k)|\) for the modulus of the \(k\)-th coefficient of their count difference.
For \(1\le k\le r\) and \(y\le1/(2r)\), concavity on \([0,\pi/2]\) gives the lower bound \(2y/\pi\) for this interval factor.
Both frequency signs enter Parseval, giving \(\|D_y\|_2\ge(2\sqrt2/\pi)yr\Lambda\).
At \(x=1/(2r)\) this yields an arc with absolute count difference at least \(\sqrt2\Lambda/\pi\), since the finitely many count values have a maximum.

Under multiplication by \(p\), a length-\(x\) arc has \(p\) disjoint preimage arcs of length \(x/p\).
Writing \(B(t)=A_{x/p}(t)-dx/p\), the centered count on the image list is \(\sum_{\ell<p}B((t+\ell)/p)\) with \(0\le\ell<p\).
Cauchy–Schwarz gives a factor \(p\) for its squared modulus, and the change of variables in the sum of squared terms gives another \(p\) on integration.
This bounds its norm by \(p\sqrt{V(x/p)}\), proving (2) by the triangle inequality and then the maximum bound.
Under \(V(y)\le Cdy\) on both scales, their upper contribution is \((1+\sqrt p)\sqrt{Cd/(2r)}\), yielding (3) with coefficient \(\pi^2/4\).
For \(a\varepsilon\le v\), \(M\le(p+1)v\) makes \(\Lambda\) at least \(e^{-(p+1)v}p^J/2\) for sufficiently large \(J\).
This is exactly the regime in which (3) forces the indicated upper bound on \(r\).

### The truncated window

The open measure interval selects consecutive integers, and a divisor \(b\) has \(N/b+O(1)\) multiples in any such block, with error at most one in modulus.
Taking the difference at \(p^j,p^{j+1}\) and allowing \(h\) arbitrary deletions leaves at least \((1-1/p)N/p^j-2-h\) indices of exact valuation \(j\).
For the largest power \(p^j\le N/(8(h+1))\) this is at least \(N/(4p^j)\).
For sufficiently large \(N/(h+1)\), \(j\) exceeds the fixed threshold in the lower bound on \(\Lambda\).
At each surviving index of that valuation, equation (2) gives \(V_a^*\ge c_{p,v}p^{2j}\), regardless of how the first differing index \(r\) varies.
Since \(p^j\le N\), truncating at \(N^2\) retains this bound with \(c_{p,v}\) replaced by \(\min(1,c_{p,v})\).
Dividing the surviving total by the original \(N\) leaves at least a constant times \(p^j\), and maximality gives \(p^j>N/(8p(h+1))\).
The calculation permits arbitrary monic integer seeds with unit constant term and positive measure, including those with repeated powered roots.
It gives a lower bound on the required variance in long windows and leaves the proposed upper bound open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Angular trace band](../../claims/Yin_C_G0917_v6.md#angular-band) | First unequal reversed coefficient, reflected and projected root sums, Parseval normalization and the two frequency estimates in (1). |
| [Finding](#finding) | [Pair variance](../../claims/Yin_C_G0917_v6.md#pair-variance) | Ordered-pair identity, Fourier band, preimage count, both constants in (2), necessary condition (3) and truncated deletion bound (4). |
| [Finding](#finding) | [Coefficient identity](../../claims/Yin_C_G0917_v5.md#coefficient) | Normalized Wronskian, coefficients of \(U\), signed \(T_r\)-sum and disk derivative bound. |
| [Finding](#finding) | [Full power lists](../../claims/Yin_C_G0917_v5.md#powers) | Congruence, unequal measures and twice-measure sum of absolute log radii under the unit hypothesis. |
