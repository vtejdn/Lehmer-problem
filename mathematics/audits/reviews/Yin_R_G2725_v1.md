---
author: Yin
---

# Independent review of Hankel determinants of short integer recurrence words

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:31 UTC I completed the mathematical check for Sheng Yin of C986 v7, including the introductory claims, (1)–(21) and the final comparison.
The SHA-256 digest of the supplied file before assessment was 423E4AA374FBBE8C2F8778D1B6866445630CDDF6C8512E6785CE281FA48785B5.
I worked as an isolated agent with no role in developing the argument.
I formed and reported the initial findings from this text and the relevant mathematical inputs before reading earlier assessments, reviews or source inspections.
I then checked the selected inputs and the source evidence below.

I find the argument valid with the stated quantifiers.
The finite estimates through (7) apply from \(N=d\), with the asymptotic assertions subject to (2).
The prime exclusions hold for each fixed \(0<\varepsilon<1\), eventually along any sequence in (2), uniformly over the allowed lists, prime sizes, centers, directions and widths in (8).
For the introductory claim with \(\varepsilon\ge1\) the smaller lists are already covered by taking \(\varepsilon=1/2\).
The estimates (13)–(15) count words without imposing prime exclusions.
Only the final use of the independent sample comparison requires preservation of degree under powers.
Existence of a shrinking sequence and completion of the unrestricted Task remain open here.

### Recurrence, shifts and translated masses

Both end coefficients are one, so continuation and the initial state give mutually inverse integral descriptions of the lattice even at length \(d\).
The recurrence gives the companion shift, and reciprocity makes the tail of \(P\sum u_j z^j\) vanish from degree \(d\) onward.
Its first \(d\) coefficients depend on the initial state by a unit triangular matrix.
The Vandermonde factorization works for every real state, including vanishing coefficients.
For the partial fractions the denominator product has modulus \(\Delta\), since the product of the root moduli is one.
Inversion permutes the roots, giving the resultant and hence nonvanishing for each nonzero integral state by irreducibility.

For finite index \(m\), inclusion under the shift is equality by preservation of volume.
The rational span stays unchanged, and extension by one entry followed by a contraction still gives \(E(T)\le\rho_N\).
Every proper nonzero filtration vertex moves by irreducibility, so the sum of jumps is at most \(\rho_N\).
The mean shifts by \((\log m)/d\), and the quotient metric identifies the least dual slope with the negative of the greatest primal slope.
This proves (1), including the case of one slope.
The evaluation estimate bounds \(g_N\) by \((N-1)\mu+(d/2)\log(N/\delta)\).
Since \(\log(N/d)=O(\log\log d)\) and \((N-d)/(d\log d)\to\infty\), decreasing increments give (3).
On shrinking records the minimum defining the proposed length diverges and its product with \(\mu\) is at most \(\sqrt\mu\), so rounding preserves (2).

The determinant of \(W^{1/2}\) is \(rs^d\), and the dual lattice after the change of variables is \(W^{1/2}L^*\).
The rank-one bound on \(L^*\) gives the negative term of (4) from half the exponent.
The remaining mass has parameter \(2W^{-1}\), giving a logarithmic bound \((ab)^2\operatorname{tr}(W^{-1})\) by (B).
For (5) use the centered isotropic mass with \(\gamma=a e^{h_N-\rho_N}\) and divide by \(Z\).
At the width in (6) the exponent in (4) is \((-8\pi+1/16)\sqrt d\).
Thus completing the square costs a translated mass ratio of at most two and the entry union bound is \(4N(8N)^{-\pi}<1\).
Approximating a subdivided segment with fixed endpoints then gives generators of norm at most \(3R\).
For the polynomial pulled back to their integer coefficients, the forward difference of multiorder \(j\) at zero extracts exactly the coefficient of the binomial polynomial indexed by \(j\).
It uses at most \(k\) generator occurrences at any evaluation point, proving (7) even for a redundant generating set, constants and the zero polynomial.
The signed determinant at \(Q=1\) gives the asserted gcd, and (3) gives \(3dR\le d^{7/4+o(1)}\) for the full lattice.

### Excluding primes and counting large values

