---
author: Yin
---

# Simultaneous product bounds for a single clustered list

<a id="finding"></a>
## Independent review of the construction

On 2026-12-29T17:14 UTC an isolated agent for Yin reviewed the entire statement and argument of [C984 v3](../../claims/Yin_C_G0984_v3.md#statement) at SHA-256 `AC993AEDE15003B0E1427B0D4E4923B8A358796162D74A479200F6E1C89A6B86`.
The reviewer had no part in development or repair and formed initial findings from the fixed text and the sampling and density arguments before consulting assessment decisions.
No development discussions, prior review conclusions or personal guidance entered that initial judgment.
The subsequent checks of the inputs and sources below revealed no unresolved premise.
The proof gives all bounds in (1)–(3) and the covers on one list for every fixed \(0<s<1,\ B\ge1\) and every sufficiently large integer \(n\), with a sufficiently small absolute \(\kappa\).

### Selection of the list

The equal masses give \(1/(nw(\psi_i))\) for the quantile derivative and ensure that the average of the conditional laws has density \(w\).
Fixing \(j\) digits leaves a tail and jitter of length \(O(3^{-j})\) before the possible split at the wrap.
A first difference at digit \(j\) leaves at least \(3\cdot3^{-j}/16\) in circular quantile distance even after the tail and jitter.
The lower derivative bound transfers this to ordinary distance in the cell, whose length is less than half a turn.
The weights \(2^{h-j}/(2^h-1)\) of the first differences have bounded first moment, so the loss beyond \(\log n\) in the average negative logarithm is bounded absolutely.

Conditioning on all other randomness gives density \(O(n3^h)\le d^2\) for one angle since \(2^h=l=O(\log n)\).
Any nonzero integral multiplier preserves the uniform measure and hence the density bound.
For a fixed vector the bad arc has length \(O((dA)^{-10r})\), and summing over at most \((2dA)^r\) choices per \(r,A\) costs \(O(d^{-7})\).
This also excludes torsion and coincidences up to inversion.
The inverse pairs therefore give the stated real reciprocal polynomial, with only \(\exp s\) contributing to the logarithmic measure.
For each frequency the complex expectation is \(nl\beta_k/D=\beta_k/2\).
The centered real and imaginary parts separately give two-sided tails at \(y\) bounded by \(2\exp(-y^2/(8nl^2))\) from the stated exponential moments.
Thus a fixed sufficiently large multiple of \(l\sqrt{n\log d}\) works through \(d^{1000}\) with probability tending to one.
Both this threshold and the mean fit (2).

### Interactions in different cells

The density construction in C984 v2 takes \(B=B_0\) from v3 and \(C=1\), with a separate fixed constant for its upper frequency cutoff.
The converted band has squared norm \(O(2nN/D)=O(N/l)\), the low coefficients have absolute sum at most \(n^{-19/20}\), and the even density tends uniformly to one.
Thus C984 v1 applies in radians to each ordered pair of words, including identical words, because different cells are independent.
The full ordered sum across cells is \(l^{-1}\sum_{\gamma,\gamma'}Y^{\gamma,\gamma'}\) before the divisor transform.
With \(32/10>2\), the two countable suprema in (7) of v1 are integrable to power 32.
For \(v\mid m\), the weights cost at most \(m^{3/5}\) for the single sum and \((Mm)^{3/5}\) for pairs.
The divisor sum costs at most \(\tau(m)\), and doubling the single sum includes both signs.
Markov's inequality at a sufficiently large constant leaves positive probability jointly with (1) and (2).
The ratios of the respective errors to \((\log n)^2 m^{7/10}\) and \(M\varphi(m)\) are \(O(l/\log^2 n)\) and \(O(l\,n^{-1/10})\), uniformly by \(\tau(m)\ll m^{1/100}\).
Consequently (4) and the linear density bound give
\[
 R_m\ge (1-o(1))(\log n)^2m^{7/10}+(31s/32)\varphi(m)-2C_s.
\]
Indeed each divisor contributes at most \(-\log(1-e^{-sv})\) in absolute value after extracting the larger modulus, including for \(m=1\).

### Interactions within cells and completion

The independent reference includes \(4n^2l^2=D^2\) signed terms, so evenness gives \(G_w\) after division by \(D\).
Only the within-cell part changes apart from the controlled deviation.
For \(Q=Mm>n^{1/10}\), (1) bounds each actual divisor logarithm by \(O(\log(dQ))\) in absolute value.
An independent conditional phase has density \(O(n)\), giving an integrated negative tail \(O(\log n)\).
The relative cost is \(O(l\log(dQ)Q^{-98/100})=o(1)\) against \(M\varphi(m)\).

For \(Q\le n^{1/10}\) and \(u=v(\varepsilon a-\eta c)\ne0\), the image of an exceptional cell stays within \(2\lambda\) of an integer since its diameter is at most \(4Q/n\).
Bounded density and equal mass give exceptional fraction \(O(\lambda)\).
On the other cells the phase displacement \(4Q/n\) is \(o(\lambda)\), so the derivative costs \(O(Q/(n\lambda))=O(\lambda)\).
Including the exceptional cells at cost \(O(\log n)\) each gives an average error \(O(\lambda\log n)\) for each divisor.
The finite Fourier sum for \(f(ut)\) integrated against \(w\) has size \(O(D^{-1/2}\log^2 n)\) by the coefficient maximum and the harmonic sum up to the band endpoint.
Both errors tend to zero even after multiplication by \(l\tau(m)\), since \(\lambda\le n^{-9/20}\) and \(\tau(m)\ll n^{1/1000}\).

For \(a=c=1\) with equal signs the actual and reference counts divided by \(D\) are \(l-1\) and \(l\).
For \(1<m\le n^{1/10}\) the primitive angles stay at least \(1/(2m)\) away throughout the displacement, so the total approximation error is \(O(lm\varphi(m)/n)=o(1)\).
The missing unit costs \(\log|\Phi_m(1)|\le\log m\) by evaluating \((X^m-1)/(X-1)\) at one.
For \(m=1\) the first-difference estimate and the reference upper bound give \(\log n-O(l)\), which dominates the bounded reference integral for sufficiently small absolute \(\kappa\).

The two orders against the real pair add at least \((a+c)s\varphi(m)-4C_s\) after normalization by \(D\).
The density therefore leaves at least \(7sM\varphi(m)/8\) before vanishing relative errors outside the exceptional triple in the cases treated directly.
The extra logarithm covers the loss \(\log m\), and the chosen \(B_0\ge B+10+4C_s\) covers the constant losses.
Since \(\log(2Mm)\ll (Mm)^{99/100}\ll M\varphi(m)\), the factor \(d/D-1=2/D\) costs \(o(M\varphi(m))\) on the required right side for fixed \(B,s\).
All preimages of each primitive root under the power map are simple.
The resulting factors have total degree \(a\varphi(m)\), and the factor of order \(am\) supplies the full required logarithm and constant for \(H_{a,a,m}\).
The exclusions by label are unchanged in this factorization.

### Sources and limits

The sampling and density inputs have proved decisions at their stated versions.
I checked the centered moment, projection and frequency estimates used here, including the prime-pair cancellation below the cutoff and the uniform errors above it.
The earlier interpolation and random-list statements serve only as comparisons.
The ternary construction uses the finite offsets alone.
The recorded source checks support the root formula and the bounded-sum estimate, the latter also derived directly here with a weaker constant.
I found no missing source for these uses.
I did not re-audit the original publications, the complete earlier comparison proofs or the full chain of the underlying prime estimates.
The polynomial is real and the paired products range only over distinct labels.
It makes no assertion about integer coefficients, a single algebraic orbit or completion of Lehmer's problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [List](../../claims/Yin_C_G0984_v3.md#statement) | All quantifiers, degree, measure, separation, powers, covers and both ordered product bounds. |
| [Finding](#finding) | [Sample](../../claims/Yin_C_G0984_v3.md#sample) | Masses, quantiles, word offsets, all vector supports and the finite frequency union. |
| [Finding](#finding) | [Deviations](../../claims/Yin_C_G0984_v3.md#deviations) | Simultaneous selection, divisor weights, both normalizations, (4) and the single inequality. |
| [Finding](#finding) | [Same cell](../../claims/Yin_C_G0984_v3.md#within) | Reference law, both ranges of \(Q\), phase densities, exceptional cells and Fourier bound. |
| [Finding](#finding) | [Equal powers](../../claims/Yin_C_G0984_v3.md#equal) | Counts, derivative bound, integer values at one and absolute gain for conductor one. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0984_v3.md#complete) | Both real interactions, margins, return to \(d\), exceptional triple and factorization for every equal power. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0984_v1.md#statement) | Radian conversion, band, coupling and ordered normalization. |
| [Finding](#finding) | [Moment expansion](../../claims/Yin_C_G0984_v1.md#moments) | Singleton cancellation and counting norms for the two tuple lengths. |
| [Finding](#finding) | [Cell moments](../../claims/Yin_C_G0984_v1.md#cells) | Phase density, both slope ranges and integrated squared oscillations. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0984_v1.md#projections) | Independent-copy subtraction and the two Fourier estimates for (7). |
| [Finding](#finding) | [Simultaneous estimates](../../claims/Yin_C_G0984_v1.md#simultaneous) | Both weighted suprema at \(p=32,\alpha=1/10\) and the coupled-list factor. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0984_v2.md#statement) | (1)–(2) for the chosen margin and list length, including the bounded diagonal. |
| [Finding](#finding) | [Linear correction](../../claims/Yin_C_G0984_v2.md#linear) | Finite inversion and the two conductor ranges. |
| [Finding](#finding) | [Quadratic terms](../../claims/Yin_C_G0984_v2.md#quadratic) | Matrix margin, number and weights of prime pairs, cancellation and uniform large-index bounds. |
| [Finding](#finding) | [Sign choice](../../claims/Yin_C_G0984_v2.md#density) | Squared coefficients, mesh and uniform density bounds. |
| [Finding](#finding) | [Circle integrals](../../claims/Yin_C_G0910_v13.md#notation) | Turns, primitive factors, real moments and the factor \(D\). |
| [Finding](#finding) | [Identities](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, Fourier coefficients, divisor and totient estimates. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0910_v13.md#matrix) | Fixed matrix and primitive difference margins used in v2. |
| [Finding](#finding) | [Prime supply](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial estimate for the fixed interval ratio in v2. |
| [Finding](#finding) | [Cyclotomic convention](../../claims/Yin_C_G0975_v2.md#integer) | Homogeneous product definition only. |
| [Finding](#finding) | [Ternary offsets](../../claims/Yin_C_G0983_v3.md#law) | Formula (3), jitter, first differences and number of exterior roots in the comparison. |
| [Finding](#finding) | [Averaged comparison](../../claims/Yin_C_G0983_v3.md#statement) | Expectations over whole lists in (1). |
| [Finding](#finding) | [Interpolation comparison](../../claims/Yin_C_G0910_v14.md#statement) | Finite trace and cyclotomic residue constraints in (2). |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Complex polynomial root formula with natural logarithms. |
| [Finding](#finding) | [Bounded sums](../literature/Hoe63/Yin_U001.md#independent-sum) | Attribution for independent bounded sums and exponential interpolation in Theorem 2, printed pp. 16 and 22. |
