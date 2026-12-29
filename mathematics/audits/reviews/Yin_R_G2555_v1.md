---
author: Yin
---

# Independent review of the simultaneous preservation of fibers and height

## Finding

At 2026-12-29T02:16 UTC I found that [C147 v311](../../claims/Yin_C_G0147_v311.md#statement) proves all three assertions with the same vector, including the degree bound and the comparison of unrestricted infima.
The unassessed file had SHA-256 `E2FFBE0CB18D36EB114F0061919613E203E7DAC078B0CDD9B6B95F35D9B24D41`.
I worked for Sheng Yin as an isolated Codex reviewer with no role in developing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages in its cited Claims before consulting assessments, prior reviews or source records.
I received no development discussion, drafts or author defenses.
This review covers the whole intermediate argument.
The Task and strategy links give its setting and I make no finding on Task completion.

### Pointwise orders

Two independent coefficient columns give a finite set of possible rows by inversion on a bounded set of integer pairs.
Both coordinate rows occur, so the subsequent minima always use available entries.
For a nonzero row polynomial, shifting to an ordinary polynomial preserves the order at every point under consideration.
If that order is \(l\), separability and Gauss's lemma show that the \(l\)-th power of the primitive minimal polynomial divides the shifted polynomial over the integers.
Jensen's formula for the remaining factor gives \(l\mu\le J\).
Voutier's Corollary 2 gives \(\mu>2/\log^3(3d)\) in degree \(d\ge2\), and a reduced rational number other than \(0,\pm1\) gives \(\mu\ge\log 2\).

At a nonvanishing cut the normalized sum of logarithms of the common value is zero.
Its upper bound is \(\log B_1+(u-v)h(\alpha)\) since the finite places cost nothing in the coefficient bound and the negative local logarithms of \(\alpha\) sum with weights to \(-h(\alpha)\).
This includes denominators of nonintegral points.
At step \(j<l\) the lower derivatives remove all dependence on the starting exponents in the differentiated coefficients.
The logarithmic length is at most \(J+j\log(1+Te^J)\), bounded by a constant times \((1+\log C_1)J^2\log^4(3DJ)\).
The lower bound for \(Th(\alpha)\) has the same last two factors and a constant times \(C_1\), uniformly for \(1\le d\le D\).
Vanishing at every prefix cut therefore forces each differentiated block to vanish, including the cases of empty pieces by the total identity.
The triangular derivative relation has nonzero diagonal at \(\alpha\), giving the minimum formula by induction and summation, also for one block or \(l=0\).

### A common bound for complex coordinate changes

After a common shift, the pair satisfies the nonconstant quotient hypothesis of C147 v293 even with a common factor.
The real reduction gives \(h_S\le H+\tfrac12\log 2\), and the area and shortest length bounds give \(\|B_0S^{-1}\|\ll e^{h_S}\).
The two entries of \(B_0X\) have measure at most \(2H+O(1)\).
Using (5) of v293 at the identity bounds coefficients for these entries and \(X\) after multiplication by one common nonzero rational function.
This preserves independence, and the integral determinant of two independent multiplied columns has absolute value at least one.
Inverting this minor bounds \(B_0\) by \(e^{O(J)}\).
Unimodularity then bounds \(S^{-1}\) and \(S\) on the same scale.

For \(u=Sv\), the difference \(\|u\|_2^4-|u^{\mathsf T}u|^2\) equals \(4\operatorname{Im}(\bar u_1u_2)^2\).
The imaginary part here is preserved by real determinant-one changes, giving the displayed conjugate product identity on expanding \(N^*N\).
At the first occupied exponent the two complex factors have coefficient modulus equal to the Euclidean length of the real transformed coefficient column.
It is at least \(\|S^{-1}\|^{-1}\), so Jensen bounds the sum of their measures from below by \(-O(J)\).
The two conjugate inputs have the same distribution and the Euclidean norm costs at most \(\tfrac12\log 2\) in each logarithm.
Consequently \(\log(1+b^2)\le4H+2\log 2+O(J)\), which bounds \(N^*N\) and gives (4) since the singular values have product one.

### Order classes and the height error

One preimage per support point keeps all linear combinations consistent.
The products with the conjugate have horizontal diameter at most \(4\sqrt n R\) and vertical width at most two.
Their logarithmic lengths are \(O(J+\log(2/\epsilon))\) by the bound on \(q\) and on the matrix entries.
The relative rounding error is \(O(\|N^{-1}\|/q)\), uniformly on nonzero columns, so (5) holds and all rounded matrices are invertible.
The finite list is independent of the new vector.
For the extended maps every kernel element has last coordinate zero, so the same kernel data in dimension \(n\) suffice.
In the radius formula of v308 the dimension is \(n+1\) and the precision is \(\eta=\epsilon/(100J_*)\).
The resulting radius has logarithm \(O(\log(2nRJ/\epsilon))\), independent of the list size and of \(D\).

In the simultaneous classification, project each order vector to the primitive rows before subtracting the minimum for the two primitive coordinates from every entry.
Integer primes vanish under this projection.
Every factor contributing a nonzero reduced vector has zero width in \(y\) up to a monomial and is primitive in the remaining variable.
The nontorsion factors have positive measure by the degree bounds above, whereas torsion factors divide some \(t^k-1\) and have measure zero.
Merging the classes with identical nonzero reduced vectors counts each relevant factor once and preserves the multiplicative bounds.
For the gcd use the minimum on the two full coordinates instead, retaining integer primes.
This and the order in each conjugate product are fixed nonnegative weights on the original classes.
Each corresponding measure changes by at most \(2\eta J_*\).

The logarithms of the nonzero Gaussian polynomials are integrable by the sublevel estimate, and simultaneous zeros of the two coefficients in \(y\) occur only on a null set.
Conjugation on the torus preserves measure, and Jensen in \(y\) gives the maximum of the two coefficient moduli inside the logarithm.
Either reduced height at most \(J+1\) gives (4) for the corresponding full pair since both gcd measures lie in \([0,J]\).
The two rounding errors, half the product error and the gcd error sum to at most \(\epsilon/5+3\eta J_*<\epsilon\).
Both infima lie in \([0,J]\) by v293 and the identity change, so arbitrarily close approximants on either side satisfy the required minimum condition.

### Choosing the vector

Equation (6) preserves every edge and signed edge difference, and creates no edge between distinct components.
Each support point retains its coefficient, so summing differences along paths identifies the blocks up to individual translations even if their order changes.
The minimum formula applies on both sides, and subtracting the coordinate minimum gives the pointwise orders after reduction.
This argument covers all the specified points at once and makes no assertion at zero or at roots of unity.

For a rank \(r\) subsystem, choosing the indicated residue classes makes each change of a free coordinate from its value at \(w\) divisible by the pivot determinant.
The adjugate formula therefore gives integral pivots with the stated bound, and changing one free coordinate by \(\Delta\) gives pivot changes bounded by \(M\) by column replacement.
These directions span the real homogeneous space, also when \(r=0\) with the empty determinant convention.
In positive free dimension \(f=n-r\), each forbidden equation misses \(w\) and eliminates at most \((K+1)^{f-1}\) grid points, including zero eliminations for a constant restriction.
The grid has \((K+1)^f\) points, and in full rank the unique solution is \(w\).
The initial solution and the added directions together cost at most \(T(2nR_*)^{O(n)}\).
The stated logarithmic inequality absorbs the \(J\)-dependence in (3) into the power in (1).
Distinct exponents preserve the rank of the two coefficient rows, and any invertible constant change leaves the support inside the same interval.
Shifting this interval to start at zero and cancelling gives the asserted degree bound.

### Sources and limits

I found the source evidence adequate for these uses.
I used the recorded inspections for Jensen's formula, the normalized height including finite places, Voutier's Corollary 2 and Gauss's lemma.
The earlier check of Lenstra's Proposition 2.3 on printed pages 270–271 supports the attribution of the cut argument, which v311 proves locally.
I checked the cited project decisions and used the existing independent coverage of v293 and v308 for their established estimates, checking their applications here.
I did not re-audit the external proofs, the entire chains behind those estimates or the other conclusions of the comparison Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v311.md#origin) | Comparison with pole models, the additional short values and the free variable. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v311.md#statement) | All parameters, rows, points, classes, coordinate changes, degree and both infima. |
| [Finding](#finding) | [Gaps](../../claims/Yin_C_G0147_v311.md#gaps) | Uniform cutoff, finite places, multiplicities and prefix cuts. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G0147_v311.md#matrices) | Real reduction, recovery of the basis, conjugate product and (4). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v311.md#comparison) | Rounding, diameter, order projection, gcd, integration and (2). |
| [Finding](#finding) | [Vector](../../claims/Yin_C_G0147_v311.md#vector) | Signed differences, integral solutions of all ranks, exclusions and (1). |
| [Finding](#finding) | [Earlier pole model](../../claims/Yin_C_G0147_v304.md#models) | Comparison of pole order masses without prescribed locations. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Radius, common data, integer primes, order classes and fixed nonnegative weights. |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_G0147_v308.md#greedy) | Collision data and saturation for compatible maps. |
| [Finding](#finding) | [Relative comparison](../../claims/Yin_C_G0147_v308.md#relative) | Uniform precision and summation over image factors. |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_G0147_v306.md#lower) | Positivity for nontorsion irreducibles and the degree one case. |
| [Finding](#finding) | [Gap provenance](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra attribution and specialization to units. |
| [Finding](#finding) | [Block induction](../../claims/Yin_C_G0345_v459.md#cuts) | Derivatives within shifted blocks and vanishing prefix differences. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0345_v929.md#gap) | Local coefficient bounds and product formula at a gap. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity, real reduction and (5) at the identity. |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Area, shortest length, unimodularity and (6). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0147_v293.md#rows) | One nonzero multiplier for both coordinates. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | Uniformity in the integral linear combination at its own measure cost. |
| [Finding](#finding) | [Sublevel estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | Integrability for the two-variable polynomials and their conjugates. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural logarithm and Jensen formula. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, local weights and division by degree. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for arbitrary nonzero nontorsion algebraic numbers of degree at least two. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive divisibility after clearing denominators. |
| [Finding](#finding) | [Prior source check](Yin_R_G0562_v591.md#finding) | Identification and scope of Lenstra's cut estimate. |
| [Finding](#finding) | [Review of v293](Yin_R_G2523_v1.md#finding) | Existing coverage of real reduction, adapted basis and simultaneous coefficient estimate. |
| [Finding](#finding) | [Review of v308](Yin_R_G2552_v1.md#finding) | Existing coverage of the finite test and the two-map comparison. |
