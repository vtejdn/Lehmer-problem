---
author: Yin
---

# Clusters of poles satisfying averaged discriminant and mixed resultant bounds

On 29 December 2026 UTC I investigated the loss in the [signed logarithmic derivative estimate](Yin_C_G0983_v2.md#bounds) in draft D210 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the logarithmic loss for a positive fraction of a block in [the comparison across embeddings](../strategies/Yin_S_G0059.md#selection) could be removed using stronger arithmetic restrictions on clusters.
Here the loss persists under averaged lower bounds on products of differences, even for all powers and with the prime power lower bounds on mixed resultants.
The examples are probability laws on complex tuples.
They do not give integral polynomials or actual Galois orbits.

<a id="statement"></a>
## Which averages are retained?

There are arbitrarily large \(b\) and random lists of \(b\) nonzero complex representatives \(x_i\) whose law is invariant under every permutation and every inversion of individual coordinates.
Write \(d=2b\) and
\[
 P_q(z)=\prod_{i=1}^b(z-x_i^q)(z-x_i^{-q}),\qquad q\ge1 .
\]
Almost surely \(P_1\) is real and reciprocal, no ratio of two distinct roots is torsion, and the total logarithmic Mahler measure \(\mu=m(P_1)\) is deterministic, positive and tends to zero.
Each representative has \(\mathbb E\log|x_i|=0\) and \(\mathbb E\log^+|x_i|=\mu/d\).
With the [homogeneous cyclotomic polynomial](Yin_C_G0975_v2.md#integer) \(\Phi_m(X,Y)=\prod_{\operatorname{ord}(\zeta)=m}(X-\zeta Y)\), one has simultaneously
\[
 \begin{split}
 \mathbb E\log|\Phi_m(x_i^r,x_j^s)|&\ge0
                 &&(i\ne j,\ r,s,m\ge1),\\
 \frac1d\mathbb E\log|\operatorname{Res}(P_q,P_{qh})|&\ge\log(qh)
                 &&(q\ge1,\ h\ge2).
 \end{split}                                                        \tag{1}
\]
Here and below the exponents and orders in these ranges are integers.
The same nonnegativity holds for one representative against a root of unity and for its two different powers.
In particular the first estimate applies additively to any fixed sublist discriminant at any power and to any fixed product of the indicated differences with nonnegative integral multiplicities.
The second estimate covers the numerical lower bound \((i+1)\log p\) for \(q=p^i,\ qh=p^j,\ j>i\), from [the congruence between powers](Yin_C_G0147_v225.md#proof).

Take \(k=2\lfloor b/6\rfloor\) and weights \(w_i\) consisting of \(k/2\) plus ones and \(k/2\) minus ones.
Put
\[
 A(z)=\prod_{i=1}^k(z-x_i),\qquad
 F(z)=\sum_{i=1}^k w_i\frac z{z-x_i},\qquad U=AF.
\]
Using probability arclength on the circle, the archimedean part of the joint height satisfies
\[
       \mathbb E\int\log\max(|A|,|U|)
         =\log k-\tfrac12\log\log b+O(1).                            \tag{2}
\]
All expectations in (1) and (2) include the choice of the whole list.
The numerical comparisons in (1) can fail on individual lists.

<a id="law"></a>
## The random list

Write \(e(v)=\exp(2\pi i v)\), using angles in turns.
Let \(L=2^a\) tend to infinity through powers of two and set
\[
 N=\lceil\exp(CL)\rceil,\quad n=NL,\quad R=\lfloor\log\log n\rfloor,
 \quad \delta=1/R,\quad Q=R^4,\quad H=R^8,\quad w=(\log n)^{-20}.
\]
The absolute constant \(C\) will be chosen sufficiently large.
Put
\[
 \epsilon=\frac1{4H(1+\log H)},\qquad
 M=\left\lceil\sqrt{8n\log Q/\epsilon}\right\rceil,\qquad
 b=n+2(Q-1)M+2 .
\]
Thus \(b\sim n,\ L\asymp\log b,\ M^2\epsilon/b\sim8\log Q\), and \(QM^2/b\) is at most a fixed power of \(R\).
Use independent random variables throughout except for the explicit shared parameters.

First put \(L\) neutral points in each of \(N\) equal cells of the circle.
For \(\gamma\in\{0,1\}^a\) put \(c_\gamma=\tfrac14\sum_{\ell=1}^a 2\gamma_\ell 3^{-\ell}\).
The points of cell \(j\), \(0\le j<N\), are
\[
             e\left(\Omega+\frac{j+\{T_j+c_\gamma+u_{j,\gamma}\}}N\right).
                                                                    \tag{3}
\]
Braces denote fractional part, \(\Omega,T_j\) are uniform in one turn, and \(u_{j,\gamma}\) is uniform on \([0,3^{-a}/16]\).
Each individual point before the common rotation is uniform in its cell.
If two words first differ at \(\ell\), the circular distance in cell coordinates between their offsets is at least \(3\cdot3^{-\ell}/16\), by summing the possible tail after that digit.
Wrapping the offsets inside the cell preserves this bound for their ordinary distance.

Next, for each \(h=2,\ldots,Q\), use two groups of \(M\) neutral points with centers in turns
\[
                         \Theta_h,\qquad h\Theta_h+\eta_h.
\]
Add to each point's center its own uniform offset on \([0,w]\).
The \(\Theta_h\) are uniform in one turn.
To specify the \(\eta_h\), write \(\mu_{\rm M}\) for the Möbius function and use the density
\[
  1-2\epsilon\sum_{j=1}^H d_j\cos(2\pi j v),\qquad
  d_j=\sum_{\ell\le H/j}\frac{\mu_{\rm M}(\ell)}{\ell}.              \tag{4}
\]
This integrates to one and is at least \(1/2\) since \(|d_j|\le1+\log H\).

Finally add two representatives \(\exp(\delta)e(\xi),\exp(\delta)e(-\xi)\) with \(\xi\) uniform in one turn.
Invert each of the \(b\) representatives independently with probability \(1/2\) and permute uniformly to obtain the \(x_i\).
The full list including inverses is closed under conjugation, and \(\mu=2\delta\).
The independent offsets exclude torsion ratios among neutral roots and between their different powers almost surely, except identical expressions.
For the last two pairs this follows from their moduli and the continuous angle \(\xi\).
Each representative has uniform angle conditionally on its modulus.
In particular [the circle integral of each linear factor](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the one-coordinate comparisons in (1).
For different powers the angular difference is uniform conditional on the modulus, and the mean of the larger of their log moduli is nonnegative.

<a id="cost"></a>
## Size of the logarithmic derivative

Condition on all points after inversion and before permutation.
The coefficients then assigned to the \(b\) kernels \(B_i=z/(z-x_i)\), in the order before permutation, are a random permutation of the \(k\) signs and \(b-k\) zeros.
Their diagonal second moments are \(k/b\) and the off-diagonal ones are \(-k/(b(b-1))\).
Hence
\[
           \mathbb E_{\rm perm}|F|^2
              \le \frac{k}{b-1}\sum_{i=1}^b |B_i|^2 .
\]
Use \(\log^+|F|\le\tfrac12\log(1+|F|^2)\) and concavity of the logarithm.

For \(z=e(v)\), let \(Y(v)\) be the smaller of one and \(N\) times the angular distance to the nearest point of (3) or its inverse.
Summing by distance in cells for each of the two reflected lists shows that these \(n\) terms contribute at most \(O(LN^2/Y^2)\) to the sum of squares.
Indeed the containing and adjacent cells have at most \(3L\) points per list and the remaining cells give the convergent sum of inverse squares.
For \(0\le l\le a\), all points of (3) in each cell lie in \(O(2^l)\) intervals of length \(O(3^{-l}/N)\) by fixing their first \(l\) digits, also after wrapping and allowing the offsets.
Therefore
\[
 \Pr_v(Y\le3^{-l})\ll
 \begin{cases}
  (2/3)^l,& 0\le l\le a,\\
  L\,3^{-l},& l>a ,
 \end{cases}
\]
where the second line uses just the number of points.
This gives \(\int\log(1/Y)=O(1)\).

For each remaining pole,
\(\int\log(1+|B_i|^2/(LN^2))\ll1/(N\sqrt L)\).
Indeed its modulus lies between \(1/2\) and \(2\), so bounding the kernel by a constant over the angular distance reduces this to the finite integral of \(\log(1+u^{-2})\) over \(u>0\) after rescaling.
The sum over the \(O(QM)\) remaining poles is \(o(1)\).
Combining the bounds using \(1+\sum a_i\le\prod(1+a_i)\) for \(a_i\ge0\), and adding \(\mathbb E m(A)=k\mu/d\), proves
\[
 \mathbb E\int\log\max(|A|,|U|)\le \log N+\tfrac12\log L+O(1)
                    =\log k-\tfrac12\log\log b+O(1).                 \tag{5}
\]

The matching lower bound follows from the archimedean argument for [signed logarithmic derivatives](Yin_C_G0983_v2.md#bounds) once (1) at \(r=s=m=1\) is shown.
Indeed the [reflected energy estimate](Yin_C_G0983_v2.md#arcs) only needs a nonnegative expected log discriminant and mean radial deviations \(2\mu/d\).
The [moderate tail](Yin_C_G0983_v2.md#moderate) uses permutation invariance.
In the [deep tail](Yin_C_G0983_v2.md#deep) the expected negative logarithm of each normalized distance is bounded by \(2\mu/d+\log 2\) by this same pair comparison.
Thus equations (3), (7) and (10) there apply to the present law with \(t=\mu/d\), and give the lower bound for \(\mathbb E m(U)\).
No finite content bound is needed for (2).

<a id="equal"></a>
## Equal powers and the discriminants

Let \(y_1,\ldots,y_b\) be the representatives before inversion and permutation.
Consider
\[
 D_{r,s,m}=\frac1{2b}\sum_{i\ne j}\sum_{\sigma,\tau=\pm1}
       \mathbb E\log|\Phi_m(y_i^{\sigma r},y_j^{\tau s})| .
\]
This is \(2(b-1)\) times the expectation in the first line of (1).
Pairs having one neutral and one nonneutral label contribute
\[
                   2(1-2/b)\delta(r+s)\varphi(m)                     \tag{6}
\]
by integrating the uniform angular difference at each choice of signs.
For \(r\ne s\) the two nonneutral labels also have uniform angular difference after the powers and signs, and averaging the larger log modulus gives a nonnegative contribution.
At \(r=s=1\) only the opposite signs for these two labels can give a loss.
For \(m>1\) the product of \(|e^\delta-\zeta e^{-\delta}|\) over primitive roots is at least \(\prod|1-\zeta|=|\Phi_m(1,1)|\ge1\), by squaring each modulus.
For \(m=1\) the loss is \(O(\log R/b)\) from \(2\sinh\delta\).

For neutral labels put \(K_m(v)=\log|\Phi_m(e(v),1)|\), an even function of mean zero.
Let \(C_m\) be the mean of \(K_m\) on differences of two distinct points in one cell of (3), averaging their ordered words and offsets.
Let \(V_m\) be the corresponding mean for two independent uniform points in a cell, and \(W_m\) the mean for two independent points in an interval of length \(w\).
The neutral contribution to \(D_{1,1,m}\) is
\[
 \frac1b\left(n[(L-1)C_m-L V_m]+2(Q-1)M(M-1)W_m\right).             \tag{7}
\]
Indeed opposite signs give a uniform sum of angles by the common rotation or the uniform centers.
For equal signs, different cells give independent uniform points within those cells before the common rotation.
The sum with all cell pairs and \(L^2\) independent choices per pair would vanish by uniformity on the whole circle.
Remove the equal-cell terms and insert the actual within-cell means.
Distinct added groups have uniform angular difference, even for the paired centers since \(h\ge2\).
This gives (7).

For \(m=1\) we have
\[
 C_1\ge-\log N-O(1),\qquad V_1\le-\log N+O(1),\qquad
 W_1\ge\log w-O(1).
\]
For \(C_1\) the first differing digit \(\ell\) has probability at most \(2^{1-\ell}\), so the lower separation from (3) has bounded mean logarithmic loss beyond \(\log N\).
The other estimates follow by scaling intervals, using integrability of \(\log|u-v|\) on the unit square.
Thus (7) is at least
\[
      (n/b)\big(\log N-O(L)\big)-O((QM^2/b)\log\log n).
\]
This is positive of order \(\log b\) for the stated sufficiently large \(C\), since the last error is at most a fixed power of \(R\).
This also completes the lower bound in (2).

For \(2\le m\le(\log n)^8\), on \(|v|\le w\) use
\[
               |K_m(v)-K_m(0)|\ll m\varphi(m)|v|.
\]
Every primitive root is at distance \(\gg 1/m\) from one, so this follows by differentiation.
In (7) the coefficient of \(K_m(0)\ge0\) is nonnegative since \(2(Q-1)M(M-1)\ge n\).
The error is \(O(m\varphi(m)(L/N+QM^2 w/b))=o(\delta\varphi(m))\), absorbed by (6).

For all \(m\), let \(\tau(m)\) count its positive divisors.
By factoring \(X^m-1\) and inverting we have almost everywhere
\[
                 K_m(v)=\sum_{j\mid m}\mu_{\rm M}(m/j)K_1(jv).        \tag{8}
\]
Each of the three angular differences used in (7) has density \(O(b^2)\) on the circle.
For \(C_m\) condition on all but one independent offset, obtaining a density \(O(N3^a)\) even after wrapping, and the other two cases follow from their interval lengths.
Multiplication by any positive integer preserves this density bound.
Since \(\Pr_{\rm Haar}(K_1<-s)\ll e^{-s}\) and \(K_1\le\log2\), the absolute means for \(K_1\) at any such multiple are \(O(\log b)\).
Consequently (7) is bounded in absolute value by
\[
                O\left((L+QM^2/b)\tau(m)\log b\right).
\]
For \(m>(\log n)^8\) this is absorbed by (6), because \(\varphi(m)/\tau(m)\gg\sqrt m\).
For this last estimate the prime power ratio divided by \(\sqrt{p^j}\) is \((1-1/p)p^{j/2}/(j+1)\), at least one for \(p\ge7,\ j\ge1\), and bounded below by a positive constant for each smaller prime.

This proves \(D_{1,1,m}\ge0\) for every \(m\).
The equal-power cases follow by factoring \(\Phi_m(X^r,Y^r)\) over the orders \(l\) with \(l/\gcd(l,r)=m\), each occurring once.

<a id="mixed"></a>
## Unequal powers and the prime power lower bounds

Assume \(r>s\), the other case following by symmetry.
For two neutral labels the angular combination \(\sigma r\arg(y_i)-\tau s\arg(y_j)\) in turns is uniform unless \(r=hs\) for some \(2\le h\le Q\) and the two labels come in order from the first and second added groups for \(h\), with equal signs.
Indeed all other choices leave a nonzero integer coefficient of an independent uniform rotation.
In the exceptional case the contribution to \(D_{r,s,m}\) from these two groups is
\[
                         \frac{M^2}{b}\mathbb E K_m(sZ_h),\qquad
             Z_h=\eta_h+U'-hU,                                       \tag{9}
\]
where \(U,U'\) are independent uniform offsets on \([0,w]\).

The purpose of the density (4) is the identity
\[
 \mathbb E K_1(l Z_h)=
 \begin{cases}
     \epsilon(1+O(E)), &1\le l\le H,\\
     0,&l>H,
 \end{cases}
 \qquad E=(1+\log H)^2(HQw)^2.                                       \tag{10}
\]
Indeed the [Fourier coefficients of the circle logarithm](Yin_C_G0147_v225.md#energy) at nonzero frequencies \(j\) are \(-1/(2|j|)\).
Only finitely many enter the integral against (4).
The expectation equals
\[
             \epsilon\sum_{j\le H/l}\frac{d_{lj}}j
                  \mathbb E\cos(2\pi lj(U'-hU)).
\]
Replacing the cosine by one costs \(O(\epsilon E)\).
For \(l\le H\) the remaining sum without \(\epsilon\) is
\(\sum_{v\le H/l}v^{-1}\sum_{u\mid v}\mu_{\rm M}(u)=1\).

For \(m=1\) this gives a nonnegative contribution, at least \(4\log Q\) when \(r=hs\) with \(2\le h\le Q\) and \(s\le H\).
For \(m>1,\ sm\le H\), the main terms in (8) cancel, so (9) is \(O(\log Q\,\tau(m) E)\).
This is \(o(\delta\varphi(m))\) uniformly.
For \(sm>H\) the bound \(O(\log Q\,\tau(m))\) suffices since
\[
   \frac{\delta s\varphi(m)}{\tau(m)}
            \gg\delta s\sqrt m\ge\delta\sqrt H=R^3 .
\]
Thus (6) gives \(D_{r,s,m}\ge0\) throughout.

For \(r=hs,\ h\ge2\), if \(r\le Q\), the lower bound \(4\log Q\) for (9) at \(m=1\) implies \(D_{r,s,1}\ge\log r\).
If \(r>Q\), already \(\delta r\ge\log r\) for large \(R\), so (6) suffices.
To pass from \(D_{r,s,1}\) to the normalized expected log resultant, include all pairs of powers from the same label as well.
Their angular differences are uniform for every sign choice because \(r\ne s\), and after averaging over signs the larger log modulus has nonnegative mean.
This proves (1).

<a id="scope"></a>
## Limits of the comparison with strict records

The choice \(\mu=2/R\) gives \(\mu(\log d/\log\log d)^3\to\infty\), consistent with the [degree lower bound with coefficient \(9/4\)](Yin_C_G0147_v268.md#statement) for power-stable units and with [Voutier's explicit lower bounds](../audits/literature/Vou96/Yin_U001.md#height).
This numerical comparison does not impose the full weighted arithmetic inequality there or [minimality among integer polynomials](Yin_C_G0933_v35.md#records).
The continuous angles imply that almost surely the roots are not algebraic.
The model supplies no number field, nonarchimedean valuations or coefficient congruences.

For an actual integral polynomial the complete resultant is the same integer at every embedding.
Here even \(|\operatorname{Res}(P_1,P_2)|\) can be arbitrarily small with positive probability.
Holding the other parameters fixed and varying \(\Omega\), a point of (3) can reach one, making the two polynomials share a root.
The resultant varies continuously in \(\Omega\) and is nonzero almost surely.
Thus (2) rules out a constant-loss improvement based solely on the stated averaged comparisons.
A lower bound \(\log k-O(1)\) for actual records remains open in this argument.

## Assessment history

### Decision clusters

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:52 |
| status | proved |
| reason | I accept (1) and (2) as statements about expectations over complex lists. Products of the indicated factors use complete primitive classes in the comparison between two distinct coordinates. The transfer of the analytic estimate needs no finite content bound. A single algebraic orbit would impose further conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrarily large sizes, list symmetries, every integer range in (1), fixed products and sublists, balanced weights and (2). |
| argument | [Law](#law) | Parameter choices, offsets, separation, density, inversions, torsion exclusions and one-coordinate tests. |
| argument | [Cost](#cost) | Conditional second moment, two coverings, remaining poles, (5) and transfer of the lower estimate. |
| argument | [Equal powers](#equal) | Normalization, (6)–(8), three order ranges and factorization at all equal powers. |
| argument | [Mixed powers](#mixed) | All resonances, (9)–(10), truncation, uniform absorption and full normalized resultants. |
| argument | [Scope](#scope) | Degree comparisons, continuous law, small resultant and limits for genuine records. |
| support | [Cyclotomic convention](Yin_C_G0975_v2.md#integer) | Homogeneous product definition only. |
| dependency | [Circle mean](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula on linear factors including boundary zeros. |
| dependency | [Fourier expansion](Yin_C_G0147_v225.md#energy) | Integrable radial limit, zero mean and nonzero Fourier coefficients of the circle logarithm. |
| support | [Tower indexing](Yin_C_G0147_v225.md#tower) | Prime power indices and arithmetic hypotheses for the comparison. |
| support | [Prime powers](Yin_C_G0147_v225.md#proof) | Numerical comparison with the normalized bound in (9) only. |
| dependency | [Signed derivatives](Yin_C_G0983_v2.md#bounds) | Identity (3), \(B=k\), parameters and analytic lower bound without finite content. |
| dependency | [Arcs](Yin_C_G0983_v2.md#arcs) | Reflected energy, smoothing, near and far poles and normalized pair counts. |
| dependency | [Moderate tail](Yin_C_G0983_v2.md#moderate) | Exchangeable sampling, weighted disjoint pairs and sign estimate in (7)–(9). |
| dependency | [Deep tail](Yin_C_G0983_v2.md#deep) | Equal absolute weights, both pools, normalized distances, minimizing term and integrated counts in (10)–(13). |
| support | [Degree comparison](Yin_C_G0147_v268.md#statement) | Scope of (1) and the coefficient \(9/4\) in (2) only. |
| support | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Recorded Theorem and Corollary 2 in total logarithmic measure. |
| support | [Records](Yin_C_G0933_v35.md#records) | Degree minimum and strict decrease in (9) only. |
| review | [R2704](../audits/reviews/Yin_R_G2704_v1.md#finding) | Independent full review of the distribution, the angular estimates, all powers and orders, the lower bound and the stated comparison limits. |

## Current assessment

[Selected decision](#decision-clusters)