Multiplication by \(Q\) modulo \(P\) has determinant \(\operatorname{Res}(P,Q)\), and a unit modulo \(P\bmod p\) is detected by the distinct factors even in the presence of repeated factors.
The Chinese remainder theorem first for distinct factors at one prime and then for the \(d\) coefficients across primes gives the full product index for every intersection.
The shifted numerator reduces to \(z^{-1}Q\) in each field, so the same slope estimates apply.
The total weight at one prime is at most \(\lfloor\log_p d\rfloor+1\), also for \(p>d\).
This gives \(-\log\eta\le2\lambda=o(d)\).

For \(a\le8\) the negative term in (4) dominates a constant times \(d^{1-\varepsilon/8-o(1)}\) in magnitude and the positive term is \(o(1)\).
For \(a>8\) the base in (5) is at most \(1/16\) eventually, independent of how large a single prime is.
The alternating binomial sum for a point in \(j>0\) bad sets has sign \((-1)^k\) or vanishes after order \(k\), so consecutive truncations bound the desired mass from opposite sides.
At orders \(K-1,K\) the logarithm of the number of terms is \(O(K\log d)=o(d^{1-\varepsilon/4})\).
After division by \(r\eta\) the large-index errors are still exponentially small in \(d\).
The independent event sums differ by at most \((e\lambda/K)^K\), which is at most \(\exp(-(\varepsilon/3)K\log d)\) eventually and vanishes for an empty list.
Since \(-\log\eta=o(K)\), both bounds give the stated relative error in (8).

The new center after multiplying by the one-dimensional majorant lies in \(V_N\), and the new width ratio is at least \(r/\sqrt2\) in both phase choices.
The original and translated masses therefore use the same \(\eta\) in (8).
The near case gives \(O(r)\) directly and the far case gives \(O(r z e^{-\pi z^2})\), proving (9) with an absolute constant.
Each coefficient form is nonzero on the space of real solutions by the conjugation-compatible parametrization.
For (10) the discarded probability is \(O(d r_0)=o(1)\), and integration of \(C e^{-v}\) bounds each truncated negative logarithm.
The real and imaginary parts have norm at most \(A_i\), giving bounded expected positive logarithms by the translated tails.
Markov's inequality and the entry union bound then give (10) without independence.

The real maximum is attained by compactness, and all coefficients there are nonzero since the rescaled unit numerator gives positive determinant.
The interval bound for the real parameter \(\tau\) holds for each complex offset, so on at least half the interval the total logarithmic loss before scaling is at most \(2d\).
The center has norm at most \(U/2\) in the entry supremum norm, and \(\Delta\prod_i D_i(x)\ge H(x)\).
Consequently each initial word contributes average mass at least \(\eta Z/8\) to qualifying points.
At fixed \(\tau\) the total at one point is at most \(2\cdot4^d Z\) by (4), proving the fraction in (11).
At zero each weight is at most one, so (10) also gives the count in (12).
With no exclusions its logarithmic lower bound differs from \(d(\log U-h_N)\) by \(O(d\log\log d)\).
The upper count uses \(B=U\sqrt{N/d}\) in C986 v2, (4), with \(\gamma=e^{h_N-\rho_N}\).
Together with (3) this gives the introductory exponent and, by uniformity for single primes, the gcd assertion for the large values.

### Root boxes and the two comparisons

A conjugate pair contributes two orthonormal real coordinates with the stated \(\sqrt2\) normalization, so the Vandermonde map has real volume factor \(\sqrt\Delta\).
Scaling by radii constant on pairs preserves normality of the shift, whose expansion in these coordinates is \(\mu\).
The mean slope is \(-(\log D)/d\), hence (B) at width one gives (16) with a uniform exponential factor since \(\mu\to0\).
In (17) the operator norms of the exterior powers of the selected inverse rows and their ordinary transpose are equal even over \(\mathbb C\).
Their product is the indicated principal Gram minor, whose complementary minor formula gives (17), including empty and full selections.
Using \(H\ge1\) and the Vandermonde bound then controls both signs of the logarithms.
The orbit lists cost at most \((C\log d)^l\) since \(l\ge d/2\), with one extra \(\log d\) absorbed by \(e^{O(d)}\).
Rounding increases the product by at most \(2^d\), proving (13) uniformly even for \(q<1\).

