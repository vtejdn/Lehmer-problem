---
author: Yin
---

# The first unequal coefficient, reflected-root matching and truncated power windows

An agent outside the development of \(G0917\), physical version 5, independently reviewed all three sections on 2026-12-10T11:57 UTC.
The agent had previously reviewed the distinct frequency-detection argument in version 4 and worked on upper bounds for particular graph Salem families.
The present review used the fixed argument, its mathematical dependencies and the stated checking scope.
The reviewer received no development dialogue, author explanation or prior finding for version 5.

<a id="finding"></a>
## Boundary and matching inequalities and the equivalence on one prescribed interval

Both first-coefficient estimates in (1), their consequences (3) for full power lists and the truncated lower bound (4) hold with the stated normalizations.
For any prescribed interval and prime as in the claim, the positive gap is equivalent to the indicated uniform upper bound, including the variants using either observable alone and the stated deletion rule.

### Reflection, coefficients and boundary zeros

Constant coefficient one gives the factorization \(T(z)=\prod_i(1-\gamma_i z)\) with reciprocal-root parameters.
For \(|\gamma|>1\), take \(w=1/\bar\gamma\).
Then \(|1-\gamma z|=|\gamma||1-wz|\) on the circle, and the denominator has its root strictly outside the closed disk.
The factors with \(|\gamma|=1\) stay in \(O_T\).
Thus \(B_T\) is analytic on the closed disk, \(B_T(0)=1\) and \(|B_T|=e^{\mu_T}\) on the boundary, using Jensen for every linear factor.
The factors of \(O_T\) are zero-free in the open disk, so the indicated analytic logarithms exist there.
Zeros of \(B_T\) inside the disk cause no issue in (2), which uses \(\log(G/F)\) only near zero.

As \(G-F=cz^r+O(z^{r+1})\) and \(F(0)=1\), the left side of (2) begins with \(rcz^r\).
For its first two right-hand terms the coefficient divided by \(r\) is \(\sum_{j=0}^r(1-2j/r)b_jd_{r-j}\).
All weights have modulus at most one, so Cauchy–Schwarz on this finite range and Parseval give at most \(e^{\mu_F+\mu_G}=e^M\).
This includes \(r=1\) and \(r\) equal to the common degree.

Use \(\widehat h(k)=\int e^{-ikt}h(t)\,d\nu(t)\) and \(h=\log|G|-\log|F|\), defined almost everywhere.
For \(k>0\), \(\widehat h(k)=[z^k]g/2\), since the real part of \(g\) differs from \(h\) by a constant on the boundary.
For an individual circle parameter the analytic coefficients \(-w^k/k\) are square-summable, and radial approximation identifies the real part with \(\log|1-we^{it}|\) in \(L^2\).
Finite sums preserve this boundary identity, including at shared circle zeros where the values on the null set itself can be omitted.
Writing \(u_j=[z^j]B_FB_G\), coefficient extraction gives
\[
 \frac1r[z^r]Uzg'=\sum_{j=0}^{r-1}(1-j/r)u_jg_{r-j}
 =2\int e^{-irt}K_r(e^{it})h(t)\,d\nu(t).
\]
The endpoint \(j=r\) contributes zero, and \(j=r-1\) has weight \(1/r\).
Convolution with the nonnegative Fejér kernel of order \(r-1\) and mass one gives precisely these weights on the analytic \(U\), so \(\|K_r\|_\infty\le e^M\).
Since \(\int|h|=2H-M\), the last term has modulus at most \(2e^M(2H-M)\), proving the first bound in (1).

The polynomial \(T_r\) has derivative \(w^{r-1}K_r(1/w)\) on \(|w|=1\).
The reciprocal argument leaves the coefficients \(u_j\) as they stand, valid also for complex \(F,G\).
The disk maximum principle and integration on a straight segment give Lipschitz constant \(e^M\) in Euclidean distance, including boundary endpoints.
Substituting \(g_k=-\sum_i(w_{G,i}^k-w_{F,i}^k)/k\) gives exactly the negative of the stated sum of differences of \(T_r\).
Evaluating this sum along an optimal permutation bounds its modulus by \(e^MD\), proving the second bound in (1).

