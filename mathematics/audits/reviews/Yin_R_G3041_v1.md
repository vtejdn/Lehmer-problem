---
author: Yin
---

# Uniform common orders of minors in C1008 v9

## Finding

At 2026-12-31T05:15 UTC I independently reviewed the entire working C1008 v9 for Sheng Yin in a fresh delegated Codex context.
The SHA-256 of the file was `7BD3B5FF6C5A3688AA120780D3A0E4D104F40BA6D2A62EC4853E20404DF4BCE6`.
I had no role in developing the proof.
The assignment identified the objective and earlier adoptions, including both reviews of v7.
I formed my initial findings from the candidate, the common contract and the cited mathematical arguments, isolating C230 v1 (2) beyond the intervening decision.
I then compared the relevant input decisions, local source records and the relevant portions of R3037 and R3038.
The first 17,935 bytes of C1008 v7 have the SHA-256 recorded by both reviews.

I found no mathematical gap in (1) through (3) or in the strict record criterion.
For each sufficiently large degree the lists, rank and minor size are fixed before the choice of polynomial.
The signs can depend on that polynomial.
This finding covers the intermediate equivalence and leaves the uniform upper bound and both alternatives of the common Task open.

### Rank and divisibility

Write \(s=n-r\).
In the localization of \(\mathbb Q[z]\) at \((P)\), an \(s\)-rowed pivot minor nonzero modulo \(P\) is a unit.
Each entry of the Schur complement is its bordered minor divided by that unit, up to a permutation sign.
Thus all \(r\) factors in every determinant term of the complement belong to \((P^j)\), giving order at least \(rj\).
Clearing denominators prime to \(P\) preserves the order.
Gauss's lemma applies to every power of the primitive \(P\), so rational polynomial divisibility of an integral determinant or minor gives integral divisibility.
For the converse, every nonzero term of an \((s+1)\)-rowed minor of \(\operatorname{diag}(I_s,C)\) uses an entry of \(C\).
Multiplication on either side by a polynomial matrix expresses each new minor as a polynomial combination of old ones by multilinearity and alternation.
Polynomial inverses therefore transfer the divisibility back, and reducing the equivalence modulo \(P\) preserves rank exactly \(s\) when \(C\equiv0\).

On the unit circle the row Gram matrix at an invertible point has diagonal \(n\), giving \(|\det M|^2\le n^n\).
The bound extends to singular points by vanishing.
Removing a power of \(z\) before applying centered Jensen preserves the boundary modulus, and unit circle zeros give integrable logarithms.
The resulting root sum includes the leading coefficient, so additivity and the nonnegative measure of the integral cofactor give \(rj\mu\le n\log(n)/2\).
This also bounds the maximum when a witness exists, and the stipulated empty case satisfies the bound.

### Volume and uniformity

The rows of \(E\) evaluate divided derivatives through order \(u-1\), hence annihilate every shift.
The least possible total degree of the deformation parameter in each block is \(\binom u2\), since a repeated derivative row vanishes in the determinant.
Cancelling the common within-block Vandermonde factors gives the first square determinant \(\Delta^{u^2}\), where \(\Delta=\prod_{i<i'}(\beta_{i'}-\beta_i)\).
For \(\Delta^2\), the elementary symmetric product cancelling a leading monomial uses \(b_1\le 2d-2\) factors, each of separate degree at most one.
Subtraction preserves that bound on each variable and decreases the leading monomial within a fixed total degree.
Viète's formulas now give \(a^{2d-2}\Delta^2\in\mathbb Z\setminus\{0\}\), including the empty product for \(d=1\).

The last \(t\) rows of \(W\) form an upper triangular block with diagonal \(a^u\).
Writing \(E_0\) for the first \(du\) columns, the normalized pair is \(\binom{B}{I}\) and \((I,-B)\), with \(B\) real even for complex roots.
Eliminating the two identity blocks in opposite orders gives equality of the normalized Gram determinants.
Undoing the normalizations gives \(V=|a|^{ut}\sqrt{\det(EE^*)}/|\det E_0|\).
Full row rank allows the singleton Gram bound.
The row estimate follows from \(\binom ej\le L^j\) and the \(L\) coordinates, including the divided derivative at zero.
Summing \(j+1/2\) gives \(u^2/2\) per root.
The exponent of \(|a|\) is at most \(ut+(d-1)u^2=u(L-1)-u(u-1)\), which proves (4) since \(|a|\ge1\).

