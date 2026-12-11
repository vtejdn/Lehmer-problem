---
author: Yin
---

# Review of multiprime bounds for Salem moment representations

<a id="finding"></a>
## The finite bounds and the limiting constants hold

At 2026-12-11T11:57 UTC an agent for Yin independently checked the complete statement and argument of G0147 v184, including the positive-leading-coefficient normalization in the final text.
The reviewer received the candidate and its scope without participating in proof development or consulting development discussions, author explanations or earlier findings on this candidate.
The two finite inequalities, the limiting mass bounds, and the interlacer and Boyd conclusions hold with their stated hypotheses.

Every positive power of a Salem number retains its degree because its exterior image has only one preimage among the conjugates.
Different exponents have different exterior conjugates, and \(p_i b=p_j c\) for distinct selected primes would force \(p_i\mid c\).
Thus filtering multiplies the variation on the Salem orbit by exactly \(H\), and each subsequent prime block adds all \(D\) nontorsion nodes.
The integral moments give an integer numerator over the polynomial of all distinct images.
Removing its common factors with that polynomial leaves a squarefree integral denominator, even when weights cancel on torsion.
At its \(N_i\) poles the resultant and the arithmetic-geometric mean inequality give \(|\operatorname{disc}F_i|\ge(N_i/B_*)^{N_i}\).
The congruence \(P_i=P+p_iQ_i\) with integral \(Q_i\) gives the separate nonzero integer factor \(|\operatorname{Res}(P,P_i)|\ge p_i^D\), including for reducible \(P\).

The root set of the intersection polynomial \(J_i\) is a union of full torsion orbits.
An orbit with order prime to \(p_i\) maps into the original support, and one of order \(r\) divisible by \(p_i\) has at most \(\varphi(r)/(p_i-1)\) images.
The resulting count gives \(n/D\le u_\alpha\), including the original block of size \(k\alpha D\).
In the confluent product, each new pair and each new-to-intersection pair can supply exponent \(m_i^2\), since every old multiplicity is at least \(m_i\).
The pairs from \(P_i\) to \(P\) are disjoint from these and supply exponent \(km_i\).
After these factors are removed, the remaining exponents on cross pairs are nonnegative and constant on pairs of irreducible factors, so their products are absolute integer resultants raised to nonnegative powers.
This justifies the lower bound even when an individual distance is below one.
On a node of multiplicity \(m\), summing \(2h+1\) over its divided derivatives gives \(m^2\).
Only exterior roots contribute to the exponential in the Hadamard estimate, with total weighted logarithm \((k+g)\eta\).
The torsion determinant gives \(j_i^{j_i}\) in the squared bound, with value one for the empty intersection.
In the logarithmic cost, \(n^{N_i-j_i}j_i^{j_i}/N_i^{N_i}\le(n/N_i)^{N_i}\le u_\alpha^{N_i}\).
Together with \(\sum m_i^2N_i\le\alpha Dv\), this cancels the degree and gives (1) and (4).

If the variation bound stayed bounded on a subsequence, \(k=m_1=1\) and one sufficiently large fixed eligible prime would give a positive right side and a vanishing left side.
For bounded \(\alpha\), the additional torsion contribution to \(u_\alpha\) is \(O(\sqrt X+\log X)\) for each fixed profile.
With \(o(X)\) primes removed, the eligible primes of indices \(\epsilon X\le i\le CX\) still satisfy \(p_i\sim i\log i\) uniformly for each fixed \(0<\epsilon<C\).
The initial \(\epsilon X\) terms contribute \(O(\epsilon X\log X)\) to \(f\) and \(O(\epsilon^2X^2\log X)\) to \(g\) in the limit at fixed \(\epsilon\).
Letting \(\epsilon\) decrease to zero yields the stated constants for both sums, using the prime number theorem at modulus one as an established input.
Substitution and first maximizing in \(c\), then in \(h\), gives \(U^3/(a_0^3W_2J)\).
The integer triangular steps approach \(9/(4a_0^3)\), and the Cauchy–Schwarz bound at \(t=3J/U\) proves optimality within the stated profile calculation.
Changes of \(L\) by a bounded additive constant preserve the scale, and evaluating \(x/\log x\) at \(C\mu^{-1/3}\log(1/\mu)\) gives the factor \(1/3\) in the inversion.
For varying filters the assumptions \(L\to\infty\) and \(o(X)\) excluded primes suffice for the profile calculation itself.

