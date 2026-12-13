---
author: Yin
---

# Independent review of the volume bound for two relations of equal degree

<a id="finding"></a>
## Finding on C926 v21

At 2026-12-13T04:54 UTC I completed this independent mathematical review for Yin of [C926 v21](../../claims/Yin_C_G0926_v21.md#statement), lines 1–368, SHA-256 `F7319FD0BD3FF4BF7C3EDCF1EF8103D68DB5FB6592E1F85F3C43593FF14EC91A`.
I was a separate Codex reviewer with no role in development or repair.
I received the fixed candidate and the review assignment without proposer discussion or defense.
I formed my findings from the proof, its necessary inputs and the cited passages before consulting earlier project review conclusions.
I then compared the applicable findings and checked additional source identifications and constants.

**I recommend a proved assessment of (1) and (2) at the stated scope.**
I found no mathematical gap in the full argument, including when all comparisons at half the degree are singular.
The proof gives the stronger coefficient \(1/4\) in rank one and \(1/8\) in rank two with equal minimum degrees.
Every rank-two displacement of a coefficient trace isometry has equal minimum degrees.
For the specific powered lift the result is uniform in the allowed metrics and in the dyadic power as \(3a\mu\to0^+\).
The source checks below supply additional classical attributions.
This finding makes no adoption or Task decision.

### Orders, graph and comparison

The two irreducibles are separable and coprime, so the union has exactly \(N=2d\) points.
The characteristic polynomials of the multiplications in the power bases are \(P,Q\), so an invertible intertwiner is impossible.
The nonzero constant terms give \(\prod_{x\in Z}|x|=|P(0)Q(0)|\ge1\) and monicity gives \(M=\sum_x\log^+|x|\).
These checks include nonunit generators and \(M=0\) in (1).
Normality here means commutation with the Euclidean adjoint.
Invertibility on the integer lattice is unnecessary for the multiplications.

The graph has full domain since \(A\) is integral.
Complexifying the real metrics takes a real orthonormal basis to a Hermitian orthonormal basis, and normality allows a further unitary change to eigenvectors.
A conjugate pair contributes two real dimensions, counted once each.
The change from each power basis has determinant modulus one by covolume one.
Thus the transformed columns of \(W=\binom{I}{A}\) have Gram determinant \(V^2\), with no domain index or additional factor from complex roots.

The divided difference has degree below \(h\) in each variable.
Clearing its denominator and using the commuting left and right multiplications gives (3) in consecutive blocks of two, even when \(K\) or an outside matrix is singular.
For (4) the Schur complement of \(f(X)\) in the two graph blocks, multiplied on the right by \(f(X)\), is
\[
  \big(g(Y)A-f(Y)Af(X)^{-1}g(X)\big)f(X)=-D_A(f,g).
\]
Thus the full determinant is \((-1)^d\det D_A\).
A perturbation of the constant coefficient of \(f\) excludes only finitely many values and extends this identity to singular \(f(X)\).
In the eigenbasis expansion, every row supplies one evaluation.
After taking the pointwise maxima, the sum of products of complementary minor moduli is at most the sum of their squares by Cauchy–Schwarz and complementation.
Cauchy–Binet gives \(V^2\) for this last sum.

In either rank a basis of the integral image of \(\Delta/q_0\) gives integral factors of full intermediate rank.
Every nonzero rational vector is cyclic for \(Y\) and for \(X^t\), since a nonzero polynomial of degree below \(d\) is invertible there by irreducibility.
Hence in rank one the two outside determinants at \(h=d\) are nonzero integers.
The determinant lower bound is \(q_0^d|\det K|\).

For \(f\) of degree \(h\) with simple roots \(\xi_i\), double evaluation gives the diagonal \(f'(\xi_i)g(\xi_i)\).
Removing the two Vandermonde determinants leaves \(|\operatorname{lc}(f)|^h\prod_i|g(\xi_i)|\) in modulus.
The grouped Sylvester columns give the same answer by using the first \(h\) monomials and the \(h\) shifts of \(f\) as basis, then taking multiplication by \(g\) modulo \(f\).
Density with the degree bound held fixed proves \(|\det K|=R_h(f,g)\) also for repeated roots, common zeros, zero polynomials and degree loss.
If both degrees drop the last Sylvester row and last Bézout row vanish.
This checks the extension of [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) beyond its coprime hypotheses.
Only positive resultants enter the rank-one logarithms.

### First relations and the two kernels

Any other full factorization has \(U'=UT,\ V'_0=T^{-1}V_0\) for some \(T\in\mathrm{GL}_2(\mathbb Q)\) by equality of the column spaces and injectivity of \(U\).
The relations transform by \(T^{-1}\) and \(T^t\), respectively, preserving their degrees.
At length \(j\) the rank deficit from \(2j\) is the nullity of the coefficient map for polynomials of degree below \(j\).
There is no constant relation, and length \(d/2+1\) forces dependence.
The first deficits therefore give degrees between one and \(d/2\), with the shift by one in line 78.

For a coefficient trace isometry let \(S\) be the matrix on the domain and \(Y'=A^{-1}YA\).
Multiplication is self-adjoint by commutativity inside each bilinear trace, and the isometry transports this property to \(Y'\).
Writing \(D'=Y'-X\), one has
\[
 \operatorname{im}((D')^t)=\operatorname{im}V_0^t
 =S\operatorname{im}D',\qquad (X^t)^iS=SX^i,
\]
because \(D'=q_0 A^{-1}UV_0\) and \((D')^t=SD'S^{-1}\).
Starting with \(\operatorname{im}D'\), enlarging a span by its \(X\)-image or its \(Y'\)-image gives the same next span since their difference lands in the initial space.
Transport by \(A\) and \(S\) proves equality of the two rank sequences, hence of the first degrees.
Positivity of \(S\) plays no role.

Let the common minimum be \(b\), so \(h=d-b\ge d/2\) and \(e=h-b=2h-d\).
A common nonconstant component divisor of a minimum relation would be invertible at the corresponding operator since \(b<d\), contradicting minimality after division.
In particular the two components cannot vanish together even over \(\mathbb C\).
Each row of \(U\) in a \(Y\)-eigenbasis is nonzero by cyclicity, as is each column of \(V_0\) in coordinates diagonalizing \(X\).
At \(y\) the row annihilates both \(u(y)\) and the value there of any first-side relation \(w\) of degree below \(h\).
Thus \(\det[u,w]\) vanishes on the \(d\) roots of \(Q\) and has degree at most \(b+h-1=d-1\).
It vanishes identically.
A polynomial combination of the coprime components equal to one shows the proportionality multiplier is polynomial.
Its degree is below \(h-b\).
The converse shifts are relations by multiplying the relation equation by powers of \(Y\).
Applying the same argument to \(X^t,V_0^t\) proves both equalities in (5), including over \(\mathbb C\) by scalar extension.
Each shift list is independent and both ranks are \(2h-e=d\).
When \(e=0\) there are no shifts, and uniqueness of the chosen minimum relations is unnecessary.

In the two eigenbases the annihilating row and column have the indicated perpendicular coordinates with ordinary transpose.
Their product is a nonzero row factor times a nonzero column factor times \(v(x)^t u(y)\).
If \(J_0(z)=v(z)^tu(z)\) vanished identically, division by \(y-x\) would give a polynomial of \(y\)-degree at most \(b-1\).
Since \(x\ne y\) across the two spectra, the displacement equation would express \(A\), up to invertible diagonal factors, through the \(b\) evaluation columns \(1,y,\ldots,y^{b-1}\).
This contradicts invertibility and justifies primitive normalization, including when the actual degree is below \(2b\).

### The integer in (6)

For \(I\) a set of \(d\) columns listed in increasing order, the signed minors \((-1)^{\sum I}\det (U_h)_{:,I}\) are proportional to \(\det R_{I^c,:}\) with a single nonzero rational factor up to a fixed orientation.
Contracting the independent row covectors into the coordinate volume multivector gives these coordinates and is annihilated by every row, so it spans the top exterior power of the kernel.
The corresponding statement for \(V_h^t\) uses \(L\).
For every prime the joint coefficient content one leaves a nonzero vector polynomial on reduction.
Its first \(e\) shifts cannot become dependent, since a nonzero component times a scalar polynomial is zero only for the zero multiplier and \(b+e-1=h-1\) prevents truncation.
This works even if the leading coefficient vanishes on reduction.
Each list of maximal kernel minors thus has gcd one, forcing the two rational factors to be integers.
For empty kernels they are the outside determinants up to sign.

Put \(D=K\otimes I_2\).
In the double minor expansion Jacobi's sign is \((-1)^{\sum I+\sum J'}\) for \(D_{I,J'}\), with inverse rows \((J')^c\) and columns \(I^c\).
The sign cancels the varying outside signs.
This identity also holds for a singular selected subblock by continuity on invertible \(D\).
The remaining sum gives \(\det D\,\det(L^tD^{-1}R)\) by Cauchy–Binet.
Here \(\det D=(\det K)^2\) and the entry for shifts \(i,j\) contracts \(v_\ell^tu_k\) against \(s_{i+j+\ell+k}\), using at most \(s_{2h-2}\).
Thus \(|c|\) is the absolute product of the two integers times \(\operatorname{cont}(J_0)^e\), independent of the moments and at least one.
Equation (6) requires invertible \(K\) with Hankel inverse and allows a zero complementary determinant.
No inverse of that determinant or of a singular half-degree block is taken.

### The sample used in both ranks

I checked [v19, (6)](../../claims/Yin_C_G0926_v19.md#sample) with \(N=2rn\), \(\rho=\exp(-1/N)\) and \(r=1,2\).
For a group of reflected diameter \(\delta\), the variance of the sampled power is at most \(\rho^{2j}\min(4,j^2\delta^2)\) by comparison to any fixed group member.
The independent centered terms have zero cross expectations and \(\mathbb E c_j=\rho^j b_j/(2r)\).
For \(\delta>0\), after weighting by \(\rho^{-j}/j\), summing through \(1/\delta\) costs at most one, the remaining terms through \(N\) cost at most \(4(1+\log^+(N\delta))\), and the remaining exponential tail costs at most \(4/\exp(1)\).
A group of diameter zero has zero variance.
Angular spans total at most \(2\pi\), and the radial deficits sum to at most \(\sum_x|\log|x||\le2B\) by the product condition.
This includes ties and coincident reflections.
Nonnegative summation in expectation and concavity of \(\log(1+N\delta)\) therefore give a single realization with
\[
 \sum_{j\ge1}\frac{|c_j-\rho^j b_j/(2r)|^2}{j}
 \le \sum_{j\ge1}\frac{\rho^{-j}|c_j-\rho^j b_j/(2r)|^2}{j}
 \le n T_r(B),\qquad T_r(B)=7+4\log(1+2r(2\pi+2B)).
\]

For rank one use \(r=1,n=d\).
The monic sampled polynomial \(B_0\) and its conjugate reversal \(A_0\) have resultant modulus \(\prod_{w,w'}|1-\bar w'w|=\exp(-S_c)>0\) by evaluation with multiplicities and the absolute log series.
On the closed disk \(|B_0|\le|A_0|\), and reversal outside gives the maximum \(a_x^d|A_0(u_x)|\) everywhere.
Damping to \(\rho u_x\) adds at most \(d/2\) in the sum of logarithms, since \(|1-\rho z|^2\ge\rho|1-z|^2\) for \(|z|\le1\).
The log series and completion of the square in [v19, (7)](../../claims/Yin_C_G0926_v19.md#polynomials) now give
\[
 2\log V\ge d\log q_0+E/4-d\big(B+1/2+T_1(B)\big).
\]
This uses a specific pair and needs no maximizer.

### The phase and the two different reversals

In rank two use \(r=2,n=d/2\).
Padding by \(h-n\) zeros preserves the positive power sums and \(A_0\), and makes \(B_0\) monic of degree \(h\) with \(|B_0|=|A_0|\) on the circle.
All disk parameters are strictly interior.
First reverse the **columns of the complement**.
Its entry linear in \(t\) then has integrand \(z^{i-j+e-h}J\phi=z^{i-j}|J|\) against \(\sigma\), since \(e-h=-b\).
The coefficient of \(t^e\) is the determinant of these linear entries up to a reversal sign.
The reversed coefficient is the determinant of the transpose of a positive Gram matrix for weight \(|J|/|A_0|^2\).

The mean log weight is \(m(J)\), since \(A_0(0)=1\) and \(A_0\) is zero-free in the closed disk.
Factoring off any power of \(z\) first handles zeros at the origin in Jensen's formula.
Circle zeros give integrable logarithms.
For a monic residual \(p\) the squared norm is at least \(\exp(m(J)+2m(p))\ge\exp(m(J))\) by the logarithmic mean inequality.
Multiplying over the \(e\) residuals gives at least \(\exp(e\,m(J))\ge1\) because the nonzero integer polynomial \(J\) has leading modulus at least one.
The leading coefficient has modulus at most \(2^e\) times the maximum modulus on \(|t|=1/2\), so some complex \(t\) on that circle gives complementary modulus at least \(2^{-e}\).
This concerns only the polynomial in the moments, before inversion.
For \(e=0\) the determinant is one for every \(t\).

Next reverse the **rows of \(H_t\)**.
The exponent becomes \(j-i\), so \(q_*^* M_t p_*=\int\bar q p(1+t\phi)\,d\sigma\).
The perturbation has modulus at most \(|t|\|q\|_\sigma\|p\|_\sigma\), and the real part on \(p=q\) is at least \((1-|t|)\|p\|_\sigma^2\).
Substitution of \(M_0^{-1/2}\) on both sides bounds the normalized perturbation in operator norm by \(|t|\), putting the singular values of \(M_0^{-1/2}M_t M_0^{-1/2}\) in \([1-|t|,1+|t|]\).
Thus every \(H_t\) for \(|t|\le1/2\) is invertible, with determinant modulus at most \((3/2)^h\det M_0\).
Only the positive unperturbed Gram matrix needs a positive square root.

For [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) the calculation at size \(h\) uses arbitrary disk parameters.
The kernels \(1/(1-\bar w_jz)\) have Gram entries \(1/(1-w_i\bar w_j)\).
For distinct nonzero parameters the Cauchy determinant has squared Vandermonde numerator and denominator \(\prod_{i,j}(1-w_i\bar w_j)\).
The numerator cancels the squared determinant of the change to the monomials divided by \(A_0\), as seen by evaluating the reversed complementary products at the conjugate parameters.
Continuity inside the open polydisk covers repetitions and zeros even though the kernel basis may degenerate.
The absolutely convergent log series gives \(\det M_0=\exp S_c\), proving (8) with coefficient one on \(S_c\).
No real reciprocal hypothesis on the sample enters this calculation.

### Inverse and norm estimates

Use zero-based indices for (9).
The moment functional is complex linear, \(H^t=H\), and \(s_{2h-1}\) is the one extra datum beyond \(H\).
Multiplying the length-\(h\) coefficient columns of \(g\) and \(f-z^h\) by \(H\) gives \(e_{h-1}\) and \(-(s_h,\ldots,s_{2h-1})^t\), respectively.
Restoring the monic term gives \(\Lambda(z^i g)=\mathbf1_{i=h-1}\) and \(\Lambda(z^i f)=0\) for \(0\le i<h\).
In particular \(g\ne0\) and \(f\) is monic of degree \(h\).
For \(k=\ell(z)^tH^{-1}\ell(w)\), reproduction through degree \(h-1\) implies that \((z-w)k\) is annihilated by the first \(h-1\) moment rows.
These rows are independent already on the first \(h\) coefficients.
In degree at most \(h\) the nullspace has dimension two with basis \(f,g\).
Transpose symmetry gives the leading coefficient \(g(w)\).
Evaluation at \(z=w\) gives the other coefficient \(-f(w)\) off the finite zero set of \(g\), hence everywhere as a polynomial identity.
This proves \(K=H^{-1}\) with the stated sign.
At \(h=1\) the constraints are empty, \(g=1/s_0\), \(f=z-s_1/s_0\), and the same formula holds.
A common zero of \(f,g\) would give a nonzero left null vector \(\ell(z)^t\) of \(K\) by specialization in the divided difference.

Setting \(i=h-1-j\) in the moment equations and combining with conjugated test coefficients gives zero for \(f\) and \(\overline{p(0)}\) for \(g\).
The test \(p=f-B_0\) is admissible by cancellation of the monic terms.
The real part estimate on \(|f|^2\) holds pointwise even in degree \(h\).
The cross term costs at most \((1+|t|)\|B_0\|_\sigma\|f\|_\sigma\) with \(\|B_0\|_\sigma=1\).
For \(p=g\), analyticity gives \(|g(0)|\le\|g/A_0\|_2=\|g\|_\sigma\).
Division gives respectively \((1+|t|)/(1-|t|)\le3\) and \(1/(1-|t|)\le2\).
No Hermitian symmetry of either perturbed matrix was used.
Substituting (8) into (6) costs \(2S_c+2h\log(3/2)\) and the complement costs at most \(e\log2\), proving (11).

### Root cost and uniform constants

For each closed-disk zero \(\beta\), the upper bound \(|x-\beta|\le|1-\bar\beta x|\) in the disk is exact on its boundary.
An exterior zero instead contributes \(|\beta||1-x/\beta|\).
Replacing \(x\) by \(\rho x\) in these majorants costs at most \(1/(2N)\) per factor by the damping inequality.
The damped logarithms are the Poisson integrals of the boundary logarithms, with the leading constant retained.
For a boundary zero the radial log series converges in \(L^2\) by square summability of \(1/j\), with the pointwise limit away from that zero.
This justifies integration against the bounded kernel at \(\rho u_x\).
For \(|x|>1\) the degree-\(h\) conjugate reversal at \(1/\bar x\) has modulus \(|p(x)|/|x|^h\), even if \(\deg p<h\).
This proves (12), including \(-\infty\) at a zero of one polynomial.

Put \(x_E=E/N\).
For the average Poisson density \(D\), the positive and negative Fourier modes give \(\|D\|_2^2=1+2L_{2/N}/N^2\), with \(L_t\) as in [v18, (2)](../../claims/Yin_C_G0926_v18.md#scales).
For \(0<t\le s\) each summand of \(N^2+2L_t\) divided by its counterpart at \(s\) is largest at angle zero.
Indeed the angle-dependent factor in the ratio is \((\cosh(s+v)-w)/(\cosh(t+v)-w)\), increasing in \(w=\cos\theta\), where \(v=-\log|u_xu_y|\).
Concavity of the hyperbolic tangent bounds that maximum by \((s+v)/(t+v)\le s/t\).
Taking \(s=4/N\) gives \(L_s\le NE/(2\exp(1))\) by maximizing \(j\exp(-2j/N)\).
Hence \(\|D\|_2^2\le2+2x_E/\exp(1)\).
The same comparison gives \(L_t\le2N(1+x_E)/t\) below \(s\).
Integration of \(-E_t'=L_t\) below \(2/N\) is justified by locally uniform absolute convergence.

The common boundary majorant can be taken before maximizing the two Poisson bounds.
Its first part sums to \(-\sum_{j\ge1}\Re(\rho^j b_j\bar c_j)/j\) by analytic expansion.
The second costs at most \(N\log(1+5\|D\|_2)\) by Jensen against the probability \(D\,d\nu\), then Cauchy–Schwarz and (10).
The remaining costs are \(hM+h/2\).
Using (4) and (11) leaves
\[
 \sum_{j\ge1}\frac{\Re(\rho^j b_j\bar c_j)-2|c_j|^2}{j}
 =E/8-2\sum_{j\ge1}\frac{|c_j-\rho^j b_j/4|^2}{j}
 \ge E/8-d T_2(B).
\]
Here \(\rho^{2j}=\exp(-2j/N)\) and \(2n=d\).
Since \(h,e\le d\), one admissible error subtracted in (1) for either rank is
\[
 d\big(C_B+\log(1+x_E)\big),\qquad
 C_B=B+1/2+T_2(B)+2\log(3/2)+\log 2+2\log(1+5\sqrt2).
\]
In particular there is no dependence on relation heights, conditioning of the metrics, \(q_0\) or any root separation.

### The powered trace graph and the square test

Use the [v7 hypotheses](../../claims/Yin_C_G0926_v7.md#powers).
The reciprocal nontorsion unit has full degree at every positive power.
Here \(a=2^j\) with \(j\ge1\), and the polynomials \(P,Q\) in v21 are \(Q,R\) in v10, for exponents \(a,2a\) respectively.
Inversion pairs the conjugates without fixed points, giving even degree and constant terms one for both powered minima.
Their measures \(a\mu,2a\mu\) are different and positive, so their spectra are disjoint.
For powering by a prime \(p\), the universal signed elementary symmetric functions have the form \(c_i^p+pH_i(c)\) in monic coefficient coordinates with \(H_i\) integral by reduction in the symmetric polynomial ring.
This fixes integral inputs modulo \(p\), and a difference divisible by \(p^s\), \(s\ge1\), gains one digit by binomial expansion.
The first congruence and \(j\) gains at two give \(P\equiv Q\bmod 2a\), including repeated residue roots.

Write \(\eta=\sqrt{Q^\star/P^\star}\) for the lift series to distinguish it from the comparison degree \(h\).
By interpolation the coefficient trace on the first order is the coefficient of degree \(d-1\) of the product modulo \(P\).
Equivalently it is the coefficient of \(z^{-1}\) in the product divided by \(P\), giving the reversed formula in [v10, (6)](../../claims/Yin_C_G0926_v10.md#trace).
Its integral matrix has ones on the anti-diagonal and zeros before it, hence is unimodular.
The analogous formula for \(Q\) and \(\eta^2/Q^\star=1/P^\star\) prove the isometry because truncation modulo \(t^d\) preserves the required coefficient.
For \(\eta=1+a v\) the recursion is \(v+(a/2)v^2=(Q^\star-P^\star)/(2aP^\star)\).
The right side is integral and \(v(0)=0\), so every coefficient is integral also at \(a=2\).
Consequently \(C\) is unit triangular and \(C\equiv I\bmod a\).
The companions agree modulo \(2a\), giving \(q_0=a\) for the full graph.
The intersection in (2) uses the prescribed power-basis congruence modulo \(q=2a\).
Its index in \(G_C\) is \(2^{d-k}\) since the kernel condition is \(v\widehat x=0\bmod(2,t^d)\), where \(k\) is the order of \(v\bmod2\) capped at \(d\).
The factor \(1+(a/2)v\) is a unit, so this is precisely [v10's index](../../claims/Yin_C_G0926_v10.md#bounds).
The log volume increases by \((d-k)\log2\), possibly zero.

For \(0\le i<d-1\), the displacement on \(z^i\) is the constant \(-\eta_{i+1}\) with \(\eta_i=[t^i]\eta\).
The last column is \([P(z)\eta(1/z)]_+-Q(z)-\eta_d\) by monic reduction in the two orders.
In fact the rank here is exactly two.
The first difference of \(Q^\star,P^\star\) occurs at some \(1\le l\le d-1\), since they are distinct and have the same endpoints.
Then \(\eta_l\ne0\) is the first nonconstant coefficient, and \(P(z)\eta(1/z)=Q(z)/\eta(1/z)\) gives the last column leading term \(-\eta_l z^{d-l}\).
This verifies the rank bound and explains why both first relations apply.

At \(n=d/2\), \(b=n\) gives two invertible outside blocks and \(z^n,1\) gives the reversal in the middle.
If \(b<n\), both blocks are singular and every comparison of that degree bound vanishes.
More generally, at length \(k<h\) the first block has rank at most \(2k-\max(0,k-b)<d\) from the shifts alone.
Thus \(h\) is exactly the first possible degree bound for a nonsingular comparison by (11).

I checked the identification with [v13, (2)](../../claims/Yin_C_G0926_v13.md#square) directly.
In \(D_C(z^n,1)\) the first \(n\) inputs give only the reversed low block \((-\eta_{i+j+1})\).
On the high inputs, passing to the quotient of \(z^n p\) by \(P\) is unit triangular.
Taking the first \(n\) negative coefficients after division of the output by \(Q\) gives reversed high coordinates by another unit triangular map.
The discarded negative tail divided by \(Q\) starts at order \(z^{-d-1}\), so the second block has entries \([t^{i+j+1}]\eta(t)^{-1}\).
In multiplication modulo \(t^{2n}\) the inverse lower left block is \(-T^{-1}KT^{-1}\) for the original lower left block \(K\) and common unit triangular diagonal block \(T\).
Reversing columns gives \(\Delta_n(1/\eta)=(-1)^n\Delta_n(\eta)\), even for singular blocks.
Hence the monomial determinant modulus is \(|\Delta_n(1/\eta)|^2\).
For this trace lift the square is nonzero exactly when \(b=n\).
The proof covers \(b<n\) without any assumption about later indices, theta criteria or valuation formulas.

### Energy on the union and the normalized conclusion

I checked [v18, (1)](../../claims/Yin_C_G0926_v18.md#statement) for the full union at depth \(2/N=1/d\).
Its vectors are \(v_i=(\exp(-tj/2)b_{ij}/\sqrt j)_{j\ge1}\) with both orbits summed before taking squares.
Reflection commutes with powering.
For disjoint powered lists the disk distance identity on the same side, equality across the circle and damping give
\[
 \Re\langle v_i,v_l\rangle
 \le N(i+l)M+tN^2/2-\log|\operatorname{Res}(F_{[i]},F_{[l]})|,
 \qquad F=PQ.
\]
There are \(N^2\) ordered pairs.
For distinct odd primes \(p,l\) the exponent sets divided by \(a\) are \(\{1,2\},\{p,2p\},\{l,2l\}\).
Full degrees and different measures give internal separability and pairwise disjointness.
Applying the first coefficient digit to the entire \(F\) gives \(p^N\) as a divisor of the nonzero base-to-\(p\) resultant by evaluating \((F_{[p]}-F)/p\) at all roots.
The distinct-prime resultant has modulus at least one.
For the norm of \(v_p\), factor \(1-z^p\) over rotations at depth \(t/p\).
The nonidentity rotations give diagonal distance product \(p^N\) by the unit norms.
The off-diagonal product is the squared absolute Vandermonde quotient, at least one by the nonzero integral determinant of the residues of \(z^{pj}\) modulo the monic \(F\) for \(0\le j<N\).
This works for the reducible union.
The radial and damping costs are \(2N(p-1)M\) and \((p-1)tN^2/(2p)\), respectively, proving the upper bound in v18 (5) with gain \(-N\log p\).

For an explicit check I also verified the constants of [R1642](Yin_R_G1642_v1.md#finding).
Write \(L=\log(1/M)\ge48,\ Y_*=M^{-2/3}L,\ \tau=M^{1/3}L,\ t=\tau/N,\ A_*=1+x_E\).
The [elementary prime count](../../claims/Yin_C_G0219_v9.md#selection) gives \(x/(2\log x)\le\pi(x)\le7x/\log x\) for \(x\ge64\).
Indeed each prime contributes at most \(2m\) to \(\binom{2m}{m}\) for \(m=\lfloor x/2\rfloor\), so \(\pi(x)\log x\ge(x-2)\log2-\log(x+1)\ge x/2\).
Dyadic summation of the bound \(4^m\) for the prime product on \((m,2m]\) gives \(\sum_{p\le x}\log p\le4x\log2\), and splitting at \(\sqrt{x}\) gives the upper count.
There are therefore \(K_*\ge9 M^{-2/3}\) primes in \((Y_*,64Y_*]\), since \(\log(64Y_*)\le2\log Y_*\) and \(\log Y_*\le L\).
For these primes \(pM\le64\tau,\ \log p\ge2L/3,\ p/\tau\le64/M\) and \(129\tau\le L/6\).
The integrated depth bound \(E_s/N\le A_*-1+2A_*\log^+(2/(Ns))\) at \(t,t/p\) gives at most \(A_*L,3A_*L\), respectively.
The rotation and mixed estimates then give norm squares at most \(NA_*L,4NA_*L\) for \(v_1,v_p\), \(\Re\langle v_1,v_p\rangle\le -NL/2\) and \(\Re\langle v_p,v_l\rangle\le129N\tau\) for distinct primes.
The mean of the \(v_p\) has norm squared at most \(N(4A_*L/K_*+129\tau)\).
Cauchy–Schwarz against \(v_1\) gives \(1/4\le4s^2/9+129s\) for \(s=A_*M^{1/3}\), hence \(s\ge1/520\) and \(x_E\ge M^{-1/3}/1040\).

Taking \(B=1\) and \(q_0=a\) now gives
\[
 \frac1d\log\frac{V}{q^{d/2}}
 \ge \frac{x_E}{8}-\frac{C_1+\log(1+x_E)+\log2}{2}.
\]
Here \(C_1<32\) and \(x_E\ge\exp(16)/1040>1024\), so the right side is at least \(x_E/16\) by monotonicity of \(x/8-\log(1+x)\) in this range.
Thus \(M^{-1/3}/16640\) is one valid lower bound in (2) for \(0<M\le\exp(-48)\), including on intersection.
These constants verify uniformity and carry no optimality claim.

### Checks at the scope boundaries

As an exact check of the singular branch, take \(P=z^4+2,\ Q=z^4+4z^3+4z^2+2\), both Eisenstein at two.
Here \(\eta=1+2t\bmod t^4\), so the triangular isometry acts by \(A p=[(1+2/z)p]_+\).
Put \(w=z^3+2z^2\) and use coordinate vectors indexed from zero.
Directly \(\Delta=2[1,w]\,[-e_0,-e_3]^t\) in polynomial coordinates.
The relations \(u=(2,z+2)^t,\ v=(z,2)^t\) follow from \(Yw=-2w-2\) and \(X^te_0=-2e_3\).
Thus \(b=1,\ h=3,\ e=2,\ J_0=4(1+z)\).
At \(q_0=2\) both outside matrices have a unit maximal minor, using \(1,z,z^2,w\) on the first side and the four coordinate rows up to signs on the second.
For \(z^3,1\), the inverse is the reversal and the primitive complement is \(\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\).
The predicted modulus is \(2^4\cdot4^2=256\).
Direct integer multiplication and determinant expansion give zero at degree two and \(256\) at degree three.
This tests the content power in (6) on general orders only.
The example lies outside the powered-unit specialization.

For the unequal-degree limitation take \(P=z^4+2z^2+2,\ Q=z^4+2\), again Eisenstein at two, and \(A=I+e_0e_3^t\).
The displacement columns are \(0,0,-1,z+2z^2\).
The column space and its \(Y\)-image span dimension four, while the transposed row space is spanned by \(e_2,e_3\) with \(X^te_3=e_2\).
The minima are two and one, so a common full-rank length with both kernels as in (5) is unavailable.
This checks the limitation of the proof and gives no disproof of the estimate outside its scope.
Equality of the degrees itself does not characterize trace isometries.
For \(P=z^2+2,\ Q=z^2+3,\ A=\operatorname{diag}(1,-1)\) the displacement has rank two and both degrees are one, but \(A\) negates the common anti-diagonal trace form.

### Source completeness and prior evidence

I checked the following original passages at their actual uses.

* [Beckermann and Townsend, BT17, arXiv:1609.09494v1, pp. 4–5, proof of Theorem 2.1, (2.1)](https://arxiv.org/pdf/1609.09494#page=4) expand the comparison for monomials of degrees \(s\ge t\) with exponents \(t+j,s-1-j\) for \(0\le j<s-t\).
  Their \(A,B,X,M,N^*\) correspond here to \(Y,X,A,q_0U,V_0\).
  This is attribution for the algebraic rank expansion only.
* [Heinig and Rost, HR08, Chemnitz 2008-09](https://www.tu-chemnitz.de/mathematik/preprint/2008/PREPRINT_09.php), [pp. 6, 11–12](../../literature/pdf/HR08.pdf#page=11) use increasing powers, ordinary transpose, the same divided difference and the transpose of the grouped Sylvester matrix.
  [Proposition 3.3, pp. 23–24](../../literature/pdf/HR08.pdf#page=23) has cancelling triangular determinants up to sign when the first degree is full.
  [Theorem 6.2, (6.3), pp. 37–38](../../literature/pdf/HR08.pdf#page=37) uses the transposed multiplication companion for a monic polynomial, giving the same determinant modulus.
  In [§4.1, (4.1)–(4.5), pp. 24–25](../../literature/pdf/HR08.pdf#page=24) their \(s_i\) is our \(s_{i-1}\).
  Their canonical \(u,v\) are the coefficient columns of \(g,f\) padded to \(h+1\), so their two normalization rows give \(F[u\ v]=I_2\) with their arbitrary \(s_{2h}\) equal to our last moment.
  Theorem 4.2 uses \(\operatorname{Bez}_H(v,u)/\det(F[u\ v])\), exactly the order \(f,g\) and scalar one.
  I checked the definition, construction and inverse formula, and the statement of [Corollary 7.20, p. 46](../../literature/pdf/HR08.pdf#page=46).
  The converse and any positivity hypothesis are unnecessary.
* [Conrad, Con26g, Theorem 3.7, pp. 6–7](../../literature/pdf/Con26g--author.pdf#page=6) gives the interpolation calculation for the power-order trace dual, with no maximal-order assumption.
  [Bapat and Sivasubramanian, BS11, author version, Theorem 1 (1), p. 3](https://www.isid.ac.in/~rbb/identities.pdf#page=3) gives the transposed complement and sign in (6) for nonvacuous submatrices.
  The full and empty cases follow directly.
  [Knill, Kni14, arXiv:1306.0062v3, p. 1, (1)](https://arxiv.org/pdf/1306.0062#page=1) gives the maximal-minor identity with \(\bar W,W\), since the source uses transpose.
* [Krattenthaler, Kra99, arXiv:math/9902004v3, p. 6, (2.7)](https://arxiv.org/pdf/math/9902004#page=6) gives the Cauchy determinant used in the covariance calculation by taking \(X_i=1/w_i,\ Y_j=-\bar w_j\) and dividing row \(i\) by \(w_i\).
  I accept this identity at statement scope with the extension by continuity checked above.
  I did not re-audit its original proof.
* Lines 221–226 and 325–329 use classical circle estimates.
  I checked [Hayman, Hay59, §1.2, printed pp. 1–4, PDF pp. 5–8](../../literature/pdf/Hay59--tifr17.pdf#page=5), including the proof and centered corollary (1.2), with the [electronic display qualification](../literature/Hay59/Yin_U001.md#hay59-u001).
  I accept the real log modulus formula with its treatment of boundary zeros for the polynomial means here.
  The finite lower bound in line 221 also matches [Simon, Sim05b, arXiv:math/0402110v1, Proposition 4.2 (4.2)–(4.3), p. 12](https://arxiv.org/pdf/math/0402110#page=12) with the [size convention on pp. 1–2](https://arxiv.org/pdf/math/0402110#page=1).
  For \(e>0\) take his index \(e-1\) and weight \(|J|/|A_0|^2\), whose logarithm and density are integrable.
  This supplies attribution for the local finite proof without a strong Szegő limit.
* For the comparisons in R1642 I checked [Matveev, Mat96, Lemma 2 and its use, pp. 416–417](../../literature/pdf/Mat96.pdf#page=2) for the single-orbit divisibility and [Kedlaya, Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) for the qualitative prime count at modulus one and error exponent two.
  Neither supplies the product argument or the explicit constants used here.

After checking the premises I compared [R1587](Yin_R_G1587_v1.md#finding) and [R1620](Yin_R_G1620_v1.md#finding) on powers, metrics and the integral trace lift, [R1627](Yin_R_G1627_v1.md#finding) on polynomial comparisons and the square, and [R1327](Yin_R_G1327_v1.md#finding) and [R1349](Yin_R_G1349_v1.md#finding) on covariance and resultant conventions.
I also compared [R562 v1967](Yin_R_G0562_v1967.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R1125](Yin_R_G1125_v1.md#finding) and [R1457](Yin_R_G1457_v1.md#finding) on the coefficient, rotation and prime-count steps.
The relevant estimates agree with [R1642](Yin_R_G1642_v1.md#finding) and [R1643](Yin_R_G1643_v1.md#finding), and the grouping-one check in [R1644](Yin_R_G1644_v1.md#finding) is consistent.
The mathematical texts through lines 186 of v18 and 266 of v19 still have the respective SHA-256 values recorded in R1642 and R1643 after their decisions were appended.
The [energy decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) and [sampling decision](../../claims/Yin_C_G0926_v19.md#decision-identity-volume) cover the inputs here without relying on v21.
The integer restriction on v13 (10) is immaterial here.

I found no unresolved source premise at the inspected scope.
The determinant identities and classical comparisons were checked at statement and application scope except where I describe a proof check.
The added locators above supplement the candidate's attribution, particularly for the finite Toeplitz lower bound and Jensen's formula.
I did not audit unrelated parts of the cited works, assess priority, verify development history or perform proof-assistant verification.
The graph estimates leave the [whole-lattice affinity question](../../claims/Yin_C_G0926_v7.md#threshold) and the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract) unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v21](../../claims/Yin_C_G0926_v21.md#statement) | Whole fixed text through line 368, both rank hypotheses, metric and arithmetic domains, (1)–(12), consequences and limits. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0926_v21.md#relations) | Integral factorizations, transposed row action, degree conventions and invariance. |
| [Finding](#finding) | [Trace graph](../../claims/Yin_C_G0926_v21.md#trace) | Full proof of (2), admissible powers and metrics, rank, modulus, index and uniform growth without a square hypothesis. |
| [Finding](#finding) | [Equality of degrees](../../claims/Yin_C_G0926_v21.md#equal) | Transport of the bilinear pairing, iterated spans and first deficits. |
| [Finding](#finding) | [Polynomial comparison](../../claims/Yin_C_G0926_v21.md#comparison) | Rectangular expansion, singular cases, graph minors, resultant and stronger rank-one bound. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G0926_v21.md#kernels) | Degree range, coprimality, exact shift bases, ranks and nonzero diagonal polynomial. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0926_v21.md#complement) | Orientation, integral factors at every prime, content, empty case and all indices in (6). |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0926_v21.md#phase) | Padding, complex parameter, column reversal, Gram lower bound and extraction before inversion. |
| [Finding](#finding) | [Complex weight](../../claims/Yin_C_G0926_v21.md#accretive) | Row reversal, relative singular values, covariance determinant and (8). |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0926_v21.md#canonical) | Full convention in (9), moment equations, polynomial identity, norm tests and losses in (10)–(11). |
| [Finding](#finding) | [Root estimates](../../claims/Yin_C_G0926_v21.md#poisson) | Both sides of the circle, boundary zeros, Fourier normalization, damping, common majorant and all constants in (1). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v21.md#limits) | Exact square criterion, singular comparison, unequal degrees and limits of the implication. |
| [Finding](#finding) | [C926 v7](../../claims/Yin_C_G0926_v7.md#powers) | Degree preservation, powered minima, total measures and residue identification. |
| [Finding](#finding) | [C926 v10](../../claims/Yin_C_G0926_v10.md#statement) | Reciprocal unit assumptions and dyadic parameters, with the two polynomials renamed. |
| [Finding](#finding) | [Metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Power orders, bilinear trace and covolume-one normal metrics on real spaces. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0926_v10.md#lift) | Reversed unit series, truncation and the prescribed congruence lattice. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0926_v10.md#volumes) | Domain and graph volume for an integral isomorphism in the orthogonal sum. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0926_v10.md#bounds) | Trace compatibility, congruence and the capped order in (2) only. |
| [Finding](#finding) | [Coefficient form](../../claims/Yin_C_G0926_v10.md#trace) | Equation (6), nondegeneracy, self-adjointness, real and complex volumes. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0926_v10.md#congruence) | Equation (8), unimodularity, dyadic endpoint and exact intersection index. |
| [Finding](#finding) | [Minor identities](../../claims/Yin_C_G0926_v10.md#minimization) | Jacobi and Gram calculations only, including signs, transpose and empty cases. |
| [Finding](#finding) | [C926 v13](../../claims/Yin_C_G0926_v13.md#comparison) | Fixed degree bound, comparison and absolute Sylvester convention. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v13.md#bezout) | Cleared identity (3), reversal and padded resultant for all pairs. |
| [Finding](#finding) | [Two blocks](../../claims/Yin_C_G0926_v13.md#triangular) | Monic division, low and high coordinates and determinant at half degree. |
| [Finding](#finding) | [Square test](../../claims/Yin_C_G0926_v13.md#square) | Reciprocal germ and the two Hankel blocks, including vanishing, without theta or valuation consequences. |
| [Finding](#finding) | [Graph comparison](../../claims/Yin_C_G0926_v13.md#gain) | Complex supremum and graph determinant expansion, including singular input blocks. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selected support for (1) on the union and (2) for arbitrary lists. |
| [Finding](#finding) | [Energy estimate](../../claims/Yin_C_G0926_v18.md#statement) | Uniform growth on the full union for every prescribed starting power. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0926_v18.md#energy) | All nodes, diagonal, total logarithmic measure, moments and depth. |
| [Finding](#finding) | [Depths](../../claims/Yin_C_G0926_v18.md#scales) | Positive kernel comparison, derivative, integration and density norm. |
| [Finding](#finding) | [Mixed distances](../../claims/Yin_C_G0926_v18.md#distances) | Equation (3) for the full union with ordered pairs and damping. |
| [Finding](#finding) | [Rotation sum](../../claims/Yin_C_G0926_v18.md#rotations) | Equation (5) with the integral Vandermonde quotient for the product of minima. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0926_v18.md#primes) | Both resultants, disjointness, averaging and absolute constants. |
| [Finding](#finding) | [C926 v19 decision](../../claims/Yin_C_G0926_v19.md#decision-identity-volume) | Selected proof of the polynomial comparison and sampling estimates only. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0926_v19.md#statement) | Equation (1) for grouping one and domain checks at both group sizes. |
| [Finding](#finding) | [Sampling error](../../claims/Yin_C_G0926_v19.md#sample) | Equation (6) at grouping one and two, including ties, repeated reflections and uniform constants. |
| [Finding](#finding) | [Sampled pair](../../claims/Yin_C_G0926_v19.md#polynomials) | Evaluation with multiplicities, disk and exterior maxima, damping and rank-one completion of the square. |
| [Finding](#finding) | [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) | Size equal to the padded list length, arbitrary complex disk parameters, repetitions and zeros. |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) | Divided difference and unweighted determinant with the full leading coefficient factor. |
| [Finding](#finding) | [C917 v79](../../claims/Yin_C_G0917_v79.md#resultant) | Basis change and multiplication determinant only, extended by continuity above. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the dyadic powers and for the first digit of the entire product. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal powering polynomials and gain of one digit with repeated residues. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Elementary prime count in the first paragraph only. |
| [Finding](#finding) | [C909 v2](../../claims/Yin_C_G0909_v2.md#rotation) | Single-orbit product as provenance for the directly checked extension in v18. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen and Poisson formulas at the polynomial scope, with boundary zeros and the center qualification. |
