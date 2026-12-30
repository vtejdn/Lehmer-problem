---
author: Yin
---

# Disjoint equal sums from random blocks and shorter intervals

<a id="finding"></a>
## Independent check of the length loss and the exponential rates

At 2026-12-30T01:50 UTC I checked the full statement and argument of [C990 v8](../../claims/Yin_C_G0990_v8.md#statement) at SHA-256 `FD7B41B1576DEDE1479093D637D2A6F7BB8CC6000724B3BC09E096A366F367BE`.
I was an isolated reviewer for Yin and took no part in developing the proof.
I read the fixed candidate and the original sunflower statement and reported my first findings before consulting the input assessments, their reviews or the source unit.
I found no gap in (1), (2) or the count of common values, with the external input for \(r\ge3\) as specified below.

### Common intersections and random blocks

I checked the definition and Theorem 1.1 on page 1 of OpenAI's manuscript dated 24 November 2026 against the [source unit](../literature/Ope26ad/Yin_U001.md#ope26ad-u001).
My conclusion for \(r\ge3\) assumes adoption of the stated bound for fixed \(r\) as an external input.
The source unit derives the required consequence using the planar spectral point from Ope26i through Theorem 2.2 of Ope26ad.
Reliance on that derivation requires separate verification and acceptance of the planar input, pending at this review.
I checked applicability of Theorem 1.1 without independently auditing its proof, Ope26i or any formalization.
For \(r\ge3\), the theorem applies to the distinct entries among the draws at every integer \(l\ge1\), on an arbitrary ground set.
If all multiplicities are below \(r\), there are at least \(\lfloor B_r^l\rfloor+1\) distinct entries.
Otherwise \(r\) identical entries already work for the local event.
Every choice of \(r\) draw indices has the prescribed product law, so the probability is at least \(\binom{s}{r}^{-1}=\exp(-O_r(l))\).
For \(r=2\) it is one unconditionally, so this case uses no external sunflower estimate.

At a fixed ordering, the sum of the \(r\)-th powers of the class masses is at least \(K^{1-r}\), and conditioning on one common class retains independence.
For the reverse count in (4), fix the label tuple before imposing any sum condition.
Deleting the common blocks subtracts the same group element from each sum.
A uniform permutation sends the remaining disjoint slots to a uniform ordered tuple of disjoint sets, regardless of the unused tail of length \(v-qb\).
This gives exactly \(F_{b(l-h)}(V)\), also for \(h=l\).
The containment probability for each additional draw is at most \((l/q)^h\) for any specified \(h\) labels.
Both factors of the largest term dominate that term, so the costs \(\log(l+1)\) and \(l\log 2\) suffice for the simultaneous estimates in (3).

### Obtaining and extending a common length

Positive sums here use coefficients of positive sign, with no ordering imposed on the algebraic number field.
Strict decrease excludes zero roots and lower degree factors of positive measure.
For the resulting irreducible monic polynomial, eventually \(e^\mu\) lies below Smyth's threshold for nonreciprocal algebraic integers.
Here \(\mu\) is the sum of positive logarithms over all conjugates.
Translation of a short interval preserves equality, and cells of width \(1/2\) separate the translated sums by their integral norm because same-cell complex differences have modulus at most \(1/\sqrt2\).
Counting both real components at complex places gives (5) with \(u\mu\) in the exponent.

The diagonal implies \(0<p\le t\), while \(p|H|/n=t\) makes the expected deletion cost \(o(pm)\) even for unbounded degrees of the relation.
The variance bound and the deletion bound yield a deterministic vanishing relative tolerance in (6).
Uniformly within it, \(G\le\log n=o(a)\), \(b\sim\sqrt G\), and \(\log(q/l)=G/2+O_{r,\lambda}(1)\).
Thus \(rl\le q\) eventually, \(d\log(8bl)=o(a)\), and (3) gives \(h=O_{r,\lambda}(a/G)\).
The initial deficit is \(o(a)\) including rounding, so \(j/a\to\lambda\).
The falling factorial error is \(O_r(j^2/|M|)=o(a)\) and \(t|M|/j\to\theta/\lambda\), giving the coefficient \(A\) in (7).

After removing any current tuple, \(rL=o(pm)\) and \(u/m=o(1)\) uniformly over all positive deficits up to \(k_0\).
At most \(2m/u\) intervals share at least \(pm/2\) unused positions.
Thus \(v\ge2rk/t\) in one interval, giving \(v\ge rk\), \(\log(v/k)\ge G/2\) and \(t(v-rk)\ge rk\).
The normalization multiplying \(F_{k-h}(V)\) in (8) is therefore at least one, including for empty additions.
Rounding \(u\) costs at most \(\mu\) in (5).

The chosen interval and \(h\) may vary with the original tuple.
For fixed output and \(h\), marking \(k-h\) new elements per set recovers the original tuple and the additions uniquely.
Since each original tuple uses one choice, no multiplicity for intervals enters (9).
For \(D=d\log(8d)\) and \(k>D\), monotonicity gives \(d\log(8k)/k\le\log(8D)/\log(8d)=O(1)\).
Hence \(h\le k/2\) eventually, and the final step at \(1\le k\le D\) yields \(hG=O_r(D)\) even if \(h=k\).
At zero deficit no further step is needed.
Summing the increasing function \(x\log(eL/x)\) along the halving bounds costs \(O(k_0\log(eL/k_0))=o(a)\) when \(k_0>0\).
The final additional cost \(O_r(D)\) is \(o(a)\) by \(d\le n\).
The constant in the final deficit bound depends only on \(r\).

### Averaging and target sets

The allowed lengths in (10) form a deterministic range, eventually positive since \(L\sim\lambda a\).
Summing over that range before taking expectations allows the length to depend on the sampled set.
Survival requires all \(rj\) distinct initial choices, so \(pt=\mu\) recovers the desired weight without any independence assumption after deletion.
Taking the largest term costs at most \(\log L=o(a)\).
Each tuple gives \((\ell!)^r\) ordered \(r\)-tuples of words, and the logarithmic conversion changes \(A\) to \(A-r\lambda(1-\log\lambda)=-C\).

I checked the unrestricted positive upper bound and target estimate at \(\ell/a\to\lambda\), with no parity condition.
The accepted critical pressure bound applies at intensity \(\mu\) to every finite length \(n\).
Rotation preserves the absolute weights of the constant terms and the phase grid costs \(o(a)\) in the logarithm.
Omitting one coordinate leaves product Haar probability, so the moment exponent \(r\ell/(r-1)\) gives the cost \(C\).
For the ordered masses the exponent at \(t_0=r/(r-1)\) equals \(-C\) and has left derivative \(r\eta/t_0^2>0\).
This gives a fixed saving uniformly over the target sets in (2), including \(r=2\) and the threshold \(r\lambda=r-1\).
A smaller support exponent on any subsequence would contradict the lower bound.
The prefix bound (5) supplies the opposite inequality.

### Evidence and limits

I checked the comparison with the extra factor \(\log(2d/\mu)\) in v7 and the intersecting classes of v6 with spread parameters tending to zero.
Those classes obstruct a general sampling argument and impose no condition on consecutive powers.
The seven earlier Claim bodies in the bindings match the selected reviews' SHA-256 values before assessment history with one final LF.
I used the accepted pressure theorem at the scope of [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding) without repeating the proof.
I used the retained Smy71 and Smy08 statements for the record conventions without reopening either original.
I did not inspect development materials or verify the historical attribution in the opening paragraph.
The result concerns each sequence satisfying the hypotheses and allows a residual deficit.
It establishes neither existence of a shrinking sequence nor attainment at every prescribed length and supplies no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v8.md#origin) | Opening summary, mathematical comparisons and the two uses of the sunflower estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v8.md#statement) | All stated sequences, fixed parameters, exclusions across all slots, (1), (2) and the support exponent. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0990_v8.md#blocks) | Arbitrary finite weighted sets, repeated draws, cancellation, permutation law and both bounds in (3) and (4). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0990_v8.md#selection) | Shifted intervals, random exclusions, uniform tolerance, flooring and initial rate in (5)–(7). |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G0990_v8.md#extension) | All deficits, choice per tuple, counting preimages, iteration and constants in (8)–(10). |
| [Finding](#finding) | [Average](../../claims/Yin_C_G0990_v8.md#average) | Deterministic length range, survival, word count, upper estimates and number of common values. |
| [Finding](#finding) | [Sunflower overview](../literature/Ope26ad/readme.md#overview) | Definition, fixed number of petals and exponential bound in the introduction. |
| [Finding](#finding) | [Sunflower theorem](../literature/Ope26ad/Yin_U001.md#ope26ad-u001) | Definition and Theorem 1.1 on page 1 of the 24 November 2026 manuscript, applicability and the unit's pending planar premise. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict degree minima, nonzero algebraic integer and eventual irreducibility and reciprocity. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Multiplicative threshold for the irreducible polynomials in the record hypothesis. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure in the embedding bound and the pressure input. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_G0933_v88.md#cells) | Integral norm and real and complex cell counts with the translated radii. |
| [Finding](#finding) | [Positive sums](../../claims/Yin_C_G0990_v4.md#statement) | Length hypotheses, rate, unrestricted event and uniform small target estimate (2). |
| [Finding](#finding) | [Positive upper bounds](../../claims/Yin_C_G0990_v4.md#upper) | Phase rotation, moment estimate, omission of one coordinate and target masses. |
| [Finding](#finding) | [Moment argument](../../claims/Yin_C_G0990_v1.md#upper) | Optimization and Haar law under omission used in v4. |
| [Finding](#finding) | [Ordered masses](../../claims/Yin_C_G0990_v1.md#targets) | Estimate (7), summation, derivative and fixed saving for the positive analogue. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Total measure, critical intensity and finite-length scope of the accepted result. |
| [Finding](#finding) | [Intersecting families](../../claims/Yin_C_G0990_v6.md#statement) | First assertion and obstruction to using small spread alone, for comparison. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0990_v6.md#argument) | Whole row and inclusion bounds for the repeated-weight example. |
| [Finding](#finding) | [Central sums](../../claims/Yin_C_G0990_v6.md#central) | Bounds (1) and (2) for the row law used in the distinct-weight comparison. |
| [Finding](#finding) | [Distinct weights](../../claims/Yin_C_G0990_v6.md#distinct) | Forced full row and vanishing spread parameter in the intersecting class. |
| [Finding](#finding) | [Previous length bound](../../claims/Yin_C_G0990_v7.md#statement) | Comparison with the previous hypothesis (1) and length conclusion (2). |
