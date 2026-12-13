---
author: Yin
---

# Independent review of polynomial equations on an initial Taylor interval

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v99](../../claims/Yin_C_G0917_v99.md#statement) for (1), the separate complex analytic assertion (11), and all stated applications within their hypotheses.**
I found no mathematical gap, incorrect quantitative constant or unresolved necessary premise.
The first moment in (11) needs neither integrality nor rationality of the derivative comparison.
The bound for the original circle in (1) does use arithmetic, including a nonnegative log resultant after cancellation.
The proposed construction of bounded equations for every shrinking family remains open.

At 2026-12-13T05:56 UTC I made this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and had no proposer discussion or defense.
I examined the complete working candidate, lines 1–770, 45,015 bytes, SHA-256 `5CB74C0D5434E8EDFAB84B9F0D1C52C2B45F238BCAFF045DFF4A6A0825B39022`.
I formed my findings from the statement, proof and required mathematical inputs before consulting prior project findings.
The review below identifies the earlier independent coverage used at unchanged scopes.
This is a mathematical proof review without proof-assistant verification, adoption or a Task decision.

### Quantifiers and reduction (lines 10–73)

All means on the original circle use probability arclength and natural logarithms.
The functional \(T\) uses the absolute value inside the integral and the factor \(1/b\) outside it.
The two raw costs are \(M=m(X)+m(Y)\) and \(V=(\deg X+\deg Y)/b\), including common factors.
Local logarithms vanishing at zero give the unique germ \(G(0)=1\) and the displayed rational Euler logarithmic derivative \(R\), regular and zero at the center.
No continuation of the germ through the disk is required.

Terms of \(z\)-degree greater than \(N\) contribute nothing below \(N\), even in the case of exact agreement.
Removing a common \(w\)-power divides the substituted expression by a unit.
The surviving specialization at zero is nonzero and vanishes at one, so at least two powers survive there and \(1\le d\le r\).
The resulting extremes are nonzero polynomials and the original \(S,L\) still suffice.
Only this truncation is used to control the coefficient length of \(\partial_zH/N\).
In particular no unrecorded \(z\)-degree cost enters (1).

### Perturbation with all multiplicities (lines 74–141)

With the stated descending order the first \(d\) shifted rows have a triangular block at powers \(2d-1,\ldots,d\) with diagonal \(A_d\).
Subtracting their multiples from the second block leaves the remainders of \(w^{d-1}q,\ldots,q\) in the same descending order.
This is the multiplication matrix up to transposition, with determinant \(\prod_i q(h_i^\epsilon)\) by evaluation at distinct roots.
Thus the factor is \(A_d^d\), also for a padded second entry.
Taking the leading \(v\)-coefficient chooses \(wH_w\) in all rows of the second block and removes every denominator \(N\).
At any fixed \(z\) of full degree, excluding \(-H(z,0)\) and the finitely many negatives of critical values gives nonzero simple roots.
Consequently \(D_\epsilon\) is nonzero in \(\mathbb Z[z,\epsilon]\), and \(D\) is a nonzero integral polynomial.
The first and second entries have lengths at most \(2L\) and \((1+d)L\) over all variables since \(L\ge1\).
Submultiplicativity and extraction of coefficients give (3), for example with \(c_r=(2r)![2(1+r)]^r\).

For a multiplicity \(k\) at \(h\ne0\) the limiting equation in the rescaled variable is \(v^kg(h)=-1\).
At each solution \(v_0\) the derivative \(kv_0^{k-1}g(h)\) is nonzero.
The corresponding \(H_w\) has leading term \(kv_0^{k-1}g(h)\delta^{k-1}\).
The \(k\) factors in \(D_\epsilon\) therefore give order \(k(k-1)\) in \(\delta\), hence \(k-1\) in \(\epsilon\), with nonzero leading product.
One may take a common multiple of the \(k\)'s for simultaneous expansions.
Summing gives \(d\) minus the distinct count, including \(k=1\).
At \(A_0A_dD\ne0\) this equals \(j_0\).
Each disjoint small root disk retains its multiplicity by the boundary count and contains at least one root.
The constant distinct count forces exactly one in each disk.
The \(k\)-th ordinary derivative at that root is \(k!g(h)\ne0\), giving the analytic label from the \((k-1)\)-st derivative.

In a neighborhood where the multiplicity persists the quotient of derivatives reduces to
\[
 \frac{\partial_z H}{H_w}
 =\frac{-k(\partial_z h)g+(w-h)\partial_zg}
        {kg+(w-h)g_w}.
\]
Thus at the perturbed roots every factor of \(P_\epsilon/D_\epsilon\) tends to \(v-R_i/N\), including the sign and the scale.
A lower nonzero \(\epsilon\)-coefficient of \(P_\epsilon\) would contradict the finite limit at generic \(z,v\).
Extraction at \(j_0\) proves (4) and makes \(E\) rational.
A common factor in \(z\) causes no problem on the regular set.

### Contact and the majorant (lines 143–227)

The local labels on a small punctured disk have finite permutation monodromy, since each distinct germ continues uniquely there.
The substitution \(z=t^{d!}\) makes the permutation trivial.
The leading-term bound and its reversal are polynomial growth bounds in \(1/|t|\), since the coefficient ratios are meromorphic.
After multiplication by a sufficiently large power the bounded germs extend across zero.
Writing \(h_i=t^{m_i}\) times a holomorphic unit gives \(v_i=m_i/d!\) and \(R_i=v_i+O(t)\) on the cover.
These expansions require no uniform neighborhood or bound on the leading constants.

The linear factor mean at fixed \(z\) equals \(p_H\) as displayed, including roots on the circle.
The coefficient sum is bounded by \(|A_d|\prod_i(1+|h_i|)\le2^d e^{p_H}\) and stays bounded below near zero by the nonzero specialization.
Together with \(p_H\le\log L\), this forces the coefficient of \(\log|z|\) to vanish, exactly (5).
For negative orders the contributions of \(G-h_i\) cancel \(\operatorname{ord}_0 A_d\), and positive orders give no contact.
For roots of order zero with positive finite contact \(m/d!\), the first term of \(G/h_i-1\) is \(c t^m\) with \(c\ne0\).
The first term of \(R-R_i\) is \((m/d!)c t^m\).
The other differences are regular, even when two distinct units have identical logarithmic derivatives.
An identical root forces \(E=0\).
These facts give (6) in the original variable with all multiplicities and no discriminant loss.

Removing the initial monomial from each nonzero coefficient polynomial and from \(D\) preserves its length and boundary modulus.
Each resulting constant term has modulus at least one.
The negative log moduli in (7) are harmonic up to their positive logarithmic singularities, whose coefficients add at coincidences.
The Green kernels are nonnegative by the squared-modulus difference \((1-|x|^2)(1-|z|^2)\).
The Poisson term is harmonic throughout the disk since the boundary input has at worst integrable logarithmic singularities and the kernel and its derivatives are bounded on compact subdisks.
This proves the stated properties of \(U,\mathcal Z\), including (10) at zero.
The distinct interior depths from \(XY\) sum to at most \(M\), without a factor \(1/b\).

For [v94 (7)](../../claims/Yin_C_G0917_v94.md#green) only the five-group estimate is needed.
For a root \(x\) the term \(z/(z-x)\) on the circle is \((1-J(z/x))/2\) if \(|x|\ge1\), and \((1+\overline{J(\bar xz)})/2\) otherwise, with \(J(w)=(1+w)/(1-w)\).
Grouping by sign and range before conjugation gives four sums with nonnegative real parts, with total center value \(V/(2N)\) after scaling.
The absolute value of the constant group adds at most \(V/(2N)\).
For these five groups \(Z_l\), Cauchy–Schwarz and expansion give
\[
 \max(1,|R/N|)^2\le 1+5\sum_l|Z_l|^2\le\prod_l|1+\sqrt5 Z_l|^2 .
\]
Each shifted group is zero-free and pole-free in the open disk.
Centered Jensen on numerator and denominator followed by concavity gives \(5\log(1+V/(\sqrt5 N))\), sufficient for (8) even with empty groups.
No vanishing through order \(N-1\) of \(R\) is used.
In particular
\[
 U_0\le 1+\log c_r+(3d+1)\log L+5d\log(1+V/N)+dM .
\]

The function \(D_*E=z^{-\operatorname{ord}_0D}B(z,R/N)\) retains order at least \(N\) at zero.
Elsewhere its possible disk poles are among the distinct zeros of \(XY\), of order at most \(d\) since logarithmic derivatives have at most simple poles.
On the circle (3) bounds its modulus by \(\Lambda\max(1,|R/N|)^d\).
In the disk a zero subtracts its Green function from the Poisson extension of the boundary logarithm and a pole adds it.
For a circle factor the radial approximation with \(1/2\le\lambda<1\) uses
\(\sqrt\lambda|1-\beta\zeta|\le|1-\lambda\beta\zeta|\le2\) for \(|\beta|=|\zeta|=1\).
This gives integrable domination also for its negative logarithm.
Keeping \(-Ns\), dropping the other zero terms and dividing off \(D_*\) proves (9) away from the listed points.
For \(E\equiv0\) no logarithm of that function is taken.

### The independent analytic hypotheses and level domains (lines 229–334)

I checked (11) starting anew with the three bullets at [the post-majorant statement](../../claims/Yin_C_G0917_v99.md#post-majorant).
Only the degree and support bounds, local analytic labels, length upper bound and (10) for complex \(H\), the stated properties of \(U\), the product inequality and the holomorphic and harmonic data there are used below.
In particular \(\log L\) need not be nonnegative here.
The possible behavior of \(R,u\) at the omitted points is immaterial.
The coordinate map has orthogonal columns of length \(|z|\), so both gradient factors cancel the area change in a Dirichlet pairing.
Cylinder area is \(ds\,d\theta\), of angular mass \(2\pi\).

In a compact positive band of \(a\), the levels stay away from the circle by \(U\ge1\), from zero by boundedness of \(U\) there and from each other singularity by blowup.
At a critical point of \(U/s\) of value \(a\), \(U-as\) cannot vanish identically on a neighborhood by continuation to the punctured center.
The local leading harmonic term \(\Re(c z_{\rm loc}^k)\) has gradient of magnitude \(k|c||z_{\rm loc}|^{k-1}\), \(k\ge2\).
Division by \(s\) changes the leading gradient by a positive factor and introduces an error of order \(k\).
The closed critical set in the band is therefore finite.
Regular levels are compact smooth one-manifolds with finitely many components by local charts and compactness.
All sufficiently large \(s\) belong to a single end of \(D_a\).
Any other component would have compact closure off the singularities, contradicting the maximum principle for \(as-U\) with zero boundary values.
Thus the disk domain contains zero and its closure avoids the unit circle and \(\mathcal Z\).
At every boundary curve \(g_a=s-U/a\) decreases outward with strictly negative derivative.

On truncating at \(s=B\), the pairing with \(\nabla(U-as)\) against \(\nabla U\) leaves only the cap term \(\int(U-aB)U_s\,d\theta\).
It tends to zero by the center expansion and its first derivatives.
The integral of \(U_s-a\) over the truncation is the cap integral of \(U-aB\), since the remaining boundary values vanish.
The area is \(2\pi B-|D_a^c|\).
It follows that \(\int_{D_a} U_s=2\pi U_0-a|D_a^c|\), proving (12) with the indicated plus sign.
The center estimates are for fixed data only.
For all three choices one has
\[
 |D_a^c|\le 32\pi U_0/N,\qquad
 \int_{D_a}|\nabla U|^2\,dx\le (3\pi/4)NU_0 .
\]
This includes \(N=1\).

The gaps between the chosen normalized thresholds exceed \(1/16\).
For instance, take a linear transition on the middle half of each gap and smooth inside the remaining margins to get derivative at most \(32\).
The resulting cutoffs vanish near the omitted points and the circle and are constant on a full end.
On the transition,
\(s|\nabla\xi|\le32(|\nabla U|/N+3/8)\).
The larger domain supplies the energy and the smaller domain's complement supplies the area.
Thus even \(2\cdot32^2(3/4+32(3/8)^2)\pi U_0/N\) suffices in (14).

### Ordering, the hull and the energy estimate (lines 336–420)

At a point off the excluded set \(F_k\) is the maximum over subsets with occurrences distinguished.
Successive increments are the nonincreasing log moduli, hence concavity.
The lower hull uses the index of the coefficient of \(w^{d-j}\).
Both endpoints occur, and all ordinates are in \([0,N]\).
A supporting line gives \(n_j\ge\mu_k+(j-k)\alpha\).
Since \(|z|<1\), each term on \(|w|=|z|^\alpha\) is bounded by its coefficient modulus times \(|z|^{\mu_k+(d-k)\alpha}\).
The log mean there is at least \(F_k+(d-k)\alpha\log|z|\), even for a negative slope.
This proves the lower bound in (15).
At a vertex the symmetric sum has at most \(\binom dk\) products of modulus bounded by the largest product.
Using \(\mu_k=n_k\) yields \(W_k\le U+d\log 2\).
Between consecutive vertices \(F_k\) lies above its chord and \(\mu_k\) on its chord, giving the same upper bound even at missing coefficients.

The normalized exponential average for \(F_{k,\delta}\) is invariant under relabeling and lies between \(F_k-\delta\log\binom dk\) and \(F_k\).
Its Laplacian is the nonnegative weighted gradient variance divided by \(\delta\).
Thus the smoothed \(W\) is superharmonic and \(0\le W\le cU\) with \(c=1+2r\log 2\).
Testing against \(\eta^2(cU-W)\) has the sign stated in the proof and yields
\[
 \|\eta\nabla W\|_2
 \le c\|\eta\nabla U\|_2+2c\|U\nabla\eta\|_2 ,
\]
including a zero left side.
Multiplication of \(\psi\) by the end cutoff makes the support compact in \(D''\).
For the \(\nabla\psi\) term use \(U\le Ns\) and (14).
For its other derivative the squared cost is \(O(B^{-2}\int_{B<s<2B}U^2)=o(1)\) for each input.
Fatou first removes the end cutoff uniformly in the smoothing parameter.
Locally any tie of two nonidentical harmonic expressions is on a null set by regular zero curves and isolated critical zeros.
A countable cover handles all these ties, and identical expressions have equal gradients.
Off the null set the weights concentrate on the maximizing expressions, so Fatou again proves (16).

In the original cylinder orientation \(\partial_s z=-z\) and \(\partial_\theta z=iz\).
Consequently
\[
 \nabla(W_k-W_{k-1})
 =(\Re R_{(k)}-\sigma_k,\ \Im R_{(k)}),
 \qquad \sigma_k=\mu_k-\mu_{k-1}.
\]
An open modulus tie gives the same \(R_i\) for the tied labels.
For consecutive indices the energy of the difference is bounded by twice the sum of their energies.
This proves (17) after at most \(r\) differences.
The signs also agree for a monomial root \(h=z^m\), whose Euler logarithmic derivative is \(m\).
The slopes are real with absolute value at most \(N\), regardless of whether the orders are integral.

### Rays and the pointwise comparison (lines 422–479)

On a ray missing \(\mathcal Z\) analytic germs can be followed along the interval, matching on overlapping subintervals by analytic continuation.
Coincident germs can be counted repeatedly.
The conjugated polynomial uses conjugated coefficients in both variables.
At a fixed \(t_0\) the two leading coefficients are nonzero and the common-root condition is
\(h_i=e^{2i\beta}\overline{h_j}\).
Nonzero roots leave finitely many directions, so the elimination polynomial is nonzero for almost every \(\beta\).
An occurrence of the argument \(\beta\) gives a common positive real \(v\) at the corresponding \(t\).
Evaluation at a common root annihilates the determinant, even at a multiple root.
The \(2d\) rows give at most \(q=(2d)!S^{2d}\) terms.
A nonzero real or imaginary coefficient part has at most \(q\) terms and shares every positive real zero.
Removing its lowest power and differentiating reduces the term count by at least one, so Rolle's theorem gives at most \(q-1\) distinct positive zeros by induction from a monomial.

For each partition increment the number of translates of \(\beta\) between its endpoints integrates to its absolute size.
Except for endpoint directions, each counted translate requires a separate interior point for that label, and for fixed \(t\) there are at most \(d\) labels.
Thus the sum over partitions of all labels is bounded by \(2\pi d q\) for any simultaneous choice of partitions.
Taking the variation of the smooth argument lifts and exhausting the interval gives (18), since their derivatives in \(s\) are \(-\Im R_i\).
The symmetric sum is measurable and only finitely many ray directions were omitted.

On \(D'\) the product bound gives a pointwise error \(Ne^{-Ns/(2d)}\) without any measurable global choice.
Its first and squared integrals on the full cylinder are \(4\pi d\) and \(2\pi dN\).
In particular \(\int_{D'}|\Im R|\le4\pi^2d q+4\pi d\).
For (20), the error plus the square root in \(B_1\) bounds the excess over \(N\) by (17) and \(|\sigma_k|\le N\).
Squaring costs at most twice each squared term, and \(U_0\ge1,\ S\ge1,\ d\le r\) give the asserted dependencies.

### Cylinder estimate and the boundary first moment (lines 481–607)

I checked (21) for the stated general \(C^1\) class.
With \(y=-\theta\), \(z=e^{-(s+iy)}\) is holomorphic.
On a lifted circle the angular derivative is \(i\rho(e^{i\alpha}\partial F-e^{-i\alpha}\bar\partial F)\).
Its mean vanishes, so the mean radial derivative is twice the mean of \(e^{-i\alpha}\bar\partial F\).
The radial kernel has mass one and is supported at relative radii below \(1/2\).
After \(\rho=st\) the shear and dilation of the cylinder has Jacobian \(1+v_1\) and rescales \(s\) by that same factor.
In an integral weighted by \(s\) the cost is therefore at most \(4\), independently of winding in \(y\).
Integrating \(2\,dt\) up to \(1/2\) gives
\[
 \|F-F^\circ\|_1\le4\int s|\bar\partial F|\,dx .
\]

For \(F=A+iB_2\), twice the real and imaginary parts of \(\bar\partial F\) are \(A_s-(B_2)_y\) and \(A_y+(B_2)_s\).
Differentiation of \(A^\circ\) in \(s\) contributes the vector \((1+v_1,v_2)\).
After multiplication by \(s\), integration by parts on the compact kernel gives
\(K=-\partial_{v_2}((1+v_1)\kappa)+\partial_{v_1}(v_2\kappa)\) against \(B_2\), with no boundary term.
The remaining coefficient has norm at most \(3\kappa\).
The unweighted change of variables costs at most \(2\), the weighted one at most \(4\).
The average decays at infinity since its sampled first coordinates are at least \(s/2\).
Integration from infinity and Tonelli give \(\|A^\circ\|_1\le\int s|\partial_s A^\circ|\).
Hence (21) holds, for instance with right side
\[
 (1+2\|K\|_1)\|\Im F\|_1+16\int s|\bar\partial F|\,dx .
\]
This derivation uses no endpoint boundedness theorem for harmonic conjugation.

For \(F=\chi R\) the zero extension is smooth across the holes and near \(s=0\).
At infinity the holomorphic Taylor expansion with \(R(0)=0\) gives exponential decay also after one cylinder derivative.
Only \(\bar\partial\chi\) contributes to \(\bar\partial F\).
The support of \(\nabla\chi\) lies in \(D'\setminus\Omega\), with area at most \(32\pi U_0/N\).
Thus the \(2N^2\) term from (20) costs at most \(64\pi NU_0\) there.
Cauchy–Schwarz with (14) bounds the weighted derivative integral by \(O_r(U_0)\).
This proves the first bound of (23) by (19) and (21).
Pointwise \(|R|^2\le2N|R|+B_1^2\) now proves the second.
Integrating the constant \(N^2\) over the whole end would fail.

For (24) the normal on the excised circle points toward zero, giving flux \(2\pi f(0)\) from \(f\partial_{\mathbf n}g\) and \(O(\epsilon|\log\epsilon|)\) from \(g\partial_{\mathbf n}f\).
The other boundary terms with \(g\) vanish.
Integration of the divergences of \(f\nabla g\) and \(g\nabla f\) yields respectively the minus sign on the gradient pairing and the plus sign on \(g\Delta f\).
The pairing is invariant under the coordinate change.
The outward derivative of \(g\) is negative on every boundary curve, and applying (24) to \(1\) gives mass one.
Harmonic reproduction for \(U\) gives the exact depth \(U_0/a_0<16U_0/N\).

The regularization \(\sqrt{u^2+\epsilon^2}\) has center value \(\epsilon\), boundary error at most \(\epsilon\) and cylinder gradient at most \(|R|\).
With \(|\nabla g|\le1+|\nabla U|/a_0\), the two terms in (24) cost at most
\[
 \frac1{2\pi}\left(\|R\|_{L^1(\Omega)}
    +\frac{\sqrt{(3\pi/4)NU_0}}{a_0}\|R\|_{L^2(\Omega)}\right).
\]
Since \(N/a_0<16\), (23) bounds this by a constant depending only on \(r\) times \(U_0+S^{2r}\).
This justifies the limit without interchanging an uncontrolled singular integral.
It proves (11) for every \(N\ge1\) and all the allowed regular choices, independently of hole counts, zero orders, coefficient sizes and center expansion constants except through the stated parameters.

### Reflection and the two finite estimates (lines 609–684)

For the original data the real logarithm \(u=b^{-1}\log|X/Y|\) is single-valued and harmonic off the excluded set and satisfies the gradient hypothesis with equality.
A factor \(1-\beta z\) with \(x=1/\beta\) inside the disk has reflected modulus \(|\beta||1-\bar xz|\), so reflection adds \(G_x\).
For the denominator the contribution is subtracted.
The center scalar is fixed by \(\log O(0)=(m(X)-m(Y))/b\), and the disk branch is zero-free.
For each interior zero \(x\) of \(X\) or \(Y\), the function \(G_x\) is harmonic near the closure and contributes its depth under \(\omega\).
With multiplicities the total absolute cost is at most \(M/b\), proving (25) also at cancellations.

The minimum in [v86](../../claims/Yin_C_G0917_v86.md#least-squares) exists by coercivity on the closed affine constraint.
For [v94 (10)](../../claims/Yin_C_G0917_v94.md#row) the operator on coefficient pairs is \([I\ T_j(f)]\).
On the kernel of its earlier rows the norm of the last row is its distance from their span.
Reversing both blocks of the last row minus a linear combination of the others gives exactly \((D,T_j(f)D)\) with \(D(0)=1\).
Complex conjugation in the Hilbert space identification preserves this distance.
This includes \(j=1\), where there are no earlier rows.

For the admissible pairs the quotient \(J\) extends holomorphically to zero and
\(\Delta_{\rm plane}\tfrac12\log(|J|^2+\epsilon)=2\epsilon|J'|^2/(|J|^2+\epsilon)^2\).
The factor \(e^{(j-1)s+|\log|O||}\ge1\) controls both orientations and the regularizer in the boundary upper bound.
The Poisson extensions of the squared moduli majorize by Cauchy–Schwarz and have combined \(\omega\)-mean at most one by harmonic reproduction and orthogonality.
Concavity costs \(\tfrac12\log(2+\epsilon)\).
Letting \(\epsilon\) decrease and then taking the supremum is valid also when some \(J(0)=0\).
With \(j=\max(1,\lceil V\rceil)\) and \(j-1\le V\), this proves (26).

I checked the lower bound of [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) in the required direction, including the following steps of its proof.

* In the smooth problem the normalized pair satisfies \(B=OA,\ |A|^2+|B|^2=1\).
  The row is contractive, and the analytic inverse of \(A\) supplies a positive lower bound for its row Gram operator.
  Lower triangularity gives \(\det Z_j=e^{2j(\bar q-\bar F)}J_j(O)^2\), decreasing weakly by Schur complementation.
  The identity \(A/B+\overline{B/A}=1/(\bar A B)\) gives the full operator factorization before compression.
* In the exponential path of v87 the minus sign in \(M=-T(\alpha)^*\) gives \((LM-ML)_{ij}=\sum_{l\ge1}\beta_{i+l}\overline{\alpha_{j+l}}\).
  Summing the diagonal counts \(k\) copies at index \(k\).
  Exponential decay in \(i+j\) for the commutator is preserved by the finitely many exponentially off-diagonal factors.
  It permits cyclic summation and gives uniform absolute-entry convergence for the compressed perturbation and derivative.
  Inverse convergence follows in operator norm from the uniformly invertible path.
  Thus log absolute determinants have the stated integrated trace limit, whose real part is \(2[p-F,q-F]\) from both Fourier signs.
  Monotonicity then supplies the lower estimate at each fixed length.
* Under radial damping \(e^{-s}\), the coefficient at positive frequency \(k\) of a reflected log factor is \(-(e^{-s}u)^k/(2k)\).
  This gives the half in the Poisson pairing at \(e^{-s}\bar u\).
  The crossing comparison follows by squaring \(|1-\lambda z|\ge\sqrt\lambda|1-z|\) for \(|z|\le1\), using \(\lambda=e^{-2s}\), and then comparing the reflected bases.
  On the same side of the circle use \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\), with equality in the undamped distance comparison for opposite sides.
  Summing with the center scalars gives at least \(\mathcal R-V_P\bar q-s V_PV_Q\) for \(\Sigma_Qp_s\).
  The \(V_P\bar q\) term cancels in v87 (11).
  Across coprime lists the moduli cannot vanish simultaneously on the circle, so \(F_s\) converges uniformly.
  Lower semicontinuity of the nonnegative energy and entrywise convergence at fixed length give v87 (2).
  Reverse column distances give \(J_j=\prod_{l=1}^j\rho_l\le\rho_j^j\) by truncation.

Primitive integral factorization permits constant-one cancellation and leaves no common complex root.
Reflection is multiplicative, and cancellation cannot increase degree or measure.
The reduced weighted degree \(V'\) satisfies \(V'\le V\le j\).
Both weights are \(1/b\), so the remaining cross term is \(b^{-2}\log|\operatorname{Res}|\ge0\) at the actual degrees, including constant entries.
Thus \(1-V'/(2j)\ge1/2\), and the subtracted term is at most half the original denominator measure divided by \(b\).
For the inverse the denominator is \(X\).
Adding the two estimates at lines 677–678 therefore gives, with \(C_r\) the second constant of (11),
\[
 T\le 2\log 2+64(V/N)U_0+4C_r(U_0+S^{2r})+5M/b .
\]
This proves (1) with the stated dependence, including \(V=0\) and a constant reduced quotient.
The implication for bounded \(r,L\) uses \(S\le L\) for integral \(H\).

### The fixed-fraction gap (lines 688–710)

Failure of the asserted uniform gap at fixed \(\eta,r,L_0\) gives positive measures tending to zero.
With \(X=P,Y=1,b=1,N=\lceil\eta D\rceil\), eventually \(C=\max(1,1/\eta)\) works and \(S\le L_0\).
The resulting bounded \(T\) is exactly \(\|\log|P|\|_1\).
A constant-one polynomial with only torsion zeros has measure zero.
At any surviving nontorsion zero the residue of \(P'/P\) is its positive multiplicity.

In [v96 (3)](../../claims/Yin_C_G0917_v96.md#statement) take the two main entries equal to one, an arbitrary auxiliary integer tending to infinity and one additional polynomial \(P\) of weight one.
The main depth is zero, the main power condition is vacuous and the additional unweighted depth is \(m(P)\to0\).
The entire germ is integral.
The first conclusion alone contradicts bounded \(T\), with no irreducibility condition.

I checked the [v96 boundary argument](../../claims/Yin_C_G0917_v96.md#boundary) and its use of [v95](../../claims/Yin_C_G0917_v95.md#lists).
Successive removal of binomial powers gives integer Euler exponents \(a_n\).
Finite support would force only torsion poles of the rational log derivative.
For \(n>0\) the formal negative log of a factor contributes \(\gamma^n/n\), while \(-2\) times the boundary Fourier coefficient contributes \((\gamma^\flat)^n/n\), with the reciprocal conjugate replacing an exterior base.
Thus the real even measure \(-2\log|P|\,d\nu\) interpolates \(Ja-r\) at all positive frequencies with variation \(2T\).
For each sufficiently late fixed input the allowed horizons tend to infinity with \(\log b_{\rm aux}>A\).
The absolute mass bound in v95 would force finite support.

In particular the empty main list can already be checked at [v95 (10)](../../claims/Yin_C_G0917_v95.md#spacing).
At fixed rank \(T_*\) the pole-cleared derivative gives a finite bound \(W_{T_*}\) for the initial mass by successive subtraction of harmonic columns.
The shallow contribution is \(O(\delta)\), with \(\delta=m(P)\), by telescoping the omitted dyadic scales separately at each label.
The retained reciprocal-scale counts sum to at most \(2\delta\).
The kernel powers \(5-2=3\) leave integrated translation cost \(O(J_m/m)\) before multiplication by the one maximal function of a measure of bounded mass at this rank.
Its weak bound therefore gives convergence in measure.
The exceptional part of the smoothed full list costs \(o(1)\) by its fixed-rank quadratic bound.
This leaves a variation bound independent of rank through the first quarter and hence a uniform early mass by [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation).
In the remaining interval the main Fejér degree is zero.
The additional product, normalized to one at zero, has squared distance from one at most \(e^{2\delta}-1\).
Only the first three harmonics of any remaining column can occur, so the coefficient error is \(O(W_{T_*}\sqrt\delta)\).
It falls below the fixed tolerance of [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) for each fixed rank.
Thus (10) bounds the mass through the entire rank endpoint by \(K_*\) independent of that rank.
Taking \(T_*=K_*+1\) contradicts infinite integer support.
No control uniform in growing rank is needed.

### Powered inputs and the scope of the criterion (lines 712–770)

The hypotheses at lines 715–717 are those of [v41 (1)–(2)](../../claims/Yin_C_G0917_v41.md#statement), including the full integral unit series, a surviving nontorsion divisor and the common power on the original exterior lists.
The surviving divisor ensures \(X-Y\ne0\).
The mean of \(\log\max(|X|,|Y|)\) is \(m(Y)+\int\log^+|X/Y|\,d\nu\), so v41 gives \(T\to\infty\).
For each sequence with \(V=O(N)\) and fixed \(r\), (1) has a common constant for all the equations.
It forces \(\log L+S^{2r}\to\infty\), hence \(L\to\infty\) by integrality.
The implication uses no separate lower bound on the support size.

I checked how the following premises enter the proof of v41 (2).

* On a subsequence of bounded \(m(X-Y)/b\), the Euler support is infinite.
  [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) with \(\Lambda=e^{M_0}\) permits its own product as test and fixes the deletion \(k_0\) before the rank.
  At \(n=n_{k_0+1}\) the retained count must be positive.
  Thus \(D_0=n/\log b\ge1/(10M_0)>1\), taking a positive admissible upper bound if necessary.
  [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) gives \(n_T-n=O_T(D_0)\) for each fixed \(T>k_0\).
  The fixed occupancy satisfies [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) eventually.
  Its (3) and (6) supply bounded earlier mass and one real even interpolation through \(2n\).
  Subtracting the occupied harmonic columns through \(n\) gives bounded interpolation of the exterior coefficients through \(n\).
* With \(h=\lfloor\sqrt{nD_0}\rfloor\), one has \(h/D_0\to\infty,\ h/n\to0\).
  Subtracting columns strictly before \(n\) leaves zero below \(n\) and just the translated exponents through \(n+h-1<2n\).
  For fixed \(0<\alpha_0<1\) the omitted cost from [v26 (8)](../../claims/Yin_C_G0917_v26.md#test) is at most \(2M_0 b^{\alpha_0(1+h/n)-1}=o(1)\).
  The negative Euler logarithmic derivative of each Blaschke factor contributes \(\gamma^k-\bar\gamma^{-k}\) at \(k>0\).
  Combining the signed terms divided by \(bn\) with the interpolating coefficients weighted by \(k/n\) gives zero below \(n\).
  After multiplication by \(z^{-n}\) the coefficient at \(0\le j<h\) is exactly \((1+j/n)e_{n+j}\), with no central pole.
  The positive-frequency derivative cutoff has bounded kernel norm by two differences, and each boundary log derivative has absolute integral one.
  Conjugation symmetry gives real Taylor data.
  The clearing product has at most \(M_0D_0/\alpha_0\) zeros, center modulus at least \(e^{-M_0}\) and the actual pole mass is at most \(M_0<(\log 2)/8\).
* With \(\alpha_0=1/2\), [v34 (2)](../../claims/Yin_C_G0917_v34.md#statement) applies at \(L=v_- n/R\) for every \(1\le R=o(D_0)\) on any subsequence, since \(L/\log b\to\infty\).
  At \(R=D_0\) it applies for \(v_->1\).
  For \(v_+<1\) the allowed change to \(\alpha_0>v_+\) eliminates the relevant poles altogether.
  The aperture \(T_0/(2\pi v_-)\) in turns follows directly from the angular displacement, and any larger positive aperture works.
  The replacement keeps the same coefficients, exponent parameter and horizon.
  Thus [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) gives \(L_*\) independent of the fixed multiple.
  Choosing \(T>k_0+L_*\) and only then a sufficiently large multiple contradicts the occupied count.
  This checks the strict threshold, variable common power and order of quantifiers used by v99.

For the dyadic specialization \(b=2^k\to\infty\), eventually \(u_0\le b\mu<2u_0\).
The polynomials \(F_j\) have integer coefficients by symmetry in the original conjugates, degree \(D\) since the bases are nonzero, and \(m(F_j)=j\mu\) with all repetitions.
Thus \(M=3b\mu<6u_0<(\log2)/8\), and the signed mean difference \(b\mu>0\) excludes a torsion-only quotient.
In [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) take \(p=2,m=b\).
The integral companion matrix and reversal preserve the coefficient congruence modulo \(2^{k+1}\), including coincident powers.
Division by a constant-one series gives \(F_b/F_{2b}=1+2^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\).
The multiplier of \(Z^l\) in the \(1/b\) power has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At odd primes the recursion divides by a unit.
The unique rational root is therefore integral, and inversion gives the orientation in v99.
No small-window growth estimate from v25 enters.
Each negative exterior base squares to a positive one, and \(V/N=(2D/b)/\lceil cD/b\rceil\le2/c\) for every fixed \(c>0\).

For \(0<m(f)<\log2\), the leading coefficient and the constant coefficient after stripping zero roots both have modulus one by the total measure formula.
After sign normalization, some monic irreducible factor has positive measure at most the original measure, and its constant coefficient is a unit.
It supplies a nontorsion unit minimum.
Thus a zero infimum of positive logarithmic measures would give the required shrinking sequence.
Bounded equations on a subsequence of every such family would contradict the exclusion.
The proof constructs no such equations and gives no completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

In the example, \(H(0,w)=(w-1)^2w^2\) and the second parenthesis is a unit upon substitution, giving exact order \(2n\).
The leading and constant coefficients are \(z^{2a}(1-2z)^2\) and \(z^{2q}(1-3z)^2\).
They have the stated orders and interior zeros, and repeated factors make the ordinary derivative resultant vanish.
The length is at most \(4(3+1+4)^2=256\), \(m(1+z^n)=0\), and \(V/N=1/2\).
The [v98 estimate](../../claims/Yin_C_G0917_v98.md#statement) assumes both extremes zero-free in the open disk and uses a second moment.
Its product and pointwise selection are antecedents only.
The [v97 linear estimate](../../claims/Yin_C_G0917_v97.md#statement) permits arbitrary complex coefficients but requires an integral initial Taylor interval.
Neither comparison supplies a premise or extends (1) to a coefficient-independent nonlinear assertion.

### Source completeness, earlier reviews and decision scope

I found adequate evidence for the substantive inputs at the scopes used.
I accept the classical statements below after checking their identification and applicability.
I did not re-audit entire source proofs or investigate priority.

* [Den09 v1, §1](../literature/Den09/Yin_U001.md#mahler-measure) fixes total logarithmic measure against Haar probability.
  I checked [Hay59, Part I, §1.2, printed p. 4, (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) with the [source qualification](../literature/Hay59/Yin_U001.md#hay59-u001).
  Center values are nonzero where the centered formula is used, after separating initial monomials if necessary.
  The earlier display problem and the unrelated normalized-height issue in Den09 do not enter.
* For (2) I compared the [Sylvester definition in Syn26](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) and the [root-product convention](../literature/JT26/Yin_U001.md#polynomial-conventions).
  Syn26 uses ascending columns.
  Transposing and reversing the ambient basis and each block of shifts gives sign \((-1)^{d^2}\) relative to that convention for equal slots.
  The candidate derives the descending sign and padding directly.
  The ratios, integral coefficients and zero tests are consistent.
* For lines 108–153 I checked Shapiro's May 2023 notes, [Theorem 6.26, p. 50](../../literature/pdf/Sha23.pdf#page=50), [Corollary 6.34, p. 54](../../literature/pdf/Sha23.pdf#page=54), [Theorem 7.36, p. 78](../../literature/pdf/Sha23.pdf#page=78) and [the disk count, Theorem 7.43 and Corollary 7.44, pp. 81–84](../literature/Sha23/Yin_U001.md#rouche-disk).
  In both polynomial implicit-function applications the root is isolated and simple for the equation being solved.
  On its fixed small circle the change in the polynomial is strictly smaller than its original modulus for nearby parameters.
  The contour integral of \(w f_w/f\) divided by \(2\pi i\) is then the unique enclosed root by factorization and Cauchy's formula, and is holomorphic in the parameter by uniform nonvanishing on the contour.
  This checks exactly the local continuation used here.
  For the classical permutation and fractional-power description compare also Tosio Kato, *Perturbation Theory for Linear Operators*, 1995 reprint of the corrected second edition, [II §1.1–2, pp. 63–65, (1.3)–(1.7)](../../literature/pdf/Kat95.pdf#page=86).
  The monic comparison applies after scaling each root by \(z^N\), since the coefficient ratios have pole orders at most \(N\), and taking the resulting holomorphic companion matrix.
  The candidate proves the required cover and pole statement directly.
  This last comparison is supplementary and I found no Kato entry in the local bibliography.
* I checked the retained second edition of Axler, Bourdon and Ramey for [local harmonic conjugation, p. 2](../../literature/pdf/ABR01.pdf#page=10), [Green and divergence formulas, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12), [maximum principle, p. 7, 1.8–1.9](../../literature/pdf/ABR01.pdf#page=15), [Poisson formulas and reproduction, pp. 12–15, 1.15–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) and [the local graph before 11.13, p. 230](../../literature/pdf/ABR01.pdf#page=232).
  The defining function \(-g_a\) is smooth with nonzero gradient on the level.
  The excised domain is bounded and smooth with the required neighborhood regularity.
  The cylinder integrations use periodic cancellation, and the extension to singular circle logarithms was checked above.
* The real sparse zero bound at line 440 also follows from the necessary direction of [Albouy and Fu, AF14, arXiv v2, §1, Proposition 1, p. 2](../../literature/pdf/AF14--arxiv-v2.pdf#page=2), since the number of variations is at most the number of nonzero terms minus one.
  I checked that statement and the local Rolle induction in [C0345 v479](../../claims/Yin_C_G0345_v479.md#gaps), also considered in [R0562 v612](Yin_R_G0562_v612.md#finding).
  Only the weaker distinct-zero bound is needed.
* For the arithmetic I checked [Hungerford, III.6.12–14, pp. 163–164](../../literature/pdf/Hun74.pdf#page=189) for primitive associates, irreducibility over the fraction field and unique factorization, and [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with exponent parameter \(k+1\).
  The [closed-walk proof](../../claims/Yin_C_G0345_v206.md#congruence) gives the same congruence by taking exterior powers and counting full rotation orbits outside the doubled walks.
  The [witness-one calculation](../../claims/Yin_C_G0858_v4.md#root-test) has the Pomerat–Straub PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2 attribution checked in [R1544](Yin_R_G1544_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding).

I compared the selected findings with their actual targets after my own checks.

* I checked the current v79, v86, v87 and v94 passages directly against [R1609](Yin_R_G1609_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding), [R1628](Yin_R_G1628_v1.md#finding) and [R1647](Yin_R_G1647_v1.md#finding).
  The current introductions retain the order, factor \(N\) and loss qualifications.
  I do not assume byte identity across those edits.
  The v94 proof through line 316 matches the 17,655-byte digest recorded in [R1650](Yin_R_G1650_v1.md#finding).
  R1628 supplies the DIK13 §3 attribution through (81) for the commutator method proved locally.
* The v96 proof through line 268 matches the 15,703-byte input of [R1649](Yin_R_G1649_v1.md#finding).
  Restoring only the older links in memory at v95 lines 84 and 340 reproduces the 25,757-byte digest of [R1648](Yin_R_G1648_v1.md#finding).
  The current pointers to v29 (12) and both parts of the v40 division argument preserve that mathematics.
  I use the independent coverage of R1648 and R1649 for v95 at the indicated scope, and [R1544](Yin_R_G1544_v1.md#finding) for the underlying finite contradiction in v25 (7), with its stated sieve and Sanders qualifications.
  The 35,016-byte v25 proof and full C0147 v210 and v211 files match the respective digests in R1544.
* The v41 proof through line 240 matches the 13,546-byte input of [R1563](Yin_R_G1563_v1.md#finding), and the v40 proof matches the digest recorded there.
  I use R1563's independent coverage for the underlying radial estimates, fixed-rank bounds, angular exclusion and meromorphic transfer, with its source qualifications and strict threshold.
  I checked their interfaces above without repeating every upstream proof.
  The selected uses are well-founded and assume neither v99 nor a general positive Mahler gap.

For a decision covering the complete result, the statement and all mathematical sections from the resultant through the limitations are covered at the anchors below.
The finite theorem uses the majorant and reflection inputs, the row formula and the weighted lower estimate.
The original-polynomial gap separately uses v96 (3), and the power application uses v41 (2), v25 (16) and the unit reduction.
The provenance and comparisons impose no further hypotheses.
The finding establishes no stronger approximation theorem, effective value of the gap, later revision or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v99.md#statement) | Entire fixed assertion (1), raw degrees and measures, contact, constants, unrestricted extremes and all stated consequences. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v99.md#provenance) | Mathematical comparison with v98 and separation of arithmetic from the analytic claim. |
| [Finding](#finding) | [Perturbed determinant](../../claims/Yin_C_G0917_v99.md#resultant) | Truncation, normalized Euler derivative, padded determinant, (2)–(3), sign, integrality and length. |
| [Finding](#finding) | [Root labels](../../claims/Yin_C_G0917_v99.md#roots) | Perturbation of every multiplicity, generic order, analytic continuation locally, coefficient extraction and (4). |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v99.md#contact) | Finite cover, meromorphic orders, linear factor means, exact cancellation and (5)–(6), including identity. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_G0917_v99.md#majorant) | All terms in (7), zeros, poles, singularities, centered charges, (8)–(10) and the zero function. |
| [Finding](#finding) | [Complex analytic assertion](../../claims/Yin_C_G0917_v99.md#post-majorant) | All three bullets independently of arithmetic, every positive length, both bounds of (11) and their precise uniformity. |
| [Finding](#finding) | [Level construction](../../claims/Yin_C_G0917_v99.md#levels) | Coordinates, regularity, connectivity, domains with holes, exact identity (12), gaps and both cutoffs (13)–(14). |
| [Finding](#finding) | [Ordered roots](../../claims/Yin_C_G0917_v99.md#slopes) | Lower hull, both bounds in (15), invariant smoothing, test sign, limits, ties and signed gradients in (16)–(17). |
| [Finding](#finding) | [Argument variation](../../claims/Yin_C_G0917_v99.md#rays) | Exceptional directions, elimination, positive roots, partition counts, global variation and both error integrals in (18)–(20). |
| [Finding](#finding) | [Cylinder estimate](../../claims/Yin_C_G0917_v99.md#cylinder) | Full stated function class in (21), orientation, averaging, Jacobians, kernel integration, extension and both estimates (22)–(23). |
| [Finding](#finding) | [Boundary first moment](../../claims/Yin_C_G0917_v99.md#first-moment) | Both Green identities (24), probability, exact depth, regularization, uniform first moment and completion of (11). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v99.md#transfer) | Verification of analytic hypotheses, reflected charges, (25)–(26), row norm, cancellation, both orientations and final constants of (1). |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0917_v99.md#applications) | Entire application section with its three subsections, quantifiers and limitations. |
| [Finding](#finding) | [Original polynomial](../../claims/Yin_C_G0917_v99.md#original) | Gap at fixed fraction for bounded w-degree and coefficient length of H, unrestricted degree of P, reducibility, residue and auxiliary exponent. |
| [Finding](#finding) | [Powered lists](../../claims/Yin_C_G0917_v99.md#powers) | Original lists, uniform divergence, full dyadic root, multiplicities, thresholds, weighted length and sufficient direction for the gap. |
| [Finding](#finding) | [Degenerate case](../../claims/Yin_C_G0917_v99.md#limits) | Both extremes, contact, length, vanishing resultant, zero measure and limits of the comparison with v97. |
| [Finding](#finding) | [v94 conventions](../../claims/Yin_C_G0917_v94.md#statement) | Raw pair, germ, reflected branch, measures, degrees and coefficient normalization. |
| [Finding](#finding) | [v94 disk factors](../../claims/Yin_C_G0917_v94.md#discrepancy) | Factor proof of (5), poles, circle values and regular levels only. |
| [Finding](#finding) | [v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Real signed charges on all occurrences and distinct unweighted depths. |
| [Finding](#finding) | [v94 Green and derivative estimates](../../claims/Yin_C_G0917_v94.md#green) | (6) on a smooth excised region and (7) for arbitrary weights without a contact requirement. |
| [Finding](#finding) | [v94 reflection](../../claims/Yin_C_G0917_v94.md#transfer) | Interior signs, multiplicities, Green means and boundary factors. |
| [Finding](#finding) | [v94 last row](../../claims/Yin_C_G0917_v94.md#row) | Complex dual distance (10), holomorphic quotient and regularized submean at every length. |
| [Finding](#finding) | [v94 reduction](../../claims/Yin_C_G0917_v94.md#arithmetic) | Coprime normalization, original versus reduced degree and denominator loss. |
| [Finding](#finding) | [v79 groups](../../claims/Yin_C_G0917_v79.md#actual) | Five groups, signs, conjugation, real parts and rational Jensen with circle poles. |
| [Finding](#finding) | [v86 normalization](../../claims/Yin_C_G0917_v86.md#statement) | Primitive reduction and truncated multiplication. |
| [Finding](#finding) | [v86 factors](../../claims/Yin_C_G0917_v86.md#reflection) | Scalar, boundary modulus, interior reversal and multiplicative cancellation. |
| [Finding](#finding) | [v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Complex coefficient norm, affine constraint and coercivity. |
| [Finding](#finding) | [v86 Poisson integral](../../claims/Yin_C_G0917_v86.md#outer) | Disk kernel and convergence through boundary zeros and poles. |
| [Finding](#finding) | [v86 unit reduction](../../claims/Yin_C_G0917_v86.md#criterion) | Extracting a shrinking family from unrestricted positive measures approaching zero. |
| [Finding](#finding) | [v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Positive scalar and holomorphic powers of each reflected entry. |
| [Finding](#finding) | [v87 data](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Both weights equal to 1/b, actual degrees, constants, coprimality and positive-part mean. |
| [Finding](#finding) | [v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) | (2) and (4) at the chosen length with nonnegative energy and weighted log resultant of coprime integral entries. |
| [Finding](#finding) | [v87 compression](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized row, factorization before compression and determinant monotonicity. |
| [Finding](#finding) | [v87 limit](../../claims/Yin_C_G0917_v87.md#commutator) | Commutator sign, decay, inverse convergence, trace limit and both Fourier signs. |
| [Finding](#finding) | [v87 crossing](../../claims/Yin_C_G0917_v87.md#arithmetic) | Poisson evaluation, reflected distance, damping, resultant weights and passage at fixed length. |
| [Finding](#finding) | [v87 column distances](../../claims/Yin_C_G0917_v87.md#minima) | Product formula and bound by the last minimum used for (4). |
| [Finding](#finding) | [v96 divergence](../../claims/Yin_C_G0917_v96.md#statement) | First assertion of (3) for empty main lists, one weight-one additional polynomial and an integral germ. |
| [Finding](#finding) | [v96 boundary data](../../claims/Yin_C_G0917_v96.md#costs) | Boundary logarithm, infinite Euler support and distinction between the two exponents. |
| [Finding](#finding) | [v96 whole-list proof](../../claims/Yin_C_G0917_v96.md#boundary) | (5), signs, conjugation, raw exterior depths and fixed-input horizon limit. |
| [Finding](#finding) | [v95 interpolation](../../claims/Yin_C_G0917_v95.md#statement) | Hypotheses and infinite-list consequence of (2) for the application in v96. |
| [Finding](#finding) | [v95 depths](../../claims/Yin_C_G0917_v95.md#lists) | Empty main list, bounded real weights, conjugation and unweighted small additional depth. |
| [Finding](#finding) | [v95 early estimates](../../claims/Yin_C_G0917_v95.md#cutoff) | Omitted terms, cleared derivative and bound at each fixed occupied rank. |
| [Finding](#finding) | [v95 first quarter](../../claims/Yin_C_G0917_v95.md#smoothing) | Dyadic costs, maximal estimate, exceptional part and uniform early mass with empty main list. |
| [Finding](#finding) | [v95 end of prefix](../../claims/Yin_C_G0917_v95.md#spacing) | Zero main degree, quadratic error from the additional product and contradiction at fixed rank in (10). |
| [Finding](#finding) | [v41 powered difference](../../claims/Yin_C_G0917_v41.md#statement) | (1)–(2) for all original occurrences, variable common power and strict mass ceiling. |
| [Finding](#finding) | [v41 starting rank](../../claims/Yin_C_G0917_v41.md#indices) | Deletion, scale, fixed-rank spacing and doubled interpolation. |
| [Finding](#finding) | [v41 translated coefficients](../../claims/Yin_C_G0917_v41.md#witness) | Derivative weight, horizon, real symmetry, boundary norms, zero count and pole mass. |
| [Finding](#finding) | [v41 angular test](../../claims/Yin_C_G0917_v41.md#exclusion) | All subsequences and scales, permitted witness changes, order of fixed choices and contradiction. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Orientation, noncancellation, full powers, squaring and dyadic window. |
| [Finding](#finding) | [v25 full congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and integral root at prime two with original multiplicities, followed by inversion. |
| [Finding](#finding) | [v25 exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Positive frequencies, free mean, kernel estimate and (7) with the underlying finite argument covered by R1544. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | Fixed coefficient tolerance in (9) at bounded variation before fixing the rank. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents from successive binomial division and uniqueness. |
| [Finding](#finding) | [v26 shallow terms](../../claims/Yin_C_G0917_v26.md#test) | Two Poisson modulations (8), applied before translation. |
| [Finding](#finding) | [v28 fixed count](../../claims/Yin_C_G0917_v28.md#statement) | Occupancy hypothesis and bounded mass part of (3) at a fixed rank. |
| [Finding](#finding) | [v28 real measure](../../claims/Yin_C_G0917_v28.md#reflection) | (6) through twice the endpoint, with R1563 coverage of the radial input. |
| [Finding](#finding) | [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | First estimate of (A) with the product itself and a deletion independent of rank. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#ranks) | (18) and conversion to additive distance for each fixed rank. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Boundary Poisson factor of integral one under constant rescaling. |
| [Finding](#finding) | [v29 kernels](../../claims/Yin_C_G0917_v29.md#commutator) | Maximal function and kernel powers in the v95 application. |
| [Finding](#finding) | [v34 angular coverage](../../claims/Yin_C_G0917_v34.md#statement) | Signed lists and uniform bound (2) for a common power at the specified thresholds. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Every premise of (4), including the smaller scales, rectangle changes and uniform bound before choosing a multiple. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier sign, binomial columns and quadratic summability in the interpolations. |
| [Finding](#finding) | [C0345 v479](../../claims/Yin_C_G0345_v479.md#gaps) | Only the real sparse zero bound by induction and Rolle. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise congruence (3) before reversal with full powers. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Exterior power trace proof of the companion matrix congruence at two. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuations and integrality at the other primes. |
| [Finding](#finding) | [v97 linear comparison](../../claims/Yin_C_G0917_v97.md#statement) | Complex coefficients, integral Taylor prefix and support-only conclusion as comparison. |
| [Finding](#finding) | [v98 earlier scope](../../claims/Yin_C_G0917_v98.md#statement) | Extreme coefficient condition, degrees, log moment and two-variable height in (1), for comparison only. |
| [Finding](#finding) | [v98 product](../../claims/Yin_C_G0917_v98.md#product) | Derivative product as mathematical provenance only. |
| [Finding](#finding) | [v98 pointwise selection](../../claims/Yin_C_G0917_v98.md#energy) | Local minimum and earlier second-moment method as comparison only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithm and total one-variable measure. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with zeros on the circle, signs and multiplicity. |
| [Finding](#finding) | [ABR01 disk](../literature/ABR01/readme.md#selected-poisson-attribution) | Kernel, unit mass and continuous harmonic reproduction in dimension two. |
| [Finding](#finding) | [ABR01 Green formulas](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.1)–(1.2), normal convention and regularity on the excised domain. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Disk counts with multiplicity under the strict boundary inequality. |
| [Finding](#finding) | [Sha23 removability](../../literature/pdf/Sha23.pdf#page=78) | Theorem 7.36 applied after clearing growth on the cover. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Actual-degree root-product convention, distinguished from the two fixed slots. |
| [Finding](#finding) | [AF14 positive zeros](../../literature/pdf/AF14--arxiv-v2.pdf#page=2) | Necessary direction of Proposition 1 as attribution for the elementary bound. |
| [Finding](#finding) | [Hun74 factorization](../../literature/pdf/Hun74.pdf#page=189) | III.6.12–14 for integer polynomial factors and rational coprimality. |
| [Finding](#finding) | [MP10 congruence](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) on the integral companion matrix at adjacent powers of two. |
