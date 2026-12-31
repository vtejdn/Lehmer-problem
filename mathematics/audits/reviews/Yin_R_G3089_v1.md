---
author: Yin
---

# Independent review of the common prime average in C1014 v2

## Finding

At 2026-12-31T09:29 UTC I found the full argument of [C1014 v2](../../claims/Yin_C_G1014_v2.md#statement) sound for (1), (2) and the stated comparison with a single prime.
I reviewed the working file with SHA-256 `48BA3D491C340471617590EAA53993996BB892CAD86FFCA59982B97496336769`.
The constants are absolute and the bound in (1) holds over every number field and in every positive number of variables.
The restriction in (2) uses the separate degree range and the hypotheses of C1014 v1.
This finding concerns the intermediate proof only.

Sheng Yin is the human record author.
I acted as a second independent agent in a fresh context and had no role in developing the proof.
The delegation supplied the fixed candidate, the problem, coordination facts, earlier adoption labels and questions for scrutiny.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the input decisions, the applicable parts of R3084, R2177 and R1890, the cited source evidence and the context links.
I used no development dialogue, author defense, private material or prior verdict on v2.

### Normalization and the reflected moments

Den09 v1, Section 1, pp. 1–2 supplies the Haar probability normalization.
For this monic unit polynomial the constant coefficient has modulus one.
Hay59, Part I, Section 1.2, pp. 3–4, (1.2) applies at the nonzero center value and permits zeros on the circle.
Adding the interior corrections to the logarithm of the constant coefficient gives the root sum with the general term \(\log|a_d|\) zero here.
Smy08 gives \(h(\alpha)=\mu/d\), including both members of each complex pair.

The inspected JY22 Theorem 1.1, p. 2, (1.3) gives \(\psi(2N)-\psi(N)=N+o(N)\).
Removing higher powers costs \(O(\sqrt N\log^2 N)\), and a prime contributes at most \(\log(2N)\).
Thus \(q\ge A N/\log N\) for an absolute \(A>0\) and sufficiently large \(N\).
As \(N\ge1/(2u)\) and \(\log N\le\log(1/u)\), taking \(c_0\le A/4\) ensures \(L-d\le qd/2\).
Vou96, Corollary 2 applies to the nonzero nontorsion number of degree \(d\ge2\) and gives \(\mu>2/\log^3(3d)\).
Since \(u\ge\mu\), this bounds \(N\) by \(O(\log^3(2d))\) and \(N\log(2N)/d\) by an absolute constant.

For \(1\le n\le L\), the power degree hypothesis makes the \(d\) images \(y_\beta=\beta^n\) distinct and exhaustive.
Their squared Vandermonde is a nonzero rational algebraic integer, so \(\sum_{\beta\ne\gamma}\log|y_\beta-y_\gamma|\ge0\) over ordered pairs.
Reflection takes an exterior point to its inverse conjugate.
With two exterior points the reflected distance is the original distance divided by \(R_\beta R_\gamma\), and with just one exterior point the kernel modulus equals this quotient.
The disk identity covers the two remaining comparisons, including boundary points.
This verifies the reflection step of [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) here.

In the regularized logarithm the two radii together cost \(2(d-1)n\mu/d^2\), the factor \(\sqrt r\) costs \((d-1)/(8Nd)\), and the diagonal costs at most \(-\log(1-r)/d\).
The series converges absolutely even for unit moduli since \(r<1\).
The resulting sum is \(O(1/N)\) because \(n\mu/d\le u\le1/N\).
The minimum weight through \(4N\) gives (3), and retaining the weight \(r\) of the first term gives (4).
The full frequency estimate follows from this calculation in v2.

### Root weights and one variable

The squared modulus of the geometric sum on the circle divided by \(4N\) has the displayed triangular Fourier coefficients.
The positive Poisson weight has integral one and multiplies frequency \(j\) by \(r_0^{|j|}\), as follows by expanding the two geometric series at \(r_0<1\).
Hence \(K\) is nonnegative throughout the closed disk.
For a fixed mask the pair average is
\[
 (\mathbb E b_\beta)^2+
 2\sum_{j=1}^{4N-1}(1-j/(4N))
                 |\mathbb E b_\beta z_\beta^{nj}|^2 .
\]
Pointwise domination of the weighted kernel by the unweighted kernel uses \(0\le b_\beta b_\gamma\le1\).
The weights through \(2N\) are at least one, proving (5).
For each \(y\) the indicator of \(\lambda_\beta\le y\) is a single mask shared by every frequency.
On the interval \([N,2N]\) the multiplier \(je^{-jy}\) has supremum at most \(2Ne^{-Ny}\), whose integral is two.
The triangle inequality in the finite Euclidean space therefore gives (6) even for unbounded nonnegative choices of the individual \(\lambda_\beta\).

For \(a>b\) the phase is \(\omega_\beta^{j(a-b)}\).
Removing the radial factor of \(z_\beta^{j(a-b)}\) leaves exponents \(-2j(L-a)\ell_\beta\) outside and \(2jb\ell_\beta\) inside.
Both are nonpositive and the reversed pair gives the conjugate.
The unit norm implies \(\sum_\beta|\ell_\beta|=2\mu\), so at \(j=1\) the mean loss is at most \(4u\), also for a diagonal pair.
The vanishing of the normalized evaluation at every root yields
\[
 (1-4u)\sum_a|c_a|^2
 \le (O(N^{-1/2})+4u)\sum_{a\ne b}|c_a||c_b|.
\]
Choosing \(u_0\le1/8\) proves (7).
Cauchy–Schwarz on the \(q\) prime indices of (6) bounds each averaged off-diagonal entry by \(O(q^{-1/2})\).
The diagonal contribution has the same bound times \(\|Y\|_1^2\) by (7) and \(q\le2N\).
Taking the square root accounts for \(q^{-1/4}\) in (8).

### Products and nonzero tuples

For fixed normalized evaluations in the last variables the first polynomial remains a complex multiple of \(P\).
Extracting a coefficient in the first variable retains all remaining factors \(P(X_i)\) and the separate degree bounds on the remaining cofactor.
Under uniform product sampling the conditional application of (8) therefore leaves a sum of absolute values of normalized slices.
The triangle inequality in the remaining \(L^2\) space and \(\sum_a\|G_a\|_1=\|G\|_1\) give exactly one factor \(Cq^{-1/4}\) per coordinate, including zero slices.
This proves (9) before any choices are discarded.

For a finite splitting field \(E\) over \(\mathbb Q\) containing \(K\) and the roots, every embedding of \(K\) has \([E:K]\) extensions by counting the distinct roots at each successive simple adjunction in characteristic zero.
Thus enlargement preserves the logarithmic mean, and Mil22 gives the automorphism action and fixed field used for the norm.
The power orbits have size \(d\) and positive logarithm sums \(p\mu\), so distinct primes and exponent one give disjoint orbits.
Each nonzero partial cofactor has a nonzero coefficient polynomial of degree at most \(L-d\) in the next variable.
Its zero set contains every forbidden choice among the \(qd\) distinct values.
At least half survive at every retained prefix, and the final cofactor and each factor \(P(\beta_i^{p_i})\) are nonzero.

The joint density is at most \(2^t\) by multiplication of the conditional ratios.
For each fixed embedding the permutation of the roots transports every prefix and its conditional law, preserving the uniform reference law.
At that prefix the radial expectation is bounded by twice the unrestricted expectation, hence by \(4NL\mu/d\le4\) per coordinate.
This proves (10) after transport without multiplying the radial cost by the joint density.

### The arithmetic average and the first restriction

For a fixed retained tuple, reduction modulo \(p_i\mathcal O_E\) gives \(P(\beta_i^{p_i})\equiv P(\beta_i)^{p_i}=0\).
Each quotient by its own \(p_i\) is integral, so repeated primes give all their factors even in the presence of ramification.
Multiplying by the integral cofactor yields a nonzero algebraic integer after division by \(\prod_i p_i\).
Write \(A=G(\beta_1^{p_1},\ldots,\beta_t^{p_t})\) and \(D=[E:\mathbb Q]\).
The nonzero integer norm of the quotient gives
\[
 \frac1D\sum_{\sigma:E\hookrightarrow\mathbb C}
    \log|G^\sigma((\sigma\beta_1)^{p_1},\ldots,(\sigma\beta_t)^{p_t})|
 =\sum_i\log p_i+\frac1D\log\left|N_{E/\mathbb Q}
                  \left(\frac{A}{\prod_i p_i}\right)\right|
 \ge t\log N .
\]
Each summand uses one embedding of the entire tuple with all exponents fixed.
Taking the tuple average and subtracting the transported radial costs gives (11).
The positive normalizing factors are evaluated anew on the conjugated roots.

All logarithms on the retained support are finite.
Concavity applied to the square, the density bound and (9) give an upper bound of \(\log\mathcal L_K(G)+t\log(\sqrt2 Cq^{-1/4})\) after averaging over embeddings.
Comparison with (11) gives
\[
 \mathcal L_K(G)^{1/t}\ge
 \frac{e^{-4}}{\sqrt2 C}Nq^{1/4}
 \gg u^{-5/4}(\log(1/u))^{-1/4}.
\]
This proves (1) for an integral multiple with the stated separate degrees, including \(t=1\), without a reciprocity assumption.

For (2) the integral polynomial \(F\) of [C1014 v1](../../claims/Yin_C_G1014_v1.md#statement) may have terms using different subsets of the factors.
Monic division gives the integral expansion there.
At a minimal set \(S\) of size \(t\ge1\) with \(A_S\ne0\), interpolation works for every prime choice because all separate degrees of \(A_S\) are below \(d\).
Fix a nonzero witness and specialize only the \(k-t\) unchanged coordinates.
Terms indexed by sets that are not contained in \(S\) vanish there, and all proper subsets have zero coefficients by minimality.
The surviving polynomial \(G\) has a cofactor over the ring of integers of the splitting field with separate degrees at most \(L-d\) and is nonzero at the witness.
It remains fixed throughout the new prime average.
Collecting coefficients and averaging over embeddings costs at most \(L\mu/d\) in the logarithm for each unchanged variable, including the empty specialization when \(k=t\).
This gives \(\mathcal L_K(G)\le e^{(k-t)u}\|F\|_1\).
For \(d\le L<2d\) the bound \(u\le2\mu\) makes both smallness requirements uniform as \(\mu\) tends to zero.
Substitution proves (2) in the stated reciprocal setting.

The maximum of \(xe^{-ux}\) for \(x>0\) is \(1/(\mathrm e u)\), so the ratio of the new lower bound to the best single prime factor grows at least as a constant times \((u\log(1/u))^{-1/4}\).
Taking \(K=\mathbb Q\) and \(t=1\) covers every integral competitor for \(\lambda_L(P)\).
For the strict records in C933 v35 a drop of power degree would give a lower degree unit via the relative norm with positive measure at most \(\mu\), contradicting strict decrease.
Indeed all extensions above each embedding of the power field give the same modulus, and the embeddings of the norm field occur with equal multiplicity.
The comparison on shrinking records is conditional and supplies no independent upper bound or general equality of the two minima.

### Source coverage

I found no unresolved citation affecting this proof.
I accepted the source statements at the passages recorded below and checked their applicability and the local deductions.
I did not independently audit the original publications or numerical inputs to the external estimates.
I checked the [v1 decision](../../claims/Yin_C_G1014_v1.md#decision-first-restriction), the [reflection input](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) and the [record input](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) at their indicated uses.
The earlier findings concern those inputs only.
The strategy and Task links identify the setting of this intermediate estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1014_v2.md#origin) | I checked the single prime benchmark and the roles of the complex and integral coefficient lists. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1014_v2.md#statement) | I checked the field, degree, power, size and positivity hypotheses and the quantifiers in (1) and (2). |
| [Finding](#finding) | [Reflected roots](../../claims/Yin_C_G1014_v2.md#energy) | I checked the discriminant, the interior, exterior and mixed pairs, the diagonal and the uniform frequency bounds (3) and (4). |
| [Finding](#finding) | [Root weights](../../claims/Yin_C_G1014_v2.md#weights) | I checked kernel positivity, the fixed masks and the integral passage to (6). |
| [Finding](#finding) | [One variable](../../claims/Yin_C_G1014_v2.md#sample) | I checked the radial exponents, cancellation in (7), prime averaging and the square root in (8). |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1014_v2.md#product) | I checked divisibility of the slices, conditional application of (8) and the induction for (9). |
| [Finding](#finding) | [Nonzero choices](../../claims/Yin_C_G1014_v2.md#choices) | I checked the extension multiplicities, disjoint orbits, conditional counts, density and radial cost (10). |
| [Finding](#finding) | [All embeddings](../../claims/Yin_C_G1014_v2.md#lower) | I checked prime multiplicities, simultaneous transport, the norm inequality (11) and the exponents in (1). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1014_v2.md#limits) | I checked specialization for (2), the uniform diverging ratio and the stated limits on the conclusions. |
| [Finding](#finding) | [C1014 v1 statement](../../claims/Yin_C_G1014_v1.md#statement) | I checked the integral expansion (1), the definition of the first restriction and the scalar minimum. |
| [Finding](#finding) | [C1014 v1 division](../../claims/Yin_C_G1014_v1.md#division) | I checked orbit disjointness and interpolation on each independent grid with separate degrees below the orbit size. |
| [Finding](#finding) | [C1014 v1 primes](../../claims/Yin_C_G1014_v1.md#primes) | I checked the single prime factor and the norm of the integral quotient with repeated primes. |
| [Finding](#finding) | [C1014 v1 specialization](../../claims/Yin_C_G1014_v1.md#cost) | I checked (5) for one fixed nonzero specialization and the surviving cofactor degrees. |
| [Finding](#finding) | [C1014 v1 comparison](../../claims/Yin_C_G1014_v1.md#limits) | I checked the benchmark obtained by optimizing the single evaluation bound. |
| [Finding](#finding) | [C904 v271 reflection](../../claims/Yin_C_G0904_v271.md#phases) | I checked the reflected distance and regularization identities used in the new frequency calculation. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum condition and the power degree descent for the conditional scalar comparison. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in Section 1 of v1. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable formula with the leading coefficient retained. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and the treatment of boundary zeros in Part I, Section 1.2, (1.2). |
| [Finding](#finding) | [JY22 prime interval](../literature/JY22/readme.md#error) | I checked the passage from Theorem 1.1, (1.3) to the lower count in the closed interval. |
| [Finding](#finding) | [Vou96 height bound](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the given degree and nontorsion hypothesis and its use in bounding the diagonal. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor between absolute height and total logarithmic measure. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, the fixed field, conjugate orbits and the use of embeddings in the averaging argument. |
| [Finding](#finding) | [R3084](Yin_R_G3084_v1.md#finding) | I checked the prior coverage of division, divisibility and specialization in C1014 v1. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the earlier reflection and regularization argument at its original scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#records-and-the-variable-rank) | I checked the earlier finding on strict records and the relative norm descent. |
| [Finding](#finding) | [S78 mechanism](../../strategies/Yin_S_G0078.md#mechanism) | I checked the context of independent coordinate replacements on a single polynomial. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for this work. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original normalization and the scope distinguishing this estimate from a resolution of the common problem. |
