---
author: Yin
---

# The full Frobenius resultant and its contribution from primes beyond a prescribed cutoff

<a id="eliminant-limit"></a>
## Mixed resultants on the original Salem inputs

Set \(f=X^3-X-1,\ g=1-X^2-X^3\) and, for \(n\equiv8\bmod60,\ n\ge8\), put \(T_n=X^n f-g,\ P_n=T_n/(X-1),\ d=n+2\).
The [Salem progression](Yin_C_G0905_v2.md#family) gives the monic irreducible \(P_n\) with unique exterior root \(\beta_n>1\) and \(m(P_n)\to\log\theta\), where \(f(\theta)=0\), \(\theta>1\), and \(m\) denotes logarithmic Mahler measure.
For integer \(k\ge2\) define
\[
 E_k(X)=g(X)^k f(X^k)-f(X)^k g(X^k).
\]
For a prime \(p\), write \(R_{p,n}=\left|\prod_{P_n(z)=0}P_n(z^p)\right|>0\).
Given any finite set \(\mathcal P\) of primes and any multiple \(M\) of \(60\), there is one increasing sequence \(n\equiv8\bmod M\) tending to infinity such that, simultaneously for \(p\in\mathcal P\),
\[
                 \frac{\log R_{p,n}}{d}\ \longrightarrow\ m(E_p).         \tag{1}
\]
The growth of these limiting constants satisfies
\[
                   \lim_{k\to\infty}\frac{m(E_k)}{k}=\log\theta .        \tag{2}
\]

<a id="resultant-evaluation"></a>
## Controlling the roots on and off the circle

For each root \(z\) of \(P_n\), one has \(z^n=g(z)/f(z)\).
The [unit norm of \(f(z)\)](Yin_C_G0905_v2.md#signed-resultant) and substitution into \(P_n(z^p)\) therefore give
\[
 R_{p,n}=
        \frac{|\operatorname{Res}(P_n,E_p)|}
             {\left|\prod_{P_n(z)=0}(z^p-1)\right|}.                    \tag{3}
\]
No root of \(P_n\) is torsion, and powering by \(p>1\) cannot send one conjugate to another since it increases the positive absolute height.
The denominator equals \(\prod_{\omega^p=1}|P_n(\omega)|\).
Impose \(n\equiv8\bmod p\) for the finitely many \(p\) in (1).
For \(\omega\ne1\) the corresponding factor equals \(|P_8(\omega)|>0\), while \(|P_n(1)|=n-7\).
Hence the logarithm of the denominator divided by \(d\) tends to zero.

The polynomial \(E_k\) is nonzero because the coefficient at \(X\) has absolute value \(k\).
If \(\rho\) is a root of \(E_k\) exterior to the unit circle, \(f(\rho)\ne0\).
Indeed \(f,g\) are coprime and \(f(\rho)=0\) would therefore give \(f(\rho^k)=0\).
The roots of the irreducible \(f\) are nontorsion, so the absolute heights preclude this.
For an interior root \(\rho\), the same argument using the reciprocal irreducible \(g\) gives \(g(\rho)\ne0\).
It follows from the expression for \(P_n\) that
\[
 \frac1d\log|P_n(\rho)|\longrightarrow \log^+|\rho|
                        \qquad (|\rho|\ne1).
\]

Consider all roots \(\rho\ne1\) of the finitely many \(E_p\) on the circle.
None is a root of \(P_8\).
Otherwise \(f(\rho)\ne0\) and \(\rho^8=g(\rho)/f(\rho)\) would give \(T_8(\rho^p)=0\).
The equality \(\rho^p=1\) would make \(\rho\) torsion, and \(P_8(\rho^p)=0\) would give two conjugates of different positive absolute heights.
Enlarge \(M\) to include the congruences \(n\equiv8\bmod p\).
There is a sequence of unbounded integers \(b>0\) for which \((\rho^M)^b\to1\) simultaneously on this finite list.
Indeed in the compact product of circles take a convergent subsequence of the positive powers with successive exponent gaps tending to infinity, and take those gaps for \(b\).
For \(n=8+bM\), one has \(P_n(\rho)\to P_8(\rho)\ne0\).
A root \(\rho=1\) of any multiplicity contributes only that multiplicity times \(\log(n-7)\) to the logarithm of the resultant.
Writing \(c_p\) for the leading coefficient of \(E_p\), the identity
\[
 |\operatorname{Res}(P_n,E_p)|=|c_p|^d\prod_{E_p(\rho)=0}|P_n(\rho)|
\]
with multiplicities now gives (1) by the product formula for Mahler measure.
The selection works inside every prescribed progression of the indicated form.

<a id="large-power-cost"></a>
## The measure of the eliminant at large \(k\)

On the unit circle \(|g(z)|=|f(z)|\), so
\[
 |E_k(z)|\le 2|f(z)|^k|f(z^k)|,\qquad
 m(E_k)\le (k+1)m(f)+\log2.
\]
For the opposite estimate fix a closed annulus contained in \(0<|z|<1\).
Off the zero set of \(|f(z)|^2-|g(z)|^2\), which has planar area zero because \(f/g\) is nonconstant, one has pointwise
\[
 \frac1k\log|E_k(z)|\ \longrightarrow\
           \max\{\log|f(z)|,\log|g(z)|\}.                              \tag{4}
\]
Indeed \(f(z^k)\to f(0)=-1\) and \(g(z^k)\to g(0)=1\), while the smaller of the original moduli contributes an exponentially decreasing relative error.
There are no common zeros of \(f,g\).
The positive parts on the left are uniformly bounded on the annulus.
For the negative parts, let \(A\) be any measurable subset of the annulus of area \(s\le\pi\).
The integral polynomial \(E_k\) has degree at most \(6k\) and nonzero leading coefficient of absolute value at least one.
Its linear factors give
\[
 \int_A \frac1k\log^-|E_k(z)|\,dA(z)
 \le 6\sup_w\int_A\log^-|z-w|\,dA(z)
 \le 3s\big(1+\log(\pi/s)\big)
\]
for \(s>0\), where \(\log^- t=\max(0,-\log t)\).
The last inequality follows by integrating \(\min\{s,\pi e^{-2t}\}\) over \(t\ge0\).
Thus (4) holds after taking planar integrals, by uniform integrability.

The circular mean of \(\log|E_k|\) is nondecreasing in the radius, since each root \(\rho\) contributes \(\log\max(r,|\rho|)\) at radius \(r\).
Consequently \(m(E_k)/k\) is at least the normalized area mean on the left of (4).
Taking the lower limit in \(k\), then taking annuli \(1-2\epsilon\le |z|\le1-\epsilon\) with \(\epsilon\downarrow0\), gives at least the circle mean of \(\max(\log|f|,\log|g|)\).
Both polynomials are nonvanishing on the circle, and this last mean is \(m(f)=\log\theta\).
This proves (2) for all integer \(k\ge2\).

<a id="escaping-finite-primes"></a>
## Positive logarithmic contribution beyond the tested primes

By the [finite valuation formula for this Salem family](Yin_C_G0906_v2.md#salem-template), for any finite lists of primes \(p,\ell\) there is a common progression \(n\equiv8\bmod M\) on which
\[
               v_\ell R_{p,n}=v_\ell R_{p,8}+(d-10)\mathbf1_{\ell=p}.   \tag{5}
\]
The full formula there allows any prescribed finite positive exponents as well.
It concerns the valuations of the positive integer in (3), with \(v_\ell(\ell)=1\).
Let \(L_i\to\infty\) be real prime cutoffs, and let \(p_i\le L_i\) be primes tending to infinity, starting at an index where such choices exist.
There is one increasing sequence \(n_i\equiv8\bmod60\), \(d_i=n_i+2\), for which every fixed prime \(p\) satisfies
\[
 \begin{split}
 \frac1{d_i}\log R_{p,n_i}&\longrightarrow m(E_p),\\
 \frac1{d_i}\sum_{\ell>L_i} v_\ell R_{p,n_i}\log\ell
                 &\longrightarrow m(E_p)-\log p ,                       \tag{6}
 \end{split}
\]
and simultaneously
\[
 \frac1{p_i d_i}\sum_{\ell>L_i}v_\ell R_{p_i,n_i}\log\ell
       \ \longrightarrow\ \log\theta,\qquad
 \frac{\sum_{\ell>L_i}v_\ell R_{p_i,n_i}\log\ell}{\log R_{p_i,n_i}}
       \ \longrightarrow\ 1 .                                         \tag{7}
\]

At stage \(i\) apply (5) to all primes \(p\le i\) and to \(p_i\), with all \(\ell\le L_i\).
Use (1) within the resulting progression and take \(n_i>n_{i-1}\) arbitrarily large.
This gives absolute errors at most \(1/i\) in approximating \(\log R_{p,n_i}/d_i\) by \(m(E_p)\) for the whole finite list.
For each listed \(p\le L_i\), the sum of the contributions from \(\ell\le L_i\), divided by \(d_i\), equals
\[
 \left(1-\frac{10}{d_i}\right)\log p+
    \frac1{d_i}\sum_{\ell\le L_i}v_\ell R_{p,8}\log\ell .
\]
Increase \(n_i\) so this differs from \(\log p\) by at most \(1/i\) throughout that list.
The reference norms are fixed positive integers at each stage.
Every fixed \(p\) is eventually in the list and below the cutoff, proving (6).
Equation (2) and \(\log p_i/p_i\to0\) then give (7).
Any prescribed growing list of additional exponents in the finite valuation formula may be retained when choosing the progression.

By (2), every sufficiently large fixed prime has \(m(E_p)-\log p>0\).
Thus the original growing-degree Salem inputs, whose measures approach \(\log\theta\) from below, can have a positive per-degree logarithmic contribution to a fixed Frobenius resultant at primes beyond any prescribed growing cutoff.
For each fixed \(p\), (6) gives a finite limiting normalized logarithm.
The divergence implicit in (7) concerns a changing Frobenius prime and leaves the [fixed-prime window upper bound](Yin_C_G0911_v1.md#window) open.

## Assessment history

### Decision escaping-valuation-mass

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:33 |
| status | proved |
| reason | The fixed-prime limits and the moving-prime diagonal construction have been verified, with the measure limit of the Salem family retained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed-prime Mahler limit](#eliminant-limit) | Fixed-prime Mahler limit. |
| argument | [Evaluation at eliminant roots](#resultant-evaluation) | Evaluation at eliminant roots. |
| argument | [Large-index cost](#large-power-cost) | Large-index cost. |
| argument | [Escaping valuation mass](#escaping-finite-primes) | Escaping valuation mass. |
| dependency | [Seed norm](Yin_C_G0905_v2.md#signed-resultant) | Seed norm. |
| dependency | [Simultaneous finite-place realization](Yin_C_G0906_v2.md#salem-template) | Simultaneous finite-place realization. |
| review | [Independent review](../audits/reviews/Yin_R_G1134_v1.md#global-finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-escaping-valuation-mass)
