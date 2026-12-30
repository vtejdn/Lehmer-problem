---
author: Yin
---

# Testing the surviving roots on every grid after common division

<a id="origin"></a>
## Can a short period carry many surviving poles?

On 30 December 2026 UTC I investigated the density restriction in [C992 v3](Yin_C_G0992_v3.md#statement) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Repeating a period can make the surviving fraction arbitrarily small without changing the reduced rational function.
I keep the discriminant term of the reflected roots of the original polynomial.
This removes the period restriction in the earlier result.
I then estimate the variation contributed by the reduced cyclotomic factor using the variance bound for complete sets of primitive fractions.
This permits testing other grids even when they miss many surviving poles.

<a id="statement"></a>
## The restriction relative to the number of surviving points

Use [C992 v1, (1)–(3)](Yin_C_G0992_v1.md#statement), [v2, (1)](Yin_C_G0992_v2.md#statement) and the [height in v3](Yin_C_G0992_v3.md#statement).
Let \(P\) be monic, irreducible, reciprocal and integral of degree \(d=2g\ge2\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Here \(m\) denotes [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), with natural logarithms, probability arclength \(\nu\) and the leading scalar included.
Let \(D>2d\) be an integer and \(T\) any positive period of the power traces \(t_j=\sum_{P(\alpha)=0}\alpha^j\) modulo \(D\).
Choose integers \(r_j=r_{-j}=r_{j+T}\) with \(r_0=d,\ r_j\equiv t_j\pmod D\), and set
\[
\begin{gathered}
 \partial=X\,d/dX,\qquad H=1-X^T,\qquad
 Y=-g(1+X^T)-\sum_{j=1}^{T-1}r_j X^j,\qquad A=PH,\\
 L=(H(\partial P-gP)-PY)/D,\qquad B_\pm=A\pm iL,\qquad
 h=\int\log\max(|A|,|L|)\,d\nu,\qquad b=m(B_+)=m(B_-).
\end{gathered}
\]
Write \(\boldsymbol\mu_M=\{\xi:\xi^M=1\}\) for each positive integer \(M\).
Define
\[
\begin{aligned}
 \mathcal A&=\{\xi\in\boldsymbol\mu_T:Y(\xi)\ne0\},\qquad N=|\mathcal A|,\\
 E&=\max\{0,\log d-d^{-1}\log|\operatorname{disc}P|\},\qquad
 J=N+d(1+E).
\end{aligned}
\]
The following bound holds for every fixed \(C\ge1\) and \(0<\rho\le1\).
If for some integer \(M\ge2\) one has
\[
             J\le C M,\qquad
             |\mathcal A\cap\boldsymbol\mu_M|\ge\rho M ,
\]
then
\[
              \boxed{\quad \log(1/\mu)\ll 1+h
                                  \ll_{C,\rho} 1+b .\quad}            \tag{1}
\]
The first inequality holds without the two conditions.
There is no divisibility requirement relating \(M\) to \(T\).

Consequently, as \(\mu\to0^+\), put \(x=\log(1/\mu)\).
For arbitrary \(D,T\) and representatives as above we have
\[
 b=o(x)\quad\Longrightarrow\quad
 \sup_{M\ge1}\frac{|\mathcal A\cap\boldsymbol\mu_M|}{\max(J,M)}
                \longrightarrow0,\qquad \frac NT\longrightarrow0 . \tag{2}
\]
In particular [the count in v3, (3)](Yin_C_G0992_v3.md#count) holds for every such sequence of periods.
For any fixed finite upper bound on the number of options per orbit and any \(\epsilon=o(1)\), \(\epsilon\ge0\), there are at most \(\exp(o(T))\) choices with \(b\le\epsilon x\).

If in addition \(\log D\ge c\log^2(2d)\) on a tail for a fixed \(c>0\), then \(J\ll_c N\).
This includes \(D=5^d\).
In this range (2) strengthens to
\[
 b=o(x)\quad\Longrightarrow\quad
 \boxed{\qquad
 \sup_{M\ge1}\frac{|\mathcal A\cap\boldsymbol\mu_M|}{\max(N,M)}
                     \longrightarrow0 .\qquad}                       \tag{3}
\]
For example, the surviving points then cannot be covered by boundedly many grids of orders \(O(N)\).
A primitive orbit of order \(m\) carrying a fixed positive fraction of them would have to satisfy \(m/\varphi(m)\to\infty\), where \(\varphi(m)\) is the number of primitive \(m\)-th roots.

<a id="reduction"></a>
## Changing the sampling grid

Let \(G=\gcd(H,Y)\) with constant one and put
\[
       Q=H/G,\qquad A_0=A/G=P Q,\qquad L_0=L/G,\qquad
       C_\pm=B_\pm/G=A_0\pm i L_0 .
\]
By [v1, the common divisor](Yin_C_G0992_v1.md#division), \(Q\) is the squarefree product with roots \(\mathcal A\), normalized at zero.
It is integral and has leading coefficient \(\pm1\), as does \(G\).
Also \(L_0\) is integral by division and \(C_\pm\) have Gaussian integer coefficients.
The sum of the Fourier weights at the \(T\)-th roots is \(d\) by [v1, (11)](Yin_C_G0992_v1.md#crossings), so \(N\ge1\).
All three entries after division have degree \(n=N+d\), constant one and leading coefficient of modulus one.
The measures and the joint height are unchanged because \(m(G)=0\).
The polar estimate [C147 v304, (2)](Yin_C_G0147_v304.md#models) applies as in [v2, the joint height calculation](Yin_C_G0992_v2.md#loss).
This gives the first inequality of (1).

In proving the other inequality assume \(J\le CM\) and \(|\mathcal A\cap\boldsymbol\mu_M|\ge\rho M\).
In particular \(\rho M\le n\le CM\).
Write
\[
     R=C_+/A_0,\qquad f=\partial\log R,\qquad
     Z=(1-X^M)f,\qquad v=\log|Z/M|,\qquad v_\pm=\max(\pm v,0).
\]
The three derivatives in [v2, (5)–(6)](Yin_C_G0992_v2.md#loss) use only the degree bound, the unit constants, the conjugate measures, nonconstancy and \(C_-/A_0=2-R\).
Using \(n\) after division and \(m(f)=\log M+\int v\,d\nu\), we have as in [v3, (4)–(5)](Yin_C_G0992_v3.md#comparison)
\[
                 h\le b+\int v_-\,d\nu+O_C(1),\qquad
                 \|v_+\|_2\ll_C1 .                                  \tag{4}
\]
For the positive part use \(|1-X^M|\le2\) on the circle and \(n/M\le C\) in the five groups for \(f/n\).
At \(\xi\in\mathcal A\cap\boldsymbol\mu_M\) the quotient \(R\) has a simple pole, so \(Z(\xi)=M\).

To cover poles outside the new grid take
\[
                    \Omega=A_0 C_+C_-=A_0(A_0^2+L_0^2).
\]
This polynomial is integral of degree \(3n\le3CM\), has unit endpoints and has measure \(\mu+2b\).
Remove its roots in \(\boldsymbol\mu_M\) with all their multiplicities to obtain \(\Omega_0\), retaining the leading coefficient.
The [integral grid division of v2](Yin_C_G0992_v2.md#grid) applies, so
\(\prod_{\xi\in\boldsymbol\mu_M}|\Omega_0(\xi)|\ge1\).
Every pole of \(f\) is at most simple and occurs at a root of \(A_0 C_+\).
Thus \(\Omega_0 Z\) is polynomial and its degree is at most \(\deg\Omega_0+M\) because \(f\) is bounded at infinity.

Use \(\mathcal P_s,E_s\) of [v3, the Poisson estimate](Yin_C_G0992_v3.md#poisson),
\[
 E_s(F;\theta)=(\mathcal P_s*\log|F|)(\theta)
                    -\log|F(e^{i\theta})|+\tfrac12s\deg F
                       \qquad(s>0),
\]
where the kernel has radius \(e^{-s}\) and convolution is with probability arclength.
The root contributions are nonnegative by (6) there.
For \(\theta_j=2\pi j/M\) and \(S=\{j\bmod M:e^{i\theta_j}\in\mathcal A\}\), the same subtraction of \(E_s(\Omega_0)\) from \(E_s(\Omega_0 Z)\) gives
\[
 \begin{aligned}
   (\mathcal P_s*v_-)(\theta_j)&\le
        (\mathcal P_s*v_+)(\theta_j)+Ms/2+E_s(\Omega_0;\theta_j)
                                                  &&(j\in S),\\
   M^{-1}\sum_{j\bmod M} E_{1/M}(\Omega_0;\theta_j)&\ll_C1+b .
 \end{aligned}                                                       \tag{5}
\]
The second bound uses the product over the entire new grid and the upper bound \(m(\Omega_0)+(\deg\Omega_0/M)\log 2\) on the mean of the radially averaged logarithms there.
The latter follows by multiplying \(1-e^{-u-1/M+i(\theta_j-\phi)}\) over \(j\) for each root of argument \(\phi\) and absolute logarithmic modulus \(u\).

<a id="discriminant"></a>
## Keeping the discriminant in the estimate for the original roots

We prove for \(1/M\le s\le1\) that
\[
                   \|E_s(P)-sd/2\|_2^2\ll_C Ms .                     \tag{6}
\]
For each root \(\alpha_j\) put \(w_j=\alpha_j/\max(1,|\alpha_j|)^2\) and \(p_k=\sum_j w_j^k\).
In [the reflection estimate of C345 v108, (3)](Yin_C_G0345_v108.md#phases) retain the discriminant and use radius \(e^{-1/(2R_0)}\) for any \(R_0\ge M\).
Explicitly, putting \(r=e^{-1/R_0}\), we have
\[
 \sum_{k\ge1}\frac{r^k}{k}|p_k|^2
  =-\sum_{i,j}\log|1-r\overline{w_i}w_j|
  \le 2(d-1)\mu+\frac{d(d-1)}{2R_0}
       +d\log(2R_0)-\log|\operatorname{disc}P|.                     \tag{7}
\]
Indeed the reflected distance satisfies
\[
 |1-\overline{w_i}w_j|\ge
   \frac{|\alpha_i-\alpha_j|}{\max(1,|\alpha_i|)\max(1,|\alpha_j|)} .
\]
For one root inside and one outside this is equality.
For two in the closed disk use \(|v-w|\le|1-\bar v w|\), and for two outside apply that inequality after reflecting both.
Use \(|1-rz|\ge\sqrt r\,|1-z|\) for \(|z|\le1\), then the product of the original distances over ordered distinct pairs, and \(1-r\ge1/(2R_0)\) on the diagonal.
This proves (7) by the power series for the logarithm.

Since \(d\le CM,\ dE\le CM\) and \(d\log(2M/d)\ll M\) as an upper bound, the right side is \(O_C(M+d\log(R_0/M))\).
For \(k\le R_0\) we have \(r^k\ge e^{-1}\).
By the root formula for \(E_s\), Parseval's identity gives
\[
             \|E_s(P)-sd/2\|_2^2
                =\frac12\sum_{k\ge1}
                      \frac{(1-e^{-sk})^2}{k^2}|p_k|^2 .
\]
The logarithm of each circle factor has the [square integrable Fourier expansion](Yin_C_G0147_v130.md#coordinates), also after rotation.
For \(k\le M\) use \((1-e^{-sk})^2/k\le s\) and (7) at \(M\).
For \(2^jM<k\le2^{j+1}M\), \(j\ge0\), use \(1/k\le 2^{-j}/M\) in the same factor and (7) at \(2^{j+1}M\).
These last blocks sum to \(O_C(\sum_{j\ge0}2^{-j}(1+j))=O_C(1)\), proving (6).

<a id="cyclotomic"></a>
## Variation from the surviving cyclotomic factor

For \(1/M\le s\le1\) we claim
\[
                 \|E_s(Q)-sN/2\|_2^2\ll_C (Ms)^{9/8}.                 \tag{8}
\]
The angles in turns of the roots of \(Q\) form a disjoint union of complete sets of primitive fractions.
For a uniform \(x\in\mathbb R/\mathbb Z\), let \(X_a(x)\) count these angles at circular distance less than \(a\), where \(0<a\le1/2\).
Use [C345 v934, (3)](Yin_C_G0345_v934.md#variance) with \(\eta=1/8\) and this set of orders.
This gives
\[
             \|X_a-2Na\|_2\ll (Na)^{1/2}+(Na)^{9/16}.
\]
It counts every numerator in the interval, also for orders larger than \(1/(2a)\).
The earlier argument specifies the [finite estimates of KMY25](Yin_C_G0345_v934.md#kmy) and their [positive support qualification](Yin_C_G0345_v934.md#positive-support), checked in [R1836](../audits/reviews/Yin_R_G1836_v1.md#finding).
We use the resulting variance bound at that scope.

By [v3, (6)](Yin_C_G0992_v3.md#poisson) the contribution of a single circle root at distance \(a\) in turns is
\[
       W_s(a)=\tfrac12\log\left(1+\frac{\sinh^2(s/2)}{\sin^2(\pi a)}\right).
\]
It decreases on this interval, with \(0\le-W_s'(a)\ll\min(1/a,s^2/a^3)\) by differentiation and \(\sin(\pi a)\ge 2a\).
Write each term as its value at \(1/2\) plus the integral of \(-W_s'\) from its distance to \(1/2\).
Summing and centering gives
\[
       E_s(Q;2\pi x)-sN/2
                =\int_0^{1/2}(-W_s'(a))(X_a(x)-2Na)\,da
\]
almost everywhere, since the nonnegative integral before centering has finite mean.
The norm of the integral is bounded by the integral of the norms.
For \(\beta=1/2,9/16\) the corresponding bound is
\[
     \int_0^{1/2}\min(1/a,s^2/a^3)(Na)^\beta\,da\ll (Ns)^\beta
\]
by splitting at \(s\) or substituting \(a=sy\).
Use \(N\le CM\) and \(Ms\ge1\) to obtain (8).

<a id="clusters"></a>
## Controlling the poles off the new grid

Divide the circle into \(M\) consecutive half-open cells with initial angles \(\theta_l\).
Let \(a_l\) count all roots of \(\Omega\) projected to cell \(l\) by their arguments, with multiplicity.
We prove
\[
  \frac1M\#\{l:a_l\ge\lambda\}
       \ll_C\frac{1+h}{\lambda^2}+\lambda^{-15/8}\qquad(\lambda\ge1),
        \qquad
  \|a\|_{7/4}\ll_C(1+h)^{4/7}.                                      \tag{9}
\]
The residue norm uses probability \(1/M\).
The second bound follows by summing the first dyadically, since \(7/4<15/8\).

Use [the cell argument in v3](Yin_C_G0992_v3.md#clusters) with \(s=c_1\lambda/M\).
Take \(c_1>0\) sufficiently small depending only on \(C\).
We need consider only \(4\pi/c_1\le\lambda\le3CM\), so \(1/M\le s\le1\).
The sum of the absolute logarithmic moduli is \(2m(\Omega)=2\mu+4b\ll1+h\) by the unit endpoints and \(b\le h+\log 2\).
Thus the cells with at least \(\lambda/2\) roots of depth greater than \(s\) contribute \(O_C((1+h)/\lambda^2)\) to the fraction, where depth denotes absolute logarithmic modulus.
Let \(B\) count cells with at least \(\lambda/2\) roots of depth at most \(s\), and let \(I\) be the union of arcs of angular radius \(s/2\) about their centers.
On each arc the respective root terms in \(E_s(\Omega)\) are bounded below by an absolute positive constant by (6) of v3, since the angular distances are at most \(s\).
Each root occurrence is used for one cell and all its contributions are nonnegative.
Therefore
\[
                 c_2 B\lambda s\le\int_I E_s(\Omega)\,d\nu,
                 \qquad \nu(I)\le Bs/(2\pi)
\]
for an absolute \(c_2>0\).

Now
\[
 \log|\Omega|=3\log|P|+3\log|Q|+U,\qquad
 U=\log|C_+/A_0|+\log|C_-/A_0|.
\]
As in v3, \(\|U\|_1\ll1+h\), since the individual signed means are \(b-\mu\) and the positive parts have integrals at most \(h+\log2-\mu\).
The convolution difference for \(U\) therefore costs \(O(1+h)\).
The mean of \(E_s(\Omega)\) contributes at most \(3CMs\nu(I)/2\).
For the centered terms of \(P,Q\) use (6), (8) and Cauchy–Schwarz.
We obtain
\[
 c_2 B\lambda s\le O(1+h)
            +\frac{3Cc_1}{4\pi}B\lambda s
            + O_C\left((Ms)^{9/16}(Bs)^{1/2}\right).
\]
Absorb the middle term by the choice of \(c_1\).
The last term costs at most \(c_2 B\lambda s/4+O_C(\lambda^{1/8})\) by \(Ms=c_1\lambda\) and the inequality \(2uv\le u^2+v^2\) with rescaling.
Taking the middle term at most \(c_2 B\lambda s/4\) proves
\(B/M\ll_C(1+h+\lambda^{1/8})/\lambda^2\), as needed.

<a id="sampling"></a>
## Passing from the samples to the circle

The [variable radius estimate in v3](Yin_C_G0992_v3.md#larger) applies with \(M\) cells, (5) for the first scale and (9) in place of its count bound.
Specifically for any \(1\le t_j^*\le M\) it gives
\[
  \frac1M\sum_{j\bmod M} E_{t_j^*/M}(\Omega_0;\theta_j)
      \ll_C 1+b+\|t^*\|_{7/2}^{7/6}(1+h)^{9/14}.                    \tag{10}
\]
Indeed the difference in kernel values in (11) there depends only on the ratio of scales, the cell distance and the depth.
The loads \(c_l=\sum(1+Mu)\) and \(w_l=\sum(1+Mu)^{1/6}\) over the roots of \(\Omega\) in cell \(l\) satisfy
\(\|c\|_1\ll_C1+h\) and
\(\|w\|_{3/2}\le\|a\|_{7/4}^{5/6}\|c\|_1^{1/6}\ll_C(1+h)^{9/14}\).
The kernel weights with exponent \(7/6\) are summable, and Hölder with exponents \(3,3/2\) gives (10) as in v3.

The set \(S\) has density at least \(\rho\) and membership depends only on \(\gcd(j,M)\), since \(\mathcal A\) is a union of primitive orbits.
Use [the partition in v3](Yin_C_G0992_v3.md#blocks) with this modulus, set and lower density.
It gives blocks with active fraction at least \(\rho/16\) and lengths \(t_j^*\) satisfying (13) there, in particular \(\|t^*\|_{7/2}\ll_\rho1\).
Use [the averaging in (14) of v3](Yin_C_G0992_v3.md#sampling) with (5), (10) and the \(L^2\) bound in (4).
The hypotheses for this step are precisely the sampled inequality on \(S\), nonnegative errors at every point, the kernel of parameter equal to the block length divided by \(M\), the stated block bounds and the bound on \(v_+\).
It follows that
\[
     \int v_-\,d\nu\ll_{C,\rho} 1+b+(1+h)^{9/14}.
\]
Together with (4) and absorption of the sublinear power this proves (1).

<a id="periods"></a>
## Period lengths and the reduced degree

For a sequence as in (2), \(d\to\infty\) by the coefficient bound in [v3](Yin_C_G0992_v3.md#count).
If the supremum failed to tend to zero, we could choose \(M\) on a subsequence giving a ratio at least \(\eta>0\).
Then \(M\ge\eta J\to\infty\) and \(|\mathcal A\cap\boldsymbol\mu_M|\ge\eta M\).
Apply (1) with \(C=1/\eta,\ \rho=\eta\) to contradict \(b=o(x)\).
The [period product in v2](Yin_C_G0992_v2.md#period) gives
\[
             dE\le T\mu,\qquad T/d\longrightarrow\infty
\]
since \(D>2d\) and the untruncated discriminant deficit tends to infinity by [C933 v233, (1)](Yin_C_G0933_v233.md#statement).
Thus \(J\le T+d+T\mu\) and taking \(M=T\) proves \(N/T\to0\).
The [counting proof in v3](Yin_C_G0992_v3.md#count) now applies unchanged, since it only needs \(T\to\infty\), the primitive orbits, and \(N=o(T)\) for every qualifying sequence.

Finally, dividing [v2, (4)](Yin_C_G0992_v2.md#period) by \(G(\alpha)\ne0\) at each root of \(P\) gives
\[
                D L_0(\alpha)=Q(\alpha)\alpha P'(\alpha).
\]
The product of the values of \(L_0\) is a nonzero integer.
Writing \(\Delta(F)=|\operatorname{disc}F|\), the product of all absolute distances between a root of \(P\) and one of \(Q\) gives
\[
 D^{2d}\le\Delta(P)^2\prod_{P(\alpha)=0}|Q(\alpha)|^2
             =\frac{\Delta(P)\Delta(PQ)}{\Delta(Q)} .
\]
Here \(\Delta(Q)\ge1\) and \(\Delta(PQ)\) is unchanged by normalizing the leading sign.
Both \(P\) and \(PQ\) are squarefree of measure \(\mu\).
The [Vandermonde estimate in C904 v55, (4)](Yin_C_G0904_v55.md#index) gives
\[
                  2d\log D\le d\log d+n\log n+2(d+n)\mu .           \tag{11}
\]
It uses the row norm bound \(\sqrt k\max(1,|z|)^{k-1}\) in degree \(k\) and the determinant bound by the product of the row norms.
If \(n\ge d^2\) then \(N\gg d\log(2d)\) for large \(d\).
If \(n<d^2\) and \(\log D\ge c\log^2(2d)\), (11) implies \(n\gg_c d\log(2d)\) since \(\mu\le1\).
Thus \(N=n-d\gg_c d\log(2d)\) on a tail in either case.
As \(E\le\log d\), we have \(J\ll_c N\), proving (3).

A cover by a bounded number of grids of orders \(O(N)\) would put a fixed fraction in one such grid, contrary to (3).
If an orbit of order \(m\) contains at least a fixed fraction of \(N\), then \(\varphi(m)\le N\) and (3) forces \(m/N\to\infty\), hence \(m/\varphi(m)\to\infty\).
The estimate permits many orders without a common grid of comparable size and permits individual orders with unbounded \(m/\varphi(m)\).
It gives no small upper bound on the measure of either conjugate polynomial.

## Assessment history

### Decision all-sampling-grids

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:32 |
| status | proved |
| reason | I adopt (1) through (3), the unrestricted count of representatives and the remaining orbit tests after R2834. I checked the denominator covering the poles outside the new grid, the retained discriminant, the centering and integration in (8) and the two uses of integrality for (11). The new sampling length can differ from the trace period. For the strongest estimate relative to the number of surviving points I retain the growth assumption on the modulus. The necessary sparsity leaves individual choices open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v5](#statement) | A bound after common division for arbitrary grids, the counting result without the earlier period restriction and the additional consequences at large moduli. |
| argument | [Division](#reduction) | Reduced rational derivative on an arbitrary grid and integrality at the first scale. |
| argument | [Original roots](#discriminant) | Reflected energy keeping the actual discriminant and the tail over higher frequencies. |
| argument | [Surviving orders](#cyclotomic) | Variation of the logarithmic modulus from complete primitive orbits. |
| argument | [Poles](#clusters) | Counts on the new cells including roots off the grid. |
| argument | [Block argument](#sampling) | Choice of radii and application to the new grid. |
| argument | [Periods and grid orders](#periods) | Uniform supremum, length of the period and degree after division. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#division) | Surviving factors and unit endpoints. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#crossings) | Sum of the periodic weights. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#period) | Period product at the roots of the input. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#loss) | Three derivative comparison. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#grid) | Integral removal of all grid roots. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#comparison) | Boundary logarithm and the second moment. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#poisson) | Nonnegative radial changes and the first scale. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#clusters) | Cell argument before replacing the two estimates on logarithms. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#larger) | Variation under different radii. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#blocks) | Blocks with density and a moment of length. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#sampling) | Sampling and averaging over the complete blocks. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#count) | Counting for symmetric orbits at fixed active support. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Joint height from a class of simple poles. |
| dependency | [C345 v934](Yin_C_G0345_v934.md#variance) | Variance estimate for complete primitive fractions at every radius. |
| dependency | [C147 v130](Yin_C_G0147_v130.md#coordinates) | Fourier expansion on the unit circle. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit for a shrinking sequence. |
| dependency | [C904 v55](Yin_C_G0904_v55.md#index) | Upper bound on an absolute discriminant from the Vandermonde determinant. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and probability normalization. |
| support | [C345 v108](Yin_C_G0345_v108.md#phases) | Reflection estimate with altered radius and retained discriminant. |
| support | [C345 v934](Yin_C_G0345_v934.md#kmy) | Exact scope of the finite estimates behind the variance argument. |
| support | [C345 v934](Yin_C_G0345_v934.md#positive-support) | Qualification on positive graph weights. |
| support | [R1836](../audits/reviews/Yin_R_G1836_v1.md#finding) | Independent review of the variance argument and the graph qualification. |
| support | [R2832](../audits/reviews/Yin_R_G2832_v1.md#finding) | Independent review of sampling with poles off the grid. |
| review | [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-sampling-grids)
