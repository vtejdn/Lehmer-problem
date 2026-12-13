---
author: Yin
---

# Finite translate counts and recovery of integer jumps from coarse observations

<a id="statement"></a>
## A bound before taking the translate limit

Use the [setting of v5](Yin_C_G0927_v5.md#statement), including all its units, powers, lifts, independent Haar \(Y,Z\) and common measurable minimizing rules.
Write \(F=H/(X-1)\), \(Q=HP\), \(s=\deg Q\), and \(|U|_1\) for the sum of absolute coefficients of a polynomial.
Recall that \(r_i=Y+iZ+x_N(Y+iZ)\in X_Q\), that \(w_i=r_{i+2}-2r_{i+1}+r_i\in X_H\), and that \(C_i\) is the class modulo \(G\mathbb Z^{N-D}\) of
\[
                        a_i=n_{i+2}-2n_{i+1}+n_i .
\]
Write \(\mathbf a=(a_i)_{0\le i<m-2}\), with \(m\ge3\), \(N>D\).
Let \(\mathcal W\) report for each \(w_i\) the first center in a fixed ordered cover of \(X_H\) within \(1/q\) on the first \(N\) coordinates in maximum circle distance.
Here the integer \(q\) is any sufficiently large **fixed** resolution as specified [below](#parameters).
Use the [cover of v1](Yin_C_G0927_v1.md#weights), with at most \(C_{H,q}e^{\sigma N}\) centers.
All entropies are in nats.

For every fixed input,
\[
 \boxed{
 \lim_{m\to\infty}\limsup_{N\to\infty}
 \frac{\mathcal H(\mathbf a\mid\mathcal W)
       +\mathcal H(D_1,\mathbf a\mid Z,\mathcal W)}{N}=0 .}       \tag{1}
\]
Thus even the integer second differences can be retained when counting information by these coarse observations.
In particular \(\mathcal W\) is determined by \(\mathbf C\) by [v5, the Gram injection](Yin_C_G0927_v5.md#gram), and conditioning on \(\mathcal W\) in place of \(\mathbf C\) loses \(o(N)\) nats in the stated order, also with additional side information.

The proof gives a finite-\(m\) estimate.
Choose a joining tolerance \(0<\omega<1\), block length \(B\), threshold \(0<\lambda<1\) and \(m\) by [the parameter rules](#parameters).
Put
\[
 \begin{aligned}
 b_B&=\frac{2\omega}{\delta}+\frac{G_\omega}{B\delta},
 & p_m&=\frac{16s}{\eta^2}\left(\frac1m+\frac1{u\epsilon^2}\right),\\
 E_B(x)&=\frac{\log 2+s\log J+4x\log K_B}{B}.
 \end{aligned}                                                    \tag{2}
\]
Each of the two entropies in (1) divided by \(N\) has upper limit at most \(E_B(b_B+p_m)\).
Given any list of at most \(\exp((h\nu-\tau)N)\) possible \(\mathcal W\), the probability of including the true one satisfies
\[
              \limsup_{N\to\infty}\Pr(\text{success})
                     \le \frac{b_B+p_m}{\lambda}
              \qquad\text{if }\tau>E_B(\lambda).                 \tag{3}
\]
Take \(h=1\) if the list can use \(Z\), and \(h=2\) without side information.
The estimates average over both Haar inputs.
They apply to any subsequence of lengths.

**Provenance.**
This proof draft was developed by Yin's research delegate on 13 December 2026 UTC for the algebraic agent-S delegate's [translation question](../strategies/Yin_S_G0006.md#translated-minimizers) and the [volume test of v7](Yin_C_G0927_v7.md#volume-test).
The phase lists are from [v5](Yin_C_G0927_v5.md#recovery).
The changes are a uniform correction with a prescribed constant, a bound on deficient blocks of an actual global minimizer, propagation between neighboring blocks and recovery before passage to the Gram quotient.
The [original inspiration from A455](../strategies/Yin_S_G0006.md#translated-minimizers) supplies no proof input.

<a id="fixed-constant"></a>
## Prescribing the constant in a local improvement

Put \(a=c_0\min(1,\sigma)\), with \(0<c_0\le1\) from [v1, the dissociation estimate for \(F\)](Yin_C_G0927_v1.md#density), as specified in [v3](Yin_C_G0927_v3.md#correction).
Let \(r\) be the larger of two and the length of the initial segment \(1,\ldots,j\) contained in \(A\), allowing length zero.
Take
\[
     0<t\le1/4,\qquad t^{r-1}\le a/(4\pi^2),\qquad
                  \delta=at/(4\pi^2).
\]
For every finite interval, arbitrary data \(y_j\) on it and prescribed constant \(c\), there exists \(x\in X_F\) with mean squared distance of \(y_j+c+x_j\) to the integers at most \(1/12-\delta\).

Indeed choose a set \(I\) of relative size at least \(a\) dissociated modulo \(F\) on that interval, translating indices to start at zero.
This uses the infimum over lengths in v1.
Apply the finite product of [v3, including the attribution there to Fan, Schmidt and Verbitskiy, §§4.1 and 5](Yin_C_G0927_v3.md#correction) on \(X_F\) with phases \(y_j+c\) and factors \(1+t\Re e(y_j+c+x_j)\).
Dissociation gives integral one.
At a harmonic \(\ell\ge1\) and position \(j\), a term in the character integral can survive only if
\[
                    F\mid \ell X^j+\sum_{i\in I}\varepsilon_i X^i,
                \qquad \varepsilon_i\in\{-1,0,1\}.
\]
The identically zero polynomial contributes \(t/2\) at \(\ell=1,\ j\in I\) only.
Every nonzero surviving polynomial requires at least \(r\) selected indices.
One index would give either an impossible monomial or \(\alpha^{a'(i-j)}=\pm\ell\) for \(a'\in A\), impossible for \(i\ne j\) since the power is a unit and \(\alpha\) is nontorsion.
When \(1,\ldots,r\in A\), fewer than \(r\) selected indices would give at most \(r\) distinct monomials after collection.
For \(l\) such monomials the first \(l\) equations use powers \(1,\ldots,l\) of distinct nonzero numbers \(\alpha^i\), an invertible Vandermonde system.
This argument is independent of the size of \(\ell\).

The total absolute weight of the surviving terms at \(t=1\) is at most one by taking zero phases, as in v3.
Thus all errors in each harmonic together cost at most \(t^r\).
The [squared-distance series of v2](Yin_C_G0927_v2.md#distortion) gives a saving at least \(at/(2\pi^2)-t^r/6\ge\delta\) in expectation under the product.
This proves existence without any additional constant rotation.
For the [small-measure powers](Yin_C_G0927_v2.md#statement), \(r=k\), \(\sigma>1/(32k^2)\), and a sufficiently small absolute \(t>0\) works because \(k^2t^{k-1}\) decreases for \(k\ge2,\ t\le1/4\).
Here \(\delta\) is at least an absolute positive multiple of \(\sigma\).

<a id="blocks"></a>
## Deficient blocks of the actual minimizer

Use the amplitude estimate [v3, (1)](Yin_C_G0927_v3.md#lattice) and [the two-piece construction there](Yin_C_G0927_v3.md#gluing).
For clarity the external input is the [strict cube specialization of Ban95, Lemmas 1.5, 2.6 and 2.10, with the sign qualification](../audits/literature/Ban95/Yin_U001.md#cube-covering).
It applies to each \(P_{a'}\) separately, with degree \(d\) and total measure \(a'\mu\).
By summing the errors over \(a'\in A\) one may join any two \(X_F\) segments, keeping one constant, with error at most \(|A| C_d e^{-g\mu/d}\) on both pieces when the pieces end at or before \(-g\) and start at zero, respectively.
Here \(C_d=4\sqrt2\,d\sqrt{\log(8d)/\pi}\).
The splitting of \(X_F\) and \(X_H\) into sums used in v3 follows for this \(A\) by the same real Vandermonde inversion, since the roots are distinct.
Set
\[
 g_i=\left\lceil\frac d\mu\log\frac{2^{i+1}|A|C_d}{\omega}\right\rceil,\qquad
 G_\omega=1+\frac d\mu\log\frac{4|A|C_d}{\omega}.
\]
Then \(\sum_{i\ge0}2^{-i-1}g_i\le G_\omega\).

Write \(M=\lfloor N/B\rfloor\ge1\).
Call a full block deficient if the expected mean cost there for \(r_0\) exceeds \(1/12-\delta/2\).
This classification is deterministic.
We claim that the fraction of such blocks is at most
\[
                              b_B+\frac1{2M\delta}.              \tag{4}
\]
In each realization, keep the same constant of the original global correction, retain its \(X_F\) part on the other blocks and replace that part on the deficient blocks by the preceding local improvements.
Only pointwise existence is required.
Pad the \(M\) pieces to a power of two less than \(2M\) by arbitrary further pieces of length \(B\).
Join adjacent pairs in a binary tree, with level zero at the bottom.
At a join at level \(i\) allow the loss of the last \(g_i\) positions in the left child, or all its positions if shorter.
Use the right start as time zero.
The number of positions discarded is at most \(2MG_\omega\), and on each remaining position the accumulated circle error is at most \(\sum_i\omega 2^{-i-1}=\omega\).
Squared circle distance is 1-Lipschitz and takes values in \([0,1/4]\).
Thus the loss in total cost relative to the separate prescriptions is at most \(MB\omega+2MG_\omega/4\), plus \(B/4\) for the unassigned final remainder.
The resulting single correction cannot beat the original global minimum.
Taking expectations, each deficient block would have saved at least \(B\delta/2\) before those losses.
This proves (4), with no unknown convergence threshold for the expected minimum.

<a id="parameters"></a>
## Parameters and local phase readings

Choose an integer \(L\ge1\) with \(1/(\pi^2L)<\delta/8\) and put \(\eta=\delta/8\).
Use the [spanning bound \(K_Q\) of v2](Yin_C_G0927_v2.md#span), whose proof gives it by finitely many determinants modulo powers of three.
The hypotheses hold by [v4, separation under powers](Yin_C_G0927_v4.md#orders).
Choose integers
\[
 q> 8\max\{L,|Q|_1,|H|_1|P|_1,2\},\qquad
 B\ge s,\qquad K_Q/B<\delta/8 .
\]
On each nondeficient block choose \(s\) positions and harmonics \(1\le\ell\le L\) as in [v5, Fourier coefficients](Yin_C_G0927_v5.md#bias).
Indeed more than \(K_Q\) positions have some \(|c_{j,\ell}|=|\mathbb E e(\ell r_{0,j})|\ge\eta\), since otherwise the squared-distance series bounds the saving by \(1/(\pi^2 L)+\eta+K_Q/B<\delta/2\).
Use any deterministic independent set of \(s\) rows obtained from these positions.
They form an integer matrix \(U\) whose rows are the coefficient vectors of \(\ell X^{j-j_0}\bmod Q\), with \(j_0\) the block start.

Let \(A_Q\) be the forward shift on \(s\) consecutive real coordinates.
Use the maximum norm and its induced matrix norm and set
\[
 \begin{split}
 R_B&=(1+|Q|_1)^{B+s},\qquad T_B=s!(LR_B)^{s-1},\\
 \epsilon&=(4qR_B^2T_B)^{-1},\qquad
 J=\left\lceil4(16\pi/\eta+1)/\eta^2\right\rceil,\qquad
 u=\lfloor\epsilon m\rfloor .
 \end{split}
\]
Thus \(\|A_Q^j\|\le R_B\) for \(0\le j\le B+s\), and \(\|U^{-1}\|\le T_B\) by the adjugate since \(|\det U|\ge1\).
Require \(u\ge1\) and \(\pi L/m\le\eta\epsilon/8\).
For \(V_{Q,B}\) the matrix of columns \(X^j\bmod Q\), \(0\le j<B\), let
\[
                 K_B=\left\lceil(2q)^s
               \sqrt{\det(V_{Q,B}V_{Q,B}^t)}/v_s\right\rceil ,
\]
where \(v_s\) is the Euclidean unit ball volume in dimension \(s\).
There is a cover of the \(B\)-windows of \(X_Q\) by at most \(K_B\) balls of radius \(1/q\) in maximum circle distance.
Indeed in initial real coordinates the ellipsoid \(\|V_{Q,B}^t x\|_2<1/(2q)\) lies in the injective cube since \(B\ge s\).
Its volume is \(v_s(2q)^{-s}/\sqrt{\det(V_{Q,B}V_{Q,B}^t)}\).
Its translates about a maximal separated set at distance \(1/q\) are disjoint, proving the bound.
By [C209, parts A and B](Yin_C_G0209_v1.md#statement), \(\log K_B/B\to\nu+\sigma\) at fixed input.

We will use the following elementary refinement twice.
For \(U_0=H\) or \(Q\), if a collection of length \(N\ge s\) windows in \(X_{U_0}\) has diameter at most \(2/q\), their differences from a fixed representative, lifted coordinatewise within \(2/q\) of zero, satisfy the real recurrence.
Indeed each recurrence reading is integral of modulus at most \(2|U_0|_1/q<1\).
In the real recurrence space of dimension \(\deg U_0\) with the window maximum norm, the lifted differences lie in a ball of radius \(2/q\).
They admit a cover at radius \(e>0\) with at most \((1+4/(qe))^{\deg U_0}\) centers by packing disjoint balls of radius \(e/2\).
The volume ratio uses the same norm in numerator and denominator.

First refine each reported \(w_i\) to error at most \(\min(m^{-3},N^{-2})\), costing \(O_{Q,m,q}(\log N)\) nats in total at fixed \(m\).
The refinements can be fixed in advance for every possible center.
From any such admissible array the [two averages of v5](Yin_C_G0927_v5.md#recovery) give at most \(J\) candidate pairs per chosen position for
\[
                \ell r_{0,j},\qquad \ell(r_{1,j}-r_{0,j}),
\]
to circle error \(\epsilon\), except for events of total probability at most \(p_m\) per nondeficient block.
Here and below this means one pair in the list has both errors at most \(\epsilon\).
To check the constants, require the means of \(e(\ell r_{i,j})\) at lengths \(m,u\) to differ from \(c_{j,\ell}\) by at most \(\eta/4,\eta\epsilon/4\), respectively.
Pairwise independence and [v5, (3)](Yin_C_G0927_v5.md#recovery) give the bound in (2) by summing over the \(s\) chosen positions.
On the grid of size \(\lceil16\pi m/\eta\rceil\) of v5 the nearest slope survives the threshold \(\eta/2\), since reconstruction and grid errors are bounded by \(\pi L/m+\eta/8\).
Orthogonality on the grid gives the stated \(J\).
For the shorter average the two errors are at most \(\eta\epsilon/8\) each.
After division by \(c_{j,\ell}\) the complex error is at most \(\epsilon/2\).
Projection to the nearest point of the unit circle at most doubles this chordal error, which suffices for circle error \(\epsilon\).
The slope grid itself is finer than \(\epsilon\).
The exceptional events depend on the true means only.

<a id="propagation"></a>
## Passing from good blocks to the whole window

Call a block bad if it is deficient or if one of its required mean bounds fails.
Let \(M_-\) count the bad blocks.
Thus \(\mathbb E M_-/M\le b_B+p_m+1/(2M\delta)\).
For a given refined array, encode the following information.

* Flag the bad blocks and choose the correct candidate pair at each selected position of every good block.
* On every bad block and the first block of each consecutive run of good blocks, supply the two \(K_B\)-cover indices for \(r_0\) and \(r_1-r_0\).
  These are both in \(X_Q\).
  Cover the remainder by two more indices, extending by the recurrence if needed.

There are at most \(2^M J^{sM}\) ways to supply the flags and local choices.
For fixed flags the other information has at most \(K_B^{4M_-+4}\) choices.

Two realizations with identical data now have \(r_0\) and \(r_1-r_0\) within \(2/q\) of each other throughout the window.
To see this, treat either sequence separately.
On a covered block the bound follows from the common center.
On a covered good block the lifted differences satisfy the real \(Q\)-recurrence.
At each selected position the harmonic times the real difference has modulus at most \(2L/q<1/2\).
Its circle distance to zero is at most \(2\epsilon\) by the chosen candidate.
Consequently the initial real difference vector has norm at most \(2T_B\epsilon\), by applying \(U^{-1}\).
Propagating it through the next block gives norm at most \(2R_B^2 T_B\epsilon<1/q\), first to the next start and then through its observations.
If that block is good, this real lift is again small enough to apply its own \(U^{-1}\) and restore the same bound at its start.
This proves the assertion by induction, including arbitrarily long runs.
The method avoids multiplying all possible interpolation determinants together.

For (3), the data fix \(H(S)Y\) and \(H(S)Z\) within diameter \(2|H|_1/q\) on the first \(N-D\) sites, by applying \(H(S)\) to the two sequences.
These points are independent Haar in \(X_P\) by [v2, distribution of the target](Yin_C_G0927_v2.md#lifting).
The first is still Haar given \(Z\).
Any set of windows of that diameter has Haar probability \(O_{P,H,q}(e^{-\nu N})\) by [the real endpoint argument of v5](Yin_C_G0927_v5.md#volume), since \(2|P|_1 |H|_1/q<1\).
The bound applies to each of the \(h\) points, taking a product in the unconditional case.
On \(M_-\le\lambda M\) the number of encodings per listed observation is at most \(\exp(NE_B(\lambda)+o(N))\), including the refinements.
Summing the Haar bounds and applying the first moment bound to the remaining event proves (3).

<a id="exact"></a>
## Resolving every integer second difference

On each set just encoded, refine \(r_0,r_1-r_0\) to \(N^{-2}\) by the same real recurrence packing.
This again costs \(O_{Q,m,q}(\log N)\) nats.
These covers can be based on any representative in each nonempty set, of which only finitely many are needed for fixed \(N,m\).
By summing the \(w_i\) twice, all \(r_i\) are then known with error \(O_m(N^{-2})\) on the entire window.

Let \(z_i\) denote the centered real residual for \(r_i\).
By [v5, least squares](Yin_C_G0927_v5.md#gram), \(\sum_j z_{i,j}=0\) since the constant vector lies in \(\ker T\).
Adding either sign of a coordinate vector and then subtracting its constant projection gives another admissible real residual, since a coordinate vector has integral \(T\)-image.
Minimality therefore gives
\[
                0\le \pm 2z_{i,j}+1-1/N,\qquad
                       |z_{i,j}|\le\tfrac12-\tfrac1{2N}.          \tag{5}
\]
For \(N\) large at fixed \(m\), centering the approximations preserves their error.
Rounding \(T(z_{i+2}-2z_{i+1}+z_i)\) from these approximations now recovers \(a_i\) exactly, since the error is \(O_m(|H|_1 N^{-2})\).
Given \(Z\), rounding \(T(z_1-z_0-\widetilde Z)\) likewise gives \(n_1-n_0\).
There is no need to specify a branch of a tie independently of the actual chosen residual.

For the entropy bound, charge \(M(\log 2+s\log J)\) nats for flags and choices, then at most \((4\mathbb E M_-+4)\log K_B\) nats for covers by conditioning on the flags.
All further refinements cost \(o(N)\) for fixed \(m\) and input.
This yields the entropy bounds following (2).
Take \(\omega\) small, then \(B\) large and then \(m\) large, always with \(N\) tending to infinity first.
The bound \(\log K_B/B\to\nu+\sigma\) shows that the resulting upper limits in (1) are zero.

<a id="volume"></a>
## An explicit test at one translate count

Use [the observations of v7](Yin_C_G0927_v7.md#scalar-test) in their stated reciprocal setting and on their stated lengths.
For the scalar conclusion assume the kernel estimate \(\log I_N=o(N)\) of [v7, (1)](Yin_C_G0927_v7.md#statement), with its [external gcd input](Yin_C_G0927_v7.md#gcd).
For full Gram classes instead one may omit that premise, take a decomposition as in [v6](Yin_C_G0927_v6.md#statement) and use only its [density-one lengths](Yin_C_G0927_v6.md#large-primes) if small primes are supplied.
With no primes supplied for free the full-class conclusion holds on all lengths.
For \(U,U'\) as in the [volume test](Yin_C_G0927_v7.md#volume-test), and any \(v\ge0\),
\[
 \limsup_{N\to\infty}
   \Pr\{\operatorname{vol}(U')/\operatorname{vol}(U)\ge e^{-vN}\}
         \le (b_B+p_m)/\lambda
 \quad\text{if}\quad v+2\sigma(R+1)+E_B(\lambda)<\nu .             \tag{6}
\]
Indeed at most \(e^{vN}\) conditional atoms have the specified probability for each transcript and first increment.
Their union given \(Z\) has at most \(\exp((v+2\sigma(R+1))N+o(N))\) possible full response vectors by [v6, the component count](Yin_C_G0927_v6.md#presentation) and the transcript costs in v7.
In the scalar case this includes the at most \(I_N^{m-2}\) choices of preimages.
Every full response determines the coarse report.
Apply (3) with \(h=1\) and a strict intermediate margin.

Given a strict margin \(\nu-v-2\sigma(R+1)>0\) and a desired positive probability bound, first make \(\lambda\) small compared to that margin divided by \(\nu+\sigma\).
Choose \(\omega\) small enough compared with \(\delta\lambda\) times the probability bound, then \(B\) large to satisfy the displayed strict inequality and make \(G_\omega/(B\delta)\) sufficiently small.
Finally increase \(m\) until the explicit term \(p_m\) suffices.
These choices bound the translate count before any limiting estimate in \(N\) is invoked.
They give no threshold in \(N\) for the scalar gcd loss.
The spanning constant and the precision required for propagation can grow rapidly with the input.
Even for the [shrinking powers](Yin_C_G0927_v2.md#statement) this gives no translate bound of order \(k\) and no [uniform gap](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision translate-counts-and-jumps

| Field | Value |
| --- | --- |
| date | 2026-12-13T13:52 |
| status | proved |
| reason | At fixed input and resolution the explicit translate count gives the stated recovery and conditional volume tests. Exceptional probabilities are averaged over both inputs. Neither the threshold nor the location of sufficiently large windows is uniform in the input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [v8 statement](#statement) | Entire claim, fixed settings and rules, all assertions (1)–(6), additional information, list sizes, quantifiers and limitations. |
| argument | [v8 prescribed constant](#fixed-constant) | Every interval and prescribed constant, all harmonics, support count, saving, dyadic schedule and absolute coefficient. |
| argument | [v8 deficient blocks](#blocks) | General power sets, lattice and joining constants, binary padding, discarded positions, pointwise comparison and (4). |
| argument | [v8 parameters](#parameters) | Spanning, Fourier thresholds, matrix bounds, both covers, resolution, grid and two-mean errors, list size and block probability in (2). |
| argument | [v8 propagation](#propagation) | Flags, runs, remainder, real inversion, both Haar exponents, averaging, exceptional fraction and (3). |
| argument | [v8 exact recovery](#exact) | Refinement, (5), centering, both integer roundings, entropy accounting, side information and ordered limits in (1)–(2). |
| argument | [v8 volume test](#volume) | Scalar and full responses, eligible lengths, heavy atoms, transcript and kernel costs, (6), strict margin, translate count and nonuniformity. |
| dependency | [v5 setting](Yin_C_G0927_v5.md#statement) | Algebraic inputs, translations, measurable rule, separate lifts, Gram classes, entropy convention and side information. |
| dependency | [v5 Gram map](Yin_C_G0927_v5.md#gram) | Orthogonality, representative changes, injection and the exact second-difference identity. |
| dependency | [v5 bias](Yin_C_G0927_v5.md#bias) | Selection of independent positions from block savings and the unconditional law. |
| dependency | [v5 phase lists](Yin_C_G0927_v5.md#recovery) | Pair law, variance (3), double summation, grid, both readings and uniformity over approximations with the v8 short length. |
| dependency | [v5 endpoint volumes](Yin_C_G0927_v5.md#volume) | Real lifting and endpoint estimate adapted to diameter and the shorter observation window. |
| dependency | [v1 tori](Yin_C_G0927_v1.md#torus) | Free coordinates, character test and Haar measure for the unit recurrences. |
| dependency | [v1 density](Yin_C_G0927_v1.md#density) | Contracting product, Gaussian comparison, residue count, shattering, dilation and finite infimum for F. |
| dependency | [v1 cover](Yin_C_G0927_v1.md#weights) | Observation volume and cover for a squarefree unit polynomial. |
| dependency | [v2 powers](Yin_C_G0927_v2.md#statement) | Small-measure choice, degree and measure ranges only. |
| dependency | [v2 series](Yin_C_G0927_v2.md#distortion) | Squared-distance coefficients, convergence, absolute sum and truncation. |
| dependency | [v2 lifting](Yin_C_G0927_v2.md#lifting) | Admissible lifts, least squares and Haar surjectivity for the present coprime factors. |
| dependency | [v2 spanning](Yin_C_G0927_v2.md#span) | Powered Vandermonde, finite determinants and 3-adic bound for linear hyperplanes. |
| dependency | [v3 product](Yin_C_G0927_v3.md#correction) | Choice of density constant, finite character expansion and weight bound before rotation. |
| dependency | [v4 separation](Yin_C_G0927_v4.md#orders) | All positive powers of roots, including one. |
| dependency | [v4 integer classes](Yin_C_G0927_v4.md#gram) | Correspondence for every minimizing choice and the terminal triangular block. |
| dependency | [v6 observations](Yin_C_G0927_v6.md#statement) | Fixed component decomposition, adaptive index sets and full-class observation model. |
| dependency | [v6 presentation](Yin_C_G0927_v6.md#presentation) | Integral quotient, order, number of components and resulting index cost. |
| dependency | [v6 free primes](Yin_C_G0927_v6.md#large-primes) | Valuation sum, prescribed dyadic sets, density-one restriction and log cardinality at fixed m. |
| dependency | [v7 hypotheses](Yin_C_G0927_v7.md#statement) | Reciprocity, fixed integral direction, index (1) and character (2). |
| dependency | [v7 gcd](Yin_C_G0927_v7.md#gcd) | Same-index theorem, normalized finite sum, fixed primes and length sets for growing cutoffs. |
| dependency | [v7 character](Yin_C_G0927_v7.md#derivative) | Kernel order, persistent ties and scalar second differences modulo one. |
| dependency | [v7 scalar test](Yin_C_G0927_v7.md#scalar-test) | Common denominator, permitted readings, adaptive indices, cardinalities and eligible lengths. |
| dependency | [v7 volume cells](Yin_C_G0927_v7.md#volume-test) | Haar interpretation, conditional mass and counting large atoms. |
| dependency | [C0209 A and B](Yin_C_G0209_v1.md#statement) | Fixed squarefree unit polynomials Q and H, Gram identity and limiting log rate. |
| dependency | [C0209 limit](Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Section length and fixed-degree normalization. |
| dependency | [C0901 prime estimate](Yin_C_G0901_v296.md#orders) | Binomial and dyadic prime count only. |
| dependency | [Banaszczyk cube](../audits/literature/Ban95/Yin_U001.md#cube-covering) | Lemmas 1.5, 2.6 and 2.10 at the strict budget and scaled gauges. |
| dependency | [Banaszczyk sign](../audits/literature/Ban95/Yin_U001.md#comparison-sign) | Opposing bounds on the shifted mass in the strict case. |
| dependency | [Gaussian comparison](../audits/literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) with bounded independent variables, nonsingular scales and nats. |
| dependency | [Deninger measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic normalization, including circle zeros. |
| dependency | [Deninger sections](../audits/literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 for the nonnegative squared-modulus symbols. |
| dependency | [Local zero count](../audits/literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and normalization of the locally proved power-series bound. |
| dependency | [Smyth criterion](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity at the small-measure specialization only. |
| dependency | [Xiao gcd](../audits/literature/Xia24/Yin_U001.md#gcd) | Theorem 4.2 for coprime polynomial-coefficient recurrences on each torsion progression. |
| dependency | [Xiao local rate](../audits/literature/Xia24/Yin_U001.md#arch) | Lemma 4.1 for a fixed finite place in the all-length scalar fixed-cutoff case. |
| review | [R1793](../audits/reviews/Yin_R_G1793_v1.md#finding) | Whole proof, local improvement, propagation, resolution, integer jumps and ordered limits. |

## Current assessment

[Selected decision](#decision-translate-counts-and-jumps)
