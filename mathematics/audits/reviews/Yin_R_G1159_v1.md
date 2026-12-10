---
author: Yin
---

# Trace detection with a growing measure-to-house ratio

An agent outside the proof development of \(G0917\), physical versions 3 and 4, independently reviewed the three sections of version 4 on 2026-12-10T11:32 UTC.
The reviewer received the fixed claim and the requested checking scope and consulted its fixed mathematical dependencies.
The reviewer had worked on angular transport for type IV interlacing witnesses, a separate argument, and received no development dialogue or prior finding on the trace-window proof.

<a id="finding"></a>
## Uniform detection, the seed alternative and deletion from a full power window

All three conclusions hold for the full reciprocal power lists specified in the claim.
The variable-\(K\) estimate introduces the allowed dependence on \(v,\lambda\) in the threshold and the choice of \(\delta\).
Once the frequency has been selected, the absolute constant comparing either observable to the projected trace divided by that frequency is independent of \(K\).

### Length of the block and uniform losses

Counting exterior roots with multiplicity gives \(\mu=\sum b_i\), \(1\le K=\mu/b\), and \(1\le s\le 2K\) on \(b_i>b/2\).
For \(b\le1\), \(\lfloor1/b\rfloor b\) belongs to \([1/2,1]\), while \(b>1\) gives \(k=1\) and \(b\le v\).
Put \(D_*=p\max(1,v)\), so \(p/2\le D\le D_*\).
Under \(K\le\delta X\) and \(\delta\le1\), \(\log(4K)\le\log(4X)\).
Taking \(2\delta<1/(2D_*)\) gives
\[
 N\ge \frac{X-\log(4X)}{D_*}-1-2\delta X\ge1
\]
for all sufficiently large \(X\).
Also \(N+s\le 2X/p\), independently of \(v,K\).

