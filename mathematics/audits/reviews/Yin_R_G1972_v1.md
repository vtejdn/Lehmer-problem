---
author: Yin
---

# Independent review of shifted poles and normalized deletion sums in C934 v21

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T20:47 UTC I found the full [fixed claim](../../claims/Yin_C_G0934_v21.md#statement) mathematically supported, including (1)–(26), the examples and both conditional transfers.
The determinant source has a proof qualification described below.
I found no unresolved premise for these conclusions.
Neither a bounded supply of arithmetic witnesses nor a sequence of positive total logarithmic measures tending to zero has been established.
This finding makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or an author defense.
Before inspecting the candidate I verified SHA-256 `0D3BDB347AEC860CD9DF3DA55D4E29EEA0536022E0022AA4C8E142DD16A9A054` on the 56,546-byte working file.
The finding covers those bytes before any assessment append.
I read the assignment, applicable rules, Task scope and relevant allocation instructions, then the candidate, including its own descriptions of earlier inputs, the necessary mathematical passages and source statements.
I formed my first findings before consulting prior project verdicts.
I then compared the decisions, review relationships, bindings and relevant arguments, and checked further source and version details.
I found no local mathematics erratum file.
This is a mathematical review without proof-assistant verification.

### Determinant and inverse tests

The reciprocal root list is closed under inversion and conjugation, and a torsion root would force zero measure by irreducibility.
The off-circle moduli and their inverses are at most \(e^\mu\).
Every nonempty deletion lowers the degree, so the integral output is monic and its difference from \(P\) has nonzero constant \(q-1\) and degree below \(d\).
This gives coprimality.

The rectangular \(V\) in the proof gives the two determinants by eliminating the two identity blocks of sizes \(d\) and \(d+1\).
The second determinant has positive semidefinite Hermitian coefficient matrices and value one at zero.
Column selection in the first gives \(\det A_{S,S}\), including the singleton coefficients and the positive top minor when every shift exceeds one.
In the shifted determinant, two columns of the rank-one term give zero and one column gives exactly \(c_i\) times the complementary product.
This checks (2), its weight at zero, both budget inequalities and the excluded zero perturbation.
For distinct nodes the monic terms cancel before interpolation.
At a node of multiplicity \(n_y\), cancellation to order \(n_y-1\) leaves at most a simple pole, whose coefficient in the specified basis is \(\sum_{y_i=y}c_i/s_i\).
The quotient remaining after subtraction tends to one at infinity, so (4) is sufficient as well as necessary, including zero grouped weights.

For real \(y_i\), conjugate pairs contribute positive factors and the negative factors come from nearer real nodes on the same ray.
For a nonreal pair, the two \(N_i\) are conjugate.
After rescaling, (5) imposes the weak inequalities on every point of each opposite face for the continuous map \(Lf\).
[Mawhin, Theorem 3.1, (1.3), p. 212](https://www.degruyterbrill.com/document/doi/10.1515/ans-2013-0112/pdf#page=4) permits the individual signs.
Invertibility recovers \(f=0\), and \(\Re N_i\ge0\) gives the required weights after division by \(|D_i|^2\).
When \(J\) is empty only the real tests remain.
For the regular converse the inverse Jacobian leaves an error uniformly smaller than the cube radius on every sufficiently small face.
The strict real-part margins, variable lower bounds and node separation persist on that cube.
For fixed subboxes the expansion coefficients are affine in the free coefficients of \(Q\).
All signed sums encode the absolute-value bound, and bounded coefficients on the original compact box let the nonconstant terms shrink uniformly below a strict margin.
This gives no finite-depth assurance for weak signs.
The root expansion and v19 (3) bound the integer coefficient search at fixed \(P,q\).

### Common shifts

The diagonal specialization has actual degree \(k\), negative real roots and constant one.
An integral leading coefficient then gives \(q\ge2^k\) by multiplying \(1+\rho_\ell\ge2\sqrt{\rho_\ell}\).
Among the output data, the common-shift proof requires integrality only of \(Q\).
In (8) inversion contributes one minus the inverse-label fraction and the constant terms cancel because \(\sum c_i/s=q/s^d-1\).
Real partial-fraction coefficients at conjugate poles agree.
Thus \(E_s\) vanishes at every neutral root, and identically precisely for inverse-paired weights.
At a neutral \(x\) the auxiliary polynomial in the shift has leading coefficient \(x^d+1\ne0\).
If \(E_s\ne0\), its degree is below \(d\), so a missed root has a whole orbit over \(\mathbb Q(s)\) disjoint from its zeros.
The tower law gives orbit size at least \(d/[\mathbb Q(s):\mathbb Q]\), bounded above by \(n_{\rm off}\).

A common prime divisor of the interior coefficients forces \(p^d\le 2^d e^{d\mu}\) by the nonzero norm of \(\alpha^d+1\).
The ceiling \(2e^\mu<8/3\) leaves only \(p=2\), and then \(\alpha^{2d}-1\) lies in \(4\mathbb Z[\alpha]\) and is nonzero.
The second norm bound would require \(e^\mu\ge\sqrt2\).
This verifies the dyadic specialization of Sam07 with Taylor gcd four and circle norm two.
The resulting interior gcd one makes the combination of (9) monic in \(s\).
A rational shift in the neutral case must have \(E_s=0\), hence is integral and costs at least \(2^d\), attained by the stated dilation.
At one the perturbation reduces to linear deletion.

When \(P_g\ne0\), the quadratic for \(s^g\) has degree two.
An embedding fixing \(s^g\) sends each \(s^j\) on the interior support to a root of the displayed real polynomial with the same modulus.
The positive root forces all roots real even when the quadratic degenerates to a linear equation, and the nonzero linear coefficient excludes the opposite root.
A common divisor greater than one of those indices and \(d\) would lower the degree of the corresponding power.
Thus each such embedding fixes \(s\).
In degree two the other image of \(s^g\) is \(q/s^g\ge s^g>1\), so the absolute norm of \(s\) is an integer at least two with \(g\)-th power \(q\).

For (7), reciprocity and the interior gcd give a last nonzero index \(k\) in \([1,g]\).
When \(k<g\), the separated block has degree \(k\), leading coefficient one and nonzero constant \(P_k\).
C904 v7 then applies with \(n=d-k>k\) and the ceiling on the whole polynomial, giving \(k\gg_\lambda d^{2/3}\).
The middle case already has that size.
Solving out one linear factor in the direction with multiplier of modulus at most one bounds each remaining coefficient by \(\ell(P)\).
Nonnegative weights give \(H(Q)\le q\ell(P)\).
The reflected discriminant estimate of C904 v218 only needs \(\mu\le1\) here and gives \(\log\ell(P)=O(\sqrt d\log(2d))\) without a trace-window hypothesis.
For a largest conjugate \(t\), (9) gives \(|t|^k\le q+2H(Q)\) since \(k\le d-k\), \(|P_k|\ge1\) and \(|t|>1\).
Dimitrov's bound uses the degree of the shift, whose minimal polynomial is monic integral and noncyclotomic.
The rational case uses \(s\ge2\).
The resulting upper bound \(O_{\lambda,B}(d^{-1/6}\log(2d))\) for \(\log|t|\) and lower bound \((\log 2)/(4[\mathbb Q(s):\mathbb Q])\) prove (7).
For \(n_{\rm off}=o(d)\), neutral labels occur eventually and either branch forces degree divergence, even if the branches alternate.

### Disk averages, separation and sharpness

In the second row of (10) the grade-\(d\) reversal cancels the top term and \(F(0)=2(q-1)\).
Inverting the fractions gives sums \(w_i+w_{i'}\), equal to \(2\Re w_i\) on neutral labels.
Both numerators are coprime to \(P\).
The ordinary residue is \(-x_i b_i(U)\), so the product of its absolute values is \(|\operatorname{Res}(P,U)|/\Delta\).
The resultant is a nonzero integer by the multiplication determinant.
Taking the mean before discarding negative logarithms gives precisely \(\log(D/(da_*))+1/2\) plus the normalized log resultant.

Away from the poles on the unit circle \(F/P=(q-1)+2\mathrm i\Im(Q/P)\), giving the second height constant from the first.
Every nonzero phase polynomial of degree at most \(d\) gains at most \(d\log^+r\) in its radial mean, including a drop in degree.
Averaging over the phase gives the pair height by the affine root formula.
Tonelli applies to an upper bound minus the logarithm on the two probability circles.
The affine mean is finite by coprimality here.
The monic polynomial \(P\) has constant term one, so its radial mean is at least \(d\log^+ r\).
Subtracting gives (13) on both sides of radius one.

Logarithmic singularities are locally area integrable.
Centered Jensen bounds the disk average of \(\log|U|\) below by \(\log|U(x_i)|\).
For the denominator the central contribution is \(\log a_i-1/2\), and each neighbor inside contributes an excess \(-\log t+(t^2-1)/2\) over its center value, with \(t=|x_i-x_j|/a_i\).
This decreases to zero at one and vanishes thereafter by definition.
The nonnegative upper bound therefore survives taking the positive part.
The open-disk overlap supremum is lower semicontinuous in radius with bounded support.
Polar integration against probability arclength gives the factor \(2K\), and the ordered sum retains each center's own radius.
These arguments allow tangent boundaries, unequal radii, disks containing zero and overlaps.

For \(a\le1/d\) the radial intervals have positive lower endpoints and each contributes \(2\lambda a\) in \(r\,dr\).
The overlap is at most \(M_a\), with at most \(M_a-1\) close neighbors per center.
At \(2a=\delta\) open disks still contain at most one point.
This yields (14)–(15) with the stated factors of four.
For bounded \(q,V\) and a positive lower bound on \(d\delta\), one fixed \(c>0\) works and bounds \(D\).

I checked the finite-prime argument directly.
For a degree-preserving prime the powered roots are distinct and disjoint from the original orbit by nontorsion and finite Galois iteration.
Frobenius gives the \(p^d\) resultant divisor, and the Vandermonde quotient is a nonzero symmetric integral polynomial evaluated on the orbit, hence a nonzero integer.
The powered discriminant is therefore at least \(\Delta\) in absolute value.
The squared determinant bound gives \(\log(p/(2D))\le(2-1/d)(p+1)\mu\).
A fixed prime above twice any bound on \(D\) gives the finite gap and forces \(D\to\infty\) along a shrinking sequence with all powers preserving degree.
Then \(d\to\infty\) since \(D\le d\).
The modulus-one prime number theorem in every fixed relative interval permits \(p=(2e+o(1))D\), so the numerator tends to one and the denominator divided by \(D\) tends to \(4e\).
This verifies the full-orbit use of \(\liminf\mu D\ge1/(4e)\) without a Salem assumption.
With \(M\le m_0\) and bounded \(q,V\), (15) forces
\[
 (m_0-1)\log^+(1/(d\delta))\ge \log(1/\mu)-O(1).
\]
This proves (16) and requires no division by a possibly zero \(M-1\).
On shrinking records v19 (8) already precludes bounded \(q\).

For (17) each \(k\)-set contributes \(k\) products of \(k-1\) factors, and v19 (10) iterates from \(B_0=1\).
On neutral sets each factor has real part \(1/2\).
For even \(k\) replacing each \(v_j\) successively by \(\mathrm i\Im v_j\) costs at most \((k-1)\delta_0^{2-k}/2\) per label and leaves zero real part.
This includes \(k=2\) and uses only the neutral sets for the mixed-list assertion.

In (19) the paired exponents give product one and the coefficient sums approach \(m\) strictly from opposite sides, so even their doubles are nonintegral for sufficiently small positive \(\epsilon\).
The \(n\) lifts per scalar cancel the \(1/n\) in each root logarithm, giving the stated measures.
The group displacements are \(O_m(\epsilon/n)\), whereas distinct centers for \(n\ge2\) are at least \(4/n\) apart.
For \(n=1\) there is just one group.
Thus \(M_{1/d}=m\), \(V\) and \(K\) stay bounded and \(d\delta\asymp_m\epsilon\).
Differentiation gives (20) with \(|xP'(x)|\asymp_m n\epsilon^{m-1}\).
This yields both logarithmic coefficients \(m-1\) in \(\log D,\Phi\) and the stated residue order uniformly in \(n\).
At the end label the cotangent factors have leading imaginary terms of the same sign.
Odd \(m\) retains the full real product of those terms, while even \(m\) retains the sum with one real factor, all of the same sign.
I checked the central value \(2+1/(4\sin^2(\epsilon/2))\) for \(m=3,n=1\).
For the top order at \(n=1\) the numerator is one, the real constant in each angular factor becomes \(1/2\), and the radial factors are real of order \(\epsilon^{-1}\).
This gives the claimed sharp exponents only on the indicated analytic lists.

### Conditioning before taking residues

Diagonal factorization gives \(B_j>0\) through \(l\).
In the actual-degree homogenization, \(l-j\) derivatives in the last variable followed by specialization at zero leave \((l-j)!\,G_j\).
Stability survives because this polynomial is nonzero.
The top part is nonzero on either open half-plane product by homogeneity and rotation, giving \(p_v\) its full degree.

For upper half-plane coordinates, \(1/t\) in the upper half-plane excludes zeros of \(p_v\) below the axis.
Real \(t\ne0\) is excluded by stability and conjugation, and \(p_v(0)=1\).
Gauss–Lucas keeps all nonconstant derivatives' zeros in the same open upper half-plane since the hull is finite-dimensional and generated by finitely many such roots.
Evaluation at one gives stability of \(J_k\).
For right half-plane coordinates the rotated homogenization instead puts the zeros in the closed left half-plane.
Their distances to \(u\) are nondecreasing on \([0,1]\), also giving the required derivative bound with equality for the constant last derivative.
The integrated Taylor remainder has total kernel mass \(1/k!\), giving (24) with exactly \(J_k(v)\).
No stability of the unweighted tail is inferred.

For \(D_0=J_k,G_k\), the homogeneous line in direction \((x,1)\) has positive leading coefficient \(D_0(x)\) for \(x>0\).
At \(-\mathrm i\) each real root contributes modulus at least one.
This proves the comparison even with zero constant term, as in [Gurvits, Corollary 4.5 (33), p. 17](https://arxiv.org/pdf/0711.3496v2#page=17) after rotation.
For \(|\alpha_i|\le1\) and \(|z|\le1\), the coordinates have real parts at least \(1/2\) wherever defined.
Multiaffinity cancels the denominators in \(Z_k\) even at repeated labels, and its open-disk nonvanishing gives \(m(Z_k)=\log\Theta_k\).
Since \(\binom jk2^{-j}\le1\), one has \(\Gamma_k\le A_k\).
Consequently \(|P|\le |Z_k|/\Gamma_k\) and \(|T_k|\le |Z_k|/A_k\) give the height bound with \(\Gamma_k\) and the measure bound with \(A_k\).
The homogeneous case gives a zero-free \(U_k\) in the open disk with center value one and \(|P|\le2^k|U_k|\) on the boundary.
It requires only the stipulated homogeneous polynomial.

Keeping the weights fixed, replacing an exterior label by \(u_i-z\) when retained and \(u_i\) when deleted makes every entry separately affine.
Selecting a maximizing entry at the interior point and clearing the automorphism denominator gives the Jensen comparison with zero denominator mean in logarithms.
At common zeros the inequality is automatic.
An upper bound minus the logarithm is nonnegative Borel on the compact products, so singular intermediate fibers do not obstruct iteration.
The terminal extracted factor has modulus one and the initial one has modulus \(e^{-\mu}\), costing exactly the stated allowance in each bound.
This covers repeated and zero labels, leading cancellations and \(k=l\).

In the diagonal derivative formula each summand ratio is \(2^k\) times the product of \((1+\rho_j)/(1+\rho_j/2)\) over the complementary indices.
All factors are at least one, so the ratio of sums lies between \(2^k\) and \(2^k q/\gamma\le 2^k\sqrt q\).
For fixed \(k,q\) the example has \(d\rho\to\log q\) and \(d\rho^2\to0\), hence the logarithm of the complementary product tends to \(\tfrac12\log q\).
This checks sharpness for the ratio alone.

For (23), \(P+\xi T_3\) retains degree \(d\).
Even when there are common zeros the phase mean is bounded below almost everywhere by the integrable circle logarithm of \(P\).
A common center contributes zero to the positive logarithm.
At other centers division by \(A_3\) precedes taking the modulus of the combined residue.
The complex estimate implies the real one without symmetry, a positive resultant or a lower bound on \(A_3\).
For \(l<3\) only the zero unnormalized sum occurs.

### Arithmetic and quantifiers

In (25) the pair is integral with \(bY(0)=b\) and \(\deg Y<d\), so no factor of \(P\) cancels.
Taking the primitive reduced numerator keeps precisely \(P\), even for a constant denominator or nontrivial content.
Equation (22) gives \(h(P,bY)\le\mu+\log(bC_Y)\le\log B+\log\theta\).
I checked the supporting C147 v199 argument through the short relation.
The two disk quotients have combined squared coefficient norm at most two, and the first surviving integer coefficient gives separation \(e^{-H}\).
The second and fourth moment estimates control the rounded entropy respectively on the enlarged shifts and outside them.
The shift bound precedes the smaller cutoff, so the two restored tails cost less than half the separation in addition to the quarter-size mesh.
The collision gives two nonzero differences with uniform length.

In v13 (5), geometric coprimality after gcd removal permits the bounded character on each component of codimension at least two.
Infinite order gives an exact relation on the exponents.
Restricting both original forms at that node preserves their nonzero specializations, with finite branching and decreasing rank.
Constants and Laurent Bézout cover the last ranks.
After shifting off common zero roots, the terminal gcd retains only cyclotomic factors with their actual common multiplicities.
Primitivity makes the remaining scalar contents integral.
For (6) the saturated lattice of eventual relations leaves a fixed Laurent support with every bounded nonzero relation eventually avoided.
Lawton's limit is the log of the fixed leading modulus.
Each twist preserves that modulus and degree, and its mean is at least this logarithm.
The average over twists equals the limit by integrability and translation invariance.
One fixed specialization with an exterior root would give a strict excess on a positive-measure neighborhood by Rouché, a contradiction.
Thus the monic multiple \(CP\) has bounded length and retains exterior sum \(\mu>0\), proving (25) independently of the size of \(A_k\).
In particular \(8b\sqrt q\) suffices for \(T_3\), while \(U_d=1\) still costs \(2^d\).
The proof does not infer a bounded denominator for \(T_3\) from integrality of the original output.

On strict records an integral \(U_k\) has zero measure by (22) and the lower degree.
Its constant term excludes a monomial in Kronecker's classification.
At a root \(\zeta\), coprimality with \(P\) and \(\Re(\sigma\zeta)<1/r\) would give strictly positive real parts in every coordinate, contradicting homogeneous stability.
After the sign change all zeros have real part at least \(1/r>1/2\).
The primitive exponents of v19 cover order two, odd orders, multiples of four and orders congruent to two modulo four starting at six.
In each case an exponent coprime to the order lies between one sixth and one half of it.
Cyclotomic irreducibility therefore leaves only one as a possible root.
The convex average of deleted linear terms costs at most \(kr\).
At \(-\sigma\) the minimum coordinate real part is \(1/(1+r)\), giving (26) with either sign, including \(a=0\).

At each bounded degree the coefficient box at \(M\le2\) is finite and includes the constant two as a positive competitor.
Failure of the full gap would force infinitely many strict decreases to zero below \(1/5<\log\theta\).
Content, leading and constant coefficients, removal of zero roots, additivity and Smyth's theorem give monic irreducible reciprocal units after sign choice.
A proper power field \(L=\mathbb Q(\alpha^n)\) would give a lower-degree norm \(\beta\) with \(m(\beta)=\mu/[L:\mathbb Q(\beta)]>0\), since the moduli agree over each embedding of \(L\).
Even equality contradicts strict decrease.

The singleton choice gives \(Q-P=dP-zP'\), so the integral minimum exists and \(W\le W_{\rm det}\le d+1\).
The observation \((Q,R)\) recovers all \(g\) free coordinates by subtraction, regardless of how the weights depend on the input.
The alternative pair \((P,bY)\) includes \(P\) itself.
Neither test presumes recovery from a deficient projection, from \(q\) or from separation statistics alone.
On any shrinking sequence v19 (8) and (25) exclude infinitely many successes at any one fixed budget, even one chosen after the sequence.
The negation of either subsequence proposal requires such a shrinking sequence with eventual failure at every fixed budget.
Negating a uniform bound requires only a possibly different record for each budget, defeating all shifts of the specified integral weights or all eligible normalized choices and denominators within that budget, respectively.
These latter negations prescribe no convergence to zero.
Failure of the sufficient box test also leaves the general determinant test undecided.

### Sources and limits of earlier evidence

I checked the cited statements and their uses and found no missing substantive attribution.
I read the BBL09 v2, Dim19 v1 and preliminary Tao11 passages directly.
For the weak face conditions I located the published Maw13 statement by title and theorem after the library copy did not consistently open.
I also checked Gur08 v2 (33) directly.
I accept the other external inputs at the exact scopes in the bindings using the indicated source inspections.
I did not conduct whole-source proof audits, a novelty search or a numerical feasibility test.

There is a qualification to [BBL09, arXiv:0707.2340v2, p. 15](../../literature/pdf/BBL09--arxiv-v2.pdf#page=15).
Proposition 3.2 states exactly the needed determinant result, but the proof's displayed identity with \(Q\) a square root of \(P\) fails already for scalar \(P=4,H=1\), giving \(4t+16\) in place of \(4t+1\).
The subsequent explanation by products of principal minors is also invalid in general.
For \(A_1=B=I_2\) the linear coefficient is two and every principal minor of the given matrices is one.
I checked the invoked specialization independently.
A kernel vector \(h\) of \(I+V^*ZV\) would satisfy \(\sum_i\Im X_i\,|(Vh)_i|^2=0\), forcing \(Vh=0\) and then \(h=0\).
The candidate's own principal minors of \(A\) are nonnegative.
Thus neither issue affects (1) or its use.
This observation concerns the preprint proof only, with no inference about the journal text.
The existing BBL09 unit covers a Newton specialization and does not record this source qualification.

The pre-assessment prefixes of C934 v13, C933 v35 and C910 v16 reproduce the respective digests in R1951, R1890 and R1668.
Omitting only the three later attribution lines at (5) and (16) from the pre-assessment text of C934 v19 in memory reproduces the 44,919-byte input digest of R1961.
The current full C147 v199 matches the digest in R1938.
Its pre-assessment text does not reproduce the R1473 candidate digest, so I compared the actual argument through the collision and the independent checks of those passages.
R509 and R515 are self-reviews.
I verified the finite-prime and norm steps directly and checked the independent applications in the findings below.
Earlier reviews support their own inputs only.
The residue pairing in C917 v226 supplies a comparison in the other direction and no premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v21 statement](../../claims/Yin_C_G0934_v21.md#statement) | Full hypotheses, root conventions, admissibility, Theorem 1 and both directions of (1)–(4). |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0934_v21.md#proof) | Block elimination, real stability, coefficients, weight bounds, interpolation, collisions and removable poles. |
| [Finding](#finding) | [Box test](../../claims/Yin_C_G0934_v21.md#box) | All of (5), [Maw13, Theorem 3.1 (1.3)](https://www.degruyterbrill.com/document/doi/10.1515/ans-2013-0112/pdf#page=4), real rays, case without nonreal pairs, regular detection, subdivision and finite output range. |
| [Finding](#finding) | [Common dilation](../../claims/Yin_C_G0934_v21.md#arithmetic) | Extra diagonal integrality, Theorem 2, all four assertions, (6)–(7), limiting regimes and endpoints. |
| [Finding](#finding) | [Neutral roots](../../claims/Yin_C_G0934_v21.md#symmetry) | Inversion in (8), conjugate labels, algebraicity and orbit lower bound. |
| [Finding](#finding) | [Interior gcd](../../claims/Yin_C_G0934_v21.md#content) | Both norm inequalities, dyadic exclusion, monic combination of (9) and exact rational cost. |
| [Finding](#finding) | [Middle coefficient](../../claims/Yin_C_G0934_v21.md#middle) | Embeddings, support gcd, degree preservation, possible linear equation and norm bound. |
| [Finding](#finding) | [Shift degree](../../claims/Yin_C_G0934_v21.md#degree) | Block width, coefficient recurrence, largest conjugate, degree-one case and uniform dependence in (7). |
| [Finding](#finding) | [Disk theorem](../../claims/Yin_C_G0934_v21.md#smoothing) | Theorem 3, both rows of (10), arbitrary radii, ordered pairs, measurability and both sides of (12). |
| [Finding](#finding) | [Circular means](../../claims/Yin_C_G0934_v21.md#averaging) | Reversal, residue normalization, resultants, phase averages, integration orders and (13). |
| [Finding](#finding) | [Disk integrals](../../claims/Yin_C_G0934_v21.md#disks) | Boundary zeros, central and neighboring averages, positive parts and polar factor. |
| [Finding](#finding) | [Discriminant and close pairs](../../claims/Yin_C_G0934_v21.md#separation) | Both geometric bounds, (14)–(16), actual degree and power hypotheses, shrinking limits and their restrictions. |
| [Finding](#finding) | [Single orders](../../claims/Yin_C_G0934_v21.md#orders) | Distinct nonzero lists, (17)–(18), factorial mass bound, parity and neutral subsets. |
| [Finding](#finding) | [Analytic lists](../../claims/Yin_C_G0934_v21.md#examples) | All of (19)–(20), nonintegrality, both measures, uniformity in the number of lifts, central example and sharp powers. |
| [Finding](#finding) | [Conditioned sums](../../claims/Yin_C_G0934_v21.md#tail) | Theorem 4, (21)–(23), general complex lists, homogeneous-only case and zero unnormalized tail. |
| [Finding](#finding) | [Derivative comparison](../../claims/Yin_C_G0934_v21.md#derivative) | Homogeneous parts, both half-planes, derivative endpoints, stability of the weighted polynomial and (24). |
| [Finding](#finding) | [Normalized heights](../../claims/Yin_C_G0934_v21.md#conditioned-means) | Modulus comparison and [Gur08 (33)](https://arxiv.org/pdf/0711.3496v2#page=17), Jensen, exterior labels, ratio limit and combined residues including common roots. |
| [Finding](#finding) | [Integral normalized sum](../../claims/Yin_C_G0934_v21.md#tail-transfer) | All of (25), whole coprime pair, scalar content, budget, top order and limits on integrality. |
| [Finding](#finding) | [Strict record restriction](../../claims/Yin_C_G0934_v21.md#endpoints) | Integral exact orders, both real signs, primitive exponents and all three bounds in (26). |
| [Finding](#finding) | [Unrestricted implication](../../claims/Yin_C_G0934_v21.md#transfer) | Existence of minima, full recovery, both subsequence tests, both uniform negations, distinction from failure of the gap and box sufficiency. |
| [Finding](#finding) | [Provenance and source scope](../../claims/Yin_C_G0934_v21.md#sources) | Actual dependencies, attributions, comparisons, exact earlier coverage and external proof limits. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithms, primitive normalization and the two completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted nonzero integer polynomials, leading coefficient, multiplicities and both alternatives. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adoption of the common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 instructions on complete arithmetic observations and higher deletion orders, for scope only. |
| [Finding](#finding) | [Earlier deletion decision](../../claims/Yin_C_G0934_v19.md#decision-stable-deletion) | Selection of the fixed deletion proof and R1961, including the later attribution additions. |
| [Finding](#finding) | [Stable deletion](../../claims/Yin_C_G0934_v19.md#statement) | Definition (1), arbitrary complex lists, means (2)–(3), record class and minimum (4). |
| [Finding](#finding) | [Stability and diagonal](../../claims/Yin_C_G0934_v19.md#proof) | Modulus and product comparisons (5)–(6), positivity and closed-disk calculation. |
| [Finding](#finding) | [Boundary comparison](../../claims/Yin_C_G0934_v19.md#extension) | Separate affineness, (7), boundary averaging, zero fibers, Tonelli and extraction cost. |
| [Finding](#finding) | [Earlier arithmetic test](../../claims/Yin_C_G0934_v19.md#transfer) | Integral output, singleton witness, height transfer (8), full recovery and quantifiers. |
| [Finding](#finding) | [Coefficient masses and poles](../../claims/Yin_C_G0934_v19.md#residues) | Recurrence from (10) and the sign and normalization in (11)–(12). |
| [Finding](#finding) | [Linear specialization](../../claims/Yin_C_G0934_v19.md#linear) | Scope of the positive Salem comparison at unit shifts only. |
| [Finding](#finding) | [Primitive exponents](../../claims/Yin_C_G0934_v19.md#salem-two) | Four choices of exponent in the argument for (15), without importing a weight-two assumption. |
| [Finding](#finding) | [Reversed residues](../../claims/Yin_C_G0934_v19.md#discriminant) | Inversion and determinant comparison in (21) and the separate absolute values in (22) at their Salem scope. |
| [Finding](#finding) | [Earlier source boundaries](../../claims/Yin_C_G0934_v19.md#sources) | Stability inputs and distinction between the bounded-weight assertion and its consequence. |
| [Finding](#finding) | [Height decision](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of (5)–(6) and R1951. |
| [Finding](#finding) | [Exterior sum](../../claims/Yin_C_G0934_v13.md#statement) | Total measure less log leading modulus, multiplicity and additivity. |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0934_v13.md#proof) | Both entire reduced sides of (5), rank descent and primitive normalization for nonprimitive inputs. |
| [Finding](#finding) | [Positive exterior sum](../../claims/Yin_C_G0934_v13.md#face) | Uniformity of (6), specialization (7), exposed leading term, twist average and persistence of an exterior zero. |
| [Finding](#finding) | [Small records](../../claims/Yin_C_G0934_v13.md#records) | Inclusive threshold one fifth and the domain of the earlier transfer. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of (9) and R1890 only. |
| [Finding](#finding) | [Strict decreases](../../claims/Yin_C_G0933_v35.md#records) | All competitors, degree-zero minimum, unit reduction, reciprocity, all powers and shrinking records. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the selected rank comparison and R1668. |
| [Finding](#finding) | [Observation domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal degree, nontorsion and preservation of degree. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the perturbation space and full recovery, without an affine assumption on the witness choices. |
| [Finding](#finding) | [Pairing decision](../../claims/Yin_C_G0917_v226.md#decision-local-pairing) | Identification of the comparison and R1966 only. |
| [Finding](#finding) | [Pairing conventions](../../claims/Yin_C_G0917_v226.md#statement) | Same simultaneous height for complex data. |
| [Finding](#finding) | [Pairing comparison](../../claims/Yin_C_G0917_v226.md#cost) | Direction of the bound from an antisymmetric array, without reliance on the bound. |
| [Finding](#finding) | [Width decision](../../claims/Yin_C_G0904_v7.md#decision-two-thirds-width) | Selected whole-polynomial width estimate and independent evidence. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0904_v7.md#width) | Monic integral block, separation, noncyclotomy and a fixed ceiling below the plastic number. |
| [Finding](#finding) | [Reciprocal energy](../../claims/Yin_C_G0904_v7.md#energy) | Nonzero resultant and the two Poisson kernel bounds. |
| [Finding](#finding) | [Common radius](../../claims/Yin_C_G0904_v7.md#circle) | Near and far exterior roots, angular grouping and uniform radial choice. |
| [Finding](#finding) | [Width comparison](../../claims/Yin_C_G0904_v7.md#comparison) | Both measure regimes and the two-thirds exponent. |
| [Finding](#finding) | [Earlier block decision](../../claims/Yin_C_G0904_v5.md#decision-end-block-measure) | Selection of the radial estimate. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0904_v5.md#exterior) | Integrated singularity and Jensen comparison used for the block width. |
| [Finding](#finding) | [Coefficient decision](../../claims/Yin_C_G0904_v218.md#decision-many-expanding-window-adopted) | Selected reflected discriminant estimate and independent evidence. |
| [Finding](#finding) | [Coefficient hypotheses](../../claims/Yin_C_G0904_v218.md#statement) | Reciprocal unit convention and size of the logarithmic error. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0904_v218.md#outer) | Reflection, smoothed ordered discriminant, radial comparison and coefficient length for log measure at most one. |
| [Finding](#finding) | [Finite-prime decision](../../claims/Yin_C_G0219_v1.md#decision-complete-retained-proof-adoption) | Selection of the determinant bound and self-review. |
| [Finding](#finding) | [Finite-prime hypotheses](../../claims/Yin_C_G0219_v1.md#statement) | Parts A and D for the polynomial discriminant at good primes. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0219_v1.md#argument) | Normalization for the single-prime and escape arguments. |
| [Finding](#finding) | [Good prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Disjointness, divisibility, powered discriminant, squared determinant and exact constant. |
| [Finding](#finding) | [Escape](../../claims/Yin_C_G0219_v1.md#discriminant-escape) | Every bounded discriminant parameter excluded by a fixed prime on a shrinking sequence. |
| [Finding](#finding) | [Prime choice decision](../../claims/Yin_C_G0904_v71.md#decision-integral-salem-axis-cost-reviewed) | Selection of the size comparison and its review. |
| [Finding](#finding) | [Salem normalization](../../claims/Yin_C_G0904_v71.md#statement) | Degree twice the trace degree and the original polynomial discriminant. |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0904_v71.md#size) | Asymptotic optimization of the good-prime estimate, with the original degree condition retained. |
| [Finding](#finding) | [Full-orbit decision](../../claims/Yin_C_G0904_v165.md#decision-full-orbit-norm-and-ranks) | Selected application of the prime choice to units of preserved degree. |
| [Finding](#finding) | [Unit orbit](../../claims/Yin_C_G0904_v165.md#statement) | Definition of the degree-preserving sequence and normalization. |
| [Finding](#finding) | [Discriminant limit](../../claims/Yin_C_G0904_v165.md#ideal) | Lower limit of the product of total log measure and normalized discriminant on the full orbit only. |
| [Finding](#finding) | [Power decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of part D and its self-review. |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G0231_v1.md#statement) | Degree and total logarithmic measure in part D. |
| [Finding](#finding) | [Power argument](../../claims/Yin_C_G0231_v1.md#argument) | Retained norm argument only. |
| [Finding](#finding) | [Norm product](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities and (17)–(19), including equal measures at strictly lower degree. |
| [Finding](#finding) | [Pair decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the short integer presentation and R1473. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Probability mean and (2) for arbitrary nonzero integer pairs. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Common disk bounds, coefficient energy and separation at the first nonzero coefficient. |
| [Finding](#finding) | [Entropy comparison](../../claims/Yin_C_G0147_v199.md#entropy) | Digit moments, two rounding estimates and order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumsets, cutoffs and energy of the intermediate band. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy deficit, uniform restoration error and two nonzero polynomials. |
| [Finding](#finding) | [Descent decision](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Scope of the monic predecessor. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Precedent for restriction before gcd removal and the terminal common torsion factors. |
| [Finding](#finding) | [Character decision](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Selection of the bounded relation and its original-source examination. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components with trivial torsion twists. |
| [Finding](#finding) | [Lattice quotient](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, primitive relations and finite descent as used for a pair. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm on probability circles, leading term, singularities and multiplicities. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I (1.2) with translated nonzero centers and integrable boundary zeros. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | Maximum conjugate modulus and the distinction between the two editions of Dimitrov. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure-one integral polynomials with signs, monomials, products and repetitions. |
| [Finding](#finding) | [Cyclotomic irreducibility](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition on p. 3 and integrality and irreducibility on pp. 6–7, including every primitive root. |
| [Finding](#finding) | [Gauss–Lucas](../literature/Hou16/Yin_U001.md#hou16-u001) | Slides 25–26, closed convex hull for each nonconstant derivative input. |
| [Finding](#finding) | [Auxiliary polynomial](../literature/Sam07/Yin_U001.md#sam07-u001) | Attribution to the integral specialization with modulus two, exponent equal to the degree and auxiliary polynomial of degree two. |
| [Finding](#finding) | [Existing stability source unit](../literature/BBL09/Yin_U001.md#bbl09-u001) | Its Newton specialization does not supply the determinant or homogenization theorems. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold in the record and block arguments. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded 1971 proof check and its endpoint qualification. |
| [Finding](#finding) | [Prime asymptotic](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, prime existence on each fixed relative interval only. |
| [Finding](#finding) | [Finite-prime attribution](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Equation (7) at one good prime for the degree-free form. |
| [Finding](#finding) | [Torsion restriction](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Nonzero nontorsion assumption retained in the determinant argument. |
| [Finding](#finding) | [Exterior persistence](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 for a strict boundary comparison with multiplicities in v13. |
| [Finding](#finding) | [Lawton specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for a fixed Laurent polynomial along vectors avoiding every bounded nonzero relation. |
| [Finding](#finding) | [Polynomial Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over a field in the final rank-one case. |
| [Finding](#finding) | [BBL09 edition](../../literature/pdf/BBL09--arxiv-v2.pdf#page=1) | Identification of arXiv:0707.2340v2. |
| [Finding](#finding) | [Stability definitions](../../literature/pdf/BBL09--arxiv-v2.pdf#page=9) | Definitions 2.9–2.10, upper half-plane and the probability normalization. |
| [Finding](#finding) | [Closure](../../literature/pdf/BBL09--arxiv-v2.pdf#page=14) | Proposition 3.1 (2), derivatives and real specialization with the zero-polynomial alternative. |
| [Finding](#finding) | [Determinant source](../../literature/pdf/BBL09--arxiv-v2.pdf#page=15) | Proposition 3.2 and (6), statement, proof qualification and verification at the displayed matrices. |
| [Finding](#finding) | [Homogenization](../../literature/pdf/BBL09--arxiv-v2.pdf#page=21) | Section 4.1, actual total degree and the convention for hyperbolicity. |
| [Finding](#finding) | [Homogeneous directions](../../literature/pdf/BBL09--arxiv-v2.pdf#page=22) | Propositions 4.3–4.4 as context for Theorem 4.5. |
| [Finding](#finding) | [Stability and hyperbolicity](../../literature/pdf/BBL09--arxiv-v2.pdf#page=23) | Theorem 4.5, (2) to (1) and (4) with nonnegative coefficients and strictly positive directions. |
| [Finding](#finding) | [Dimitrov](../../literature/pdf/Dim19.pdf#page=1) | Theorem 1 of arXiv:1912.12545v1 for monic irreducible noncyclotomic polynomials of degree greater than one. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, both orders on sigma-finite products. |
| [Finding](#finding) | [Reverse integration order](../../literature/pdf/Tao11--author-preliminary.pdf#page=217) | End of Theorem 1.7.15 for the nonnegative Borel functions used here. |
| [Finding](#finding) | [Intersection theorem](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1, pp. 20–21, through C345 v236 and the cited independent source checks. |
| [Finding](#finding) | [Primitive normalization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, factorization and content through v13 and R1951. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Maw13, Gur08, BBL09, Dim19 and the other cited editions, for identification only. |
| [Finding](#finding) | [R1961](Yin_R_G1961_v1.md#finding) | Independent coverage of v19 (1)–(8), (10)–(12), primitive exponents and the earlier Salem comparison, subject to the attribution additions. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent verification of v13 (5)–(7), the bounded-height chain, source applicability and content. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review of C933 v35 (9), all integer competitors and the power-field norm. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank comparison for the original reciprocal coordinates only. |
| [Finding](#finding) | [R562 v1295](Yin_R_G0562_v1295.md#finding) | Independent block-width proof including the two measure ranges. |
| [Finding](#finding) | [R562 v1291](Yin_R_G0562_v1291.md#finding) | Independent radial average and Jensen comparison in C904 v5. |
| [Finding](#finding) | [R562 v1933](Yin_R_G0562_v1933.md#finding) | Independent coefficient bound from the full reflected discriminant. |
| [Finding](#finding) | [R509](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-review of the finite-prime determinant and necessary escape in C219. |
| [Finding](#finding) | [R562 v1708](Yin_R_G0562_v1708.md#finding) | Independent good-prime optimization in C904 v71. |
| [Finding](#finding) | [R562 v1849](Yin_R_G0562_v1849.md#finding) | Independent full-orbit application of the finite-prime estimate and prime choice in C904 v165. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the relative norm and degree descent in C231. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of the short relation by mathematical passage, without assuming matching bytes. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent verification through the short relation on the matching complete C147 v199. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent review of the descent in C147 v154 with its monic qualification. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent original-source match and lattice descent in C345 v236. |
| [Finding](#finding) | [R1966](Yin_R_G1966_v1.md#finding) | Independent scope for the residue-pairing comparison only. |
