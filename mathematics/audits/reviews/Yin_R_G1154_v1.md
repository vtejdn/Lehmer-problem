---
author: Yin
---

# Projected power traces and angular matching at divisible exponents

An agent outside proof development independently inspected the six sections of \(G0917\), physical version 3, on 2026-12-10T11:25 UTC.
The inputs were the fixed proof, its cited mathematical interfaces and the requested scope.
The reviewer received no proof-development discussion or additional author explanation and consulted no prior finding on this version.

<a id="finding"></a>
## Radial trace correction, short power sums and the window estimates

The two lower bounds for a projected trace, the comparison with periodic lists, and the estimates (3)–(5) hold for the stated full lists with their multiplicities.
The final interval estimates hold at the single choice of exponent specified for each seed.

### Congruence, normalization and deletion

Conjugation and reciprocal symmetry pair every exterior occurrence \(e^{b_i}\xi_i\) with an interior occurrence \(e^{-b_i}\xi_i\), while roots on the circle have no radial correction.
Thus their excess over the projected \(n\)-th powers is \(A(nb_i)\xi_i^n\), and subtracting the expression at \(n\) from that at \(pn\) gives \(D_n\).
All the sums are real, and the exterior logarithms sum to \(\mu\) because \(F\) is monic.
The negative of the next-to-leading coefficient in the full power polynomial at exponent \(an\) is \(t_n\).
The congruence at that exponent puts \(t_{pn}-t_n\) in \(p^{J+v_p(n)}\mathbb Z\subset L\mathbb Z\), proving (1).
Repeated powered roots preserve these coefficients and pair contributions.

On the circle, \(|z-r\xi|^2=r|z-\xi|^2+(1-r)^2\).
The product of the root moduli is one for each full list, so multiplying the inequalities gives the pointwise lower bound for each boundary log almost everywhere.
Both projected logs have mean zero, hence \(H\ge\|g-f\|_1/2\).
The nonconstant Fourier coefficients of the basic circle log give \(|\widehat{g-f}(n)|=|s_{pn}-s_n|/(2n)\), and their moduli are at most its \(L^1\) norm.
This gives the \(4n\) denominator.
The \(2\pi n\)-Lipschitz bound in turns applies along every matched arc and gives the second part of (2) for the unnormalized sum of distances.
Removing \(r\) occurrences and their powered partners changes the trace difference by at most \(2r\), since each removed difference has modulus at most two.
In particular the minimum matching sum for the remaining lists is at least \((|s_{pn}-s_n|-2r)_+/(2\pi n)\).
The earlier transport estimate in version 2 pairs a corrected list with a uniform grid, whereas the matching here pairs one projected list with its own \(p\)-th powers.

### Distance to a periodic list

For a minimizing permutation the signed shortest representatives satisfy \(\sum_i|e_i|=W\).
The series for \(h_i\) converges absolutely and telescopes to \(ph_i-h_{\sigma i}=e_i\).
At each depth the permutation preserves the sum of the absolute errors, so \(\sum_i|h_i|\le W/(p-1)\).
Subtracting \(h_i\) gives angles permuted by the power map, with denominators dividing \(p^l-1\) on an \(l\)-cycle.
The resulting finite set of candidate angles at fixed list size ensures existence of the minimum.
Conversely, matching to a periodic list and applying the \(p\)-Lipschitz map to that matching gives \(W\le(p+1)V\), since the powered periodic list is the same multiset.

### One positive exterior occurrence

Here there is a single radial term and \(0<\mu=b\le v\).
For \(L\) sufficiently large in terms of \(p,v\), the indicated floor is at least one and \(e^{-pv}L/2\le e^{pn\mu}\le L/2\).
Monotonicity of \(\cosh\) gives \(D_n\ge0\), and \(D_n\le e^{pn\mu}\).
From below \(D_n\ge e^{-pv}L/2-(L/2)^{1/p}-1\ge e^{-pv}L/4\) eventually, uniformly in \(\mu\).
This places \(D_n\) in the half interval where \(\operatorname{dist}(D_n,L\mathbb Z)=D_n\).
Since \(n\le J\log p/(p\mu)\), (2) gives both conclusions in (3).

### The block estimate and the house bound

