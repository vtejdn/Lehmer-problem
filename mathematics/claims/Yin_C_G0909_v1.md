---
author: Yin
---
# A finite signed trace test for the Frobenius resultant

<a id="finite-band"></a>
## Mixed moments through a specified frequency

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit, \(d=\deg P\), \(m=\log M(P)\), and \(p\) a prime.
For each conjugate \(\alpha_i\) reflect its modulus into the closed unit disk while retaining its phase:
\[
 u_i=\frac{\alpha_i}{\max(1,|\alpha_i|)^2},\qquad b_j=\sum_i u_i^j .
\]
For an integer \(N\ge2\) use the positive weights
\[
 w_{k,N}=\int_0^1\frac{r^{k-1}-r^{2N-k-1}}{(1+r^N)^2}\,dr
 \qquad(1\le k<N).
\]
Every weight is strictly less than \(1/k\).
Define the finite signed sum \(T_{p,N}=d^{-1}\sum_{k=1}^{N-1}w_{k,N}\Re(b_{pk}\overline{b_k})\).
Then
\[
                 (p+1)m\ \ge\ \log p-\frac{d\log 2}{N}+T_{p,N}.       \tag{1}
\]
In particular a sequence with \(m\to0\) must have
\[
 \limsup T_{2,\,2d}\ \le\ -\tfrac12\log 2.                              \tag{2}
\]
For real polynomials all the moments \(b_k\) are real.
At sufficiently large degrees on such a sequence some \(1\le k<2d\) has opposite signs at \(k,2k\) and
\[
     -b_k b_{2k}\ \ge\
     \frac{d((\log 2)/2-3m)}{1+\log(2d)}.                               \tag{3}
\]
Indeed (3) follows by bounding the sum of the weights by the harmonic sum.
A uniform improvement over the right side of (2) by \(\varepsilon>0\) in the opposite direction, namely \(\liminf T_{2,2d}\ge-(\log2)/2+\varepsilon\), gives \(\liminf m\ge\varepsilon/3\) on that family.

<a id="majorant"></a>
## An extremal polynomial for the logarithm on the circle

