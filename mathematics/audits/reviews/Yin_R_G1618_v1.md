---
author: Yin
---

# Independent review of the index and distortion after dyadic decimation

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of (9) and the stated comparison restrictions at the exact scope of [C345 v923](../../claims/Yin_C_G0345_v923.md#statement).**
I found no mathematical gap, missing hypothesis or incorrect constant in lines 1–317.
The restriction for general \(b\) concerns the lower estimate obtained from the index and determinant.
Only the separate application at \(b=1\) bounds the retained mass from above.
The result gives neither an upper bound on the true pressure difference nor a resolution of the [Lehmer question in G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).
The [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) linked in the draft describes the same unrestricted question.

At 2026-12-13T03:01 UTC I completed this mathematical review as a separate Codex reviewer for Sheng Yin.
The fixed input has SHA-256 `1AFA537BFDEADCFABC6D35AA349703DCBEA36D5019E4C61CF17E724021896736`.
I had no role in the development or repair of the proof and received the fixed candidate and checking requirements without proposer discussion, defense or a prior verdict.
I checked the dependent mathematics and formed my findings before consulting the project reviews identified below.
I checked the numerical inequalities with rational arithmetic.
This finding makes no Claim or Task decision.

The two recent proof inputs I examined were [v921](../../claims/Yin_C_G0345_v921.md#statement), lines 1–412, SHA-256 `22032A3D295DDFC472EB40969E10FDE819CA49B269443915866956467FDCA78C`, and [v922](../../claims/Yin_C_G0345_v922.md#statement), lines 1–244, SHA-256 `49B86C6E28C06DBCD020B355645200B89AD4B242F8B9013CD72DB683658C928B`.
I verified the premises directly before the [v921 decision](../../claims/Yin_C_G0345_v921.md#decision-dyadic-comparison-slope) and [v922 decision](../../claims/Yin_C_G0345_v922.md#decision-loss-at-parameter-one) were appended.
The two decisions select these unchanged proof bodies, including the extra slope and Gaussian inputs for line 293.
The reference from v921 line 110 to v922 describes an application and creates no reverse dependence.

### The two grids and the metric (lines 10–87, 92–108 and 310–317)

In the Laurent algebra with \(z^b=w\), multiplication by \(z\) is invertible over \(\mathbb Z[w,w^{-1}]\).
At each \(w\ne0\) the \(b\) evaluations are independent by the Vandermonde determinant.
The determinant of multiplication by \(Q\) is the stated product, so it has integral Laurent coefficients.
Inversion permutes the factors after using the symmetry of \(Q\), and every factor is positive for \(|w|=1\).
The coefficient of \(w^h\) is \((-1)^{(b-1)h}q_h^b\ne0\).
Thus the bandwidth is exactly \(h\) and \(f_0\) is a positive integer by the circle mean.

Factoring \(z^hQ(z)\) shows that each occurrence of \(\alpha\) contributes one occurrence of \(\alpha^b\) to \(w^hF(w)\).
The end coefficients are nonzero.
The required condition is an odd **sum of multiplicities in at least one fibre** after including every factor.
For an irreducible monic polynomial up to sign, if one root keeps its degree at this power, its distinct powered conjugates already exhaust the degree.
This uses only the full list convention in [C911 v1](../../claims/Yin_C_G0911_v1.md#digits).
The assertion assumes nothing at other powers.
For \(Q_0=4-z-z^{-1}\) the minimum is two and the roots \(2\pm\sqrt3\) are simple.
Taking \(Q=Q_0(z^2)\) gives \(F=Q_0^2\) at \(b=2\), so positivity and odd roots before powering alone would be insufficient.

For each required dyadic size \(m=N,bN,2N\), \((1+X)^m+1\) is Eisenstein at two.
The power basis has absolute discriminant \(m^m\).
With valuation of two equal to one, the translated generator has valuation \(1/m\), by the constant and leading terms in that equation.
Distinct fractional valuations on its first \(m\) powers force integral local coefficients for integral elements.
The unitriangular translation and the discriminant therefore give the full integer ring as in [C917 v42](../../claims/Yin_C_G0917_v42.md#field).
This calculation needs no restriction from that claim's application to other polynomials.
In particular \([K:\mathbb Q]=N,\ [K':\mathbb Q]=bN,\ [K':K]=b\).
The relative polynomial \(X^b-w\) has all \(b\) rotations of \(y\) as roots.
Consequently
\[
 \det T=\operatorname{Norm}_{K'/K}(q)=F(w),\qquad
 \mu_K(F(w))=b\mu_{K'}(q)=bV.
\]
The absolute norm of the nonzero integral \(q\) has modulus at least one.

Grouping \(y^{u+bj}\) permutes an orthonormal coefficient basis.
The powers in each power basis are orthogonal with squared norm one for the average over all embeddings, by summing a geometric progression.
Thus multiplication by \(y\) is the signed shift, \(S^b=wI_b\), and the star is the real adjoint.
Commuting rationally with the \(b\)-th shift power means commuting with the algebra \(\mathbb Q[w]=K\), giving exactly \(GL_n(K)\) for invertible maps.
A common integer denominator of \(A\) exhibits a full submodule inside \(\Lambda\).
There are \(nN=rbN\) real coordinates.

For fixed \(\sigma\), \(R_\sigma/\sqrt b\) is unitary by the same orthogonality on the relative rotations, and \(R_\sigma\sigma T=\operatorname{diag}(q_\tau)R_\sigma\).
Thus \(W_\sigma^*W_\sigma=\sigma T\succ0\).
Stacking the rows \(\sqrt{q_\tau/b}\,(\tau U)_{i,*}\) gives the invertible \(Z_\sigma\) and exactly the average in line 107.
The integral matrix \(T\) uses \(S^{-1}=S^*\) for negative powers.
All embeddings commute with conjugation.

### Rank and the choice of pivot (lines 109–139)

For a local domain lattice with basis \(P\operatorname{diag}(\pi^{e_j})\), \(P\) locally unimodular, the length is \(\ell_{\mathfrak p}=\sum e_j\).
Factoring a map integral on that domain through the inverse basis shows that any minor loses at most \(\ell_{\mathfrak p}\) valuation units.
Each term uses each inverse diagonal entry at most once.
For \(H\) the integral middle matrix is \(I_r\otimes T\), and the adjoint adds at most \(\ell_{\bar{\mathfrak p}}\).
Expanding against identity entries preserves this bound for \(H-I\).
The prime weights are \(\log N\mathfrak p\), with total weighted length \(Nc\).
Thus a nonzero minor of either matrix has mean log modulus at least \(-2c\).

Write \(E_H=E_K(H)\).
The mean sum of absolute eigenvalue logarithms is \(2E_H-\mu_K(\det H)\le 2E_H+2c\le4D\).
For \(s>0\) a fixed nonzero \(s\)-minor of \(H-I\) is bounded at each embedding by the product of the \(s\) nonzero singular values.
The rank is unchanged under embedding.
Using \(|\lambda-1|=\max(1,\lambda)(1-e^{-|\log\lambda|})\) and concavity of \(\log(1-e^{-x})\) for \(x>0\) gives
\[
 -2c\le E_H+s\log(1-e^{-4D/s}).
\]
Hence \(e^{2D/s}-e^{-2D/s}\ge1\), giving \(s\le2D/\gamma\).
For \(s=0\) the rank bound follows directly from \(D\ge0\).
This use of v921 (4) is on \(A\) over \(K\).
The rectangular \(U\) need not have full column rank.

On \(J\), normalize the two initial row bases by a common right multiplication to \(I_t,R\).
For each subset of identity rows to keep, expand \(\det R\ne0\) along the complementary columns.
A nonzero product of minors gives the rows completing both bases.
Their intersection with the initial identity rows distinguishes at least \(2^t\) choices for the first basis.
The count concerns individual bases with complements, so interchanging two bases does not introduce a divisor of two.
The normalization tests independence only, and the determinants used for the estimates are those of the original matrix.

For \(t>0\), \(\tau\Delta\ne0\) makes every \(G_\tau\) positive definite.
The normalized matrices \(B_\sigma^{-1/2}G_\tau B_\sigma^{-1/2}\) average to \(I_t\).
The trace of their difference from \(I_t\) therefore averages to zero, proving the upper log determinant inequality by \(\log u\le u-1\).
The principal determinant is bounded by the product of the largest \(t\) eigenvalues of \(\sigma H\), hence by the product of all those above one.
In the opposite direction Cauchy–Binet contributes \(q_\tau^t\) times a sum of squared minor moduli.
Use the same \(2^t\) bases at every extension, apply the arithmetic-geometric mean inequality there, then minimize the **averaged** log modulus among complementary bases.
The lower bound after averaging over \(bN\) terms is \(tV+t\log 2+2\mu_{K'}(\Delta)\).
The upper bound is \(E_H\), with no extra \(b\) or \(\log b\).
This proves (10), and the empty determinant gives \(c\le D\) when \(t=0\).

### Sparse residuals and block determinants (lines 144–198)

For \(j\notin J\), a nonzero component of a residual is exactly a possible extra row for its pivot, by the bordered determinant formula.
Nonzero components on different rows for the two pivots would extend both on the same extra column.
Thus if both residuals are nonzero, both supports are the same singleton.
Choosing a zero residual whenever available leaves every nonzero column computed with \(P\).
The correction in each column belongs to the image of \(U_{W,J}\), including the correction that kills a column of \(J\).
Hence its rank over \(K'\) is at most \(t\), despite the columnwise choices.

Splitting into \(K\)-coordinates preserves zero entries and gives disjoint column supports for distinct \(B_i\).
At one embedding of \(K\), each of the \(b\) evaluated changes has rank at most \(t\), hence the stack changes by rank at most \(bt\).
Since \(Z_\sigma\) is invertible, \(Z_\sigma Z_\sigma^*-I\) is similar to \(Z_\sigma^* Z_\sigma-I\).
Restricting to the rows over \(W\) costs no rank increase in the principal difference.
If the old and new row matrices are \(X,Y\), then \(YY^*-XX^*=(Y-X)Y^*+X(Y-X)^*\) costs at most \(2bt\).
Disjoint column supports make the new row Gram matrix block diagonal, so each nonidentity block contributes at least one rank to the difference from the identity.
The equality for a good block is equivalent to
\[
 \sigma(B_iB_i^*)=W_\sigma^{-1}(W_\sigma^*)^{-1}=(\sigma T)^{-1}.
\]
Injectivity makes this a field identity independent of \(\sigma\).
Starting with \(r-2t\) blocks gives (12), also when \(W\) is empty or the lower bound is negative.
At \(t=0\) maximality already forces the single-row support condition.

For a good block the determinant sum is \(1/\sigma F(w)\) at each embedding.
Full row rank gives a nonzero minor, and all \(b\) columns of any such minor belong to that block's support outside \(J\).
If there are \(k_i\ge2\) nonzero minors, the least mean choice satisfies
\[
 2\mu_K(d_i)\le-bV-\log k_i,\qquad
 d_K(d_i)\ge-\mu_K(d_i)\ge(\log 2)/2>a.
\]
The product formula gives \(d_K(d_i)\ge-\mu_K(d_i)\).
With just one minor, \(x=d_i\) satisfies \(x\bar x=1/F(w)\).

I checked the reciprocal orientation of v921 (3) on the base field.
Let \(\eta=e^{\pi i/(2N)}\), of order \(4N\), so \(\eta^2=w\).
Any square root of \(F(w)\) in \(\mathbb Q(\eta)\) is integral.
Its \(2N\) power-basis coefficients have squared sum \(f_0\) by orthogonality and \(h<N\), so at most \(f_0\) are nonzero.
For their index set \(I\), putting the \(4^{|I|}+1\) simultaneous multiples modulo \(2N\) into \(4^{|I|}\) boxes gives a positive difference \(d\le4^{f_0}\) with all reduced exponents in \((-N/2,N/2)\).
In the congruence for the square modulo \(X^{2N}-1\), substitution of \(X^d\) leaves the coefficients twisted by the original powers of \(\eta\).
It requires no coprimality.
The squared representative and \(F(\eta^2 X^{2d})\) have exponents strictly in \((-N,N)\) by \(2hd<N\).
The congruence is then an identity, impossible at a nonzero preimage of an odd root of \(F\), since the power map is unramified there.

The phase \(u=x/\bar x\) has all conjugates of modulus one.
Torsion would force integral coefficients with squared sum one, hence \(u=\pm w^j\), a square in \(\mathbb Q(\eta)\).
Then \(F(w)=u/x^2\) would also be a square.
With \(m=2N\) divisible by four and \(7\nmid m\), the unramified height estimate gives
\[
 2a\le h_{\rm abs}(u)=d_K(u)
 \le d_K(x)+d_K(\bar x^{-1})=2d_K(x)-bV/2.
\]
Thus the singleton costs at least \(a+bV/4\).
The grid threshold is exactly that for \(F\) with constant coefficient \(f_0\).
The proof uses no square exclusion for \(q\) on the larger grid.

### One relative norm and all the local charges (lines 203–260)

For any \(\mathcal I\subseteq\mathcal G\) there are \(b(t+|\mathcal I|)\le br\) rows and columns in (14).
In the pivot rows the shifted columns are the images of the relative basis vectors under \(U_{P,J}\) acting on \((K')^t\) over \(K\).
Evaluation transforms domain and range by identical matrices, up to permutations.
Their determinants cancel and the resulting diagonal blocks are \(\tau U_{P,J}\).
The pivot determinant is therefore \(\pm\operatorname{Norm}_{K'/K}\Delta\), once for the entire product.

For an extra column \(j\) solve the pivot equations in \(K'\).
Expanding \(U_{P,J}^{-1}U_{P,j}\) in the relative basis gives exactly the \(K\)-coefficients of the subtraction using the shifted columns.
Every selected \(j\) is nonzero in \(B\), so the \(P\)-residual is correct on **all** rows of \(\mathcal I\), including those where it vanishes.
The remaining diagonal blocks have determinants \(d_i\).
This proves (14) with the empty pivot interpreted as one and the empty selection leaving the pivot alone.

The valuation estimate applies to the original enlarged determinant before any possibly nonintegral elimination.
For each \(u\), \((I_r\otimes S^u)A\) is integral on the same \(\Lambda\).
In the \(u=0\) group the columns of \(J\) and all the \(J_i\) are distinct, since the nonzero supports are disjoint and avoid \(J\).
Each product in the grouped Laplace expansion therefore uses one genuine minor per nonempty group, including just **one** for that whole unshifted group.
Other shifts may reuse column indices across groups.
This gives valuation at least \(-b\ell_{\mathfrak p}\) even when some groups are empty or the entries cancel.
There is no separate index charge per block or per extra column.

Take the subset of negative valuations anew at each prime.
Moving the valuation of the norm to the right gives
\[
 \sum_i(-v_{\mathfrak p}(d_i))_+
 \le b\ell_{\mathfrak p}+v_{\mathfrak p}(\operatorname{Norm}_{K'/K}\Delta).
\]
The empty selection also enforces nonnegativity of the right side.
Summing with \((\log N\mathfrak p)/N\) gives \(bc\) from the lengths and
\[
 \frac{\log|\operatorname{Norm}_{K'/\mathbb Q}\Delta|}{N}
   =b\mu_{K'}(\Delta)
\]
from the signed valuations by norm transitivity.
The latter \(b\) is the degree ratio, independent of the bound of \(b\) on the number of groups.
This verifies (13), including at ramified primes, without assuming that \(\Lambda\) is globally free.

### Constants and normalization (lines 70–87 and 265–274)

Substitution gives
\[
 a(r-s)\le bD+t\left(a(2b+2)-\frac b2(\log 2+V)\right).
\]
The coefficient of \(t\) is strictly negative since \(V\ge0\), \(2b+2\le4b\) and \(4a=\log(7/2)/4<(\log 2)/2\).
Thus \(r\le(b/a+2/\gamma)D\).
For \(H=I_n\) use \(s=E_H=0\) directly to get \(c\ge ar/b\).
Division by \(n=br\) gives both (9) bounds, since \(c/n=\log[O^n:\Lambda]/(rbN)\).

I squared the rational endpoints \(2.236067977,2.236067978\) for \(\sqrt5\) and used the odd logarithm series through degree 41 with tail at most \(2u^{43}/(43(1-u^2))\), \(u=(x-1)/(x+1)\).
At \(7/2,2\) and the two golden ratio endpoints this confirms the intervals in [v921](../../claims/Yin_C_G0345_v921.md#constants).
Substitution of the lower endpoints \(0.07829768,0.48121182\) suffices by monotonicity.
The following are strict lower bounds for the two expressions, rounded down.

| \(b\) | \(1/[b(b/a+2/\gamma)]\) | \(a/b^2\) |
| ---: | ---: | ---: |
| 1 | 0.05907391 | 0.07829768 |
| 2 | 0.01683517 | 0.01957442 |
| 4 | 0.00452543 | 0.00489360 |
| 8 | 0.00117558 | 0.00122340 |

All eight stated margins follow.
For \(b\le4\) in the dyadic range the first bound exceeds \(0.003\).
At \(b=8\) even the larger expression is below \(0.07829769/64<3/2000\).
Both decrease to zero, with no upper bound on the expense of any actual comparison implied by this decay.

### What the Gaussian comparison proves (lines 279–305)

Spectral truncation from below at one respects the paired embeddings, commutes with the base shift and gives \(M\succeq H,I\).
Complexification preserves the real determinant, so \(\log\det_{\mathbb R} M=NE_H\), counting both conjugate embeddings.
The images of \(\Lambda\) under \(A\) are distinct integral vectors whose energies are dominated by \(M\).
For \(M^{1/2}\Lambda\), Poisson summation uses \(M^{-1/2}\Lambda^*\) and the extra covolume factor \(\sqrt{\det_{\mathbb R}M}\).
Since \(M^{-1}\preceq I\), the dual sum can only increase.
The centered coset maximizes the standard sum by the nonnegative Fourier coefficients.
Hence
\[
 \Theta(Q(S_{bN}))^r\ge\Theta_M(\Lambda)
 \ge \frac{\Theta_I(\Lambda)}{\sqrt{\det_{\mathbb R}M}}
 \ge \vartheta^{nN}e^{-ND}.
\]
This proves the loss \(D/n\) in the last expression.
A small rightmost lower estimate leaves room for a larger middle mass.

Write \(C=Q(S_{bN})\).
The standard mass of \(qO'\) is \(\Theta(C^2)\) since \(C\) is symmetric, and its index in \(O'\) is \(e^{bNV}\).
Thus \((bN)^{-1}\log\Theta(C^2)\ge\log\vartheta-V\) by the same coset argument.
For this symmetric \(C\), the coset calculation only requires integrality and invertibility at this grid.
It uses no least-slope estimate or cutoff involving \(q_0\) at size \(bN\).
If \(U_N\) denotes the normalized log ratio after replacing \(\Theta(C)^r\) by \(\vartheta^{nN}e^{-ND}\), the directions are
\[
 \frac1{bN}\log\frac{\Theta(C^2)}{\Theta(C)}
 \le U_N=\frac{\log\Theta(C^2)}{bN}-\log\vartheta+\frac Dn,
 \qquad U_N\ge\frac Dn-V.
\]
There is no inference of that lower bound for the ratio on the left.

For a fixed strictly positive symbol \(G=Q,Q^2\) of bandwidth \(j=h,2h\), a sufficiently large grid of length \(bN\) has no wrapped lag on the first \(bN-j\) coordinates.
Fixing the tail at zero gives the Toeplitz lower estimate.
Completing the square at an arbitrary tail \(u\) costs at least \(\min G\,\|u\|^2\) and leaves a translated sum bounded by the centered one.
The fixed multiplicative loss is at most \(\vartheta(\min G)^j\).
The Toeplitz log masses are superadditive by averaging the two signs on the second block, and bounded above linearly by strict positivity.
This verifies convergence to \(p(G)\) and the true ratio limit \(p(Q^2)-p(Q)\).
The midpoint averages of \(\log Q\) give \(V\to m(Q)\).
The grid limits fix \(Q,b\) first, with no uniform boundary estimate or cutoff over varying inputs.

For square integral Laurent matrices with \(A=XY^{-1}\) and invertible evaluation, \(Y(w)O^n\subseteq\Lambda\) since \(AY=X\) is integral at evaluation.
Its index in \(O^n\) is the absolute norm of \(\det Y(w)\).
With \(Q,b,r,X,Y\) fixed and the exact rational identity, \(\det Y\) is nonzero and the involution specializes to conjugation.
Only finitely many dyadic orders can meet its zeros, and the identity ensures invertibility wherever defined.
Consequently \(n^{-1}\mu_K(\det Y(w))\ge a/b^2\) eventually.
For each fixed truncation level \(R>0\), the continuous \(\max(\log|\det Y|,-R)\) dominates these grid logarithms.
The circle means decrease to \(m(\det Y)\) by integrability of the isolated logarithmic singularities.
This gives the required upper limit and \(m(\det Y)/n\ge a/b^2\).
Convergence of the untruncated averages and a common grid for varying matrices are unnecessary.

### The separate assertion at \(b=1\) (line 293)

Here \(F=Q,\ f_0=q_0,\ T=(q)\) and \(n=r\).
All hypotheses of v922 (1) hold, including the original cutoff and shift invariance.
I checked the additional chain for this assertion independently of the deductions from (9).

* In the rectangular case of v921 with \(k\) independent columns and \(r\) rows, the initial row Gram defect has rank \(r-k+s\) from the extra zero eigenvalues.
  The two pivots remove \(2t\) rows and the Gram change costs at most \(2t\), leaving at least \(k-s-4t\) exact rows.
  The same singleton and multiple-entry estimates apply, and every selected product times the pivot is one enlarged minor.
  The primewise subset argument now costs \(c(L)+\mu_K(\Delta)\).
  This gives \(D_K(L,H)\ge a(k-s)\) and \(D_K(L,H)/k\ge(1/a+2/\gamma)^{-1}>0.059\).
* In the metric \(M\), the unique first nonzero vertex lattice is shift invariant.
  Bounded exterior vectors give attained primitive minima, and projecting modulo an intersection and saturating a sum gives submodularity of log covolume.
  For a supporting slope selecting that vertex all minimizers have the same rank and their sum also minimizes, proving uniqueness even with a single segment.
  Shift invariance makes the vertex lattice an \(O\)-module, so its rational span is a \(K\)-space of some dimension \(k\).
  Projection on \(k\) independent coordinates maps the lattice onto a full module \(L\subseteq O^k\) with inverse \(B_0\) having identity rows.
  Thus \(AB_0L\subseteq O^r\).
  The compression by \(B_0\) dominates the identity and \((AB_0)^*q(AB_0)\) at each embedding.
  Ordered eigenvalue comparison bounds its log determinant below by the sum of positive log eigenvalues of the latter.
  Taking the square root of the real determinant and including the index gives slope at least \(D_K(L,(AB_0)^*q(AB_0))/k\) in real rank \(kN\).
  This bounds every nonzero sublattice in its own span.
* For v922 (8), periodization gives \(1\ge\phi_s(x)\ge e^{-\pi s^2x^2}>0\) and the first pair of frequencies gives \(1-\phi_1(x)\ge0.158\sin^2(\pi x)\).
  On \([1/11,1/2]\) the sine sum bound \(11/4-1/(4\cdot0.53)\) gives a product below \(0.688261\).
  On the complementary reduced interval the sums of squares and fourth powers are \(55,979\).
  The cubic sine bound gives a product deficit at least \(0.82(85-5100y)y\) for \(y=x^2\), using \((85-5100y)y\le17/48\).
  The concave quadratic \(0.82(85-5100y)(1+101y)\) has endpoint values \(69.7\) and above \(64.46\).
  Since \(64\pi<202\), \(1-e^{-u}\le u/(1+u/2)\) for \(u\ge0\) yields the required deficit \(0.31(1-\phi_8(x))\), including at zero.
* For \(J=M-I\), the combination \(Y=\sum_{j=1}^5jX_j\) belongs to \(\Lambda\) whenever all five samples do.
  Cauchy–Schwarz gives \(Y^tJY\le55\sum_j X_j^tJX_j\).
  The test weight is represented by convolution of uniform measure on \(\Lambda^*/\mathbb Z^{rN}\) with the Gaussian image under \((J/55)^{1/2}\) modulo the lattice \(\mathbb Z^{rN}\), including singular \(J\).
  Positivity permits integrating the product of the characteristic function bounds.
  A selected section of dimension \(l>0\) has full rank there, and \(I_l+(64/55)J_I\) dominates the compressed metric.
  Applying [C926 v8 (B)](../../claims/Yin_C_G0926_v8.md#determinant) at \(64I_l\) and scale \(e^{0.059}\), then dividing by the width-eight mass at least \(8^l\), gives \((e^{-0.118}+1/64)^{l/2}\), also one at \(l=0\).
  The fourth-order upper sum plus \(1/64\) is \(0.904321239574<0.951^2\).
  With selection probability \(0.31\), the per-coordinate factor before taking the fifth root is below \(0.69+0.31(0.951)=1-0.01519\).
  Taking the fifth root gives loss greater than \((0.01519+0.01519^2/2)/5=0.00306107361\), sufficient for (1).

I checked (B) at this use against its selected proof.
The trace penalty gives attainment by upper semicontinuity on bounded trace sets and the polynomial mass bound from duality.
At a nonzero maximum, variation on the image forces the covariance to have full rank there.
The sum and difference bijection modulo twice the lattice, Cauchy–Schwarz and the log Hessian at equality give the lower bound on shifted covariance.
Stationarity then bounds the Hessian of the negative log density below by \(2\pi((I+W)^{-1}+2\varepsilon I)\) on that image.
Integration from the even maximum at zero bounds the Gaussian ratio by the reciprocal volume there, at most one after scaling the lattice by \(e^{-0.059}\).
The zero matrix has ratio one, and removing the penalty at a fixed test matrix gives the claimed determinant bound.
This additional argument is confined to the one-step mass application.

### Source completeness and prior findings

I checked [AD00](../literature/AD00/Yin_U001.md#ad00-u001) in the [retained author manuscript](../../literature/pdf/AD00--author.pdf#page=3), printed pp. 1–4, including the notation, Lemmas 1–2 and the unramified branch of Proposition 1.
After forming my findings I compared [R1616](Yin_R_G1616_v1.md#finding) and verified its qualification of the proof of Lemma 1 on printed p. 3.
If \(\alpha=7\) at seven, approximation to \(\alpha^{-1}\) with error below one forces absolute value seven, whereas the required local absolute value of the multiplier is one.
The displayed approximation conditions also give no separate integrality control at an auxiliary finite place outside the selected set.
The [source unit](../literature/AD00/Yin_U001.md#local-denominator) now records this qualification for that edition.

I verified the local justification in R1616 and that source unit for the precise input needed here.
For each finite prime, localizing \(O\cap u^{-1}O\) gives the ideal of exponent \((-v_{\mathfrak p}(u))_+\) by clearing unit denominators.
A local generator has a numerator \(\beta\) in the intersection with the same valuation, so both \(\beta,\beta u\) are integral.
The choice may vary with the prime.
The automorphism \(\rho(w)=w^7\) is fixed globally and \(z^7-\rho z\in7O\) for integral \(z\) by polynomial reduction.
Applying this to both integral elements in
\[
 \beta^7(u^7-\rho u)=(\beta u)^7-\rho(\beta u)+(\rho\beta-\beta^7)\rho u
\]
gives the local lower bound \(v_{\mathfrak p}(7)-7(-v_{\mathfrak p}(u))_+-(-v_{\mathfrak p}(\rho u))_+\) for the valuation of \(u^7-\rho u\).
The difference is nonzero by iteration of \(\rho\) and nontorsion.
All its embeddings have modulus at most two, so \(\log7-8d_K(u)\le\mu_K(u^7-\rho u)\le\log2\).
This confirms the required \(2a\) and resolves the source objection at the actual use.
I make no judgment about a different edition or the ramified branch.

I checked [Goemans, MIT 18.438, Lecture 13, 29 October 2009, Theorem 2, p. 13-3](https://math.mit.edu/~goemans/18438F09/lec13.pdf#page=3) for the partition of the second basis given any partition of the first.
This is attribution for the row basis argument proved locally.
I used [Con26d, Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) for monic Eisenstein and [The26b, Tags 034X and 00PD](../literature/The26b/Yin_U003.md#local-valuation-interface) for the local rings of a Noetherian normal domain of dimension one.
Here the full integer ring is finite free over \(\mathbb Z\) and every nonzero prime quotient is a finite domain.
The local lengths count residue field factors, including at two.
I checked [Stacks, Tag 0F0K](https://stacks.math.columbia.edu/tag/0F0K) for the rectangular determinant expansion after selecting rows and columns.
The [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) gives the simultaneous approximation scale, while the strict endpoints follow from the half-open boxes.
I used [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) for absolute height weights and [Den09](../literature/Den09/Yin_U001.md#mahler-measure) for total logarithmic measure.
A prime of degree \(f\) and ramification index \(e\) over \(p\) contributes \(ef\log(p)/e=\log N\mathfrak p\) per valuation unit before division by \(N\).

I compared [R1617](Yin_R_G1617_v1.md#finding) at its exact v922 input.
Its reservation about the v921 slope premise is addressed at this use by the verification above and the matching v921 review in R1616.
I also compared [R1565](Yin_R_G1565_v1.md#finding) and [R1126](Yin_R_G1126_v1.md#finding) for the full field and powered lists, [R1583](Yin_R_G1583_v1.md#finding) and [R1585](Yin_R_G1585_v1.md#finding) for the pressure and grid calculations, and [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding) and [R1605](Yin_R_G1605_v1.md#finding) for the filtration and Gaussian inputs.
The bodies of v917 through line 312, v918 through line 252 and C926 v8 through line 280 match the corresponding review digests.
I checked the other cited passages directly without assuming unchanged historical bytes.

For the Gaussian transform and Poisson summation I used the [Tao09 record](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) and the precise §3, Exercises 41 and 54 inspection in R1583.
The transformed Gaussian is Schwartz for every invertible lattice basis and positive metric.
The first vertex uses the [Grayson convention](../literature/Gra84/Yin_U001.md#gra84-u001) with finite fibres and saturation.
For the covariance and density attributions I used the checks of RS17, Theorem 2.1 and Corollary 3.2, and LRR26 v2, Lemmas 3.2–3.4 and pp. 14–15, in R1584 and R1605.
The local maximization on the image supplies the required general-covolume case.
I found no unresolved source dependency at the checked scope.
I did not recursively audit the external works, review unrelated conclusions of the inputs, establish priority or perform proof-assistant verification.
Substantive changes would need their own review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v923 statement](../../claims/Yin_C_G0345_v923.md#statement) | Entire fixed result, all hypotheses and quantifiers, both bounds in (9), examples, comparisons and limitations. |
| [Finding](#finding) | [Decimation](../../claims/Yin_C_G0345_v923.md#decimation) | Integral determinant, symmetry, positivity, bandwidth and the surviving odd root. |
| [Finding](#finding) | [Relative grid](../../claims/Yin_C_G0345_v923.md#relative-grid) | Both field degrees, bases, metric, shift, relative norm, logarithmic means and exact cutoff. |
| [Finding](#finding) | [Expense](../../claims/Yin_C_G0345_v923.md#expense) | Full domain, rational centralizer, eigenvalue and index normalization, (9) and the table. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0345_v923.md#evaluation) | Positive Gram average, rank, complementary bases, fixed pivot, (10) and the empty case. |
| [Finding](#finding) | [Residual rows](../../claims/Yin_C_G0345_v923.md#rows) | Both eliminations, common pivot, disjoint supports, stacked rank, embedding independence and (11)–(12). |
| [Finding](#finding) | [Block minors](../../claims/Yin_C_G0345_v923.md#block-minors) | Full rank, disjoint columns, reciprocal scalar estimate and the mean bound for multiple minors. |
| [Finding](#finding) | [Enlarged minors](../../claims/Yin_C_G0345_v923.md#norm-minor) | Every subset in (14), one relative norm, all local group charges, signs, empty cases and both factors in (13). |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G0345_v923.md#conclusion) | Absorption of the pivot term, rank substitution, exact case and division by real dimension. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_G0345_v923.md#comparison) | All three masses, separate one-step bound, fixed rational identity, truncation, pressure, order of limits and numerical thresholds. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0345_v923.md#collisions) | Full multiplicities, sufficiency of degree preservation at this power and the lost-root example. |
| [Finding](#finding) | [C345 v921 input](../../claims/Yin_C_G0345_v921.md#statement) | Conditions for the arithmetic estimates, reciprocal case of (3), rectangular (6) and least slope as used here. |
| [Finding](#finding) | [Dyadic data](../../claims/Yin_C_G0345_v921.md#grid-data) | Positive symbol, (A) with the decimated constant term, real coefficient and embedding conventions. |
| [Finding](#finding) | [Field costs](../../claims/Yin_C_G0345_v921.md#field-costs) | Both means, valuation weights, reciprocal denominator, height and constants. |
| [Finding](#finding) | [Matrix costs](../../claims/Yin_C_G0345_v921.md#matrix-cost) | Full modules, positive eigenvalue logarithms, normalization and defect rank. |
| [Finding](#finding) | [Domain and metric](../../claims/Yin_C_G0345_v921.md#comparison-lattice) | Integrality, spectral truncation, invariance and domination. |
| [Finding](#finding) | [Excluding a square](../../claims/Yin_C_G0345_v921.md#square) | Next field, sparsity, exponent reduction, strict cutoff and preimage multiplicity. |
| [Finding](#finding) | [Scalar denominator](../../claims/Yin_C_G0345_v921.md#scalar) | Nontorsion phase and the reciprocal bound for the unique block minor. |
| [Finding](#finding) | [Local minor estimate](../../claims/Yin_C_G0345_v921.md#minor-cost) | Local basis, lengths, all orders, integral left factors, conjugate primes and subtraction of the identity. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0345_v921.md#rank) | General integral positive middle matrix in (4), exterior norm, concavity and zero rank. |
| [Finding](#finding) | [Two bases](../../claims/Yin_C_G0345_v921.md#pivots) | Complement count over the extension and the rectangular scalar case for the slope. |
| [Finding](#finding) | [Sparse elimination](../../claims/Yin_C_G0345_v921.md#sparse) | Maximality and pivot selection over either field and the rectangular defect count for the slope. |
| [Finding](#finding) | [Simultaneous costs](../../claims/Yin_C_G0345_v921.md#simultaneous) | Scalar rectangular proof of (6) used in the one-step mass assertion. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0345_v921.md#slope) | Invariant vertex, projection, ordered eigenvalues and full real volumes for the one-step case. |
| [Finding](#finding) | [Numerical intervals](../../claims/Yin_C_G0345_v921.md#constants) | Rational endpoint and logarithm estimates for both expressions and the slope. |
| [Finding](#finding) | [Laurent matrices](../../claims/Yin_C_G0345_v921.md#limits) | Fixed data, index inequality, finite exclusions and upper limit via truncation. |
| [Finding](#finding) | [C345 v922 input](../../claims/Yin_C_G0345_v922.md#statement) | Hypotheses and application of (1) at period one only. |
| [Finding](#finding) | [Mass and metric](../../claims/Yin_C_G0345_v922.md#retained-mass) | Gaussian normalization and admissibility of the spectral maximum. |
| [Finding](#finding) | [All-ranks bound](../../claims/Yin_C_G0345_v922.md#gaussian-bound) | Application of (7) to the least slope at period one. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_G0345_v922.md#characteristic) | Widths, frequencies and normalization in (8). |
| [Finding](#finding) | [Pointwise estimate](../../claims/Yin_C_G0345_v922.md#scalar-proof) | Both intervals and numerical bounds for the use of (8). |
| [Finding](#finding) | [Five samples](../../claims/Yin_C_G0345_v922.md#five-samples) | Fourier test, sections, determinant bound, strict margin and implication to (1). |
| [Finding](#finding) | [Square mass](../../claims/Yin_C_G0345_v922.md#pressure) | Index and centered coset estimate in lines 199–204 and the direction of denominator replacement. |
| [Finding](#finding) | [Poisson bound](../../claims/Yin_C_G0345_v922.md#controls) | General inequality in lines 230–236 for a full lattice and a dominating positive form. |
| [Finding](#finding) | [C345 v918 grid](../../claims/Yin_C_G0345_v918.md#grid) | Antiperiodic shift and (4)–(5) at the larger grid for fixed positive symbols. |
| [Finding](#finding) | [C345 v917 conventions](../../claims/Yin_C_G0345_v917.md#statement) | Pressure, Gaussian sum and normalization at parameter one. |
| [Finding](#finding) | [Gaussian transforms](../../claims/Yin_C_G0345_v917.md#gaussian) | Periodization, centered maximum and changes of metric. |
| [Finding](#finding) | [Existence of pressure](../../claims/Yin_C_G0345_v917.md#factor) | Superadditivity and the limit for fixed strictly positive symbols only. |
| [Finding](#finding) | [Comparison target](../../claims/Yin_C_G0345_v917.md#constants) | Scalar Gaussian parameters and the proposed threshold as context only. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Full cyclotomic degrees, integral bases, automorphisms and conjugation at each required dyadic size. |
| [Finding](#finding) | [C911 v1 convention](../../claims/Yin_C_G0911_v1.md#digits) | Full powered list with multiplicities and the degree-preserving case at a single power only. |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, unique first vertex and least slope. |
| [Finding](#finding) | [C926 v5 Gaussian](../../claims/Yin_C_G0926_v5.md#gaussians) | Width and zero-dimensional convention. |
| [Finding](#finding) | [Slope convention](../../claims/Yin_C_G0926_v5.md#slope) | All sublattice volumes and the matrix Gaussian parameter. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Centered transforms, lower bound and shifted covariance. |
| [Finding](#finding) | [Support at a maximum](../../claims/Yin_C_G0926_v5.md#optimization) | Upper semicontinuity on bounded trace sets and variation on a fixed image. |
| [Finding](#finding) | [C926 v8 determinant](../../claims/Yin_C_G0926_v8.md#determinant) | Inequality (B) at width eight and the stated slope threshold. |
| [Finding](#finding) | [Proof of (B)](../../claims/Yin_C_G0926_v8.md#optimization) | Penalization, support, covariance, integration and rescaling for the nonempty sections. |
| [Finding](#finding) | [AD00](../literature/AD00/Yin_U001.md#ad00-u001) | Notation, height, Lemmas 1–2 and Proposition 1 at seven with the proof qualification and local verification above. |
| [Finding](#finding) | [AD00 local denominator](../literature/AD00/Yin_U001.md#local-denominator) | Proof objection, ideal localization and validity of the finite-place input at seven. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U003.md#local-valuation-interface) | Discrete valuations of the full integer ring at nonzero primes. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion at two. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Simultaneous approximation scale as attribution only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height and finite weights. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, probability arclength and integrability of isolated zeros. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Transform and convolution attribution with the additional Poisson locator in R1583. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Sign and normalization of the least slope and the primitive filtration. |
