---
author: Yin
---

# Matching the product inequalities with small individual Fourier coefficients

<a id="statement"></a>
## A density for sampling several points per cell

On 29 December 2026 UTC I investigated [the simultaneous tests on one list](../strategies/Yin_S_G0060.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I adapt the [prescribed correlations](Yin_C_G0910_v13.md#statement) in two respects.
The frequencies carrying the quadratic terms will be more numerous, so that each individual moment is small even when testing three or more coordinates.
For the linear inequalities the allowed cost of replacing an integral by a list will grow with the number of points sampled in each cell.

Fix \(0<s<1\), \(B\ge1\) and \(C\ge1\).
Let \(n\) tend to infinity, let \(1\le l\le C\log n\) be integral, and set
\[
             D=2nl,\qquad N=\lfloor n^{4/5}\rfloor .
\]
Use the [circle integrals](Yin_C_G0910_v13.md#notation) in turns, with \(\mu_{\rm ar}\) for the Möbius function.
We construct an even probability density
\[
      w(t)=1+\frac2D\sum_{j\ge1}\beta_j\cos(2\pi jt),
      \qquad \beta_j=z_j+\gamma_j,\qquad \|w-1\|_\infty=o(1).
\]
All coefficients are real and for a fixed \(B_0\ge2\) we have
\[
 \operatorname{supp}z\subset[N,B_0N],\qquad \sum_j z_j^2\ll DN,\qquad
 \max_j|\beta_j|\ll\sqrt D\log n,\qquad
 \operatorname{supp}\gamma\subset[1,(\log n)^{100}],\qquad
 \sum_j|\gamma_j|\le D n^{-19/20}.                                      \tag{1}
\]
In particular this is a density allowed in the [sampling estimates](Yin_C_G0984_v1.md#statement) after conversion to radians, with \(A_j=z_j\sqrt{2n}/D\) and \(c_j=\gamma_j/D\).

For all positive integers \(a,b,m\), write \(M=\max(a,b)\).
One can achieve simultaneously
\[
 \begin{aligned}
 P_w[m]&\ge(\log n)^2m^{7/10}-(s/32)\varphi(m), \\
 G_w(a,b;m)&\ge 2(B+\log(2Mm))-(s/8)M\varphi(m)
                                    &&(a\ne b\ \text{or}\ m>1),\\
 |G_w(1,1;1)|&\ll1 .
 \end{aligned}                                                          \tag{2}
\]
The constants and thresholds may depend on \(s,B,C\).
The second bound imposes no sign condition on the interaction of a density with itself at equal powers without rotation.

<a id="linear"></a>
## Linear inequalities

For sequences and arrays use the [Fourier identities and divisor estimates](Yin_C_G0910_v13.md#identities)
\[
 \begin{split}
 \Delta_m H&=\sum_{v\mid m}\mu_{\rm ar}(m/v)H(v),\\
 P_w[m]&=\Delta_m\left(v\mapsto-\sum_{k\ge1}\beta_{vk}/k\right),\\
 G_w(a,b;m)&=-\Delta_m\left(v\mapsto T'_{av,bv}\right),
   \qquad T'_{ij}=D^{-1}\sum_{k\ge1}\beta_{ik}\beta_{jk}/k,\qquad
 \tau(m)\ll_\eta m^\eta,\quad\varphi(m)\ge m/\tau(m).
 \end{split}                                                            \tag{3}
\]
Here \(\eta>0\) is arbitrary and \(\tau\) counts positive divisors.

Put \(H=\lfloor(\log n)^{100}\rfloor\) and define
\[
  F(v)=(\log n)^3 v^{3/4}\mathbf1_{v\le H},
  \qquad
  \gamma_j=-\sum_{k\ge1}\frac{\mu_{\rm ar}(k)}k F(jk).
\]
Thus \(-\sum_{k\ge1}\gamma_{vk}/k=F(v)\) by finite Möbius inversion.
The height and length of this list grow at most as fixed powers of \(\log n\), giving the two claims about \(\gamma\) in (1).
For \(m\le H\) we have
\[
      \Delta_m F=(\log n)^3 m^{3/4}\prod_{p\mid m}(1-p^{-3/4})
                 \gg (\log n)^3 m^{7/10}
\]
by bounding each factor below by \(p^{-1/20}\) for all sufficiently large primes.
For \(m>H\) both \(|\Delta_m F|\) and \((\log n)^2m^{7/10}\) are \(o(\varphi(m))\) uniformly, by \(|\Delta_m F|\le(\log n)^3m^{3/4}\tau(m)\) and (3).
We will arrange for \(z\) to make no contribution to \(P_w[m]\) below \(N\), with a negligible contribution for \(m\ge N\).

<a id="quadratic"></a>
## Many prime pairs for each vector

Apply the [finite matrix construction](Yin_C_G0910_v13.md#matrix) with the present \(s,B\), setting the additional fixed ranges there to one.
It supplies a fixed real positive definite matrix \(S\) indexed by the divisors of a fixed integer \(W\), extended by zeros, with
\[
 T_{ij}=\sum_{k\ge1} S_{ik,jk}/k,\qquad
  -\Delta_m(v\mapsto T_{av,bv})
       \ge 2(B+\log(2Mm))-(s/16)M\varphi(m)
                        \quad(a\ne b\ \text{or}\ m>1).
\]
Indeed through the cutoff in (6) there the lower bound is at least the constant \(C_0\) used in that construction.
Beyond the cutoff, \(2(B+\log(2Mm))\le(s/32)M\varphi(m)\), and the possible negative contribution is bounded in absolute value by the same right side.

Write \(S=\sum_j v_jv_j^{\mathsf T}\) using finitely many real column vectors.
As in the [realization by prime pairs](Yin_C_G0910_v13.md#realization), take for each vector
\[
                        T_*=\left\lfloor N/(\log n)^2\right\rfloor
\]
pairs \(p,p'\) of primes in \((N,QN]\), with all primes distinct over all vectors.
This is possible by [the prime interval estimate](Yin_C_G0219_v9.md#selection) with an absolute \(Q>1\).
For each pair for \(v_j\) choose a single sign \(\varepsilon\) and set
\[
 z_{ip}=\varepsilon\sqrt{D/T_*}(v_j)_i\,p/\sqrt{p+p'},\qquad
 z_{ip'}=-\varepsilon\sqrt{D/T_*}(v_j)_i\,p'/\sqrt{p+p'}\qquad(i\mid W)
\]
with other entries zero.
There is no overlap since each frequency used has just one prime divisor larger than \(W\) for large \(n\).
The support is as required with \(B_0=\max(2,QW)\), every entry has size \(O(\sqrt D\log n)\), and \(\sum z_k^2\ll T_*D N/T_*\ll DN\).

Take \(1\le u,v<N\).
The contribution \(\sum_{k\ge1}z_{uk}/k\) is zero since \(u\mid ip\) is equivalent to \(u\mid i\) and each pair cancels.
When \(m\ge N\), the total contribution to \(P_w[m]\) has absolute value \(O(\sqrt D(\log n)^2\tau(m))=o(\varphi(m))\) uniformly by (1) and (3).
This proves the first inequality of (2).

If \(z_{uk}\ne0\), its prime larger than \(W\) divides \(k\), so \(\gamma_{vk}=0\).
The two large primes must be the same if \(z_{uk}z_{vk}\ne0\).
Writing \(k=tp\) then forces \(ut,vt\mid W\) and gives
\[
  \sum_{k\ge1}\frac{z_{uk}z_{vk}}{Dk}
  =\sum_{t\ge1}\frac1t\sum_j (v_j)_{ut}(v_j)_{vt}
  = T_{uv}
\]
with zero extension, since each prime pair contributes \(1/T_*\) of the corresponding vector product at \(t\).
Thus \(T'_{uv}=T_{uv}+O(n^{-9/10})\) for these indices, since [the linear estimate](#linear) bounds the length and maximum by powers of the logarithm for the remaining \(\gamma\) terms.
For \(Mm<N\) this suffices in (3) since \(n^{-9/10}\tau(m)=o(1)\).
For \(Mm\ge N\) use \(|T'_{uv}|\ll(\log n)^3\) for all \(u,v\) from the support and maximum in (1).
Both \((\log n)^3\tau(m)\) and \(B+\log(2Mm)\) are then \(o(M\varphi(m))\) uniformly.
This proves the remaining inequalities of (2) for every choice of signs.

<a id="density"></a>
## Choosing the signs

Use independent fair signs and the [mesh argument](Yin_C_G0910_v13.md#signs).
At each \(t\), \(\sum_k z_k\cos(2\pi kt)\) is a signed sum with squared coefficients adding to \(O(DN)\), by Cauchy–Schwarz over the bounded number of frequencies per pair.
The elementary estimate from \(\cosh u\le\exp(u^2/2)\) bounds its absolute tail at \(y\) by \(2\exp(-c y^2/(DN))\) with \(c>0\) depending only on the fixed data.
A union bound on the equally spaced mesh of \(n^5\) points gives a choice with maximum \(O(\sqrt{DN\log n})=o(D)\) there.
The derivative is \(O(N^2\sqrt D\log n)\) by (1), so the same \(o(D)\) estimate holds on the circle.
Together with the bound on \(\gamma\) this gives \(\|w-1\|_\infty=o(1)\), and \(w\) integrates to one as required.

## Assessment history

### Decision density

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:09 |
| status | proved |
| reason | I accept the density construction. The two prime indices cancel in each small linear sum and produce the specified quadratic terms. The low frequency correction is bounded by powers of the logarithm and the moment estimates fit the sampling hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Density](#statement) | All quantifiers, (1)–(2), exceptional diagonal and conversion to radians. |
| argument | [Linear inequalities](#linear) | Identities (3), finite inversion, correction size, prime factors and uniform bounds above the cutoff. |
| argument | [Quadratic inequalities](#quadratic) | Matrix margin, distinct labels, coefficient sizes, linear cancellation, both quadratic ranges and all primitive errors. |
| argument | [Density signs](#density) | Pair grouping, sign tail, mesh, positivity and normalization. |
| support | [Earlier density](Yin_C_G0910_v13.md#statement) | Comparison of coefficient and primitive bounds only. |
| dependency | [Circle integrals](Yin_C_G0910_v13.md#notation) | Probability length, real moments, both kernels and scaling by D. |
| dependency | [Fourier identities](Yin_C_G0910_v13.md#identities) | Radial limit, (5), divisor and totient estimates. |
| dependency | [Finite matrix](Yin_C_G0910_v13.md#matrix) | Fixed positive matrix, inversion and primitive differences (6)–(8). |
| support | [Prime pairs](Yin_C_G0910_v13.md#realization) | Paired weights, cancellation and common label calculation with changed scales. |
| support | [Earlier mesh](Yin_C_G0910_v13.md#signs) | Sign estimate and passage from a mesh to the circle. |
| dependency | [Interval count](Yin_C_G0219_v9.md#selection) | Opening binomial proof for a fixed sufficiently large interval ratio. |
| dependency | [Sampling hypotheses](Yin_C_G0984_v1.md#statement) | Band, squared norm, finite correction and uniform density bounds only. |
| review | [R2707](../audits/reviews/Yin_R_G2707_v1.md#finding) | Independent review including both frequency ranges, the clarification of the bound for the linear terms, all conductor orders and the density normalization. |

## Current assessment

[Selected decision](#decision-density)
