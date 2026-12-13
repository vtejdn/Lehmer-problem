---
author: Yin
---

# Independent review of the square root in the absolute codifferent metric

<a id="finding"></a>
## Finding on Yin_C_G0926_v12

**I recommend a proved assessment of the whole candidate at its stated scope.**
I found no mathematical gap or unresolved necessary source input in (1)–(13).
The sharp constants concern (4) for complex inputs.
Estimate (1) holds for the stated powered orders, (2) applies to the specified rank perturbations, and (3) gives necessary conditions under the additional volume bound.
This finding makes no adoption or Task decision.

At 2026-12-13T03:30 UTC I completed this review for Sheng Yin of [C926 v12](../../claims/Yin_C_G0926_v12.md), lines 1–347, SHA-256 `6EC7130E3E96AC7BB459D7DEF2A64E45B566A63BF58F8F4DEB9CC7F83A994360`.
I was the independent Codex reviewer in a separate context, with no role in proof development or repair and no discussion with the proposer.
I received the fixed input, the requested scope and project instructions.
I formed my findings from the candidate and the requisite mathematical arguments before consulting the older R findings cited below.
I checked the current text of the dependencies, including the finite estimate for the actual varying sets.

### The row determinants and the triangular factor

I use \(m=\sum_i\log a_i\) for the monic polynomial and \(\log|\operatorname{disc}P|=2\sum_{i<j}\log|\beta_i-\beta_j|\).
This agrees with [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) and [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The measure is total, including when some roots lie on the circle, and the discriminant is that of the polynomial.
For the single-matrix calculation I used an arbitrary monic polynomial with distinct nonzero complex roots, degree \(d\ge2\), \(m\le B\) and \(|P(0)|\ge1\).
The last condition enters the adjacent-pair argument.

Write \(f=\sqrt{P^\flat}\), \(f(0)=1\).
The entry in column \(j\) before reversal, apart from the row weight, is \(\sum_{h=0}^{d-1-j}f_h\beta_i^{d-1-j-h}\).
For \(k=|I|>0\), reversing the degree-\(<k\) coefficient lists of \(p_i\) gives \(\prod_{\ell\in I\setminus\{i\}}(z-\beta_\ell)\).
Evaluation at the selected nodes is diagonal with determinant modulus \(|\Delta_I|^2\), where \(\Delta_I\) is their Vandermonde.
Division by the evaluation determinant leaves \(|\Delta_I|\).
The product of the derivative square roots is \(|\Delta_I|\prod_{i\in I,j\notin I}|\beta_i-\beta_j|^{1/2}\).
Thus the normalized square coefficient matrix has determinant modulus \(e^{c_P(I)}\), with each crossing counted once.

After reversing the \(d\) output columns the row matrix is this square matrix times the ordinary transpose of the first \(k\) columns of \(T_d(f/P_I^\star)\).
The transpose has the same volume as those columns by conjugation of the Gram matrix.
Its leading \(k\)-minor is one, proving (6) and nonnegativity of the second term.
For \(k=d\) the only minor has modulus one and \(c_P(I)=0\).
The empty volume is also one.
Every row volume is bounded by the norm of the corresponding exterior power, by applying the adjoint to a coordinate wedge.
The singular vector bases give the product of the largest \(k\) singular values for that norm, including the empty product.
This proves \(c(P)\le E(W_P)\), and \(|\det W_P|=1\) gives \(E(W_P^{-1})=E(W_P)\).

For an exterior root, the denominator \(1-t/\bar\beta_i\) has no closed-disk zero and the boundary ratio has modulus \(a_i\).
Factors for roots on or inside the circle cancel.
Compression of multiplication on circle \(L^2\) therefore bounds \(T_d(P_I^\star/P_I^\flat)\) by \(e^{m_I}\).
Its determinant is one, so the top \(k\) singular product of its inverse equals the top \(d-k\) product of the original.
Applying that inverse on the left of the first \(k\) columns for \(h=f/P_I^\flat\) proves (7).
Only truncated inversion is needed.
For \(h_s\) the exponent of the scaling factor in a minor on indices \(j_1<\cdots<j_k\) is \(-s(\sum_i j_i-k(k-1)/2)\).
The difference of sums ranges from zero on the first \(k\) rows to \(k(d-k)\) on the last \(k\).
Summing squares then costs at most \(sk(d-k)\) in log volume.

### Two checks of the finite Toeplitz bound

For each fixed input and \(s>0\), \(h_s\) has a zero-free analytic extension to \(|t|<e^s\), with its chosen logarithm zero at zero.
Completing the \(k\) shifts to infinite coefficient vectors increases the Gram matrix in positive semidefinite order.
By Parseval the completed determinant has symbol \(e^L=|h_s|^2\) for circle probability measure, up to transpose.
The real function \(L=2\Re\log h_s\) and \(e^L\) are continuous, \(\widehat L(0)=0\), and \(\widehat L(n)=[t^n]\log h_s\) for \(n>0\).
After subtracting earlier shifts the residual is a monic polynomial times \(h_s\).
Reversing and conjugating just the polynomial preserves its boundary modulus and gives a product with constant term one, hence norm at least one.
The successive determinants thus increase weakly.
I checked and accept [Simon, Sim05b, arXiv:math/0402110v1, pp. 1–3, Theorem 1.1 (1.5)](https://arxiv.org/pdf/math/0402110#page=3) at statement and application depth.
His \(D_n\) has size \(n+1\), so the determinant of size \(k\) is bounded by the limit \(\exp\sum_{n>0}n|\widehat L(n)|^2\).
The factor \(1/2\) in (8) converts the log determinant to log volume.
No rate for a changing symbol enters.

I also checked the alternative in lines 160–164 independently of this limit theorem.
In [C147 v84](../../claims/Yin_C_G0147_v84.md#section), lines 55–67, take a degree-\(p\) polynomial \(O\) with \(O(0)=1\) and no zeros in the closed disk.
Use \(k+p\) rows for its convolution so that the first \(k\) columns contain the complete shifts.
For this unit triangular matrix \(A\), the leading \(k\)-minor of \(A^*A\) equals the complementary \(p\)-minor of \(A^{-1}(A^{-1})^*\) by the Schur complement.
Writing \(c_j=[t^j](1/O)\), zero for \(j<0\), the latter Gram entries sum \(c_{h+i}\bar c_{h+j}\) over \(1-p\le h\le k\), \(0\le i,j<p\).
Extending the upper endpoint to infinity adds positive semidefinite outer products and gives the Gram matrix of \(t^{p-1-i}/O\).

For \(O=\prod(1-\bar b_i t)\), \(|b_i|<1\), the geometric kernels have Gram determinant \(|\Delta_b|^2/\prod_{i,j}(1-\bar b_i b_j)\) for distinct nodes.
The change of basis in [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance), lines 60–73, cancels the numerator by the same reversed evaluation calculation.
The determinant extends through repeated nodes by continuity of the inverse weight.
Its log is \(\sum_{n>0}|\sum b_i^n|^2/n=\sum_{n>0}n|[t^n]\log O|^2\).
A constant factor \(O=1\) gives equality directly.
Neither real coefficients nor the reciprocal pair and resultant hypotheses of the larger prediction theorem are used here.
On a fixed disk of radius strictly between \(1\) and \(e^s\), the Taylor polynomials of \(h_s\) eventually stay zero-free and their ratios to \(h_s\) tend uniformly to one.
The logarithms normalized at zero converge uniformly there, so their coefficients have a common geometric majorant by Cauchy's formula.
This justifies passage in the weighted series as well as in the finite Gram entries and proves the same (8).

### Cancellation, constants and the lower cut

The normalized distance is \(|u_i-u_j|\) on the same side of the circle and \(|1-u_i\bar u_j|\) on opposite sides.
The difference \(|1-u_i\bar u_j|^2-|u_i-u_j|^2\) is \((1-|u_i|^2)(1-|u_j|^2)\).
Also \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0\) for \(|z|\le1\).
Thus the reflected estimate works for every \(s>0\), even if folded points coincide.
The absolutely convergent kernel series gives \(\mathcal E\ge0\), and the distance bound gives \(G_{ij}\ge0\) for every off-diagonal pair.
Adding \(\mathcal G\) cancels all off-diagonal \(K\)'s.
The exact remainder is
\[
 \sum_i K_{ii}-\log|\operatorname{disc}P|+2(d-1)m+sd(d-1),
\]
which proves (9).

In (8) the logarithm has coefficients \(-e^{-sn}\sum_i\epsilon_i u_i^n/(2n)\).
The signed quadratic form differs from \(\mathcal E\) by \(-4\sum_{i\in I,j\notin I}K_{ij}\), from two orientations each changing sign.
The coefficient \(1/8\) in (10) therefore cancels the entire crossing \(K\) contribution from \(c_P(I)\).
Writing \(q=k(d-k)\), the residual radial cost is \(sq-sq/2=sq/2\).
The remaining logarithms of the radii give
\[
 (d-k)m_I-\tfrac12\big((d-k)m_I+k(m-m_I)\big)=(dm_I-km)/2.
\]
This recovers (11) also at \(k=0,d\).

At \(s=1/(2d)\) we have \((1-r)^{-1}\le 2d\), so
\[
 \mathcal E+\mathcal G\le D(P)+d(\log 2+2B+1/2).
\]
Since \(2\mathcal G_I\le\mathcal G\), the energy terms in (11) cost at most \((\mathcal E+\mathcal G)/4\).
The other terms cost at most \(d/16+dB/2\).
At each \(k\) the squared Hilbert–Schmidt norm of the exterior power is the sum of the squared row volumes, since these list all the squared minor moduli.
Bounding the operator norm by this norm costs at most \(d(\log 2)/2\) in the logarithm, with no sum over \(k\) needed.
In particular one valid bound is
\[
 E(W_P)\le D(P)/4+d\,C(B),\qquad C(B)=B+\tfrac34\log 2+\tfrac3{16}.
\]
It retains the signed \(D(P)\), including when negative.

For the lower bound the negative log radii have total absolute value at most \(m\) by the constant term.
Projecting radially to the unit circle and summing the disjoint angular gaps bounds the sum of paired distances by \(A_B=2\pi+2e^BB\), also for tied arguments.
In the ordered-pair identity for \(8c_P(I)\) an unordered crossing contributes \(-4\log|\beta_i-\beta_j|\), and a noncrossing contributes zero.
Only the prescribed pairs have nonzero expected sign product, equal to \(-1\), including when there is an independent singleton.
By concavity some orientation gives
\[
 8c(P)\ge-\log|\operatorname{disc}P|+2\ell\log(\ell/A_B).
\]
Here \(\ell=\lfloor d/2\rfloor\ge d/3\), and \(d\log d-2\ell\log\ell\le\log d+d\log 3\).
This gives the lower coefficient of (4) for all \(d\ge2\).

### Alternation and both sharpness tests

On the circle the squared quotient for \(G_{ij}\) is \(1+\sinh^2s/\sin^2(x/2)\).
The composition in line 250 gives convexity and monotonicity on \((0,\pi]\), with derivative zero at \(\pi\).
Twice integrating yields the stated positive mixture of \((v-x)_+\) and the nonnegative constant \(\phi(\pi)\).
For \(v\le\pi\) the two points lie in a moving arc for a set of starting angles of length \((v-x)_+\), including zero measure for antipodes.
All pair distances are positive, so the singularity at zero causes no integration issue.
An arc selects a consecutive cyclic block.
For even \(d\) alternation balances every such block, including those crossing angle zero, and the full set.
It maximizes the crossing count in each block and hence \(\mathcal G_I\) at each \(s\).

For the alternating signs the primitive \(B_0\) has absolute value at most one.
Integration of each jump contributes \((1-e^{in\theta_i})/(2\pi in)\) times its sign, including at \(\theta_i=0\).
The constant contributions cancel.
With normalized Parseval and \(\sup_{x>0} xe^{-x/d}=d/e\), the signed energy is at most \(4\pi^2d/e\).
For \(I_0\) the crossing \(K\)-sum is \((\mathcal E-\mathcal E_\pm)/4\) and the \(s\)-term in \(c_P(I_0)\) is \(-sd^2/8\).
Subtracting this cut from (11) and allowing the exterior norm loss gives
\[
 0\le E(W_P)-c_P(I_0)
 \le d\left(\frac{\pi^2}{2e}+\frac18+\frac{\log 2}{2}\right).
\]
This proves (5) without a separation bound or an assumption that the largest singular product occurs at size \(d/2\).

For the two grids each internal discriminant modulus is \(l^l\) and the crossing product is \(|e^{i\theta}-e^{-i\theta}|^l\).
The latter is squared in the full discriminant, giving \(D=d\log(1/\sin\theta)\) and grid cut \(D/4-d(\log 2)/4\).
As \(l\to\infty\) and \(\theta\downarrow0\), \(D/d\to\infty\) and (4) squeezes both ratios \(c(P)/D,E(W_P)/D\) to \(1/4\).

For the semicircle \(x=\pi|i-j|/d\), so \(\sin(x/2)\ge|i-j|/d\) and \(\sinh(1/(2d))\le1/d\).
Thus \(G_{ij}\le 1/(2|i-j|^2)\), giving \(\mathcal G=O(d)\).
Keeping the coefficient \(1/8\) on \(\mathcal E\) in (11) now gives \(E(W_P)\le D/8+O(d)\) by (9) and the same exterior norm bound.
The first moment has modulus \(1/\sin(\pi/(2d))\), so \(\mathcal E\gg d^2\) and (9) gives \(D\gg d^2\).
Both ratios tend to \(1/8\).
These examples satisfy the single-polynomial hypotheses with \(m=0\).
They establish no optimality claim for the arithmetic graphs.

### The powered orders and the graph comparison

I checked [C926 v10](../../claims/Yin_C_G0926_v10.md#statement) on the actual dyadic pair.
If the unit had all conjugates of modulus at most one, the integral monic polynomials on the full power lists would have bounded coefficients, forcing the powers into a finite set and contradicting nontorsion.
Full degree makes each list a simple complete orbit, so the two irreducibles have different positive measures \(a\,m(\alpha)\) and \(2a\,m(\alpha)\).
They are disjoint, inversion has no fixed conjugates, \(d\) is even and both constant terms have modulus one.
Thus \(F\) is a nonempty distinct set with log radius sum exactly \(M\).

For \(a=2^j\), \(j\ge1\), squaring the roots sends each coefficient \(x_i\) to \(x_i^2+2H_i(x)\) with integral \(H_i\), by symmetric polynomials modulo two.
The first squaring preserves the vector modulo two and each iteration gains one digit since \(x_i+y_i\) is even for congruent inputs.
This gives \(R^\star-Q^\star=2a\Delta\) with \(\Delta\in\mathbb Z[t]\) and \(\Delta(0)=0\).
Writing \(h_0=1+av\) gives \(v+(a/2)v^2=\Delta/Q^\star\).
The zero-constant solution is integral by recursion, including \(a=2\).
Consequently \(C=S T_d(h_0)S\) in the power bases is unimodular and \(I_C=1\).
This concerns the full graph, without imposing identity modulo \(2a\).

Interpolation gives the trace pairing as \([z^{d-1}](fg\bmod P)\), equivalently \([t^{d-1}](\widehat f\widehat g/P^\star)\) by expansion at infinity.
The anti-triangular matrix has unit anti-diagonal, giving the stated codifferent generator for the power order.
Truncation preserves this coefficient and \(h_0^2/R^\star=1/Q^\star\) gives the isometry.
For the canonical metric a conjugate pair is a real two-plane with squared norm \(2|z|^2\) in weighted coordinates.
The basis \((1,1)/\sqrt2,(i,-i)/\sqrt2\) becomes unitary on complexification, so the absolute Vandermonde determinant divided by the product of the square roots gives real covolume one without an extra power of two.
In any allowed normal metric the distinct eigenlines are orthogonal, with positive diagonal rescalings equal on conjugate lines and of product one.

The bilinear trace has diagonal phases \(\Pi_P=\operatorname{diag}(|P'(\beta_i)|/P'(\beta_i))\).
Hence \(U^{-1}=\Pi_Q^{-1}U^t\Pi_R\) and \(|\det U|=1\).
Complementary minors of \(U\) have equal moduli by the inverse minor identity, including zero minors by continuity and the two extreme minors directly.
For a matrix \(V=D_1 U D_2\) encoding both field multipliers and the metric changes, the absolute scaling factors of complementary minors multiply to \(|\det V|\).
Pairing their squares by arithmetic–geometric mean in the sum of all squared minors gives
\[
 \det(I+V^*V)\ge|\det V|\det(I+U^*U).
\]
For any rational isomorphism the domain \(D_A\) has full rank by clearing denominators.
The graph volume is \(I_A\sqrt{\det(I+V^*V)}\) in the chosen coordinates and \([O_R:AD_A]=I_A|\det V|\).
For \(A=m_b C m_c\) this gives exactly the nonnegative addition \(\tfrac12\log(I_A[O_R:AD_A])\) in v10 (3).
Only the Gram formula of [C926 v1 (4)](../../claims/Yin_C_G0926_v1.md#graph) is needed, independently of any prescribed residue identification.

### The finite capacity input with varying branch points

I checked both sides of [C858 v21 (2)](../../claims/Yin_C_G0858_v21.md#determinant) at \(N=d\), including why the constants survive variation of \(F\).
The reciprocal coordinate \(t=1/z\) gives simple branch values \(1/b\) and the factors in \(w^2\) have poles \(\bar b\) outside the disk.
The positive germ has \(w(0)=e^{-M/2}\).
In \(z\) all denominator points have the index of zero on an exterior loop.
Thus the parity condition, also for odd cardinality, is precisely the one for the single-valued choice of sheet on the unbounded complement.

For \(r_F=|F|\) the compact double has \(2r_F\) simple branch values and first Betti number \(2r_F-2\).
The prescribed differentials have residues \(+1,-1\) at the reflected pole and pole, with the half residues at infinity combining correctly also over zero.
The \(r_F-1\) polynomial differentials are regular through infinity and independent.
Their real period map is injective by constancy of a global harmonic primitive and thus onto by dimension.
Subtracting half the constant sum of the primitive's real part and its reflection gives zero boundary data.
The maximum principle and Green's identity give positivity, uniqueness and symmetry.
In particular the **sum** of the two pole functions is \(-\log|t|\), since the coefficient is one at each pole.
The constant \(c\) at \(P_+\) is \(-G(P_-,P_+)\).
No averaged pole normalization from Sta75 is used.

The absolute difference of the two Green functions descends and extends by zero over the disk.
It vanishes at the branch points, and wherever it is positive the signed difference selects a unique positive sheet.
At infinity its expansion is \(\log|z|+2c+O(1/|z|)\).
The normal flux on a positive regular level \(s\) divided by \(2\pi\) gives a probability with constant log-distance potential \(s-2c\) on the sublevel set.
The smooth level has mass \(O_s(h)\) in disks of radius \(h\), ensuring finite energy and continuity through the level.
Mutual integration against equilibrium identifies the log capacity, and nested compact continuity gives \(-2c\) at zero.

For the converse I checked the thickening argument for arbitrary admissible compact sets, including holes.
With sign reversed from [C855 v7 (5)](../../claims/Yin_C_G0855_v7.md#energy), the equilibrium log-distance potential minus log capacity is nonnegative everywhere and has zero average against finite-energy probabilities on the compact set.
Indeed the capped empirical Vandermonde energies give the minimum energy, first variation gives equality almost everywhere for the minimizer and comparison with a nearest support point costs at most \(\log 2\) times the local mass plus a vanishing far-field error.
Atomlessness and the maximum principle give the global bound, hence the mutual equality.
Area means and the interior tangent disk at each boundary point of the thickening force vanishing there by subharmonicity and upper semicontinuity.
For the two signed lifts above a regular level the mixed integral uses the normal derivative of the original Green difference, so no derivative matching across the extension by zero is needed.
Each deleted pole circle contributes \(2\pi\) times the corresponding expansion including its regular constant.
The energy of the difference tends to \(4\pi(2c+l_\epsilon+s)\ge0\).
Letting \(s\) then \(\epsilon\) decrease to zero proves \(L(F)=-2c\).
Both compact limits follow by taking the limit of each fixed-size Vandermonde maximum before the infimum over sizes.

The nondecreasing-radius slits stay disjoint even for equal arguments by the common small twist.
The two cut disks and one band per slit give the integral cycle basis \(e_j-e_{r_F}\).
The moving-pole differential has continuous regular part after removing its simple pole, including at a branch tip by cancellation of \(s+v\) in the local formula of v21.
The corrected periods tend to zero at boundary endpoints.
A transverse crossing changes the raw argument by one turn up to sign, while detouring preserves the exponentiated character.
Thus the first \(r_F-1\) arcs give independent coordinate windings.
The lift has form \(x+b(x)\) with bounded continuous periodic \(b\), so Brouwer applied to \(y-b(x)\) on a sufficiently large ball gives surjectivity.
For \(r_F=1\) no correction is needed.
Each chosen pole on slit \(i\) costs at most \(-\log|t|\le\log|b_i|\) by symmetry and the two-pole sum.
The total cost is at most \(M\), regardless of conditioning of the periods.

For row \(k\) of \([I\ T_N(w)]\) restrict to coefficient vectors \((p,q)\) of norm at most one in the common kernel of the earlier rows.
Then \(|p+wq|^2 e^{2kG(\cdot,P_+)}\) extends across the pole because the first \(k\) coefficients vanish.
Its sheet sum is subharmonic also at a branch value by even and odd decomposition in the square-root coordinate.
The boundary mean is at most two, giving restricted norm at most \(\sqrt2 e^{-kc}\).
The \(k\)-th Green factor power times the inverse-character correction is bounded by one and has leading modulus at least \(e^{-kc-M}\).
Its even part and its odd part divided by \(w\) descend holomorphically.
The circle means bound the squared coefficient norm sum by one since \(|w|^2\to1\) uniformly at the circle for each individual set.
Truncating both functions below \(N\) preserves the required jets.
Multiplying the restricted norms by Gram–Schmidt now gives
\[
 -NM\le\log J_N(w)-N(N-1)L(F)/4\le N(\log 2)/2.
\]
This is a finite statement for every set and length, with no common convergence rate, fixed-input asymptotic or selected square minor required.

### Returning to \(U\), perturbations and partial pairings

The cancellation of the interior and circle factors gives \(w^2=e^{-M}Q^\star R^\star/(Q^\flat R^\flat)\).
Squaring and comparing constants at zero gives \(h_0\sqrt{Q^\flat}/\sqrt{R^\flat}=e^{M/2} w Q^\flat/Q^\star\).
Here \(W_Q^{-1}=T_d(1/\sqrt{Q^\flat})S V_Q^{-1}\).
The product of the triangular symbols in (12) is \(\sqrt{R^\flat}\,(e^{M/2}Q^\flat/Q^\star)\,w/\sqrt{Q^\flat}=h_0\), recovering the actual \(V_R S T_d(h_0)S V_Q^{-1}\).
These are products of truncated germs, including when a denominator has a zero in the disk.

Set \(X=T_d(Q^\flat/Q^\star)\).
The bounded analytic quotient is the symbol of \(X^{-1}\), so \(\|X^{-1}\|\le e^{m(Q)}\).
Its determinant is one and both expansions cost at most \(d\,m(Q)\).
The scalar and its inverse cost at most \(dM/2\) each.
For any middle matrix \(Y\), subadditivity applied in both directions therefore gives
\[
 \left|E(W_R e^{M/2}X Y W_Q^{-1})-E(Y)\right|
 \le \frac{D^+(Q)+D^+(R)}4+d\big(2C(B)+B/3+B/2\big),
\]
since \(m(Q)=M/3\).
For \(Y=T_d(w)\) this proves (13).
Each replacement of \(E\) by half the log Gram determinant with identity adds between zero and \(d(\log 2)/2\) by the scalar singular value inequality.
The two Gram orientations have the same determinant.
Using \(I_C=1\) and the finite estimate gives (1).
For example a common allowance in (1) and (2) for the term \(O_B(d)\) is
\[
 d\left(2C(B)+5B/6+\log 2+\max\{B,(\log 2)/2\}\right).
\]

For \(A\), the coordinate changes and removal of the fixed invertible outer factors preserve the rank of the difference, including on complexification.
Put \(T=T_d(w)\) and \(Y=T+Z\).
If \(h=\operatorname{rank}Z\), the first \(i+h\) right singular directions of \(T\) meet \(\ker Z\) in dimension at least \(i\).
Thus \(s_i(Y)\ge s_{i+h}(T)\) through \(i=d-h\).
The radicand is bounded by one on the disk and nonvanishing for \(|t|<e^{-\rho}\).
Cauchy's estimate there gives \(|[t^j]w|\le e^{j\rho}\), hence \(\|T\|\le d e^{(d-1)\rho}\) by the shift expansion.
At most \(h\) positive logarithms are lost, proving the rank cost with \(r_0\ge h\), including zero rank and allowances at least \(d\).
Apply the preceding comparison to \(Y\), use the lower capacity bound for the original \(T\), and add \(\log I_A\) for the actual domain.
This proves (2) without a size bound on the perturbation or a congruence assumption on \(A\).

The normal metric comparison gives \(\mathcal V_{\rm can}(C)\le Hd\) under the hypothesis of (3).
The integral nonzero polynomial discriminants give \(D^+(Q),D^+(R)\le d\log d\), so division by \(d(d-1)/4\) in (1) proves the first estimate in (3).
I checked the lower side of [C855 v9 (10)](../../claims/Yin_C_G0855_v9.md#statement) for the same union.
Pairs cost Euclidean distance and singletons distance to the disk, with no restriction against pairing within one orbit.

For \(s_0=\min(1,\delta)>0\) put \(s=s_0/4\).
The threshold graph including the disk has an odd component away from the disk, since otherwise pairing unmatched child roots in spanning trees and leaving the disk's remaining children single would cost at most \(2s<\delta\).
Filling a competitor preserves capacity by maximizing each Vandermonde coordinate on the boundary of each hole.
Its distances to that odd component cover \([0,s/2]\), since a missing level would allow a regular union of disks enclosing just that component, with boundary loops in the unbounded complement and odd total winding.
The interval arcsine probability lifts to the compact sublevel by approximating it with atomic measures and taking a weak limit.
The distance map is 1-Lipschitz and the lifted radii are between \(1+s/2\) and \(e^B+1\).
Thus the log moment is at least \(s_0/9\) and Green energy at most \(\log(C_B/s_0)\), with \(C_B=32(1+(e^B+1)^2)\), using interval energy \(\log(8/s)\).

Only the trial direction of v9 (5) is required.
For a positive multiple \(\tau\) of this lift, the sweep identity gives energy \(I_G(\tau)-2M(\tau)\) for normalized arclength plus \(\tau\) minus its sweep.
The finite Green energy and separation from the disk ensure absolute logarithmic integrability, and [C855 v7 (6)](../../claims/Yin_C_G0855_v7.md#energy) permits the signed trial.
Indeed the zero-mass difference has nonnegative energy by the truncated Gaussian integral and the equilibrium upper bound for the inverse-distance logarithm has the required sign against the subtracted part.
Optimizing the multiple and taking the infimum gives \(L(F)\ge s_0^2/(81\log(C_B/s_0))\), independent of label count.
Hence \(s_0<1\) eventually, and for \(s_0>d^{-1/2}\) the denominator logarithm is at most \(\log C_B+\tfrac12\log d\).
Taking square roots gives the second bound of (3).
The smaller range and zero cost satisfy it directly, and the all-singleton cost at most \(e^B-1\) handles bounded degrees.

### Sources, prior findings and limits

I checked mathematical validity and source applicability separately.
For the measure and discriminant conventions I compared the cited U passages with Den09, arXiv:0905.0604v1, p. 1, and Smy08, §9, the display at (33).
I used the one-variable root formula, with no identification of the total measure with normalized Weil height.
The Simon citation above identifies the sharp strong Szegő theorem in the stated edition.
The monotonicity argument and the Taylor-polynomial passage are local steps.

For the determinant calculations I checked [Krattenthaler, Kra99, arXiv:math/9902004v3, §2.1, pp. 5–6, (2.1) and (2.7)](https://arxiv.org/pdf/math/9902004#page=5).
For the geometric kernels take \(X_i=1/\bar b_i,\ Y_j=-b_j\) in the double alternant and multiply row \(i\) by \(X_i\).
The denominators are nonzero and continuity covers coalescence.
For the exterior norm identity I used the singular basis proof and the statement check of [R1615](Yin_R_G1615_v1.md#finding) for [Tro22, §2.5, Proposition 2.36, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), concerning products with distinct indices for square operators.

I checked the power-order dual in Con26g, Theorem 3.7, pp. 6–7, and the nonempty proper minor convention and exchanged indices in [BS11, Theorem 1 (1), p. 3](https://www.isid.ac.in/~rbb/identities.pdf#page=3).
[Knill, Kni14, arXiv:1306.0062v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) takes transpose, so the pair \(\bar V,V\) gives the absolute squares including the empty minor.
[BN23, Theorem 2.1](https://link.springer.com/article/10.1007/s10959-022-01163-3) gives the rank inequality in the second direction displayed there.
These attributions match the direct calculations in v10.
For the capacity comparison I checked the disk and interval normalizations in Saf10, Theorem 1.9 and Examples 1.10–1.11, and accept the closed-ball fixed point theorem in [Hat02, author electronic edition](../literature/Hat02/readme.md#edition), Corollary 2.15, pp. 114–115, at statement and application depth.

After my own examination I compared the independent findings and their target bindings.
[R1327](Yin_R_G1327_v1.md#finding) and [R1337](Yin_R_G1337_v1.md#finding) agree on the covariance determinant and complementary compression, [R1126](Yin_R_G1126_v1.md#finding) on the coefficient congruence, and [R1530](Yin_R_G1530_v1.md#finding) and [R1540](Yin_R_G1540_v1.md#finding) on the potential signs, sweep and pairing bound.
The first 26,744 bytes of v21 match the SHA-256 in [R1619](Yin_R_G1619_v1.md#finding).
Its observation about the averaged pole formula in Sta75, p. 560, does not affect the unaveraged identity or the independently constructed character correction.
[R1620](Yin_R_G1620_v1.md#finding) concerns the earlier v10 text.
I checked the present v10 interfaces directly, including the added classical references and the resolved v21 input, without assuming byte identity with that draft.
Neither older finding supplies the new combined evaluation estimate.

I found no outstanding attribution issue affecting this use.
I did not audit complete external proofs, determine priority or perform proof-assistant verification.
The finding covers no separate theta-height comparison or Salem asymptotic and establishes neither sufficiency of a partial pairing nor existence of a bounded-volume lift on every shrinking family.
The rank comparison for arbitrary rational isomorphisms is in the canonical metrics.
The estimates do not settle the [unrestricted G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v12 statement](../../claims/Yin_C_G0926_v12.md#statement) | Entire fixed candidate, lines 1–347, including (1)–(3), the metric and rank hypotheses, all arguments below and limits on the implications. |
| [Finding](#finding) | [Discriminant error](../../claims/Yin_C_G0926_v12.md#discriminant-error) | Total signed difference, positive part and polynomial normalization for complex and integral inputs. |
| [Finding](#finding) | [Single evaluation](../../claims/Yin_C_G0926_v12.md#evaluation) | Full hypotheses and conclusions (4)–(5), including sharpness scope, even cyclic case and absolute errors. |
| [Finding](#finding) | [Combined matrix](../../claims/Yin_C_G0926_v12.md#combined-matrix) | Folding, formal root, bases, derivative metric, singular expansion and crossing convention. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0926_v12.md#rows) | Every row set in (6), reversed evaluation, normalized Vandermonde, volumes, both endpoints and inversion. |
| [Finding](#finding) | [Triangular part](../../claims/Yin_C_G0926_v12.md#analytic-factor) | (7)–(8), complementary singular products, every scaled minor, projection, Sim05b Theorem 1.1 and the independent polynomial proof with its limit. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0926_v12.md#kernel) | All of (9)–(11), energy signs, radial and mass terms, choice of scale, exterior norm and upper coefficient. |
| [Finding](#finding) | [Distance deficit](../../claims/Yin_C_G0926_v12.md#distance-deficit) | Diagonal, ordered and crossing sums, sign convention, nonnegativity and folded collisions. |
| [Finding](#finding) | [Adjacent pairs](../../claims/Yin_C_G0926_v12.md#lower) | Total radial cost, ties, odd singleton, expected cut and uniform lower coefficient. |
| [Finding](#finding) | [Alternating partition](../../claims/Yin_C_G0926_v12.md#alternating) | Arc representation and maximization, Fourier normalization, signed error and both sides of (5). |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0926_v12.md#sharp) | Both families, discriminants, grid cut, semicircle estimates and limiting ratios. |
| [Finding](#finding) | [Trace graph](../../claims/Yin_C_G0926_v12.md#graph) | Complete (12)–(13) and deduction of (1)–(3), perturbed middle matrix, indices, pairing inversion and scope. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and one-variable root formula, including circle roots. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant with squared unordered differences. |
| [Finding](#finding) | [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) | Reversal and evaluation determinant, geometric kernels, inverse-weight determinant and repeated interior nodes. |
| [Finding](#finding) | [C147 v84](../../claims/Yin_C_G0147_v84.md#section) | Lines 55–67 for the finite compression of any normalized zero-free polynomial factor. |
| [Finding](#finding) | [C926 v10 data](../../claims/Yin_C_G0926_v10.md#statement) | Full-degree dyadic powers, distinct irreducible actions, actual exterior union, budget and definitions for the lift. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Trace form, absolute codifferent metric, real structure and normality. |
| [Finding](#finding) | [C926 v10 lift](../../claims/Yin_C_G0926_v10.md#lift) | (1) with two reversals, formal sign and truncation. |
| [Finding](#finding) | [C926 v10 volumes](../../claims/Yin_C_G0926_v10.md#volumes) | Full rational domain, index, allowed metrics, multipliers and unnormalized log covolume. |
| [Finding](#finding) | [C926 v10 bounds](../../claims/Yin_C_G0926_v10.md#bounds) | Integral isometry and (3), with (4)–(5) used only to compare error scales. |
| [Finding](#finding) | [C926 v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | (6)–(7), trace dual, conjugate planes, covolume and normal rescaling. |
| [Finding](#finding) | [C926 v10 integrality](../../claims/Yin_C_G0926_v10.md#congruence) | Isometry and integral triangular recursion (8) through unimodularity. |
| [Finding](#finding) | [C926 v10 minimum](../../claims/Yin_C_G0926_v10.md#minimization) | Phases, complementary minors, all diagonal factors and both indices in (3). |
| [Finding](#finding) | [C926 v10 reflection](../../claims/Yin_C_G0926_v10.md#reflected) | Distance inequalities at arbitrary radius in the open unit interval. |
| [Finding](#finding) | [C926 v10 expansion](../../claims/Yin_C_G0926_v10.md#evaluation) | Exterior powers, product, inverse and Gram bounds in (12). |
| [Finding](#finding) | [C926 v10 germ](../../claims/Yin_C_G0926_v10.md#capacity) | Normalization (14), circle compression and actual coordinate matrix in (15). |
| [Finding](#finding) | [C926 v10 perturbation](../../claims/Yin_C_G0926_v10.md#rank) | Rank transport, interlacing and germ radius bound prior to evaluation. |
| [Finding](#finding) | [C926 v10 scope](../../claims/Yin_C_G0926_v10.md#scope) | Integrality and distinct irreducible actions, with no inference for unrestricted graphs. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Singular product normalization and normal automorphisms only. |
| [Finding](#finding) | [C926 v1 graph](../../claims/Yin_C_G0926_v1.md#graph) | Gram and domain formula in (4) only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) at the prime two for the full power lists. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient contraction at two, including repeated residues. |
| [Finding](#finding) | [C909 v1](../../claims/Yin_C_G0909_v1.md#transfer) | Both cases of normalized distance under reflection. |
| [Finding](#finding) | [C858 v21 disk problem](../../claims/Yin_C_G0858_v21.md#statement) | Simple exterior set and corrected parity on all competitors. |
| [Finding](#finding) | [C858 v21 germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Branch points, scalar, sheet and unit boundary modulus. |
| [Finding](#finding) | [C858 v21 volume](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Truncated multiplication and row Gram square root. |
| [Finding](#finding) | [C858 v21 determinant](../../claims/Yin_C_G0858_v21.md#determinant) | Both finite errors in (2) for the actual varying union at length \(d\) with total log radius budget \(B\). |
| [Finding](#finding) | [C858 v21 Green functions](../../claims/Yin_C_G0858_v21.md#existence) | Residues, periods, reflection, symmetry and sum in (3). |
| [Finding](#finding) | [C858 v21 moving pole](../../claims/Yin_C_G0858_v21.md#moving-pole) | Regular parts and endpoint continuity on the character paths. |
| [Finding](#finding) | [C858 v21 capacity](../../claims/Yin_C_G0858_v21.md#capacity) | Nodal set, winding, regular-level flux and log capacity constant. |
| [Finding](#finding) | [C858 v21 comparison](../../claims/Yin_C_G0858_v21.md#comparison) | Thickening, lifted levels, energy comparison and nested limits for arbitrary competitors. |
| [Finding](#finding) | [C858 v21 characters](../../claims/Yin_C_G0858_v21.md#characters) | Green factors, slit homology, windings, fixed point and quantitative cost in (5). |
| [Finding](#finding) | [C858 v21 rows](../../claims/Yin_C_G0858_v21.md#rows) | Upper and lower restricted norms, descent, truncation and summation. |
| [Finding](#finding) | [C858 v21 inputs](../../claims/Yin_C_G0858_v21.md#inputs) | Fixed point application and independence of the averaged-pole comparison. |
| [Finding](#finding) | [Hat02 edition](../literature/Hat02/readme.md#edition) | Author electronic edition for Corollary 2.15 on the closed ball. |
| [Finding](#finding) | [C855 v9](../../claims/Yin_C_G0855_v9.md#statement) | Disk and winding definitions, partial matching, lower side of (10) only. |
| [Finding](#finding) | [C855 v9 trial](../../claims/Yin_C_G0855_v9.md#variation) | Green kernel and scaling the trial in (5) for support separated from the disk. |
| [Finding](#finding) | [C855 v9 lifting](../../claims/Yin_C_G0855_v9.md#power) | Probability lift under a compact surjection only. |
| [Finding](#finding) | [C855 v9 pairing](../../claims/Yin_C_G0855_v9.md#pairing) | Odd component, distance interval and uniform constants. |
| [Finding](#finding) | [C855 v7 energy](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium tests, zero-mass sign and signed trial (5)–(6). |
| [Finding](#finding) | [C855 v7 sweep](../../claims/Yin_C_G0855_v7.md#disk) | (10) with the exterior correction and boundary value. |
| [Finding](#finding) | [C855 v6](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | Decreasing compact continuity from fixed-size maxima. |
| [Finding](#finding) | [C855 v5](../../claims/Yin_C_G0855_v5.md#argument) | Maximum principle for filling holes, one coordinate at a time. |
| [Finding](#finding) | [C855 v4](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation and interval arcsine energy. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity equal to transfinite diameter for compact sets. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and comparison of scope only, without a completion review. |