Return to a primitive irreducible \(P\) of sufficiently large degree with \(0<\mu\le1\).
Each root has degree \(d\), is nonzero and has infinite order, since a root of unity would force \(P\) to divide a polynomial \(z^k-1\) of measure zero.
Voutier's total log bound gives (5) after choosing the sign of the primitive minimal polynomial to make its leading coefficient positive.
Put \(X=n\log n/(2\mu r)\).
Then \(\log n=2l+18h+O(1/n)\), \(r\sim d l^9/h\) and \(L\sim d^2 l^{17}/(2h)\).
The floor in \(u\) costs at most one in \(\mu u\), so \(\mu u\sim d l^{10}h\) uniformly.
Using \(\mu^{-1}<4l^3/h^3\) once gives \(u\ll d l^{13}/h^2\) and \(du/L\ll 1/(l^4h)\).
Another use with \(\log L=O(l)\) gives \(du\log L/(L\mu)\ll h^{-4}\).
Thus \(t\sim L\) and \(u/r\gg l h^2\).

In the real image of \(W\), the cube of side \(2V^{1/t}\) has volume \(2^tV>V\).
Overlap after translation into a fundamental domain gives a nonzero lattice difference of norm at most \(2\sqrt t\,V^{1/t}\), hence a nonzero integral multiple of \(P^u\).
Dividing the first bound of (7) by \(\mu u\) gives
\[
  1+\frac{du-1}{t}+\frac{du\log L}{2t\mu}
    +\frac{\log(2\sqrt t)}{\mu u}=1+O(h^{-4}).
\]
Here the final term is \(O(1/(d l^9 h))\).
The powers in both arrays cost at most \(r\log L=O(\mu u/h^2)\) in logarithmic size.
All constants are independent of \(P\).

### Binary equations and transpose

In v7 the sign block remaining after deletion of the first row and column has column sums \(-1\) and Gram matrix \(qI-J\), giving the binary Gram matrix \(b(I+J)\).
The balancing variable kills the \(J\) term.
Eliminating the auxiliary variables first leaves unit triangular successor equations in digit order, even when a successor appears among the sources of its own group.
The cost \(rm+q\lceil rm/(q-2)\rceil\) differs from \(2rm\) by at most \(2rm/(q-2)+q\).
Signed sums at each bit and successive doublings use \(O(\log q)\) variables per form with an absolute constant, including a fresh output for a zero form.

For \(T=-SA^{-1}B\), the transposed system has \(v'=-A^{-\mathsf T}S^{\mathsf T}w\), hence \(B^{\mathsf T}v'=T^{\mathsf T}w\).
The new input columns are separate from the internal columns, so transposition preserves binary entries.
A negative sum followed by one sign change costs two variables per fresh output.
For \(V^{\mathsf T}w=0\) the \(r\) closing rows directly balance the \(r\) free inputs.
The \(L\) rows for \(w\) each introduce one variable.

The digit lengths give strict bounds even at exact powers of \(b\).
Since \(n/(2l)<q\le n/l\), the relative cost of replacing \(\log b\) by \(\log n\) is \(O(h/l)=o(h^{-2})\).
It follows that \(m_U+m_V\le 2+(\mu u/\log n)(1+O(h^{-2}))\).
Thus \(r(m_U+m_V)/q=O(1)\), and \(r+L+q+L\log q=O(n/h)\).
The leading term in (9) is bounded by \(n(1-h^{-1/2})(1+O(h^{-2}))\) apart from the \(O(r)\) rounding cost.
The remaining space is at least \(n/(2\sqrt h)\) eventually, enough for both extra rows and columns.

### Exact lists and orders

