---
author: Yin
---

# Counting disjoint samples from a spread distribution and equal positive sums

For small positive weights on the occupied positions, we compare the count of equal sums on disjoint sets with the count allowing the sets to overlap.
We work in any abelian group.
The comparison uses a lower bound for the mass of a spread distribution captured by a random subset of the ground set.

<a id="origin"></a>
## The counting question

On 30 December 2026 UTC I investigated [the weighted comparison in S67](../strategies/Yin_S_G0067.md#comparison) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [directed cycle](Yin_C_G0990_v2.md#cycle) gives a lower bound on the number of disjoint representations.
Here we start with all representations and remove common intersections as in [the sunflower construction](../strategies/Yin_S_G0067.md#disjoint).
We need enough choices of the remaining disjoint sets to control the loss in this operation.

For the spread argument I use [the posterior sampling method](../audits/literature/MNSZ25/readme.md#posterior) of Mossel, Niles-Weed, Sun and Zadik in [*A second moment proof of the spread lemma*, arXiv:2209.11347v2](https://arxiv.org/pdf/2209.11347v2).
I checked [Definition 1.1 and Theorem 1.2](../audits/literature/MNSZ25/Yin_U001.md#mnsz25-u001) on pages 1–2, the posterior sampling, truncation and iteration in Sections 2.1–2.4 on pages 2–6, and the counting interpretation in Section 3.2 on page 6.
Their parameter \(R\) is \(1/\delta\) below.
Theorem 1.2 gives containment of some member with probability at least \(0.9\) at a suitable sampling density.
For our count we retain weights on the original sets throughout the iteration and control how much the mass of each set can increase.
We give the argument in full without invoking the spread lemma.

<a id="spread"></a>
## How much mass does a random subset capture?

All logarithms are natural unless a base is indicated.
Let \(k\to\infty\) through integers and let \(\nu\) be a probability distribution on sets of size at most \(k\) in a finite ground set \(X\).
Assume that \(\nu\) is \(\delta\)-spread, meaning that
\[
                \nu\{A:T\subseteq A\}\le\delta^{|T|}
                \qquad(T\subseteq X).
\]
Write \(0<\delta=e^{-L}<1\) and assume
\[
        \delta\log k\longrightarrow0,
        \qquad\text{equivalently}\qquad L-\log\log k\longrightarrow+\infty .
\]
Set
\[
        D=2+\lceil\log_2 k\rceil,\qquad
        \rho=\max\{D^{-1},\sqrt{\delta D}\}=o(1).
\]
Fix \(0<p<1\) and include each element independently in \(M\subseteq X\) with probability \(p\).
With probability at least \(1-O_p(\rho^{1/4})\),
\[
          \sum_{A\subseteq M}p^{-|A|}\nu(A)
                    \ge \exp(-O_p(k\rho)).                            \tag{1}
\]
In particular, for a distribution on sets of a single size \(b\le k\), the mass captured is at least \(p^b\exp(-O_p(k\rho))\) on this event.
For any fixed integer \(r\ge2\), independent samples \(A_1,\ldots,A_r\) from \(\nu\) satisfy
\[
        \Pr(A_1,\ldots,A_r\text{ pairwise disjoint})
                    \ge \exp(-O_r(k\rho)).                            \tag{2}
\]
The estimates are uniform in \(X\) and \(\nu\).
Subscripts on \(O\) indicate the allowed dependence of the constants.

<a id="step"></a>
## Resampling the uncovered part

At any stage let \(\sigma\) be a measure of mass at most one on the original sets.
Write \(R(A)\) for the subset of \(A\) still uncovered by the masks already sampled.
Suppose that \(|R(A)|\le b\) on the support of \(\sigma\) and that
\[
                \sum_{A:T\subseteq R(A)}\sigma(A)\le\delta^{|T|}
                     \qquad(T\subseteq X).                            \tag{3}
\]
Initially \(\sigma=\nu\), \(R(A)=A\) and \(b=k\).
Use a fresh independent mask \(W\) with inclusion probability \(q\in(0,1)\) at each element, independently across elements.
Fix a cutoff \(0<\varepsilon<1\) and a new size bound \(0\le b'<b\).

For each \(A\) of positive mass put \(U_A=R(A)\cup W\) and define
\[
      H(U)=\sum_B \sigma(B)\mathbf1_{\{R(B)\subseteq U\}}q^{-|R(B)|}.
\]
The law of \(U_A\) summed over \(A\) with weights \(\sigma(A)\) has density \(H\) relative to the law of \(W\).
Indeed, for fixed \(A\) its law is that of \(W\) conditioned to contain \(R(A)\).
Discard the mass from \(A\) if \(H(U_A)<\varepsilon\).
Otherwise distribute its mass among \(B\) in the proportions
\[
             \frac{\sigma(B)\mathbf1_{\{R(B)\subseteq U_A\}}
                                q^{-|R(B)|}}{H(U_A)} .
\]
These sum to one.
Discard the portions with \(|R(B)\setminus W|>b'\).
Sum the remaining contributions to \(B\) over \(A\) to obtain the new mass \(\sigma'(B)\) for this fixed \(W\), and set \(R'(B)=R(B)\setminus W\).

The total mass can only decrease.
For every retained contribution from \(A\) to \(B\) we have \(R'(B)\subseteq R(A)\), so (3) persists for this fixed mask.
The bound on the denominator and \(\sum_A\sigma(A)\le1\) also give
\[
              \sigma'(B)\le \varepsilon^{-1}q^{-|R(B)|}\sigma(B).
                                                                         \tag{4}
\]
The expected loss of mass at this step is at most
\[
          \varepsilon+\varepsilon^{-1}
                       \sum_{s>b'}\binom bs(\delta/q)^s .              \tag{5}
\]
In fact, the density identity bounds the first discarded mass in expectation by \(\varepsilon\).
For the second, fix \(B\) of positive mass and a possible set \(T=R(B)\setminus W\) of size \(s>b'\).
To contribute, \(R(A)\) must contain \(T\), and \(W\) must contain \(R(B)\setminus T\).
The first condition selects at most \(\delta^s\) in \(\sigma\)-mass by (3), and the second has probability \(q^{|R(B)|-s}\).
Thus the expected contribution for this \(B,T\) is at most \(\varepsilon^{-1}\sigma(B)(\delta/q)^s\).
Summing gives (5).

<a id="iteration"></a>
## The choice of masks and the loss in the count

Put \(\eta=\rho^{1/4}\).
For large \(k\) take the first mask with \(q_0=p-\rho>0\), cutoff \(\eta\) and new size bound \(b_1=\lceil k\sqrt{\delta}\rceil<k\).
At all subsequent steps with positive current bound \(b\), take
\[
              q=\rho/D,\qquad \varepsilon=\eta e^{-b},
              \qquad b'=\lfloor b/2\rfloor .
\]
Stop at zero, using at most \(D\) masks in all.
Their union has independent membership indicators with a common probability at most \(p\), since the individual probabilities sum to at most \(p\).
It can be enlarged to a mask of law \(M\) by including each remaining element independently with the appropriate probability.

For the first step, using \(\binom ks\le(ek/s)^s\), the sum in (5) is at most
\[
            \sum_{s>b_1}(e\sqrt{\delta}/q_0)^s
                   = O_p(\sqrt{\delta})=O_p(\rho).
\]
At each subsequent step \(\delta/q=\delta D/\rho\le\rho\).
The sum in (5) is at most \(2^b\rho^{b/2}\).
The positive bounds \(b\) after the first step are distinct, so the total expected loss is bounded by
\[
       \eta+O_p(\rho/\eta)
         +\sum_{b\ge1}\left(\eta e^{-b}+\eta^{-1}(2e\sqrt{\rho})^b\right)
                  =O_p(\eta).
\]
Here (5) applies conditionally on all earlier masks.
Consequently the final mass is at least \(1/2\) except with probability \(O_p(\eta)\).

In (4) the first factor \(q_0^{-|B|}\) is at most \(p^{-|B|}\exp(O_p(k\rho))\).
The sum of the later positive bounds \(b\) is at most \(2b_1\).
Since \(\rho\ge1/D\), the logarithm of the product of all remaining factors in (4), including the initial cutoff factor, is at most
\[
         O\big((D+b_1)\log D\big)=O(k\rho).
\]
Indeed \(D\log D=o(k/D)\) and \(\sqrt{\delta}\log D\le\rho(\log D)/\sqrt D\).
Every set of positive final mass is contained in the union of the masks.
Summing the pointwise upper bound for that mass proves (1), absorbing the constant \(1/2\) since \(k\rho\to\infty\).

Now assign each element of \(X\) independently and uniformly to one of \(r\) bins \(M_1,\ldots,M_r\).
Use (1) with \(p=1/r\) for each bin.
With probability tending to one all \(r\) bounds hold by the union bound.
The expectation of
\[
             \prod_{i=1}^r\left(\sum_{A\subseteq M_i} r^{|A|}\nu(A)\right)
\]
equals the disjointness probability in (2).
In the expansion a tuple with an intersection cannot occur, and a disjoint tuple lies in its assigned bins with probability \(r^{-\sum_i|A_i|}\).
This proves (2).

<a id="statement"></a>
## Positive sums on sparse sets

Give each position \(j\in\{1,\ldots,m\}\) a weight \(v_j=(1,x_j)\) in \(\mathbb Z\oplus G\), where \(G\) is any abelian group.
For fixed \(r\ge2\) let \(U_\ell\) count ordered \(r\)-tuples of sets of size \(\ell\) with equal sums of the weights, and let \(N_\ell\) count those with pairwise disjoint sets.
Thus \(U_0=N_0=1\).
Write
\[
       W(t)=\sum_{\ell=0}^m U_\ell t^{r\ell},\qquad
       Z(t)=\sum_{\ell=0}^m N_\ell t^{r\ell},
\]
and let \(K\) be the number of distinct subset sums of the \(v_j\), including the empty sum.
Suppose that \(t>0\) satisfies
\[
        t\longrightarrow0,\qquad mt\longrightarrow\infty,\qquad
        t\log(3mt)\longrightarrow0 .                                 \tag{6}
\]
Then uniformly in the weights,
\[
      \log Z(t)=\log W(t)+o(mt),\qquad
      \log Z(t)\ge rmt-(r-1)\log K-o(mt).                             \tag{7}
\]
In particular (6) holds under the first two conditions and \(\log\log(3mt)=o(\log(1/t))\).
If \(t\) is comparable to \(\mu\) and \(m=n\) in [the long intervals for shrinking strict records](Yin_C_G0990_v1.md#statement), (6) would require \(\mu\log(3n\mu)\to0\).
Those interval hypotheses allow arbitrarily large \(n\) and do not supply this condition.
Also (7) sums over the lengths of the disjoint sets.

<a id="cores"></a>
## Removing common intersections

Take \(k=\lceil e^2mt\rceil\), define \(D\) as in [the spread estimate](#spread) and set \(\delta=\sqrt{t/D}\).
Then \(\delta D=t/\delta=\sqrt{tD}\to0\), so (2) applies with error \(O_r(k\rho)=o(mt)\).
For \(\ell\le k\) partition the \(\ell\)-element sets by their sums, and consider one nonempty class \(\mathcal F\).
Starting with \(\mathcal H=\mathcal F\), while \(|\mathcal H|>|\mathcal F|/2\) choose a set \(C\) maximizing
\[
             \delta^{-|C|}\big|\{A\in\mathcal H:C\subseteq A\}\big|.
\]
Let \(\mathcal B\) consist of all the members of \(\mathcal H\) containing \(C\), and put \(h=|C|\).
Comparison with the empty set gives \(|\mathcal B|\ge\delta^h|\mathcal F|/2\).
For \(A\) uniform on \(\mathcal B\), the law of \(A\setminus C\) is \(\delta\)-spread by comparison with \(C\cup T\) for every \(T\) disjoint from \(C\).
Remove \(\mathcal B\) from \(\mathcal H\) and continue.

In each removed family \(\mathcal B\), at least \(\exp(-O_r(k\rho))|\mathcal B|^r\) ordered tuples have pairwise disjoint remainders by (2).
This includes the case of empty remainders.
Weight each such tuple by \(\delta^{-(r-1)h}\).
The families removed from a given class are disjoint and together contain at least half the class, so
\[
     \sum_{\mathcal B}\delta^{-(r-1)h}|\mathcal B|^r
           \ge (|\mathcal F|/2)^{r-1}\sum_{\mathcal B}|\mathcal B|
           \ge 2^{-r}|\mathcal F|^r .
\]
Deleting \(C\) preserves the equal sums and leaves a tuple counted by \(N_{\ell-h}\).
For a given tuple of remainders and a fixed \(C\), the original tuple is determined, and it can occur in at most one removed family.
Summing over the sum classes therefore gives
\[
      2^{-r}\exp(-O_r(k\rho))U_\ell
           \le\sum_{h=0}^{\ell}\binom mh\delta^{-(r-1)h}N_{\ell-h}.
\]
Multiply by \(t^{r\ell}\) and sum over \(\ell\le k\).
The right side is at most
\[
      \left(1+t^r/\delta^{r-1}\right)^m Z(t)
             \le \exp\big(mt(t/\delta)^{r-1}\big)Z(t)
             =\exp(o(mt))Z(t).
\]
For \(\ell>k\) the bound \(U_\ell t^{r\ell}\le (emt/\ell)^{r\ell}\le e^{-r\ell}\) gives a tail of size \(o(1)\).
Since \(1\le Z(t)\le W(t)\), this proves the comparison in (7).
Finally \(W(t)\) is the sum of the \(r\)-th powers of the masses of the \(K\) sum classes when a subset \(A\) has mass \(t^{|A|}\).
The cardinality coordinate makes each class lie on one layer.
The masses sum to \((1+t)^m\), so convexity gives \(W(t)\ge K^{1-r}(1+t)^{rm}\).
Taking logarithms proves (7).

## Assessment history

### Decision spread

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:01 |
| status | proved |
| reason | I accept (1)–(7) after independent review. The changes of mass preserve the bound on inclusion probabilities for each realized mask. Removing a common set from a class of representations is compatible with the weights in (7). The proof adapts the cited posterior sampling argument with its own loss estimates. It leaves the range outside (6) open. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Counting question](#origin) | Method, provenance and distinctions between the counts. |
| argument | [Spread estimates](#spread) | Both conclusions, single size, varying sizes and uniformity. |
| argument | [Resampling](#step) | Density, truncation, conditional spread and bounds (3)–(5). |
| argument | [Iteration](#iteration) | Mask coupling, losses, pointwise bounds and bin identity. |
| statement | [Positive sums](#statement) | The spread bounds (1)–(2) and all hypotheses and conclusions (6)–(7), including the interval limitation. |
| argument | [Common intersections](#cores) | Maximization, spread, multiplicities, convolution, tail and convexity. |
| support | [Earlier intervals](Yin_C_G0990_v1.md#statement) | Length and measure hypotheses only. |
| support | [Earlier count](Yin_C_G0990_v2.md#statement) | Ordered tuples and normalization of the weighted lower bound. |
| support | [Directed cycle](Yin_C_G0990_v2.md#cycle) | Abelian group count and thinning for the comparison. |
| support | [Source edition](../audits/literature/MNSZ25/readme.md#posterior) | Preprint identification and page correspondence. |
| support | [Spread lemma](../audits/literature/MNSZ25/Yin_U001.md#mnsz25-u001) | Definition, containment statement and posterior law. |
| support | [Truncation](../audits/literature/MNSZ25/Yin_U001.md#iteration) | Conditional probability, iteration and the normalized count in Section 3.2. |
| review | [R2802](../audits/reviews/Yin_R_G2802_v1.md#finding) | Independent review of the capture and counting estimates, their application to equal sums, the range of lengths and the method attribution. |

## Current assessment

[Selected decision](#decision-spread)
