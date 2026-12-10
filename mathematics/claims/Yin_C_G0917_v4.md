---
author: Yin
---

# Angular transport on a full window and the case of many exterior roots

<a id="variable"></a>
## Trace detection when the measure-to-house ratio grows

Use the [full reciprocal power lists and angular traces](Yin_C_G0917_v3.md#trace).
Write \(b=\log\max_i|\beta_i|>0\), \(K=\mu/b\), \(J=1+v_p(a)\), and \(X=J\log p\).
Here \(\mu=m(P_{[a]})\), \(H=\int\log\max(|P_{[a]}|,|P_{[pa]}|)\), and \(W\) is the total circular matching distance in turns between the two lists of projected angles.
Fix \(p\), \(v>0\), and \(0<\lambda<1\).
There is a \(\delta=\delta(p,v,\lambda)>0\) such that if \(\mu\le v\), \(K\le\delta X\), and \(J\) is sufficiently large in these parameters, then for some \(1\le n\le X/(pb)\)
\[
    |s_{pn}-s_n|\ge e^{\lambda X},\qquad
    \min(H,W)\gg_p b e^{\lambda X}/X .                              \tag{1}
\]
Both the number of exterior roots and \(K\) may grow.
In particular, if \(K=o(J)\), the forced trace size is at least \(p^{(1-o(1))J}\) in the sense that every fixed \(\lambda<1\) is eventually admissible.

Let \(I\) be the list of \(s\) exterior occurrences with \(b_i>b/2\), so \(1\le s\le2K\).
Set \(k=\max(1,\lfloor1/b\rfloor)\), \(D=pkb\), and
\[
        N=\left\lfloor\frac{X-\log(4K)}D\right\rfloor-s .
\]
Here \(p/2\le D\le p\max(1,v)\).
For sufficiently small \(\delta\) and large \(X\) we have \(N\ge1\) and \(N+s\le C_p X\).
Apply [Turán's second main theorem, with unit coefficients](../audits/literature/MV25/Yin_U001.md#mv25-u001), at starting index \(N-1\) to \(z_i=e^{pk(b_i-b)}\xi_i^{pk}\), \(i\in I\).
The maximum modulus is one and repetitions are allowed.
Some \(N\le h<N+s\) satisfies \(|\sum_{i\in I}z_i^h|\ge2(s/(8e(N+s)))^s\).
For \(n=kh\), \(x=pnb\), the modulus of the exterior sum \(\sum_{i\in I}e^{pnb_i}\xi_i^{pn}\) is therefore at least
\[
 \exp\!\left(X-\log(4K)-D(s+1)-s\log(8eC_pX/s)\right).
\]
Choose \(\lambda'\) strictly between \(\max(\lambda,1/2)\) and one.
The loss in this exponent is at most \((1-\lambda')X\) for sufficiently small \(\delta\) and large \(X\), since \(s/X\le2\delta\), \(y\log(8eC_p/y)\to0\) as \(y\downarrow0\), and \(\log(4K)=O(\log X)\).

As in the [radial tail calculation](Yin_C_G0917_v3.md#house), the difference between this exterior sum and \(D_n=t_{pn}-t_n-(s_{pn}-s_n)\) has absolute value at most \(2s+2K A(x/2)+K A(x/p)\), where \(A(y)=2(\cosh y-1)\).
This is \(O(K e^{X/2})\) since \(x\le X-\log(4K)\) and \(p\ge2\).
Hence \(|D_n|\ge e^{\lambda X}\) for large \(X\).
At the same time \(|D_n|\le(1+p^{-2})K A(x)\le e^X/2\).
The trace congruence modulo \(p^J=e^X\) and the [single-frequency matching and boundary inequalities](Yin_C_G0917_v3.md#trace) give (1).

<a id="alternative"></a>
## A necessary alternative for each reciprocal seed

Fix \(0<u<v\) and let \(\varepsilon=m(P)>0\) tend to zero.
Take the [divisible exponent](Yin_C_G0917_v3.md#interval) which puts \(u<a\varepsilon<v\) and satisfies \(p^J\asymp_{p,u,v}1/\varepsilon\).
Writing \(b_0=\log\max_{P(\alpha)=0}|\alpha|\), for every fixed \(0<\lambda<1\) at least one of the following holds for all sufficiently small \(\varepsilon\):
\[
 b_0\ll_{p,u,v,\lambda}\frac{\varepsilon}{\log(1/\varepsilon)}
 \qquad\text{or}\qquad
 \min(H,W)\gg_{p,u,v,\lambda}
            \frac{\varepsilon^{-\lambda}}{(\log(1/\varepsilon))^2}.   \tag{2}
\]
Indeed \(K=\varepsilon/b_0=\mu/b\).
If \(K>\delta X\), this gives the first bound.
Otherwise \(b=\mu/K\ge u/(\delta X)\), and (1) gives the second.
An upper bound on the transport or pencil integral smaller than the second bound would leave the first possibility.
Its realization by a sequence of irreducible nontorsion inputs of vanishing positive measure is unresolved.

<a id="average"></a>
## The ordinary mean of transport for Salem powers

Fix \(0<u<v\), a prime \(p\), and a real \(K_0\ge1\).
For a monic reciprocal seed as above with \(\varepsilon/b_0\le K_0\), write \(m=\lfloor K_0\rfloor\), \(I=\{a\ge1:u<a\varepsilon<v\}\), \(N=|I|\), and \(Z_a=\min(H_a,W_a)\), using the actual quantities at exponent \(a\).
After deleting any \(r<N\) indices from \(I\), with remaining set \(I'\),
\[
 \frac1N\sum_{a\in I'} Z_a\,(\log(2+Z_a))^{m-1}
       \ \gg_{p,u,v,K_0}\ \log\log\!\left(\frac{N}{r+1}\right)
                                                                  \tag{3}
\]
whenever \(N/(r+1)\) is sufficiently large in the fixed parameters.
For Salem seeds \(K_0=1\), so the left side is the ordinary mean of \(Z_a\) over the retained powers with denominator \(N\).
The same conclusion holds for any fixed \(K_0<2\) in the stated range.
In particular deletion of any \(o(N)\) exponents still leaves divergent means on a putative sequence with \(\varepsilon\to0\).

For \(v_p(a)=j\) sufficiently large, the [short-block estimate](Yin_C_G0917_v3.md#house) gives \(Z_a\gg_{p,u,v,K_0}p^j/(j+1)^m\), since \(b\ge u/K_0\).
Consequently each summand at this valuation is at least a fixed positive constant times \(p^j/(j+1)\).
Each interval of \(N\) consecutive exponents contains at least \((1-1/p)N/p^j-2\) of exact valuation \(j\), by subtracting the counts of two sets of multiples.
For \(p^j\le N/(8(r+1))\) at least \(N/(4p^j)\) of those indices survive.
Summing the lower bounds on the disjoint sets over these \(j\) gives (3) by the harmonic sum.
The [earlier divisor count for exponentiated resultants](Yin_C_G0911_v3.md#critical-window) also allows arbitrary deletions.
Here the averaged quantities are the logarithmic pencil integral and the total geometric displacement.

## Assessment history

### Decision transport-window-alternative

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:35 |
| status | proved |
| reason | The quantitative short power-sum bound and the count at each valuation give the diffuse-house alternative and the divergence of the indicated window averages. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Growing measure-to-house ratios](#variable) | Growing measure-to-house ratios. |
| argument | [Alternative at selected powers](#alternative) | Alternative at selected powers. |
| argument | [Window means with deleted exponents](#average) | Window means with deleted exponents. |
| dependency | [Trace lattice and single-frequency bounds](Yin_C_G0917_v3.md#trace) | Trace lattice and single-frequency bounds. |
| dependency | [Radial tail and bounded-ratio short block](Yin_C_G0917_v3.md#house) | Radial tail and bounded-ratio short block. |
| dependency | [Power selection in a fixed interval](Yin_C_G0917_v3.md#interval) | Power selection in a fixed interval. |
| dependency | [Quantitative Turán theorem](../audits/literature/MV25/Yin_U001.md#mv25-u001) | Quantitative Turán theorem. |
| review | [Independent review](../audits/reviews/Yin_R_G1159_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-transport-window-alternative)
