---
author: Yin
---

# The noncyclotomic degrees of both inputs to a type IV Salem representation

<a id="degree"></a>
## A necessary degree and radius bound for each input

Let \(P,Q\) be any monic type IV witness in [McKee and Smyth's Theorem 7.3](../audits/literature/MS12b/Yin_U002.md#ms12b-u002), with Salem output \(\tau\), and put \(\mu=\log\tau\).
For each \(J\in\{P,Q\}\), let \(r>1\) be its exterior root, \(H\) the monic minimal polynomial of \(r\), and \(k=\deg H\).
For all sufficiently small \(\mu>0\), both inputs separately satisfy, with absolute constants,
\[
          k\left(1+\frac{\log r}{\log(1/\mu)}\right)\gg \mu^{-2},
          \qquad k\gg\mu^{-1}\log(1/\mu).
          \tag{1}
\]
In particular, for each fixed \(b>0\), an input with \(r\le\mu^{-b}\) has \(k\gg_b\mu^{-2}\).
The degrees here count only the irreducible exterior factors, even when the input or output has arbitrarily many cyclotomic roots.
The [earlier type restriction](Yin_C_G0901_v575.md#radii) bounds each input radius away from one, and the [endpoint obstruction](Yin_C_G0904_v189.md#endpoint) constrains values and poles at one.
Estimate (1) constrains the noncyclotomic degree of each polynomial in every witness of a small output.

<a id="core-moments"></a>
## Transferring the integer Euler constraints to one input factor

Take the monic output \(F=2(z-1)P-(z+1)Q\).
Its only exterior root is \(\tau\), with multiplicity one by the [exterior simplicity calculation](Yin_C_G0904_v189.md#poles).
For either input write \(J=C H\).
Every irreducible factor different from \(H\) is cyclotomic by Kronecker's theorem, since \(J\) is monic with unit constant and has a single simple exterior root.
Thus \(H\) contains \(r,r^{-1}\) and \(k-2\) circle roots.
Put \(s_j=\sum_{H(z)=0,\,|z|=1}z^j\), and let \(\delta_j\) be the full circle-root sum of \(F\) minus that of \(J\) at exponent \(j\), counting multiplicities.
The [semicircle pairing](Yin_C_G0901_v575.md#circle) and the [signed circle energy estimate](Yin_C_G0901_v574.md#gaps) give
\[
                         \sum_{j\ge1}|\delta_j/j|^2\ll1.
                         \tag{2}
\]
The full root sums of \(F\) minus those of \(C\) are exactly \(e^{j\mu}+e^{-j\mu}+s_j+\delta_j\).
For a sequence \(v\), write \(U_n(v)=n^{-1}\sum_{j\mid n}\mu_{\rm M}(n/j)v_j\), with the Möbius function \(\mu_{\rm M}\).
Applied to the full root sums of any monic integer polynomial, \(U_n\) is integral by the [formal Euler product](Yin_C_G0904_v176.md#integrality) of its constant-one reversal.
In particular \(U_n(e^{j\mu}+e^{-j\mu})+U_n(s)+U_n(\delta)\) is an integer.

Let \(T>1/\mu\) be the larger solution of \(e^{\mu T}/T=1/2\), and take \(I=\{n\in\mathbb N:|n-T|\le1/(10\mu)\}\), \(L=|I|\).
Then \(\mu T=\log(T/2)\), \(T\asymp\mu^{-1}\log(1/\mu)\), and \(L\asymp T/\log T\).
The [exterior Euler estimate](Yin_C_G0904_v176.md#crossing) gives \(1/3\le U_n(e^{j\mu}+e^{-j\mu})\le2/3\) throughout \(I\).
The [short-interval divisor operator](Yin_C_G0904_v176.md#operator) applied to \(\delta_j/j\) gives \(\sum_{n\in I}|U_n(\delta)|^2\ll1\) by (2).
Consequently
\[
                 |U_n(s)|\ge 1/4
                 \quad\text{for all but }O(1)\text{ members of }I.
                 \tag{3}
\]
The exceptional set can be taken common to both inputs by taking the union.
For a prime \(p\in I\) this says \(|s_p-s_1|\ge p/4\).
The [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with error \(O(T/\log^4 T)\) gives \(\asymp T/\log^2 T\) primes in \(I\), by subtracting the two endpoint estimates.
Since \(|s_j|\le k-2\), a single nonexceptional prime proves the second inequality of (1).

<a id="weighted"></a>
## A lower bound for the energy of the compact conjugates

Let \(d(n)\) count the positive divisors of \(n\), and let \(\sigma_1(n)\) be their sum.
There is a subset \(I'\subset I\) with \(|I'|\gg L\) on which (3) holds and both \(d(n)\ll \log T\) and \(\sigma_1(n)\ll T\).
Indeed, pairing divisors at \(\sqrt n\) gives \(\sum_{n\in I}d(n)\le2\sum_{j\le\sqrt{2T}}(L/j+1)\ll L\log T\).
Also \(\sum_{n\in I}\sigma_1(n)/n\le\sum_{j\le2T}(L/j+1)/j\ll L\).
Select sufficiently large absolute thresholds in these two mean bounds and delete the exceptions in (3).

On rows \(n\in I'\) put \(V_{nj}=\mu_{\rm M}(n/j)\sqrt j/n\) if \(j\mid n\), and zero otherwise, with columns \(1\le j\le2T\).
Since \(n,m\asymp T\), the absolute row sums of \(VV^*\) satisfy
\[
 \sum_{m\in I'}|(VV^*)_{nm}|
 \ll T^{-2}\sum_{j\mid n}j\,\#\{m\in I:j\mid m\}
 \le T^{-2}\bigl(Ld(n)+\sigma_1(n)\bigr)\ll1/T .
\]
The symmetric Gram matrix thus has operator norm \(O(1/T)\).
Applying \(V\) to \((s_j/\sqrt j)_{j\le2T}\) gives the vector of \(U_n(s)\), and (3) yields
\[
                     \sum_{j\le2T}\frac{|s_j|^2}{j}
                         \gg T L\gg \mu^{-2}\log(1/\mu).
                         \tag{4}
\]

<a id="upper"></a>
## Discriminant upper bound for one irreducible input

Write \(Z\) for the \(k-2\) circle roots of \(H\), and set \(D=\max(k,2T)\), \(\rho=e^{-1/D}\).
The [radial discriminant estimate](Yin_C_G0901_v320.md#center) can be used directly on these circle roots as follows.
Expanding \(-\log|1-\rho z\bar w|\) over all ordered pairs \(z,w\in Z\) sums to \(\sum_{j\ge1}\rho^j |s_j|^2/j\).
The diagonal terms contribute \(O(k\log D)\).
For \(z\ne w\) the identity \(|1-\rho z\bar w|^2=(1-\rho)^2+\rho|z-w|^2\) bounds the sum of these terms above by \(-\sum_{z\ne w}\log|z-w|+O(k^2/D)\).
The absolute discriminant of the integral irreducible \(H\) is at least one.
Its factors outside the circle-circle product are
\[
               |r-r^{-1}|^2\prod_{z\in Z}|r-z|^2|r^{-1}-z|^2
                    \le r^2[4(r+1)^2]^{k-2}.
\]
Consequently the negative log of the circle-circle product is at most a constant times \(k(1+\log r)\).
As \(D\ge k,2T\), the smoothing loss is \(O(k)\) and \(\rho^j\ge e^{-1}\) for \(j\le2T\).
Combining the upper bound with (4) proves
\[
            k\bigl(\log\max(k,2T)+1+\log r\bigr)
                     \gg \mu^{-2}\log(1/\mu).
\]
If \(k\ge\mu^{-2}\) the first assertion of (1) holds directly.
Otherwise \(\log\max(k,2T)\ll\log(1/\mu)\), which proves it as well.
These necessary conditions permit arbitrarily large input degrees or radii and leave the existence of a shrinking Salem sequence open.

## Assessment history

### Decision type-iv-input-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:41 |
| status | proved |
| reason | Independent review confirms both lower bounds separately for the irreducible exterior factor of each input, including the compact-root energy and smoothing losses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Noncyclotomic degree and radius of either input](#degree) | Noncyclotomic degree and radius of either input. |
| argument | [Transfer to the compact conjugates](#core-moments) | Transfer to the compact conjugates. |
| argument | [Short-interval lower energy estimate](#weighted) | Short-interval lower energy estimate. |
| argument | [Discriminant upper energy estimate](#upper) | Discriminant upper energy estimate. |
| support | [Type IV representation](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Type IV representation. |
| dependency | [Exterior simplicity](Yin_C_G0904_v189.md#poles) | Exterior simplicity. |
| dependency | [Two semicircle pairings](Yin_C_G0901_v575.md#circle) | Two semicircle pairings. |
| dependency | [Signed circle energy](Yin_C_G0901_v574.md#gaps) | Signed circle energy. |
| dependency | [Integral Euler transform](Yin_C_G0904_v176.md#integrality) | Integral Euler transform. |
| dependency | [Exterior crossing interval](Yin_C_G0904_v176.md#crossing) | Exterior crossing interval. |
| dependency | [Divisor operator on that interval](Yin_C_G0904_v176.md#operator) | Divisor operator on that interval. |
| support | [Prime count at the two endpoints](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | The modulus-one prime estimate at the two endpoints. |
| dependency | [Radial discriminant estimate](Yin_C_G0901_v320.md#center) | Radial discriminant estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1147_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-type-iv-input-degrees)
