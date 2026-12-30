---
author: Yin
---

# Discriminants and Gram determinants for unequal power fibers

<a id="finding"></a>
## Independent assessment of C933 v232

At 2026-12-30T02:35 UTC I found no mathematical gap in the [comparisons](../../claims/Yin_C_G0933_v232.md#statement), their proofs through (6), the examples or the extensions to other exponents.
I reviewed the working revision with SHA-256 `E78196EB5BE4D828DD09F515958E597B839EAB06F0CE82F1F899CF2B6221F58A`.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I formed and reported my first findings from the fixed text before consulting the supporting assessments or earlier reviews.
I then checked the cited inputs and the scope of their evidence.
This finding concerns the intermediate proposition for every monic squarefree integer polynomial of positive degree and unit constant term, including reducible polynomials and those of zero logarithmic measure.
It gives no completion assessment of Lehmer's problem.

### Layers and minors

Every root and its inverse are algebraic integers, and Galois conjugation preserves the size of each fiber.
Thus each nonempty layer gives an integral squarefree polynomial with unit constant term, and the product of the values in any one size class is a rational unit.
The evaluation determinant has squared modulus \(\Delta(F)\) at degree \(e\), so passing from remainder rows to evaluation rows multiplies their Gram determinant by exactly \(\Delta(F)\).
The inverse Vandermonde matrix in \(C_y\) sends the first \(r_y\) monomials to coordinate vectors.
An exponent from layer \(h\) therefore has no entry below row block \(h\), even in a fiber with fewer than \(h\) rows.
The diagonal blocks have sizes \(d_h\) and their minors give the stated determinant factorization, even when a chosen minor vanishes.
Consecutive powers have nonzero determinants, proving (4) and, by integrality, \(I\ge1\).
In (5) the length bound accommodates the largest exponent plus one in every layer.
The \(d\) chosen indices are distinct since \(b\le q\), so also \(s\ge d\), and the column set recovers every \(J_h\).
Expanding the Gram determinant as a sum of squared maximal minors and retaining these choices proves (5) with \(I^2\).

For each fiber, scaling out the column radii leaves rows of squared norm \(r_y\).
Orthogonalization can only reduce those norms, giving the factor \(r_y^{r_y}\) after the squared radial factor \(\rho_y^{r_y(r_y-1)}\) is removed.
The latter factors cancel within each size class.
Each incident pair \((y,h)\) in the mixture has probability \(1/d\), so the marginal is \(\pi_h\) and concavity gives \(H(\pi)\ge L\), including zero entries of the conditional distributions.
Subtracting the degree terms contributes \(H(\pi)\), while (4) contributes \(2\log I/d\) minus the mean logarithmic fiber discriminant per root.
This proves both inequalities in (1) without a sign assumption on the deficits.

### Projection and reflection

For every \(N\ge d_1\) the distinct image rows are independent by their first \(d_1\) columns, and \(qN\ge d\).
At each stage the enlarged space contains all earlier tensor rows, so projecting off it cannot increase the squared residual norm of any linear combination in the new block.
The resulting Gram matrix is \(\|v_y\|^2K_y\) and is positive definite by the first \(r_y\) columns in the fiber.
Conjugating by its inverse square root shows that the original residual determinant is at least as large.
Block elimination multiplies the successive residual determinants, and every \(Y_h\) is a prefix even with ties.
This gives precisely \(r_y\) occurrences of \(\|v_y\|^2\) in (6).

Within each fiber the ratios of distinct angular nodes have geometric sum zero over \(q\) terms, including for composite \(q\).
Thus the squared minors sum to \(q^{r_y}\).
Reflection preserves each squared minor and replaces the exponent sum \(t\) by \(r_y(q-1)-t\).
The geometric mean of the paired radial weights is \(\rho_y^{r_y(q-1)}\), also for a fixed set under reflection.
Their product over the fibers is one by the constant term of \(T\).
Taking logarithms in (6) now gives (2), and \(\log q\ge L\) gives the asserted sign of \(G\).

### Shift correction and endpoints

The term \((2N/d)(\sum_h m(F_h)-q m(T))\) vanishes by counting each \(u_y\) in \(r_y\) layers, leaving \(-2W\).
Each ordered pair contributes through \(\min(r_y,r_z)\) layers, including the diagonal.
The coefficient of \(u_y r_y r_z\) in \(dW\) is \(q/\max(r_y,r_z)-1\), bounded below by \(q/b-1\).
The upper bound follows by replacing every \(\pi_h\) by \(\pi_1\) in the nonnegative measure sum.
Both bounds coincide for constant size.
For \(X^2-3X+1\) at \(q=N=2\) the discriminants are \(5\) and \(45\), and the two shifts give \(11^2-6^2=85\).
The exponential of \(\gamma_4(T)\) is \(\sqrt{85}/((3+\sqrt5)/2)^2<6\), whereas the right side without the correction would exponentiate to \(6\).

For prime \(q\), every nonidentity quotient in a fiber is primitive.
Galois transitivity gives multiplicity \(\sum_y r_y(r_y-1)/(q-1)\) for each primitive root, possibly zero.
Evaluating \(1+X+\cdots+X^{q-1}\) at one gives \(q\), so (4) yields exactly the prime formula for \(G\).
On the irreducible input of v197 this keeps the index term and eliminates the loss \(2(q-1)m(T)/d\) in its (9).
For full fibers \(T=F_1(X^q)\), the basis is permuted, the scaled Fourier rows are orthogonal after removing the column radii, and the remainders split into \(q\) identical blocks.
These give equality throughout (1)–(3), including \(q=1\).
For \(d=1\) the sole fiber has size one, \(I=1\), \(W=0\) and \(D_s(T)=s\), consistent with the gain \(\log q\).
Inversion contributes the unit factor \(\prod_x |x|^{-2(d-1)}\) to the discriminant and changes the logarithmic measure by \(-\sum_x\log|x|=0\).
Reversing the shifts and their coefficients preserves the determinant, with \(I\) computed for the reciprocal as specified.
At exponent zero the quadratic example has deficit \(\log(2/\sqrt5)<0\) against two zero deficits.

### Inputs and limits

The monic shift identity in v178 applies without its separate record hypotheses.
For remainders \([I_e\ C]\) the shift columns have blocks \(-CU,U\) with \(U\) unit upper triangular, giving \(\det(I+C^*C)=\det(I+CC^*)\) by block elimination, including the empty determinant.
The normalization in v181 is exactly \((\log D_s-2(s-e)m)/e\).
The cited Den09 source unit records the total one-variable logarithmic measure, with \(\log|\operatorname{lc} F|=0\) for a monic polynomial and unit-circle roots allowed.
I used that checked convention without reopening the preprint or relying on a height formula.
The references to v197 identify earlier arguments for equal fibers, whose irreducible hypotheses are unnecessary in the new block proof.
I checked the corresponding prior findings only at these interfaces and found no unresolved source or applicability issue.
I did not recheck their unrelated asymptotic results, investigate priority or verify the historical attribution of suggestions in the origin paragraph.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v232.md#origin) | Task context and the mathematical comparison with the earlier equal-size construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v232.md#statement) | All stated polynomials, positive exponents and lengths in (1)–(3), including the degenerate cases. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0933_v232.md#columns) | Arbitrary column sets, (4), integrality and every admissible choice of truncations in (5). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v232.md#entropy) | Size-class cancellation, mixture probabilities and both deficit inequalities. |
| [Finding](#finding) | [Gram comparison](../../claims/Yin_C_G0933_v232.md#gram) | Projection order, prefixes, (6), reflection and cancellation for all positive exponents. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0933_v232.md#normalization) | Shift counts, both bounds for W, constant size and the quadratic counterexample. |
| [Finding](#finding) | [Cases](../../claims/Yin_C_G0933_v232.md#cases) | Prime formula, full fibers, negative powers and failure at zero. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the power question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the unrestricted question only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum, natural logarithms and unit-circle zeros. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | Monic remainder and shift determinants for all lengths at least the degree. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#statement) | Number of shifts and normalized logarithmic determinant. |
| [Finding](#finding) | [C933 v197 hypotheses](../../claims/Yin_C_G0933_v197.md#statement) | Irreducible units of positive measure and the definition of B. |
| [Finding](#finding) | [C933 v197 powers](../../claims/Yin_C_G0933_v197.md#powers) | Equal fibers, the basis columns and comparison (2) for positive exponents. |
| [Finding](#finding) | [C933 v197 fibers](../../claims/Yin_C_G0933_v197.md#fibers) | Prime pair count, discriminant identity, tensor projection and radial loss in (9)–(10). |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | Prior coverage of the shift identity in v178. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | Prior coverage of the normalization in v181. |
| [Finding](#finding) | [R2458](Yin_R_G2458_v1.md#finding) | Prior coverage of the power basis and prime fiber comparisons in v197. |
