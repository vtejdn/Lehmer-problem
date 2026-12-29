---
author: Yin
---

# Independent review of the derivative recurrence and its residual mass bounds

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T15:09 UTC I found no gap in the statements and proofs of [C980 v5](../../claims/Yin_C_G0980_v5.md#recurrence) through (12) and the conclusion of (8).
I reviewed the unassessed text with SHA-256 `3D512FDCE1F3A6E9CEC3C6B2F77BEB16929CC84D0E7E29645CC48EBE215F6DE8`.
I worked as a separate agent for Yin with no role in developing or repairing the proof.
I read the fixed text and the relevant mathematical passages of its inputs, including the earlier root assertion explicitly compared in v5.
I reported initial findings before consulting assessments or prior review evidence.
I then checked the dependencies, source records and the earlier source check identified below.
I received no development discussion or defense of the argument.

The conclusions about mass are necessary conditions for successful sequences with the specified signs and uniform digit bound.
The example verifies one size.
This review establishes neither the existence of an infinite successful sequence nor completion of the Lehmer problem.

### Recurrence and reciprocal sum

For each \(1\le j\le n\), (1) gives \((q+N+1-j)p_{j-1}/q=d_{j-1}+r_j\).
The central coefficient uses \((q+n+1)p_n/q=d_n+r_{n+1}\).
Together with reversal and \(p_0=1\), these identities verify both sides of (2) including their leading terms.
The multiplier of \(r_j\) in its update is \((q+N-j)/(q+j)\), giving (3) by iteration and cancellation.
At zero \(w_0\) diverges and all the other weights stay bounded.
At infinity all vanish, so continuity gives existence even for mixed signs.
Each \(w_j\) decreases strictly and dominates \((N-2j)/(q+n)\), giving the asserted nonnegative case.
In (4) every ratio factor increases strictly because \(2i<N-1\).
The term \(1/(2w_0)\) alone grows from zero to infinity.
At \(q=CN\) the ratio factors with \(0\le i<\lfloor n/2\rfloor\) are uniformly below one, while the first \(\lfloor n/2\rfloor\) factors in the product for \(w_0\) are uniformly above one for fixed \(C>0\).
Thus the displayed geometric bound tends to zero as \(n,h\to\infty\), including the empty list, and the solution eventually exceeds every fixed \(CN\).

Differentiating the reversal identity yields \(z^lA^*=-zP'/N\).
The leading term cancels in \(A\), whose coefficient at degree \(N-1\) is \(-p_1/N\).
The real part estimate for \(A/P\) covers the closed disk except at the roots, where simplicity gives \(A\ne0\).
Substitution into C980 v1 gives (2) with \(k=1\), \(l=N-D\ge1\) and \(\cosh\tau=1+N/q\).
I checked the bound there directly.
The functions \(u,v\) in that argument vanish at zero and have modulus one on the unit circle, where Cauchy–Schwarz gives the stated product bound.
By the maximum modulus principle the factors \(1-e^{-\tau}u,1-e^{-\tau}v\) are zero-free on the closed disk, so their mean log moduli are zero.
This gives (5) with no degree multiplier.

### Trace roots and exact example

The factor \(1-z\) accounts for the simple root at one.
Each interior trace has two distinct circle preimages, while either endpoint would introduce multiplicity.
Differentiating \(x=z+z^{-1}\) gives \((1-z^2)(1-z^{-2})=4-x^2\) in (6).
The leading coefficient of \(T\) is one.
At the ordered roots of \(V\) the signs of \(T\) alternate and end positive.
The \(n-1\) intervening gaps, the gap from the last root to \(2\) and the interval above \(2\) exhaust degree \(n+1\), also for \(n=1\).
The values of \(T\) at the first root of \(V\) and at \(-2\) have the same sign.
The leftmost gap asserted in v4 contains no root.
The unique trace above two gives one exterior root \(e^m\) and one open disk root \(e^{-m}\).

I recomputed \(2r_7-1\) by exact rational arithmetic at \(32,33\), obtaining \(6431/143412,-47393/1398267\).
The backward ratios follow from equality of consecutive negative digits, and each increases with \(q\), as does \(q/(2(q+7))\).
Both \(p_1\) and \(p_2\) decrease, so the endpoint evaluations verify the stated coefficient box.
Using that box with \(B_{i+1}=xB_i-B_{i-1}\), I obtained the following intervals for \(100V\) in the order of the seven test points.
\[
 [99,108],\quad [-1117/16,-505/8],\quad [22,27],\quad
 [-151/2,-1093/16],\quad [1621/16,111],\quad [-170,-157],\quad [1600,1659].
\]
The six sign changes exhaust the degree.
Summing the four consecutive negative terms in \((1-z)P_d\) gives \(-z^3(1-z^4)^2\) in addition to the initial pair.
I obtain the stated bound on \(\lambda\) and first moment \(-3\).

### Endpoint and the logarithmic scale

The product formula for \(T\) at \(2\) gives \(T'(2)=1/\Delta-\sum_i(2-b_i)^{-1}\) because \(T(2)=-1\).
Each summand exceeds \(1/4\), so a nonnegative moment forces \(m^2\le\Delta<4/n\).
The exterior root is a unit greater than one and hence irrational.
Its monic minimal polynomial divides \(F\) and contains the only exterior root, so \(D_0h(e^m)=m\) in the height convention of Corollary 2.
The strict bound (7) excludes that moment eventually and gives \(nm/\log n\to\infty\).
In particular \(h\le n\) eventually for the signed lists.

In (9) all reflected powers have degree at least \(n+1\) and \(|1-z|\ge1-e^{-m/2}\).
The error on the stated disk is smaller than every fixed power of \(m\) by (7), even after division by \(\delta\ge1-e^{-m}\).
At the root this gives total residual mass tending to one.
For bounded complex \(s\) the substitution in (10) stays in this disk, and the first term differs from one by \(O(1/L)\) uniformly in \(t_h>0\).
For each fixed \(R>0\) the weighted tail above \(3L\) is \(O_{B,R}(m^2/\delta)=o(1)\).
Truncation therefore gives weak subsequential probability limits on \([0,3]\), with locally uniform convergence of the transforms by uniform continuity on compact sets.

Mass off zero would give \(f'(0)>0\) and \(f(+\infty)=1-\nu(\{0\})>0\).
If \(f/s\) were zero-free, its entire logarithm \(g\) would satisfy \(\Re g\le C+3|s|\).
On radius \(r\), the nonnegative function \(C+3r-\Re g\) bounds \(|[s^k]g|r^k/2\) by its mean for \(k>0\).
Letting \(r\) grow forces \(g\) affine, impossible since \(\Re g(x)=-\log x+O(1)\) as \(x\to+\infty\).
A small closed disk around a second zero of \(f\) excludes the origin and has a zero-free boundary.
Uniform convergence gives the strict Rouché inequality on this boundary, while every nonzero preimage of \(e^{-m}\) has modulus at least \(2\pi L/m\).
This contradicts uniqueness in the disk and proves concentration at zero for every fixed \(c>0\).
For every \(\epsilon>0\) there is eventually a positive residual digit with \(t_j<\epsilon L\).
It gives \(t_h\le t_j\) and \(e^{-t_j}\le(1+o(1))\delta\) by integrality.
Thus \(t_h=o(L)\) and \(\log(1/\delta)=o(L)\).
The bounds \(\delta\le mh=t_h\) then give \(\log h=L+o(L)\).

### Bounded scales

At \(R=e^{-m/2}\) the mean square bound follows from \(a_j^2\le Ba_j\) and the evaluation at \(R^2\).
Jensen gives the circle average of \(\log|G|\) as \(\log(R/R^2)=m/2\), so the mean square controls both parts of the logarithm.
The reflected function \(F/(1-z/R^2)\) has no zero near the closed disk of radius \(R\).
The factor multiplying \(G\) has boundary modulus \(R\) and logarithmic coefficient \((R^{-2j}-1)/j\).
The analytic logarithm therefore gives (12) with one constant for all \(j\ge1\).

Through degree \(n\), \(-\log G\) agrees with \(-\log H\), whose expansion has nonnegative coefficients.
For fixed \(T\) the root evaluation bounds the occupied indices by \(\lceil2e^T\rceil\).
A fixed \(k\)-th power of the truncated sum has at most \((k+1)^s\) terms, all of degree at most \(kT/m\le n\) eventually.
On this range the correction \(2\sinh(mj/2)/j\) is \(O_{k,T}(m)\).
Letting \(n\) tend to infinity first leaves a constant independent of \(k\), contradicting exponential growth in \(k\) if (11) fails.
If \(\delta\to0\), a single remaining digit with \(t_j\le T\) would give mass at least \(e^{-T}/\delta\).
On subsequences with \(\delta\) bounded away from zero and \(t_h\le T\), removing one copy of the first digit gives the bound \(u/(1+u)+o(1)\le1/2+o(1)\).
The remaining case \(t_h>T\) has zero bounded mass.
These cases prove the limsup for each fixed \(T>0\).

### Source checks and limits

I found the source identifications adequate at the uses below.
I used the recorded source inspections for the one-variable total measure convention, Voutier's Corollary 2, the centered Jensen formula and the disk version of Rouché's theorem.
I checked the hypotheses and accepted those inputs at statement scope without a fresh inspection of the original proofs.
The height application uses the degree factor explicitly.
I checked the Fourier estimate in C917 v36 directly, without invoking its Laurent polynomial conclusions.
I used the [source check in R1945](Yin_R_G1945_v1.md#finding) only for the attribution to Lalín and Smyth, pp. 85–86, in C934 v8.
The direct stability proof uses simplicity to exclude boundary zeros.
I checked the supplied target in C980 v2 and the old gap assertion in v4 for comparison only.
I did not review the other results of those versions or the arithmetic exclusions in v1.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0980_v5.md#recurrence) | Integer lists, (1)–(4), existence, the two sign regimes and the uniform delayed limit. |
| [Finding](#finding) | [Circle condition](../../claims/Yin_C_G0980_v5.md#circle) | Stability, (5)–(6), equivalence, all gaps and uniqueness in the open disk. |
| [Finding](#finding) | [Signed example](../../claims/Yin_C_G0980_v5.md#example) | Rational residuals, coefficient intervals, signs, polynomial and coupling. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0980_v5.md#endpoint) | Moment, degree, measure, (7), eventual exclusion and example value. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0980_v5.md#mass) | Signed bounded lists with the circle condition and vanishing measure, all limits in (8), size of the delay and (9). |
| [Finding](#finding) | [Logarithmic scale](../../claims/Yin_C_G0980_v5.md#upper) | Exponential tails, (10), second zero, disk substitution and delay estimates. |
| [Finding](#finding) | [Bounded scales](../../claims/Yin_C_G0980_v5.md#lower) | Reflection, (11)–(12), power bounds, order of limits and all first-digit cases. |
| [Finding](#finding) | [Reciprocal sum](../../claims/Yin_C_G0980_v1.md#construction) | Representation and whole-polynomial bound with positive delays, applied at \(k=1\). |
| [Finding](#finding) | [Inverse problem](../../claims/Yin_C_G0980_v2.md#minimum) | The supplied reciprocal target as the starting datum only. |
| [Finding](#finding) | [Former root count](../../claims/Yin_C_G0980_v4.md#circle) | The claimed leftmost gap and the total count compared with (6). |
| [Finding](#finding) | [Cohn comparison](../../claims/Yin_C_G0934_v8.md#proof) | Derivative criterion attribution only. |
| [Finding](#finding) | [Entire logarithm](../../claims/Yin_C_G0917_v36.md#reflection) | Positive Fourier modes under a linear upper bound on the real part. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure and one-variable root formula including circle roots. |
| [Finding](#finding) | [Height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the exterior unit of degree at least two. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on a disk isolating a second zero of the limiting function. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered means for the reciprocal sum estimate and the radius \(R\) with one simple interior zero. |
