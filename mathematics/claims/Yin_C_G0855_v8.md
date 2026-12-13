---
author: Yin
---

# Adjoining the unit disk to an algebraic branch cut

<a id="statement"></a>
## Exterior data and an error depending on the degree

Let \(S\in\mathbb Z[z]\) be monic and squarefree of even degree \(n\ge2\), with total logarithmic [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(u=m(S)\).
Suppose an exterior germ is a square root of a rational function with simple zeros or simple poles at all the roots of \(S\), no other finite zeros or poles, and value one at infinity.
The rational function here has value one at infinity, so its numerator and denominator have equal degree.
A compact plane set \(K\) is admissible if the germ continues holomorphically and single-valuedly over the unbounded component of the complement.
Write \(D=\{|z|\le1\}\) and use [logarithmic capacity equal to transfinite diameter](Yin_C_G0855_v2.md#sources-and-proof-interfaces).
For every admissible \(K\),
\[
 \boxed{
 0\le \log\operatorname{cap}(K\cup D)-\log\operatorname{cap}K
       \le \epsilon(n,u)
       :=\frac{\log(32n)+26\log n+54u+3/4}{n}.}                    \tag{1}
\]
In particular there is no condition on the number of roots on the circle, or on how close the other roots are to it.

**Definition.**
Put \(\mathcal E=\{\beta:S(\beta)=0,\ |\beta|>1\}\).
Define \(L(\mathcal E)\) as the infimum of \(\log\operatorname{cap}H\) over compact \(H\supset D\) such that the unbounded complementary domain contains no point of \(\mathcal E\) and on every closed piecewise smooth curve in that domain the sum of the winding numbers about \(\mathcal E\), each reduced by the winding number about zero, is even.
Set \(C=\inf_{K\ {\rm admissible}}\log\operatorname{cap}K\).
Then
\[
             0\le L(\mathcal E)-C\le\epsilon(n,u).                  \tag{2}
\]
The problem defining \(L\) uses only the exterior points, with no choice of signs for the exponents.

For an explicit lower bound, list the numbers \(\log|\beta|\) for \(\beta\in\mathcal E\) in decreasing order with repetitions.
If the count is odd, append zero.
Denote the list by \(b_1\ge b_2\ge\cdots\ge b_{2s}\ge0\), and set
\[
 T=D\cup\bigcup_{j=1}^s [e^{b_{2j}},e^{b_{2j-1}}],
 \qquad
 E=[-2,2]\cup\bigcup_{j=1}^s
               [2\cosh b_{2j},2\cosh b_{2j-1}] .
\]
Then
\[
 \boxed{
 L(\mathcal E)\ge \log\operatorname{cap}T
      =\log\operatorname{cap}E
      \ge \log\left(1+\tfrac12\sum_{j=1}^s
                 (\cosh b_{2j-1}-\cosh b_{2j})\right).}             \tag{3}
\]
The first inequality is an equality if all exterior points lie on one ray.
The expression on the right can vanish, for instance if every exterior radius occurs an even number of times.

The main research agent for Yin developed this argument on 2026-12-12 UTC for the [integral square-root investigation](../strategies/Yin_S_G0009.md#route).
It uses the [signed trial measure from the Salem comparison](Yin_C_G0855_v7.md#energy).
Averaging local measures at **all** the roots keeps the full discriminant and permits an arbitrary exterior geometry.
The circle charge needed to compare the two equilibria follows from testing the potential of the larger compact set inside the disk.

<a id="disk"></a>
## The circle part of an equilibrium measure

Write \(U^\eta(z)=\int\log(1/|z-w|)\,d\eta(w)\) and \(I(\eta,\nu)=\int U^\eta\,d\nu\), with \(I(\eta)=I(\eta,\eta)\).
Let \(\lambda\) be normalized arclength on the unit circle.
Thus \(U^\lambda=-\log^+|z|\).
For any compact \(H\supset D\) let \(\omega\) be an equilibrium probability, \(l=\log\operatorname{cap}H\).
Use [the equilibrium and signed inequalities (5)–(6)](Yin_C_G0855_v7.md#energy), which require only a compact set supporting a finite-energy probability.
They give
\[
 U^\omega\le-l,\qquad
 I(\omega,\nu)=-l\quad\text{for every finite-energy probability on }H.
                                                                         \tag{4}
\]
In particular the potential is \(-l\) almost everywhere for area on the open disk, by normalized area there.
Every normalized restriction of area to a positive-area subset also has finite energy by local integrability of the logarithm.
In fact \(U^\omega=-l\) throughout the open disk, by the super-mean inequality and the upper bound.
To see that \(\omega\) places no mass there, take the circular mean of this constant potential at any radius \(0<r<1\) and subtract the value at zero.
By the circle mean of the logarithm the difference is
\(-\int_{|w|<r}\log(r/|w|)\,d\omega(w)\), so every such disk has mass zero.
The kernel is bounded below on the compact supports, justifying the iterated integrals.
In particular
\[
                        \int\log|w|\,d\omega(w)=l .                 \tag{5}
\]

Let \(\sigma\) be the restriction of \(\omega\) to \(|w|>1\).
For \(w\) there let \(\beta_w\) be the [Poisson probability](Yin_C_G0855_v7.md#disk) at \(1/\overline w\) on the circle and put \(\beta\sigma=\int\beta_w\,d\sigma(w)\).
Then
\[
             \omega|_D+\beta\sigma=\lambda .                       \tag{6}
\]
Indeed expanding the constant potential for \(|z|<1\) in the uniformly convergent series for \(\log(1-z/w)\) on smaller disks gives \(\int w^{-j}\,d\omega(w)=0\) for \(j\ge1\).
On the circle the mean of \(v^{-j}\) against \(\beta_w\) is \(w^{-j}\).
Thus the probability on the left has all its nonconstant Fourier coefficients zero, using conjugation for the remaining signs.
Trigonometric polynomial density gives (6).
In particular \(\lambda-\omega|_D\) is positive even when the exterior support accumulates at the circle.

<a id="trial"></a>
## The disk comparison using all roots

Let \(K'\) be any compact set supporting a finite-energy probability \(\nu\).
Apply (4)–(6) to \(H=K'\cup D\).
The signed trial \(\chi=\nu+\omega-\lambda\) is the difference of the positive measure \(\nu+\sigma\) carried by \(K'\) and the positive measure \(\beta\sigma\) on the circle.
Its mass is one.
The integrals of the absolute logarithmic kernel against all required pairs are finite by (4), the bounded circle potential on compact sets, finite self-energies and the lower bound on the kernel.
Now \(I(\lambda)=0,\ I(\omega)=-l,\ I(\omega,\lambda)=I(\omega,\nu)=-l\), whence
\[
  -\log\operatorname{cap}K'\le I(\chi)
   =I(\nu)-l+2\int\log^+|z|\,d\nu(z).                               \tag{7}
\]
This is the signed inequality at \(K'\), without any condition that \(\lambda\) be carried by \(K'\).

First take a finite polygonal graph containing the roots of \(S\), in which the component of each root contains another root, as \(K'\).
For the roots \(\beta_i\), set \(r_i=\min(1,\min_{j\ne i}|\beta_i-\beta_j|)/(8n)\).
Average the [local probabilities of DC6–DC8](Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) with path radius \(r_i\) to obtain \(\nu\) on this graph.
Their construction only uses a path from each root to another and the displayed radii, with the cap on the numerator set to one.
The sum of the ordered off-diagonal root energies is \(-\log|\operatorname{disc} S|\le0\).
The cross terms of the local probabilities exceed their corresponding root energies by at most \(1/(2n)\) each.
The diagonal bound and [DC5](Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) therefore give
\[
 I(\nu)\le\frac{\log(32n)+26\log n+52u}{n}+\frac1{2n},
 \qquad
 \int\log^+|z|\,d\nu(z)\le\frac{u}{n}+\frac1{8n}.
\]
The second inequality uses the Lipschitz constant one of the positive logarithm of the radius.
Substitution in (7) proves the upper bound of (1) on this graph.

For any admissible \(K\), use [the decreasing finite unions of closed dyadic squares](Yin_C_G0855_v6.md#argument) meeting \(K\).
Their boundaries are admissible finite polygonal graphs.
For each union \(K_j\), fill all bounded complementary components.
All roots of \(S\) lie in the filled set because no simple zero or pole is possible in the domain of holomorphic continuation of the square root.
Every filled component containing a root contains at least two by the [outer loop argument](Yin_C_G0855_v5.md#argument), since an isolated single branch point would reverse the sign.
The same joining argument there gives a finite polygonal graph \(K'_j\) between the boundary of \(K_j\) and its filling which contains the roots in components as required.
Filling and taking the boundary preserve capacity by the maximum-modulus principle for each Vandermonde coordinate.
These equalities persist after union with \(D\), since a bounded complementary component of the boundary remains outside the unbounded complement after adjoining \(D\).
Thus the bound for \(K'_j\) gives the bound for \(K_j\).
It passes to \(K\) using [decreasing continuity](Yin_C_G0855_v6.md#argument) for both sequences, first in the form
\(\operatorname{cap}K_j\ge e^{-\epsilon(n,u)}\operatorname{cap}(K_j\cup D)\).
This also proves positivity of \(\operatorname{cap}K\).
The lower bound of (1) is monotonicity.

A set containing the disk is admissible precisely under the exterior condition defining \(L(\mathcal E)\).
In fact continuation along a closed curve multiplies the square root by the sign given by the sum of the root winding numbers modulo two.
The signs of the simple orders agree modulo two.
For points inside or on the disk that winding number is zero if the curve has index zero about the disk.
For general curves the **total** number of roots on or inside the disk has the parity of \(|\mathcal E|\).
All points of the disk have the same winding number.
Thus the indicated subtraction of the index about zero for each exterior term gives the correct parity even when the number of exterior points is odd.
The even condition suffices by path continuation, since the complement under consideration is connected and contains no zero or pole.
Every admissible \(K\) remains admissible upon adjoining \(D\), so taking infima in (1) gives (2).

<a id="radial"></a>
## Projecting to a collection of radii

Fix a competitor \(H\) for \(L(\mathcal E)\) and fill the bounded complementary domains.
It still has the same capacity and now contains all the exterior points.
Each circle of radius \(r>1\) whose logarithm lies strictly between \(b_{2j}\) and \(b_{2j-1}\), and differs from each listed entry, meets this filled set.
Otherwise the circle would be in the unbounded complement with an odd number of exterior points beyond it, violating the winding condition.
The exterior endpoints also meet the filled set by the presence of the prescribed points.
At radius one the disk is available.
When all exterior points are on the same ray the rotated \(T\) is admissible by pairing consecutive points, with the last point connected to the disk if necessary.
In detail the two winding numbers in each pair are equal, and the final unpaired index, if present, equals the disk index.
The required condition follows after subtracting the disk index.

For the comparison in general, take the equilibrium probability \(\omega_T\) on \(T\), its exterior part \(\sigma\), and \(l_T=\log\operatorname{cap}T\).
The measure \(\sigma\) is on the positive ray.
Using (5) and (6),
\[
 \omega_T=\lambda+\sigma-\beta\sigma,\qquad
 \int\log r\,d\sigma(r)=l_T,\qquad I(\sigma-\beta\sigma)=l_T.
\]
The energy follows by expanding \(I(\omega_T-\lambda)\) and using (4).

Select in the filled set a point \(w(r)\) on each of the prescribed exterior radii.
For example choose the smallest angle in \([0,2\pi]\), which is Borel since the radii admitting an angle in any closed initial segment form a relatively closed set by compactness.
Let \(\tau\) be the image of \(\sigma\) by this selection.
It has finite energy since \(|w(r)-w(s)|\ge|r-s|\).
Also \(\beta\tau\le\lambda\).
Indeed the Poisson density at any point for a source at radius \(r\) is at most \((r+1)/(r-1)\), its value for the unrotated source at the point \(1\).
The integral of this bound against \(\sigma\) is at most one by (6).
Here the integrated Poisson density of \(\beta\sigma\) is lower semicontinuous by Fatou's lemma, so its almost everywhere bound one holds also at \(1\).
This handles supports approaching the disk.

For either \(\rho=\sigma\) or \(\rho=\tau\), (10) of [the disk calculation](Yin_C_G0855_v7.md#disk) gives
\[
 I(\rho-\beta\rho)
    =\iint \tfrac12\log\left(1+
         \frac{(|z|^2-1)(|w|^2-1)}{|z-w|^2}\right)d\rho(z)d\rho(w).
\]
Indeed the potential of the difference is the exterior Green integral minus \(\int\log|w|\,d\rho(w)\) and equals that constant with a minus sign on the circle.
The logarithmic pairings are absolutely integrable by the two finite self-energies and domination of the swept measures by \(\lambda\).
Thus the displayed integral for \(\tau\) does not exceed the one for \(\sigma\), by the distance inequality.
The probability \(\lambda+\tau-\beta\tau\) is carried by the filled set and its energy is at most
\[
                   0-2\int\log|w|\,d\tau(w)+l_T=-l_T .
\]
This proves the first inequality of (3) and completes the equality case for one ray.

<a id="real"></a>
## Capacity after the Joukowski map

Use \(J(z)=z+1/z\) on \(|z|\ge1\).
It maps the circle and the indicated real intervals onto \(E\).
Let \(\rho=J_*\omega_T\), using the absence of mass in the open disk.
For \(|z|\ge1\) the identity
\[
             |J(z)-J(w)|=|z-w|\,|1/z-w|/|w|
\]
gives
\[
              U^\rho(J(z))
          = U^{\omega_T}(z)+U^{\omega_T}(1/z)+l_T\le-l_T
\]
by (4) and (5).
This gives finite energy of \(\rho\).
Lift an equilibrium probability of \(E\) to \(T\) by taking the upper semicircle over \([-2,2]\) and the larger real inverse over the real values above two.
Call the lift \(\nu\).
It has finite energy since \(|J(z)-J(w)|\le2|z-w|\) on this region.
The image of \(\nu\) under \(z\mapsto1/z\) also has finite energy on \(D\), since the denominator \(|zw|\) in the difference quotient is bounded above.
Integrate the displayed identity in \(z\) against \(\nu\).
By (4) on \(T\) the right side is \(-l_T\), and by [the general form of (4) for a compact set supporting a finite-energy probability](Yin_C_G0855_v7.md#energy) on \(E\) the left side is \(-\log\operatorname{cap}E\).
This proves the capacity equality without a regularity requirement at a touching endpoint.

Let \(a\) be the length of \(E\).
Translate its nondegenerate interval components next to one another in their order, ignoring isolated points.
The inverse map from an interval of length \(a\) to these components only increases distances, with either adjacent choice at each junction.
Lifting the [arcsine probability](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) by that map gives energy at most \(\log(4/a)\).
The intervals in the definition of \(E\) have disjoint interiors, so
\(a=4+2\sum_j(\cosh b_{2j-1}-\cosh b_{2j})\).
This proves (3).

For the classical comparisons see Baernstein and Solynin, [Theorem A (6.3) and Lemma 1 (6.9)](https://ems.press/content/serial-article-files/38410#page=16) on circular symmetrization and the length bound, and Rubin, [(36)](https://lucris.lub.lu.se/ws/portalfiles/portal/196743672/Avhandling_Olof_Rubin_LUCRIS.pdf#page=47) on the transformation of capacity.
The [source comparison in R1533](../audits/reviews/Yin_R_G1533_v1.md#finding) gives the precise specializations and the Fourier density and Fatou references used for (6) and the radial comparison.
The arguments here prove the three capacity comparisons directly.

<a id="powers"></a>
## Application to a reciprocal minimum

For the [square determinant](Yin_C_G0858_v10.md#statement) take \(S(z)=z^{2d}P_2(1/z)P_4(1/z)\).
Here \(n=2d\), \(u=6m(P)\), \(C\) is [the minimum denoted by \(C_X\)](Yin_C_G0858_v11.md#statement), and the list in (3) contains twice and four times each positive logarithm of a root modulus of \(P\).
The same reasoning applies to every full power, with the logarithms and the total measure multiplied by the power and the angles multiplied modulo \(2\pi\).
The degree and disjointness assumptions there make all these branch sets simple.
The argument controls the absolute error of discarding the interior and circle branch data.
It gives no positive uniform lower bound for the right side of (3).
At power \(k\) the error allowed in (1) is \(O((\log d+k\,m(P))/d)\).
Even in the range \(k\,m(P)=O(\log d)\), an allowance of order \((\log d)/d\) need not be small compared to a sum of squares of many small radial logarithms.
In particular it does not resolve the [unrestricted gap](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision all-roots

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:36 |
| status | proved |
| reason | The larger equilibrium measure restricted to the disk is dominated by circle measure. Its difference from that circle measure gives the signed comparison using all the roots. Winding parity and angular projection then supply the real intervals. The clarified error keeps the full contribution of every power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Adjoining a disk](#statement) | All compact admissible cuts, exact error, exterior parity including odd counts, radial estimate and one-ray equality. |
| argument | [Circle sweep](#disk) | No interior mass, harmonic moments and domination. |
| argument | [All roots](#trial) | Discriminant, local energies, bounded faces and decreasing approximation. |
| argument | [Radial comparison](#radial) | Endpoints, angular selection, mass near the circle and Green energy. |
| argument | [Joukowski transform](#real) | Mutual energies for both sets and the real-set length bound. |
| argument | [Full powers](#powers) | Every positive exponent with its own total measure. |
| dependency | [Equilibrium and signed measures](Yin_C_G0855_v7.md#energy) | General finite-energy form, also for the real set. |
| dependency | [Poisson sweep](Yin_C_G0855_v7.md#disk) | The single-source identity with its constant. |
| dependency | [Discriminant and local arcs](Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | DC5–DC8 and the interval argument on all roots. |
| dependency | [Graph joining](Yin_C_G0855_v5.md#argument) | Filling and sign monodromy. |
| dependency | [Continuity](Yin_C_G0855_v6.md#argument) | Compact polygonal neighborhoods. |
| dependency | [Square root](Yin_C_G0858_v10.md#statement) | Germ and attainment in the power application. |
| review | [Independent finding](../audits/reviews/Yin_R_G1533_v1.md#finding) | Whole proof, classical comparisons, general equilibrium reference and power-scale qualification, now explicit in the text. |

## Current assessment

[Selected decision](#decision-all-roots)