The disk polynomial
\[
 G_N(z)=\frac{\log 2}{N}-\sum_{k=1}^{N-1}w_{k,N}\Re(z^k)
\]
majorizes \(\log|1-z|\) on \(|z|\le1\), with \(\log 0=-\infty\).
Its constant term is the smallest possible circle mean of any trigonometric polynomial of degree at most \(N-1\) that majorizes this logarithm.
This is the classical logarithmic majorant of Carneiro and Vaaler; the following computation gives the normalization used in (1). [Carneiro and Vaaler, Some extremal functions in Fourier analysis, II](https://arxiv.org/abs/0809.4050)

For \(0<r<1\) put \(P_r(t)=(1-r^2)/|1-re^{it}|^2\).
Its complex Fourier coefficient at \(k\) is \(r^{|k|}\).
Set
\[
 Q_{r,N}(t)=P_r(t)\left(1-\frac{2r^N(1+\cos Nt)}{(1+r^N)^2}\right).
\]
This is bounded above by \(P_r\), with equality wherever \(e^{iNt}=-1\).
Multiplying the Fourier series gives coefficient \((1-r^N)/(1+r^N)\) at zero, \((r^k-r^{2N-k})/(1+r^N)^2\) at \(k\) and \(-k\) for \(0<k<N\), and zero at every other frequency.
For \(e^{it}\ne1\), integration of the logarithmic derivative in \(r\) gives
\[
 \log|1-e^{it}|=\frac12\int_0^1(1-P_r(t))\,\frac{dr}{r}.
\]
Replacing \(P_r\) by \(Q_{r,N}\) therefore gives the claimed upper bound on the circle.
The constant integrates to \((\log2)/N\) and the remaining coefficients give the stated weights.
Equality holds at the \(N\) roots of \(z^N=-1\).
Their uniform average integrates every trigonometric polynomial of degree at most \(N-1\) exactly, and the product of \(|1-z|\) on these nodes is two.
This proves optimality of the mean.
The harmonic extension of the circle inequality proves it in the open disk: \(\log|1-z|\) is harmonic there with its integrable logarithmic boundary values, as is also seen from its power series.

<a id="transfer"></a>
## From the majorant to an integral lower bound

Write \(u(z)=z/\max(1,|z|)^2\).
For \(z,w\ne0\) the normalized distance satisfies
\[
 \delta(z,w)=\frac{|z-w|}{\max(1,|z|)\max(1,|w|)}
        \le |1-u(z)\overline{u(w)}|.
\]
When the moduli lie on opposite sides of one there is equality.
When they lie on the same side, \(\delta=|u(z)-u(w)|\) and the inequality follows from
\(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\).
Since \(u(z^p)=u(z)^p\), summing \(G_N(u_i^p\overline{u_j})\) over ordered pairs factors each Fourier term into the two actual moments.
The left sum of \(\log\delta(\alpha_i^p,\alpha_j)\) equals \(\log|D_p|-(p+1)dm\), with \(D_p=\prod_iP(\alpha_i^p)\).
The nonzero integer \(D_p\) is divisible by \(p^d\).
Together these facts give (1), with all powered multiplicities.
The weights specify a finite sum and introduce no infinite-frequency remainder.

<a id="threshold"></a>
## The bandwidth and the arithmetic traces

For \(p=2\), the degree threshold in (1) is visible on an irreducible torsion control.
Take \(P=X^d+1\), \(d=2^r\), \(r\ge1\).
Here \(D_2=2^d\), \(m=0\), and each ratio \(\alpha_i^2/\alpha_j\) is a root of \(z^d=-1\).
Although this is outside the nontorsion domain, every step in (1) is valid directly on this particular input.
For \(N=d\) all the moments \(b_k\) with \(1\le k<N\) vanish and (1) is exact.
For every odd \(l\ge1\), \(N=ld\) also gives equality, because every such ratio lies on a node of \(G_N\).
Thus \(T_{2,ld}=-(1-1/l)\log2\) exactly on this control.
An integer-trace restriction on nontorsion inputs would have to distinguish them from these saturated examples.

The sums in (1) are moments of the reflected conjugates.
For the ordinary integer traces \(s_k=\sum_i\alpha_i^k\) the exact conversion is
\[
 b_k=s_k-\sum_{|\alpha_i|>1}
        2\sinh(k\log|\alpha_i|)\,e^{ik\arg\alpha_i}.
\]
For a positive Salem number with exterior root \(e^m\) the sum being subtracted is \(2\sinh(km)\).
At frequencies proportional to \(d\), small total \(m\) alone supplies no uniform small bound through this formula.
Establishing a lower bound on the signed correlation in (2) for arbitrary strict records remains open.

## Inputs

[The full prime resultant](Yin_C_G0217_v2.md#statement) gives the arithmetic divisibility and noncoincidence.
[Damped-root localization](Yin_C_G0004_v1.md#growing-band-resultant-localization) controls a growing low-frequency range and identifies a remaining Abel tail under its coefficient-size assumptions.
[The cutoff count](Yin_C_G0905_v1.md#certificate) gives the real-space threshold on the same ordered pairs.
Formula (1) gives a trigonometric upper estimate on these pairs with a chosen finite bandwidth, valid also without coefficient-size or radial-separation assumptions.

## Assessment history

### Decision finite-signed-band

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:17 |
| status | proved |
| reason | The order and normalization of the logarithmic majorant and each arithmetic transfer were independently checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [finite band](#finite-band) | Exact hypotheses and conclusion. |
| argument | [majorant](#majorant) | Derivation at this section. |
| argument | [transfer](#transfer) | Derivation at this section. |
| argument | [threshold](#threshold) | Derivation at this section. |
| dependency | [Integral resultant with full multiplicities](Yin_C_G0217_v2.md#statement) | Integral resultant with full multiplicities. |
| review | [Independent examination](../audits/reviews/Yin_R_G1122_v1.md#finding) | The fixed statements and arguments at the stated scope. |

## Current assessment

[Selected decision](#decision-finite-signed-band)