In the centered rectangle the two coordinates of a pair give modulus at most \(R_i/2\).
The sum of the squares of the \(d\) individual bounds for an entry is at most \(U^2/(64\log(8N))\), giving the exponent \(8\log(8N)\) at \(U/2\).
The surviving section thus has volume at least half the rectangle's volume.
Cell averaging and differences give at least \(q^d/2\) points before discarding zero.
Since \(\prod_i w_i=e^{(N-1)\mu}\), the proposed radii give (18) throughout (14), and \(q^d\ge4\) implies \(q^d/2-1\ge q^d/4\).
In particular \(q=2\) is eventually allowed since \(T_0\ge d^{3/2-o(1)}\).

For (15), the integer deficits have total at most \(\log_2(q^d\sqrt\Delta)=O(d\log d)\) for nonzero points in the indicated boxes.
Failure of (19) forces the sum of the floors to exceed \((A-1)d\).
The constant terms from (16) sum to at most \(q^d/16\) for sufficiently large absolute \(C\) in \(q\ge C\log d\).
After extracting \(2^{-(A-1)d/2}\) the geometric sum is at most \((1-2^{-1/2})^{-d}\), so an absolute \(A\) bounds the remaining contribution by \(q^d/16\).
For each fixed \(\xi>0\), \(d^{-\xi/2}\sqrt{\log(8N)}\to0\), ensuring (18) for the chosen lists.
Grouping by the at most \(dL+1\) weighted totals \(J\) leaves a group of size at least \((L+1)^l/(dL+1)\ge e^{-O_\xi(d)}(\log d)^{l-1}\).
For fixed \(J\) and a fixed point each floor is \(j_i\) plus a known integer, so total deficit at most \(Ad\) bounds multiplicity by \(\exp(O(d))\).
This proves the two-sided count on every nonempty stated range with \(c=2^{-A}\).

Taking \(C''\) large in (20) absorbs the count error in (11) and the orbit factor in (13), leaving a vanishing fraction including zero.
For (21) the two power matrices have full row rank and their transposes have volume factors \(e^{g_n}\) and \(e^{g_k}\).
In orthonormal coordinates on the two image spaces the compressed matrix has absolute determinant \(H(u)e^{g_n+g_k}\), equal to the product of the first \(d\) singular values even when it vanishes.
The Frobenius bound and arithmetic and geometric means yield (21) for every admissible split.
Finally C986 v4, (6), applies with degree preservation and its exact relaxation of samples, common across derivative orders in a group.
After the row expansion into real and imaginary parts, each determinant is bounded by the independent sample maximum.
Restoring the column scales and bounding the offset determinants uses \(nL+\max B_n\le N-1\) at each step, yielding the same factor bound for every admissible choice.
Multiplication by the bound \(2\sqrt\delta\) from (14) gives \(4\sqrt{d/\delta}\,e^{(N-1)\mu/d}\) for all these comparisons on the same words.
The estimate leaves other sample restrictions and individual values such as \(H=1\) unresolved.

### Inputs and source evidence

