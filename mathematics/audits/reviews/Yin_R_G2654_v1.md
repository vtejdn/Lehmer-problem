---
author: Yin
---

# Independent review of the absolute bound for small lines in a Laurent polynomial pencil

<a id="finding"></a>
## The implication, the minimum and the relative degree case

At 2026-12-29T11:46 UTC I found no mathematical gap in the full statement and argument of [C976 v7](../../claims/Yin_C_G0976_v7.md#statement).
I reviewed the entire 7,564-byte candidate before assessment at SHA-256 `E1CBFDC6DCF97C675107EFDF47F98CF366BE85089279E6737459C56D34253024`.
Sheng Yin is the human record author.
I worked in a separate Codex context and took no part in developing or repairing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessment histories, prior findings or source records.
I received no development discussion, author defense or earlier verdict on this candidate.

The constants \(c,N\) are absolute for every number field \(K\), every \(r\ge1\) and every independent geometrically coprime pair in the Laurent ring.
The span in (1) is over the original \(K\), while the minimum ranges over algebraic lines.
C976 v1 uses a bound on the field degree and serves only for comparison.
This review makes no Task completion judgment.

### The two sets of directions in the one-variable estimate

A nonzero two-column minor of the coefficient matrix persists over every extension and occurs as a coefficient of \(W\).
Changing the basis multiplies \(W\) by a nonzero scalar, and changing a line representative has the same effect on its polynomial.
The product formula cancels these scalars.
The finite logarithm in C904 v285 agrees with the local degree convention since a place above \(p\) of ramification index \(e\) and residue degree \(f\) contributes \(ef(-\operatorname{ord}_{\mathfrak p}(x)\log p/e)\) before the global division.
Multiplicativity of the finite maxima follows by reducing normalized factors, and the complex logarithms add almost everywhere.
Successive leading coefficient bounds and the product formula give nonnegativity.
In one variable the leading coefficient cancels over a splitting field, leaving exactly the sum of the root heights with multiplicities, including cost zero for roots at zero and for a nonzero constant.

At least \(n/2\) costs are at most \(2M\), including all costs when \(M=0\).
Clearing a common Laurent monomial and dividing by the polynomial gcd preserve the projective directions and reduce every cost by the same nonnegative amount.
Evaluation at zero on the reduced two-dimensional space is a nonzero functional, hence its kernel is exactly one line.
After discarding it if necessary, at least \(n/2-1\) of the small lines remain.
Use one of these for \(U_0\) with constant term one and normalize the kernel generator \(V_0\) by its first nonzero coefficient.
These form a coprime basis since the change of basis is invertible.
Every surviving small line has a unique generator \(U_0-y_iV_0\) of constant term one, including \(y_0=0\).
All data lie in a common number field.

If the constants in C976 v5 are \(c_5,n_5,H_1\), it suffices to take \(2c_0\le c_5\) and \(N_0\ge2(n_5+1)\).
The strict inequality \(M<c_0\) gives the strict maximum bound there.
The resulting joint height bound gives a presentation \(A/B\) with support union of size at most \(N(H_1)\) by C904 v284.
Returning to the original quotient acts on \(A,B\) by an invertible matrix, so the union of supports cannot grow.
No bound on the heights of those combinations is used.
C976 v3 now applies to the original pair, including its common factor, and all \(n\) original directions.
This yields \(2M+C_0\log(2n)/n\) with an absolute \(C_0\), without paying separately for any discarded direction.

### The two-circle limit and the absolute constants

For each fixed nonzero integer vector \(u\), the frequency \(u\cdot p\) is a nonzero polynomial in \(m\), so it vanishes only finitely often.
Applying this fact to the finitely many exponent differences separates the whole support union and the ordered pairs of exponents for \(W\).
All coefficient maxima at finite places and a nonzero two-column minor therefore survive.
Possible new common factors are allowed by (2).

For every fixed character indexed by \((u,v)\ne(0,0)\), at least one of \(u\cdot p,v\cdot p\) is eventually nonzero.
The product measure of the two independent circles therefore gives integral zero for that character.
This proves weak convergence by density of trigonometric polynomials, including the identity substitution for \(r=1\).
At a fixed embedding take \(F\) to be any one of the \(P_i\) or \(W\) and fix a coefficient of modulus \(a>0\).
With \(s\) an upper bound on its term count, C904 v276 (5) gives
\[
  \int(-T-\log(|F|/a))_+
       \le \int_T^\infty C_s e^{-\lambda_s u}\,du
       = C_s e^{-\lambda_s T}/\lambda_s
       \qquad(T>0)
\]
both on the limiting torus and on every sufficiently late specialization.
The estimate follows from the translation argument there, which removes one term while keeping the distinguished coefficient and uses an intersection of measure at least half the squared sublevel measure.
The logarithm of the sum of the normalized coefficient moduli bounds \(\log^+(|F|/a)\) from above.
Continuous lower truncations thus give convergence of each logarithmic integral for the lines and for the determinant.
The field and input list stay fixed during this limit.
No convergence rate uniform over inputs is required.

For \(M<c_0\) the specialized average is eventually below \(c_0\).
The limit in (2) retains the same constants for every dimension.
Taking \(c\le\min(c_0,c_*/4)\) and then \(N\ge N_0\) with \(C_0\log(2n)/n<c_*/2\) throughout \(n\ge N\) gives \(\mathfrak m(W)<c_*\).
Only now is geometric coprimality used for the original pair.

### Classification, equality and consequences

I checked the classification in C976 v6 at this threshold.
Rank two and the absence of factors in a single group permit separate multipliers with absolutely bounded total support after multiplication by \(W\).
The mixed factor lower bound then excludes every nonbinomial geometric factor.
A factor vanishing on the diagonal gives a primitive character \(t=X^u\).
The quotient descends to \(K(t)\) by comparing coefficients after setting the corresponding characters equal, and coprimality leaves only a common Laurent unit.
For the reduced function of degree \(d\), the signed monomial substitutions for a primitive binomial factor give equal absolute exponents by the degree formula, hence both absolute exponents are one.
The generic fiber has \(d\) simple roots since in characteristic zero any critical point is constant over \(\overline{\mathbb Q}\).
The resulting rotations and inversions form a group of order \(d\).
With \(e\) rotations the two polynomials lie in \(K[Z]\) for \(Z=t^e\).
The rotation case gives \(d=e\) and the span of \(1,Z\).
In the other case \(d=2e\), and a nonzero linear coefficient in at least one entry fixes the scalar of the reversed pair.
Otherwise both entries would admit \(2e\) rotations.
The ratio of the quadratic to the nonzero constant coefficient in one entry gives \(\xi\in K^\times\), common to the coefficient relation in both entries.

Every nontrivial character is uniform on the circle, even for nonprimitive \(b\).
The centered circle mean and finite coefficient maxima give \(\mathfrak m(1-\alpha X^b)=h(\alpha)\).
Thus \((Z'-Z)(1-\xi ZZ')\) costs \(h(\xi)\), including zero at \(\xi=0\).
At most one chosen line is the line of \(Z\).
For \(\xi\ne0\) the other costs are \(h(\alpha)+h(\beta)\ge h(\xi)\) with \(\alpha\beta=\xi\).
Taking \(\alpha\) a root of unity gives equality, with at most two choices producing each sum \(\alpha+\xi/\alpha\).
Adjoining \(Z\) to \(n-1\) distinct equality lines gives the exact stated minimum, also for \(\xi=0\) by the linear factors.
This proves the upper bound for \(h(\xi)\) in (1).
Kronecker's criterion for the primitive minimal polynomial gives precisely zero or a root of unity when the height vanishes.

Separability and the nonzero minor give \(n\) distinct directions for a target of relative degree \(n\).
The absolute height is invariant under conjugation by permutation of embeddings and finite places in a normal extension.
For \(\xi=2^{1/j}\), the equality lines have cost \((\log 2)/j>0\), and the determinant height excludes every zero-height parameter in any other presentation.
Even targets \(y=\zeta+\xi/\zeta\) of unbounded relative degree occur for fixed \(j\), since \([K(\zeta):K(y)]\le2\) while roots of unity have unbounded degree over a fixed number field.

Outside the displayed form, the contrapositive gives \(\sum_i\mathfrak m(P_i)\ge cn\) whenever \(n\ge N\).
Positive integer multiplicities can only increase the sum, and division by a nonzero Laurent factor subtracts exactly its height.
A single small factor cannot control the others.
For example \(1-z\) has height zero while \(1-z+Tz^2\) in the same pencil has height at least \(\log T\) for positive integers \(T\), by the leading coefficient and constant one.

### Source evidence and limits

I checked the selected decisions and relevant independent findings listed below.
The mathematical texts before assessment with one final LF match the recorded candidate digests for all eight C inputs cited directly by v7 after excluding the two later bibliographic sentences in C904 v276.
Omitting just those two sentences in memory restores the digest in R2209 and R2210 and leaves the sublevel proof unchanged.
I checked the normalization and the irreducible case of Kronecker's criterion against the recorded Smy08 inspection and the centered circle formula against Hay59.
The Boyd–Lawton attribution agrees with IL13, Theorem 1.1, after clearing Laurent powers, since bounded nonzero integer relations eventually disappear.
The two-circle convergence is justified by the local argument above.
I found no unresolved source issue at these interfaces.
I did not reopen the original publications, independently repeat all earlier proofs or determine numerical values of the absolute constants.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v7 statement](../../claims/Yin_C_G0976_v7.md#statement) | All quantifiers, normalizations, exceptional form, (1), minimum and zero-height equivalence. |
| [Finding](#finding) | [C976 v7 one variable](../../claims/Yin_C_G0976_v7.md#one) | Reduction, size of the selected list, zero target, support after a basis change and (2) for the original pair and all directions. |
| [Finding](#finding) | [C976 v7 specialization](../../claims/Yin_C_G0976_v7.md#specialization) | Finite maxima, weak convergence, both logarithmic tails, absolute constants, classification and sharp costs. |
| [Finding](#finding) | [C976 v7 relative degree](../../claims/Yin_C_G0976_v7.md#relative) | All conjugates, field degrees, positive small parameters, multiplicities and the bound after division. |
| [Finding](#finding) | [C976 v1 comparison](../../claims/Yin_C_G0976_v1.md#statement) | Degree-dependent constants and the stronger parameter restriction in the one-variable comparison only. |
| [Finding](#finding) | [C904 v285 height](../../claims/Yin_C_G0904_v285.md#statement) | Definition (1), extension of fields, scaling, Laurent units, additivity and nonnegativity. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, §1, primitive polynomial, local weights, height of zero and positive radicals. |
| [Finding](#finding) | [C975 v2 roots](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), actual degree, multiplicities, constants and conjugation invariance. |
| [Finding](#finding) | [C976 v5 small lines](../../claims/Yin_C_G0976_v5.md#statement) | The normalized coprime pair, zero target, strict maximum cost, absolute constants and bounded presentation. |
| [Finding](#finding) | [C976 v3 determinant](../../claims/Yin_C_G0976_v3.md#statement) | Inequality (1) with arbitrary algebraic directions, common factors and the union of supports. |
| [Finding](#finding) | [C975 v5 torus](../../claims/Yin_C_G0975_v5.md#torus) | Separation, character convergence, continuous truncations and fixed-input tails for individual lines. |
| [Finding](#finding) | [IL13 comparison](../literature/IL13/readme.md#specialization) | Theorem 1.1, p. 759, attribution of the single-polynomial limit only. |
| [Finding](#finding) | [C904 v276 sublevels](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction in (5) for complex coefficients and integrated tails in varying dimension. |
| [Finding](#finding) | [C976 v6 statement](../../claims/Yin_C_G0976_v6.md#statement) | Absolute threshold for the original pair, the span over \(K\), (1)–(3) and equality over algebraic lines. |
| [Finding](#finding) | [C976 v6 mixed factors](../../claims/Yin_C_G0976_v6.md#mixed) | Rank, exclusion of separate factors and uniformity of the term bound. |
| [Finding](#finding) | [C976 v6 character](../../claims/Yin_C_G0976_v6.md#character) | Primitive direction, descent to \(K(t)\) and the common Laurent unit. |
| [Finding](#finding) | [C976 v6 symmetries](../../claims/Yin_C_G0976_v6.md#symmetries) | Signed exponents, generic degree, rotation group, inversion and descent of the parameter. |
| [Finding](#finding) | [C976 v6 costs](../../claims/Yin_C_G0976_v6.md#costs) | Binomial heights, both parameter cases, lower bound and arbitrarily many equality lines. |
| [Finding](#finding) | [Smy08 Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Preprint v2, p. 322, measure one for the primitive irreducible minimal polynomial, including zero. |
| [Finding](#finding) | [C904 v284 presentation](../../claims/Yin_C_G0904_v284.md#statement) | The support bound in (2)–(3) at fixed joint height used in C976 v5. |
| [Finding](#finding) | [C904 v289 multipliers](../../claims/Yin_C_G0904_v289.md#statement) | Rank two and separate multipliers in (1) used in C976 v6. |
| [Finding](#finding) | [C904 v292 mixed factor](../../claims/Yin_C_G0904_v292.md#statement) | Uniform lower bound (1) at fixed support after separate multiplication. |
| [Finding](#finding) | [C904 v290 binomials](../../claims/Yin_C_G0904_v290.md#consequences) | Character calculation in (15) only. |
| [Finding](#finding) | [Hay59 circle mean](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, centered (1.2) with zeros on the circle. |
| [Finding](#finding) | [R2646](Yin_R_G2646_v1.md#finding) | Comparison with the field-degree hypothesis of C976 v1. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | C904 v285 height convention and product formula. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | C904 v285 normalization at finite places. |
| [Finding](#finding) | [R2644](Yin_R_G2644_v1.md#finding) | C975 v2 root height identity. |
| [Finding](#finding) | [R2652](Yin_R_G2652_v1.md#finding) | C976 v5 absolute joint height bound and its uniform presentation consequence. |
| [Finding](#finding) | [R2650](Yin_R_G2650_v1.md#finding) | C976 v3 determinant estimate with original common factors and directions. |
| [Finding](#finding) | [R2648](Yin_R_G2648_v1.md#finding) | C975 v5 torus limit at fixed input. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 translation induction and lower truncation. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 sublevel estimate and the scope of the attribution follow-up. |
| [Finding](#finding) | [R2653](Yin_R_G2653_v1.md#finding) | C976 v6 classification, field of definition, sharp costs and their attainment. |
