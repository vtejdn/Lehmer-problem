---
author: Yin
---

# Independent review of the integral determinant lattice in C147 v234

## Finding

At 2026-12-20T18:23 UTC I found the full [candidate](../../claims/Yin_C_G0147_v234.md#statement) mathematically supported, including the integral equality and index in (1), the rational dimension estimate (2), the example, the slope comparison and the conditional application (5).
I found no proof gap or unresolved source requirement for these conclusions.
The argument supplies no construction of the required short independent rows.
This finding concerns a step in the unrestricted problem and makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin as a separate Codex agent with no role in developing or repairing the proof.
I checked the entire working file through line 232, before any subsequent decision, with SHA-256 `27C6C9A7D78CCC0F044B74B05AC67A35D5F890A7953189D934EBF796D3FCED6E`.
I received the fixed input, Task requirements and review instructions without the proposer's discussion or defense.
I formed my initial findings from the mathematical arguments before consulting earlier decisions and review conclusions, then checked the relevant source records, findings, relationships and bindings.
The strategy reference is provenance only.

### Two ranks and the integral factor

Monic division gives rank \(D=kd\), and the unit constant term makes each \(x^{a_i}\) invertible.
Multiplication by \(P^q\) identifies the degree-\(d\) field as a rational vector space with the corresponding filtration quotient for \(0\le q<k\), since \(P^q f\in(P^{q+1})\) exactly when \(P\mid f\).
The degree hypothesis gives a basis of powers of \(\alpha^N\) there, so the characteristic polynomial of \(T\) is \(F^k\).
An annihilator of \(x^{a_i}\) gives a composition divisible by \(P^k\) after cancellation of the unit.
The substitution \(X\mapsto X^N\) has nonzero derivative at \(\alpha\), so the annihilator has multiplicity at least \(k\) at \(\alpha^N\) and thus at every root of \(F\).
This gives cyclicity even for \(N=1\) and requires no nontorsion hypothesis.

The two inclusions for \(E^-\) imply that equality of the rational image spaces would give a \(T\)-invariant space containing a cyclic vector, since \(r\ge1\) and \(E^+\) contains all constant rows.
In deficient rank the image rank therefore grows by at least one while the domain rank grows by \(r\).
Over \(\mathbb Q(z)\), multiplication by \(Y-z\) injects \(M^-\) into the kernel of evaluation on \(M^+\) after scalar extension.
Consequently evaluation has rank below \(r\), which forces polynomial vanishing because \(z\) is indeterminate.
This includes the case of all bounds zero.

In full rank the two integral kernels have ranks \(s=b-D\) and \(s+r\).
Their quotients in the coefficient groups are free, so bases of each kernel extend by lifts of an image basis and remain independent modulo every prime.
In (3) the combined shifted lists come from a unimodular basis of \(E^-\).
In each component the shifted monomials together with the constant have triangular coefficient matrix with unit diagonal, also when the constant stands alone.
The quotient by the shifted lists therefore represents the middle columns by their evaluations, giving \(\det U(z)\) up to sign.

In the basis adapted to \(M^+\), the lower left block is zero and the lower right block represents \(T-zI\) from \(B^-\otimes\mathbb Z[z]\) to \(B^+\otimes\mathbb Z[z]\).
Over the common rational span it factors through the inclusion matrix of determinant \(\pm[B^+:B^-]\).
The inclusions \(B^-\subseteq B^+\) and \(TB^-\subseteq B^+\) suffice without assuming \(T\)-invariance of \(B^+\).
The other factor has determinant \((-1)^D F(z)^k\), and the basis changes have determinant \(\pm1\), so (4) retains the full scalar \(c\).

### Generation of coefficients and restriction of rows

Expansion in the last \(r\) columns and the complementary basis choices identify the additive span in the remaining determinant with the span of the maximal minors.
The reduced kernels embed in polynomial rows by the integral splittings, and \(V+YV\subseteq W\) survives even when the map to \(A/pA\) gains a kernel.
For \(s>0\) the largest component degree attained in \(V\) increases under a shift, so a functional annihilating \(V\) detects a shifted vector.
The last row in the adapted bases isolates all maximal minors for \(V_0,W_0\), and the coefficient of \(z\) in the full matrix has rank \(s\), giving a nonzero term of degree \(s\) in some minor.
Constant changes of basis preserve the span in both directions.
This proves the induction over every residue field from the empty minor at \(s=0\).
Full rank modulo one prime gives finite index over the integers, and any prime factor of that index would contradict full span at that prime.
Thus the coefficient group \(J\) of the minors after removal of \(cF^k\) is saturated even at primes dividing \(c\).
The monic factor \(F^k\) has degree \(D\), so the unrestricted lattice through degree \(b\) has basis \(Y^tF^k\) for \(0\le t\le s\), giving index \(c^{s+1}\) after scaling.

For (2) the change of coordinates over \(\mathbb Q(Y)\) acts on all determinants by one nonzero multiplier, preserving their dimension over \(\mathbb Q\).
Multilinearity permits the entire transformed rational span, also for an infinite allowed set.
Each successive coordinate image has dimension \(q_i\ge1\) because the coordinate vectors are present, and \(\sum_i q_i=h\).
Clearing a common denominator in each image gives a polynomial space with a basis of distinct leading degrees by elimination.
In triangular products, advancing one choice at a time through these bases raises the degree at infinity strictly, including for negative degrees.
The resulting \(h-r+1\) products are rationally independent, giving codimension at most \(s+r-h\) in dimension \(s+1\).
Smaller rank over the function field forces zero determinants.
This also covers \(r=1\) and gives no bound on the integral index of a restricted span.

### Example and slopes

The conjugate squares have sum seven and product one and remain distinct.
For \(b_1\ge2,\ b_2=0\), the minus image is spanned by \(1,x^2\) by the quadratic relation for \(x^2\), and the plus image contains \(1,x\).
Since \(x^2=3x-1\), the coordinate matrix of \(1,x^2\) in the basis \(1,x\) has determinant three.
The second displayed row maps to \(x^2+1-3x=0\), and the first lies in the kernel since \(F(x^2)=0\) and \(t+2\le b_1\).
Their determinant is \(-3Y^tF\) throughout the required range, including at \(b_1=2\).

The coefficient inner products of the shifted copies depend only on the shift difference because the entire supports fit within degree \(b\).
For a sublattice of rank \(q>0\), scaling by \(c\) multiplies the Gram determinant by \(c^{2q}\), hence the covolume by \(c^q\).
Division by \(c\) inverts this correspondence for all sublattices of \(\mathcal L\).
The slope shift is therefore \(+\log c\) in every positive rank, with no conclusion about semistability or sharpness of a separate discriminant estimate.

### Cost and quantifiers

At bounded degree the coefficient bound \(2\binom{n}{i}\) at degree \(n-i\) for \(M\le2\) gives finiteness, and the constant two is a competitor.
Thus failure of the unrestricted gap forces infinitely many strict decreases to zero in the positive minima over all degrees up to a bound.
Below \(\log 2\) the leading and nonzero constant coefficients have modulus one, a zero root is removable, and a proper factorization would give a lower-degree positive competitor by additivity.
After fixing the leading sign these minimizers are irreducible monic polynomials of degree at least two whose roots are units, and positivity excludes torsion.
If \(L=\mathbb Q(\alpha^n)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(L\) would give equal moduli on \(\alpha\).
For \(\gamma=\mathrm N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by summing the positive logarithms over embeddings.
The lower-degree unit \(\gamma\) contradicts strict decrease even for equality of the measures.
This verifies preservation for all positive powers on the records themselves.

At the first dyadic crossing \(1\le 2^j m(P)<2\), the powered conjugates are distinct, so \(m(F)=2^j m(P)\) with the full root count and \(j\to\infty\) as \(m(P)\to0^+\).
The tower in C147 v225 applies with prime two, including every later level.
For its multiplicity estimate, consecutive congruences give modulus \(2^{i+1}\) between levels \(i<l\), contributing \(d(i+1)\log 2\) or more to the log resultant because the monic irreducibles have distinct measures.
Writing \(D_0,H_0\) for the normalized degree sum and pair height there avoids confusion with \(D=kd\) here.
After cancellation the signed orders are \(a_i-a_{i+1}\) since squaring is unramified at the roots.
The positive tail sums to at least \(k\), and the earlier weighted negative part dominates \(j a_j-\sum_{i<j}a_i\ge k(j+1-D_0)\) by the degree budget.
The resulting lower bound \(dk^2(j+1-D_0)_+\log2\) compares with \(6dk^2D_0H_0\) from degree sum at most \(3kdD_0\) and pair integral at most \(2kH_0\).
The latter estimate uses invariance of circle probability under squaring and nonnegative measure of the cancelled integral factor.
The coprime resultant bound allows a constant row, and its auxiliary logarithmic error \(\log(2)/(2t)\) tends to zero at fixed rows.

For any nonzero integral multiple \(G\) of \(F^k\), the admissible triple \((k,G,1)\) of C147 v229 gives \(D_0=\deg G/(dk)\) and \(1\le m(F)\le H_0\le \log\ell(G)/k\) by divisibility and the circle supremum bound.
Hence \((j+1)\log2\le D_0(6H_0+\log2)\le(6+\log2)D_0H_0\), verifying the use of (8) without exact multiplicity or a restriction on cofactors.
By (1) every nonzero determinant gives such an integral \(G=\det U/c\), of degree at most \(b\) by the column bounds.
All \(H_l\) are positive, and convolution followed by summing over permutations gives \(1\le\ell(G)\le\prod_l H_l/c\).
Thus the logarithms used with the degree bound are nonnegative and both inequalities in (5) hold with the stated \(dk^2\) denominator.
The lower bound divided by \(j\) tends to \(\log2/(6+\log2)>0\), independently of the varying degrees, multiplicities and row choices.
The proposed \(o(j)\) estimate along an infinite subsequence of every shrinking record sequence would contradict this under failure of the gap.
The span and dimension conclusions leave the required bound on individual row costs open.

### Source scope

I found the fixed source support adequate for the uses below.
The earlier signed determinant, conductor, projection and annular estimates serve only as comparisons.
I checked the record argument and the tower specialization, including the coefficient congruence and the coprime Sylvester estimate at their used scopes.
The slope definition requires no filtration theorem, and the application needs neither reciprocity, the annular avoidance hypothesis nor the realization of optimized resultants.
I reused the recorded primary inspections for the one-variable logarithmic formula and boundary zeros and the recorded attributions for the matrix congruence and scalar factorization.
I did not re-audit the external works or the unrelated parts of the earlier Claims.
This is an independent proof review of the fixed intermediate result, with no full-chain review of either alternative of the Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v234.md#statement) | All unit and degree assumptions, residue and column bounds, the two image ranks, (1), the index and both alternatives for restricted rows in (2). |
| [Finding](#finding) | [Integral proof](../../claims/Yin_C_G0147_v234.md#proof) | The entire proof of (1) through integral generation and the exact index, including (3) and (4). |
| [Finding](#finding) | [Image ranks](../../claims/Yin_C_G0147_v234.md#the-two-images-and-the-case-of-deficient-rank) | Filtration, cyclicity and vanishing by evaluation, including zero column bounds. |
| [Finding](#finding) | [Integral factor](../../claims/Yin_C_G0147_v234.md#factoring-a-determinant-over-the-integers) | Splittings, the triangular basis and the rational calculation of the integral block determinant without stability of the larger image. |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0147_v234.md#the-remaining-minors-generate-every-coefficient) | Complementary choices, field induction, the empty minor and saturation at every prime. |
| [Finding](#finding) | [Restricted rows](../../claims/Yin_C_G0147_v234.md#restricted) | Both ranks, common determinant multiplier, rational span, triangular choices and the exact count in (2). |
| [Finding](#finding) | [Quadratic example](../../claims/Yin_C_G0147_v234.md#example) | Minimal polynomial of the squares, both images, index three and generators throughout the stated range. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v234.md#records) | Toeplitz Gram matrix, all sublattice slopes, normalized determinant, (5), the subsequence criterion and its limits. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v234.md#origin) | Scope of the question and mathematical comparisons only, with no reliance on a strategy or a development account. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual question on positive total logarithmic measures. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, leading coefficient, multiplicities, constants and unrestricted positive gap or arbitrarily small positive measures. |
| [Finding](#finding) | [Signed rows](../../claims/Yin_C_G0345_v468.md#statement) | Elimination for the two signed graphs and their prescribed powered factors as context only. |
| [Finding](#finding) | [Conductor](../../claims/Yin_C_G0147_v227.md#conductor) | Prescribed evaluations in the conductor computation as context only. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v231.md#section) | One projected polynomial evaluated at two powered generators as context only. |
| [Finding](#finding) | [Annular lattice](../../claims/Yin_C_G0147_v228.md#proof) | Covolume comparison via evaluation and discriminant as context only. |
| [Finding](#finding) | [Slope](../../claims/Yin_C_G0926_v1.md#statement) | Log covolume per rank in the real span of each nonzero sublattice. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all integer competitors, attainment, strict decreases, units and preservation of every power degree. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding count and total measure in (17)–(19), applied by contradiction at a strict record. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | First dyadic entry, degree and measure of the powered minimum only. |
| [Finding](#finding) | [Coefficient sum](../../claims/Yin_C_G0147_v229.md#statement) | Natural logarithms, coefficient one-norm and all nonzero integral multiples in (1). |
| [Finding](#finding) | [Necessary cost](../../claims/Yin_C_G0147_v229.md#records) | The triple with constant second row in (7) and the uniform inequality (8) for every eligible multiple. |
| [Finding](#finding) | [Pair integral](../../claims/Yin_C_G0147_v225.md#statement) | Probability arclength, total logarithmic measure and maximum of the two logarithms. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0147_v225.md#cost) | Divisibility and nondivisibility conditions and the two normalizations for the pair with second row one. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at prime two with all powered degrees preserved and coefficient six. |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Congruence, nonvanishing, cancellation, signed orders and the two bounds in (9)–(12) at prime two. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for powers of two on the full monic lists. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Companion matrix interpretation, local trace proof and attribution to Mazur and Petrenko, Theorem 1.1(ii), printed p. 184. |
| [Finding](#finding) | [Coprime resultant](../../claims/Yin_C_G0345_v366.md#statement) | Equation (1) with positive degree sum, including a constant row. |
| [Finding](#finding) | [Positive factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity and the zero-free analytic root for the Sylvester estimate. |
| [Finding](#finding) | [Sylvester columns](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncation, column norms, determinant and limit at fixed rows. |
| [Finding](#finding) | [Mahler formula](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable root product and normalized integral only, excluding the height identification. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded Part I, Section 1.2, (1.2) with monomials removed and integrable boundary logarithms. |
| [Finding](#finding) | [Scalar factorization](../literature/DR10/Yin_U001.md#dr10-u001) | Recorded scalar Fejér–Riesz attribution on the strictly positive branch only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent coverage of the slope definition in C926 v1 only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of (9) in C933 v35 and its relative norm argument. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm calculation in C231 v1, checked directly here. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent review of the record and first crossing in C147 v226. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of the coefficient norm and the argument for (8) in C147 v229, including extra factors. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the tower, multiplicities and resultant estimates in C147 v225. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the coefficient lifting and integral resultant in C911 v1. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent matrix congruence check and recorded primary inspection of the attribution. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent check of the scalar factor, normalized columns, limiting error and constant-row case. |
