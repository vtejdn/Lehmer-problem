---
author: Yin
---

# Exceptional crossings in disjoint arcs for a reciprocal sum

<a id="origin"></a>
## Question and scope

On 28 December 2026 UTC I investigated the [integral inverse in S42](../strategies/Yin_S_G0042.md#mechanism) in working draft D86 as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [single-scale arc test](Yin_C_G0961_v5.md#statement) counts the interior roots separately and can charge the whole circle list for one crowded arc.
Here the [prediction argument for circle nodes](Yin_C_G0917_v80.md#comparison) gives a sum over disjoint arcs of different lengths.
It allows an arbitrary number of interior roots by including their arguments in the same list.
The extra radial cost uses only the total logarithmic measure.

<a id="statement"></a>
## The disjoint arcs

Take the [real monic seed and reduced pair of C961 v4](Yin_C_G0961_v4.md#statement),
\[
 D=z^nQ+\epsilon Q^*,\qquad \epsilon=\pm1,\qquad n\ge1.
\]
Thus the unit-circle factors of the seed have already been divided out with their multiplicities.
Use its multiset \(E\) of all open disk roots of \(D\) with multiplicity and \(b_\xi\) copies of each exceptional circle root \(\xi\).
In particular \(b_\xi=1\) at a simple negative crossing and \(b_\xi=0\) at a simple positive crossing.
There are no zero nodes.
Write \(m\) for the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), \(d\sigma\) for probability arclength and
\[
 L=n+t,\qquad A_t=\sum_{0\le j<t}|[z^j]Q/D|,\qquad t\in\mathbb Z_{\ge0}.
\]

For an integer \(M\ge1\) and a multiset \(Z\) of nonzero points in the closed disk, put
\[
 \mathcal P_M(Z)=\sup_{\mathcal I}\sum_{I\in\mathcal I} k_I^2.
\]
Here the arcs in \(\mathcal I\) are disjoint, half-open, of lengths \(k_I/M\) in turns, and each contains the arguments of at least \(k_I\) members of \(Z\), with \(1\le k_I\le M\) integral.
Count all occurrences, including points on a common ray.
Allow the empty family and a single full circle.
For circle sets of size at most \(M\) this agrees with [C917 v80](Yin_C_G0917_v80.md#occupancy).

Let \(L\ge2\) and \(L/2\le M<L\) be integral.
Delete \(a\le(L-M)/4\) occurrences from \(E\) arbitrarily, leaving \(Z\).
If \(|Z|<M\), then
\[
 \boxed{\quad
 \int\log^+|Q/D|\,d\sigma
 \ \ll\ 1+\log(1+A_t)
       +\frac{\mathcal P_M(Z)+a^2+L m(D)}{L-M}.
 \quad}                                                               \tag{1}
\]
The constant is absolute.
If \(|Z|\ge M\), we have \(\mathcal P_M(Z)=M^2\) directly.

Now impose the [arithmetic and visibility hypotheses](Yin_C_G0961_v4.md#arithmetic) on the original pair before cancellation.
Thus the original output is integral, some positive integer \(b\) clears the seed coefficients and some disk root survives as a pole of \(Q/D\).
Suppose that \(b\) and \(B_t=(\sum_{0\le j<t}|[z^j]Q/D|^2)^{1/2}\) remain bounded.
On every sequence with \(m(D)\to0\) and \(L\to\infty\), for each fixed \(0<\delta<1/2\), uniformly for \(L/2\le M\le(1-\delta)L\) and \(a=O(\sqrt L)\), we obtain
\[
                  \boxed{\quad \mathcal P_M(Z)/L\longrightarrow\infty .\quad}       \tag{2}
\]
Indeed \(bQ/D\) has integer Taylor coefficients by the original constant term \(\pm1\), so \(A_t\le b B_t^2\).
If (2) fails, then along a subsequence \(|Z|<M\) and (1) bounds the positive logarithmic integral of \(bQ/D\).
The [passage to boundary values for this rational function](Yin_C_G0961_v4.md#arithmetic) and [C147 v201](Yin_C_G0147_v201.md#poles) contradict the positive sum of the disk pole logarithms tending to zero.
That sum is at most \(m(D)\) by reciprocity.

One can require every arc used for (2) to have \(k_I\) larger than any fixed constant \(C\).
The others contribute at most \(CM\) since the arcs are disjoint.
For both [canonical half-degree seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) a quantitative strengthening appears [below](#canonical).

<a id="logarithmic"></a>
## Using a mean instead of a supremum

Let \(H\) be a nonzero nonnegative trigonometric polynomial with frequencies of modulus below \(L\).
Require the [vanishing orders of C961 v4](Yin_C_G0961_v4.md#statement), namely the multiplicity in \(E\) at each interior node and twice that multiplicity at each circle node, using the Laurent extension.
Set
\[
 \Gamma(H)=\log\int H\,d\sigma-\int\log H\,d\sigma.
\]
As in the [return to the integer series in C147 v285](Yin_C_G0147_v285.md#proof), we can use this scale invariant loss.
Here the proof allows several interior poles and a nonempty prefix.
Specifically,
\[
              \int\log^+|Q/D|\,d\sigma
                 \le \Gamma(H)+\log(1+A_t)+O(1).                      \tag{3}
\]

Normalize \(\int H\,d\sigma=1\).
Use \(G=Hz^nQ/D\), its strictly negative part \(U\) at zero, \(U^\dagger(z)=\overline{U(1/\bar z)}\) and \(V=G-U+U^\dagger\).
By the [local argument of C961 v4](Yin_C_G0961_v4.md#majorant), which uses only nonnegativity and the prescribed orders for these conclusions, \(V\) is holomorphic on the disk, with boundary real part \(H/2\) away from simple poles having principal parts \(-a_\xi/(1-z/\xi)\), \(a_\xi>0\).
The nonpositive coefficients of \(G\) equal those of \(T=z^nH\sum_{0\le j<t}([z^j]Q/D)z^j\).
Consequently \(|V(0)|\le\int |T|\,d\sigma\le A_t\).

For \(|z|<1\) write
\[
 V(z)=i\Im V(0)+
 \int\left(\frac1{1-z\bar x}-\frac12\right)
            d\left(H\sigma-\sum_\xi a_\xi\delta_\xi\right)(x).
\]
Indeed the terms for the atoms have the specified principal parts and purely imaginary boundary values elsewhere.
The term for \(H\) is a polynomial with real part \(H/2\) on the circle, by expansion into powers of \(z\).
The difference is holomorphic across the closed disk and has zero real part on the boundary and zero imaginary part at zero.
In particular \(\sum a_\xi=1-2\Re V(0)\le1+2A_t\).
Likewise \(U^\dagger\) is the transform with kernel \(1/(1-z\bar x)\) of \(\overline{T}\,d\sigma\), less its value at zero.
By the [square root estimate for complex measures](Yin_C_G0147_v201.md#transform), the integrals of \(|V|^{1/2}\) and \(|U^\dagger|^{1/2}\) are \(O(\sqrt{1+A_t})\), first on circles of radius below one and then on the boundary by Fatou's lemma.
Since \(|U|=|U^\dagger|\) on the circle, the same bound holds for \(|G|^{1/2}\).
Concavity gives \(\int\log^+|G|\,d\sigma\le 2\log(1+\int|G|^{1/2}\,d\sigma)\).
Finally \(\int\log^+(1/H)\,d\sigma\le\Gamma(H)+\log2\), proving (3).

<a id="prediction"></a>
## Prescribing zeros in the closed disk

Take integers \(M<J\le2M\), and write \(Z=(\beta_i)_{i=1}^r\) with \(r<M\) and \(0<|\beta_i|\le1\).
Put \(A=\sum_i\log(1/|\beta_i|)\).
There exists a complex polynomial \(R\) of degree below \(J\), with \(R(0)=1\) and zeros at \(Z\) to their full multiplicities, such that
\[
      \log\|R\|_2^2-2A\ \le\
        \frac{C\mathcal P_M(Z)+(M-1)A}{J-M}.                          \tag{4}
\]
Here and below \(C\) is absolute and may increase.
The same estimate holds for \(\Gamma(|R|^2)\) because \(m(R)\ge A\) by [the circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
The empty list admits \(R=1\).

First assume the \(\beta_i\) distinct.
For \(\ell\ge r\) take the matrix \(V_\ell=(\beta_i^j)_{1\le i\le r,\,0\le j<\ell}\) and put \(\Delta_\ell=\det(V_\ell V_\ell^*)>0\).
Let \(X_\ell\) be the minimum squared norm for \(R\) of degree at most \(\ell\) satisfying the prescribed conditions.
In the [least squares identity of C917 v80](Yin_C_G0917_v80.md#determinant), the row matrix for the nonconstant coefficients is \(U_\ell=\operatorname{diag}(\beta_i)V_\ell\).
Thus \(\det(U_\ell U_\ell^*)=e^{-2A}\Delta_\ell\), whereas adjoining the column of ones gives the Gram determinant \(\Delta_{\ell+1}\).
The same rank-one determinant formula gives
\[
       X_\ell=e^{2A}\Delta_{\ell+1}/\Delta_\ell,\qquad
       (J-M)(\log X_{J-1}-2A)
           \le\log(\Delta_J/\Delta_M)
           \le\log(\Delta_{2M}/\Delta_M).                            \tag{5}
\]
The first inequality uses monotonicity of the minima and the second uses the positive semidefinite increments of the Gram matrices.

<a id="runs"></a>
### The lower determinant with the radial loss included

Write \(x_i=\beta_i/|\beta_i|\).
Use the [rotated grid and assignment of C917 v80](Yin_C_G0917_v80.md#grid) on the projected list.
Choose \(w\) on the unit circle with \(\prod_i|x_i^M-w|\ge1\) by the maximum modulus principle, and let \(Y=\{y:y^M=w\}\).
The grid avoids the \(x_i\).
Assign to \(x_i\) the first unused \(y_i\in Y\) in the positive direction, processing occurrences in any fixed order.
There is an unused point since \(r<M\).
For each maximal run \(C'\) of occupied grid points let \(k_{C'}\) be its length, and identify the run with its assigned indices.
From the preceding unused grid point up to the last grid point of the run the arc has length \(k_{C'}/M\).
Its interior contains all the assigned \(x_i\), since no path could have passed the preceding unused point.
Thus, with these arcs made half-open,
\[
       K=\sum_{C'} k_{C'}^2\le\mathcal P_M(Z),\qquad
       W=\prod_{C'}\prod_{\substack{i<j\\i,j\in C'}}
                      \frac{M|\beta_i-\beta_j|}{k_{C'}}>0.             \tag{6}
\]

Append the unused grid rows to \(V_M\).
The absolute determinant of this square matrix is at most \(\sqrt{\Delta_M}M^{(M-r)/2}\) by successive orthogonal projections.
In its Vandermonde product, retain the distances within each run exactly.
In all other distances replace \(\beta_i\) by \(x_i\), paying a total factor of at most \(\exp((M-1)A/2)\) in the lower bound.
Indeed for unit \(x,y\) and \(u,v>0\),
\[
                   |ux-vy|^2=(u-v)^2+uv|x-y|^2 ,
\]
and each \(\beta_i\) occurs in at most \(M-1\) replaced distances.
Dividing the resulting product by the full grid determinant \(M^{M/2}\) gives
\[
 \prod_i \frac{|x_i^M-w|}{M|x_i-y_i|}
 \prod_{i<j}
     \frac{d_{ij}|y_i-y_j|}{|x_i-y_j|\,|x_j-y_i|},\qquad
 d_{ij}=
 \begin{cases}
  |\beta_i-\beta_j| & \text{in the same run},\\
  |x_i-x_j| & \text{in different runs}.
 \end{cases}                                                         \tag{7}
\]
This follows by multiplying out the grid factors as in [C917 v80, (6)](Yin_C_G0917_v80.md#grid).
No division by \(|x_i-x_j|\) occurs, so equal projected points in the same run cause no singularity.
Points in different runs have cyclic order \(x_i,y_i,x_j,y_j\) starting at \(x_i\).
Their pair factor is at least one by the circle identity in that proof.

For positions \(1\le p<q\le k\) in a run of length \(k\), the two mixed distances in (7) are at most \(2\pi k/M\).
The grid distance is at least \(4\min(q-p,k-(q-p))/M\) by the chord bound and \(k<M\).
Hence the pair factor is at least
\[
          \frac{M|\beta_i-\beta_j|}{k}
             \frac{\min(q-p,k-(q-p))}{\pi^2 k}.
\]
The sum of \(\log(k/\min(q-p,k-(q-p)))\) over the pairs is at most \(2k\sum_{j=1}^k\log(k/j)\le2k^2\) by integration.
This handles runs longer than half the grid.
The denominators in the first product of (7) cost at most \(k\log(2\pi k)\) in that run, and the product of all numerators is at least one.
Combining the bounds yields
\[
        \sqrt{\Delta_M}\ \ge\
             M^{r/2} W\exp(-CK-(M-1)A/2).                           \tag{8}
\]

<a id="upper"></a>
### The upper determinant and coalescing nodes

Apply the [divided difference bound of C917 v80](Yin_C_G0917_v80.md#differences) to the actual nodes in each run, with \(2M\) columns.
For order \(j\) on nodes \(z_1,\ldots,z_{j+1}\) the generating function of the row is \(u^j/\prod_i(1-z_i u)\), so the coefficient bound \(\binom nj\) at index \(n\) holds throughout the closed disk.
The row norm is at most \(\sqrt{2M}\binom{2M}j\).
The triangular change of rows contributes the inverse of the within-run Vandermonde product in absolute determinant.
The estimate \(\prod_{j=0}^{k-1}\binom{2M}j\le(M/k)^{\binom{k}{2}}\exp(2k^2)\) from the same proof uses only the factorial bound and holds for all \(k<M\).
Thus
\[
                   \sqrt{\Delta_{2M}}\le (2M)^{r/2}W\exp(2K).
\]
The common factor \(W\) cancels against (8), and \(r\le K\), proving (4) by (5).

For repeated nodes fix the projected grid and runs first.
Move the radii inward by arbitrarily small amounts to separate every occurrence while keeping these same projections.
The preceding bound on the coefficient norms stays uniform as the perturbations tend to zero.
A convergent subsequence in the finite coefficient space gives \(R(0)=1\) and (4).
Each perturbed polynomial is divisible by the corresponding monic product of the linear factors.
The remainder on division by a monic polynomial of fixed degree depends continuously on the coefficients, so the limiting product divides the limit, including all multiplicities.

<a id="assembly"></a>
## Combining the two estimates

For (1) with \(a=0\) take \(J=L\).
For \(a>0\) put \(s=\lfloor(L-M)/2\rfloor\) and \(J=L-s\), so \(a<s\), \(s\gg L-M\) and \(J-M\ge(L-M)/2\).
Apply (4) to the retained list.
The nonnegative Laurent polynomial \(H_0=R(z)\overline{R(1/\bar z)}\) has all the required zeros for that list.
Each circle order doubles, and each required interior order holds already in \(R\).
Moreover \(A\le m(D)\) by the disk root formula and \(|D(0)|=1\).
If points were deleted, use the [individual construction of C961 v4](Yin_C_G0961_v4.md#universal) on them with length \(s\).
It gives \(0\le H_1\le1\) of degree below \(s\) with \(-\int\log H_1\,d\sigma\ll a^2/s\).
Then \(H=H_0H_1\) has degree below \(L\) and the orders add even at a point split between the lists.
Also \(\Gamma(H)\le\Gamma(H_0)-\int\log H_1\,d\sigma\) since its mean is at most that of \(H_0\).
When \(a=0\) simply use \(H=H_0\).
This proves (1) by (3) and (4).

<a id="canonical"></a>
## A quantitative restriction on both half-degree seeds

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(2n\ge4\) and \(\mu=m(P)>0\).
Take either [canonical seed](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding), with original output \((z+1)P\), and set \(t=1\).
Then \(L=n+1\), \(A_t=1\) and \(m(D)=\mu\).
For \(0<\delta<1/2\), \(L/2\le M\le(1-\delta)L\) and \(a\le(L-M)/4\), we have for all sufficiently small \(\mu\)
\[
            \mathcal P_M(Z)+a^2\gg_\delta L\log\log(1/\mu).           \tag{9}
\]
Indeed the seed has degree \(n+1<2n\), so \(P\) survives in the denominator of the reduced quotient.
With \(h=\mu+\int\log^+|Q/D|\,d\sigma\), the [integer presentation bound](Yin_C_G0147_v203.md#estimate) applied before circle cancellation gives a presentation by two integer polynomials with at most \(2\exp\exp(C(1+h))\) terms in all.
The larger reduced degree is at most \(2n+1\).
Applying [C147 v158, (1)](Yin_C_G0147_v158.md#bounds) at the full orbit of degree \(2n\) gives \(\log\log(1/\mu)\ll 1+h\).
For \(|Z|<M\) we get (9) from (1).
For \(|Z|\ge M\) use the same term bound of C147 v158 on \(1/P\) in its displayed presentation, with at most \(2n+2\) terms.
This gives \(\mu\gg n^{-3}\), so \(M^2\gg L\log\log(1/\mu)\).

This conclusion permits arbitrarily many exterior roots of \(P\).
It does not give a contradiction when the retained list can itself nearly fill the available degree, or when several arcs have large excess counts.
An upper construction must prevent these possibilities on the same integral seed.

## Assessment history

### Decision disjoint-arcs

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:11 |
| status | proved |
| reason | I accept (1) through (9) after R2489. The projection to arguments charges all interior occurrences with their multiplicities but only the sum of the logarithmic radii in the radial term. The quantitative restriction in (9) is for the two specified seeds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disjoint arcs](#statement) | Loss bound (1), deletion and necessary divergence (2). |
| argument | [Means](#logarithmic) | Allowing a bounded integral instead of a supremum. |
| argument | [Prediction](#prediction) | Prescribed interior and boundary zeros. |
| argument | [Lower determinant](#runs) | Rotated assignment and all radial charges. |
| argument | [Upper determinant](#upper) | Divided differences and continuity at repetitions. |
| argument | [Combination](#assembly) | Prediction and treatment of deletions. |
| argument | [Half-degree seeds](#canonical) | Quantitative bound (9) for both seeds. |
| support | [Origin](#origin) | Motivation and attribution. |
| support | [C961 v5](Yin_C_G0961_v5.md#statement) | Single-scale test. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#statement) | Reduction, orders and counts. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#majorant) | Local expansion and pole signs. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#universal) | Separate factors on deleted nodes. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#arithmetic) | Visibility and radial convergence. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#comparison) | Prediction comparison extended to interior nodes. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#occupancy) | Disjoint arc statistic. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#determinant) | Prediction minimum and rank-one determinant formula. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#grid) | Assignment of a grid and factorization of its determinant. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#differences) | Divided differences and factorial estimate. |
| dependency | [C147 v285](Yin_C_G0147_v285.md#proof) | Logarithmic cost of a multiplier. |
| dependency | [C147 v201](Yin_C_G0147_v201.md#transform) | Complex measure estimate. |
| dependency | [C147 v201](Yin_C_G0147_v201.md#poles) | Integral series pole gap. |
| dependency | [C345 v1](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Canonical seeds. |
| dependency | [C147 v203](Yin_C_G0147_v203.md#estimate) | Presentation length in terms of pair height. |
| dependency | [C147 v158](Yin_C_G0147_v158.md#bounds) | Term count with the full orbit of poles. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Measure and root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Logarithmic integral including zeros on the circle. |
| review | [R2489](../audits/reviews/Yin_R_G2489_v1.md#finding) | Isolated independent review including the radial factor, repeated projections, long occupied segments and the degree-sensitive application. |

## Current assessment

[Selected decision](#decision-disjoint-arcs)