The internal block is triangular by groups with invertible constant diagonal blocks, including the identity on the \(w_e\).
Its inverse is polynomial, so clearing both sides leaves the negative Hankel block by equivalence over \(\mathbb Q[z]\).
At a root \(\alpha\), write \(K=\operatorname{ord}_\alpha F\ge u\).
In \(z=\alpha\exp x\) the orders of the first \(r\) successive derivatives are \(K-i\) for \(0\le i<r\).
Factoring the powers from columns and rows leaves a leading determinant of falling factorials at these distinct integers times nonzero leading coefficients.
The falling factorials are monic in successive degrees, giving a nonzero Vandermonde determinant and order \(r(K-r+1)\).
This verifies nonvanishing with the actual \(r\).
Each Euler differentiation loses at most one copy of \(P\), so the entire block vanishes modulo \(P^{u-2r+2}\).

Before conversion we assign exponent one to all \(L\) rows defining \(w_e\), including the constant row at \(e=0\), and zero to every other row.
The distinct \(y_e\) columns give each positive exponent once even if the corresponding coefficient vanishes.
After padding, the two extra rows have types zero and one and the two extra columns have exponent zero.
Subtracting the matching row produces the factor \(-2\) on the padded block and clears its upper right corner.
The lower right block has determinant \(-2\), so column operations clear the lower left over \(\mathbb Q[z]\).
Both factors are units there and after reduction modulo \(P\).
Permutations give the prescribed lists and the earlier minor argument gives (1).
In fact \((u-2r+2)/X=1-h^{-1/2}+O(1/(l h^2))\) uniformly, so the common exponent is positive eventually and (2) follows.

### Reversal and source scope

The monic factor theorem and reduction modulo two force both constant terms in a putative proper factorization of \(z^d-2\) to be even, contradicting its constant term.
All roots have modulus \(2^{1/d}\), so \(\lambda_d\le\log 2\).
The coefficient bound \(2^d\exp(1)\) follows termwise by including the leading coefficient, and gives a finite nonempty positive range below one at each degree.
Applying the lower estimate to a minimizer and the upper estimate to every positive measure gives (3).
Content of modulus greater than one contributes at least \(\log 2\).
The primitive linear polynomial \(z-2\) already realizes that measure, while constants of modulus one and powers of \(z\) contribute zero.
Additivity over primitive irreducible factors therefore identifies the full infimum with \(\inf_{d\ge1}\lambda_d\).
If this vanishes, finite initial ranges have positive minima and strict drops occur at unbounded degrees with minima tending to zero.
At those very minimizers (2) forces \(J_d(P)/(\sqrt n\,h\log n)\) to diverge since \(r\sim\sqrt n/h\).
A positive gap gives a uniform bound for all inputs by the upper estimate.

