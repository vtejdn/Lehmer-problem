---
author: Yin
---

# Fluctuations of logarithmic products from samples in equal-mass arcs

On 29 December 2026 UTC I investigated this sampling question in draft D211 for Sheng Yin as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For [the comparison on a single list](../strategies/Yin_S_G0060.md#tests), the coordinating researcher asked how closely a single list of points and their complex conjugates can reproduce many expected logarithmic products at once.
The [earlier sampling argument](Yin_C_G0910_v14.md#pairs) controls a finite range of paired powers by truncation.
Here a restriction on the Fourier coefficients of the sampling density allows an estimate for all powers by separating the contributions of one and two independent cells.
This estimates fluctuations about the exact expectations.
It leaves the expectations, interactions within a cell and any realization by algebraic integers to be checked separately.

<a id="statement"></a>
## Sampling and bounds

Use radians on the circle with probability measure \(dm(x)=dx/(2\pi)\).
Let \(N=\lfloor n^{4/5}\rfloor\) and take a probability measure \(d\mu=f\,dm\) with
\[
 \begin{aligned}
 f(x)&=1+\frac{2}{\sqrt{2n}}\sum_{N\le j\le BN} A_j\cos(jx)
              +2\sum_{j\ge1} c_j\cos(jx),\\
 \sum_j A_j^2&\le C N,\qquad \sum_j |c_j|\le n^{-19/20},
 \qquad\|f-1\|_\infty=o(1).
 \end{aligned}
\]
Here \(B\ge2\) and \(C>0\) are fixed, all coefficients are real and the second trigonometric polynomial may have arbitrary degree.
We use only \(1/2\le f\le3/2\) from the last condition, so take \(n\) large enough for these bounds.
Partition the circle into \(n\) arcs \(I_i\) of equal \(\mu\)-mass and put \(\mu_i=n\mathbf1_{I_i}\mu\).
Draw independent vectors \(T_i=(\theta_i,\psi_i)\), with both coordinates of \(T_i\) distributed as \(\mu_i\).
Their coupling inside the cell is arbitrary and can have \(\theta_i=\psi_i\).

For positive integers \(a,b,k\) put \(M=\max(a,b)\), \(L(t)=\log|1-e^{it}|\) and
\[
 Y_{a,b}=\frac1{2n}\sum_{i\ne j}\sum_{\varepsilon,\eta=\pm1}
               L(a\varepsilon\theta_i-b\eta\psi_j),
 \qquad Z_k=\sum_i L(k\theta_i),\qquad \Delta U=U-\mathbb E U .
\]
The pairs of indices are ordered.
All these logarithms are almost surely finite simultaneously by absolute continuity and independence between cells.
For a single list the points \(e^{\pm i\theta_i}\) are almost surely nontorsion and distinct by the same reasoning.

For each even integer \(p\ge2\), uniformly in the powers and couplings, we have
\[
 \begin{aligned}
 \|\Delta Z_k\|_p&\ll_p \sqrt{\min(k,n)},\\
 \|\Delta Y_{a,b}\|_p&\ll_{p,C}
   \sqrt{\min(1,M/n)}
   +\min\{\sqrt b,\sqrt N,a\sqrt N/n\}
   +\min\{\sqrt a,\sqrt N,b\sqrt N/n\}.
 \end{aligned}                                                      \tag{1}
\]
The estimate for \(Y\) also holds for any single choice of signs with the same normalization.
In particular
\[
 \|\Delta Y_{a,b}\|_p\ll_{p,C}
 \min\{\sqrt a,\sqrt b,\sqrt N,n^{-1/10}\sqrt M\},
 \qquad
 \sup_{1\le a,b\le n^{1/100}}\|\Delta Y_{a,b}\|_p\ll_{p,C} n^{-99/200}. \tag{2}
\]
The [simultaneous bounds](#simultaneous) below allow a logarithmically growing number of coupled lists.

<a id="moments"></a>
## Centering in each independent variable

We use the moment expansion for [single sums](Yin_C_G0910_v14.md#single) also for functions of two cells.
For \(r=1,2\), let \(U_{\mathbf i}\) be a real function of \(T_{i_1},\dots,T_{i_r}\) for each ordered tuple of distinct indices \(\mathbf i=(i_1,\dots,i_r)\).
Suppose each function has finite \(p\)-th moment and integrates to zero in each argument with the others held fixed almost surely.
Then
\[
 \left\|\sum_{\mathbf i} U_{\mathbf i}\right\|_p
 \ll_p \left(\sum_{\mathbf i}\|U_{\mathbf i}\|_p^2\right)^{1/2}.     \tag{3}
\]

Indeed, expand the even moment and group the products of \(p\) factors by the partition of their \(rp\) index positions into equal labels.
A label occurring once makes the expectation zero by independence and centering.
For each remaining partition, Hölder bounds the absolute expectation by the product of the \(p\) weights \(w_{\mathbf i}=\|U_{\mathbf i}\|_p\).
Extend the weights by zero on tuples with repeated indices and drop the distinctness restriction between labels in this nonnegative sum.
Sum out one label at a time.
If the label occurs in \(d\ge2\) factors, apply Hölder with \(d\) equal exponents in counting measure and bound each resulting \(\ell^d\) norm by its \(\ell^2\) norm.
Each affected factor is now its \(\ell^2\) norm in the summed index, still a function of its other indices.
Iterating gives at most \((\sum_{\mathbf i} w_{\mathbf i}^2)^{p/2}\) per partition.
Their number depends only on \(p\), proving (3).

<a id="cells"></a>
## The singularity inside a cell

We adapt the [single logarithm estimate](Yin_C_G0910_v14.md#single) to the full circle and to products of cells.
Take \(r=1,2\) and \(F(x)=L(t(x))\) where \(t(x)=\sum_{s=1}^r h_s x_s\) with nonzero integers \(h_s\).
Write \(H=\max_s|h_s|\) and \(\delta=\min(1,H/n)\).
On a cell product with label tuple \(\mathbf i\), use the measure \(\nu_{\mathbf i}=\bigotimes_s\mu_{i_s}\), taking independent copies even for repeated labels here.
There are constants \(c_{\mathbf i}^*\) such that
\[
 w_{\mathbf i}=\|F-c_{\mathbf i}^*\|_{L^p(\nu_{\mathbf i})}
       \ll_p 1,\qquad
 \sum_{\mathbf i} w_{\mathbf i}^2\ll_p n^r\delta .                    \tag{4}
\]

Each cell has length at most \(4\pi/n\) and its conditional density relative to \(m\) is at most \(3n/2\).
Conditioning on all coordinates except one with \(|h_s|=H\), the phase has density \(O(1+n/H)\) relative to \(m\).
Indeed the map on that arc has slope of absolute value \(H\) and at most \(1+2H/n\) preimages almost everywhere.
When \(H\ge n\), take \(c_{\mathbf i}^*=0\) and use the finite \(p\)-th moment of \(L\) on the circle.

For \(H<n\), fix the phase \(t_0\) at the cell midpoints, and put \(d_0=\operatorname{dist}(t_0,2\pi\mathbb Z)\).
The phase varies from \(t_0\) by at most \(D\delta\) in circular distance for an absolute \(D\).
If \(d_0\le 2D\delta\), take \(c_{\mathbf i}^*=\log\delta\).
The phase density is \(O(1/\delta)\), and \(L(t)=\log|t|+O(1)\) on \(0<|t|\le\pi\).
Thus the \(p\)-th moment after subtraction is bounded by a constant depending only on \(p\) times
\[
 \frac1\delta\int_0^{\min(\pi,3D\delta)}
                 (1+|\log(u/\delta)|)^p\,du\ll_p 1 .
\]
For \(d_0>2D\delta\), take \(c_{\mathbf i}^*=L(t_0)\).
The derivative bound \(|L'(t)|\ll 1/\operatorname{dist}(t,2\pi\mathbb Z)\) along the shorter arc gives \(w_{\mathbf i}\ll\delta/d_0\).
In both cases, with \(d(t)=\operatorname{dist}(t,2\pi\mathbb Z)\),
\[
 w_{\mathbf i}\ll_p \frac{\delta}{\delta+d(t(x))}
\]
for every point \(x\) of the product, since \(d(t(x))\le d_0+D\delta\).
Square and integrate this bound on each product.
The average of the \(\nu_{\mathbf i}\) over all \(n^r\) tuples is \(\mu^{\otimes r}\), under which \(t(x)\) has bounded density because a nonzero integer multiple preserves Haar measure.
Now \(\int_0^\pi(\delta/(\delta+u))^2\,du\le\delta\), proving (4).
For \(Z_k\), centering each term costs at most twice the norm after subtracting the chosen constant, so (3) and (4) give (1).

<a id="projections"></a>
## Separating the two arguments

Fix signs and write \(K(x,y)=L(a\varepsilon x-b\eta y)\).
Let \(P_i\) integrate the first argument against \(\mu_i\), and \(Q_j\) the second against \(\mu_j\).
On \(I_i\times I_j\), \(i\ne j\), use
\[
 K-P_iQ_jK=(1-P_i)(1-Q_j)K+(1-P_i)Q_jK+(1-Q_j)P_iK .              \tag{5}
\]
Evaluating at \((\theta_i,\psi_j)\) gives the centered summand.
The first term integrates to zero in each vector \(T_i,T_j\) separately.
Its \(L^p\) norm is at most \(4w_{ij}\) from (4) by contraction of each averaging operator and cancellation of constants.
By (3) its sum divided by \(2n\) has norm \(O_p(\sqrt{\min(1,M/n)})\).

For the second term put \(G(x)=\int K(x,y)\,d\mu(y)\).
Since \(\sum_j Q_jK=nG\), its normalized sum equals
\[
 \frac12\sum_i ((1-P_i)G)(\theta_i)
 -\frac1{2n}\sum_i ((1-P_i)Q_iK)(\theta_i).                         \tag{6}
\]
The last sum uses the independent product measure in (4) to define \(Q_iK\).
Its summands before normalization have norm at most \(2w_{ii}\ll_p1\), so its contribution is \(O_p(n^{-1/2})\) by (3).
No actual paired logarithm with equal indices enters (6).

The [Fourier coefficients of the circle logarithm](Yin_C_G0910_v13.md#identities) are \(-1/(2|j|)\) for \(j\ne0\) and zero at \(j=0\), after converting turns to radians.
Evenness and the finite Fourier support of \(f\) give
\[
 G(x)=-\frac1{\sqrt{2n}}\sum_{\substack{v\ge1\\N\le bv\le BN}}
                  \frac{A_{bv}}v\cos(avx)
       -\sum_{v\ge1}\frac{c_{bv}}v\cos(avx).
\]
For the first sum use Cauchy–Schwarz with \(\sum_{v\ge\max(1,N/b)}v^{-2}\ll\min(1,b/N)\), and orthogonality after differentiating.
The second sum is bounded by \(n^{-19/20}\) and its derivative by \(a n^{-19/20}\) regardless of its degree.
Together these yield
\[
 \|G\|_\infty\ll_C \sqrt{\min(b,N)/n},\qquad
 \|G'\|_{L^2(m)}^2\ll_C a^2N/n .
\]
Using the supremum bound in (3) gives \(O_{p,C}(\sqrt{\min(b,N)})\) for the first sum of (6).
Alternatively, the oscillation of \(G\) on \(I_i\) is at most
\[
 |I_i|^{1/2}\left(\int_{I_i}|G'(x)|^2\,dx\right)^{1/2}
\]
by Cauchy–Schwarz.
The sum of these squared bounds is \(O_C(a^2N/n^2)\).
Using (3) again gives the alternative \(O_{p,C}(a\sqrt N/n)\).
The third term of (5) exchanges the roles of \(a,b\) and the two lists.
Adding the four choices of signs proves (1).

<a id="simultaneous"></a>
## All powers on one sample

Each of the last two terms on the right of (1) is bounded by \(\sqrt N\min(1,M/n)\le\sqrt{NM/n}\le n^{-1/10}\sqrt M\).
Also \(\sqrt N\min(1,a/n)\le\sqrt a\), and the same holds with \(b\).
This proves the first bound of (2).
For \(M\le n^{1/100}\) the first term of (1) is at most \(n^{-99/200}\) and each remaining term is at most \(n^{-59/100}\).

For \(\alpha>0\) and \(p\alpha>2\), one has
\[
 \left\|\sup_{a,b\ge1}
       \frac{|\Delta Y_{a,b}|}{\max(a,b)^{1/2+\alpha}}\right\|_p
       \ll_{p,C,\alpha} n^{-1/10},
 \qquad
 \left\|\sup_{k\ge1}\frac{|\Delta Z_k|}{k^{1/2+\alpha}}\right\|_p
       \ll_{p,\alpha}1 .                                             \tag{7}
\]
Bound the \(p\)-th power of each supremum by the sum of the \(p\)-th powers and use (1)–(2).
There are \(2M-1\) pairs with maximum \(M\), so the sum for the first supremum is \(O_{p,C}(n^{-p/10}\sum_M M^{1-p\alpha})\).
The second requires only \(p\alpha>1\).

For \(\ell\) coupled lists, assume the vectors of all \(\ell\) angles are independent across cells and each coordinate in cell \(i\) has law \(\mu_i\).
Let \(Y^{s,t}_{a,b}\) use lists \(s,t\), always with \(i\ne j\).
The normalization \(1/(2n\ell)\) for all these terms together gives \(\ell^{-1}\sum_{s,t=1}^{\ell}Y^{s,t}_{a,b}\).
By the triangle inequality its centered version satisfies the first estimate in (7) with right side \(O_{p,C,\alpha}(\ell n^{-1/10})\), which tends to zero for \(\ell=O(\log n)\).

## Assessment history

### Decision samples

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:04 |
| status | proved |
| reason | I accept both moment bounds and the simultaneous version. Only different cells are required to be independent. The independent copy at the same index is used for a projection and does not estimate an actual logarithm between two coupled positions there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sampling bounds](#statement) | Density, coupling, ordered sums, almost sure assertions and all quantifiers of (1)–(7) including simultaneous use across lists. |
| argument | [Moment expansion](#moments) | Both tuple lengths, conditional centering and iterated counting norms in (3). |
| argument | [Cell estimates](#cells) | Both slope ranges, singularities, independent copies, averaging in (4) and the single sum. |
| argument | [Projections](#projections) | (5)–(6), diagonal subtraction, both Fourier estimates, exchange of lists and signs. |
| argument | [Simultaneous bounds](#simultaneous) | (2), (7), summability thresholds and the normalization for coupled lists. |
| dependency | [Fourier identities](Yin_C_G0910_v13.md#identities) | Mean, nonconstant coefficients and radial limit against a finite even density. |
| support | [Single sums](Yin_C_G0910_v14.md#single) | Origin of the cell and centered moment arguments. |
| support | [Paired sums](Yin_C_G0910_v14.md#pairs) | Finite truncation range and lower direction of (9) only. |
| review | [R2705](../audits/reviews/Yin_R_G2705_v1.md#finding) | Independent review of the cell estimates, centered moments, the two projections and the weighted suprema. |

## Current assessment

[Selected decision](#decision-samples)
