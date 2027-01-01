---
author: Yin
---

# Independent review of the rank two metric change in C1026 v1

## Finding

At 2027-01-01T10:24 UTC I found the full statement of C1026 v1 supported by its proof, including both existence thresholds, (2)–(5), the sign change and the examples.
The review covers the working file `mathematics/claims/Yin_C_G1026_v1.md` with SHA-256 `E9E6BB3C2663AE5DBD76CF8492724207DA211302634C34128237DC247012355B`.
I worked as a separate agent for Sheng Yin in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical portions of its cited inputs with assessment histories withheld.
I then compared the applicable fixed decisions, review passages and source inspections with those uses.
I received no development dialogue or author defense.
This finding covers the intermediate claim only.

### The metric and its invariant part

Removing a power of \(X\) preserves the boundary mean and gives a polynomial nonzero at the center.
The centered Jensen correction cancels precisely the negative root logarithms, counting multiplicities and retaining \(\log|a|\).
Boundary zeros have integrable logarithms and zero correction.
This also gives the empty product convention for constants.
For the monic reciprocal \(P\), irreducibility in characteristic zero and \(\mu>0\) give simple roots, no fixed points of inversion and at least one inverse pair off the circle.
Thus \(d=2g\), \(|Z|=d-2k\) and \(|p_0|=e^\mu\).

