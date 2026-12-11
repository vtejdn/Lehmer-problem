---
author: Yin
---

# Independent review of quasipolynomial costs at distinct primes

<a id="finding"></a>
## The dependence on the number of primes, with and without a trace rank hypothesis

A separate agent acting for Sheng Yin reviewed the four sections prepared for G0147 v100 and the fixed mathematical inputs bound below on 2026-12-11 at 02:23 UTC.
The reviewer had previously reviewed the distinct-prime input in G0147 v95, took no part in developing the present arguments, and received their fixed text without development dialogue, author explanations or earlier findings on these arguments.
The explicit bounds (1)–(5) follow with their stated ranges, including the floor condition in the trace rank argument.
The support bound for an exact finite rotation filter is sharp.

Write \(S=\sum_i|a_i|/p_i\) and \(V=\sum_i |a_i|Y_{mp_i}/p_i+|\sum_i a_i/p_i|Y_m\).
The first surviving coefficient in the fixed distinct-prime argument has modulus at least one for every nonzero integer vector.
Its upper bound is \(e^{2^rW(1+rv)}(2^{r+2}S+2^{r+1}V)\) for \(x\ge1\), so the displayed choice of \(b\) gives \(S+V\ge b\).
It makes no demand on the sizes of the coefficients of the signed cyclotomic correction, which is shared across these powers and contributes zero Mahler measure.
Put \(t=bux/(4r(1+K))\).
For \(t\ge2\) the integer \(A=\lfloor t\rfloor\) satisfies \(t/2\le A<ux\le p_i\).
After multiplication by the prime product, reduction modulo \(p_i\) recovers the \(i\)-th grid coordinate, so there are exactly \((A+1)^r\) distinct grid values.
Their average consecutive spacing is at most \(rA/(ux((A+1)^r-1))\le r/(uxA^{r-1})\).
Taking the corresponding difference vector costs at most \(rA(1+K)/(ux)\le b/4\) in all terms other than \(Y_m\).
The remaining term is at least \(3b/4\), giving the first bound in (1) with room to spare.
Taking logarithms costs \(r\log(1/b)=r2^rW(1+rv)+r(r+2)\log2\) together with \(O_u(r\log(r+1))\), as allowed in (1).