I checked the attributions against the cited local inspection records without reopening the original editions.
I found them adequate at the scopes below.
I accepted Voutier's Theorem, the positive definite Gram comparison and centered Jensen at statement and applicability level.
The root sum is the deduction recorded under Den09 from Hay59.
Mat96 supplies the normalized convention, Smy08 the discriminant convention and Mil22 the symmetric elimination step.
The determinant expansion, discriminant integrality and strict lattice overlap are checked above.
The strict comparison in Fuk19 on the unit lattice transfers by an invertible linear change of coordinates.
Con26d is used in its monic form.
I did not re-audit the original source proofs or use any earlier review as a verdict on v9.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1008 v9, context](../../claims/Yin_C_G1008_v9.md#origin) | I checked the change from a fixed polynomial to lists fixed by degree. |
| [Finding](#finding) | [C1008 v9, statement](../../claims/Yin_C_G1008_v9.md#statement) | I checked the family, exact rank, integer minors, maximum, uniform range and both gap criteria. |
| [Finding](#finding) | [Local reduction](../../claims/Yin_C_G1008_v9.md#minors) | I checked the bordered minors, determinant exponent and transfer back through polynomial equivalence. |
| [Finding](#finding) | [Shift volume](../../claims/Yin_C_G1008_v9.md#volume) | I checked (4) including the discriminant, both complementary blocks and the leading coefficient. |
| [Finding](#finding) | [Uniform choice](../../claims/Yin_C_G1008_v9.md#uniform) | I checked (5) through (7), the floors and both coefficient arrays. |
| [Finding](#finding) | [Transpose](../../claims/Yin_C_G1008_v9.md#transpose) | I checked the binary transpose, fresh variables, closing equations and all terms in (8) and (9). |
| [Finding](#finding) | [Simultaneous orders](../../claims/Yin_C_G1008_v9.md#orders) | I checked the residual determinant, exponent counts, constant pivots, exact rank and (10). |
| [Finding](#finding) | [Degree minima](../../claims/Yin_C_G1008_v9.md#gap) | I checked attainment, (3), strict records and the reversal for all integer polynomials. |
| [Finding](#finding) | [C1008 v7, statement](../../claims/Yin_C_G1008_v7.md#statement) | I checked the normalization and the scope of the earlier limit. |
| [Finding](#finding) | [C1008 v7, upper bound](../../claims/Yin_C_G1008_v7.md#upper) | I checked the circle bound, primitive division, exclusion of torsion and reduction of the infimum. |
| [Finding](#finding) | [C1008 v7, multiple](../../claims/Yin_C_G1008_v7.md#multiple) | I used the strict cube comparison with the new volume in (4). |
| [Finding](#finding) | [C1008 v7, Hankel matrix](../../claims/Yin_C_G1008_v7.md#hankel) | I checked (5) and the nonvanishing proof for the new rank parameter. |
| [Finding](#finding) | [C1008 v7, equations](../../claims/Yin_C_G1008_v7.md#equations) | I checked signed forms, distinct variables and block elimination. |
| [Finding](#finding) | [C1008 v7, digits](../../claims/Yin_C_G1008_v7.md#digits) | I checked (6) through (8) with varying group size and two different digit lengths. |
| [Finding](#finding) | [C1008 v7, signs](../../claims/Yin_C_G1008_v7.md#signs) | I checked padding, row subtraction and the two constant pivots. |
| [Finding](#finding) | [C1008 v7, decision](../../claims/Yin_C_G1008_v7.md#decision-sharp-order) | I compared the selected proof sections and the scope of its two reviews. |
| [Finding](#finding) | [C1008 v4, Wronskian](../../claims/Yin_C_G1008_v4.md#orders) | I checked the falling factorial determinant in (12). |
| [Finding](#finding) | [C1008 v4, successive derivatives](../../claims/Yin_C_G1008_v4.md#trigger) | I checked the order computation for a nonzero root used through v7. |
| [Finding](#finding) | [C230 v1, formula (2)](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the general divided derivative identity after transposition and specialization to equal multiplicities. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the divided derivative convention recorded for the Russian edition, pp. 416–417, Lemma 4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant convention recorded for Section 9 of the v2 preprint. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked the recorded integer coefficient version of Theorem 5.36 and the leading monomial subtraction on pp. 100–101. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the v2 Theorem 1.1 singleton comparison for both positive definite Gram matrices. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the recorded Theorem in Section 1 of the author edition for a nonzero algebraic number of degree at least two and infinite order. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic formulations of Theorems 2.1 and 4.1 on pp. 2–4 at the prime two. |
| [Finding](#finding) | [Den09, measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized logarithmic integral in Section 1 of the preprint. |
| [Finding](#finding) | [Den09, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and zeros at the origin. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the recorded treatment of boundary zeros in Part I, Section 1.2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content argument of Lemma III.6.11 over the integers. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the attribution of the strict volume comparison in Section 1.3, pp. 10–11. |
| [Finding](#finding) | [R3037](Yin_R_G3037_v1.md#finding) | I compared the v7 proof digest and the source checks for the Gram and volume inequalities. |
| [Finding](#finding) | [R3038](Yin_R_G3038_v1.md#finding) | I compared the same digest, the complex Gram hypothesis and the distinction between the unit lattice theorem and Problem 1.13. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked that the cited continuation identifies the unchanged individual objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the primitive normalization and unrestricted infimum. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain and both alternatives for the equivalence alone. |
