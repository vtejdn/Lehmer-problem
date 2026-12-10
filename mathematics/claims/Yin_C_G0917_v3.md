---
author: Yin
---

# A projected trace forced away from zero at a divisible exponent

<a id="trace"></a>
## The difference between an integral trace and its angular projection

Let \(P\) be a monic reciprocal integer polynomial with constant coefficient one and positive logarithmic Mahler measure.
For \(a\ge1\) use the full list \(\beta_i\) of the \(a\)-th powers of its roots, including repetitions.
Put \(F=P_{[a]}\), \(G=P_{[pa]}\), \(J=1+v_p(a)\), \(L=p^J\), and \(\mu=m(F)\), for a fixed prime \(p\).
Write \(\xi_i=\beta_i/|\beta_i|\), \(s_n=\sum_i\xi_i^n\) and \(t_n=\sum_i\beta_i^n\).
For each exterior occurrence write \(\beta_i=e^{b_i}\xi_i\), with \(b_i>0\), and put \(b=\max b_i\), so that \(\mu=\sum b_i\).
The list contains its partners \(1/\overline{\beta_i}=e^{-b_i}\xi_i\) with identical multiplicities.
For \(A(x)=2(\cosh x-1)\) the exact radial correction is
\[
 D_n=t_{pn}-t_n-(s_{pn}-s_n)
     =\sum_{b_i>0}\bigl(A(pnb_i)\xi_i^{pn}-A(nb_i)\xi_i^n\bigr).
\]
All four power sums are real by complex conjugation.
The [coefficient congruence](Yin_C_G0911_v1.md#digits) applied at \(an\) gives \(t_{pn}-t_n\in p^{J+v_p(n)}\mathbb Z\) by taking the coefficient just below the leading term.
Consequently
\[
              |s_{pn}-s_n|\ \ge\ \operatorname{dist}(D_n,L\mathbb Z).
                                                               \tag{1}
\]

Define \(H=\int\log\max(|F(z)|,|G(z)|)\,d\nu(z)\) for probability Haar measure on the unit circle.
Let \(W\) be the minimum **sum** of the circular distances in turns in a matching of the lists \((\xi_i)\) and \((\xi_i^p)\).
For every \(n\ge1\),
\[
       H\ge \frac{|s_{pn}-s_n|}{4n},\qquad
       W\ge \frac{|s_{pn}-s_n|}{2\pi n}.                           \tag{2}
\]
Indeed radial projection of all roots lowers each boundary logarithm almost everywhere, by the [rootwise inequality and unit product](Yin_C_G0917_v2.md#angular).
The two projected logarithms \(f,g\) have mean zero, so \(H\ge\int\max(f,g)=\tfrac12\|g-f\|_1\).
Their difference has \(n\)-th Fourier coefficient of modulus \(|s_{pn}-s_n|/(2n)\) by the circle logarithm's Fourier series.
For the second inequality, the function \(x\mapsto e^{2\pi i n x}\) on angles is \(2\pi n\)-Lipschitz.
Omitting \(r\) specified angles and their powered partners changes the projected trace difference by at most \(2r\).

<a id="periodic"></a>
## Distance from permutations of periodic angles

Let \(V\) be the minimum total displacement from the angle list to a list of the same size carried to itself, with multiplicities, by multiplication by \(p\) on \(\mathbb R/\mathbb Z\).
Then
\[
                        W/(p+1)\le V\le W/(p-1).
\]
In particular all the lower bounds below for \(W\) also apply to \((p+1)V\).
For the upper bound choose a permutation \(\sigma\) attaining \(W\) and let \(e_i\) be a signed shortest representative of \(p\theta_i-\theta_{\sigma i}\), where \(\xi_i=e^{2\pi i\theta_i}\).
The absolutely convergent series \(h_i=\sum_{\ell\ge0}p^{-1-\ell}e_{\sigma^\ell i}\) solves \(p h_i-h_{\sigma i}=e_i\) and satisfies \(\sum_i|h_i|\le W/(p-1)\).
The points \(\theta_i-h_i\) provide the required periodic list.
Each cycle of length \(l\) has angles of denominator dividing \(p^l-1\), so only finitely many periodic lists occur at fixed size.
For the lower bound compose a matching to any periodic list with its powered matching, using the \(p\)-Lipschitz property of the power map and the triangle inequality.

<a id="salem"></a>
## One exterior positive root

Suppose the only exterior occurrence is positive, as for any positive power of a Salem number taken on its full conjugate list.
Fix \(v>0\) and assume \(0<\mu\le v\).
Then for all sufficiently large \(J\) in terms of \(p,v\), the explicit frequency
\[
             n=\left\lfloor\frac{\log(L/2)}{p\mu}\right\rfloor
\]
satisfies
\[
    |s_{pn}-s_n|\ge \tfrac14 e^{-pv}L,\qquad
    \min(H,W)\gg_{p,v}\frac{\mu L}{J}.                              \tag{3}
\]
Here \(D_n=e^{pn\mu}+e^{-pn\mu}-e^{n\mu}-e^{-n\mu}\).
The chosen frequency gives \(e^{-pv}L/2\le e^{pn\mu}\le L/2\).
Hence \(0\le D_n\le L/2\), while \(D_n\ge e^{-pv}L/2-(L/2)^{1/p}-1\).
For large \(J\) this is at least \(e^{-pv}L/4\).
Equations (1) and (2) now give (3).
The radial correction of the two positive real roots uses precisely the same direction on the unit circle.

<a id="block"></a>
## A short block of power sums

For \(s\ge1\) complex numbers \(z_1,\ldots,z_s\) of modulus at most one, with at least one of modulus one, and any integer \(N\ge1\),
\[
       \max_{N\le h<N+s}\left|\sum_{i=1}^s z_i^h\right|
                  \gg_s (N+1)^{-(s-1)}.                            \tag{4}
\]
This weak form of a Turán power-sum inequality has an elementary proof.
Rotate the numbers by a common unit scalar so that \(z_1=1\).
Let \(D=100s\) and consider the \(s\) disjoint annuli of distances to \(1\) given by \((r,Dr]\) with \(r=(100(N+1)D^j)^{-1}\), \(1\le j\le s\).
At most \(s-1\) annuli contain a point, so choose an empty one and put \(I=\{i:|z_i-1|\le r\}\).
For the polynomial
\[
             U(Z)=\prod_{i\notin I}\frac{Z-z_i}{1-z_i}
\]
each factor differs from one by at most \(1/D\) at any \(z_j\) with \(j\in I\).
Thus \(|U(z_j)-1|\le (1+1/D)^s-1<1/20\) there.
Also \(|z_j^N-1|\le Nr\le1/100\), so the real part of \(\sum_i z_i^N U(z_i)\) is at least \(|I|/2\).
The coefficient length of \(U\) is at most \(\prod_{i\notin I}2/|1-z_i|\ll_s (N+1)^{s-1}\).
Expanding \(U\), of degree at most \(s-1\), proves (4).

<a id="house"></a>
## Allowing arbitrary exterior arguments when the house controls the measure

Fix \(K\ge1\) and \(v>0\), and suppose \(0<\mu\le v\) and \(\mu\le Kb\).
Write \(m=\lfloor K\rfloor\).
For all sufficiently large \(J\) depending only on \(p,K,v\), there is a frequency \(1\le n\le J\log p/(pb)\) for which
\[
       |s_{pn}-s_n|\gg_{p,K,v}\frac{L}{J^{m-1}},\qquad
       \min(H,W)\gg_{p,K,v}\frac{b L}{J^m}.                         \tag{5}
\]
The number of exterior roots may be unbounded.
Only the occurrences whose logarithmic radii approach the largest radius enter the short power sum.

Put \(c=(1+K/(m+1))/2<1\).
There are \(1\le s\le m\) exterior occurrences with \(b_i>cb\) since \(\mu\le Kb\) and \(c>K/(m+1)\).
Call this list \(I\).
Let \(k=\max(1,\lfloor1/b\rfloor)\), so \(1/2\le kb\le\max(1,v)\), and put
\[
           N=\left\lfloor\frac{\log(L/(4K))}{pkb}\right\rfloor-m.
\]
For large \(J\) this integer is positive and comparable to \(J\), uniformly in the given parameters.
Apply (4) to \(z_i=e^{pk(b_i-b)}\xi_i^{pk}\) for \(i\in I\).
The list includes at least one point of modulus one.
For the resulting \(N\le h<N+s\), put \(n=kh\) and \(x=pnb\).
Then \(e^x\le L/(4K)\) and \(e^x\gg_{p,K,v} L\), since \(h\) is within \(m+1\) of \(\log(L/(4K))/(pkb)\).
Hence
\[
       \left|\sum_{i\in I}e^{pnb_i}\xi_i^{pn}\right|
                  \gg_{p,K,v} L/J^{m-1}.
\]

For \(y\ge0\), the power series gives \(A(y)\le p^{-2}A(py)\), and convexity gives \(A(ty)\le t A(y)\) for \(0\le t\le1\).
The total \(\sum_i A(pnb_i)\) over exterior occurrences is at most \(K A(x)\).
The part on \(i\notin I\) is at most \((K/c)A(cx)\), by bounding \(A(pnb_i)\le(b_i/(cb))A(cx)\).
Restoring the terms of \(D_n\) thus changes the last displayed sum by at most
\[
       2s+(K/c)A(cx)+K A(x/p)\ll_K 1+L^c+L^{1/p}.
\]
Here \(|A(y)-e^y|\le2\) for the \(s\) retained occurrences.
The error is \(o_{p,K,v}(L/J^{m-1})\).
Also \(|D_n|\le (1+p^{-2})K A(x)\le L/2\), using \(A(x)\le e^x\).
As \(D_n\) is real, (1) proves the first assertion of (5), and (2) proves the second.

<a id="interval"></a>
## Consequences for a putative sequence with measures tending to zero

Fix \(0<u<v\), and let the seed measure be \(\varepsilon=m(P)>0\).
For sufficiently small \(\varepsilon\) take \(B=p^{\lfloor\log_p((v-u)/(2\varepsilon))\rfloor}\) and \(a=B(\lfloor u/(B\varepsilon)\rfloor+1)\).
Then \(u<a\varepsilon<v\), \(p^{J}\asymp_{p,u,v}1/\varepsilon\), and \(J\asymp_{p,u,v}\log(1/\varepsilon)\).
Indeed \(B\mid a\), \(B\asymp_{p,u,v}1/\varepsilon\), and \(a<v/\varepsilon\).
The ratio of the measure to the logarithm of the house is invariant on full power lists.
For a sequence of Salem seeds with \(\varepsilon\to0\), (3) therefore forces
\[
       \min(H,W)\gg_{p,u,v}
                       \frac1{\varepsilon\log(1/\varepsilon)} .
\]
For any sequence of reciprocal seeds satisfying \(m(P)\le K\log\max|\alpha_i|\) for a fixed \(K\), (5) forces
\[
       \min(H,W)\gg_{p,K,u,v}
                       \frac{1}{\varepsilon(\log(1/\varepsilon))^{\lfloor K\rfloor}}
\]
at these same exponents.
Both bounds use unnormalized sums or logarithmic potentials on the powered conjugates.
A contradicting upper bound at these exponents would exclude the corresponding sequence.
The logarithmic loss depends on the measure-to-log-house ratio, and neither bound supplies the requisite upper estimate.

## Assessment history

### Decision projected-power-trace

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:31 |
| status | proved |
| reason | The trace congruence and a short block of projected power sums give the stated bounds for the pencil and angular transport. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Radial trace difference](#trace) | Radial trace difference. |
| argument | [Matching to periodic angles](#periodic) | Matching to periodic angles. |
| argument | [One positive exterior root](#salem) | One positive exterior root. |
| argument | [Short block of power sums](#block) | Short block of power sums. |
| argument | [Bounded measure-to-house ratio](#house) | Bounded measure-to-house ratio. |
| argument | [Selected powers in a positive interval](#interval) | Selected powers in a positive interval. |
| dependency | [Congruence at each power](Yin_C_G0911_v1.md#digits) | Congruence at each power. |
| dependency | [Boundary radial projection](Yin_C_G0917_v2.md#angular) | Boundary radial projection. |
| review | [Independent review](../audits/reviews/Yin_R_G1154_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-projected-power-trace)
