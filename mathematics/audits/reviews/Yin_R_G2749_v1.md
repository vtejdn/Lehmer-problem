---
author: Yin
---

# Independent review of the weighted pressure inequality in C986 v30

<a id="finding"></a>

## Conclusion and scope

At 2026-12-29T20:37 UTC I found no mathematical gap in [C986 v30](../../claims/Yin_C_G0986_v30.md#statement), including (1)–(15) and the irreducible specialization.
The candidate had 308 lines and 16,315 bytes with SHA-256 B163A005AB96EA7FE6E7F27DD3B17235B3AEDE5A656B65DC27DEDE0C401C9280.
Sheng Yin is the human record author.
I worked in a separate isolated Codex context with no role in developing or repairing the proof.
I received the fixed candidate, assignment and startup facts and reported my first findings from the candidate before reading the cited mathematics, source records, assessments or prior reviews.
I used no development discussions, drafts, strategy documents or author defenses.
This review covers the whole intermediate argument and its direct interfaces.
It gives no Task verdict, periodic analogue or construction of a numerator of small cost.

## Pressure and the choice of weight

The integral in C933 v90 is \(e^{-nt}Z_n(t)\).
Concatenating two words of zero residue preserves that residue, so the negative logarithm of the zero-residue probability is subadditive.
This gives the supremum formula for \(p_T\) with the claimed sign.
The fixed-input bounds give \(p_T(c)\ge0\) and \(t-p_T(t)\le\mu\) even when (1) involves an infinite integral.
Only the elementary part of v90 is used at each fixed \(T\).
The small-measure limit comes from C933 v136 for arbitrary monic polynomials, with no bound on the number of exterior roots.
Setting \(c=t=\mu\) cancels the two linear terms and gives (2).
If \(B=o(\mu)\), division by \(\mu\) forces the nonnegative exponential to tend to zero along every such sequence, which gives (3).

Since \(F\ne0\), \(y\) is finite and positive almost everywhere and \(\log y\) has only integrable logarithmic singularities.
The positive part defining \(B_r\) is Lipschitz in \(\log r\), decreases to zero in integral by domination for \(r\ge1\) and has integral at least \(\int\log y\,d\nu-\log r\).
Thus every finite positive budget is attained.
The derivative \(y-r/u\) gives the minimizer in (4), including the endpoint at \(u=1\).
At equal budgets \(E_r\le E\), so the exponential for the clipped energy bounds the original exponential from above.
For zero budget \(w=1\) almost everywhere and one can send \(r\) to infinity in this same bound.

## Grid and separation

Common returns of all roots on the circle arbitrarily close to one give the required unbounded lengths, using multiples in the exact return case.
With no roots on the circle every length is available.
The chord bound for the nearest point and the spacing for subsequent points give distance at least a constant times \(k/N\) at rank \(k\) from a pole.
Multiplicity only multiplies the logarithmic loss by a fixed constant.
Summation through \(O(N\delta+1)\) terms gives the stated vanishing tail after first taking \(N\) large and then \(\delta\) small.
The clipped energy extends continuously and the grid avoids all poles, with the full multiplier bounded by \(O_{T,F}(N^d)\).

The Laurent shift of \(F\) preserves the modulus and coprimality.
The antiperiodic eigenvectors are orthonormal with constant entry modulus \(N^{-1/2}\), which gives the row norms and the diagonal covariance formula.
With \(q_j\) placed at \(-j\), a term \(X^{-i}\) in \(F\) moves it to \(i-j\).
The resulting support lies in \([1-m,g-1]\), precisely the range available for the internal equations on \(J\).
There is no wrap, and integrality of their right sides gives the modular recurrence from the first \(d\) entries.

The first \(d\) observation rows form the identity, so the ellipsoid projects injectively.
For two intersecting translates the difference of the offsets supplies a homogeneous solution bounded by \(1/8\) in each coordinate.
Equal end records give real differences strictly below \(1/2\) in modulus there.
Subtracting the homogeneous solution therefore leaves zeros at both ends of the integer list.
This proves the Laurent identity also outside the internal equations.
Coprimality gives Laurent divisibility, the nonzero constant term removes monomial denominators and monic division gives equality of the integer residues.
This argument works for any representatives, even if the point depends on more than the residue.

The shifted rows of \(T\) have a unit triangular minor at the leading ends, and the observation columns parametrize every integral solution by its initial entries.
Unimodular completion therefore gives equality of the two complementary volumes.
At the \(j\)-th linear factor the full product of singular values divided by the lower bound for the smallest \(j-1\) gives a loss at most \(N^{j-1/2}\) after extracting the Mahler factor.
Summing the exponents gives \(d^2/2\) even with repetitions.
This supplies the volume lower bound for \(V\) with \(T\) fixed.
At opposite offsets the loss in the mean cosine sum is at most \(2\pi^2/256\).
Convexity, disjointness and the nonnegative Fourier coefficients after removing the phases give (6) uniformly in \(o\).
The bound survives averaging over representatives on finite sets and then exhausting the residues.

## Observation and density comparison

Squaring the characteristic function of the independent Poisson differences and integrating the integer characters gives \(e^{-mt}Z_m(t)\).
Recording the ends as well only decreases the collision probability.
The unused coordinates of \(q\) have zero variance, so restricting a row can only decrease its squared norm and \(\operatorname{Cov}q\le(t/2)I\).
All multipliers used on real lists have conjugation symmetry.
The residual after observation has independent contributions from the word and the Gaussian.
Their exponents in the cosine bound combine by \(w^2y+w(1-w)y=wy=\min(y,r)\), leaving the additional loss \(2\pi^2\epsilon\) in (8).

Positive \(\epsilon\) keeps both covariance matrices invertible even at zeros of \(U\).
The expected quadratic terms in \(\log(\phi_b(G)/\phi_a(O))\) sum to at most zero because \(\operatorname{Cov}O\le a(S)\).
The log determinant term is half the sum over all grid points, counting conjugate pairs with their full real dimension.
The identity \(b-wa=(1-w)\epsilon\) gives (9).
The word has finite entropy by comparison with the full Poisson outcomes, and the polynomial norm bound gives \(\mathbb E[-\log\omega(z)]=O_{T,F,t}(\log N)\) by concavity.

In (10) the conditional Gaussian density cancels before applying the packing bound.
Tonelli applies to the nonnegative measurable integrand on the countable word space times real Euclidean space.
For fixed \(o,z\) the resulting probabilities within each occurring residue sum to one after division by \(\pi_{R,z}\).
The remaining reference density and record weights have unit mass.
Taking expected logarithms is justified by the entropy, moment and quadratic bounds above.
Convexity gives \(\mathbb E[-\log\pi_{R,z}]\ge-\log\sum\pi_{R,z}^2\), so moving this term to the right costs \(-mt+\log Z_m(t)\).
Since \(m/N\to1\), both pressure limits apply at fixed input before sending \(\epsilon\) to zero.
No error estimate depending on \(T,F,r,t,c\) has to be uniform in a sequence of shrinking measures.

## Consequences and comparison

For \(r=K^2/\mu\) the integral in (11) before division by \(\mu\) is exactly \(B_r/2\), and \(\mu E_r\le K^2\).
In (12) a bounded subsequence would give \(B=O(\xi/\mu)=o(\mu)\) and \(\mu E\le\mu B/\xi=O(1)\).
The logarithmic increment is legitimate even with circle zeros because both logarithms are integrable and their difference is \(\log(1+\xi y)\) almost everywhere.

The kernel in C986 v29 uses complex cofactors and accepts Laurent inputs, so \(W=(A/T)F\) gives the required identity off the finite zero set of \(A\).
The projected evaluation vector gives \(k_{A,L}\le1\).
In the orthonormal basis obtained by projecting successive shifts, the product of the residual norms \(a_j\) is \(V_u\).
Projection of the polynomial vector onto its direction at zero gives \(|p|^2\le k_{A,L}\) and
\[
 |p(0)|^2=\frac{e^{2m(A)}}L\sum_{j=1}^u a_j^{-2}
          \ge \frac uL e^{2m(A)}V_u^{-2/u}.
\]
Thus the weight is positive almost everywhere and its negative log integral is bounded by \(-2\log|p(0)|\) by the root formula.
The linear factor estimate yields (13) with no coefficient restriction.
In (14), \(h^2\log L=o(\mu L)\) implies \(h/L=o(\mu)\) since \(h\ge1\) and \(L\ge2\), so both terms bounding the budget are \(o(\mu)\).

For squarefree \(T\), evaluation is invertible and its determinant has modulus \(\delta^{d/2}\).
The product of the evaluated row norms is at most \(L^{d/2}e^{(L-1)\mu}\).
This proves the required extension of the argument of C986 v2 directly, without its irreducibility or reciprocity assumptions.
Subtracting \(2(L-d)\mu\) leaves at most \(2(d-1)\mu+d\log^+(L/\delta)\).
The hypothesis of (15) gives \(d/L=o(\mu)\) and \(d\log^+(L/\delta)=o(\mu L)\), so (13) gives \(B=o(\mu)\).
For irreducible \(T\), positivity of \(\mu\) and the unit constant term exclude torsion, zero and degree one.
Voutier's Corollary 2 gives \(\mu>2/\log^3(3d)\), so \(d\to\infty\).
For \(L\le d^2\) the proposed condition suffices by \(\delta\ge1\), and for \(L>d^2\) the ratio in (15) is \(O(\log^4(2d)/d)\).
The real form in C933 v167 agrees with the kernel normalization, and for this irreducible denominator coprimality is equivalent to exclusion of multiples.
Its earlier line threshold \(d\log^3(3d)\mu^{-2-\eta}\) exceeds \(d\log(2d)/\mu\) by a factor tending to infinity.
The comparison with C986 v28 concerns its positive shrinking denominator regime only.

## Evidence and limits

I checked the selected proved decisions and the relevant prior bindings for C933 v136 and C986 v28 and v29.
The candidate bodies before their assessment histories match the recorded hashes in R2152 and R2153, R2746 and R2747 respectively.
I used the accepted pressure theorem at its stated scope and checked the elementary estimates, volume identities and projection bounds needed here.
I did not re-audit the full pressure proof, the unrelated conclusions of the earlier Claims or their transitive dependencies.
The older Gaussian comparison and real translation are precedents for the method.
Equations (6)–(10) have their own derivation here.

I found no unresolved direct source issue.
I used the recorded source inspections at statement scope without a fresh audit of the originals or their proofs.
Deninger's total measure and root formula suffice without using the disputed height sentence.
Tao's Theorem 1.7.15 suffices without the duplicated integration order in Theorem 1.7.21.
The height bound uses the degree of the individual root and the total logarithmic measure of its minimal polynomial.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v30 statement](../../claims/Yin_C_G0986_v30.md#statement) | All input hypotheses, natural logarithms, pressure, arbitrary weights, (1)–(3) and varying sequences. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0986_v30.md#threshold) | Attainment, pointwise minimum in (4), zero and infinite budgets and infinite energy. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0986_v30.md#grid) | Common returns, poles of every multiplicity, (5), antiperiodic multipliers, indexing and modular recurrence. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0986_v30.md#packing) | Representatives, end records, Laurent divisibility, volume, phases and averaging in (6). |
| [Finding](#finding) | [Observation](../../claims/Yin_C_G0986_v30.md#observation) | Poisson collision, real covariances, row norms, determinant and signs in (7)–(9). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0986_v30.md#density) | Reference weights, integrability, conditional cancellation in (10), entropy and successive limits. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_G0986_v30.md#regularization) | Fixed positive level, all positive regularizers of the stated order, (11)–(12) and the log increment. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0986_v30.md#length) | Complex factors, (13)–(15), squarefree evaluation, irreducible length and comparison on the line. |
| [Finding](#finding) | [C933 v90 normalization](../../claims/Yin_C_G0933_v90.md#statement) | Exponential cost and fixed exterior count in the earlier transition theorem. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Fixed-input concatenation, infimum, ellipsoid and normalization to a supremum. |
| [Finding](#finding) | [C933 v111 energy](../../claims/Yin_C_G0933_v111.md#statement) | Comparison with full squared energy off the circle for an irreducible denominator. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | Positive shrinking total measure for all monic integer inputs, including repeated roots. |
| [Finding](#finding) | [C933 v136 comparison](../../claims/Yin_C_G0933_v136.md#comparison) | Method of normalized density comparison and product integration only. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-input limits and unrestricted sequence conclusion in (1). |
| [Finding](#finding) | [Pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Adoption of the pressure theorem and its independent reviews. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Candidate identity, unrestricted theorem and fixed-input limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of the same pressure statement and limits. |
| [Finding](#finding) | [C933 v167 line test](../../claims/Yin_C_G0933_v167.md#statement) | Real quadratic form, nondivisibility and former sufficient lengths in (1)–(2) only. |
| [Finding](#finding) | [C986 v1 setting](../../claims/Yin_C_G0986_v1.md#count) | Original recurrence and discriminant conventions for the comparison with v2. |
| [Finding](#finding) | [C986 v2 growth](../../claims/Yin_C_G0986_v2.md#growth) | Evaluation estimate in (1) and the extent of its original hypotheses. |
| [Finding](#finding) | [C986 v17 completion](../../claims/Yin_C_G0986_v17.md#finite) | Unimodular completion for complementary volumes only. |
| [Finding](#finding) | [C986 v28 statement](../../claims/Yin_C_G0986_v28.md#statement) | Comparison with the two lengths in (1) for the positive measure conclusion (2). |
| [Finding](#finding) | [C986 v28 projection](../../claims/Yin_C_G0986_v28.md#projection) | Linear factors and shift volume bound (6) with multiplicity. |
| [Finding](#finding) | [C986 v28 translate](../../claims/Yin_C_G0986_v28.md#offset) | Earlier real solution record and phase approximation as method provenance. |
| [Finding](#finding) | [C986 v28 separation](../../claims/Yin_C_G0986_v28.md#separation) | End constraints, complementary lattices and displaced Fourier integral. |
| [Finding](#finding) | [C986 v28 cost](../../claims/Yin_C_G0986_v28.md#cost) | Discrete record collision bound and Poisson scale. |
| [Finding](#finding) | [C986 v28 decision](../../claims/Yin_C_G0986_v28.md#decision-reduced) | Adoption of the volume and separation arguments. |
| [Finding](#finding) | [R2746](Yin_R_G2746_v1.md#finding) | Candidate identity and prior coverage of the volume, records and averaging. |
| [Finding](#finding) | [C986 v29 statement](../../claims/Yin_C_G0986_v29.md#statement) | Complex projection weight, Laurent domain and real inverse Gram identity in (1). |
| [Finding](#finding) | [C986 v29 kernel](../../claims/Yin_C_G0986_v29.md#kernel) | Basis construction, unrelaxed constant term estimate, shift volume and (8)–(9). |
| [Finding](#finding) | [C986 v29 decision](../../claims/Yin_C_G0986_v29.md#decision-comparison) | Adoption of the projection estimates. |
| [Finding](#finding) | [R2747](Yin_R_G2747_v1.md#finding) | Candidate identity and prior coverage of the kernel construction. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total measure, logarithmic integrability, Laurent shifts and root formula. |
| [Finding](#finding) | [Tao](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, nonnegative integration on sigma-finite products. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version v1, Section 1, Corollary 2, p. 4, total measure for a nonzero nontorsion root of degree at least two. |
