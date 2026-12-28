---
author: Yin
---

# Entry growth for a prescribed lattice with one prime cyclotomic factor

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:51 UTC I completed an independent review for Sheng Yin of the entire [C959 v10 submission](../../claims/Yin_C_G0959_v10.md#statement) before assessment.
The SHA-256 digest was `66152E4DF00B50A1BBED81060A27F00E5245D29A80BD14530D0068AA29F023AF`.
I worked in an isolated Codex context outside proof development, with no draft, proposer discussion or author defense.
I formed and reported my initial findings from the submission and its mathematical inputs before consulting dependency decisions and earlier review findings.

**The proof establishes the separation for the two prescribed lattices, uniformly in the ambient dimension for the lower bound.**
For every sufficiently large odd prime \(p\) the prime construction supplies a suitable \(q\).
In fact every prime \(q>4^{3p^2}\) with odd order of \(p\) modulo \(q\) works.
Each test admits the indicated realizations, with separate choices allowed.
The common total logarithmic measure is fixed and positive, so this gives no conclusion about shrinking measures or the choice of a lattice for the double construction.

### The cyclic lattice and the two forms

A prime divisor \(q\) of the geometric sum cannot divide \(p\), and if it divided \(p-1\) it would divide \(\ell\), impossible since \(\ell>p\).
Thus the order is \(\ell\) and \(q\ge\ell+1\).
Odd order separates the orbits of \(i\) and \(-i\) away from zero.
Frobenius invariance and the \((q+1)/2\) distinct specified zeros give a cyclic code of dimension \((q-1)/2\).
The zeros of the two factors in \(u(X)v(X^{-1})\) cover every root of the separable polynomial \(X^q-1\).
The constant coefficient modulo this polynomial is the dot product.

For \(2\le w\le 3p^2\), the strict inequality \(4^w<q\) gives two distinct residues \(t\) whose points lie in the same box.
Their difference is invertible modulo \(q\), so the new representatives are distinct and in \((-q/4,q/4)\).
All their differences lie in an interval of length \(q\) with both endpoints excluded.
The largest difference therefore remains unique modulo \(q\), contradicting the vanishing autocorrelation.
Weight one is excluded by the zero at \(1\).
Reduction of \(H\) surjects onto the sum-zero hyperplane, giving index \(p^{(q-1)/2}\) before scaling.
The square of this index cancels the determinant factor \(p^{-(q-1)}\), while orthogonality modulo \(p\) ensures integrality.
Nonzero residues have squared norm greater than \(3p\) after scaling, and \(\sqrt p(e_1-e_2)\) attains the minimum \(2p\) in the zero residue class.

The order-\(q\) shift acts trivially on the prime-order discriminant group since its automorphism group has order \(q-1\).
The image of the dual under \(I-A_1\) lies in the lattice and has its covolume because \(\Phi_q(1)=q\).
Hence \(K_1^{-1}\) is integral unimodular, and the adjoint identity gives \(K_1^\top=G_1-K_1=-K_1 A_1\).
The systematic coordinates exist by choosing independent coordinate functionals on the code.
Both displayed changes of basis have entries bounded by \(\sqrt p\), including the inverse by direct multiplication.
Since \(p<q\), the Gram matrix, its inverse and every shift power have entries \(O(q^3)\).
The weighted sum for \((I-A_1)^{-1}\) follows by telescoping and costs at most another factor \(q\).
Allowing a further factor \(q\) for the number of terms in each matrix product gives the absolute exponent \(C_0=8\) for all six matrices.

In the tree determinant the only off-diagonal cycles are transpositions, each contributing \(-X\).
The diagonal term at the center and its three possible transpositions give the printed expansion with ascending coefficients \((1,1,0,-1,-1,-1,-1,-1,0,1,1)\).
The nine vertices off the center span a positive space at \(X=1\), and the determinant is \(-1\).
The direct sum has order \(q+9\), determinant \(-q\) for \(G\) and exactly one negative direction.
The identity \(KA=-K^\top\) implies \(A^\top K A=K\).
The characteristic polynomial \(P\Phi_q\) is squarefree since the irreducible Salem polynomial has positive measure.

### The lower bound for all embeddings

The saturation index of the positive block has square dividing \(q\), hence is one even in a nonminimal realization.
The orthogonal decomposition and coprimality give real image exactly the span of that block for
\[
g(M),\qquad g=1-X^2-X^3+X^8+X^9-X^{11}.
\]
Integral images therefore belong to \(L\).
Take \(q-1\) independent image columns and \(s=\lfloor p/144\rfloor\), positive for sufficiently large \(p\).
The label at time zero allows the selected axes to include the negative axis.
For a collision, every \(M^j x\) through \(j=11\) lies in the positive coordinate space and has Euclidean norm at most \(2\sqrt s\).
Independence gives \(g(M)x\ne0\), whereas its squared norm is at most \(4\cdot 6^2s\le p<2p\).
This adapts the method of v9 directly without its periodic-iterate or metric hypotheses.

For last entry \(a\), the block diagonal part has operator norm \(\lvert a\rvert\) and the off-diagonal part has norm \(\sqrt{a^2-1}\) by the row and column isometry equations.
Thus \(\|M\|_2\le2B\) independently of dimension.
The twelve integral labels give
\[
s\log((q-1)/s)\le 132\log B+6\log s+O(1).
\]
Here \(B\ge1\), \(s\asymp p\) and \(\log s=o(\log q)\), proving the asserted lower bound without any restriction on \(c\).

### The two tests and the bounded comparison

For \(R=P\) or \(P\Phi_q\), the power-sum matrix in v7 is congruent via the invertible Vandermonde matrix to the permutation of inverse conjugation.
Its only two-cycle is the real Salem pair, so \(a=r=1\) in the notation of that test and the exponent of \(X+1\) is zero.
Neither polynomial has a root at either endpoint \(1,-1\).
The graph displacement is integral by unimodularity of \(K\).
The fixed second graph supplies all first-coordinate lifts, and each removed fixed unit line preserves the moving lattice and the remaining lift property.
The \(n-1\) steps each add three dimensions net, followed by one positive line and four frame coordinates, giving \(5n+2\).

On the paired eigenlines with eigenvalues \(\lambda,\lambda^{-1}\), \(\lambda>1\), the real target has normalized compression \((\lambda+\lambda^{-1})/2\).
For the powers rule \(j=2\) works since \(2-\lambda-\lambda^{-1}<0\).
The added positive cyclotomic summand is perpendicular to these lines.
The coefficient of degree fourteen in v7 is a nonzero scalar multiple of the sum of the target input and its added fixed unit vector.
Rational reflection approximation preserves the required squares, and common denominator multiples make the seven factors integral with bounded lower coefficients in the frame polynomial.
Both filters kill the fixed addition, so the limiting negative line gives \(c\to\log\lambda=\mu>0\).
Integral conjugation transports the embedded lattice along with the action.

For \(H\), fix the size-\(52\) model for each test before choosing \(p,q\).
The positive \(q\)-cycle adds \(\Phi_q\) and one fixed direction, acts as prescribed on \(H\), and leaves the filtered negative vector unchanged.
There are \(4q-5\) further positive fixed coordinates available to reach \(5n+2\).
The two final characteristic polynomials are both \((X-1)^{4n+2}P\Phi_q\), while the entries in the second construction remain uniformly bounded.

### Evidence and limits

I checked the selected v7 and v9 decisions and the applicable bindings of R2473 and R2475.
I verified both recorded digests using LF line endings and one terminal newline, stopping before the assessment in v7 and before the later attribution section in v9.
I used the reviewed graph and frame constructions at the interfaces checked above and only the sparse collision method from v9.
I did not recheck their unrelated general infimum, entropy or asymptotic results.

I verified the cited editions and passages in the local originals.
I accept the first row and guide to Table 6 of McMullen on printed p. 180 for the irreducible Salem polynomial and Fukshansky's Theorem 3.3.5 on printed p. 51 for \(m-1>0\), with zero handled separately.
I did not audit the external proofs or the full Coxeter classification.
Theorem 4.2 of Dicuangco, Moree and Solé on p. 7 applies with length \(q\), alphabet size \(p\) and multiplier \(-1\).
The Euclidean pairing is proved locally.
Equation (20) of Huang and Narayanan on pp. 5–6 identifies the inverse image with modulus \(p\) and length \(q\) before the section and scaling.
Bedert's p. 2 and reference [15] on p. 26 report Straus's bound for ordered differences, stronger than the estimate needed here.
I verified that secondary attribution only and did not inspect Straus's original article.
I found no missing source for the substantive inputs reviewed here.
This finding concerns the intermediate Claim only and assesses neither priority nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0959_v10.md#statement) | Both prescribed lattices, prime range, all realizations for the lower bound, separate choices for the two tests and common dimension. |
| [Finding](#finding) | [Code](../../claims/Yin_C_G0959_v10.md#code) | Primes, Frobenius orbits, autocorrelation, support, determinant and exact minimum. |
| [Finding](#finding) | [Forms](../../claims/Yin_C_G0959_v10.md#forms) | Discriminant action, integral forms, all entry bounds, tree expansion, spectrum and index. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0959_v10.md#separation) | Saturation, polynomial image, sparse labels, dimension-free norm and logarithmic growth. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0959_v10.md#comparison) | Graph construction for both forms, both limits, fixed Salem model, padding and limits on implications. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0959_v10.md#sources) | Code terminology, Construction A and the secondary attribution of the difference estimate. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0959_v7.md#test) | Single copy, power-sum index, both choices of one column and normalized cost. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0959_v7.md#size) | Single-copy prime case and distinction from the two-copy construction. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0959_v7.md#upper) | Positive fixed space and projection off the fixed directions. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G0959_v7.md#graph) | Applicability to the supplied unimodular forms, integral action and fixed lines. |
| [Finding](#finding) | [Real pair](../../claims/Yin_C_G0959_v7.md#real) | One real pair and the exponent two preimage. |
| [Finding](#finding) | [Frames](../../claims/Yin_C_G0959_v7.md#frames) | One target column and four added positive axes. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0959_v7.md#limits) | Rational approximation, integral conjugates and the two filtered limits at fixed input. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0959_v9.md#collision) | Method of distinguishing sums by negative coordinates only. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0959_v6.md#signature) | Distinct roots and reciprocal pairing in the simple Salem case. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_G0959_v6.md#planes) | Real paired lines and compression. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0959_v6.md#powers) | Inverse-image pairing after reversal of the operator sign. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0959_v3.md#splitting) | Source of the four-square input only. |
| [Finding](#finding) | [Normalization](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope of the open question. |
| [Finding](#finding) | [McMullen](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | Published Table 6, row one and guide on p. 180. |
| [Finding](#finding) | [Tree](../literature/McM02/Yin_U002.md#figure-seven-recipe) | Edge lengths of the three arms of the indicated diagram. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Spring 2019, Theorem 3.3.5, p. 51. |
| [Finding](#finding) | [Duadic codes](../literature/DMS06/readme.md#edition) | Second arXiv version, §4.1, Theorem 4.2 on p. 7. |
| [Finding](#finding) | [Construction A](../literature/HN17/readme.md#edition) | Third arXiv version, pp. 5–6, equation (20). |
| [Finding](#finding) | [Unique differences](../literature/Bed23/readme.md#edition) | Second arXiv version, p. 2 and reference [15] on p. 26. |
| [Finding](#finding) | [R2473](Yin_R_G2473_v1.md#finding) | Independent coverage of the v7 graph and ordered approximation used here. |
| [Finding](#finding) | [R2475](Yin_R_G2475_v1.md#finding) | Earlier v9 collision argument and its scope. |
