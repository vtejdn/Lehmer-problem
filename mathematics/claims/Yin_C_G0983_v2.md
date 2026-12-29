---
author: Yin
---

# Signed logarithmic derivatives of partial products of conjugate factors

On 29 December 2026 UTC I investigated this question in draft D209 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For [the comparison across embeddings](../strategies/Yin_S_G0059.md#selection), the coordinating researcher asked how much cancellation of integer weights can reduce the joint height of a logarithmic derivative, even after scalar multiplication.
The [leading coefficient estimate](Yin_C_G0983_v1.md#content) uses the sum of the weights and can lose everything when that sum vanishes.

<a id="bounds"></a>
## Dependence on the sum of absolute weights

Take a reciprocal algebraic unit of degree \(d\) and logarithmic Mahler measure \(\mu>0\) whose positive powers all have degree \(d\).
Use a [block with pure even permutations](Yin_C_G0953_v1.md#inputs) of size \(b\).
For its oriented representatives \(x_1,\ldots,x_b\) take \(a_i=x_i^n\) with \(n\ge1\).
Assume
\[
  2\le k\le b/3,\qquad
  t=h(a_i)=n\mu/d\le1,\qquad D=t+\frac{\log(2b)}b,
\]
where \(h\) is the absolute logarithmic Weil height.
The \(a_i\) are distinct algebraic units.
Take any \(k\) of them, numbered first, with nonzero integer weights \(w_i\) of greatest common divisor one.
Use the [partial product and logarithmic derivative](Yin_C_G0983_v1.md#derivative)
\[
 A(z)=\prod_{i=1}^k(z-a_i),\qquad
 F(z)=\sum_{i=1}^k w_i\frac z{z-a_i}=\frac{U(z)}{A(z)},\qquad
 B=\sum_i|w_i|,\qquad W=\sum_i w_i .
\]
For the [joint height](Yin_C_G0904_v282.md#statement) \(T\), every nonzero algebraic scalar \(\lambda\) satisfies
\[
 \begin{split}
 T(\lambda F)&\ge\sum_{U(\gamma)=0}h(\gamma)\\
 &\ge\log B+kt-\tfrac12\log(1+kD)-O(1+D^{1/4}\log k),\\
 T(F)&\le\log B+kt+2\log 2 .
 \end{split}                                                       \tag{1}
\]
Zeros are counted with multiplicity and all implied constants are absolute.
In particular, even for \(W=0\),
\[
       T(\lambda F)\ge
       \log B-\tfrac12\log\left(1+\frac{k\log(2b)}b\right)-O(1).      \tag{2}
\]
Indeed \(1+kD\le (1+k\log(2b)/b)(1+kt)\) and \(D^{1/4}\log k\ll 1+(kt)^{1/4}\) since \(k\le b\).
The positive term \(kt\) absorbs both losses depending on \(kt\).

For (1) the [sum of root heights](Yin_C_G0975_v2.md#height) and the [finite content estimate](Yin_C_G0983_v1.md#content) give
\[
 T(\lambda F)\ge \sum_{U(\gamma)=0}h(\gamma)
      =\mathbb E_\sigma m(U^\sigma)-C(U),\qquad 0\le C(U)\ll1 .
\]
Here \(m\) denotes logarithmic Mahler measure, \(\sigma\) is a uniform embedding of the splitting field and the boundedness follows by taking \(j=2\) in the content estimate.
Put \(f=F/B\) and choose \(z\) uniformly on the unit circle independently of the embedding.
Then [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 \mathbb E_\sigma m(U^\sigma)
    =\log B+kt+\mathbb E_{\sigma,z}\log|f^\sigma(z)|.                \tag{3}
\]
We may omit the superscripts on embedded values.

For the upper bound first put all poles on the circle, allowing repetitions.
Form \(H_+\) and \(H_-\) by averaging \(z/(z-a_i)\) with weights proportional to \(|w_i|\) within each nonempty sign class.
For either such \(H\), its real part is \(1/2\) on the circle away from the poles and greater outside, and its limit at infinity is one.
Thus \(\int\log^+|H|\le\int\log|1+H|=\log2\), using the leading coefficients and absence of exterior zeros and poles of \(1+H\).
Since \(|f|\le\max |H|\), we have \(\int\log^+|f|\le2\log2\), so \(\int\log\max(|A|,|U|)\le\log B+2\log2\) there.
The pair \((U,A)\) is affine in each pole, so the [successive maximum principle for this pair](Yin_C_G0983_v1.md#derivative) adds at most \(\sum_i\log^+|a_i|\) at an arbitrary embedding.
The finite pair maxima equal one.
This proves the upper bound.

<a id="arcs"></a>
## The number of available poles near a random point

Write \(a_j=|a_j|e^{i\theta_j}\), \(\nu_j=|\log|a_j||\), and \(\beta_j=e^{-\nu_j+i\theta_j}\) at each embedding.
Then \(\mathbb E_\sigma\nu_j=2t\).
The [reflected energy inequality](Yin_C_G0345_v628.md#energy) applied to the full list gives
\[
 \mathbb E_\sigma\sum_{\ell\ge1}\frac{e^{-2\ell/b}}\ell
             \left|\frac1b\sum_j\beta_j^\ell\right|^2\ll D.           \tag{4}
\]
Indeed the local inequality there uses only distinctness.
The discriminant of the monic product over the block is a nonzero algebraic integer, hence its mean log modulus is nonnegative, and the mean of the sum of the positive log moduli of the poles is \(bt\).

Use probability arclength and the Poisson kernel
\[
 P_v(u)=\frac{1-e^{-2v}}{|1-e^{-v+iu}|^2}
       =\sum_{\ell\in\mathbb Z} e^{-v|\ell|+i\ell u}\qquad(v>0).
\]
Set \(G(u)=b^{-1}\sum_j P_{\nu_j+1/b}(u-\theta_j)\).
For \(0<r\le r_*=1/16\) let \(G_r\) be its mean on the arc of radius \(r/2\) about \(u\).
By (4) and orthogonality,
\[
                     \mathbb E_\sigma\|G_r-1\|_2^2\ll D/r,
\]
because the squared averaging multiplier at frequency \(\ell\ne0\) is at most \(\min(1,4/(\ell r)^2)\ll1/(|\ell|r)\).
Call a pole near \(z=e^{iu}\) at radius \(r\) when \(\nu_j\le r\) and the circular angular distance from \(u\) is at most \(r\).
The mean contribution of all other poles to \(G_r(u)\) is \(O(D/r)\) over \(\sigma,u\).
For \(\nu_j>r\) this follows by the unit integral and the bound on \(\mathbb E_\sigma\nu_j\).
For angular distance greater than \(r\) use the kernel mass beyond distance \(r/2\), which is \(O((\nu_j+1/b)/r)\) by the displayed formula.
Each individual kernel after arc averaging is at most \(2\pi/r\).
Thus except with probability \(O(D/r)\) there are at least \(cbr\) near poles, since \(G_r\ge1/2\) and the contribution from other poles is at most \(1/4\) outside these exceptional events.
The same assertion at \(-z\) with radius \(r_*\) supplies at least \(cb\) far poles.
For near poles \(a\) and far poles \(a'\) one has
\[
             \left|\frac z{z-a}-\frac z{z-a'}\right|\gg1/r         \tag{5}
\]
since \(|z-a|\le3r\) and \(|z-a'|\ge 2-3r_*\).

We also need close pairs among the entire block.
Put \(R(a)=\max(1,|a|)\) and \(\rho(a,a')=|a-a'|/(R(a)R(a'))\).
For independent uniform indices \(j,l\) allowing equality,
\[
           \Pr_{\sigma,j,l}(\rho(a_j,a_l)\le v)\ll v+\sqrt D
            \qquad(v>0).                                              \tag{6}
\]
Take \(r=\max(v,\sqrt D)\) and suppose \(r<r_*\), since otherwise the estimate is immediate.
The probability that either radial deviation exceeds \(r\) is \(O(t/r)\).
Otherwise a counted pair has angular distance \(O(r)\).
The kernels \(P_{\nu_j+1/b+r}\) and \(P_{\nu_l+1/b+r}\) centered at those angles then have product integral \(\gg 1/r\), by restricting to an arc of radius \(r\) about the first angle.
The squared norm of the average of these enlarged kernels has expectation \(1+O(D/r)\) by (4), now with multiplier \(e^{-r|\ell|}\).
Positivity bounds the remaining probability by \(O(r+D)\), proving (6).

<a id="moderate"></a>
## Moderate negative logarithms

Order the indices so \(p_i=|w_i|/B\) decreases weakly.
Let \(s_0=\tfrac12\log(1+kD)\), \(s_1=\log(1/p_1)\), and \(s_2=128\log(k+1)\).
We show
\[
 \int_0^{s_2}\Pr_{\sigma,z}(|f(z)|<e^{-s})\,ds
                 \le s_0+O(1+D^{1/4}\log k).                         \tag{7}
\]
Precomposing a uniform embedding by any pure even permutation preserves its law.
Consequently we may first choose the embedding and then assign the \(k\) poles uniformly without replacement from its block, since two unused positions permit a parity correction.

For \(s\ge s_1\) expose all choices except the first.
If two remaining alternatives \(a,a'\) both give \(|f(z)|<e^{-s}\), then
\[
     \rho(a,a')\le8e^{-s}/p_1
\]
by subtracting their contributions and using \(|z-a|\le 2R(a)\).
The fraction of successful choices squared is at most the number of such ordered pairs in the full block divided by \((b-k+1)^2\).
Taking expectations and using (6) gives
\[
          \Pr(|f(z)|<e^{-s})\ll e^{-(s-s_1)/2}+D^{1/4}.              \tag{8}
\]

Now assume \(s_0\le s\le s_1\), put \(x=e^s,\ y=e^{s-s_0}\), and use
\[
 r_i=\max\{r_*xp_i,\ \min(r_*,Dy)\},\qquad
 L_i=(xp_i/r_i)^2,\qquad L=\sum_i r_i L_i .
\]
These radii are at most \(r_*\), the \(L_i\) are bounded by \(r_*^{-2}\), and
\[
 L\ge \frac{x^2}{\sum_i r_i}\ge \frac{x^2}{r_*x+kDy}\gg y            \tag{9}
\]
by Cauchy–Schwarz and \(x=y\sqrt{1+kD}\).
For each \(i\) the required counts of near poles at \(r_i\) and far poles at \(r_*\) hold except with probability \(O(y^{-1}+D)\).
By Markov's inequality, outside an event of this same order the indices satisfying both counts have sum of \(r_iL_i\) at least \(L/2\).

At such an embedding and point \(z\), sample \(k\) ordered disjoint pairs uniformly from the block.
At index \(i\) let \(E_i\) mean that its first pole is near at radius \(r_i\) and the second far.
The variable \(S=\sum_i L_i 1_{E_i}\) has conditional mean \(M\gg L\).
For different indices the joint probability is at most the product of their probabilities times \(b(b-1)/((b-2)(b-3))\), by counting ordered choices before requiring disjointness.
Hence \(\operatorname{Var}(S)\ll M+M^2/b\).
Except with probability \(O(y^{-1}+1/b)\), we have \(S\ge M/2\).

Choose one pole of each sampled pair by an independent fair sign, still giving the required uniform assignment.
Conditional on the pairs, \(xf(z)\) is a constant plus a sign sum with complex coefficients \(v_i\).
By (5) one has \(|v_i|\gg xp_i/r_i\) whenever \(E_i\) holds.
Thus \(\sum_i\min(1,|v_i|^2)\gg S\).

For clarity the probability that a sum of independent fair signs times arbitrary \(v_i\) lies in any disk of radius one is
\[
                   O\big((1+\textstyle\sum_i\min(1,|v_i|^2))^{-1/2}\big).
\]
Use the [grouping argument for sign sums](Yin_C_G0531_v1.md#dimension-free-neutral-small-ball), grouping successively until the sum of the truncated squares in each group first reaches four.
Each complete group has truncated sum at most five.
Its symmetric random sum \(Y\) has \(\mathbb E|Y|^2\ge4\) and \(\mathbb E|Y|^4\le3(\mathbb E|Y|^2)^2\) by expansion, so \(\Pr(|Y|>1)\ge3/16\) by Cauchy–Schwarz.
Represent each group sum by an independent fair sign multiplying a chosen representative of its opposite pair.
Condition on all representatives, the incomplete group and the signs for groups of norm at most one.
The [separated subset sum bound](Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) gives probability at most \(1/\sqrt{1+N}\) for \(N\) groups of norm greater than one.
For \(g\) complete groups, independence gives \(\mathbb E[(1+N)^{-1}]\le\int_0^1(1-3(1-u)/16)^g\,du\ll(1+g)^{-1}\).
Cauchy–Schwarz proves the assertion.

Combining this estimate with (9) yields probability \(O(y^{-1/2}+D+1/b)\) on \(s_0\le s\le s_1\).
Integrating here and in (8), using the trivial bound up to \(s_0\), proves (7) also if \(s_1<s_0\).

<a id="deep"></a>
## The tail beyond a constant times \(\log k\)

We show
\[
             \int_{s_2}^\infty \Pr(|f(z)|<e^{-s})\,ds\ll1.           \tag{10}
\]
First put \(s_3=\max(s_2,16\log(1/p_2))\).
On \(s_2\le s<s_3\) we have \(p_2\le e^{-s/16}\).
Unless \(\nu_1>s/32\), the first summand has modulus at least \(e^{-s/32}/(2k)>2e^{-s}\).
Thus \(|f(z)|<e^{-s}\) requires \(|z-a_j|\le 4k^2p_2 e^{s/32}\) for some \(j\ge2\), since all other weights after normalization have modulus at most \(p_2\).
These arcs have combined measure \(O(k^3 e^{-s/32})\), integrable with bounded integral from \(s_2\) onwards.
The exceptional probability \(\Pr(\nu_1>s/32)\) has integral at most \(32\mathbb E\nu_1=64t\).

It remains to consider \(s\ge s_3\).
Exposing a single alternative at a time leaves the smallest value uncontrolled.
Instead choose disjoint pools \(P,Q\) of \(k\) labels for the first two positions, avoiding the \(k-2\) fixed positions.
This is possible since \(3k\le b\).
For \(J=(i,j)\in P\times Q\) write \(f_J\) for the corresponding normalized sum.
Each choice has the same distribution as \(f\) over embeddings by pure even permutations.
We average over the \(k^2\) choices for each embedding.

Here are two elementary estimates for a nonzero polynomial \(V\) of degree at most \(m_0\).
For any point \(a\),
\[
                |V(a)|\le (2R(a))^{m_0} e^{m(V)}.
\]
Also on a measurable set \(E\) of probability arclength \(q>0\),
\[
 \int_E\log^-|V|\le q\,(-m(V))_+ + C m_0 q\log(e/q),                 \tag{11}
\]
where \(\log^- u=\max(0,-\log u)\).
Both follow by factoring and normalizing each factor \(z-\gamma\) by \(R(\gamma)\).
On the circle the set where a normalized factor has modulus below \(u\le1/2\) has measure \(O(u)\), since it is empty for \(|\gamma|>2\) and otherwise lies within chord distance \(2u\) of \(\gamma\).
Integrating the bound \(\min(q,Ce^{-s})\) for each factor proves (11).

For a sum \(g=\sum_{a\in I}c_a z/(z-a)\) on distinct embedded poles with nonzero coefficients, put
\[
       V_g=g\prod_{a\in I}\frac{z-a}{R(a)},\qquad m_0=|I|.
\]
Evaluation at a pole and the first estimate give
\[
     m(V_g)\ge\log|c_a|-m_0\log2-\nu(a)
                         +\sum_{a'\in I\setminus\{a\}}\log\rho(a,a'),   \tag{12}
\]
where \(\nu(a)=|\log|a||\).
Indeed \(|V_g(a)|/R(a)^{m_0}=|c_a|e^{-\nu(a)}\prod_{a'\ne a}\rho(a,a')\).
For any two distinct labels the product formula for the nonzero algebraic integer \(a_i-a_j\) gives
\[
            \mathbb E_\sigma\log^-\rho(a_i,a_j)\le 2t+\log2          \tag{13}
\]
since \(\rho\le2\).

At each \(z\) choose a minimizing \(J_0\) for \(|f_J(z)|\), breaking ties in a fixed order.
Its contribution to the averaged integral of \(\log^-|f_J|\) is \(O(1)\).
Indeed let \(E_J=\{z:J_0=J\}\) have mass \(q_J\).
Using \(\log^-|f_J|\le k\log2+\log^-|V_{f_J}|\) and (11), we obtain
\[
 \frac1{k^2}\sum_J\int_{E_J}\log^-|f_J|
 \ll \frac{k\log(ek)+\max_J(-m(V_{f_J}))_+}{k^2},
\]
as \(\sum q_J\log(1/q_J)\le 2\log k\).
Apply (12) at the pole with weight \(p_1\ge1/k\) in absolute value.
The expectation of the maximum is \(O(k^2)\) by (13), bounding the losses by the sum of all radial deviations and all negative pair logarithms on the at most \(3k\) labels.

For \(J\ne J_0\) to satisfy \(|f_J(z)|<e^{-s}\) we must have
\[
                      |f_J(z)-f_{J_0}(z)|<2e^{-s}.
\]
For each ordered pair of distinct choices the difference \(g\) has at most four poles, just the two poles of each changed position, with coefficients of modulus at least \(p_2\ge e^{-s/16}\).
Put \(u=e^{-s/16}\).
Suppose a changed pole from \(J\) satisfies \(\nu(a)\le s/16\) and has distance \(\rho(a,a')\ge u\) from all other poles of the difference.
Then (12) gives \(m(V_g)\ge-s/2\).
Consequently \(|g(z)|<2e^{-s}\) forces \(|V_g(z)|<32e^{-s}\), which has arclength \(O(e^{-s/8})\) by the normalized factor estimate with at most four roots.
Taking the union over all ordered pairs costs \(O(k^4e^{-s/8})\), integrable with bounded integral from \(s_2\) onwards.

For the other possibilities let \(H_s\) count labels of \(P\cup Q\) with \(\nu>s/16\) and \(N_s\) count unordered distinct pairs there with \(\rho\le4u\).
Fix any minimizing choice.
Every changed pole from \(J\) either contributes to \(H_s\), lies within \(\rho<u\) of a distinct pole from that minimizing choice, or lies within \(\rho<u\) of the other changed pole from \(J\).
The last possibility gives \(O(N_s)\) choices.
For each fixed pole the number of its distinct neighbors within \(u\) is \(O(\sqrt{N_s})\).
Indeed every two such neighbors have \(\rho\le4u\), since the ordinary chordal metric \(|a-a'|/\sqrt{(1+|a|^2)(1+|a'|^2)}\) lies between \(\rho/2\) and \(\rho\).
The fixed pole and all these neighbors therefore contribute every pair to \(N_s\).
Thus the number of remaining choices other than \(J_0\), including those changing just one position, is
\[
                   O(kH_s+N_s).
\]
Here the square of \(H_s+O(\sqrt{N_s})\) suffices for two changes and the first power suffices for one, with both counts zero if \(H_s=N_s=0\).
The bound is uniform in the minimizing choice even though it depends on \(z\).

Integrating in \(s\) and averaging in \(\sigma\) gives \(\mathbb E\int H_s\,ds\ll kt\) and \(\mathbb E\int N_s\,ds\ll k^2(1+t)\) over \(s\ge s_3\), by the mean radial deviations and (13).
After division by \(k^2\) this proves (10).
Together (3), (7) and (10) prove (1).

<a id="limits"></a>
## What sign cancellation can save

On [shrinking strict records](Yin_C_G0933_v35.md#records) \(t=o(1)\) for every \(n=O(d)\).
Since \(B\ge k\), (2) gives \(T(\lambda F)\ge (1-o(1))\log B\) as \(k\to\infty\), even with \(W=0\).
It gives \(\log B-O(1)\) for \(k\ll b/\log(2b)\).
For larger selections the remaining loss of at most \(\tfrac12\log\log(2b)+O(1)\) comes from the diagonal in (4).
The argument gives no uniform control of the number of available poles at the scale \(1/b\).
When \(n=1\), the upper bound is \(\log B+O(1)\) even for bounded positive original measure.
Consequently this estimate alone supplies no opposing inequality distinguishing shrinking records from bounded positive measure.

## Assessment history

### Decision signs

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:44 |
| status | proved |
| reason | I accept the bounds for signed primitive weights. I checked the variance estimate for disjoint samples, uniformity of the tail integral with a small second weight, and the distinction between the scalar lower bound and the unscaled upper bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounds](#bounds) | Full hypotheses, all selections and primitive signed weights, (1)–(3), scalar uniformity, actual root multiplicities and upper bound for the unscaled function. |
| argument | [Arcs](#arcs) | Reflected energy, both smoothing estimates, near and far counts and (4)–(6) including equal indices. |
| argument | [Moderate range](#moderate) | All thresholds, (7)–(9), weighted sampling, variance, strict sign estimate and integration. |
| argument | [Deep tail](#deep) | (10)–(13), dominance interval, two pools, minimizing partition, separated differences and exceptional counts. |
| argument | [Limits](#limits) | Shrinking records, both selection ranges, diagonal cost and bounded positive comparison. |
| dependency | [Oriented block](Yin_C_G0953_v1.md#inputs) | Degree preservation, representatives and pure even permutations. |
| dependency | [Partial products](Yin_C_G0983_v1.md#derivative) | Reduced pair in (5), reciprocal coordinates and successive maximum principles with truncation. |
| dependency | [Finite content](Yin_C_G0983_v1.md#content) | Primitive weights, local replacement proof of (9), index two and the limitation of the leading coefficient comparison at zero total. |
| dependency | [Joint height](Yin_C_G0904_v282.md#statement) | Formula (1), coefficient maxima, coprimality and extension of the coefficient field. |
| dependency | [Root heights](Yin_C_G0975_v2.md#height) | Formula (2), finite Gauss norm, multiplicity and actual degree. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula and integrable circle zeros after removal of center zeros. |
| dependency | [Reflected inequality](Yin_C_G0345_v628.md#energy) | Local pair inequality, discriminant, diagonal and smoothing with the whole block. |
| support | [Grouping](Yin_C_G0531_v1.md#dimension-free-neutral-small-ball) | Independent symmetric groups, fair orientations and reciprocal moment method adapted to unequal coefficients. |
| dependency | [Sign bound](Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) | Closed disk, coefficient norms strictly above one, all group counts including zero. |
| dependency | [Partition proof](Yin_C_G0531_v1.md#hilbert-separated-subset-sum-proof) | Geometric transfer, binomial count and central coefficient bound. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Degree minima, unit and reciprocal roots, norm descent and unchanged degrees of powers. |
| review | [R2703](../audits/reviews/Yin_R_G2703_v1.md#finding) | Independent review of both height bounds, the angular counting estimates, the two ranges of small values and the applications including balanced signs. |

## Current assessment

[Selected decision](#decision-signs)
