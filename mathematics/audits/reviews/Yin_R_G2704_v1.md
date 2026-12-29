---
author: Yin
---

# Averaged products of differences and the cost of clustered poles

<a id="finding"></a>
## Independent review of C983 v3

At 2026-12-29T16:50 UTC I found no gap in [the two estimates](../../claims/Yin_C_G0983_v3.md#statement) or their proof for the stated random lists.
I reviewed the entire working version with SHA-256 A6324F574C3D509F3DE73490890B6A435555D713BB9AA5AAFC8AD43F1D6E30AE as an isolated agent for Sheng Yin with no role in developing the proof.
I formed and reported my initial findings from the argument and its mathematical inputs before consulting assessment decisions, prior findings or the strategy comparison.
I received no development discussion or author defense.

### Law and normalization

The independent inversions and final permutation give all the claimed symmetries.
The neutral pairs are closed under conjugation, and conjugation interchanges the two exterior representatives and their respective inverses.
Each pair has product one, and precisely two roots contribute \(\delta\) each to the logarithmic measure.
Each label therefore has mean positive log modulus \(t=\mu/d\) and mean absolute log modulus \(2t\).
An independent continuous offset excludes each torsion coincidence involving distinct neutral labels.
For the remaining pairs, either the moduli differ or the angle difference has a nonzero integer coefficient of a uniform variable.
The same arguments apply to positive powers apart from identical expressions, and the exceptional sets have countable union of measure zero.
Conditional uniformity of each angle gives the single-coordinate estimates by the centered circle formula, including boundary zeros.
For different powers the residual angle is uniform and the larger log modulus has nonnegative mean by inversion symmetry.

Uniform ordered sampling of distinct labels and the four sign choices give the multiplier \(2(b-1)\) in \(D_{r,s,m}\).
The two possible positions of a nonneutral label give the \(r\) and \(s\) terms of (6).
For the two nonneutral labels only opposite signs at equal powers lose angular uniformity.
At power one their squared distances to the phase multiples are \(|1-\zeta|^2+4\sinh^2\delta\), giving the asserted lower bound for \(m>1\) and a possible loss \(O(\log R/b)\) for \(m=1\).

### Equal and unequal powers

At equal powers one first takes \(r=s=1\).
The common rotation removes the opposite signs in the cells, while the paired added centers have nonzero coefficients \(1\pm h\).
Subtracting the independent same-cell contribution from the complete uniform grid leaves precisely (7) after insertion of the actual pairs.
The tail of the ternary expansion and the jitter leave separation at least \(3\cdot3^{-\ell}/16\) in cell coordinates at the first differing digit.
Its index has bounded mean, so the \(m=1\) cell term retains \((n/b)(\log N-O(L))\).
Here \(QM^2/b=O(R^{12}(1+\log R)^2)\), so the loss \(O((QM^2/b)\log(1/w))\) from the added intervals is \(o(L)\).
One sufficiently large fixed \(C\) works throughout.

For \(2\le m\le(\log n)^8\) both interval lengths are within \(w\), far below the distance to the nearest primitive phase.
The coefficient of \(K_m(0)\) is \((2(Q-1)M(M-1)-n)/b\ge0\), and the differentiated error divided by \(\delta\varphi(m)\) tends uniformly to zero.
For larger \(m\), wrapping one jitter leaves density \(O(N3^a)=O(b^2)\), and integer multiplication averages translates of the density.
Integrating \(\min(1,O(b^2 e^{-s}))\) gives the uniform \(O(\log b)\) logarithmic cost per divisor in (8).
The prime power ratios give \(\varphi(m)/\tau(m)\gg\sqrt m\), since only \(2,3,5\) can have a local factor below one after division by the square root.
Thus \(\delta\sqrt m\) dominates \((L+QM^2/b)\log b\) in this range.
Taking preimages of primitive phases under the \(r\)-th power map gives exactly the orders \(l\) satisfying \(l/\gcd(l,r)=m\), each phase once, proving all equal-power cases.

For \(r>s\), cancellation of a uniform rotation requires the ordered pair of groups for \(h=r/s\) and equal signs.
The two signs and \(M^2\) choices give (9).
The density is at least \(1/2\), and only frequencies \(lj\le H\) survive against it.
The logarithmic Fourier coefficient and the factor \(-2\epsilon\) give the positive sign in (10).
Removing the offsets costs \(O(\epsilon(1+\log H)^2(HQw)^2)\), and summation over \(j\ell=v\) leaves only \(v=1\) when \(l\le H\).
For \(m>1\) the constant cancels if \(sm\le H\), with error \(o(\delta\varphi(m))\) since \(w=(\log n)^{-20}\).
When \(sm>H\), the bound \(\delta s\varphi(m)/\tau(m)\gg R^3\) absorbs the \(O(\log Q)\) cost per divisor.

For \(r=hs\le Q\), \(m=1\), the resonance supplies at least \(4\log Q\) since \(s\le H\) and \(M^2\epsilon/b\sim8\log Q\).
For \(r>Q\) this contribution is always nonnegative when present, and \(\delta r\ge\log r\).
The omitted same-label terms have uniform angle differences and nonnegative mean after sign averaging.
The divisor \(2b=d\) therefore gives the stated resultant bound, including \(j\log p\ge(i+1)\log p\) at prime powers.

### The two bounds for the integral

After permutation the covariance has diagonal \(k/b\) and off-diagonal \(-k/(b(b-1))\).
The largest eigenvalue \(k/(b-1)\) gives the second moment bound.
Both reflected cell coverings together give the same geometric tail for \(Y\) up to an absolute factor, and \(\sum_{l>a}L3^{-l}=O(1)\).
Thus the mean cost of the cell poles is at most \(\log(N\sqrt L)+O(1)\).
The remaining logarithms contribute \(O(QM/(N\sqrt L))=o(1)\) by the integrable rescaled kernel bound.
Adding \(kt\) gives (5) since \(k\sim b/3\), \(b\sim NL\) and \(L\asymp\log b\).

I checked the analytic transfer from [v2](../../claims/Yin_C_G0983_v2.md#bounds) separately from its arithmetic hypotheses.
At \(r=s=m=1\) the pair estimate is independent of the cost calculation and gives a nonnegative expected log discriminant for the \(b\) representatives.
The local reflected inequality at damping \(e^{-1/b}\) then gives the energy bound with \(D=t+\log(2b)/b\).
The two Poisson smoothing estimates use this bound and the mean radial deviations only.
Exchangeability gives uniform sampling without replacement, both for the disjoint pairs in the moderate range and for each assignment from the two pools in the deep range.
The sign estimate uses groups of norm strictly greater than one for the closed unit disk.
Here \(p_i=1/k\), so the deep range begins directly at \(s_2=s_3\) and \(3k-2\le b\) supplies the labels.
Since \(\rho\le2\), the same pair estimate gives \(\mathbb E\log^-\rho\le\log2+2t\) for each fixed pair.
This controls both the sum of losses over the pool labels for the minimizing term and the integrated close-pair count for the other choices.
The remaining polynomial and arclength bounds hold for each fixed configuration of distinct nonzero poles.
In particular \(U\) is nonzero by evaluation at a pole even with balanced signs.
The two tail integrals bound the negative part of \(\log|F/k|\), and the upper estimate gives integrability of its positive part.
Equations (3), (7) and (10) of v2 yield \(\mathbb E m(U)\ge\log k+kt-\tfrac12\log(1+kD)-O(1)\) since \(D^{1/4}\log k=o(1)\).
This suffices for (2) as \(kD\asymp\log b\).

### Scope and source checks

Additivity applies to fixed products of the comparisons in (1), including ordinary differences, and to the stated one-coordinate comparisons.
For two distinct labels a cyclotomic factor must be kept whole in this inference.
For example, with \(\zeta=e(1/7)\), replacing \(K_m\) in (7) by the even part of \(\log|e(v)-\zeta|\) gives leading term \((2(Q-1)M(M-1)-n)\log|1-\zeta|/b\).
The interval errors are \(o(1)\) and the nonneutral terms are \(O(\delta+1/b)\), so this normalized sum tends to minus infinity.
The displayed assertions require no such individual phase inequality.

The scaled measure diverges as claimed, and the external numerical comparisons impose neither weighted arithmetic tests nor record minimality.
Each root has a continuous angle and almost surely avoids the countable set of algebraic numbers.
Moving the common rotation to place a cell point at one gives a zero of the resultant and, by continuity, positive probability of arbitrarily small absolute values.
The loss in (2) excludes a constant error based on the stated averages alone.

I checked the applicable Claim decisions and review bindings, including [the review of v2](Yin_R_G2703_v1.md#finding), whose recorded digest matches the mathematical text preceding its decision.
I found no unresolved source issue in the uses below.
I used the recorded source inspections and checked the local reflected inequality and separated-sum argument without re-auditing original publications or unrelated arithmetic conclusions.
This review covers the intermediate Claim only and gives no conclusion about the cost on actual strict records or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0983_v3.md#statement) | Arbitrarily large sizes, list symmetries, every integer range in (1), fixed products and sublists, balanced weights and (2). |
| [Finding](#finding) | [Law](../../claims/Yin_C_G0983_v3.md#law) | Parameter choices, offsets, separation, density, inversions, torsion exclusions and one-coordinate tests. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0983_v3.md#cost) | Conditional second moment, two coverings, remaining poles, (5) and transfer of the lower estimate. |
| [Finding](#finding) | [Equal powers](../../claims/Yin_C_G0983_v3.md#equal) | Normalization, (6)–(8), three order ranges and factorization at all equal powers. |
| [Finding](#finding) | [Mixed powers](../../claims/Yin_C_G0983_v3.md#mixed) | All resonances, (9)–(10), truncation, uniform absorption and full normalized resultants. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0983_v3.md#scope) | Degree comparisons, continuous law, small resultant and limits for genuine records. |
| [Finding](#finding) | [Cyclotomic convention](../../claims/Yin_C_G0975_v2.md#integer) | Homogeneous product definition only. |
| [Finding](#finding) | [Circle mean](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula on linear factors including boundary zeros. |
| [Finding](#finding) | [Fourier expansion](../../claims/Yin_C_G0147_v225.md#energy) | Integrable radial limit, zero mean and nonzero Fourier coefficients of the circle logarithm. |
| [Finding](#finding) | [Tower indexing](../../claims/Yin_C_G0147_v225.md#tower) | Prime power indices and arithmetic hypotheses for the comparison. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0147_v225.md#proof) | Numerical comparison with the normalized bound in (9) only. |
| [Finding](#finding) | [Signed derivatives](../../claims/Yin_C_G0983_v2.md#bounds) | Identity (3), \(B=k\), parameters and analytic lower bound without finite content. |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G0983_v2.md#arcs) | Reflected energy, smoothing, near and far poles and normalized pair counts. |
| [Finding](#finding) | [Moderate tail](../../claims/Yin_C_G0983_v2.md#moderate) | Exchangeable sampling, weighted disjoint pairs and sign estimate in (7)–(9). |
| [Finding](#finding) | [Deep tail](../../claims/Yin_C_G0983_v2.md#deep) | Equal absolute weights, both pools, normalized distances, minimizing term and integrated counts in (10)–(13). |
| [Finding](#finding) | [Reflected inequality](../../claims/Yin_C_G0345_v628.md#energy) | Local bound for distinct complex numbers before arithmetic averaging. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0531_v1.md#dimension-free-neutral-small-ball) | Independent symmetric group orientations and reciprocal moment method. |
| [Finding](#finding) | [Sign bound](../../claims/Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) | Strict norm threshold for a closed disk, including zero groups. |
| [Finding](#finding) | [Separated sums](../../claims/Yin_C_G0531_v1.md#hilbert-separated-subset-sum-proof) | Geometric induction, block count and central binomial estimate. |
| [Finding](#finding) | [Classical source](../literature/GK78/Yin_U001.md#gk78-u001) | Recorded Section 9 argument and strict diameter convention. |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0147_v268.md#statement) | Scope of (1) and the coefficient \(9/4\) in (2) only. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Recorded Theorem and Corollary 2 in total logarithmic measure. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Degree minimum and strict decrease in (9) only. |
| [Finding](#finding) | [Comparison across embeddings](../../strategies/Yin_S_G0059.md#selection) | Context of the selection question only. |
