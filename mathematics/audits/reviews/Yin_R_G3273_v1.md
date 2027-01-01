---
author: Yin
---

# Independent review of the rank two change of metric in C1026 v1

## Finding

At 2027-01-01T10:26 UTC I found no mathematical gap in the full statement and argument of [C1026 v1](../../claims/Yin_C_G1026_v1.md#statement) for the stated classes of polynomials and forms.
I reviewed the working file with SHA-256 `E9E6BB3C2663AE5DBD76CF8492724207DA211302634C34128237DC247012355B`.
Sheng Yin is the human record author.
I acted as a separate agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting the cited Claims' decisions, source inspection evidence and selected earlier review passages.
I received no proposer discussion or defense.
This finding covers the intermediate Claim only and makes no Task decision.

### Normalization and scope

Removing a power of \(X\) preserves the boundary modulus and makes the remaining center value nonzero.
In Hay59 (1.2) at radius one the interior terms cancel the negative logarithms in the center value, with multiplicities.
Boundary zeros have integrable logarithms and zero correction.
With the probability measure of Den09 this gives exactly \(\log|a|+\sum_i\log\max(1,|x_i|)\), including the empty sum for a constant.
For the given \(P\), monicity and reciprocity give \(P(0)=1\) and make \(\alpha\) a unit of \(L\).
Separability and exclusion of \(1,-1\) by irreducibility and positive measure give distinct inverse pairs.
Conjugation preserves the exterior set, so \(F\) is real, \(1\le k\le g\), \(|Z|=d-2k\) and \(|p_0|=e^\mu\).

For a degree \(j\) polynomial with \(m\le\log 2\), the root product bounds the absolute coefficient of \(X^{j-i}\) by \(2\binom ji\).
Since the constant \(2\) lies at this ceiling, finiteness gives attainment of the positive minimum in each bounded degree.
If positive measures approach zero, infinitely many strict drops below both \(\log 2\) and \(\log\theta_0\) occur, where \(\theta_0>1\) solves \(X^3-X-1=0\).
At a drop the minimizer is monic up to sign, has no zero root and is irreducible by additivity and minimality against smaller degrees.
Smy71 then gives \(X^d P(1/X)=P(X)\) at the strict multiplicative threshold.
The second moment in C855 and the integral Gram bound in C926 motivate the question.
No estimate in the proof needs either bound or the record hypothesis.

### Invariance, rank and real existence

Telescoping gives the prescribed change for the integral \(W_n\), leaving precisely the invariant symmetric forms \(B\).
Evaluation of \(v_x\) at \(y\) gives \(P'(x)\) for \(y=x\) and zero otherwise, while its leading coefficient is one.
Thus \(Av_x=xv_x\), \(\ell_j(v_x)=x^j\), and the evaluation determinant has modulus \(\sqrt\Delta\).
Multiplying the evaluation matrix by \(T\) gives the diagonal matrix of derivatives, with absolute determinant \(\prod_x|P'(x)|=\Delta\).
This gives \(|\det T|^2=\Delta\) in (6) with the polynomial discriminant.
Invariance after complex bilinear extension gives \(B(v_x,v_y)=xyB(v_x,v_y)\), forcing \(xy=1\) for a nonzero pairing.
Conjugation and symmetry impose exactly the stated relations on the paired entries.
The real expanding subspace has dimension \(k\) and zero restriction of \(B\), so positivity requires \(n\ge k\).
The first \(d\) observations give an invertible Vandermonde matrix on the columns, proving integral sufficiency for \(n\ge d\).

The two rows in (1) map onto \(\mathbb R^2\) since \(x^n\) and \(x^{-n}\) have different moduli for an exterior \(x\).
Their difference of squares has one direction of each sign.
In an \(H\)-orthonormal basis the nonzero eigenvalues of this difference are the two nonzero shifts of the squared singular values from one.
Since \(|\det A|=|P(0)|=1\), the two exceptional singular values are reciprocal.
The \(k\)-fold wedge has norm the product of the largest \(k\) singular values by taking wedges of orthonormal singular bases.
As \(1\le k<d\), that product is \(e^{E(H)}\), and the invariant real volume line of \(V_+\) carries absolute multiplier \(e^\mu\).
This verifies the use of C926 v48 (5) for arbitrary \(H\).

On the observed kernel in \(V_+\oplus V_-\), the Lagrange polynomial for \(x_i\) gives the displayed \(a_i\) since all \(k\) moments vanish.
The substitution in (7) uses \(x_i/(x_i-y_j)=1/(1-y_i y_j)\).
The series converges absolutely for the finite set of interior roots, and conjugation makes each inner sum real.
The first \(k\) sums determine all \(F(y_i)u_i\) by Vandermonde inversion, including for \(k=1\).
Every \(F(y_i)\) is nonzero, so simultaneous vanishing forces \(u=a=0\).
On any sequence of unit vectors \(u_\delta\) violating positivity as \(\delta\downarrow0\), one has \(0\le W_k(u_\delta,u_\delta)\le-\delta B_0(u_\delta,u_\delta)\).
Boundedness of \(B_0\) on the sphere forces the first form to vanish in the limit, with the second nonpositive.
Compactness would contradict the strict kernel test.
The resulting positive lower bound persists in a neighborhood of the chosen block.
The mixed block is fixed, and completing the square leaves neutral coefficient \(\min b_z-C^2/a>0\) when \(Z\) is nonempty.
For empty \(Z\) the first block is the whole space.
Adding \(W_n-W_k\) for \(n>k\) preserves positivity and the invariant part.

### Arithmetic approximation and its boundary

Inversion preserves \(L\) and defines a nonidentity involution of \(K\) fixing \(\tau\).
The quadratic equation for \(\alpha\) then gives degree two over \(\mathbb Q(\tau)\), so \(R=\mathbb Z[\tau]\) has full rank \(g\) there.
Equal trace values give the same quadratic and hence the same inverse pair.
The identity \(\Im(x+x^{-1})=(1-|x|^{-2})\Im x\) shows that the neutral places are real and the other places have total weight \(k\), counting complex places twice.
Invariance of trace under inversion gives symmetry of \(B_u\), and \(\alpha\iota(\alpha)=1\) gives invariance.
The integral multiplication matrices on \(L\) give integer traces.
In the complexified trace sum for \(v_x,v_{x^{-1}}\) only the embedding indexed by \(x\) survives, yielding exactly \(P'(x)P'(x^{-1})\sigma_x(u)\) in (9).

For \(k<g\), the two groups of target logarithms sum to \(k\log\rho\) and \(-k\log\rho\).
The order version of the unit theorem in Con26 U002 therefore gives one unit with bounded coordinate errors in the weighted logarithms.
Dividing by each weight and exponentiating gives the two upper scales in (8).
The evaluation matrix of the powers of \(\tau\) is invertible, so the additive image of \(R\) has a bounded fundamental parallelepiped in the real and complex coordinates.
Division by the nonzero \(m_x\sigma_x(\xi)\) preserves the inverse and conjugation relations and includes the actual complex phase.
Rounding once there and multiplying back costs at most a fixed constant times \(|m_x\sigma_x(\xi)|\) at each place, independently of target size.
Thus the off-circle errors vanish while the neutral targets exceed the neutral error scale by a factor \(\rho^{-1}\).
This gives a positive integral form with the same block test as above.

For \(X^2-3X+1\) the nonsquare discriminant is five.
With diagonal entries \(a,c'\) and off-diagonal entry \(b\), invariance gives \(a=c'\) and \(2b=3c'\).
Integrality forces \(a=c'=2r,\ b=3r\) with \(r\in\mathbb Z\).
The first pivot and determinant \(2r-5r^2\) of \(H\) require \(0<r<2/5\), confirming failure at \(n=k\) when \(Z=\varnothing\).

### Exterior estimates

On \(U\), removing the neutral contribution from the observations leaves an invertible exterior Vandermonde system that commutes with the real structure.
This proves freedom of the coordinates in (10), so setting all observations to zero and varying a single neutral pair gives \(b_z>0\).
Evaluation of \(F\) gives the formula for \(\ell_k\).
Each neutral pair contributes \(2|F(z)|^2/b_z\) to its squared dual norm because its metric is \(2b_z|a_z|^2\).
Consequently the restricted trace difference is \(e^{2\mu}+S-1\), including the subtracted unit norm of \(\ell_0\).
The two kernels in (1) bound each sign index by one and the restricted squared determinant is \(e^{2\mu}>1\).
Thus \(R_1R_2=e^{2\mu}\) and \(S=(R_1-1)(1-e^{2\mu}/R_1)\), allowing \(R_2=1\) even in dimension one.
Both factors are nonnegative and increasing from \(R_1=e^{2\mu}\) onwards, and restriction gives \(R_1\le e^{2E(H)}\).
This proves (2).
At an exterior zero, the reverse triangle inequality followed by Cauchy–Schwarz bounds \((e^{kt}-e^\mu)_+^2\) by \(S(e^{2kt}-e^{2t})/(e^{2t}-1)\).
Replacing the numerator of the fraction by \(e^{2kt}\) and dividing gives (3).
At \(k=1\) we have \(t=\mu\) and the empty coefficient sum gives zero.

### One exterior root and the determinant

A single exterior root is real by conjugation.
For the positive choice in degree at least four, the inverse root and the nonempty neutral set give the stated Salem convention.
Since \(F(z)\ne0\) on \(Z\), (2) forces \(E(H)>\mu\).
The test \(v_\lambda-v_{\lambda^{-1}}\) has value \(2h>0\), so the real block of \(B\) has opposite signs and the neutral blocks are positive.
The paired determinant in the column basis is of modulus \(h^2\prod_z b_z\), giving (11) upon division by \(\Delta\).
Inverting the paired blocks gives entries \(1/b_x\) at inverse indices, hence (12) with \(\lambda+\lambda^{-1}=2c\) and equal contractions of the two rows with themselves under \(B^{-1}\).

The induced scalar of \(I+w\ell_0\) on the quotient by \(\ker\ell_0\) is \(1+\ell_0w=1-q\).
Since \(\det B<0\), positivity requires \(q>1\).
Conversely the added square leaves at most one negative eigenvalue and the positive determinant then forces positivity.
Direct multiplication verifies the plus sign in the inverse correction of (13).
The terms from \(B^{-1}\) cancel in the trace difference, leaving \((r^2-q^2)/(q-1)=4\sinh^2 E(H)\).
Substituting \(r=cq+v\) and subtracting \(4\sinh^2\mu\) gives (15) since \(c^2-1=\sinh^2\mu\) and \(q^2-4(q-1)=(q-2)^2\).

For (4) the real numerator \(2-2c\) and its paired denominator are negative and all neutral terms are positive.
The \(d\) quotients sum to \(2(r-q)\), and permutation by inversion gives numerator product \(P(1)^2\) and denominator product \(\Delta|\det B|\).
Arithmetic–geometric mean, \(r+q\ge2q\), and (13) therefore leave the factor \(q/(q-1)^{1-1/d}\) multiplying \(D_P|P(1)|^{2/d}\).
Its logarithmic derivative \((q-d)/(dq(q-1))\) changes from negative to positive at \(d\), verifying the constant.

### The two limits and the example

Fix \(P\).
For every feasible real form, (15) bounds \((q-2)^2/(q-1)\) by \(4\eta/\sinh^2\mu\).
The function \((q-2)^2/(q-1)\) diverges as \(q\downarrow1\) or \(q\to\infty\) and has its unique zero at two.
Thus \(q\to2\) and \(0<v\le2(q-1)\eta/(qc)=(1+o(1))\eta/c\) uniformly over these forms.
As \(\sum_z1/b_z\le v/(c-1)\), we also have \(h=2/(q+\sum_z1/b_z)\to1\).
Arithmetic–geometric mean for the \(s\) positive terms of \(v\) bounds \(\prod_z b_z\) below by \((s/v)^s\prod_z(c-\Re z)\).
The prefactor \((q-1)h^2/\Delta\) tends to \(1/\Delta\), giving the lower constant in (5) after multiplication by \(\eta^s\).

For fixed \(0<\kappa<1\), rounding with \(\rho=\eta^{3/4}\) gives error \(O_P(\eta^{3/4})\) in \(h\) and relative errors \(O_{P,\kappa}(\eta^{1-3/(4(g-1))})\) in the neutral weights.
The latter exponent is at least \(1/4\), including \(g=2\).
The signs hold eventually and the reciprocal neutral sum is \(O_{P,\kappa}(\eta)\), so \(q=2+O_{P,\kappa}(\eta^{3/4})>1\).
All \(s\) terms give \(v=(1-\kappa+o(1))\eta/c\) in total.
In (15) the squared deviation costs \(O_{P,\kappa}(\eta^{3/2})\) and \(v^2=O_{P,\kappa}(\eta^2)\).
The excess is consequently \((1-\kappa+o(1))\eta\), feasible for every sufficiently small \(\eta\).
Inclusion extends nonemptiness to all positive \(\eta\), and positive integer determinants attain a minimum by well-ordering.
The rounded determinant gives the constant in (5) times \((1-\kappa)^{-s}\) as a limsup bound.
Sending \(\kappa\) to zero after taking the limsup proves (5), with each neutral pair counted twice.
Monotonicity and continuity of \(\sinh^2\) on the positive axis give the unattained infimum \(\mu\) for integral solutions.

For the negative exterior case, changing the generator to \(-\alpha\) multiplies the observed row in the old basis by \((-1)^{d-1+j}\) at index \(j\).
The diagonal basis change is unimodular, and negating \(A\) preserves the singular values.
The discriminant modulus is unchanged, with \(P(-1)\) and \(-Z\) supplying the transformed data.

In the quartic example division by \(X^2\) gives \(Y^2-Y-3\).
Its larger root is above two and the smaller lies in \((-2,2)\).
The discriminant \(\tau^2-4\) has a negative conjugate in the real quadratic field, so the positive exterior root has degree four and the other trace gives a neutral pair.
I recomputed the four leading minors by integer determinant expansion as \(22,288,650,143\).
Exact matrix multiplication gave zero outside the final two coordinates and the block \(\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\) there, equal to the difference of the specified row squares.

### Source evidence and limits

I found the cited source evidence sufficient for the uses above.
I accepted centered Jensen with the boundary argument recorded for Hay59, the conventions in Den09 and Smy08, and the unit lattice theorem for full orders in Conrad, Theorem 1.1 and §3, as inspected in Con26 U002.
The §3 norm and logarithmic map resolve the first-page wording about complex pairs.
The Weyl estimate has the direct wedge proof checked here and the recorded Tro22 attribution in C926 v48 and R1860.
I used the local source inspections and checked the applications without a fresh audit of the original works or their foundational inputs.
I checked the cited contextual bounds at the scope of their statements and recorded evidence.
This review does not extend to the full earlier Claims.

The determinant constant in (5) is positive, so determinants diverge as the allowed excess tends to zero for fixed \(P\).
The rounding constants depend on the order, unit lattice and derivative factors, and the lower argument divides by \(\sinh^2\mu\) and \(c-1\).
The proof gives neither a uniform estimate along varying records nor a simultaneous upper bound on determinant and expansion that contradicts (4).
Both alternatives in the common question remain outside the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1026_v1.md#origin) | I checked the role of strict records and the two motivating estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1026_v1.md#statement) | I checked all hypotheses, the existence thresholds, (2)–(5), the infimum and the sign change. |
| [Finding](#finding) | [Invariant part](../../claims/Yin_C_G1026_v1.md#orbit) | I checked telescoping, (6), the rank obstruction, the singular pair and the exterior volume. |
| [Finding](#finding) | [Real existence](../../claims/Yin_C_G1026_v1.md#real) | I checked interpolation, the real squares in (7), compactness and extension to the neutral space and to longer observations. |
| [Finding](#finding) | [Integral approximation](../../claims/Yin_C_G1026_v1.md#rounding) | I checked (8)–(9), the order and both lattices, uniformity in the targets and the quadratic obstruction. |
| [Finding](#finding) | [Exterior bounds](../../claims/Yin_C_G1026_v1.md#exterior) | I checked (10), neutral multiplicities, the restricted trace and determinant, and (2)–(3) down to one dimension. |
| [Finding](#finding) | [Salem identities](../../claims/Yin_C_G1026_v1.md#salem) | I checked strictness, inertia, determinants, the converse positivity test and (11)–(15). |
| [Finding](#finding) | [Lower estimates](../../claims/Yin_C_G1026_v1.md#lower) | I checked the two products, the minimum at the degree and the fixed polynomial liminf in (16). |
| [Finding](#finding) | [Integral upper estimate](../../claims/Yin_C_G1026_v1.md#upper) | I checked the rounding exponents, feasibility for all tolerances, minima and the ordered limits. |
| [Finding](#finding) | [Quartic example](../../claims/Yin_C_G1026_v1.md#example) | I checked the field degree, root types, all leading minors and the full matrix difference. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1026_v1.md#limits) | I checked the dependence of constants and the missing simultaneous upper bounds. |
| [Finding](#finding) | [C926 v48 conventions](../../claims/Yin_C_G0926_v48.md#statement) | I matched the invariant lattice, real metric and total singular expansion. |
| [Finding](#finding) | [C926 v48 (5)](../../claims/Yin_C_G0926_v48.md#proof) | I checked the wedge norm against the invariant expanding line for the same multiplication map. |
| [Finding](#finding) | [C926 v10 (6)–(7)](../../claims/Yin_C_G0926_v10.md#trace) | I checked the evaluation scaling and the Vandermonde determinant with both conjugate coordinates. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used arXiv v1, §1, pages 1–2 for natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and all root multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, §1.2, pages 3–4, (1.2) for the center condition, signs and boundary zeros. |
| [Finding](#finding) | [Smy08 U003 Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I matched the degree and conjugates to the definition in the retained v2 inspection. |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic polynomial discriminant convention in §9. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | I checked Theorem 1.1 on page 1 and §3 on pages 3–7 at the recorded scope for arbitrary full orders, complex weights and cocompactness. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers solely to delimit this intermediate result. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the contextual implication from failure of a gap to shrinking reciprocal records. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and recorded inspection of pages 169–175 for the record context. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict inequality and exclusions on page 169 as used in C933. |
| [Finding](#finding) | [C855 v2 (SC20)](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the motivating second moment for nontorsion units at the actual degree. |
| [Finding](#finding) | [C926 v48 (4)](../../claims/Yin_C_G0926_v48.md#gram-bound) | I checked the contextual relation between total expansion and the lattice Gram determinant. |
| [Finding](#finding) | [R1860](Yin_R_G1860_v1.md#finding) | I checked the recorded Tro22 Theorem 4.2 attribution and the scopes covering (4)–(5) of C926 v48. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | I compared the recorded Vandermonde check for C926 v10 with the changed column scaling. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the recorded scope for strict records and the Smy71 threshold. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the recorded coverage of (SC20) within the raw second moment argument. |
