---
author: Yin
---

# Three algebraic lines in a pencil over a field of bounded degree

<a id="finding"></a>
## Independent review of C976 v2

At 2026-12-29T11:28 UTC I found the full statement and argument of [C976 v2](../../claims/Yin_C_G0976_v2.md#statement) valid at SHA-256 `0E55BC623DB1BA1AB7A69681F0B1C7383BDA4482A9652FB9387A14D7C5EDEA08` before assessment.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the claim and its mathematical inputs before consulting their assessment histories, earlier reviews and source evidence.
I received no development discussion or author defense.

### The degree of a triple

Fix \(D\) and a nonexceptional pencil as in the statement.
If there were at least \(N_D\) lines of cost strictly below \(a_D\), any \(N_D\) of them would violate the mean bound of C976 v1.
The entire set below \(a_D\) is stable under conjugation over \(K\), even if the original list is not.
In coordinates from a \(K\)-basis the orbit size equals the degree of the finite ratio over \(K\), and infinity is fixed.
Thus any three such lines have representatives over one field of absolute degree at most \(D N_D^3\), independently of the degrees of the generators.

For \(n\ge N_D\) the mean bound suffices since \(c_D\le a_D\).
For \(3\le n<N_D\) a total below \(nc_D\) is strictly below both \(a_D\) and \(\epsilon_{D N_D^3}\).
Nonnegativity puts every line in the finite set above and every triple below the second threshold.
Any two of the three scaled representatives generate the extended pencil, hence generate the unit ideal by the original coprimality.
Their independence also ensures that the relation among the three over the chosen field has three nonzero coefficients.
C972 v7 applies to every triple, including one containing a constant, so every cost vanishes.
This proves (2) also when the short range is empty.
If a line of positive cost below \(c_D\) had two other lines below the same threshold, this triple would contradict (2).
If such a positive line exists, stability leaves only fixed points or a single orbit of size two, whose ratios lie in the same quadratic extension.

In (1) the two factors in \(z^b\) contribute \(h(\beta)\) each when \(\xi\ne0\), counting both even if they coincide.
Indeed each nonconstant factor has \(b\) roots of height \(h(\beta)/b\) by the power, inverse and torsion identities for absolute height.
At \(\xi=0\) the second factor is constant and the omitted finite parameter gives the line of \(1\).
The line of \(z^b\) also costs zero.
Every attained parameter has at most two preimages, so roots of unity and the positive real \(2^{1/j}\) yield the two infinite families with the asserted costs.
For an individual number field one can take \(D=[K:\mathbb Q]\), proving the converse classification.

### Products and strict records

Positive product cost with positive multiplicities implies positive cost for the sum over distinct directions.
Counting all multiplicities and subtracting the cost of any divisor gives (3), even when that divisor cuts through a fiber.
Independence of \(U,V\) preserves the projective directions of a split binary form.
For a primitive integer polynomial the primitive irreducible factors contribute their total logarithmic measures, and each divisor in \(\mathbb Z[z]\) is primitive by reduction modulo primes.
Conjugating a target of relative degree \(n\) gives \(n\) distinct equal-cost lines over a \(K\)-basis, so (2) gives (4) and excludes zero for \(n\ge N_D\).
Their product lies in \(K[z]\) and vanishes at \(\beta\).
The minimal polynomial of \(\beta\) over \(K\) therefore divides it and has cost \(d_\beta h(\beta)\) by separability and conjugation invariance, giving (5) with no bound on target height.

On the hypothesized tail the records are monic irreducible reciprocal polynomials of even degree whose roots are algebraic units.
Distinct conjugates stay distinct under every positive power, since a degree loss would give the lower-degree relative norm competitor of C933 v35 even in the equal-measure case.
This applies separately to every strict record, without requiring consecutive record degrees.
Monomial and cyclotomic factors add no cost or nontorsion roots.
Once \(m(P)<3c_D\), (2) forces (1) for every indicated representation at that fixed \(D\).
For \(b>1\) rotating a nonzero nontorsion root by a nontrivial \(b\)-th root of unity contradicts distinctness of the \(b\)-th powers.
For \(b=1\) and \(\xi\ne0\), both \(\xi^{-1}/\beta\) and \(1/\beta\) must be roots of \(P\).
Raising to the order of \(\xi\) forces equality and hence \(\xi=1\).
Changing the basis over \(K\) gives the two asserted maps.

In C345 v953 pairing terms of the two eighth-root rotations gives coefficients in \(\mathbb Z\) at even indices and in \(\sqrt2\,\mathbb Z\) at odd indices.
A common zero of the opposite rotations would identify fourth powers of distinct conjugates.
Thus \(V\ne0\) and the two generators are coprime.
Their monic integral product of conjugate fibers has measure \(4m(P)\), so conjugation gives cost \(2m(P)\) on each line.
The kernel of evaluation at zero is generated by \(V\) of degree below \(2d\), excluding the monomial pencil of degree \(2d\).
The other exceptional form would make the kernel generated by \(z^d\), impossible for odd \(V\) and even \(d\).
This example remains conditional on failure of the unrestricted gap.

### Evidence and limits

I checked the six cited claim decisions and the relevant earlier findings below.
The mathematical texts before assessment history, with LF endings and one final LF, match the recorded candidate digests in R2646, R2641, R2318, R1890 and R2112.
I relied on the earlier independent reviews for the two gap theorems and checked their application here.
I accept the recorded height, Kronecker, primitive product and reciprocity evidence at the indicated scopes.
I did not reopen the external originals, re-audit the full chains behind the earlier theorems or assess Task completion.
The argument yields no numerical gap and gives no positive lower bound for an individual preimage from the full fiber cost.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0976_v2.md#statement) | All quantifiers, (1)–(2), zero cases, small lines and their fields of definition. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0976_v2.md#proof) | Uniform constants, orbit sizes, triples, coprimality, exceptional parametrization and both infinite families. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0976_v2.md#products) | Multiplicities, arbitrary divisors, binary forms, primitivity, relative conjugates and (3)–(5). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0976_v2.md#records) | Conditional tail at fixed degree bound, both exceptional maps and the two-line example. |
| [Finding](#finding) | [Many lines](../../claims/Yin_C_G0976_v1.md#statement) | Uniform mean bound outside the same exceptional pencils for arbitrary algebraic lines. |
| [Finding](#finding) | [Three lines](../../claims/Yin_C_G0972_v7.md#statement) | Nonzero relation over the common field, unrestricted polynomial degrees and the gap in (1). |
| [Finding](#finding) | [Primitive identity](../../claims/Yin_C_G0972_v7.md#inputs) | Total logarithmic measure from primitive factors with all root multiplicities. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_G0345_v991.md#scope) | Exceptional zero construction after translation and sign change of the parameter. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), existence under gap failure, irreducibility, reciprocity, parity and norm descent. |
| [Finding](#finding) | [Distinct powers](../../claims/Yin_C_G0901_v163.md#rows) | Singleton conjugate classes modulo torsion for each sufficiently small record. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Conditional construction, integrality, coprimality, parity, degree and measure of the four rotations. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimum, degree divisor, conjugation, powers, inversion, torsion, zero and radicals of two. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the multiplicity qualification, applied to irreducible minima. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for integer polynomial content. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 for the late monic irreducibles. |
| [Finding](#finding) | [R2646](Yin_R_G2646_v1.md#finding) | Independent coverage of the mean bound and its field and line quantifiers. |
| [Finding](#finding) | [R2641](Yin_R_G2641_v1.md#finding) | Independent coverage of the three-line gap and primitive identity. |
| [Finding](#finding) | [R2318](Yin_R_G2318_v1.md#finding) | Comparison with the integral exceptional examples. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record minima, reciprocity and preservation of all power degrees. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Ties among minimizers and distinct powered conjugates. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | Conditional four-rotation construction and its record hypotheses. |