The columns \(v_x\) are monic of degree \(d-1\) and vanish under multiplication by \(X-x\) modulo \(P\).
Consequently \(\ell_j(v_x)=x^j\), and multiplying their matrix \(T\) on the left by the unweighted evaluation matrix gives \(\operatorname{diag}(P'(x))\).
Taking absolute determinants gives \(|\det T|^2=\Delta\) since the evaluation determinant has modulus \(\sqrt\Delta\) and the derivative product has modulus \(\Delta\).
Telescoping \(W_n\) leaves exactly an invariant symmetric \(B\).
Its complex bilinear entries vanish unless \(xy=1\), and conjugation gives the stated real structure.
In particular \(H\) restricts to \(W_n\) on the real \(k\)-dimensional expanding space, forcing \(n\ge k\).
The first \(d\) observations give an invertible Vandermonde matrix on these columns, so \(W_n\) alone works integrally for \(n\ge d\).

On any pair \(x,x^{-1}\) with \(|x|>1\), the two observation rows have minor \(x^{-n}-x^n\ne0\).
Their real map onto \(\mathbb R^2\) therefore pulls back the difference of squares with exactly one direction of each sign and nullity \(d-2\).
In an \(H\)-orthonormal basis the eigenvalues of this difference are \(s_i(H)^2-1\).
The two exceptional singular values multiply to one since \(|\det A|=1\).
On the top wedge of \(V_+\) the modulus is \(e^\mu\), bounded by the norm of \(\bigwedge^k A\), the largest \(k\)-fold singular product in orthonormal singular bases.
Since \(1\le k<d\), that product is \(e^{E(H)}\).

### Positive completion and integral approximation

On the observation kernel in \(V_+\oplus V_-\), evaluating the Lagrange polynomials of the \(x_i\) gives the displayed solution for the \(a_i\).
The factor \(-x_i/(y_j-x_i)=1/(1-y_i y_j)\) verifies the sign in (7).
The finite collection of geometric series converges absolutely and conjugate terms make each moment real.
Vanishing of the first \(k\) moments forces \(F(y_i)u_i=0\) by the interior Vandermonde matrix, hence \(u_i=a_i=0\) since \(F(y_i)\ne0\).
If \(W_k+\delta B_0\) were nonpositive on unit vectors along a sequence \(\delta\downarrow0\), compactness would give a unit limit point in this kernel on which \(B_0\) is nonpositive.
This contradiction gives a lower bound \(a>0\) for a fixed sufficiently small \(\delta\), which persists under sufficiently small changes of the inverse-pair entries.
The mixed block is fixed by \(W_k\), so completing the square leaves neutral coefficient at least \(\min b_z-C^2/a\) when that space occurs.
Adding \(W_n-W_k\) preserves positivity and supplies (1) at every larger \(n\).

Reciprocity gives an involution preserving \(L\) since \(\alpha^{-1}\in L\).
It fixes \(\tau\) and moves \(\alpha\), whose quadratic over \(\mathbb Q(\tau)\) therefore has degree two.
The integral element \(\tau\) generates a full order of degree \(g\), and two equal traces \(x+x^{-1}\) give the same inverse pair.
There are \(g-k\) real places from \(Z\) and total weight \(k\) elsewhere, counting a complex place twice.
For \(k<g\) the proposed weighted logarithms sum to \(k\log\rho-k\log\rho=0\).
The full order version of the unit theorem gives a unit with bounded logarithmic errors in every place for fixed \(P\).

The trace form is integral on \(L\), symmetric by trace invariance under inversion and invariant under \(A\).
In its complex bilinear extension only evaluation at \(x\) survives in \(B_u(v_x,v_{x^{-1}})\), giving exactly \(m_x\sigma_x(u)\) in (9).
The evaluation matrix of the powers of \(\tau\) is invertible on conjugation-compatible coordinates.
Rounding in its additive lattice after division by the actual nonzero \(m_x\sigma_x(\xi)\) allows every compatible phase.
Multiplication back gives the two errors in (8) independently of the targets.
For the completion targets the relative neutral errors are \(O_P(\rho)\), so all neutral weights tend to positive infinity as the absolute errors off the circle tend to zero.
This proves simultaneous integral completion.
For \(X^2-3X+1\), invariance gives equal diagonal entries and twice the off-diagonal entry equals three times a diagonal entry.
Integrality forces the common diagonal to be \(2r\) with \(r\in\mathbb Z\), and \(2r-5r^2>0\) excludes every such \(r\).

### Exterior roots

On \(U\) the exterior Vandermonde system makes the \(u_j\) free after fixing the neutral coordinates.
Setting them to zero isolates each neutral pair, forcing \(b_z>0\).
The squared dual norm of \(2\Re(F(z)a_z)\) for \(2b_z|a_z|^2\) is \(2|F(z)|^2/b_z\).
Thus (10) gives the restricted trace difference \(e^{2\mu}+S-1\), where \(S\) is the left side of (2).
Restriction preserves the upper bound of one on each sign count.
The product of squared singular values on \(U\) is \(e^{2\mu}\), so there is one above one and at most one below.
Using \(R_2=1\) for an absent contraction preserves both trace difference and product even in dimension one.
Eliminating \(R_2\) gives \(S=(R_1-1)(1-e^{2\mu}/R_1)\).
Both factors increase on \(e^{2\mu}\le R_1\le e^{2E(H)}\), where the upper endpoint follows from the ambient norm.
This proves (2).
At an exterior zero of \(F\), Cauchy–Schwarz bounds \((e^{kt}-e^\mu)_+^2\) by \(S\sum_{j=1}^{k-1}e^{2jt}\).
Bounding this sum by \(e^{2kt}/(e^{2t}-1)\) gives (3), with zero left side when \(k=1\).

### The Salem determinant

For \(k=n=1\), \(d\ge4\) and \(\lambda>1\), the nonempty neutral sum forces \(E(H)>\mu\).
Testing the difference of the real eigenvectors gives \(2h>0\).
The real pair supplies the sole negative direction of \(B\), and the inverse-pair blocks in \(T^{\mathsf T}BT\) give \(\Delta|\det B|=h^2\prod_z b_z\).
Inverting these blocks pairs the row entries at \(x\) and \(x^{-1}\) with weight \(1/b_x\).
This gives \(q=2/h-\sum_z1/b_z\) and \(r=cq+v\), with each neutral pair contributing \(2\Re z/b_z\) to the sum subtracted in \(r\).

For \(w=B^{-1}\ell_0^{\mathsf T}\), the functional \(\ell_0\) identifies the quotient by its kernel with \(\mathbb R\), on which \(I+w\ell_0\) acts by \(1-q\).
Thus \(\det H=(q-1)|\det B|\), and a positive determinant suffices here because adding the square leaves at most one negative eigenvalue.
Multiplication verifies the inverse in (13) using \(\ell_0w=-q\).
In the trace difference the two \(B^{-1}\) terms cancel by invariance, leaving \((r^2-q^2)/(q-1)\).
The two exceptional singular values give \(4\sinh^2 E(H)\) for the same difference.
Substitution of \(r=cq+v\) and \(c^2-1=\sinh^2\mu\) gives (15) with the stated factor four.

The \(d\) quotients \((2-x-x^{-1})/b_x\) are positive, sum to \(2(r-q)\) and have product \(|P(1)|^2/(\Delta|\det B|)\) by inversion symmetry.
Their arithmetic–geometric mean bound and \(r+q\ge2q\) leave the factor \(q/(q-1)^{1-1/d}\) in (4).
Its logarithmic derivative has sign \(q-d\) on \(q>1\), giving the displayed minimum.

For fixed \(P\), (15) forces \(q\to2\) since \((q-2)^2/(q-1)\) diverges at both ends and has a unique zero.
Also \(v\le2(q-1)\eta/(qc)\) and \(\sum_z1/b_z\le v/(c-1)\), so \(h\to1\).
The product of the \(s\) positive summands of \(v\) is at most \((v/s)^s\), yielding (16) and \(\liminf_{\eta\downarrow0}\eta^s M_P(\eta)\ge (sc)^s\prod_z(c-\Re z)/\Delta\) once existence is established.

With fixed \(0<\kappa<1\), rounding gives relative neutral errors \(O_{P,\kappa}(\eta^{1-3/(4(g-1))})\), tending to zero even at \(g=2\).
The error at the real pair gives \(q=2+O_{P,\kappa}(\eta^{3/4})\) since the neutral reciprocal sum is \(O_{P,\kappa}(\eta)\).
Hence \(q>1\) eventually and the integral form is positive.
All \(s\) terms give \(v\sim(1-\kappa)\eta/c\), while \((q-2)^2\) and \(v^2\) are \(o(\eta)\).
Equation (15) therefore gives excess \((1-\kappa+o(1))\eta\), ensuring feasibility for all small tolerances and by inclusion for every positive tolerance.
Positive integer determinants then attain a minimum.
The determinant identity gives the upper limit bound with the same constant multiplied by \((1-\kappa)^{-s}\).
Taking \(\kappa\downarrow0\) after the limit superior proves (5) and the unattained infimum \(\mu\) for \(E\).
For a negative exterior root, \(P(-X)\) is monic of the same even degree and has the same absolute discriminant.
The diagonal sign change is unimodular and the new observation in the old basis is \((-1)^{d-1+j}\ell_j\) at index \(j\).
Congruence therefore preserves the feasible metrics and their determinants, with \(Z\) replaced by \(-Z\) and \(P(1)\) by \(P(-1)\).

### Exact control and scope of the inputs

For the quartic, the larger root of \(Y^2-Y-3\) exceeds two and the smaller lies in \((-2,2)\).
The negative conjugate of \(\tau^2-4\) excludes a square in the real quadratic field, so the positive exterior root has degree four and the required conjugates.
I obtained leading minors \(22,288,650,143\) by elimination.
For the last companion column \(u=(-1,1,1,1)^{\mathsf T}\) I obtained \(Hu=(-20,19,-3,-13)^{\mathsf T}\) and \(u^{\mathsf T}Hu=23\).
Together with the shifted first three columns this gives precisely the final difference block with rows \((1,1)\) and \((1,0)\), and zero elsewhere.

I found the source evidence adequate for these uses.
I used the retained inspections for Deninger's probability normalization, the centered formula and boundary argument in Hay59, Smyth's definitions and Conrad's order theorem.
The weighted construction in Conrad's Section 3 resolves the first-page wording about complex pairs.
I checked the local applications and did not independently reread the original publications or audit their foundational proofs.
The cited C926 evaluations and exterior inequality agree with the direct calculations above.
The strict records in C933, the raw second moment in C855 and the integral Gram bound in C926 explain the motivation only.
Their cited statements and applicable review passages were checked at that scope.
The order lattice, derivative factors, \(\sinh\mu\) and \(c-1\) enter estimates for a fixed \(P\).
The proof provides no simultaneous upper control of expansion and determinant along varying records, and leaves both unrestricted alternatives open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1026_v1.md#origin) | I distinguished the strict record, second moment and Gram comparisons from the proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1026_v1.md#statement) | I checked the normalization, hypotheses, thresholds, exceptional singular values, inequalities, minimum, limit and negative root variant. |
| [Finding](#finding) | [Invariant part](../../claims/Yin_C_G1026_v1.md#orbit) | I checked telescoping, evaluation, (6), the rank obstruction, the full rank construction and the metric change. |
| [Finding](#finding) | [Real completion](../../claims/Yin_C_G1026_v1.md#real) | I checked interpolation, the real series in (7), strict positivity on the kernel and completion for every larger observation count. |
| [Finding](#finding) | [Trace forms](../../claims/Yin_C_G1026_v1.md#rounding) | I checked the order, trace and embedding factors, both target-independent errors in (8), integral existence and the quadratic obstruction. |
| [Finding](#finding) | [Exterior inequality](../../claims/Yin_C_G1026_v1.md#exterior) | I checked (10), neutral multiplicities, restricted trace and determinant, the one-dimensional case and (2)–(3). |
| [Finding](#finding) | [Salem identities](../../claims/Yin_C_G1026_v1.md#salem) | I checked the signs, inertia, determinant, inverse, positivity criterion and trace identities (11)–(15). |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G1026_v1.md#lower) | I checked both products, optimization at the degree, (4) and the limit inferior from (16). |
| [Finding](#finding) | [Attainment in the limit](../../claims/Yin_C_G1026_v1.md#upper) | I checked the degree four error margin, feasibility, existence of minima and successive limits in (5). |
| [Finding](#finding) | [Quartic control](../../claims/Yin_C_G1026_v1.md#example) | I checked irreducibility, the Salem signature, all leading minors and the full change of form. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G1026_v1.md#limits) | I checked the fixed polynomial restrictions and the missing simultaneous determinant and expansion bound. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the arXiv v1 definition in Section 1 on pages 1–2 with natural logarithms and Haar probability. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the removal of zero roots, the leading coefficient and the deduction of the root sum. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used Part I, Section 1.2, pages 3–4, formula (1.2) with the integrable boundary zeros. |
| [Finding](#finding) | [Smy08 U003 on Salem numbers](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the degree, real reciprocal pair and remaining conjugates against the preprint v2 definition. |
| [Finding](#finding) | [Smy08 U003 on discriminants](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I used the polynomial discriminant convention in Section 9 for the monic evaluation determinant. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | I used Theorem 1.1 on page 1 and Section 3 on pages 3–7 for the weighted cocompact logarithmic lattice of the actual order. |
| [Finding](#finding) | [C926 v10](../../claims/Yin_C_G0926_v10.md#trace) | I compared the interpolation and normalized evaluation in (6)–(7) with the unweighted columns in this proof. |
| [Finding](#finding) | [C926 v48 conventions](../../claims/Yin_C_G0926_v48.md#statement) | I checked the invariant power lattice, metric singular values and total logarithmic expansion. |
| [Finding](#finding) | [C926 v48 exterior powers](../../claims/Yin_C_G0926_v48.md#proof) | I verified (5) on the expanding subspace with the given positive metric. |
| [Finding](#finding) | [C926 v48 Gram bound](../../claims/Yin_C_G0926_v48.md#gram-bound) | I checked the contextual comparison with (4) for a positive integral Gram matrix in a lattice basis. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the contextual reduction from failure of the full gap to strict reciprocal records of decreasing positive measure. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 for the record comparison. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimizers in C933. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the interpretation of (SC17) and (SC20) as a raw second moment bound for nontorsion units. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and quantifiers with the unrestricted question solely to delimit this intermediate result. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | I compared the recorded checks of interpolation, conjugate dimensions and the evaluation determinant in C926 v10. |
| [Finding](#finding) | [R1860](Yin_R_G1860_v1.md#finding) | I compared the recorded checks of the exterior norm, its attribution and the separate integral metric estimate in C926 v48. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the recorded checks of strict minima, irreducibility and reciprocity in C933 v35. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I compared the recorded checks of the unit normalization and endpoint scope of (SC20) in C855 v2. |