### The two distances on powered conjugates

Reversal of the monic power polynomial makes its constant term one and makes the \(\gamma_i\) its original powered roots.
The nonzero unit constant guarantees a common full degree even when roots coincide.
The measures are \(a\varepsilon,pa\varepsilon\) by the root product, and simultaneous reversal preserves the boundary integral after \(t\mapsto-t\).
They differ, so there is a first unequal coefficient and its nonzero integer difference is divisible by \(p^{1+v_p(a)}\) by coefficient contraction.

Each reflected point has modulus \(e^{-|\log|\gamma_i||}\) and the same argument as \(\gamma_i\).
The cost of its radial segment to that argument on the unit circle is at most \(|\log|\gamma_i||\).
The product of moduli in each list is one, so the sum of these radial bounds over the two lists is \(2M\).
The chordal cost of an angular match is at most its arc length in radians, hence at most \(2\pi W_a\) for an optimal matching in turns.
This proves \(D\le2M+2\pi W_a\).
Using \(|c|\ge L\) in both inequalities (1) gives exactly (3), including the opposite signs of the additive \(2M\) terms.
For \(a\varepsilon<v\), \(M\le(p+1)v\), so each observable has a uniform positive multiple of \(p^J\) as a lower bound once \(J\) is large in \(p,v\).

### Truncation, deletion and the two implications

The strict measure interval gives consecutive positive exponents.
At exact valuation \(j=v_p(a)\) the count is at least \((1-1/p)N/p^j-2\) by taking the difference of counts of multiples.
After deleting \(r\) arbitrary indices, if \(T=N/p^j\ge8(r+1)\), at least \(T/2-r-2\ge T/4\) remain, including when \(p=2\) or \(r=0\).
At all such levels above the fixed threshold, \(Z_a\ge c_{p,v}p^j\) with \(c_{p,v}\le1\), and the truncation at \(N\) preserves this lower bound.
Each exact level therefore contributes a fixed positive multiple of \(N\).
Their number is \(\gg_p\log(N/(r+1))\) once this ratio is sufficiently large in \(p,v\).
Other terms are nonnegative since \(H_a\ge m(G_a)>0\) and \(W_a\ge0\).
Dividing by the original \(N\) proves (4).

A positive unrestricted gap bounds every eligible seed measure below, hence \(N\le(v-u)/\varepsilon+1\) uniformly.
Every truncated summand is at most \(N\), giving uniform boundedness after division by \(N\) with or without deletions.
In the other direction failure of the gap supplies reciprocal nontorsion units of degree preserved under every positive power with \(\varepsilon\to0\).
Their windows in the fixed interval have \(N=(v-u)/\varepsilon+O(1)\to\infty\).
For any permitted number \(r=o(N)\) of deletions, \(N/(r+1)\to\infty\) and (4) contradicts a uniform upper bound even if the surviving set is chosen adaptively.
The same contradiction applies to either single observable because its truncation dominates that of their minimum.
These are implications for the proposed uniform upper bounds.
Their validity on every eligible window is open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Reciprocal-root reflection, analytic and boundary logarithms, both coefficient sums, Fejér normalization, Lipschitz polynomial and (1). |
| [Finding](#finding) | [Power orbit](../../claims/Yin_C_G0917_v5.md#powers) | Full lists and reversal, congruence, measures, total radial and angular costs, and constants in (3). |
| [Finding](#finding) | [Truncated mean](../../claims/Yin_C_G0917_v5.md#window) | Every deletion, exact-valuation count, cap and denominator, and all directions of the fixed-interval equivalence. |
| [Finding](#finding) | [Power congruence and degree-preserving reduction](../../claims/Yin_C_G0911_v1.md#digits) | Guaranteed coefficient divisibility for full lists and supply of reciprocal units if the gap fails. |
| [Finding](#finding) | [Previous trace estimate](../../claims/Yin_C_G0917_v4.md#variable) | Distinct conditional detection of an individual frequency, used only for comparison with the new estimates. |
