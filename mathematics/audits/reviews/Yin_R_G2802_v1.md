---
author: Yin
---

# Captured mass and the cost of disjointness for equal sums

<a id="finding"></a>
## Independent review of the two estimates

At 2026-12-30T00:59 UTC I independently checked the full statement and argument of [G0990 v5](../../claims/Yin_C_G0990_v5.md#origin) for Sheng Yin.
The SHA-256 digest of the supplied file was `69AFE32AB331FB2C686F41CA44A3B2C2E5C6220E05C1CC87ED180C50BB12A8AA`.
I was the isolated reviewing agent and took no part in developing the proof.
I formed and reported my initial findings from the claim before consulting the comparison passages and source evidence, without seeing earlier assessments, reviews or development discussions.

I find both estimates proved in their stated ranges, with no outstanding mathematical premise.
For finite \(X\) and sets of size at most \(k\to\infty\), the assumption \(\delta\log k\to0\) gives \(\rho\to0\) and \(k\rho\ge k/D\to\infty\).
The bounds are uniform over the allowed laws, for fixed \(p\in(0,1)\) in (1) and fixed integer \(r\ge2\) in (2).
For (7) the abelian group \(G\) and entries \(x_j\) in the weights \((1,x_j)\) may vary arbitrarily, with \(r\) fixed and all three limits in (6) imposed.

### Transfer of mass

Conditional on the earlier masks, forcing \(R(A)\) into the fresh mask multiplies its density on the containment event by \(q^{-|R(A)|}\).
The mixture has density \(H\) even for a subprobability measure, so the expected mass lost below the cutoff is at most \(\varepsilon\).
For a fixed mask, all transfers into sets with \(T\subseteq R'(B)\) come from indices with \(T\subseteq R(A)\).
The total sent by each such index is at most \(\sigma(A)\), proving (3) for the next step without a normalization loss.
Summing the incoming transfers to a fixed \(B\) with denominator at least \(\varepsilon\) proves (4).
For the second discard, fixing \(T=R(B)\setminus W\) permits at most \(\delta^{|T|}\) in incoming mass before reweighting.
Requiring \(W\) to contain the rest of \(R(B)\) cancels all but \(q^{-|T|}\) of the density factor.
Dropping the requirement that \(W\) miss \(T\) only enlarges the bound, and summing over \(T,B\) gives (5).

The first tail is bounded by the geometric series with ratio \(e\sqrt{\delta}/q_0=O_p(\rho)\).
For subsequent masks the positive bounds halve by rounding down, so each occurs at most once, including \(b=1\).
Since \(\delta/q\le\rho\), the subsequent tail contributions are bounded in sum by \(\eta^{-1}\sum_{b\ge1}(2e\sqrt{\rho})^b=O(\eta)\), and the cutoffs sum to \(O(\eta)\).
Markov's inequality for the lost mass gives the claimed probability of retaining at least half the mass.
There are at most \(D\) masks and their union has independent coordinates of common density at most \(p\), so enlargement preserves every containment.
After extracting \(p^{-|B|}\), the first sampling factor costs \(O_p(k\rho)\) in the logarithm.
Since \(q\ge D^{-2}\), \(\log(1/\eta)\le(\log D)/4\) and the later size bounds sum to at most \(2b_1\), the remaining logarithmic cost is \(O((D+b_1)\log D)\).
This is \(O(k\rho)\) even if \(b_1=1\), by \(D^2\log D=o(k)\) and \(\sqrt\delta\le\rho/\sqrt D\).
The final remainders are empty, so on the event of retaining half the mass we have \(\tfrac12\le\exp(O_p(k\rho))\sum_{B\subseteq M}p^{-|B|}\nu(B)\), giving (1) and its single-layer consequence.
For the bins the simultaneous event needs only the union bound.
In the product expectation each disjoint tuple cancels its own bin probability exactly, also for repeated empty sets, giving (2).

### Counting the inverse images

With \(k=\lceil e^2mt\rceil\), (6) gives \(tD\to0\), hence \(\delta D=t/\delta\to0\) and \(k\rho=o(mt)\).
Comparison of the maximizing core \(C\) with the empty set gives the stated block size, and comparison with \(C\cup T\) gives spread for disjoint \(T\).
For \(T\) meeting the core the remainder probability is zero.
The block size bound gives \(\delta^{-(r-1)h}|\mathcal B|^r\ge|\mathcal B|(|\mathcal F|/2)^{r-1}\), to which (2) applies with the same disjointness factor for all blocks.
The removed blocks cover at least half the class.
Adding a fixed \(C\) back to an ordered remainder tuple determines the original tuple, hence its sum class and at most one removed block, including when all remainders are empty.
This justifies the factor \(\binom mh\) without a further factor for the number of classes.
The convolution costs at most \(mt(t/\delta)^{r-1}=o(mt)\) in the logarithm, while the discarded tail is bounded by \(\sum_{\ell>k}e^{-r\ell}=o(1)\).
The empty tuple makes both generating functions at least one.
The cardinality coordinate makes each class homogeneous, so convexity gives \(W(t)\ge K^{1-r}(1+t)^{rm}\) and \(mt^2=o(mt)\) gives the second bound in (7).

### Scope and attribution

The additional little-oh condition on \(\log\log(3mt)\) implies (6) together with its first two limits by taking logarithms of \(t\log(3mt)\).
For \(t\asymp\mu\) and \(m=n\) the two logarithms of \(3nt\) and \(3n\mu\) differ by \(O(1)\).
On a hypothetical shrinking record sequence one may take \(n\) large enough for \(d\log(2n)/(n\mu)\to0\) while imposing \(n\mu\ge e^{1/\mu}\), so the earlier interval assumptions do not guarantee (6).
The comparison sums over lengths.
In the earlier directed cycle, the squared trace on each class is bounded by the squared Frobenius norm times the rank bound \((r-1)^s\).
Balancing the advancing letter classes leaves \(r^{s-r\ell}\) choices on the complement of each disjoint tuple.
Summing over at most \(K^{r-1}\) classes and thinning independently gives the cited weighted lower bound.
Neither earlier result is a premise of (1)–(7).

I checked the attribution against pages 1–6 of [arXiv:2209.11347v2](https://arxiv.org/pdf/2209.11347v2).
Definition 1.1 uses \(R=1/\delta\), and Theorem 1.2 gives containment with probability at least \(0.9\) for \(p\ge C(\log k)/R\).
Sections 2.1–2.4 supply the posterior sampling method and Section 3.2 identifies the normalized count for a uniform layer.
The local argument controls mass on the original sets by (4) and proves its own tail estimate.
In the preprint's proof of Lemma 2.4 on page 4 the printed difference in the conditional probability is reversed.
For \(Y=A\cup V\), the event \(A_0\subseteq Y\) requires \(V\) to contain \(A_0\setminus A\), giving \(p^{|A_0\setminus A|}\) as used in the source unit and consistent with the next display.
The local estimates also avoid the differing powers on page 5.
This review covers the cited comparisons and attribution, without a full review of the earlier claims, the external theorem, the journal edition or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Counting question](../../claims/Yin_C_G0990_v5.md#origin) | Method, provenance and distinctions between the counts. |
| [Finding](#finding) | [Spread estimates](../../claims/Yin_C_G0990_v5.md#spread) | Both conclusions, single size, varying sizes and uniformity. |
| [Finding](#finding) | [Resampling](../../claims/Yin_C_G0990_v5.md#step) | Density, truncation, conditional spread and bounds (3)–(5). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0990_v5.md#iteration) | Mask coupling, losses, pointwise bounds and bin identity. |
| [Finding](#finding) | [Positive sums](../../claims/Yin_C_G0990_v5.md#statement) | All hypotheses and conclusions (6)–(7), including the interval limitation. |
| [Finding](#finding) | [Common intersections](../../claims/Yin_C_G0990_v5.md#cores) | Maximization, spread, multiplicities, convolution, tail and convexity. |
| [Finding](#finding) | [Earlier intervals](../../claims/Yin_C_G0990_v1.md#statement) | Length and measure hypotheses only. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_G0990_v2.md#statement) | Ordered tuples and normalization of the weighted lower bound. |
| [Finding](#finding) | [Directed cycle](../../claims/Yin_C_G0990_v2.md#cycle) | Abelian group count and thinning for the comparison. |
| [Finding](#finding) | [Source edition](../literature/MNSZ25/readme.md#posterior) | Preprint identification and page correspondence. |
| [Finding](#finding) | [Spread lemma](../literature/MNSZ25/Yin_U001.md#mnsz25-u001) | Definition, containment statement and posterior law. |
| [Finding](#finding) | [Truncation](../literature/MNSZ25/Yin_U001.md#iteration) | Conditional probability, iteration and the normalized count in Section 3.2. |
| [Finding](#finding) | [Sunflower construction](../../strategies/Yin_S_G0067.md#disjoint) | Motivation for deleting the common intersection. |
| [Finding](#finding) | [Weighted question](../../strategies/Yin_S_G0067.md#comparison) | Scope of the comparison requested for positive sums. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Provenance of the assignment only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Identification of the broader question only. |
