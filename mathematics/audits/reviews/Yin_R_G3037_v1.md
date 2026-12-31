---
author: Yin
---

# Sharp factor multiplicities in signed monomial determinants

## Finding

At 2026-12-31T04:57 UTC I independently reviewed the entire working [C1008 v7](../../claims/Yin_C_G1008_v7.md#statement) for Sheng Yin.
The SHA-256 of the reviewed file was `CCB326D085FC54538E819D6FF399F4294C391B04ED8ED9670C0180BC1E2A69FB`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment identified the fixed inputs and supplied adoption metadata for earlier work.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the cited source evidence, the applicable input decisions and the relevant portions of R3035 and R2041.
I found no mathematical gap in (1)–(3) or in the construction proving them.
This finding covers the intermediate claim only.

### Upper estimates and the domain of the infimum

The constant sign example has determinant \((-2)^{n-1}\) after subtraction of its first row from the others and allows all exponents to be zero.
Thus even the restricted set of admissible powers contains zero.
At every nonsingular specialization on the circle, the row Gram matrix is positive definite with diagonal \(n\), so its determinant is \(|D|^2\le n^n\).
The same inequality holds at a singular specialization.
Removing a power of \(z\) preserves the boundary modulus and gives a nonzero center value for Jensen's formula.
Logarithmic singularities at boundary roots are integrable.
The probability mean retains \(\log|c|\) for the leading coefficient \(c\) and counts each root with multiplicity.
Consequently \(k\mu\le m(D)\le n\log(n)/2\) by additivity and nonnegativity for the nonzero integral quotient.
This bounds the nonempty set of integer exponents and proves the upper bound also for unrestricted nonnegative integer exponents.

For an irreducible primitive factor with nonzero constant term, measure zero forces monicity up to sign and all roots in the closed disk.
The nonzero integral constant term forces every root to have modulus one.
For each positive power the elementary symmetric functions of the powered roots are integral by symmetry over \(\mathbb Z\) and bounded by the corresponding binomial coefficients.
Only finitely many monic polynomials occur, so each nonzero root has two equal positive powers.
Conversely an irreducible factor with a torsion root divides some \(z^h-1\) and has measure zero.
Separability in characteristic zero identifies the order at a nontorsion zero with the exponent of its primitive minimal polynomial.
For any primitive divisor, including a power of \(P\), write a rational quotient as a reduced scalar times a primitive integral polynomial.
Primitivity of the product forces the denominator of the scalar to be one.

Let \(\lambda_*\) denote the infimum over the primitive irreducibles of positive measure with nonzero constant term.
Inclusion gives \(\lambda\le\lambda_*\).
On factoring an arbitrary integral polynomial of positive measure, any factor of this kind contributes at least \(\lambda_*\), and powers of \(z\) contribute zero.
If the content alone contributes positive measure, its absolute value is at least two, giving at least \(\log 2=m(z-2)\ge\lambda_*\).
This includes constants and proves \(\lambda\ge\lambda_*\).

### Volume and integral divisibility

Multiplication by \(P^u\) is injective on the \(t\) coefficient coordinates, and its image lattice has rank \(t\) and covolume \(V\) in its real span.
At every intermediate linear factor the possible rows for column \(j\) are \(j,j+1\).
Distinct matched rows must increase strictly with the columns, so each minor has at most one contributing product.
Each dimension of the exterior matrix is at most \(\binom Lt\), giving the claimed norm bound by summing squared absolute entries and taking a square root.
The scalar leading coefficient contributes \(|c|^{ut}\) on the exterior product.
Complexification preserves the Gram determinant of the final real columns.
Thus the excess in \(\log V/t\) over \(u\mu\) is at most
\[
 \frac{(du)^2}{t}\log\frac{\mathrm e L}{du}
 =O_P\left(\frac{u\log l}{l^2}\right)=o_P(u).
\]
The cube has volume \(2^t V\), so translation into a half-open fundamental cell gives overlap from distinct lattice translates.
Two original cube points over the same point of the cell differ by a nonzero integral combination of the coefficient shifts with Euclidean norm at most \(2\sqrt t\,V^{1/t}\).
The coefficient maximum is bounded by that norm and \(\log(2\sqrt t)=o(u)\), proving (4) with an integral multiplier.

In (5) the entry in position \(i,j\) is \(\sum_e f_e e^{i+j}z^e\), including the constant term under the stated convention.
If the actual support size were at most \(K\), the initial Euler derivatives at \(\alpha\ne0\) would give a square invertible Vandermonde system annihilating the nonzero weighted coefficients.
In \(z=\alpha\exp x\) the column orders are \(K-j\) for \(0\le j<r\).
Removing \(x^{K-j}\) from column \(j\) and \(x^{-i}\) from row \(i\) leaves a constant term determinant given by the nonzero leading coefficients times the Vandermonde on the distinct orders, since falling factorials are monic.
This proves nonvanishing and order \(r(K-r+1)\).
For a root of multiplicity \(h\) the excess over \(hr(u-r+1)\) is at least \(r(h-1)(r-1)\).
This accounts for all repeated roots together, and division over \(\mathbb Q\) followed by the primitive product argument gives the claimed integral divisibility even for nonmonic \(P\).

### Simultaneous equations and the determinant

A negative subset sum uses a fresh variable and each selected column once.
Separate positive and negative subsets, fresh copies for doubling and a zero variable for an empty sum give the asserted bounded cost per bit, independently of the length of the form.
The resulting defining block is unit triangular.
The recursion for \(H\) doubles the squared column norm and preserves orthogonality.
Using the column sums of \(H_0\) gives \(4A^{\mathsf T}A=(q-1)J+2J+qI-J=q(I+J)\).

For (7) the \(x_{i,j}\) are distinct formal coordinates before substitution, with \(x_{i,0}\) the original input.
Their solved values need not be independent.
Each source occurs once in its group list, zero padding contributes no column, and the balancing coordinate is fresh.
Each row of \(w+Av=0\) has one new \(w\) coordinate and a subset of distinct coordinates of \(v\).
Each successor row contains only its successor and distinct \(w\) coordinates.
Even when the successor is a source in the same group, it has no second occurrence in that row.
Holding all \(x_{i,j}\) formal, the balancing equation and the \(w\) equations have a unit triangular block.
Substitution gives \(Jv=0\) and \(A^{\mathsf T}w=-bv\), hence exactly \(x_{i,j+1}-bx_{i,j}=0\) on the occupied positions.
There is one such row per successor, giving a second unit triangular block in increasing \(j\).
The determinant is therefore a unit up to permutations for any grouping, including a partial last group.
The exact count is \(rm+q\lceil rm/(q-2)\rceil\).
The strict bound \(\max|U_{ei}|<b^m\) permits the \(m\) signed digits even at a power of \(b\) under the chosen floor convention.
Each of the \(L\) forms in the distinct positions with \(j<m\) costs \(O(\log q)\), and unused final successors keep their defining pivots.

Each row of (9) has exponent one and exactly two occupied columns, the fresh \(w_e\) of exponent zero and \(y_e\) of exponent \(e\).
Every other row has exponent zero, so every occurrence of \(y_e\) there has constant coefficient.
This works also for \(e=0\) and zero output forms.
The \(r\) final rows close exactly the \(r\) input columns.
Block elimination by row subtraction gives the remaining matrix \(-V_0^{\mathsf T}\operatorname{diag}(z^e)U=-C\), with all eliminated blocks of determinant one up to sign.
Identity padding preserves this determinant up to sign.
Since \(B_{ij}\) is zero or \(E_{ij}\), the entries of \(E-2B\) have exactly the allowed signs.
Subtracting the matching new rows leaves \(-2B\) and a zero upper right block, while the two new columns have exponent zero and the lower right determinant is \(-2\).
The resulting factor \((-2)^{N+1}\) preserves divisibility and nonvanishing.

### Cost, all sizes and the two limits

Since \(r\log L=o(u)\) and \(\log b=2l-10\log l+O(1)\), the digit count satisfies \(m\le(\mu/2+o_P(1))u/l\).
In (10) the terms \(rm/q,q,L\log q,r,r^2\log L\) respectively have orders at most \(O_P(l^5), O(u^2/l^{10}), O_P(ul^3), O(u/l^4), O_P(u^2/l^7)\).
Each is negligible compared with \(ru/l\sim u^2/l^5\).
This gives the leading constant \(\mu\) including the two extra rows.
As a check on the reverse cost, the unpadded signed size \(s=N_u+2\) must satisfy \(s\log s\ge2\mu r(u-r+1)\) by the upper estimate.
Using \(\log s\le 2l+O_P(1)\) recovers \(s\ge(\mu-o_P(1))u^2/l^5\).

For fixed \(\varepsilon>0\), the comparison function \((\mu+\varepsilon)u^2/l^5\) increases for \(u\ge20\), tends to infinity and has consecutive ratio tending to one.
The maximal choice places every sufficiently large \(n\) between consecutive values.
The slack ensures \(N_u\le n-2\), allowing identity padding to \(n-2\) before the sign construction.
Both the number of rows of exponent one and the largest column exponent are at most \(L+1=O_P(ul^2)\).
The allowance \(\sqrt n(\log n)^5\) has order \(ul^{5/2}\).
Now \(r(u-r+1)\sim u^2/l^4\) and \(n\log n\sim2(\mu+\varepsilon)u^2/l^4\).
The lower limit of \(2R_n(P)/(n\log n)\) is at least \(1/(\mu+\varepsilon)\) even under (2).
Sending \(\varepsilon\) to zero and applying the upper bound proves (1).

In all three classes each fixed eligible irreducible \(Q\) gives \(\liminf 2M_n/(n\log n)\ge1/m(Q)\) by taking any one of its roots.
Taking the supremum afterwards gives \(1/\lambda\), including divergence to infinity when \(\lambda=0\).
For \(\lambda>0\) the upper estimate for the minimal polynomial of each nontorsion zero gives the matching bound for every \(n\).
The bound in the equivalence must be uniform in the point and the determinant.
A constant depending on the point already follows from its minimal polynomial whenever it can be a zero.
The auxiliary equations go beyond the direct representation in C1008 v4 (5).
The construction presupposes \(P\) and supplies neither a uniform gap nor a sequence of positive measures tending to zero.

### Source scope

I checked the cited local source records and the applications at the passages bound below.
I accept the stated external inputs at those scopes on the recorded edition and passage checks.
I did not reopen the original publications or independently audit their proofs.
Den09 supplies the normalization, and Hay59 (1.2) supplies the centered identity used in the local root calculation.
The normalized height issue and the malformed general display recorded in those audits do not affect these uses.
Mil22 supplies the symmetric polynomial step in the local proof of the zero-measure case of Kronecker's theorem.
The precise attribution for that case is available through R3035 and the cited MV226 passage.
The strict volume comparison is proved locally, with C147 v227 serving as a comparison for a different lattice.
All new determinant and limit arguments were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1008_v7.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v7.md#statement) | I checked all hypotheses, the maximum, the three determinant classes, both limits and the uniform equivalence. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G1008_v7.md#upper) | I checked the Gram estimate, primitive divisibility, zero-measure case, content and infimum. |
| [Finding](#finding) | [Small multiple](../../claims/Yin_C_G1008_v7.md#multiple) | I checked the exterior norm, volume error, strict overlap and integral coefficients in (4). |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G1008_v7.md#hankel) | I checked (5), the actual support size, nonvanishing and simultaneous orders at all roots. |
| [Finding](#finding) | [Linear equations](../../claims/Yin_C_G1008_v7.md#equations) | I checked distinct columns, binary sums, empty forms, doubling and block elimination. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G1008_v7.md#digits) | I checked (6)–(8), formal variables, partial groups, unit pivots and the exact count. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G1008_v7.md#size) | I checked the exponent assignments, square system, determinant and every cost term in (9)–(10). |
| [Finding](#finding) | [Signs and padding](../../claims/Yin_C_G1008_v7.md#signs) | I checked the constant factor, padding for every large size, (2) and the limiting constant. |
| [Finding](#finding) | [Limits of the result](../../claims/Yin_C_G1008_v7.md#limits) | I checked the uniformity required and the scope of the comparison with the direct Hankel representation. |
| [Finding](#finding) | [C1008 v4 statement](../../claims/Yin_C_G1008_v4.md#statement) | I checked the scope of (5) and the hypotheses and order in (7). |
| [Finding](#finding) | [C1008 v4 sign example](../../claims/Yin_C_G1008_v4.md#signs) | I checked the nonsingular constant sign matrix in every size. |
| [Finding](#finding) | [C1008 v4 orders](../../claims/Yin_C_G1008_v4.md#orders) | I checked the monic falling factorial evaluation and the order formula (12). |
| [Finding](#finding) | [C1008 v4 common derivatives](../../claims/Yin_C_G1008_v4.md#trigger) | I checked the specialization to the true support of the multiple and its successive Euler derivatives. |
| [Finding](#finding) | [C147 v227 lattice](../../claims/Yin_C_G0147_v227.md#lattice) | I compared the strict lattice difference argument only. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, §1, pp. 1–2 for the natural logarithm and probability arclength. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derived one-variable formula including the leading coefficient and zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR edition, Part I, §1.2, (1.2) for the nonzero center and boundary zeros. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked arXiv v2, Theorem 1.1 for singleton blocks of the positive definite row Gram matrix. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 on printed page 100 over the integers for the powered roots. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pp. 162–163 for content and the denominator argument. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the attribution of the strict volume comparison to the Spring 2019 notes, §1.3, Theorems 1.3.1–1.3.2. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the closed disk case with nonzero constant term cited by R3035 for attribution. |
| [Finding](#finding) | [C1008 v4 decision](../../claims/Yin_C_G1008_v4.md#decision-tensor-and-wronskian) | I checked the selected sign and Wronskian inputs after forming my findings. |
| [Finding](#finding) | [R3035](Yin_R_G3035_v1.md#finding) | I checked the scope of the earlier sign, order, Vandermonde, Gram and zero-measure evidence. |
| [Finding](#finding) | [C147 v227 decision](../../claims/Yin_C_G0147_v227.md#decision-integral-principal-parts) | I checked the selection of the strict volume passage for comparison. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | I checked only the earlier scope for the lattice comparison and its attribution. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited individual decision as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted polynomial domain with the stated equivalence. |
