---
author: Yin
---

# Logarithmic energy and distances in a pencil over varying number fields

<a id="statement"></a>
## Two estimates independent of the field degree

On 29 December 2026 UTC I investigated [complete inverse images](../strategies/Yin_S_G0057.md#fibers) in draft D181 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The main researcher proposed using the estimates for one embedding before averaging, with the same fraction of points deleted at each embedding.
The [argument for bounded degree](Yin_C_G0976_v1.md#energy) compares the sum of the energies at finitely many embeddings with a discrete cost at the finite places.
When the degree grows, averaging the estimate for three points within each embedding controls the contribution of any set of embeddings of vanishing proportion.
This gives a vanishing finite cost and a bound on the loss from the distances to an arbitrary target after a fixed fraction of deletions.

Let \(K\) be a number field and let \(U,V\in K[z]\) be coprime with
\[
 U(0)=1,\qquad V=z^b C,\qquad b\ge1,\qquad C(0)=1 .
\]
Let \(y_0=0,y_1,\ldots,y_{n-1}\in K\) be distinct, with \(n\ge3\), and put \(P_i=U-y_iV\).
Write \(w(P)\) for the sum of the [absolute logarithmic Weil heights](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) of all roots with multiplicity.
Use natural logarithms, \(\log^+t=\log\max(1,t)\) for \(t\ge0\), and \(\log^-t=\log^+(1/t)\) for \(t>0\).
Let \(\mathbb E_\sigma\) be the uniform average over the embeddings \(K\hookrightarrow\mathbb C\).
Write \(\sum_f\) for the sum over finite places \(v\mid p\) with weights \([K_v:\mathbb Q_p]/[K:\mathbb Q]\), using \(|p|_v=1/p\) and the maximum coefficient norm \(\|\cdot\|_v\).
Consider any sequence of these data with \(n\to\infty\) and \(\varepsilon=\max_i w(P_i)\to0\).

**Lemma.**
For \(z_i=\sigma(y_i)\) and the ordered energy \(E_\sigma=\frac1{n(n-1)}\sum_{i\ne j}\log|z_i-z_j|\), one has
\[
 \mathbb E_\sigma |E_\sigma|\longrightarrow0,\qquad
 \gamma=\sum_f\log\max(\|U\|_v,\|V\|_v)\longrightarrow0,\qquad
 \max_i h(y_i)=O(1).                                                \tag{1}
\]
Use the [projective distance with the maximum norm](Yin_C_G0975_v1.md#statement)
\[
 d(p,q)=\frac{|\det(p,q)|}{\|p\|_\infty\|q\|_\infty}
\]
on \(\mathbb P^1(\mathbb C)\), identifying \(z\) with \((z,1)\) and infinity with \((1,0)\).
Fix \(0<\delta<1/4\) and put \(k=\lceil\delta n\rceil\).
At each \(x\in\mathbb P^1(\mathbb C)\) let \(d_1(x)\le\cdots\le d_n(x)\) be the ordered distances from \(x\) to the \(z_i\).
There is an absolute \(B\), independent of \(\delta\), such that
\[
 L_\sigma=\sup_x\left(-\frac1n\sum_{j=k+1}^n\log d_j(x)\right)_+,
 \qquad
 \limsup_{n\to\infty}\mathbb E_\sigma L_\sigma\le B .                 \tag{2}
\]
Here \(t_+=\max(0,t)\), and the distances in the sum are positive by distinctness.
The limit in (2) is taken at fixed \(\delta\).

<a id="finite"></a>
## Finite minors and the mean energy

Write \(m\) for [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) and set
\[
 \mu_i=m(P_i^\sigma),\qquad \mu=\frac1n\sum_i\mu_i,\qquad
 F_i=\sum_f\log\|P_i\|_v .
\]
The [height identity for one polynomial](Yin_C_G0975_v2.md#height) gives \(\mathbb E_\sigma\mu_i+F_i=w(P_i)\le\varepsilon\), including constant fibers.
Every term is nonnegative since \(P_i(0)=1\).

As in the [minor calculation](Yin_C_G0976_v1.md#minors), let \(\Delta_v\) be the maximum absolute value at \(v\) of the \(2\times2\) minors of the coefficient rows of \(U,V\), padded by zeros.
The minors using column zero give \(\Delta_v\ge\|V\|_v\ge1\).
For \(i\ne j\), taking the corresponding minors of \(P_i,P_j\) gives
\[
 |y_i-y_j|_v\Delta_v\le\|P_i\|_v\|P_j\|_v.
\]
Use the product formula for each difference and average over ordered pairs to obtain
\[
 0\le\sum_f\log\Delta_v\le\mathbb E_\sigma E_\sigma+2\varepsilon,
 \qquad
 0\le\gamma\le F_0+\sum_f\log\Delta_v .                             \tag{3}
\]
Also \([z^b](P_0-P_i)=y_i\) gives \(\sum_f\log^+|y_i|_v\le F_0+F_i\).

<a id="triples"></a>
## Averaging the estimate for three points

Fix an embedding and abbreviate \(E_\sigma\) by \(E\).
Write \(X,Z\) for the ordered pair averages of \(\log^+|z_i-z_j|\) and \(\log^-|z_i-z_j|\), so \(E=X-Z\).
For a triple of distinct indices let \(D\) be its diameter, \(M\) the sum of its three \(\mu_i\), and \(N\) the sum of the negative logarithmic parts for its three unordered pairs.
The [diameter estimate (9)](Yin_C_G0345_v991.md#triple) gives \(D\ll e^M(1+M+N)\).
Its [complex hypotheses](Yin_C_G0976_v1.md#diameters) hold since the fibers have constant one and are pairwise coprime, and \(V^\sigma\) starts with \(z^b\).
Using \(\log(1+N)\le N/6+O(1)\) gives an absolute \(A\ge1\) such that
\[
                   \log^+ D\le A+2M+N/6 .                            \tag{4}
\]
The average of \(\log^+\) over the three distances is at most \(\log^+D\).
Averaging over triples, the means of \(M,N\) are \(3\mu,3Z\), respectively.
Consequently
\[
 X\le A+6\mu+Z/2,\qquad
 E\le A+6\mu-Z/2 .                                                  \tag{5}
\]

Choose one triple with \(M+N\le3(\mu+Z)\) and denote two of its points by \(a,a'\).
If \(z_i\) is within distance one of either, then \(|z_i-a|\le1+D\) for this triple.
Otherwise apply (4) to \(a,a',z_i\), whose sum of negative logarithmic parts is at most \(N\).
In both cases
\[
 \log^+|z_i-a|\le A+\log2+2\mu_i+6(\mu+Z).
\]
Using this also for \(z_0=0\) and applying (5) to \(Z\), we find an absolute \(A_1\) with
\[
               \log^+|z_i|\le A_1(1+\mu_i+\mu_0+\mu+|E|).           \tag{6}
\]

<a id="energy"></a>
## The limit at one embedding

Consider a sequence with one embedding chosen at each stage and
\[
                       \mu+\mu_0\to0,\qquad \liminf E\ge0 .          \tag{7}
\]
By (5) we may pass to a subsequence with \(E\to e\ge0\).
Eventually \(|E|\le A+6\), so (6) gives \(\log^+|z_i|\ll1+\mu_i\) with an absolute constant.
Set \(\eta=n^{-1}+\sqrt\mu\) and retain the indices in \(\mathcal A=\{i:\mu_i\le\eta\}\).
Their points lie in a disk \(|z|\le R\) with \(R\ge1\) absolute.
The discarded indices have number \(o(n)\) and sum of measures \(o(n)\).
Since \(\log^+|z_i-z_j|\le\log2+\log^+|z_i|+\log^+|z_j|\), the pairs meeting this discarded set contribute \(o(1)\) to \(X\).

Pass to a further subsequence on which the uniform probabilities on the retained points converge weakly to a probability \(\lambda\) on this [compact disk](../audits/literature/Wal18/Yin_U001.md#wal18-u001).
As in [the truncation giving (4) in C976 v1](Yin_C_G0976_v1.md#diameters),
\[
 \mathcal I(\lambda)=\iint\log|z-w|\,d\lambda(z)d\lambda(w)\ge e .
\]
Indeed, truncation below at \(\log r\), for fixed \(0<r<1\), gives a continuous kernel, diagonal contribution \((\log r)/|\mathcal A|\) and off-diagonal integral at least \(n(n-1)(E-o(1))/|\mathcal A|^2\).
Take the weak limit and then \(r\downarrow0\).
The positive part is bounded on the disk, so the kernel is absolutely integrable and \(\lambda\) has no atoms.

Apply the [image energy comparison of C976 v1](Yin_C_G0976_v1.md#energy) at order \(b\) without translation.
In detail, the [rounding argument](Yin_C_G0345_v991.md#sample) gives \(\lfloor\eta^{-1/2}\rfloor\) distinct retained points with empirical probabilities tending to \(\lambda\) and sum of fiber measures \(O(\sqrt\eta)\).
The limit is atomless, the points are bounded, the pair is coprime and \(z(U^\sigma(V^\sigma)'-V^\sigma(U^\sigma)')\) starts with \(bz^b\).
These are the hypotheses for the local calculation in C976 v1 through the signed energy inequality before summing over embeddings.
In the notation of that comparison the radii \(\rho\) satisfy \(b|\log\rho|\to0\), and \(q=m(V^\sigma(\rho z))\) satisfies
\[
        b\log\rho\le q,\qquad q+\mathcal I(\lambda)\le o(1).
\]
Thus \(0\le e\le\mathcal I(\lambda)\le0\) and \(q\to0\).
The [circle tests (23)–(25)](Yin_C_G0345_v991.md#energy) now give
\[
         \int\log\max(r,|x-z|)\,d\lambda(z)\ge0
                        \qquad(x\in\mathbb C,\ r>0).
\]
Here the signed energy of the difference of the image law and \(\lambda\) tends to zero by the same comparison, and each fixed circle has finite mutual energy by logarithmic truncation.
Letting \(r\downarrow0\) gives
\[
                     \int\log|x-z|\,d\lambda(z)\ge0
                              \qquad(x\in\mathbb C).                 \tag{8}
\]
Every subsequence under (7) admits this extraction, so \(E\to0\) under (7).

<a id="averages"></a>
## Returning to the average over the embeddings

Set \(s=n^{-1}+\sqrt{\varepsilon}\).
On the embeddings with \(\mu+\mu_0\le s\), the positive part \(E_+\) tends uniformly to zero.
Otherwise a sequence of embeddings with \(E\) bounded below by a fixed positive number would satisfy (7), contradicting \(E\to0\).
The remaining embeddings have proportion at most \(2\varepsilon/s=o(1)\), and by (5) their contribution to \(\mathbb E_\sigma E_+\) is at most \(2A\varepsilon/s+6\varepsilon=o(1)\).
Therefore (3) gives
\[
 \mathbb E_\sigma |E_\sigma|
    =2\mathbb E_\sigma (E_\sigma)_+-\mathbb E_\sigma E_\sigma
    \le 2\mathbb E_\sigma (E_\sigma)_++2\varepsilon=o(1).
\]
Equations (3) and (6) now prove (1), using \(\sum_f\log^+|y_i|_v\le2\varepsilon\) for each index.

<a id="deletions"></a>
## Deleting the closest points

First consider any sequence satisfying (7), with the preceding subsequences and limit \(\lambda\).
The empirical probabilities \(\lambda_n\) on all \(n\) points converge weakly on \(\mathbb P^1(\mathbb C)\) to \(\lambda\), since the discarded fraction tends to zero.
Choose targets \(x_n\) attaining the supremum in (2) and pass to a subsequence with \(x_n\to x\) in the projective line.
Such targets exist since the ordered distances are continuous and \(d_{k+1}\) is positive on the compact projective line.
Then \(\liminf d_{k+1}(x_n)>0\).
Indeed if these distances tend to zero on a subsequence, every neighborhood of \(x\) eventually contains at least \(k+1\) points by continuity of \(d\) and its positive minimum away from the diagonal on compact sets.
Testing with continuous functions equal to one near \(x\) and supported in arbitrarily small neighborhoods gives \(\lambda(\{x\})\ge\delta\), a contradiction.

Choose \(T>0\) so that eventually \(d_{k+1}(x_n)\ge e^{-T}\).
The kernel \(g_T(u,z)=\min(T,(-\log d(u,z))_+)\), with value \(T\) on the diagonal, is continuous on the compact product.
By including the deleted terms after this truncation we obtain
\[
 L_\sigma
 \le\int g_T(x_n,z)\,d\lambda_n(z)
 \longrightarrow\int g_T(x,z)\,d\lambda(z)
 \le\int(-\log d(x,z))_+\,d\lambda(z) .
\]
This step uses uniform continuity in the target.
If \(|x|\le2R\), then (8) and \(d\le2\) give the bound
\[
 \int(-\log d(x,z))_+\,d\lambda(z)
 \le\log 2+\log^+|x|+\int\log^+|z|\,d\lambda(z)
                   -\int\log|x-z|\,d\lambda(z)
 \le\log(4R^2).
\]
If \(|x|>2R\) or \(x=\infty\), we have \(d(x,z)\ge1/(2R)\) throughout the support.
Thus under (7) every subsequence admits a further subsequence giving the bound \(B=\log(4R^2)\) for the upper limit of \(L_\sigma\).
The truncation level \(T\) may depend on the fraction deleted, but \(B\) is absolute.

For the other embeddings a crude bound suffices.
Put \(H_\sigma=n^{-1}\sum_i\log^+|z_i|\).
Order the points as \(p_1,\ldots,p_n\) by their distances to a given target.
The [determinant identity for unit lifts](Yin_C_G0975_v1.md#discriminant) gives \(d(p_i,p_j)\le d_i+d_j\le2d_j\) for \(i\le k<j\).
All pair terms \(\log(2/d(p_i,p_j))\) are nonnegative.
Consequently
\[
 k\sum_{j>k}(-\log d_j)_+
 \le\sum_{i\ne j}\log\frac{2}{d(p_i,p_j)}
 =n(n-1)(\log2+2H_\sigma-E_\sigma).
\]
By (6) it follows that
\[
                 L_\sigma\ll\delta^{-1}(1+\mu+\mu_0+|E_\sigma|).
\]
By (1) the mean \(a_n\) of \(\mu+\mu_0+|E_\sigma|\) tends to zero.
The embeddings where this quantity exceeds \(\sqrt{a_n}+1/n\) have vanishing proportion, so the last bound gives a contribution \(o(1)\) at each fixed \(\delta\).
On the complementary set \(L_\sigma\le B+o(1)\) uniformly, since any violating sequence satisfies (7).
This proves (2).

The estimates use complete fibers and give no control of the rest of a fiber from the height sum of just one factor.

## Assessment history

### Decision deletions

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:37 |
| status | proved |
| reason | I accept the bounds for every fixed fraction of deletions. The three-point estimates control the exceptional embeddings, and at the other embeddings the limiting potential bounds the truncated distance integral by an absolute constant independent of the fraction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v4 statement](#statement) | All sequences, complete fibers, varying fields and orders, ordered energy, heights, targets and fixed deletion fractions in (1)–(2). |
| argument | [Finite places](#finite) | Root heights, minor inequality, ordered pair counts, coefficient bounds and (3). |
| argument | [Triples](#triples) | Absolute constants, triple averages, anchor pair and the zero parameter in (4)–(6). |
| argument | [One embedding](#energy) | Extraction under (7), discarded pairs, sample, order \(b\), signed energy, circle tests and (8). |
| argument | [Embedding averages](#averages) | Uniform positive parts, exceptional contribution, mean absolute energy and both other conclusions of (1). |
| argument | [Deletions](#deletions) | Ordered distances, moving targets, infinity, truncation, absolute bound and exceptional embeddings in (2). |
| dependency | [C975 v1 distance](Yin_C_G0975_v1.md#statement) | Maximum norm, projective representatives and ordering convention. |
| dependency | [C975 v1 identity](Yin_C_G0975_v1.md#discriminant) | Unit lifts and the determinant identity with the complex triangle inequality. |
| dependency | [C975 v2 height](Yin_C_G0975_v2.md#height) | Formula (2) for arbitrary nonzero polynomials, with local degree weights and constants. |
| dependency | [C976 v1 minors](Yin_C_G0976_v1.md#minors) | Minor calculation and comparison with the discrete finite cost. |
| dependency | [C976 v1 diameters](Yin_C_G0976_v1.md#diameters) | Complex hypotheses for the triple estimate and the lower truncation in (4). |
| dependency | [C976 v1 image comparison](Yin_C_G0976_v1.md#energy) | Single embedding through the signed inequality and comparison with the bounded-degree summation. |
| dependency | [C345 v991 coefficients](Yin_C_G0345_v991.md#coefficients) | Reflections and the centered first coefficient estimate (5)–(6). |
| dependency | [C345 v991 annulus](Yin_C_G0345_v991.md#annulus) | Radial monotonicity and the analytic and disk factor integrals in (8). |
| dependency | [C345 v991 diameter](Yin_C_G0345_v991.md#triple) | Interpolation, Wronskian and iteration in (9) at initial coefficient one. |
| dependency | [C345 v991 sample](Yin_C_G0345_v991.md#sample) | Compact truncation and grid rounding in (11)–(12) for already bounded labels. |
| dependency | [C345 v991 derivatives](Yin_C_G0345_v991.md#orders) | Separated partners and (13)–(15) only at \(J=b\). |
| dependency | [C345 v991 contacts](Yin_C_G0345_v991.md#contacts) | Vanishing disk masses and conditional logarithmic averaging in (17)–(18). |
| dependency | [C345 v991 radii](Yin_C_G0345_v991.md#radii) | Fixed iteration, moving truncation, pole avoidance and the smoothed mean in (19)–(20). |
| dependency | [C345 v991 energy](Yin_C_G0345_v991.md#energy) | Integrability, Gaussian sign, comparison and fixed circle tests (21)–(25). |
| dependency | [C345 v991 sources](Yin_C_G0345_v991.md#sources) | Analytic input scopes and method attribution. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | arXiv v5, §2, p. 4, local degree weights and absolute height in any containing field. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, §1, degree divisor, extension invariance, zero and multiplicities. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | arXiv v1, §1, pp. 1–2, Haar probability and the one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, §1.2, centered (1.2) and boundary zeros. |
| dependency | [Wal18](../audits/literature/Wal18/Yin_U001.md#wal18-u001) | Notes of 4 January 2018, Proposition 7.2.4, printed pp. 64–65, weak compactness on a closed disk. |
| review | [R2651](../audits/reviews/Yin_R_G2651_v1.md#finding) | Isolated independent review of the minors, diameter, image energies, all averages and the order of the limits. |

## Current assessment

[Selected decision](#decision-deletions)