For the discriminant application all blocks have degree \(d\), have empty intersections, and satisfy \(n=du\).
Their squared Vandermondes are at least \(|\operatorname{disc}T|\) because the symmetric divided-difference product is a nonzero integer.
The summed logarithmic cost is therefore at most \(dv\log(uD_T)\) even if \(D_T<1\).
The trace inequality gives \(D_T\le2t(S)\) for an integral strict interlacer with least positive leading coefficient.
For the fourth-root identity \(t(S)\le M^2R<M^2(q+1)\) holds for every representative, and every allowed subtraction has norm at least \(R-1\).
For the negative-constant identity \(t(S)\le q+1\), and the least same-degree positive constant \(q\ge2\) is comparable to \(t(S)\) for bounded \(M\).
The cited comparisons include existence of the respective minima.
Since \(M\to2\), these inequalities transfer the logarithmic lower bound with its original constant.
The matched ordinary moments have doubled weights, giving \(V=2R\) on the Salem orbit and \(B=2(q+1)\) on the complete support.
These necessary growth estimates leave the existence of a shrinking Salem sequence open.

The discriminant specialization also works for an arbitrary nontorsion algebraic unit with minimum \(P\), using any finite collection of distinct prime exponents \(p\) for which \(\deg(\alpha^p)=d\).
Indeed the distinct exponent layers have distinct absolute logarithmic heights, each selected block retains its full Vandermonde, and \(\log M(P_p)=p\log M(P)\).
Thus the finite estimate uses \(\log M(P)\) and \(d/|\operatorname{disc}P|^{1/d}\).
The asymptotic prime selection still requires the eligible-prime count used in the proof, which holds in particular when all prime exponents preserve degree.
For a literal composite prime-power exponent \(p^r\), Frobenius gives congruence modulo \(p\), so the guaranteed resultant contribution is \(d\log p\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residual mass](../../claims/Yin_C_G0147_v184.md#mass) | Filter coefficients and exclusions, the finite and limiting estimates, inversion, and matched residual normalization. |
| [Finding](#finding) | [Total mass](../../claims/Yin_C_G0147_v184.md#ratio) | Degree ratio, arbitrary torsion orders, the finite inequality, the cubic power and its constant, and matched total mass. |
| [Finding](#finding) | [Union determinant](../../claims/Yin_C_G0147_v184.md#determinant) | Separation, cancellation, sizes, Frobenius, unequal multiplicities, torsion overlap, row norms and degree cancellation. |
| [Finding](#finding) | [Multiplicity optimization](../../claims/Yin_C_G0147_v184.md#profile) | Fixed and varying exclusions, prime sums, uniform ratio bound, variational maximization, triangular approximation, optimality and inversion. |
| [Finding](#finding) | [Interlacers and Boyd norms](../../claims/Yin_C_G0147_v184.md#boyd) | Discriminant substitution for all signs of its logarithm, normalized interlacer minimum, finite estimates and all Boyd comparisons. |
| [Finding](#finding) | [Filtered supports](../../claims/Yin_C_G0147_v182.md#determinant) | Exact degree, variation, Mahler measure and integral moments after filtering. |
| [Finding](#finding) | [Torsion filters](../../claims/Yin_C_G0147_v182.md#filter) | Fixed filter for torsion weights of bounded degree under the stated order restriction. |
| [Finding](#finding) | [Moment numerator](../../claims/Yin_C_G0147_v178.md#determinant) | Integral denominator after cancellation and resultant lower bound for its discriminant. |
| [Finding](#finding) | [Matched moments](../../claims/Yin_C_G0147_v178.md#returns) | Doubled weights, total mass, and the single-prime comparison for bounded ratios. |
| [Finding](#finding) | [Confluent Vandermonde](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized derivative rows and exact exponents of the pair factors. |
| [Finding](#finding) | [Discriminant divisibility](../../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | Frobenius divisibility and symmetric divided differences at full degree. |
| [Finding](#finding) | [Finite Matveev formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | The recorded finite determinant comparison under its degree and nontorsion hypotheses. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one prime asymptotic at statement scope. |
| [Finding](#finding) | [Trace normalization](../../ledger/Yin_L_G0462_v135.md#minimum) | Equality of least totally positive codifferent trace and least positive interlacer leading coefficient. |
| [Finding](#finding) | [Trace norm bound](../../claims/Yin_C_G0904_v163.md#limits) | Bound on the normalized discriminant by twice the positive leading coefficient. |
| [Finding](#finding) | [Fourth-root minima](../../claims/Yin_C_G0914_v23.md#inverse) | Existence and comparisons of least residual mass and positive constant with the interlacer minimum. |
| [Finding](#finding) | [Fourth-root subtraction](../../claims/Yin_C_G0147_v176.md#reduction) | The lower bound on every norm after an allowed subtraction. |
| [Finding](#finding) | [Negative-constant minimum](../../claims/Yin_C_G0914_v22.md#negative) | Existence and \(t(S)\le q+1\). |
| [Finding](#finding) | [Same-degree positive minimum](../../claims/Yin_C_G0914_v1.md#seed-and-trace) | Existence and comparison for \(q\ge2\) and bounded \(M\). |