The cited mathematical inputs have selected proved decisions at the versions below.
I checked their applicable arguments, including the local slope and Gaussian comparisons, and found no unresolved premise or source issue for these uses.
I used the recorded passage checks for Fukshansky, Grayson, Taylor, Regev and Stephens-Davidowitz, and Letwin, Reis and Rothvoss.
The determinant estimate uses the local optimization on its maximizing image, so no extra covolume hypothesis from the external optimization is needed.
I accepted Smyth's strict threshold from the recorded primary inspection for the eventual reciprocity of shrinking records.
I did not reread the original publications, repeat the full reviews of the input Claims or inspect unrelated applications, strategies or drafts.
This finding covers the intermediate Claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G0986_v7.md#setting) | Introductory conclusions, recurrence, resultant, finite-index slopes, (1)–(3) and hypothetical lengths. |
| [Finding](#finding) | [Gaussian estimates](../../claims/Yin_C_G0986_v7.md#gaussian) | All translates, directions and positive widths in (4)–(5). |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0986_v7.md#covering) | (6)–(7), arbitrary integer-valued polynomials and the signed determinant. |
| [Finding](#finding) | [Primes](../../claims/Yin_C_G0986_v7.md#primes) | Repeated factors, arbitrary sizes, invariant intersections, both index ranges and uniform truncation in (8). |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0986_v7.md#small-ball) | Both phases, extreme ratios, zero exclusion, log moments and entry tails in (9)–(10). |
| [Finding](#finding) | [Population](../../claims/Yin_C_G0986_v7.md#population) | Interpolation, multiplicity, absolute constants, gcd, total count and (11)–(12). |
| [Finding](#finding) | [Lower tail](../../claims/Yin_C_G0986_v7.md#lower-tail) | All ranges and constants of (13)–(15) without a prime restriction. |
| [Finding](#finding) | [Box bounds](../../claims/Yin_C_G0986_v7.md#boxes) | Real metric, scaling, exterior powers, (16)–(17) and orbit count. |
| [Finding](#finding) | [Equal volumes](../../claims/Yin_C_G0986_v7.md#many-boxes) | Section volume, (18)–(19), discarded points, weighted lists and multiplicities. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0986_v7.md#comparison) | Exceptional fraction, all splits in (20)–(21) and simultaneous factor bounds with the power hypothesis. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Measure normalization and unrestricted scope only. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Integral continuation, power columns, covolume and translate averaging. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_G0986_v2.md#statement) | Definitions of the Gram determinant and mean slope. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Volume bound, decreasing increments and expansion of the shift. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_G0986_v2.md#spread) | Irreducible shift and application to invariant finite-index lattices. |
| [Finding](#finding) | [Duality of slopes](../../claims/Yin_C_G0986_v2.md#restriction) | Orthogonal quotients, dual polygon and extreme slopes. |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0986_v2.md#bounds) | Alternative upper bound from (4) with the length-dependent radius. |
| [Finding](#finding) | [Power hypothesis](../../claims/Yin_C_G0986_v4.md#question) | Polynomial and word hypotheses for the final comparison. |
| [Finding](#finding) | [Sample identity](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde factorization and sample matrices in (3). |
| [Finding](#finding) | [Independent samples](../../claims/Yin_C_G0986_v4.md#independent) | Common samples across derivative orders and the exact relaxation. |
| [Finding](#finding) | [Polynomial factors](../../claims/Yin_C_G0986_v4.md#factors) | Uniform (6) for all admissible rows, offsets and multiplicities. |
| [Finding](#finding) | [Partial fractions](../../claims/Yin_C_G0986_v4.md#example) | Arbitrary numerator of degree less than the degree of the reciprocal polynomial. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Conditional sequence, irreducibility, reciprocity and norm descent for powers. |
| [Finding](#finding) | [Jumps](../../claims/Yin_C_G0926_v1.md#statement) | Expansion, the general inequality (1) and the normal case (2). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Sign, primitive minima, semistable factors and duality. |
| [Finding](#finding) | [Exterior power](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous crossing ranks and the integral component in orthogonal lifts. |
| [Finding](#finding) | [Gaussian width](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual and scalar normalization in the real span. |
| [Finding](#finding) | [Matrix convention](../../claims/Yin_C_G0926_v5.md#slope) | Least slope, positive definite parameters and inverse form. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, centered maximum and shifted covariance. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0926_v5.md#optimization) | Semicontinuity and the density on the maximizing image. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | Inequality (B) at the primal, dual and scaled coefficient parameters. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Penalized maximum, covariance, integration and rescaling. |
| [Finding](#finding) | [Evaluation estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with every conjugate and the polynomial discriminant. |
| [Finding](#finding) | [Cell argument](../../claims/Yin_C_G0917_v156.md#fiber) | Averaging over the lattice and keeping all differences from one point. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Spring 2019 notes, §1.3, proofs on pp. 10–11 for attribution. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded primary check and endpoint qualification. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Recorded source check of the cell and difference arguments. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | Grayson, §1, and Taylor, Theorem 5.2, for filtration and rational flags. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Recorded normalization and covariance checks for RS17 v3, pp. 1 and 3–5. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | Applicability of the density and optimization passages in LRR26 v2, pp. 11–15. |
