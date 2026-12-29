---
author: Yin
---

# Which clusters force the normalized recurrence volume to collapse?

I tested the [count of short integer solutions](Yin_C_G0986_v1.md#count) in draft D218 as a research delegate for Sheng Yin on 29 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether a sequence of irreducible reciprocal unit polynomials of total logarithmic measure bounded above and away from zero can have an exponentially large count with the polynomial discriminant retained.
I examine the proposed sufficient mechanism of a small normalized volume over every fixed multiple of the degree.
The [geometric criterion below](#criterion) separates clusters in short arcs from very small distances between actual roots.
I have no irreducible family realizing the criterion with \(\mu\) bounded above and away from zero.

<a id="criterion"></a>
## A criterion using the actual distances within groups

Let \(P\) be a complex monic polynomial of degree \(d\ge2\) with \(|P(0)|=1\) and distinct roots \(\alpha_i=e^{\lambda_i}z_i\), where \(\lambda_i\in\mathbb R\) and \(|z_i|=1\).
Use natural logarithms and write
\[
 \mu=m(P)=\sum_i\lambda_i^+,\qquad
 \sum_i\lambda_i=0,\qquad
 \rho_{ij}=\frac{|\alpha_i-\alpha_j|}{\sqrt{|\alpha_i\alpha_j|}}.
\]
Thus \(\rho_{ij}^2=|z_i-z_j|^2+4\sinh^2((\lambda_i-\lambda_j)/2)\).
For \(n\ge d\) let \(X_n=(\alpha_i^j)_{1\le i\le d,\ 0\le j<n}\) and put
\[
 F_n=\frac1d\log\frac{\det(X_nX_n^*)^{1/2}}{n^{d/2}}.
\]
For the [recurrence lattice](Yin_C_G0986_v1.md#count) \(\Lambda_n\) of an integral \(P\), the [evaluation identity](Yin_C_G0209_v1.md#gram-lower-certificate) gives
\[
 F_n=\frac12\log(\delta/d)+\frac1d\log\operatorname{covol}(\Lambda_n)
                  -\frac12\log(n/d),\qquad \delta=|\operatorname{disc}P|^{1/d}.
\]

Measure arc lengths in turns.
For an integer \(H\ge2\) put \(h=Hd\).
Take disjoint groups \(C\) of root labels, each of size \(r_C\ge2\), with pairwise disjoint half-open arcs of lengths \(r_C/h\) containing their respective projected points \(z_i\).
Other labels may be left out, even in those arcs.
Set
\[
 B_H=\frac1d\max_{\{C\}}\sum_C
 \left(r_C^2+\sum_{\substack{i<j\\i,j\in C}}
                 \log^+\frac{r_C}{h\rho_{ij}}\right).
 \tag{1}
\]
There are finitely many choices of label groups including the empty choice, and the objective is independent of the particular arcs for those groups.
The first term uses the [disjoint arc count](Yin_C_G0917_v80.md#occupancy) with labels retained at coincident projections.
The second measures how far the true pair distances fall below the arc scale.

For integers \(K\ge1\) we have
\[
 \begin{aligned}
 F_{Hd}&\ge -5-5B_H &&(H\ge2),\\
 F_{Kd}&\le (K+2+H)\mu-B_H &&(H\ge 2\pi e^8 K).
 \end{aligned} \tag{2}
\]
Consequently, on any sequence with \(d\to\infty\) and bounded \(\mu\), the following conditions are equivalent on that same sequence.

* For every fixed integer \(K\ge1\), \(F_{Kd}\to-\infty\).
* For every fixed integer \(H\ge2\), \(B_H\to+\infty\).

Indeed apply the first inequality at \(K=H\) in the forward direction and choose a sufficiently large fixed \(H\) for each \(K\) in the reverse direction.
For the irreducible reciprocal integral inputs of [the counting problem](../strategies/Yin_S_G0062.md#count) with bounded \(\mu>0\), either condition gives more than \(\exp(cd)\) short solutions eventually for every fixed \(c>0\) and every fixed radius parameter \(R>0\) on a common sequence of windows.
Choose integers \(K=K(d)\to\infty\) sufficiently slowly, with \(K\le\sqrt d\), so that \(F_{Kd}\to-\infty\).
Such a choice along the sequence follows by waiting for \(d\ge j^2\) and \(F_{jd}\le-j\) to hold throughout the remaining tail for each successive \(j\).
With \(n=Kd\), the [translated cube argument](Yin_C_G0986_v1.md#count) before its determinant estimate gives
\[
 A_P(n,R)\ge \frac{(R\sqrt{n/\delta})^d}{\operatorname{covol}(\Lambda_n)}
             =\exp(d(\log R-F_n)).
\]

<a id="lower"></a>
## Recovering the distances lost by radial projection

For a monic polynomial \(Q\) of degree \(d\), write \(D_n(Q)\) for the Gram determinant of the \(n-d\) coefficient columns of \(X^jQ\), \(0\le j<n-d\).
For distinct roots the [evaluation formula](Yin_C_G0933_v180.md#series) gives \(\det(X_n X_n^*)=|\operatorname{disc}P|D_n(P)\).
The finite projection proof there uses only monicity and distinct roots, with the open disk condition needed later for the infinite geometric series.
Writing \(P^\circ(X)=\prod_i(X-z_i)\), the [radial comparison](Yin_C_G0933_v181.md#radii) gives \(D_n(P)\ge D_n(P^\circ)\).
Indeed the factors \(e^{\lambda_i}\) in the boundary modulus squared cancel and each remaining factor dominates \(|X-z_i|^2\) on the circle.
When the projections are distinct, the ratio of the absolute discriminants is
\[
 \frac{|\operatorname{disc}P|}{|\operatorname{disc}P^\circ|}
       =\prod_{i<j}\frac{\rho_{ij}^2}{|z_i-z_j|^2},
\]
since \(\prod_i|\alpha_i|=1\).
Each displayed factor is at least one.

Choose the [rotated grid](Yin_C_G0933_v181.md#grid) at length \(h\) for the projections, using a rotation with \(\prod_i|z_i^h-e^{2\pi\mathrm i h\theta}|>1\).
In label order assign each projected point to the first unused grid point in the positive direction, grouping labels by maximal runs of consecutive occupied grid points.
The runs give disjoint arcs as in (1), now including singleton groups.
For distinct projections the [grid bound (8)](Yin_C_G0917_v80.md#grid) gives the lower bound for \(\exp(dF_h)\) on that projected list with the within-group factors \(h|z_i-z_j|/r_C\).
Multiplying by the square root of the discriminant ratio and discarding the factors across groups gives
\[
 \exp(dF_h)\ \ge\
 \exp\left(-5\sum_C r_C^2\right)
 \prod_C\ \prod_{\substack{i<j\\i,j\in C}}\frac{h\rho_{ij}}{r_C}.
 \tag{3}
\]
If projections coincide, first choose the rotation for the actual list, then perturb the arguments slightly to make them distinct with unchanged moduli.
The strict rotation inequality persists, and keeping every label in its original open grid cell preserves the runs by [the same assignment argument](Yin_C_G0933_v181.md#repeats).
The actual pair distances and evaluation determinant are continuous, so (3) passes to the limit.
Taking logs in (3) costs at most \(5d\) for the singletons and at most \(5dB_H\) for all remaining terms, proving the lower estimate.

<a id="upper"></a>
## Divided differences ordered by the true radii

Take any groups from (1) and write \(n=Kd\).
Within each group of size \(r\), order the actual roots \(x_1,\ldots,x_r\) by nondecreasing modulus.
Replace row \(j+1\) of the group by the divided difference of \((1,x,\ldots,x^{n-1})\) at \(x_1,\ldots,x_{j+1}\) for \(0\le j<r\).
By the [monomial formula](Yin_C_G0917_v80.md#differences), its entry of degree \(a\ge j\) is a sum of \(\binom aj\) monomials of degree \(a-j\) in those nodes, and earlier entries vanish.
Hence this row has norm at most
\[
          \sqrt n\binom nj\max(1,|x_{j+1}|)^{n-1}.
\]
The ordering charges each exterior modulus just once, including the ungrouped rows with \(j=0\).
The triangular change divides the volume by the product of the within-group distances.
Applying the row norm bound and [the factorial estimate](Yin_C_G0933_v181.md#rows) \(\prod_{j=0}^{r-1}\binom nj\le e^{r^2}(n/r)^{\binom r2}\) gives
\[
 dF_n\le (n-1)\mu+\sum_C
   \left(r_C^2+\sum_{\substack{i<j\\i,j\in C}}
                   \log\frac{n|\alpha_i-\alpha_j|}{r_C}\right).
 \tag{4}
\]
Writing \(\log|\alpha_i-\alpha_j|=\log\rho_{ij}+(\lambda_i+\lambda_j)/2\) contributes at most \(d\mu/2\) beyond the normalized distances, since each \(\lambda_i/2\) occurs at most \(d-1\) times.

For a pair in a group of size \(r\), put \(u=|\lambda_i-\lambda_j|\).
Its projected chord is at most \(2\pi r/h\), so
\[
 \rho_{ij}\le 2\pi r/h+u e^{u/2},\qquad
 \log^+(h\rho_{ij}/r)\le\log(2\pi)+u/2+hu/(2\pi r).
\]
The second inequality follows by bounding \(1+y\) by \(e^y\) after taking out \(2\pi e^{u/2}\).
The sum of \(u\) over this group is at most \((r-1)\sum_{i\in C}|\lambda_i|\).
Thus the total contribution of the terms involving \(u\) is at most \((d+h/\pi)\mu\), using \(\sum_i|\lambda_i|=2\mu\).
Split each logarithm in (4) after replacement as
\[
 \log(n\rho_{ij}/r)
 =\log(K/H)+\log^+(h\rho_{ij}/r)-\log^+(r/(h\rho_{ij})).
\]
For \(H\ge2\pi e^8K\) the terms independent of the distances in a group contribute at most \(r^2-8\binom r2\le-r^2\), since \(r\ge2\).
The radial terms, including the leading term of (4), cost at most \(d(K+2+H)\mu\).
Taking maximizing groups proves the upper estimate of (2).

<a id="pairs"></a>
## A test using only very close pairs

Put
\[
 L_d=\frac1d\sum_{i<j}\log^+\frac1{d\rho_{ij}}.
\]
If \(L_d\to\infty\), then \(B_H\to\infty\) for every fixed \(H\ge2\).
Conversely, if every arc of length \(1/d\) contains at most a fixed \(M\) projected labels, then divergence of all the \(B_H\) forces \(L_d\to\infty\).
Thus in the latter regime precisely this pair sum decides the collapse in (2).

For the first assertion take a uniformly rotated grid of \(h=Hd\) points and apply the same forward assignment, with no product condition needed.
Almost surely the grid avoids the projections.
All labels in any one grid cell belong to a common run, since they seek the same first grid point and can skip only occupied points.
If the cell counts are \(a_j\), this gives \(\sum_j a_j^2\le d+dB_H\) by including the singleton runs.
At angular distance \(v\le1/2\) in turns the projected chord is \(2\sin(\pi v)\ge4v\).
For \(\rho_{ij}<1/h\) the probability of sharing a cell is \(1-hv\ge3/4\).
When the labels share a cell their term in (1) is at least \(\log(1/(h\rho_{ij}))\).
Taking expectations gives
\[
 \sum_{i<j}\log^+\frac1{h\rho_{ij}}\le \frac43 dB_H.
\]
Pairs with \(\rho_{ij}<1/d\) lie at circular cell index distance at most \(H+1\).
Their number is at most \((2H+3)\sum_j a_j^2\), by summing \(2a_ja_{j+k}\le a_j^2+a_{j+k}^2\) over these shifts.
Changing the threshold in the preceding sum from \(1/h\) to \(1/d\) costs at most \(\log H\) per such pair.
Hence \(L_d\le 4B_H/3+(2H+3)(1+B_H)\log H\).

For the converse fix an integer \(H>2M\).
An arc of length \(r/(Hd)\) is covered by at most \(1+r/H\) arcs of length \(1/d\), so every admissible group satisfies \(r\le M(1+r/H)\le M+r/2\).
Consequently \(r\le2M<H\), and (1) gives \(B_H\le2M+L_d\).

<a id="limits"></a>
## What remains to be constructed

The [Salem example with short end blocks](Yin_C_G0986_v1.md#salem) and the [sub-plastic family](Yin_C_G0345_v288.md#statement) have \(\delta/d\) bounded away from zero.
Already \(F_d=\tfrac12\log(\delta/d)\) precludes the stated collapse.
The [cyclotomic trace construction](Yin_C_G0904_v64.md#family) has [unbounded discriminant loss](Yin_C_G0904_v64.md#discriminant) and preserves degree under all powers, but its total logarithmic measure grows on the order of the number of trace fibers.
The degree factor in its small absolute height cannot be discarded in (2).
The [crowding estimate for neutral Salem phases](Yin_C_G0345_v725.md#statement) concerns fractions of small conditional eigenvalues and allows arbitrarily small gaps within bounded groups.
Here even one group of two roots contributes the full logarithmic cost of their separation.
The remaining question is whether an actual irreducible reciprocal integral family with \(0<c\le\mu\le C<\infty\) can have \(B_H\to\infty\) for every fixed \(H\).
Neither direction of (2) settles that arithmetic realization or the [upper bound for strict records](Yin_C_G0986_v1.md#count).

## Assessment history

### Decision clusters

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:14 |
| status | proved |
| reason | I accept the geometric characterization, including repeated projections and the pair test with bounded occupancy. Bounded total measure is essential to the stated proof of the collapse equivalence. Existence for irreducible integral polynomials with measure bounded above and away from zero remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#criterion) | All hypotheses, normalizations, inequalities, both sequence implications and common windows for the integer count. |
| argument | [Lower estimate](#lower) | Finite determinant, projection, discriminant ratio, grid and limiting argument including repeated projections. |
| argument | [Upper estimate](#upper) | Ordered complex nodes, row volumes, radial charges, signs and constants for all groups. |
| argument | [Pair test](#pairs) | Random rotations, threshold change and converse with a uniform occupancy bound. |
| argument | [Limits](#limits) | All family and spectral comparisons and the two open questions. |
| dependency | [Recurrence count](Yin_C_G0986_v1.md#count) | Integral solution lattice, translated cube, discriminant radius and scope of the strict-record test. |
| dependency | [Evaluation](Yin_C_G0209_v1.md#gram-lower-certificate) | All distinct roots, first exponent zero and absolute polynomial discriminant at every finite length. |
| support | [Arc convention](Yin_C_G0917_v80.md#occupancy) | Disjoint half-open arcs with a required count, adapted to labels and omission of singletons. |
| dependency | [Finite projection](Yin_C_G0933_v180.md#series) | Orthogonal complement and shift determinant before the infinite series. |
| dependency | [Radii](Yin_C_G0933_v181.md#radii) | Scalar cancellation and pointwise domination of the projected weight. |
| dependency | [Strict rotation](Yin_C_G0933_v181.md#grid) | Mean square, forward assignment, runs and arcs. |
| dependency | [Grid estimate](Yin_C_G0917_v80.md#grid) | Distinct circle nodes at length at least twice their count, including (7) and (8). |
| dependency | [Coincidences](Yin_C_G0933_v181.md#repeats) | Open cells and preservation of each run under perturbation. |
| dependency | [Row operation](Yin_C_G0917_v80.md#differences) | Triangular determinant and formal monomial calculation on distinct nodes. |
| dependency | [Factorial bound](Yin_C_G0933_v181.md#rows) | Product of binomial coefficients down to length equal to degree. |
| support | [Salem example](Yin_C_G0986_v1.md#salem) | Derivative estimates giving a root discriminant of order the degree. |
| support | [Sub-plastic family](Yin_C_G0345_v288.md#statement) | Positive limit for the normalized polynomial root discriminant. |
| support | [Trace fibers](Yin_C_G0904_v64.md#family) | Full degree of powers and upper and lower bounds on total logarithmic measure. |
| support | [Trace discriminant loss](Yin_C_G0904_v64.md#discriminant) | Divergence of the logarithmic loss as the prime cutoff grows. |
| support | [Neutral phases](Yin_C_G0345_v725.md#statement) | Conditional eigenvalue fractions and arbitrary gaps within bounded clusters. |
| review | [R2721](../audits/reviews/Yin_R_G2721_v1.md#finding) | Independent review of both volume estimates, the close-pair test and all comparisons. |

## Current assessment

[Selected decision](#decision-clusters)