Rotation changes each power sum only by a scalar of modulus one.
After placing one point at \(1\), the \(s\) half-open annuli are disjoint, so one contains none of the other \(s-1\) occurrences.
The inner cluster contains \(1\).
At each of its points every normalized exterior factor of the test polynomial differs from one by at most \(1/D\), hence their product differs by at most \((1+1/D)^s-1<1/20\).
Also \(|z^N-1|\le N|z-1|\le1/100\) by telescoping in the disk.
The exterior points contribute zero, and the real part of the tested sum is at least \(|I|/2\).
Every exterior denominator exceeds \(Dr\), whose reciprocal is bounded by a constant depending on \(s\) times \(N+1\).
The product thus has coefficient length \(O_s((N+1)^{s-1})\) and degree at most \(s-1\).
Expanding it uses only the stated \(s\) consecutive powers and proves (4), including \(s=1\) and repetitions.

In the house estimate \(K/(m+1)<c<1\) guarantees \(1\le |I|\le m\) by the total mass bound, counting occurrences.
The choice \(k=\max(1,\lfloor1/b\rfloor)\) gives \(1/2\le kb\le\max(1,v)\).
Thus \(N\) is positive and comparable to \(J\) uniformly for large \(J\).
The selected \(h\) lies no more than \(m+1\) below \(\log(L/(4K))/(pkb)\), so \(e^{pkhb}\) is bounded between constant multiples of \(L\), with upper bound \(L/(4K)\).
The normalized points include one of modulus one, and (4) gives the retained exponential sum modulus \(\gg_{p,K,v}L/J^{m-1}\), taking the minimum of finitely many constants for \(1\le s\le m\).

Convexity with \(A(0)=0\) gives the full upper sum \(KA(x)\) and the omitted upper sum \((K/c)A(cx)\) for \(x=pnb\).
Replacing the retained exponentials by \(A(pnb_i)\) costs at most \(2s\), and the entire lower-frequency sum costs at most \(K A(x/p)\).
The total error \(O_K(1+L^c+L^{1/p})\) is smaller than the retained scale for fixed \(p,K,v\) and large \(J\).
The even power series gives \(A(y)\le p^{-2}A(py)\).
Consequently \(|D_n|\le(1+p^{-2})K A(x)\le(1+p^{-2})L/4<L/2\).
Reality of \(D_n\) now gives \(\operatorname{dist}(D_n,L\mathbb Z)=|D_n|\).
Applying (2) with \(n=kh\le J\log p/(pb)\) proves (5).
The omitted tail estimate requires no bound on the number of small exterior radii.

### The strict interval

For small \(\varepsilon\), \(B\varepsilon\) is between \((v-u)/(2p)\) and \((v-u)/2\), with the lower endpoint strict.
The specified multiple of \(B\) therefore satisfies \(u<a\varepsilon\le u+B\varepsilon<v\).
Also \(pB\le p^{1+v_p(a)}\le pa<pv/\varepsilon\).
It follows that \(L\asymp1/\varepsilon\) and \(J\asymp\log(1/\varepsilon)\) with the stated parameter dependence.
Full powering scales both the total measure and the largest logarithmic radius by \(a\).
For Salem seeds \(\mu>u\), and for the house-controlled seeds \(b\ge\mu/K>u/K\).
Insertion in (3) and (5) gives exactly the two asserted losses in \(\log(1/\varepsilon)\).
Both are lower bounds on a joint boundary integral and a total matching cost and leave the corresponding upper-bound question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Radial trace correction](../../claims/Yin_C_G0917_v3.md#trace) | Partners, coefficient depth, Fourier coefficient, matching normalization and deletion. |
| [Finding](#finding) | [Periodic comparison](../../claims/Yin_C_G0917_v3.md#periodic) | Both constants, signed lifts, multiplicities and existence of the minimum. |
| [Finding](#finding) | [One positive exterior root](../../claims/Yin_C_G0917_v3.md#salem) | Floor frequency, sign, avoidance of nonzero multiples and uniform bound (3). |
| [Finding](#finding) | [Short power sums](../../claims/Yin_C_G0917_v3.md#block) | Empty annulus, normalized polynomial, coefficient estimate and range of powers. |
| [Finding](#finding) | [House-controlled roots](../../claims/Yin_C_G0917_v3.md#house) | Size of the selected group, discretization, tail and lower-frequency errors, constants and (5). |
| [Finding](#finding) | [Chosen exponent](../../claims/Yin_C_G0917_v3.md#interval) | Strict window, valuation scale, invariance and both near-zero lower bounds. |
| [Finding](#finding) | [Full power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Application at \(an\) with multiplicities and exact exponent of divisibility used. |
| [Finding](#finding) | [Angular projection](../../claims/Yin_C_G0917_v2.md#angular) | Rootwise reduction, unit product, normalized Fourier coefficient and integrability. |
| [Finding](#finding) | [Earlier grid transport](../../claims/Yin_C_G0917_v2.md#transport) | Distinction of the two matching problems and common convention of total distance in turns. |
