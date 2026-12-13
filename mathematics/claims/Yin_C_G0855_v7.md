---
author: Yin
---

# Sharp capacity comparison for unrotated Salem square-root cuts

The positive real segment joining the two exterior branch points can be separated from the unit disk.
The logarithm of the capacity of the resulting compact set differs from the infimum of \(\log\operatorname{cap}K\) over admissible cuts by at most an explicit error of order \((\log d)/d\), where \(d\) is the original Salem degree.

<a id="statement"></a>
## Three classes of cuts and the small-measure expansion

Let \(P\) be the minimal polynomial of a Salem number \(e^\mu\), with \(d=\deg P\ge4\) and \(0<\mu\le1\).
Thus its conjugates \(\alpha_1,\ldots,\alpha_d\) consist of \(e^\mu,e^{-\mu}\) and \(d-2\) points of modulus one.
Here \(\mu=\log M(P)\) is the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Use natural logarithms and [logarithmic capacity equal to transfinite diameter](Yin_C_G0855_v2.md#sources-and-proof-interfaces).
In the [square-root convention](Yin_C_G0858_v8.md#statement) put
\[
 P_j(x)=\prod_{i=1}^d(1-\alpha_i^j x),\qquad A=P_2,\qquad B=P_4,\qquad
 F(z)=\sqrt{A(1/z)/B(1/z)},\qquad F(\infty)=1 .
\]
Write \(\mathcal B=\{\alpha_i^j:1\le i\le d,\ j=2,4\}\).
Call a nonempty compact \(K\subset\mathbb C\) admissible if the exterior germ \(F\) extends holomorphically and single-valuedly throughout the unbounded component of \(\mathbb C\setminus K\).
There is no requirement on bounded complementary components.
A finite graph here is a compact embedded graph of finitely many piecewise smooth arcs, allowing isolated vertices.

Define
\[
 S_\mu=[e^{2\mu},e^{4\mu}],\qquad
 D_\mu=\overline{\mathbb D}\cup S_\mu,\qquad
 L(\mu)=\log\operatorname{cap}D_\mu .
\]
The comparison set \(D_\mu\) contains the open unit disk and is distinct from the [projected nodal set called \(K_0\) in C858 v10](Yin_C_G0858_v10.md#statement).
Indeed a disk in the latter set avoiding branch points would force the [harmonic function with opposite values on the two sheets](Yin_C_G0858_v10.md#harmonic) to vanish on an open set and hence identically away from its poles, contrary to its logarithmic singularities.
No minimizing property of that nodal set is needed.

Put \(n=2d,\ N=2d-4,\ L_0=\log(2e^4)\) and
\[
 \epsilon=
 \frac{N\log(32n/\mu)+26n\log n+312n\mu+(8N+12)L_0}{N^2}
       +\frac1{2n},\qquad
 \delta=\epsilon+\frac{\mu}{4n}.
 \tag{1}
\]
The bound
\[
                  \log\operatorname{cap}K\ \ge\ L(\mu)-\delta
 \tag{2}
\]
holds in each of the following classes.

1. \(K\) is a finite graph containing \(\mathcal B\) and every component that meets \(\mathcal B\) contains at least two distinct points of \(\mathcal B\).
2. \(K\) is an admissible finite graph, even if some branch points lie in its bounded faces.
3. \(K\) is any admissible compact set, with no restriction on its components or boundary.

The set \(D_\mu\) is admissible.
For each of the three classes \(\mathcal C\) separately,
\[
 0\le L(\mu)-\inf_{K\in\mathcal C}\log\operatorname{cap}K
    \le\delta,\qquad
 \delta\le300\,\frac{\log d}{d}\quad(d\ge55).
 \tag{3}
\]
With the modulus \(k\) in the complete elliptic integrals
\[
 \mathbf K(k)=\int_0^{\pi/2}\frac{du}{\sqrt{1-k^2\sin^2 u}},
 \qquad
 \mathbf E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2 u}\,du
 \qquad(0\le k<1),
\]
the expansion as \(\mu\downarrow0\) is
\[
 L(\mu)=c\mu^2-\frac{c^2}{6}\mu^4+O(\mu^6),\qquad
 c=8\,\frac{\mathbf E(1/2)}{\mathbf K(1/2)}-3,\qquad 3<c<4 .
 \tag{4}
\]
In particular the infimum in each class has the same expansion on every hypothetical sequence of these inputs with \(\mu\to0\) and \(d\to\infty\).
The estimate from below is uniform in \(K\).

<a id="origin"></a>
## Scope and origin of the argument

On 2026-12-12 UTC the coordinating research agent for Yin proposed the detached segment, the Joukowski reduction to two intervals, the radial transport of the segment measure and the Poisson correction on the circle.
The proposal was to approximate the corrected circle density on the graph using the neutral roots.
The research delegate for Yin developed the [signed energy comparison](#signed) using the unweighted neutral measure, the explicit error and the [expansion through degree four](#expansion), and wrote this candidate proof.
The provenance is mixed, combining the classical formulas identified [below](#sources) with project deductions.

For the unrotated case this sharpens the eventual lower bound \(3\mu^2/(\log(4/\mu)+5)\) of [C855 v6, AC2](Yin_C_G0855_v6.md#statement).
The radial hulls in [C855 v3](Yin_C_G0855_v3.md#statement), which include the entire interval \([1,e^{4\mu}]\), have limiting coefficient \(4\).
The present argument retains the earlier versions at their original scopes and uses no determinant or height comparison.

<a id="argument"></a>
## Proof

<a id="energy"></a>
### A signed comparison for compact sets

Write \(U^\eta(z)=\int\log(1/|z-w|)\,d\eta(w)\), \(I(\eta,\nu)=\int U^\eta\,d\nu\) and \(I(\eta)=I(\eta,\eta)\).
For signed measures we require absolute integrability of the kernel against the relevant products of total variations.
For a real compactly supported signed measure \(\eta\) of mass zero satisfying this condition, \(I(\eta)\ge0\).
Indeed, as in the [Gaussian argument in C858 v10](Yin_C_G0858_v10.md#capacity),
\[
 \log(1/r)=\frac12\int_0^\infty(e^{-tr^2}-e^{-t})\,\frac{dt}{t}
 \quad(r>0).
\]
Integration in the exponent parameter gives the identity, and every truncation is bounded in absolute value by \(|\log r|\).
The constant term integrates to zero.
The kernel \(e^{-t|z-w|^2}\) has nonnegative quadratic form since, after removing \(e^{-t|z|^2}e^{-t|w|^2}\), the series for \(e^{2t z\cdot w}\) on \(\mathbb R^2\) is a sum of products of matching monomials with nonnegative coefficients.
It converges uniformly on compact sets for fixed \(t\).
Integrate over finite truncations away from zero and use dominated convergence.

Let \(H\) be compact and carry a finite-energy probability.
For clarity we derive the needed equilibrium facts in the form of [Frostman's theorem](#sources).
A probability \(\omega\) of minimum energy exists by weak compactness and lower semicontinuity, the latter following by continuous truncation of the kernel from above.
Its energy is \(V=-\log\operatorname{cap}H\).
Indeed the [Vandermonde expectation bound](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) gives \(I(\omega)\ge V\).
Conversely take empirical probabilities of maximizing \(l\)-point Vandermonde configurations and pass to a weakly convergent subsequence as \(l\to\infty\).
For a kernel capped at \(M>0\), their energies are at most
\[
             M/l-(1-1/l)\log D_l(H),
\]
where \(D_l\) is the maximum Vandermonde product raised to \(2/[l(l-1)]\).
Take the subsequence limit and then \(M\to\infty\) to obtain a probability of energy at most \(V\).

For every finite-energy probability \(\nu\) on \(H\), minimality along \((1-t)\omega+t\nu\) gives \(I(\omega,\nu)\ge V\) by the right derivative at zero if the mutual integral is finite, and the inequality holds also if it is infinite.
Applying this to normalized restrictions of \(\omega\) gives \(U^\omega\ge V\) almost everywhere for \(\omega\), hence equality there by integration.
Lower semicontinuity implies \(U^\omega\le V\) on \(\operatorname{supp}\omega\).
To extend this upper bound, let \(z\) approach a point \(p\) of that support from outside it and choose a nearest support point \(y\) to \(z\).
For every support point \(w\), \(|y-w|\le2|z-w|\).
In \(U^\omega(z)-U^\omega(y)\) the part over \(|w-p|<h\) is thus bounded above by \(\omega(B(p,h))\log2\), and the rest tends to zero for fixed \(h>0\).
Let \(h\downarrow0\), using absence of atoms by finite energy.
The maximum principle off the support and \(U^\omega(z)\to-\infty\) at infinity give the global bound.
In particular
\[
 U^\omega\le V\ \text{everywhere},\qquad
 I(\omega,\nu)=V\ \text{for every finite-energy probability }\nu\text{ on }H .
 \tag{5}
\]

Suppose \(\chi=\chi_+-\chi_-\) has mass one, where \(\chi_\pm\) are positive compactly supported measures, \(\chi_+\) is supported on \(H\), and the kernel is absolutely integrable against \((\chi_++\chi_-)^{\otimes2}\).
The negative term may be supported anywhere.
The kernel is bounded below on compact sets, so (5) also gives absolute integrability of both mutual integrals with \(\omega\).
Consequently
\[
 I(\omega,\chi)\ge V,\qquad
 0\le I(\chi-\omega)=I(\chi)-2I(\omega,\chi)+V,\qquad
 \boxed{\log\operatorname{cap}H\ge-I(\chi)} .
 \tag{6}
\]
The direction of (5) on the support of the subtracted measure is essential.

<a id="intervals"></a>
### The two real intervals

The map \(J(z)=z+z^{-1}\) takes \(|z|>1\) conformally onto the complement of \([-2,2]\) in the finite plane.
Indeed the two inverse roots have product one and a root has modulus one exactly over \([-2,2]\).
The exterior of \(D_\mu\) therefore maps to the complement of
\[
 E=[-2,2]\cup[a,b],\qquad a=2\cosh(2\mu),\quad b=2\cosh(4\mu).
\]
We derive the [classical two-interval formula](#sources) and determine the normalization in the \(z\)-plane directly.

Set \(R(x)=(x^2-4)(x-a)(x-b)\).
Let \(\xi\) be the mean of \(x\) on \((2,a)\) with weight \(dx/\sqrt{R(x)}\), taking the positive square root there.
Thus \(2<\xi<a\).
On \(\mathbb C\setminus E\) take the analytic branch of \(\sqrt{R(z)}\) asymptotic to \(z^2\) at infinity, obtained as the product of the two interval square roots each asymptotic to \(z\).
We claim
\[
 \frac{z-\xi}{\sqrt{R(z)}}=\int_E\frac{d\rho(x)}{z-x},
 \qquad
 d\rho(x)=\frac{|x-\xi|}{\pi\sqrt{|R(x)|}}\,dx\quad(x\in E).
 \tag{7}
\]
On the right and left intervals the upper boundary values of the analytic square root are respectively \(i\sqrt{|R|}\) and \(-i\sqrt{|R|}\).
The lower values have the opposite signs.
Thus the lower value of the quotient minus its upper value is \(2i|x-\xi|/\sqrt{|R(x)|}\) on both intervals.
Cauchy's integral formula around the two slits gives (7), since the small endpoint circles contribute \(O(\sqrt r)\) at radius \(r\) and the quotient vanishes at infinity.
The coefficient of \(1/z\) gives \(\rho(E)=1\).

Write \(p(z)=\int\log|z-x|\,d\rho(x)\).
This potential is continuous, since on either interval the density has at most inverse square root singularities at the ends.
In detail, for fixed \(\mu\) every disk of radius \(h\le1\) has \(\rho\)-mass \(O_\mu(\sqrt h)\), so truncating distances from below at \(h\) changes the integral by at most \(\int_0^h O_\mu(\sqrt t)\,dt/t\).
Off the intervals (7) gives \(dp=\operatorname{Re}\big((z-\xi)\,dz/\sqrt{R(z)}\big)\).
Integrating along horizontal segments just above each interval and passing to the boundary on compact subintervals shows that \(p\) is constant on each interval.
The two constants agree because on \((2,a)\) the analytic square root is \(-\sqrt{R(x)}\) with the latter root positive, and
\[
              \int_2^a\frac{x-\xi}{\sqrt{R(x)}}\,dx=0 .
\]
Endpoint singularities in this integral are integrable.
Denote the common constant by \(\ell\).
For the minimizing probability \(\omega_E\) on \(E\), (5) and continuity of \(p\) give
\[
   -\log\operatorname{cap}E=I(\omega_E,\rho)
       =-\int_E p\,d\omega_E=-\ell .
\]
The zero-mass inequality applied to differences of probabilities also shows directly that \(\rho\) minimizes energy on \(E\).
The function \(g=p-\ell\) is nonnegative by the minimum principle, vanishes on \(E\), and is \(\log|z|-\ell+o(1)\) at infinity.

<a id="disk"></a>
### The disk and the detached segment

Lift \(\rho|_{[a,b]}\) to a measure \(\sigma\) on \(S_\mu\) under the increasing inverse of \(J\).
For \(|w|>1\) put
\[
 G(z,w)=
 \begin{cases}
  \displaystyle\log\left|\frac{z\overline w-1}{z-w}\right|,& |z|>1,\\
  0,& |z|\le1,
 \end{cases}
 \quad
 G\tau(z)=\int G(z,w)\,d\tau(w),\qquad I_G(\tau)=\int G\tau\,d\tau .
\]
We use the value \(+\infty\) on the exterior diagonal.
For \(|z|>1\),
\[
                       g(J(z))=\log|z|-G\sigma(z).
 \tag{8}
\]
In fact \(g(J(z))-\log|z|+G\sigma(z)\) is harmonic throughout this exterior.
The integral over \([-2,2]\) is harmonic there and in the remaining integral
\[
 J(z)-J(r)=(z-r)(z-r^{-1})/z,\qquad r\in S_\mu,
\]
so the terms \(\log|z-r|\) cancel pointwise under integration, leaving harmonic terms even across the slit.
The lifted density has at most inverse square root endpoint singularities because \(J'>0\) on \(S_\mu\), which justifies the integrals on the slit.
The difference is zero on the circle by continuity and bounded at infinity.
Inversion and removal of the bounded singularity give (8) by the maximum principle.
Taking the limit at infinity, using \(J(z)/z\to1\), and then evaluating (8) on the slit gives
\[
 \ell=\int\log r\,d\sigma(r),\qquad G\sigma(r)=\log r\ (r\in S_\mu),
 \qquad I_G(\sigma)=\ell,\qquad G\sigma(z)\le\log^+|z|.
 \tag{9}
\]

Let \(\lambda=d\theta/(2\pi)\) on the unit circle.
For \(|w|>1\) let \(\beta_w\) be the probability there with density
\[
               \frac{d\beta_w}{d\lambda}(u)=\frac{|w|^2-1}{|u-w|^2}.
\]
This is the Poisson kernel at \(v=1/\overline w\) in the unit disk.
For \(|z|>1\), Poisson integration gives \(U^{\beta_w}(z)=-\log|z-v|\).
For \(|z|<1\) write \(|z-u|=|1-\overline z u|\) on the circle and obtain \(U^{\beta_w}(z)=-\log|1-\overline z v|\).
These formulas extend to the boundary by continuity, using the bounded circle density.
Thus the [balayage identity](#sources) in this normalization is
\[
              U^{\delta_w-\beta_w}(z)=G(z,w)-\log|w|.
 \tag{10}
\]
Here \(\delta_w\) is a point mass.
Write \(\beta\tau=\int\beta_w\,d\tau(w)\).

The inequality \(G\sigma(e^{t}u)\le t\) for \(t>0,\ |u|=1\) is an equality at \(t=0\).
Taking the right derivative there gives \(d\beta\sigma/d\lambda\le1\), since differentiating \(G(e^tu,r)\) at zero gives \((r^2-1)/|u-r|^2\) and the slit is separated from the circle.
Hence \(\lambda+\sigma-\beta\sigma\) is a probability on \(D_\mu\).
Its potential is
\[
                     -\log^+|z|+G\sigma(z)-\ell
\]
by (9), (10) and the circle mean of the logarithm.
This is constant \(-\ell\) on \(D_\mu\), so the probability has finite energy and (5) gives
\[
                    L(\mu)=\ell=\int\log r\,d\sigma(r).
 \tag{11}
\]
As for (7), the zero-mass inequality shows it is an equilibrium probability.
This derivation uses the coefficient one of \(J\) at infinity and no factor of two for the outer interval, which has just one preimage outside the disk.

<a id="signed"></a>
### Moving the exterior mass and using the neutral roots

First let \(K\) be a graph as in class 1.
The [power and separation argument of C855 v4](Yin_C_G0855_v4.md#neutral-root-energy-for-the-original-rotated-polynomial) applies with its rotation set \(\{0\}\) and \(m=\mu\).
In that notation the polynomial to which the discriminant bound applies is
\[
             \prod_{i=1}^d(z-\alpha_i^2)(z-\alpha_i^4)
                        =z^{2d}A(1/z)B(1/z).
\]
It is monic integral and squarefree of degree \(n\), with total logarithmic measure \(6\mu\) and \(N\) neutral roots.
Indeed each power has degree \(d\) since any coincidence of powered conjugates would, after a Galois permutation, give two conjugates of largest modulus.
The two full orbits are disjoint since their largest moduli differ.

Take the probability \(\nu_0\) averaging the \(N\) [local measures of DC6–DC8](Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) at the neutral roots.
For a root \(b_i\) take the stopped path of radius \(\min(\mu,\min_{j\ne i}|b_i-b_j|)/(8n)\) and lift the projected interval's arcsine probability as there.
The graph hypothesis supplies each path.
The [nearest-distance bound DC5](Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) and the [full discriminant estimate DC9](Yin_C_G0855_v4.md#neutral-root-energy-for-the-original-rotated-polynomial) give exactly
\[
       I(\nu_0)\le\epsilon,\qquad
       \operatorname{supp}\nu_0\subset K\cap\{z:\big||z|-1\big|\le\mu/(8n)\}.
 \tag{12}
\]
In (1), \(312n\mu=52n\cdot6\mu\) and \(8N+12\) counts the ordered pairs of distinct roots involving at least one of the four nonneutral roots.

The component of \(e^{4\mu}\) contains a path to another branch point, whose modulus is at most \(e^{2\mu}\).
Choose the first time on this path at which the modulus equals \(r\), for each \(r\in S_\mu\).
These times are monotone in \(r\), so the selected points \(w(r)\) form a Borel map, even if the path initially moves outward.
Push \(\sigma\) forward by this map to \(\tau\).
Then \(\tau\) is carried by \(K\), \(|w(r)|=r\), and \(\int\log|w|\,d\tau(w)=L(\mu)\).
For \(|z|,|w|>1\),
\[
 G(z,w)=\frac12\log\left(1+
              \frac{(|z|^2-1)(|w|^2-1)}{|z-w|^2}\right).
\]
Thus \(G(z,w)\le G(|z|,|w|)\) and (9) gives
\[
       0\le G\tau(z)\le G\sigma(|z|)\le\log^+|z|,\qquad
       I_G(\tau)\le I_G(\sigma)=L(\mu).
 \tag{13}
\]
The Poisson density of \(\beta\tau\) is also at most one, since at each fixed radius its kernel is largest when the angles agree, so it is bounded by the density of \(\beta\sigma\) at \(1\).

Write \(\gamma=\tau-\beta\tau\).
By (10) and (13),
\[
 U^\gamma=G\tau-L(\mu),\qquad I(\gamma)=I_G(\tau),\qquad
 I(\nu_0,\gamma)\le-L(\mu)+\frac{\mu}{8n}.
 \tag{14}
\]
For the middle equality use the zero total mass of \(\gamma\) and \(G\tau=0\) on the circle.
For the last inequality use (12) and \(\log(1+t)\le t\).
All pairings are absolutely integrable.
Indeed \(\tau\) has finite energy by (13) since \(|z\bar w-1|\) is bounded above and bounded away from zero for \(z,w\in\operatorname{supp}\tau\).
The supports of \(\tau\) and \(\nu_0\) are separated since \(e^{2\mu}>1+\mu/(8n)\).
The circle measure \(\beta\tau\) has bounded density and the integral of the absolute logarithmic kernel against such a measure is bounded on compact sets by the circle mean formula and the bound on the positive part of \(\log|z-u|\).

Use (6) on \(H=K\) with \(\chi_+=\nu_0+\tau\) and \(\chi_-=\beta\tau\).
The signed trial has mass one and
\[
 I(\nu_0+\gamma)=I(\nu_0)+2I(\nu_0,\gamma)+I(\gamma)
          \le\epsilon-L(\mu)+\frac{\mu}{4n}.
\]
This proves (2) in class 1.
Only the unweighted neutral-root estimate is needed, since the negative circle charge is allowed in (6).

<a id="compact"></a>
### Admissibility and passage to compact sets

Every point of \(\mathcal B\) is a simple zero or pole of \(F^2\).
Consequently no such point belongs to an admissible exterior domain, and the continued square root is nonzero throughout that domain.
Its reciprocal is the unrotated radical of [C855 v5](Yin_C_G0855_v5.md#statement), so the two admissibility conditions agree.

For a graph in class 2, the [filling and joining argument of C855 v5](Yin_C_G0855_v5.md#argument) supplies a graph in class 1 of capacity at most \(\operatorname{cap}K\).
Specifically, filling bounded faces preserves capacity by the maximum-modulus principle for each Vandermonde coordinate.
The filled set contains \(\mathcal B\), and a loop in the exterior around a component containing just one branch point would change the sign of \(F\).
Joining the branch points and graph components within each filled component as there gives the required graph.
This proves (2) in class 2.

For class 3 use the [dyadic approximation and continuity proof of C855 v6, AC3–AC4](Yin_C_G0855_v6.md#argument).
The finite unions of closed dyadic squares of side \(2^{-j}\) meeting \(K\) decrease to \(K\).
Their polygonal boundaries have the same respective capacities and are admissible graphs because their unbounded complementary domains lie in the given exterior domain.
The right side of (2) is independent of \(j\).
Passing to the limit of capacities gives the same positive lower bound \(\exp(L(\mu)-\delta)\) for \(\operatorname{cap}K\).

To see admissibility of \(D_\mu\), take any closed curve in its exterior.
Its winding number about branch points is constant on each of the two connected components of \(D_\mu\).
Each component contains equally many zeros and poles of \(F^2\), one of each on \(S_\mu\) and \(d-1\) of each in the disk.
The total change of argument of \(F^2\) along the curve is therefore zero.
This gives a single-valued holomorphic square root with the required value at infinity.
The graph
\[
          \partial\mathbb D\ \cup\ S_\mu\ \cup\ [e^{-4\mu},e^{-2\mu}]
\]
belongs to classes 1 and 2, has the same exterior and lies in \(D_\mu\).
This gives the upper bounds for the infima in (3).

For the error in (3) use [C855 v4, DC4](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces),
\[
                \mu\ge\frac1{2400}
                          \left(\frac{\log\log d}{\log d}\right)^3
                   \quad(d\ge55).
 \tag{15}
\]
This is the [C147 v5 numerical consequence](Yin_C_G0147_v5.md#reuse-and-source-scope) of [Smy08, printed p. 326, (11)](../audits/literature/Smy08/Yin_U001.md#smy08-u001), at the retained statement and applicability scope.
Indeed for \(d\ge55\), \(\log d>4,\ \log\log d>1\) and \(153600<55^3\), so
\[
 \log(32n/\mu)\le\log(153600d)+3\log\log d\le7\log d.
\]
Use \(N\ge d,\ \log n\le2\log d,\ L_0<5,\ 8N+12\le9N\) and \(\mu\le1\) in (1).
The four numerator terms divided by \(N^2\) are at most \(7\log d/d,\ 104\log d/d,\ 624/d,\ 45/d\), respectively.
The remaining terms total at most \(1/d\).
This proves (3).
Equation (15) makes \((\log d)/d=o(\mu^j)\) for every fixed \(j>0\) as \(d\to\infty\).

<a id="expansion"></a>
### The small-measure expansion

Set \(s=\mu^2\), \(X(t)=2\cosh(\mu\sqrt t)\), so \(X(4)=a,\ X(16)=b\), and define
\[
 W(t)=\prod_{p\in\{4,16\}}
           \left(\frac{X(t)-X(p)}{s(t-p)}\right)^{-1/2}
\]
using the continuous divided difference at \(p\).
On \(0\le t\le16\) the power series gives uniformly
\[
 \begin{aligned}
 X(t)&=2+st+s^2t^2/12+O(s^3),\\
 \frac{X(t)-X(p)}{s(t-p)}&=1+s(t+p)/12+O(s^2),\\
 W(t)&=1-s(t+10)/12+O(s^2).
 \end{aligned}
 \tag{16}
\]
For uniformity in the second line, the divided difference of \(t^j\) is bounded by \(j16^{j-1}\), which is summable after multiplication by the coefficients \(2s^{j-1}/(2j)!\) for \(0<s\le1\).
Thus the expansion remains uniform up to all integration endpoints.

Write \(\mathbb E_0\) for expectation under the probability proportional to
\[
                 \frac{dt}{\sqrt{t(4-t)(16-t)}}\quad(0<t<4)
\]
and put \(q=\mathbb E_0 t\).
Since \(dX/\sqrt{X^2-4}=\mu\,dt/(2\sqrt t)\), the gap condition defining \(\xi\) before (7) gives
\[
 \xi=2+\frac{\mathbb E_0[(X-2)W]}{\mathbb E_0 W}
     =2+sq+s^2q^2/12+O(s^3).
 \tag{17}
\]
Indeed the numerator after subtracting the constant is \(sq-10s^2q/12+O(s^3)\) by (16), and the denominator is \(1-s(q+10)/12+O(s^2)\).

On the outer interval, \(\log J^{-1}(X(t))=\mu\sqrt t\).
Using (7) and (11) gives the exact integral
\[
 L(\mu)=\frac1{2\pi}\int_4^{16}
             \frac{(X(t)-\xi)W(t)}{\sqrt{(t-4)(16-t)}}\,dt .
 \tag{18}
\]
Here the factor \(\mu\sqrt t\) cancels the \(\sqrt t\) in the differential and the two divided differences contribute \(1/s\).
The numerator is
\[
    s(t-q)+\frac{s^2}{12}\big(t^2-q^2-(t-q)(t+10)\big)+O(s^3)
    =s(t-q)+\frac{s^2}{12}(t-q)(q-10)+O(s^3).
\]
The remaining weight has mass \(\pi\) and mean \(10\) by the substitution \(t=10+6\cos u\).
Hence
\[
 L(\mu)=\frac{10-q}{2}s-\frac{(10-q)^2}{24}s^2+O(s^3).
\]
Finally \(t=4\sin^2 u\) in the gap weight gives
\[
 q=4\,\frac{\displaystyle\int_0^{\pi/2}
                   \frac{\sin^2 u\,du}{\sqrt{1-\sin^2 u/4}}}
                 {\mathbf K(1/2)}
   =16\left(1-\frac{\mathbf E(1/2)}{\mathbf K(1/2)}\right).
\]
One has \(q<4\), and \(q>2\) because the symmetric arcsine weight on \((0,4)\) is multiplied by the strictly increasing function \((16-t)^{-1/2}\), as is seen by pairing \(t\) with \(4-t\).
This proves (4), and (3) with (15) absorbs the degree error into \(o(\mu^6)\) on the stated sequences.

<a id="sources"></a>
## Sources and limits

The following sources identify the classical statements used in developing the argument.
Their indicated statements and normalizations were checked by the delegate.
The proofs of the relevant special cases are given above.

- SS25, Klaus Schiefermayr and Olivier Sète, [*Walsh's Conformal Map onto Lemniscatic Domains for Several Intervals*](https://doi.org/10.1007/s00365-024-09702-3), Constructive Approximation 62 (2025), 565–590, Lemma 4.1, Theorem 4.2 (4.6)–(4.9) and Remark 4.6.
  The four endpoints here are \(-2,2,a,b\), and their monic numerator is \(x-\xi\).
- Saf10, E. B. Saff, [*Logarithmic Potential Theory with Applications to Approximation Theory*](https://arxiv.org/pdf/1010.3760v1), arXiv:1010.3760v1, Theorems 1.9, 1.12 and 3.1, (3.1)–(3.2), Example 3.6 and the balayage discussion (3.14)–(3.22), including Example 3.8.
  The exterior correction in (10) has the constant \(-\log|w|\) for the original charge minus the swept charge.
- FMT24, L. Frerick, J. Müller and T. Thomaser, [*A Fourier Integral Formula for Logarithmic Energy*](https://doi.org/10.1007/s11118-024-10125-9), Potential Analysis 61 (2024), 685–699, Remark 3 following Corollary 5.
  Its nonnegative energy on measures of mass zero uses \(\log(1/|z-w|)\), the sign used in (6).

The fixed project inputs are the capacity convention, the power and discriminant estimates through DC9, the graph and compact reductions and the arithmetic bound (15), with the precise uses linked above.
No new check of the original Dobrowolski proof is claimed.
The comparison covers only the single unrotated radical of an actual Salem minimal polynomial.
It makes no assertion of attainment by \(D_\mu\), existence of a shrinking Salem sequence or a uniform positive lower bound for total Mahler measure in the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision detached-segment

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:12 |
| status | proved |
| reason | The exterior measure can be transported without increasing its Green energy. Sweeping it to the circle with negative sign leaves only the unweighted neutral-root estimate. The two real intervals give the fourth-order term with the stated elliptic modulus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Capacity comparison](#statement) | All three classes, explicit errors and the fourth-order expansion, including the conditional sequence assertion. The heading was clarified after review to leave a unique statement anchor. |
| argument | [Equilibrium](#energy) | Finite energy, signs and unrestricted support of the negative charge. |
| argument | [Real intervals](#intervals) | Densities, gap mean and normalization. |
| argument | [Exterior measure](#disk) | Green energy and Poisson sweep. |
| argument | [Transport](#signed) | Neutral average and signed comparison. |
| argument | [Compact sets](#compact) | Filling, approximation, upper examples and degree error. |
| argument | [Expansion](#expansion) | Divided differences and both elliptic coefficients. |
| dependency | [Actual root estimates](Yin_C_G0855_v4.md#neutral-root-energy-for-the-original-rotated-polynomial) | DC4–DC9 with one rotation, including their stated arithmetic source limits. |
| dependency | [Graph transfer](Yin_C_G0855_v5.md#argument) | Filling and monodromy. |
| dependency | [Outer approximation](Yin_C_G0855_v6.md#argument) | Nested squares and continuity. |
| dependency | [Square root](Yin_C_G0858_v8.md#statement) | Power convention and germ. |
| dependency | [Harmonic function](Yin_C_G0858_v10.md#harmonic) | The distinction between the nodal set and the comparison set. |
| support | [Classical formulas](#sources) | Special cases proved directly above with the comparisons indicated. |
| review | [Independent finding](../audits/reviews/Yin_R_G1530_v1.md#finding) | Whole mathematical argument, constants and inspected sources. |

## Current assessment

[Selected decision](#decision-detached-segment)