Let \(L=\log X\) and \(r=\lceil c\log L\rceil\), with \(0<c<1/\log2\).
Then \(2^r=O(L^{c\log2})\), so \(r2^r=o(L)\) and \(r^22^r=o(L\log L)\).
For \(x\ge X^\delta/\max(1,v)\) and \(\delta>\beta\), the log of the unfloored quantity \(t\) is at least \((\delta-\beta-o(1))L\), uniformly in \(m\).
The logarithmic cost in (1), divided by \(L\log L\), consequently tends to zero in this regime.
The inequality \(1+Y_m\le m(1+Y_1)\) loses at most \(\log m=O(L)\) on passing to the original input.
Thus the presence of \(r\) eligible primes forces a normalized original cost at least \(c(\delta-\beta)-o(1)\).
For \(m=1\), taking \(\delta=1\) gives the prime count in (2) by decreasing \(c\) to \(h/(1-\beta)\), also when \(h=0\).
For fixed \(\delta>\beta+h\log2\) below one, the simultaneous inequalities \(h/(\delta-\beta)<c<1/\log2\) rule out \(r\) eligible primes at every \(m\le vX^{1-\delta}\).
Counting pairs covers all small outputs with a prime factor at least \(X^\delta\) at a cost \(O(X^{1-\delta}\log\log X)\).
The other outputs are \(X^\delta\)-smooth, and \(\log(b'X)/\log(X^\delta)\to1/\delta\) for both window endpoints \(b'=u,v\).
The fixed-parameter asymptotic gives the same Dickman factor at both endpoints, hence for their difference.
At \(\beta+h\log2=0\) the final limiting fraction is zero by \(\rho(t)\le1/t\) for \(t\ge1\).

The map \(\delta\mapsto\rho(1/\delta)\) increases continuously from zero to one on \(0<\delta\le1\), strictly up to the endpoint, by positivity and the Dickman differential equation.
On a subsequence attaining the lower original cost, an \(h\ge(1-\beta)/\log2\) already implies both inverse conclusions since \(\delta_a\le1\).
Below that threshold, (2) and the assumed lower limits give \(\delta_a\le\beta+h\log2\) and \(\kappa\le h/(1-\beta)\), respectively.
This proves (3) and its prime-count counterpart, including \(a=1\) and allowing separately selected subsequences.
The floor condition with \(x\le X\) forces \(W(1+rv)2^r\le\log X+O_u(1)\), establishing the stated upper limit on \(r/\log\log X\) for this choice of \(b\).
For the degree-preserving dyadic row, \(Y_k\le2L_k+\log2\) preserves the threshold exponent even at \(\beta=0\), and \(1+Y_1\ll1+L_1\) transfers the lower original cost on the logarithmic scale.
The fixed prediction inequalities also apply at every finite section.

In the matrix of logarithmic derivatives the full signed factors give integral power sums, also after different original roots have the same power.
Dividing rows by their positive indices and columns by their primes identifies the truncated weighted logarithm coefficients without changing rank over \(\mathbb Q\).
Every nonzero integer vector on independent columns therefore has a first nonzero coefficient at \(1\le g<ux\le\min p_i\).
The divisors of \(g\) and all smaller positive indices are coprime to each selected prime.
The integral Euler exponents in the fixed proof then give modulus at least one at \(g\).
Without rotations the polynomial groups cost at most \(W(1+rv)\) and the weighted estimate is at most \(e^{W(1+rv)}(4S+2V)\).
This proves \(S+V\ge b\) with (4), to which the same spacing calculation applies under its floor condition.
For \(d=\delta-\beta>0\), \(K\le X^\beta\) and \(r=\lfloor dL/(2Wv)\rfloor\), the log of the unfloored quantity is at least \(dL/2-O(\log L)\).
The first inequality in (1) now has logarithm at least \(rdL-Wvr^2-O_{u,v,W}(r\log(r+1))\).
The quadratic part equals \(d^2L^2/(4Wv)-O_{W,v}(1)\) at this integer \(r\), and the loss \(\log m\) fits in the remainder of (5).
If ranks reach \(\eta L\) along a subsequence for some \(\eta>0\), choosing \(0<c<\min(\eta,d/(Wv))\) gives a valid floor and a strictly positive quadratic coefficient \(cd-Wvc^2\).
This proves uniform \(o(\log X)\) rank under the stated \(o((\log X)^2)\) original cost.

For the last section, vanishing Fourier coefficients of each power pushforward imply the zero measure, for example by the invertible Vandermonde matrix on its finitely many distinct atoms.
Hence each \(p_i\)-fiber has zero weight sum and is contained in a single coset of the \(Q\)-th roots.
On a nonzero coset, the \(p_i\)-fibers are exactly the lines varying the \(i\)-th coordinate in the Chinese remainder representation.
A nonzero atom needs another on its last-coordinate line, giving at least two distinct nonzero slices, each with the remaining line constraints.
Induction from a single nonzero entry in zero dimensions gives support at least \(2^r\).
The proposed convolution has \(2^r\) distinct subset atoms, each with weight \(1\) or \(-1\), and its Fourier multiplier vanishes whenever any \(p_i\) divides the frequency.
This establishes sharpness for measures annihilating all the specified frequencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Quantitative prime comparisons](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Quantitative prime comparisons](#finding) | [Uniform inverse bound](../../claims/Yin_C_G0147_v100.md#dimension) | Explicit \(b\), floor, injective grid, nearest-neighbor spacing and \(r^22^r\) loss. |
| [Quantitative prime comparisons](#finding) | [Prime scarcity and density](../../claims/Yin_C_G0147_v100.md#density) | Variable number of primes, uniform factorization count, both Dickman endpoints, subsequence inverses, floor limitation and dyadic transfer. |
| [Quantitative prime comparisons](#finding) | [Trace rank condition](../../claims/Yin_C_G0147_v100.md#jets) | Integrality, independent scaled columns, first coprime coefficient, unrotated cost, floor test, quadratic coefficient and uniform sublinear rank. |
| [Quantitative prime comparisons](#finding) | [Exact rotation filters](../../claims/Yin_C_G0147_v100.md#filters) | Vanishing pushforwards, zero sums on coordinate lines, induction on support and sharpness for finite complex measures. |
| [Quantitative prime comparisons](#finding) | [Signed prime comparisons](../../claims/Yin_C_G0147_v95.md#primes) | Orbit norm contraction, first surviving integral coefficient, exact weights and Mahler costs before the spacing argument. |
| [Quantitative prime comparisons](#finding) | [Weighted coefficient bound](../../claims/Yin_C_G0147_v95.md#weighted) | Unweighted exponential and factor of two on the centered boundary norm for the unrotated trace argument. |
| [Quantitative prime comparisons](#finding) | [Smooth-number asymptotic](../../claims/Yin_C_G0147_v9.md#smooth) | Moving parameters at the two window endpoints, differential and integral identities, positivity and continuity of \(\rho\). |
| [Quantitative prime comparisons](#finding) | [Dyadic norms and finite prediction](../../claims/Yin_C_G0147_v95.md#conditioned) | Genuine output thresholds, comparison at the original input and applicability to the degree-preserving dyadic row. |