Apply the registered Turán theorem with block start \(M=N-1\), \(s\) nodes and every coefficient equal to one.
The nodes may repeat, the maximum modulus is one and the minimum over initial coefficient sums is one.
The integer \(h\) supplied by the theorem lies between \(N\) and \(N+s-1\), inclusively.
Replacing the exact \(M+s\) in the denominator by \(N+s\) weakens the lower bound in the permitted direction.
For \(x=Dh\) one has
\[
 X-\log(4K)-D(s+1)\le x\le X-\log(4K).
\]
Thus \(n=kh\ge1\) and \(n\le X/(pb)\).
Multiplication by \(e^x\) undoes the node normalization, with its full absolute value independent of the arguments.
For \(\max(\lambda,1/2)<\lambda'<1\) the relative exponent loss is bounded by
\[
 \frac{\log(4X)+D_*}{X}+2D_*\delta+
 \sup_{0<y\le2\delta}y\log(8eC_p/y).
\]
As \(\delta\) decreases the last two terms tend to zero, and the first tends to zero as \(X\) increases.
This proves the \(e^{\lambda' X}\) exterior bound with a single choice of \(\delta(p,v,\lambda)\) valid for all eligible \(K\) and \(s\).

### Recovery of the trace and the seed alternative

Reciprocity and reality pair every exterior occurrence with an interior occurrence on the same ray, including repeated roots and after taking powers.
Subtracting the projected moments leaves the exact radial correction \(D_n\) of version 3.
The selected roots satisfy \(|A(y)-e^y|\le2\).
Each omitted root has \(b_i/b\le 1/2\), so convexity bounds its \(A(pnb_i)\) by \(2(b_i/b)A(x/2)\).
All the terms at exponent \(n\) cost at most \(K A(x/p)\).
The combined error is \(O(K e^{X/2})=o(e^{\lambda'X})\), uniformly under \(K\le\delta X\), including \(p=2\).
As \(\lambda<\lambda'\), the modulus of the real \(D_n\) is then at least \(e^{\lambda X}\).
The power series of \(A\) gives \(A(x/p)\le p^{-2}A(x)\), so \(|D_n|\le(1+p^{-2})K e^x\le (1+p^{-2})e^X/4<e^X/2\).
Its distance from \(p^J\mathbb Z\) is therefore exactly \(|D_n|\).
The trace congruence gives the same lower bound for \(|s_{pn}-s_n|\).
The two single-frequency inequalities and \(1/n\ge pb/X\) give (1) for the integral \(H\) and the optimal **sum** \(W\) separately.
When \(K=o(J)\), the statement makes this inference for each fixed \(\lambda<1\), with \(p,v\) fixed.

For the divisible exponent, \(B=p^{\lfloor\log_p((v-u)/(2\varepsilon))\rfloor}\) has \(B\asymp 1/\varepsilon\) and \(B\varepsilon\le(v-u)/2\) for small \(\varepsilon\).
The selected \(a\) is a multiple of \(B\), with \(u<a\varepsilon\le u+B\varepsilon<v\).
Since \(B\le p^{v_p(a)}\le a<v/\varepsilon\), one gets \(e^X=p^J\asymp 1/\varepsilon\) and \(X\asymp\log(1/\varepsilon)\).
The full list satisfies \(b=ab_0\) and \(\mu=a\varepsilon\), even if individual powers coincide.
The case \(K>\delta X\) gives \(b_0=\varepsilon/K\ll\varepsilon/\log(1/\varepsilon)\).
In the complementary case \(b=\mu/K\ge u/(\delta X)\) gives the second bound of (2) from (1), with precisely two factors of \(X\) in the denominator.
The alternative does not assert existence of vanishing positive-measure seeds.

### Summation after arbitrary deletions

The bound \(K_0\) is fixed in the average, so the threshold and constants of the version 3 short-block estimate can be used on every member of the window.
There \(u<\mu<v\) gives \(b\ge u/K_0\).
For each sufficiently large exact valuation \(j=v_p(a)\) and \(m=\lfloor K_0\rfloor\), one obtains \(Z_a\gg p^j/(j+1)^m\).
For large \(j\), this implies \(\log(2+Z_a)\gg j+1\), since the fixed polynomial loss is dominated by \(p^j\).
Hence each weighted summand contributes \(\gg p^j/(j+1)\), including the case \(m=1\) with log exponent zero.

The strict measure interval selects \(N\) consecutive positive integers.
Writing \(T=N/p^j\), the number with exact valuation \(j\) is at least \((1-1/p)T-2\) by the two endpoint errors in the multiples counts.
After arbitrary deletion it is at least \(T/2-r-2\).
For \(T\ge8(r+1)\), this is at least \(T/4\), also for \(r=0\) and \(p=2\).
Each eligible valuation therefore contributes \(\gg N/(j+1)\) before division by \(N\).
The exact layers are disjoint.
Summing from the fixed lower threshold through \(\lfloor\log_p(N/(8(r+1)))\rfloor\) yields the stated lower bound by \(\log\log(N/(r+1))\) when this ratio is sufficiently large.
For \(r=o(N)\) on a putative sequence with \(\varepsilon\to0\), \(N\to\infty\) and \(N/(r+1)\to\infty\).
The resulting divergent quantity is the ordinary sum divided by \(N\) for \(1\le K_0<2\), including Salem seeds, and the displayed logarithmically weighted sum divided by \(N\) for general \(K_0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Variable ratio](../../claims/Yin_C_G0917_v4.md#variable) | All constants and thresholds, repeated nodes, floors and block endpoints, radial error, trace and both observables. |
| [Finding](#finding) | [Seed alternative](../../claims/Yin_C_G0917_v4.md#alternative) | Strict positive interval, both cases of the ratio, scale of the exponent and squared logarithm. |
| [Finding](#finding) | [Deletion and average](../../claims/Yin_C_G0917_v4.md#average) | Critical weight, exact valuation layers, arbitrary deletion, normalization and ordinary-mean range. |
| [Finding](#finding) | [Turán theorem](../literature/MV25/Yin_U001.md#mv25-u001) | Theorem K.3 at its accepted statement depth, unit coefficients, repeated nodes and exact block endpoints. |
| [Finding](#finding) | [Integral and projected traces](../../claims/Yin_C_G0917_v3.md#trace) | Reciprocal multiplicities, congruence, Fourier lower bound for the integral and Lipschitz matching bound. |
| [Finding](#finding) | [Radial tails and bounded ratio](../../claims/Yin_C_G0917_v3.md#house) | Convexity estimates, fixed-ratio lower bound and its uniformity over the average. |
| [Finding](#finding) | [Divisible exponent](../../claims/Yin_C_G0917_v3.md#interval) | Placement at strictly intermediate measure and comparability of \(p^J\) with the reciprocal seed measure. |
| [Finding](#finding) | [Earlier resultant window](../../claims/Yin_C_G0911_v3.md#critical-window) | Comparison with the distinct previous average for exponentiated resultants. |
