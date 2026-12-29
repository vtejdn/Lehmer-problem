---
author: Yin
---

# Independent review of the cost of restricting multipliers and counting sums

<a id="finding"></a>
## Simultaneous restrictions and the interval example

At 2026-12-29T23:20 UTC I found the full statement and proof of [C987 v15](../../claims/Yin_C_G0987_v15.md#statement) valid at SHA-256 `E844DC51B37236FDF63C49E3043583E5D4BE9059FC5CBEBFBE4B9827AF22CFCD`.
I worked as an isolated Codex reviewer for Sheng Yin outside development of the proof.
I formed and reported my initial findings from the fixed candidate before consulting dependency decisions or prior findings.
I received no development discussion or author defense.
This review covers an intermediate Claim.

### A single exceptional set for all label sets

For two independent fair bit vectors on the same list, the difference of the sums has characteristic factor \((1+\cos(2\pi v_j^{\mathsf T}x))/2\) at each occurrence.
The Poisson mean \(2\mu|A|\) therefore gives the integral \(e^{-\mu|A|}Z_A\), with absolute convergence by the exponential series.
The ordered return expansion gives \(Z_A\le Z\) even for zero columns and coincident columns.
For \(\lambda=2\mu|A|\) and \(r=\lfloor\lambda\rfloor\ge1\), integral comparison for \(\log(r!)\) gives \(\log\Pr(K_{\rm Pois}=r)\ge-1-O(\log(2+a))\) since \(r\le\lambda\le2a\).
For \(r=0\) the mass is at least \(e^{-1}\), including the empty label set.
Conditioning thus proves (4) uniformly, and the affine change from bits to signs preserves collisions in the integer lattice.

The diverging ratio \(q/\sqrt a\) permits \(M\to\infty\) with \(M\,M!\sqrt a/q\to0\).
Conditionally on every list, each coefficient \(z_b\) has second moment at most \(2aD_0^2\).
Nearest integer division gives \(|h_b|\le2|z_b|/(q+1)\), also at ties.
Twice the uniform mean bound for the sum of absolute quotients, rounded up, gives \(R=o(a)\) retaining at least half the mass.
For \(R>0\) the log count is at most \(R\log(e(4a+R)/R)=o(a)\), and \(R=0\) gives a single choice.
The common remainder interval is a translate of \(\{0,\ldots,q\}\), so each quotient vector contributes at most \(|q\Sigma(B)|\) sums.
Multiplication by \(M!\) is injective, and squaring the retained mass gives a collision lower bound of \(1/(4\exp(o(a))|q\Sigma(B)|)\) on every list.
Comparison with (4) gives (5) with uniform error.

After deleting absent labels, a maximal \(B\) has \((M+1)^{|B|}\le |q\Sigma(A)|\) since \(q\ge M\) eventually.
In a new collision the coefficient at the added label cannot vanish by injectivity on \(B\).
Its absolute value divides \(M!\), giving the asserted integer coefficients bounded by \(M\,M!\).
This includes \(B=\varnothing\) when the remaining columns are all zero.
For log count at most \(2a\) this proves (6) with only \(o(a)\) marked labels.

In (7) the derivatives at distinct labels mark one occurrence each, including the tilted field factor on \(B\cap F\).
The differentiated series is absolutely convergent at each fixed input, and the cosine product is bounded in absolute value by one.
The product of counts dominates the indicator that all marks occur.
Since \(\mu|F|\le a\), centering the exponential leaves a loss at most \(t\epsilon a/4\) against the deviation \(t\epsilon a/2\).
For \(b\le2a/\log(M+1)\) the logarithm \(b(1+t+\log(a/b))\) is uniformly \(o(a)\) for \(b>0\), and the empty set costs one.
There are only \(O(1+a)\) possible sizes.
The remaining length tail costs \(\exp(-(2\log2-1)a)\), so (1) holds simultaneously even for sets selected from the word.

### The two counts and the strict gain

For an available pair on a given word, one occurrence per distinct label gives a translated binary sumset in \(Y\).
The signs only change the translation, and the nonsingular difference remains injective after taking \(q\) sums.
Thus (1) controls every pair at once regardless of how the matrices, law and sets were chosen.
In the prescribed case the signs can be fixed separately for each label allowing the pair.
Every list in (4) has length at most \(\lfloor2a\rfloor\), so the output cap applies even with repetitions and without a return.
The resulting lower bound \(D\ge e^{-C}\) gives \(\mu|A|\le C+o(a)\) uniformly over pairs.

For a fixed pair law the pair average of \(|J_{uv}|\) is bounded by the sum of the weights \(p_j^*\) over occurrences because a label may allow the pair at only one sign.
Its field bound uses \(e^{tp}-1\le p(e^t-1)\) for \(0\le p\le1\).
Centering at \(\mu\sum_j p_j^*\le a\) and absorbing the uniform error give the claimed exponential tail for the average.
Only two such laws per prescription are needed, so the union over \(\exp(o(a))\) prescriptions preserves exponential decay.

The antipodal coupling separates even atoms of mass \(1/2\) by using half-open intervals.
Its marginals give pair inclusion probability at least \(2p_i-1\).
For independent draws, multiplying the conditional estimate by their positive probability of being distinct gives the second bound since \(\sum_{u\in S_i}\pi_u^2\le mp_i\).
Averaging squares yields \(\bar p(\bar p-m)\le x\), hence \(\bar p\le m+\sqrt x\).
The geometric mean is at most \((1+x)/2\), giving the logarithmic inequality in (2) for every \(k>0\).
Both inequalities persist under enlargement of \(C\).
For \(x\le\kappa^2/4\) the mean is at most \((1-\kappa)/2\) and \(C\ge0\).
Above that cutoff the increasing function \(x-\log(1+x)\) is at least \(2\delta_\kappa\), while \(\epsilon a/k\le\delta_\kappa\) at \(k\ge\sigma a\).
This proves (3) with the prescribed case still restricted to \(k\le2a\).
Since \(qY\) contains a translate of \(Y\), either count gives the stated pigeonhole guarantee, which need not bound any specific output from above.

### Arithmetic applications and sharpness

Two points of \(qY\) in the same residue class modulo \(2q\) have difference in \(2qH\) by convexity and symmetry.
The map obtained by subtracting a representative and dividing by \(2q\) is injective within that class, and \(d\log(2q)=o(a)\) at \(q=\lceil a\rceil\) under the dimension hypothesis.
For the powers, the return gives both expressions for each integral carry.
The prefix controls embeddings with modulus at least one and the suffix controls the rest, including repeated occurrences in the length bound.
Real cells of width one and complex squares of side \(1/\sqrt2\) separate algebraic integers by the nonzero integer norm of their difference.
Counting complex places twice gives at most \((C_0(1+a))^d\) possibilities per cut for an absolute \(C_0\).
The two endpoint carries vanish, and all interval sums are determined by the internal carries.
Thus each prescription costs \(O(gd\log(2n))=o(a)\) in logarithms.
Taking the union over the indicated family adds only \(o(a)\) to the uniform bound.

The unit has infinite order, so the \(L\) shifts and zero have nonsingular pairwise differences.
Each allowed pair has mass \((1+1/L)/2\), including \(L=1\).
The embedding radii for \(qY\) give log count at most \((H-1)\mu+O(d\log(2n))\) since \(a\le n\) eventually.
Here \(H-1<n/L\), and the bound is uniform over all lists of length at most \(2a\).
For the first count the largest occupied group has at least \(k/L\) occurrences.
For the second a largest group of labels has at least \(n/L\) elements, so (4) gives the corresponding deterministic lower bound.

In v5 (2) at index one the multiplier factor is identically one.
The auxiliary law can be uniform on \(0,1\) with \(H_*=0\) and \(B_*=1\), independently of the long shifts in this example.
At each even \(k\sim a\) the rate vanishes and division by \(Z\) leaves probability \(\exp(o(a))\).
Conditioning therefore preserves vanishing exceptional probability for every fixed tolerance.
Taking arbitrarily small tolerances gives \(C/k\to1/L\) in conditional probability and the claimed limiting cost for each fixed \(L\).
Its excess over \(\log2\) is positive, whereas choosing zero throughout already gives the prescribed zero target probability at least \(2^{-k}\).
This verifies the endpoint distinction and leaves the adaptive count using \(|Y|\) alone unresolved in the stated range.

### Evidence and limits

I found the recorded sources adequate and all direct mathematical inputs adopted as proved.
I checked the relevant bindings and matched the mathematical texts before assessment to the digests in [R2748](Yin_R_G2748_v1.md#finding), [R2753](Yin_R_G2753_v1.md#finding), [R2766](Yin_R_G2766_v1.md#finding), [R2782](Yin_R_G2782_v1.md#finding) and [R1996](Yin_R_G1996_v1.md#finding).
I checked the norm cells directly and distinguished the [self-review of C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) from the independent grid check in R1996.
The accepted pressure result uses the length limit at fixed polynomial before the shrinking sequence, as checked in [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding).
The ellipsoid estimate at index one uses the finite Gram bound and \(|\operatorname{disc}P|\ge1\).
I used those results at their stated interfaces without repeating their full proof audits.
Smyth's strict threshold and Voutier's optional length example belong to the record background.
I consulted the recorded source inspections without reopening original literature or reviewing its proofs.
I did not audit unrelated conclusions, strategy, development history, Task authority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0987_v15.md#origin) | Interval cost at critical length and the role of marking observed labels. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0987_v15.md#statement) | All stated sequences, fixed tolerances, simultaneous sets, both choices of count, prescribed families, strict margin and endpoint scope. |
| [Finding](#finding) | [Binary sums](../../claims/Yin_C_G0987_v15.md#binary) | Uniform (4), fixed and zero lengths, repeated labels and sign conversion. |
| [Finding](#finding) | [Small sets](../../claims/Yin_C_G0987_v15.md#small) | Coefficient bounds, quotient count, retained mass, maximality and (5)–(6). |
| [Finding](#finding) | [Marks](../../claims/Yin_C_G0987_v15.md#marked) | Joint tilt and marks in (7), sum over all possible marked sets and length tail in (1). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0987_v15.md#pairs) | Both uses of (8), order of choices, two pair laws, uniform tails, means and constants in (2)–(3). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0987_v15.md#powers) | Convex translates, residue classes, carries and the number of translations under both dimension conditions. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0987_v15.md#sharpness) | Every fixed positive integer \(L\), both counts, conditioning at every even \(k\sim a\) and the zero target. |
| [Finding](#finding) | [Ordered law](../../claims/Yin_C_G0987_v1.md#statement) | Positive series (1), normalization, empty list and distinguishable repetitions. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0987_v1.md#counts) | Positive fields and joint factorial moments at one return. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, critical pressure, length regime and ellipsoid. |
| [Finding](#finding) | [Antipodes](../../claims/Yin_C_G0987_v3.md#basis) | Distinct coupling for any finite law with largest mass at most one half. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0987_v5.md#statement) | Auxiliary law in (1) and index one of (2) for every even \(k\sim a\). |
| [Finding](#finding) | [Upper coefficient](../../claims/Yin_C_G0987_v5.md#basis) | Index one and the critical upper bound. |
| [Finding](#finding) | [Lower coefficient](../../claims/Yin_C_G0987_v5.md#even) | Even powers, volume and logarithmic error at index one. |
| [Finding](#finding) | [Prescribed target](../../claims/Yin_C_G0987_v14.md#statement) | Ordered returns, pressure, matrix differences and comparison with the strict margin for a target fixed before sampling. |
| [Finding](#finding) | [Weighted tilt](../../claims/Yin_C_G0987_v14.md#selection) | Equation (3) for fixed label weights in the unit interval. |
| [Finding](#finding) | [Carries](../../claims/Yin_C_G0933_v56.md#probability) | Prefix, suffix and interval identity in (9) adapted to signed occurrences. |
| [Finding](#finding) | [Grid setup](../../claims/Yin_C_G0281_v1.md#argument) | Nonzero algebraic integer and minimal polynomial. |
| [Finding](#finding) | [Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Half-open real and complex cells for both choices of embedding radii. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Monic irreducible units and the shrinking regime. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Total logarithmic measure, Haar probability and the upper bound at every length. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the length limits at each fixed polynomial. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate in (1) for the Gram volume at lengths at least the degree. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and complex multiplicities. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the underlying record reduction. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the optional example of lengths in v1. |
