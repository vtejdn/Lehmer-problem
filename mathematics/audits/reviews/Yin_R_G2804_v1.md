---
author: Yin
---

# Disjoint equal sums at a length close to the prescribed one

<a id="finding"></a>
## Independent review of the length loss and the number of common values

At 2026-12-30T01:15 UTC I found the full statement and argument of [C990 v7](../../claims/Yin_C_G0990_v7.md#statement) valid at SHA-256 `EE6240B56D4DF59D964732F8E89FC829E1C6B38788679BC04CA6F2B7E7D23778`.
I worked for Sheng Yin as an isolated reviewing agent and took no part in developing the proof.
I first read the fixed candidate and the relevant mathematical arguments, then reported my initial findings before consulting assessments, prior reviews, source records or the linked strategy and Task passages.
I received no development discussion or defense of the argument.

For each fixed integer \(r\ge2\) and each sequence satisfying the stated record, length and exclusion hypotheses, the proof gives a choice of \(\ell\) satisfying (2).
The choice can depend on \(B,H\) and the other input data.
For that same choice, (3) holds for each fixed \(0<\eta<\theta\), uniformly over all the indicated sets of targets.
The proof gives the sharp exponential size of the support of the common value on \(E_\ell\cap D_\ell\).

### Selection on the prefix

The diagonal implies \(w\ge\mu\), so (1) gives both \(\mu J\to0\) and \(G\to\infty\).
In particular \(p\le\sqrt{\mu J}\), \(tJ=\sqrt{wJ}\) and \(t/\delta=\delta J=e^{-G/4}\).
For \(q>1\), the bounds \((dJ)^2/2\le b\le(dJ)^2\) give \(d\log(2b)=o(b)\).
For \(q=1\) this follows from \(b=a\le n\) eventually and the original length condition.
In both cases \(b\to\infty\) and \(\log(b/\mu)=O(J)\), regardless of the growth of \(n\).
Rounding both the prefix and its subdivisions changes any interval length from \(\theta b/\mu\) by at most two.

Dividing the expected number removed by \(pm\) gives \(O(|B|/n+p|H|/n)=o(1)\).
Only off-diagonal pairs enter this removal step, so the two necessary choices for a pair are independent.
The expected sum of absolute deviations before removal divided by \(pm\) is at most \(\sqrt{q/(pm)}=o(1)\).
Removal increases that sum by at most the number removed.
Markov's inequality with a deterministic threshold tending to zero sufficiently slowly gives the event in (4), with uniform errors on the retained intervals.
If \(q\) stays bounded, eventually every interval on that event is retained.
In general their number is \(q(1+o(1))\), so distributing \(L\) with rounding error at most one per interval gives \(L_i/b\to\lambda\) uniformly.

### The lower count and deletion

Shifting an interval to zero preserves equality since \(\alpha\ne0\).
For the shifted algebraic integers the radius at \(\beta\) is \(L_i\max(1,|\beta|)^{m_i}\).
Cells of width \(1/2\) give differences of modulus at most \(1/\sqrt2\) at a complex place and at most \(1/2\) at a real place.
The integer norm separates distinct values, and counting both components of each complex place gives logarithmic support at most \(d\log(8L_i)+m_i\mu=\theta b+o(b)\).
Convexity applied to the class sizes gives the stated lower bound for \(U_{L_i}\).
In the binomial estimate the error \(O(L_i^2/|M_i|+\log(2L_i))\) is \(o(b)\) since \(L_i/|M_i|=O(t)\).
Combining the weight with the main term first gives \(L_i(1+\log(t|M_i|/L_i))\), with \(t|M_i|/L_i\to\theta/\lambda\) uniformly.
Thus no approximation of \(L_i\) incurs an error multiplied by an unbounded \(\log(1/t)\).
The uniform errors sum to \(o(a)\) since \(qb=a\), giving (5).

For the common bound \(k\) in v7, \(k=O(b)\), \(L_i\le k\) eventually and \(\delta\log k=O(\delta J)=o(1)\).
The bin argument for v5 (2) uses the fixed probability \(1/r\), independently of the vanishing selection probability \(p\) in v7.
Its loss \(O_r(k\rho)=o(b)\) is uniform over the laws of the remainders.
In a sum class \(\mathcal F\), comparison of a maximizing core with any extension gives the spread bound for its remainders.
Comparison with the empty core gives at least \(\delta^{h_i}|\mathcal F|/2\) members in each family removed while more than half the class remains.
The weight \(\delta^{-(r-1)h_i}\) therefore recovers a factor \((|\mathcal F|/2)^{r-1}\) from the \(r\)-th power of each family size.
Together the removed families cover at least half the class.
The core and the ordered remainders recover the original tuple uniquely, including when all remainders are empty.
This proves the required single-length inequality with the constant \(2^{-r}\) absorbed in the error.
The proof stops before v5 sums over lengths, so it does not need the additional growth restriction in (6) of v5.

For each fixed successful selection, restricting the union of the cores and each ordered remainder to the chosen intervals recovers every local choice and every \(h_i\).
Even the enlarged count allowing overlap between a chosen core and a remainder has this property.
This proves (6) without a factor for the number of compositions of \(h\).
The right side now uses the deterministic bound \(\lceil2pm\rceil\) and counts on all of \(M\).
Each admissible tuple of size \(j\) on \(M\) requires \(rj\) distinct initial choices.
Its probability together with the successful selection event is at most \(p^{rj}\), including the bound one at \(j=0\).
Taking expectations gives (7) since \(t^{rL}p^{r(L-h)}=t^{rh}\mu^{r(L-h)}\).

### Choosing the length

Since \(\lceil2pm\rceil t=O(a)\), the binomial theorem bounds the logarithm of the tilted sum of the \(b_h\) by \(O(a)(t/\delta)^{r-1}e^{(r-1)G/8}=O(a)e^{-(r-1)G/8}=o(a)\).
Thus a largest product \(b_h Q_{L-h}\) gives (8) after the cost \(\log(L+1)=o(a)\).
The crude bound \(Q_j\le(1+\mu)^{rn}\) first yields \(Gh=O(a)\), hence \(h=o(a)\).
This already guarantees \(\ell=L-h>0\) eventually and \(\ell/a\to\lambda\).
Each tuple counted by \(N_\ell^*\) yields exactly \((\ell!)^r\) ordered tuples of words in the event, so the logarithmic conversion from \(Q_\ell\) adds \(-r\lambda(1-\log\lambda)a+o(a)\).

The unrestricted upper bound of v4 applies to this sequence of lengths with no parity requirement.
Indeed the accepted critical pressure bound applies at intensity \(\mu\) to every finite length \(n\), giving \(\log\int e^{a\operatorname{Re}\phi}=o(a)\).
Taking absolute values in the character expansion bounds the rotated constant coefficient by its unrotated value, and the phase grid costs \(o(a)\) in the logarithm.
For \(u=r\ell/(r-1)\), the maximum of \(y^u e^{-ay}\) on \([0,1]\) occurs at \(y=\min(1,u/a)\).
The omission bound therefore gives cost \((r-1)F(s)=C\), including \(s=1\).
Hence \(\log Q_\ell\le Aa+o(a)\), which forces \(Gh=o(a)\) by (8) and proves (2).

For (3), the ordered mass estimate of v1 applies to the complex characteristic function using its modulus as in v4.
At \(t_0=r/(r-1)\) the exponent for at most \(\exp((\theta-\eta)a)\) targets equals \(-C\) and its left derivative is \(r\eta/t_0^2>0\).
Taking a fixed exponent just below \(t_0\) gives a positive saving even at \(r=2\) or \(s=1\).
If the actual support on the restricted event had a fixed deficit in its logarithmic size divided by \(a\) along a subsequence, (3) would contradict (2).
The prefix cell count gives the converse bound since \(m\mu=\theta a+o(a)\) and \(d\log(8\ell)=o(a)\).

### Inputs and scope

The two-side comparison permits overlap between different groups on the same side, a possibility only for a side of size at least two.
For the diagonal, (1) is equivalent to \(\mu\log d\to0\).
Under \(\mu\le d^{-\varepsilon}\) one has \(J=O(\log(1/\mu))\), so \(G\sim\log(1/\mu)\) in this case.
This verifies the example in v7.
For \(r=2\) the two sides in v4 already give disjointness at length \(L\).
The present argument leaves exact length \(L\) for general \(r\), the applicability of (1) to every shrinking sequence and the existence of shrinking records unresolved.

I checked the selected decisions and matched the mathematical bodies before assessment history, with LF line endings, to the review digests for C990 v1, v4 and v5 and C933 v35, v88 and v136.
The project results invoked in v7 have applicable accepted decisions.
I used the reviewed pressure theorem without repeating its underlying proof.
The retained Smyth inspections support the total measure convention and eventual reciprocity at the strict threshold.
The recorded inspection of arXiv:2209.11347v2 identifies the posterior sampling method in v5, whose own estimates supply the mass bound beyond the source's containment statement.
I found no missing substantive source for the argument in v7.
I did not reopen the original papers, audit unrelated conclusions of the earlier claims or assess completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v7.md#origin) | The opening summary, positive sums, comparisons with v4 and v5 and provenance. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v7.md#statement) | All sequences, fixed parameters, exclusions, (1)–(3), length choice and exponential size of the support. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0990_v7.md#selection) | Interval scales, selection, removals, deviations, rounding and uniformity in (4). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0990_v7.md#deletion) | Cell count, (5), single-length comparison, recovery across intervals, averaging and (6)–(7). |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0990_v7.md#length) | Tilt, (8), both estimates for the loss, conversion to words, upper bounds and common values. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0990_v7.md#limits) | Polynomial decay example, diagonal hypothesis and exact length limitation. |
| [Finding](#finding) | [Comparison](../../strategies/Yin_S_G0067.md#comparison) | Question about repeated positions in positive sums on 30 December 2026 only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the assignment only. |
| [Finding](#finding) | [Original objective](../../tasks/Yin_T_G0002_v1.md#contract) | Measure and broader question only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minima, nonzero algebraic integer and eventual irreducibility and reciprocity. |
| [Finding](#finding) | [Embedding cells](../../claims/Yin_C_G0933_v88.md#cells) | Radii, number of cells and norm separation for a shifted interval or a prefix. |
| [Finding](#finding) | [Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Integral norm and complex coordinates only. |
| [Finding](#finding) | [Two sides](../../claims/Yin_C_G0990_v4.md#statement) | Length and record assumptions, exclusions, unrestricted rate and uniform target estimate (2). |
| [Finding](#finding) | [Positive upper bounds](../../claims/Yin_C_G0990_v4.md#upper) | Phase rotation, moment bound (4), equal positive lengths, omission and targets. |
| [Finding](#finding) | [Moment argument](../../claims/Yin_C_G0990_v1.md#upper) | Maximization and Haar law after omission. |
| [Finding](#finding) | [Ordered masses](../../claims/Yin_C_G0990_v1.md#targets) | Estimate (7), derivative, fixed saving and support size. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Accepted result for every monic input at the critical intensity and every finite length. |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_G0990_v5.md#statement) | Comparison with the sum over lengths and its hypothesis (6). |
| [Finding](#finding) | [Spread bound](../../claims/Yin_C_G0990_v5.md#spread) | Uniform bound (2) for the laws of remainders with fixed \(r\). |
| [Finding](#finding) | [Resampling](../../claims/Yin_C_G0990_v5.md#step) | Conditional spread, transfer and loss estimates used for (2). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0990_v5.md#iteration) | Uniform error, fixed bin probability and disjointness. |
| [Finding](#finding) | [Common sets](../../claims/Yin_C_G0990_v5.md#cores) | Maximization, weights and multiplicities through the inequality for one length. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm and conjugate multiplicities. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the stated monic case. |
| [Finding](#finding) | [Source inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded scope for printed pages 169–175. |
| [Finding](#finding) | [Sampling method](../literature/MNSZ25/readme.md#posterior) | Preprint identification for the method used by v5. |
| [Finding](#finding) | [Containment](../literature/MNSZ25/Yin_U001.md#mnsz25-u001) | Spread convention, containment and posterior law. |
| [Finding](#finding) | [Source iteration](../literature/MNSZ25/Yin_U001.md#iteration) | Scope of the source estimates compared with v5. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of strict records in C933 v35. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Coverage of cell separation in C933 v88. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Scope of the critical bound in C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Uniform finite-length implication in C933 v136. |
| [Finding](#finding) | [R2797](Yin_R_G2797_v1.md#finding) | Ordered mass argument of C990 v1. |
| [Finding](#finding) | [R2800](Yin_R_G2800_v1.md#finding) | Positive upper and target bounds of C990 v4. |
| [Finding](#finding) | [R2802](Yin_R_G2802_v1.md#finding) | Spread, deletion and attribution in C990 v5. |
