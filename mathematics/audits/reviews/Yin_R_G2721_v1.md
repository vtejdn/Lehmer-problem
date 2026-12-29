---
author: Yin
---

# Independent review of the cluster criterion for recurrence volumes

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:12 UTC I completed an independent review for Yin of all five mathematical sections of [C986 v3](../../claims/Yin_C_G0986_v3.md#criterion), SHA-256 `12304DBAD592FDBED97AF713EAE5397774294880C6924F14D9155F4728C87AB4`.
I worked in a separate agent context and took no part in developing the proof.
I formed and reported my initial findings from the fixed text and the relevant mathematical passages of its inputs before consulting their decisions, earlier findings, source records or the strategy comparison.
I found both finite bounds, the equivalence on each sequence with bounded total logarithmic measure, the counting implication and the close-pair test valid.
All direct Claim inputs have accepted decisions covering the uses below.

## The lower estimate

The first \(d\) evaluation columns have nonzero determinant because the actual roots are distinct.
The \(n-d\) coefficient columns of \(X^jP\) in the projection proof of C933 v180 span the kernel of evaluation by monicity and dimension.
The determinant of the matrix formed by the first \(d\) coordinate columns and these shifts is one.
Projecting the coordinate columns perpendicular to the shifts therefore gives the stated discriminant factor, even at \(n=d\) with empty shift determinant one.
This finite argument imposes no disk restriction.
Integrating \(|P|^2\) times the squared modulus of an arbitrary multiplier of degree below \(n-d\) compares the shift Gram forms, since the radial scalar factors multiply to one.
Both forms are positive definite, so conjugation by the inverse square root of the smaller form gives the determinant inequality.

For distinct projections the product of \(\sqrt{|\alpha_i\alpha_j|}\) over all pairs is one, with each modulus raised to \((d-1)/2\).
Thus after normalization each factor of the square root of the discriminant ratio is at least one.
The rotation polynomial has mean square at least two by its end coefficients, so a strict choice exists even for repeated projections.
At \(h\ge2d\) the unused predecessor of a run blocks every assigned path from crossing it, giving disjoint half-open arcs with the required labels.
In C917 v80 (8) the cyclic order makes the cross-run factors at least one, and the within-run chord bound uses \(q-p\le d\le h/2\).
Multiplication by the discriminant ratio to the power \(1/2\) replaces every within-run projected distance by \(\rho_{ij}\) before taking limits.
Small perturbations within the original cells at fixed radii preserve the strict choice and each assignment by induction.
The two sides of (3) are now continuous and positive at the original list, with no division by a vanishing projected gap.
Singletons cost at most \(5d\) in the logarithm, and the negative parts in the other runs together with five times their squared sizes cost at most \(5dB_H\).

## The upper estimate

For any admissible groups, divided differences of the original rows have triangular determinant of absolute value \(\prod_{i<j}|\alpha_i-\alpha_j|^{-1}\) over the grouped pairs.
The formal series \(w^j/\prod_{p=1}^{j+1}(1-x_pw)\) gives \(\binom aj\) terms of degree \(a-j\) in column \(a\ge j\), also for complex nodes off the circle.
Ordering by modulus bounds every such term by \(\max(1,|x_{j+1}|)^{n-1}\), charging each exterior node once even at ties.
The product of the row norms bounds the volume, and \(\sum_{p<q}\log(r/(q-p))\le r^2\) gives the factorial estimate for every \(r\le d\le n\).
These checks include \(K=1\), ungrouped rows and the empty family.

For \(u=|\lambda_i-\lambda_j|\) the two contributions to \(\rho_{ij}\) are bounded by \(2\pi r/h\) and \(u e^{u/2}\).
Factoring \(2\pi e^{u/2}\) out of the resulting bound on \(h\rho_{ij}/r\) leaves a factor at most \(1+hu/(2\pi r)\).
Each \(\lambda_i/2\) occurs at most \(d-1\) times in the normalization of pair distances, giving an upper cost of \(d\mu/2\) after dropping negative terms.
Within each group \(\sum_{i<j}u\le(r-1)\sum_i|\lambda_i|\), and the disjoint labels have total absolute logarithm at most \(2\mu\).
Using \((r-1)/r\le1\), the radial cost including the original row norms and the normalization of pair distances is at most
\[
 \bigl(n-1+d/2+d+h/\pi\bigr)\mu\le d(K+2+H)\mu.
\]
The constant \(\log(2\pi K/H)\le-8\) leaves \(r^2-8\binom r2\le-r^2\), with equality at \(r=2\).
The remaining negative logarithms give the full pair term of (1), and the finite maximum can be taken after this bound.

## Quantifiers, counting and close pairs

For fixed \(H\) the lower bound forces \(B_H\to\infty\) if \(F_{Hd}\to-\infty\).
For fixed \(K\) one sufficiently large fixed \(H\) works in the other direction because \(\mu\) is bounded.
Successive tail cutoffs can enforce both \(d\ge j^2\) and \(F_{jd}\le-j\) for each \(j\), independently of \(c\) and \(R\).
For an integral polynomial the initial identity columns of the remainder matrix parametrize all integral solutions by their first \(d\) entries.
Evaluation multiplies the squared covolume by \(\delta^d\), so the cube volume divided by the covolume is exactly \(\exp(d(\log R-F_n))\).
Averaging over a fundamental cell and subtracting one point keeps the full number of differences and bounds their squared lengths by \(R^2dn/\delta\).
The chosen windows therefore work for every fixed \(c,R>0\), with the eventual cutoff allowed to depend on them.

In the random grid all labels in a cell go to the same run because any skipped points remain occupied.
Merging cell counts into runs gives \(\sum a_j^2\le d(1+B_H)\).
For \(\rho_{ij}<1/h\), the shorter angular distance in turns satisfies \(v\le\rho_{ij}/4\), so a uniformly rotated grid separates the labels with probability \(hv\le1/4\), including probability zero at coincidence.
For almost every rotation a single admissible family bounds all the same-cell contributions simultaneously.
Linearity of expectation gives the factor \(4/3\).
For \(\rho_{ij}<1/d\) the cyclic cell distance is at most \(H/4+1\), so the stated larger set of shifts covers every pair and any repeated shifts only enlarge the bound.
Changing thresholds costs at most \(\log H\) per such pair.
Conversely the cover by \(\lceil r/H\rceil\) arcs of length \(1/d\) for \(H>2M\) gives \(r\le2M<H\), whence the pair terms are bounded by those of \(L_d\) and \(\sum r^2\le2Md\).
These comparisons of \(B_H\) and \(L_d\) need no measure bound.
Their equivalence to volume collapse under bounded occupancy retains the bounded \(\mu\) hypothesis.

## Comparisons and sources

The two Salem examples have respectively \(\delta\asymp d\) and \(\delta/d\to\theta^2>0\), excluding collapse at \(K=1\).
In the cyclotomic construction \(b=\varphi(n)/2\) fibers give at most \(b\) exterior roots of modulus at most five and at least \(b/3\) of modulus at least \((3+\sqrt5)/2\).
Thus \(\mu\asymp b\) despite the growing discriminant loss and the unique maximal conjugate that preserves degree under powers.
The neutral-phase result bounds a fraction of small conditional eigenvalues and permits arbitrarily close pairs inside bounded groups.
It supplies no bound on the logarithm of a single separation in (1).
I used the accepted comparisons at the scopes of [R2719](Yin_R_G2719_v1.md#finding), [R562 v288](Yin_R_G0562_v288.md#salem-logarithmic-discriminant-deficit), [R562 v1697](Yin_R_G0562_v1697.md#finding) and [R562 v865](Yin_R_G0562_v865.md#finding).

I matched the finite identities to [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding), [R2305](Yin_R_G2305_v1.md#finding) and [R2306](Yin_R_G2306_v1.md#finding), checking the extensions to the actual complex nodes directly.
The Vandermonde, Ptolemy, monomial and Hadamard attributions checked in [R1613](Yin_R_G1613_v1.md#finding) apply to the square minor, cyclic order, formal series and positive definite row Gram matrix used here.
The [Fukshansky reference](../literature/Fuk19/readme.md#edition) identifies the cell and difference arguments, with the full averaging calculation supplied locally.
I found no unresolved source issue for these uses.
I used the recorded source inspections without a new examination of original articles or a full audit of the earlier arithmetic and covariance proofs.
This review of an intermediate result establishes neither the existence of the proposed irreducible family nor the general strict-record upper bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0986_v3.md#criterion) | All hypotheses, normalizations, inequalities, both sequence implications and common windows for the integer count. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0986_v3.md#lower) | Finite determinant, projection, discriminant ratio, grid and limiting argument including repeated projections. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0986_v3.md#upper) | Ordered complex nodes, row volumes, radial charges, signs and constants for all groups. |
| [Finding](#finding) | [Pair test](../../claims/Yin_C_G0986_v3.md#pairs) | Random rotations, threshold change and converse with a uniform occupancy bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0986_v3.md#limits) | All family and spectral comparisons and the two open questions. |
| [Finding](#finding) | [Recurrence count](../../claims/Yin_C_G0986_v1.md#count) | Integral solution lattice, translated cube, discriminant radius and scope of the strict-record test. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | All distinct roots, first exponent zero and absolute polynomial discriminant at every finite length. |
| [Finding](#finding) | [Arc convention](../../claims/Yin_C_G0917_v80.md#occupancy) | Disjoint half-open arcs with a required count, adapted to labels and omission of singletons. |
| [Finding](#finding) | [Finite projection](../../claims/Yin_C_G0933_v180.md#series) | Orthogonal complement and shift determinant before the infinite series. |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0933_v181.md#radii) | Scalar cancellation and pointwise domination of the projected weight. |
| [Finding](#finding) | [Strict rotation](../../claims/Yin_C_G0933_v181.md#grid) | Mean square, forward assignment, runs and arcs. |
| [Finding](#finding) | [Grid estimate](../../claims/Yin_C_G0917_v80.md#grid) | Distinct circle nodes at length at least twice their count, including (7) and (8). |
| [Finding](#finding) | [Coincidences](../../claims/Yin_C_G0933_v181.md#repeats) | Open cells and preservation of each run under perturbation. |
| [Finding](#finding) | [Row operation](../../claims/Yin_C_G0917_v80.md#differences) | Triangular determinant and formal monomial calculation on distinct nodes. |
| [Finding](#finding) | [Recursion](../../claims/Yin_C_G0917_v80.md#divided-differences) | Original rows and order zero. |
| [Finding](#finding) | [Factorial bound](../../claims/Yin_C_G0933_v181.md#rows) | Product of binomial coefficients down to length equal to degree. |
| [Finding](#finding) | [Salem example](../../claims/Yin_C_G0986_v1.md#salem) | Derivative estimates giving a root discriminant of order the degree. |
| [Finding](#finding) | [Sub-plastic family](../../claims/Yin_C_G0345_v288.md#statement) | Positive limit for the normalized polynomial root discriminant. |
| [Finding](#finding) | [Trace fibers](../../claims/Yin_C_G0904_v64.md#family) | Full degree of powers and upper and lower bounds on total logarithmic measure. |
| [Finding](#finding) | [Trace discriminant loss](../../claims/Yin_C_G0904_v64.md#discriminant) | Divergence of the logarithmic loss as the prime cutoff grows. |
| [Finding](#finding) | [Neutral phases](../../claims/Yin_C_G0345_v725.md#statement) | Conditional eigenvalue fractions and arbitrary gaps within bounded clusters. |
| [Finding](#finding) | [Counting question](../../strategies/Yin_S_G0062.md#count) | Comparison only with the intended count, window and discriminant normalization. |
| [Finding](#finding) | [Cell argument](../../claims/Yin_C_G0917_v156.md#fiber) | Averaging and retaining distinct differences from one fixed point. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Attribution for the two proofs in Section 1.3, pages 10–11. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum with natural logarithms and unit-circle zeros allowed. |
