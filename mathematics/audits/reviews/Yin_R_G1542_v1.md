---
author: Yin
---

# Independent whole-proof review of delayed growth and a decrease under doubling

<a id="finding"></a>
## Finding on C0858 v17

At 2026-12-12T22:08 UTC I completed this mathematical review for Yin of [C0858 v17](../../claims/Yin_C_G0858_v17.md#statement), lines 1–304, SHA-256 `7FAC1E3B04743EDBEAF5E1C9FCCB8B2F4EE8EB111CADA26E73CB37AE3631E3B8`.
I was the independent reviewing agent, outside development and repair, with the fixed text and requested tests, without proposer discussion, defense or a prior verdict on this candidate.
I examined the statements, proofs, source evidence and necessary dependency arguments and formed my findings before comparing the earlier project findings on those inputs.

**I recommend a proved assessment of the whole statement at its specified scopes.**
I found no blocking mathematical gap or unresolved source premise.
In particular (16) holds simultaneously up to each fixed multiple of \(n\) for the real family and for the even complex indices.
The odd complex indices have different behavior.
Both obstructions occur on actual reciprocal integer minima with all power degrees preserved.
This finding makes no adoption and gives no Task completion verdict.

I checked the interfaces of [C0858 v16](../../claims/Yin_C_G0858_v16.md#interfaces) and [C0855 v9](../../claims/Yin_C_G0855_v9.md#variation) directly, without assuming assessments of either candidate.
The respective SHA-256 values of the texts inspected were `78114A2CCA4759DE12F3934B13EF43E5ACB2CE5158CA7403D6AAC8988CA058C9` and `5CC43EE64ED6D23FA4E0484A6DB937B2303E4A2DBA570D211DF52DC9C7D279F1`.
I verified that the subsequent v9 qualification on (10) and appended decision left lines 1–283, including all the mathematical inputs used here, byte-for-byte unchanged.
The bindings below concern their indicated portions only.
Throughout, \(n\ge9\) tends to infinity through \(n\equiv1\bmod8\), and exponents are positive integers.
The notation \(h_e\) always uses the class \(Z_e=[(0,-1)-(0,1)]\) on the Jacobian of the smooth projective model of \(y^2=P_{2e}P_{4e}\), with the single symmetric theta divisor specified below.
Changing \(e\) changes that input.

### The two minima and all their powers

The first power of three at least \(n^4\) is less than \(3n^4\), and its successor lies outside the half-open interval.
With \(9\le n<m\) all terms in (7) have the indicated distinct positions, including constant and leading coefficients one.
The coefficients \(a,b,2\) are even, so reduction gives the quotient of \(z^{3m}-1\) by \(z^m-1\).
Both are separable in characteristic two.
For \(m=3^s\) the remaining orders are exactly \(3^{s+1}\).
An exponent giving one modulo three is even.
In \(4^u-1\) the prime-to-three part of \(u\) preserves the initial valuation one by the geometric sum, and every cubing adds one since \(x^2+x+1\equiv3\bmod9\) for \(x\equiv1\bmod3\).
Thus the squaring orbit has size \(2m\), exhausting the reduction.
Monicity rules out a proper factorization over the rationals.

Dividing by \(z^m\) gives the displayed trace expression, with \(2T_{m-n}\) from the added pair.
At the \(m-1\) descending nodes including both endpoints the \(b\)-term alternates with magnitude \(8\) or \(16\).
The remaining absolute sum is at most \(7\) or \(15\), respectively.
Each open interval therefore gives a trace root lifting to two distinct circle roots.
Only four places remain in degree \(2m\).

The quadratics \(z^2-4\) and \((z-2)^2+4\) give the centers \(\pm2\) and \(2\pm2i\), with \(r=2,\sqrt8\) respectively and \(H=\log r\).
In the expansion of \(z^{2-2m}P(z)\), the largest exponent among the five tail terms is \(2-m\).
Fixed disjoint neighborhoods of the four possible centers can be chosen with moduli bounded below by \(1+\eta\) for a fixed \(\eta>0\).
The tail is exponentially small in \(m\), hence negligible even against \(r^{-2n}\).
On the comparison circles \((z/\beta)^{2-n}=1+O_K(nr^{-n})\).
Since \(|A'(\beta)|=4\), \(K=5\) gives \(4K>2r^2\) in both cases.
Rouché's theorem counts one zero with multiplicity in each of the two relevant disks.
Reciprocity produces the two different interior partners, exhausting the degree.
Conjugation fixes the real disks and interchanges the complex ones.
Substituting the displacement \(O(r^{-n})\) into the perturbation gives
\[
 A'(\beta)(\alpha-\beta)=-2\beta^{2-n}+O(nr^{-2n}),
\]
including the quadratic Taylor term.
Dividing by \(\beta A'(\beta)\) gives exactly (8).
Only the two exterior moduli contribute to the total logarithm, so \(\mu\to2H\) and \(\rho\to H\).

For the real roots the relative coefficient \(2\beta/A'(\beta)\) is one.
Odd \(n\) gives \(\lambda_--\lambda_+=4\,2^{-n}+O(n4^{-n})>0\) eventually.
For \(\beta=2+2i\), \(-(1-i)e^{-i\pi/4}=i\sqrt2\) gives the positive angular change in the text, with the same error after taking the local logarithm.
Thus \(\xi=\alpha/\bar\alpha\) has chord distance \((2\sqrt2+o(1))r^{-n}\) from \(i\).
If it had order \(q\), the compositum degree would give \(\sqrt{q/2}\le\varphi(q)\le d^2\).
The first inequality follows prime power by prime power, losing at most \(1/\sqrt2\) on the factor \(2^1\).
Distinct rational turns with denominators \(q,4\) have circular distance at least \(1/(4q)\), hence chord distance at least \(1/q\ge1/(2d^4)\).
This contradicts exponential closeness since \(d<6n^4\).
In either family transitivity moves one member of any collision to the selected exterior root.
The other member must be distinct and of the same modulus, impossible by uniqueness in the real case and the quotient test in the complex case.
The exclusion is independent of the exponent, giving \(d\) distinct conjugates of every power for the same sufficiently large \(n\).

### The determinant comparison at the powered input

Inversion permutes the conjugates and the reciprocal pairs have product one.
Consequently \(P_j\) is monic integral with constant term one and is the full minimum, with total logarithm \(j\mu\).
Two different positive indices cannot share a root since equality of the minima would equate their measures.
All later powers of \(P_e\) retain degree.
For this subsection fix \(P_e\), use \(A_e=P_{2e}\), \(B_e=P_{4e}\), \(S=A_e B_e\), \(N=2d\), \(D_* = |\operatorname{disc} S|\), and denote the matrix index by \(h\) to distinguish it from the power of three.
Here \(S\) is squarefree with unit endpoints and total logarithmic measure \(6e\mu\).
In \(z=1/x\) the reversed product has exactly the labels \(\alpha^{2e},\alpha^{4e}\).
The ratio \(A_e(1/z)/B_e(1/z)\) has simple orders \(+1,-1\) and no extra order at zero or infinity.
Its square root takes the plus sign at infinity.
In particular \(F_e\) has four distinct exterior labels.

**Square window and theta multiplicity.**
For \(f=\sqrt{A_e/B_e}=\sum a_i x^i\), \(f(0)=1\), the doubling operation \(U(x)U(-x)\) in \(x^2\) fixes integer coefficients modulo two and raises a congruence modulo two to one modulo four by the diagonal squares and even cross terms.
Hence \(A_e\equiv B_e\bmod4\).
The ratio is \(1+4V\) with \(V\in x\mathbb Z[[x]]\), and its binomial square root is integral since at two the \(j\)-th scaled binomial coefficient has valuation \(j-v_2(j!)\) and odd primes allow recursion.
Simple branch orders exclude rationality over every characteristic-zero coefficient field in use.
The nonzero indices of \(\Delta_h=\det(a_{i+j+1})_{0\le i,j<h}\) are unbounded.
Indeed a nonsingular leading block of size \(k\), starting with zero size, determines a monic degree \(k\) polynomial orthogonal to lower powers for the moments \(a_{i+1}\).
The first subsequent nonvanishing pairing with \(X^j\) gives a nonsingular extension to size \(j+1\) by the antidiagonal block of successive shifts of that polynomial.
Failure to extend gives a recurrence.

Write \(Q_\pm=(0,\pm1)\), \(H_\infty=\infty_++\infty_-\), \(D_B\) for the ramification divisor over \(B_e=0\), \(L=Q_--Q_+\), and \(g=d-1\).
In characteristic zero and over the good bases at \(p\nmid 2D_*\), the two charts with \(y\) and \(x^{-d}y\) give a smooth proper curve with geometrically integral fibres over the base, finite flat of degree two over the projective line.
At a branch point the derivative of the branch polynomial is a unit.
The direct images of \(\mathcal O\) and \(\mathcal O(D_B)\) are \(\mathcal O\oplus\mathcal O(-d)\) and \(\mathcal O^{\oplus2}\), respectively.
The latter uses \(1,y/B_e\), with \(y/B_e=A_e/y\) near \(D_B\), also over all good residue thickenings.
These give the genus and the absence of sections of \(L_0=\mathcal O(D_B-H_\infty)\).
The divisors of \(B_e,x,dx/y\) are respectively \(2D_B-dH_\infty,\ Q_++Q_--H_\infty,\ (d-2)H_\infty\) in characteristic zero.
Thus \(L_0^{\otimes 2}\) is canonical and duality makes the reduced divisor \(\Theta_0=\{W:h^0(L_0+W)>0\}\) symmetric.
It is an irreducible ample theta divisor avoiding zero.

The first \(2h\) jets of \(U+fV\) at \(Q_+\) with both degrees below \(h\) have determinant \((-1)^{h(h-1)/2}\Delta_h\) by expansion in the \(U\) columns and reversal.
Their kernel consists of sections of \(L_0+hZ_e\), using \((h-1)H_\infty+D_B-2hQ_+\) and the divisor of \(x\).
Thus the nonzero indices are exactly the multiples off theta.
The same kernel identification works at each good depth since \(2B_ef\) is a unit at zero.
Reducing the kernel modulo \(p^s\) to depth one counts Smith exponents at least \(s\).
Summing these dimensions therefore recovers the valuation also from the fixed restriction map for the pointed Picard family twisted by \((g+1)Q_+\).
Indeed restriction recovers those same kernel sections compatibly with reduction.
For this twist and the later twist by \(kH_\infty\), \(k=d\), the source degree exceeds \(2g-2\), giving equal source and target ranks by Riemann–Roch.
In the two affine charts the overlap difference map has finite cokernel by bounding the leftover Laurent powers.
Its fibre cokernels vanish and hence so does the cokernel by Nakayama.
The flat overlap module gives base change for the kernel, finite by the bounded highest powers of the opposite chart generators.
This justifies restriction over nonreduced bases as well.

The determinant cuts the reduced divisor once.
For \(P_0\in D_B\) the sections of \(E=D_B-P_0\) are spanned by \(1\), since \(y/B_e\) has a pole at \(P_0\).
The section has simple zeros at \(E\).
Moving a point of \(E\) to first order in the family \(E-U\) prevents lifting its one-dimensional kernel, forcing a simple determinant zero by reduction to a single scalar.
This tests both twists.
There is no vertical component at good primes by nonvanishing at the origin on the integral special fibre.

**Height and local terms.**
The good relative Jacobian is an abelian scheme with connected special fibre and is the Néron model.
A common duplication function with value one at zero sets every local height there to zero.
Hence the intersection constant is zero on the good fibre, giving \(\lambda_p(hZ_e)=v_p(\Delta_h)\) for good \(p\) whenever \(\Delta_h\ne0\).
For \(hZ_e\) off theta the global sum has real weight one and finite weights \(\log p\) with \(-\log|p|_p=1\).
Its value is \(h^2h_e\).
At **each fixed place** the local term is \(o_{P_e,v}(h^2)\).
For torsion the off-divisor orbit is finite.
Otherwise the multiples are distinct and the ample-divisor approximation theorem bounds the local term above by an arbitrarily small multiple of the ample height apart from finitely many points.
Effectivity gives the lower bound by compactness and the local equation.
This uses de Jong–Müller Theorem 4.1 on the multiples themselves and permits \(Z_e\in\Theta_0\).
Consequently the logarithm of the good part divided by \(h^2\) tends to \(h_e\) through all nonzero indices.

**The same exterior vector at every place.**
With \(f=y/B_e\) on the curve and \(D'=D_B+(k-1)H_\infty\), use the \(2k\)-dimensional spaces
\[
 V_h=H^0(D'+hL)
 =\{x^{-h}(U+fV):\deg U,\deg V<h+k,\ U+fV=0\bmod x^{2h}\text{ at }Q_+\}.
\]
The representation follows by multiplying by \(x^h\).
Riemann–Roch gives full row rank, also leaving dimension \(2k-1\) for the adjacent intersection.
Contracting the raw wedge by the \(2h\) rows produces \(\Omega_h\) with complementary minor \(\pm\Delta_h\) on the last \(k\) coefficients in each polynomial.
The adjacent contractions by \(\ell_{h+1}^-\) and \(\ell_h^+\), reading the leading allowed coefficients at \(Q_-\) and \(Q_+\), differ by a factor of \(\pm2\).
Indeed the two constant rows on the larger side have determinant \(-2\), and division by \(x\) leaves the smaller rows and the extra plus evaluation.
No division by a square minor occurs.

At any fixed prime, rigidifying the universal bundle at \(\infty_+\) kills the base twist of translation by \(Z_e\).
At \(Q_\pm\) the generators of \(\mathcal O(L)\) are \(x^{\pm1}\).
In clopen algebraic frames on the compact local group the two translation valuations are locally constant, with a common translation neighborhood preserving them everywhere by compactness.
Differences of multiples yield a positive period, hence accumulated scalars of valuations \(h\bar u_\pm+O(1)\) with rational averages.
The adjacent kernel identification is the identity in the meromorphic realization since \(L-Q_-=-Q_+\).
Transporting the contractions gives the increment \(h(\bar u_+-\bar u_-)+O(1)\) for the determinant-frame valuation, including the bounded cost of \(2\).
Restriction at \(kH_\infty\) has the simple theta divisor checked above.
Its local determinant valuation differs from \(\lambda_p\) by a bounded amount because subtraction of the local principal divisor leaves support off the compact chart piece.
The translation cost on those jets is \(O(h+1)\) by bounded isomorphisms per step, and the two triangular jet blocks together cost only the fixed determinant \(\pm2^k\).
At each index with \(\Delta_h\ne0\) this gives
\[
 v_p(\Delta_h)=\gamma_p h^2+\lambda_p(hZ_e)+O_{P_e,p}(h+1),
 \qquad \gamma_p=(\bar u_+-\bar u_-)/2 ,
\]
so the nonzero-index limit after division by \(h^2\) exists and is nonnegative by integrality.

**Size at a fixed prime.**
I checked the passage from C0858 v4 through v5 to v11, including \(p=2\).
Write \(D_p=v_p(D_*)\).
In the scaled Gauss calculation let \(t_i\) be the largest distance valuation from branch \(i\) to another and \(\delta_i\) the sum at \(i\).
All roots are units, so \(t_i\le\delta_i\) and \(\sum_i\delta_i=D_p\).
For a primitive relation on the first \(j+1\) columns of the shifted matrix with \(h+N-1\) rows, \(0\le j<h\), reverse its coefficients to get \(V\) and truncate \(fV\) through \(j\) to get \(U\).
Both have Gauss valuation zero.
At precision \(s\) the defect \(W=fV-U\) vanishes modulo \(p^s\) through degree \(h+N-1+j\).
Using \(2Sf'=(A_e'B_e-A_eB_e')f\) makes
\[
 2S(U'V-UV')-(A_e'B_e-A_eB_e')UV
\]
divisible by \(p^s\) since its degree is at most \(2j+N-1<h+N-1+j\).
It is nonzero.
After division by \(SUV\) its local Laurent residue on a slightly smaller disk than the nearest separation is \(2a-c_i\) for an integer \(a\) and \(c_i\in\{1,-1\}\), hence odd and of absolute value at most \(4j+1\).
The geometric expansions apply off finitely many factor radii.
The residue costs at most \(\log_p(4j+1)\), and its inverse-power valuation cancels the center factor of \(S\).

For the matrix with diagonal \(t_i\) and off-diagonal distance valuations the simplex minimum is at most \(2D_p/N^2\) by uniform weights.
Its potential is constant at that minimum on the minimizing support by mass transfer.
For each integral factor root choose the support center maximizing its distance valuation truncated at \(t_i\).
The ultrametric inequality bounds every other truncated valuation by the corresponding entry of this center's row.
Nonintegral roots give zero increment.
Thus the two polynomial costs together average at most \(4jD_p/N^2\).
Taking the radius limit gives
\[
 s\le\max_i\delta_i+4jD_p/N^2+\log_p(4j+1).
\]
Intersecting the first \(j+1\) input coordinates with the last \(h-j\) Smith directions and scaling to a primitive vector bounds the \((j+1)\)-st Smith valuation by this expression.
Summation bounds the rectangular content valuation above by \(2D_p h(h-1)/N^2+O_{P_e,p}(h\log(2h))\).

The leading square requires the extra rank argument.
For the least shifted rational ranks \(r_s\) modulo \(p^s\), both content and square valuations dominate \(\sum_s(h-r_s)_+\) by the Smith generator counts.
Indeed a reduced integral rational approximation has integral numerator and constant-one denominator after normalization, since a denominator zero in the open unit disk would cancel.
Shift rank equals minimal recurrence length, and lifting a monic recurrence and initial values gives the converse modulo \(p^s\).
At finite \(h=r_s\) the first \(h\) shifts generate the shift module and the first \(h\) entries detect its elements, also at all smaller depths.
The generator number at depth \(t\le s\) is \(r_t\) by reduction modulo the module's own \(p\)-multiple and lifting through the nilpotent ideal.
Thus the square attains the sum at \(h=r_s\).
If all ranks are finite they are unbounded by nonrationality, and the piecewise linear sum divided by \(h^2\) attains each intervening minimum at an endpoint.
If the first infinite rank is at depth one, the field criterion gives unbounded unit minors.
At first infinite depth \(s>1\), use the degree \(r_{s-1}\) annihilator \(Q\) and shifted moment sequence \(a=(a_1,a_2,\ldots)\).
Then \(p^{1-s}Q(\mathrm{shift})^2 a\) is nonrecurrent modulo \(p\), since a recurrence would give an annihilator at depth \(s\).
In the basis extended by shifts of \(Q\), the two cross blocks have depth \(s-1\) or greater and the first inverse loses at most \(s-2\).
The Schur correction thus vanishes modulo \(p^s\), also for an empty initial block.
Arbitrarily large nonsingular residual blocks give only linear valuation growth along a subsequence.
This verifies equality of the two lower limits for the square and the rank sum in every case.
Zero minors have infinite valuation, so the existing nonzero-index limit yields \(\gamma_p\le2D_p/N^2\).

**Complex size and the minimum over cuts.**
I checked the sign and coefficient of C0858 v10 independently.
In \(z=1/x\) the monic numerator of degree \(g\) times \(dz/(z^dy)\) gives residues \(-1,+1\) at \(Q_+,Q_-\).
The \(g\) lower monomials cancel the real periods since their real period map is injective by constancy of a compact harmonic primitive and both real dimensions are \(2g\).
The extra loops have purely imaginary periods.
The odd real primitive \(G_X\) vanishes at the branch points, with positive domain connected by exclusion of a positive maximum on a component missing \(Q_+\).
Its positive sheet projects bijectively off the projected zero set \(K_0\), giving the holomorphic germ there.
The projected absolute value is continuous subharmonic, harmonic off \(K_0\), with expansion \(\log|z|+c+o(1)\).
The Riesz measure of mass one thus has log-distance potential \(|G_X|-c\), by the mean slope at infinity and harmonic subtraction.
This gives log capacity at least \(-c\) by Vandermonde expectation.
For the reverse inequality, subtract that measure from the average of circles of radius \(\epsilon\) at maximizing nodes.
Nonpositive log-distance energy of the difference bounds the average's energy in this sign by \(-c+2\sup_{\operatorname{dist}(z,K_0)\le\epsilon}|G_X|\).
Cross terms dominate log center distances by circular means, and the diagonal contribution for \(l\) nodes is \(\log(\epsilon)/l\).
Taking \(l\to\infty\) before \(\epsilon\downarrow0\) gives equality.

For the sup norm with factor \(\exp(hG_X)\) the adjacent kernel norms are uniformly comparable by the maximum principle in the two pole charts after removing the monomials.
In the order \(Q_+,Q_-\) the dual evaluation sizes are comparable to \(\exp(-hc),\exp(hc)\), respectively.
The values at the poles give the upper bounds.
For the lower bounds a determinant-maximizing unit basis controls every coefficient by the norm.
Local holomorphic representatives with the varying harmonic factors absorbed and the fixed metric uniformly comparable on smaller charts have a converging subsequence there, taking all countably many overlap phases to limits.
The coefficient bound keeps \(2k\) independent sections.
The zero count \(g-1+2k\) persists by the argument principle.
Common vanishing at a marked point would give \(2k\) independent meromorphic ratios in degree \(g-2+2k\), of dimension \(2k-1\) by Riemann–Roch.
These ratios are rational on the curve by descent of the invariant part and of the anti-invariant part divided by \(y\).
The contraction bounds by the dual norm and by \(1/(2k)\) times that norm follow by extension of forms and expansion along a norm-minimizing preimage of one.
Consequently the log wedge increments are \(-(2h+1)c+O_{P_e}(1)\), summing to \(-ch^2+O_{P_e}(h+1)\).
The two infinity jets have bounded normalized forms by Cauchy estimates and determinant change of modulus \(2^k\), since the extra factors have opposite log moduli.
Along returns of the phases to one, available by widely separated differences in the compact product, the limiting basis has invertible jets since \(D'-kH_\infty=D_B-H_\infty\) has no sections.
The basis wedge norm lies between one and \((2k)!\).
This proves the matching limsup for the square itself.

For any admissible cut, C0858 v6 with two singleton series \(1,f\), denominator two and the first \(2h\) rows gives the same shifted square up to sign.
The contour extracts \(a_{i+j+1}\) with \(z^{i+j}dz/(2\pi i)\).
Antisymmetrization gives a squared Vandermonde divided by \(h!\), hence coefficient one after division by \(h^2\).
The polygonal contours outside the filling and decreasing continuity give the bound by log capacity even for disconnected cuts, excluding zero capacity.
This proves minimality at \(K_0\).

Only the finitely many primes dividing \(2D_*\) remain after the good part.
Their limits pass through this finite sum at fixed \(P_e\), while vanishing minors have log absolute value \(-\infty\).
Thus the complex limsup equals the full nonzero-index limit and
\[
 0\le C_e-h_e=\sum_{p\mid2D_*}\gamma_p\log p
 \le\frac{2\log D_*}{N^2}
 \le\frac{\log(2d)+12e\mu}{d}.
\]
The last step squares the Vandermonde bound \(N^{N/2}\exp((N-1)6e\mu)\).
No convergence rate in the curve or growing prime set is required.

### Adjoining the disk and using Green energy

Here \(D\) denotes the closed unit disk, \(\lambda\) its normalized boundary length, and ordinary energy uses \(\log(1/|z-w|)\).
I checked the following arguments for the general compact sets to which v17 applies them.

* Filling preserves capacity by maximizing the Vandermonde in one coordinate at a time on bounded complementary domains.
  The same reasoning applies to polygonal boundaries, also after adjoining \(D\) since the old holes stay outside the new unbounded domain.
  Closed dyadic grid squares meeting a compact set give nested outer approximations shrinking to it.
  At each tuple size maximizing tuples have a subsequence converging into the limiting compact set.
  Taking the infimum of the finite diameters gives continuity from above.
  The filled finite polygonal components containing branches each contain at least two, since an isolating outer loop in the unbounded complement reverses the square root around a single simple branch.
  One may take the outer boundary of a sufficiently small thickening, using positive separation of finitely many components.
  Joining within the filling gives paths to other branches without increasing capacity.
  Projection onto an endpoint line covers the interval, and lifting its arcsine law cannot increase energy because distances only increase.
  The interval energy \(\log(4/\text{length})\) follows from the cosine substitution and the zero circle mean of \(\log|1-e^{i\theta}|\).
  Hence for **any** chosen branch with nearest distance \(s_*\) the capacity is at least \(s_*/4\), passing to the decreasing limit.
  The disk of radius \(\exp(4e\rho)\) gives the upper bound in v16 (13).
  Maximal modulus is needed only for the specific separation test in v13.

* For a compactum carrying a finite-energy probability, energy minimization gives \(V=-\log\operatorname{cap}\) by Vandermonde expectation and capped kernels on maximizing configurations, with diagonal cost tending to zero at fixed cap.
  Variation against finite-energy probabilities on the compact set gives mutual energy at least \(V\), so the equilibrium potential equals \(V\) almost surely for the equilibrium law and is at most \(V\) on its support by lower semicontinuity.
  For exterior approaches, comparison to a nearest support point costs at most \(\log 2\) times the nearby mass plus a term tending to zero away from the contact point.
  Finite energy excludes atoms, so the maximum principle extends the upper bound everywhere.
  Thus mutual energy is exactly \(V\) for finite-energy probabilities carried there.
  For a compactly supported signed mass-one trial \(\chi\) with positive part carried there and absolutely integrable logarithm against the product of its variations, the mutual energy is at least \(V\) even if the negative part is elsewhere.
  Subtracting the equilibrium and using nonnegative zero-mass energy gives \(I(\chi)\ge V\).
  The logarithmic sign follows directly from the Gaussian integral in C0855 v7 by positive monomial squares after factoring the individual Gaussians.
  Truncations are dominated by the absolute logarithm.

* For a compact \(H'\supset D\) write \(l=\log\operatorname{cap}H'\), \(\omega\) for its equilibrium and \(\sigma\) for the exterior restriction.
  Area tests and the super-mean inequality give constant potential \(-l\) inside the disk.
  The circle mean relative to the center excludes interior mass and \(M(\sigma)=\int\log|w|\,d\sigma(w)=l\).
  Vanishing inverse moments from the constant potential give \(\omega|_D+\beta\sigma=\lambda\) by trigonometric density, with \(\beta_w\) the Poisson law at \(1/\bar w\).
  Direct Poisson integration gives \(U^{\delta_w-\beta_w}=G(\cdot,w)-\log|w|\), extending \(G\) by zero on the disk.
  Thus \(I(\sigma-\beta\sigma)=I(\omega-\lambda)=l=I_G(\sigma)\).
  Absolute logarithmic integrability follows from \(\sigma\le\omega,\ \beta\sigma\le\lambda\) and finite self and mutual energies.
  This justifies the calculation also for exterior support accumulating at the circle.

For \(H'=K'\cup D\) and a finite-energy probability \(\nu\) on \(K'\), testing the signed inequality on \(K'\) with \(\nu+\omega-\lambda=\nu+\sigma-\beta\sigma\) gives
\[
 l-\log\operatorname{cap}K'\le I(\nu)+2\int\log^+|z|\,d\nu .
\]
Use the filled graph construction and the average of local path lifts at **all** \(N\) roots of the reversed product.
For nearest distances \(\delta_i'\), the lift radii are \(\min(1,\delta_i')/(8N)\).
Each directed nearest-neighbor graph has indegree at most six by angles at least \(\pi/3\).
Maximum undirected degree seven gives at most thirteen greedy matching colors with multiplicity at most two.
Dividing one Vandermonde row difference per short matched edge by its root difference costs at most \(N^{N/2+\#\text{edges}}\exp(2(N-1)u)\) for the resulting determinant, where \(u=6e\mu\).
The original absolute determinant is at least one by the integer discriminant.
Thus the sum of positive inverse-distance logs is at most \(26N\log N+52Nu\).
The diagonal arcsine costs add \(\log(32N)/N\) beyond that sum divided by \(N^2\).
Ordered cross terms start at \(-\log D_*/N^2\le0\) and cost at most \(1/(2N)\) more by the relative displacement \(1/(4N)\).
Twice the positive log moment costs at most \(2u/N+1/(4N)\).
The resulting inequality passes to arbitrary admissible compacta in multiplicative form.
For sets containing the disk the inside labels have common index about zero, so parity of all \(N\) labels is exactly the corrected exterior condition.
Taking infima and adding the height error yields
\[
 0\le L_e-C_e\le
 \frac{\log(64d)+26\log(2d)+324e\mu+3/4}{2d},\qquad
 0\le C_e-h_e\le L_e-h_e\le
 \frac{\log(64d)+28\log(2d)+348e\mu+3/4}{2d}.
\]
Thus (17) is valid uniformly for every \(e\ge1\) since \(2n^4\le d<6n^4\) and \(\mu\) stays bounded.
Neither the small-measure premise of v16 (1)–(2) nor a bound on \(e\mu\) is used.

For C0855 v9 (5), \(G(z,w)=\log|(z\bar w-1)/(z-w)|\ge0\) outside \(D\) by the squared-modulus difference \((|z|^2-1)(|w|^2-1)\).
A finite positive exterior measure \(\tau\) of finite Green energy restricted away from \(D\) has finite ordinary energy and bounded swept density.
The signed trial \(\lambda+\tau-\beta\tau\) has mass one and energy \(I_G(\tau)-2M(\tau)\), regardless of the exterior mass.
The signed inequality gives the upper bound on the supremum.
Removing the cutoff uses monotone convergence separately for both nonnegative integrands, and infinite Green energy cannot improve the value.
The exterior equilibrium restriction above attains \(2l-l=l\).
This verifies both directions, including the normalization of the linear term.

### The two pairs and the transition

Fix \(B>0\) and let \(1\le e\le Bn\), with even \(e\) required in the complex case.
Put \(p=je\) and \(x_j=jeH\) for \(j=2,4\), and let \(\ell_j\) be the distance within pair \(j\).
The power expansion after factoring out \(\beta^p\) has error \(O_B((pn+p^2)r^{-2n})\) because \(pr^{-n}=o(1)\) uniformly.
For the real pair the leading difference is \(2p\exp(x_j)2^{-n}\) with relative error \(O_B(n2^{-n})\).
For the complex pair \(p\pi/4\in\pi\mathbb Z\), so the absolute sine is \(\sqrt2\,p r^{-n}(1+o_B(1))\).
Both give (18).
The small quantity is the **relative** diameter, even if an absolute length grows.
The smaller radius is at least \(4-o(1)\) and the larger-to-smaller ratio at least \(4-o(1)\).

Joining each pair gives equal winding along each segment, so adjoining both segments to \(D\) is admissible.
For a filled competitor all labels lie in it.
A missing circle about a chosen label of radius in \((0,\ell_j/4]\) would lie in the unbounded domain with index one at just that label and zero about the disk.
The relative bounds ensure disjoint neighborhoods avoiding the disk and all other labels.
Thus the distance map from each compact neighborhood intersection covers \([0,\ell_j/4]\).
Lifting atomic approximations and taking a weak subsequential limit gives the desired probability by continuity of the map.
Its energy is at most \(\log(16/\ell_j)\) by the reverse triangle inequality.

On either piece the log radius differs from \(x_j\) by \(O_B(er^{-n})\).
Across pieces the denominator has size comparable to \(\exp(x_4)\), the numerator to \(\exp(x_2+x_4)\).
Within one piece the latter is comparable to \(\exp(2x_j)\).
Subtracting \(\log\ell_j=x_j+\log e-nH+O_B(1)\) gives the lower kernel bound on a segment, diagonal included, and the lifted upper energy bound with the additional constant \(\log16\).
These are the required opposite directions in (19).

In particular the mixed contribution to the energy is \(2x_2u_2u_4+O_B(u_2u_4)\).
With \(x,M,Q\) as in v17, every segment measure gives at most \(Q+D(u)\) and each filled competitor allows at least \(Q-D(u)\) for every nonnegative pair of masses.
Here the linear error is \(O_B(er^{-n}\|u\|)\) and the quadratic one \(O_B(\log(2e)\|u\|^2)\).
The residual matrix after subtracting \(nH I\) has form \(x_2(u_2+u_4)^2+(x_4-x_2)u_4^2\).
Thus the upper expression, whenever nonnegative, forces \(\|u\|\ll_B e/n\) after absorbing \(C_B\log(2Bn)\) into \(nH/2\) for large \(n\).
Zero mass is available.
Writing \(t=e/n\), I obtain
\[
 \frac{\det M}{(nH)^2}=(1+2t)(1+4t)-4t^2=1+6t+4t^2,\qquad
 M^{-1}x=\frac{t(2,4+4t)^{\mathsf T}}{1+6t+4t^2}.
\]
Completing the square gives the maximum at this positive vector of norm \(O_B(e/n)\).
Using it on each competitor and taking the segment upper bound gives
\[
 L_e=x^{\mathsf T}M^{-1}x+O_B(e^2\log(2e)/n^2)
 =\frac{He^2}{n}\frac{20+16t}{1+6t+4t^2}
   +O_B(e^2\log(2e)/n^2).
\]
The linear error is absorbed since \(nr^{-n}\to0\).
The error in (17) divided by this error scale is \(O((1+\log(2n))/n^2)\) for \(e\ge1\).
This proves (16) with a single threshold for the specified exponents.
The fraction equals \(20+O(t)\) at zero and is positive and bounded away from zero on \([0,B]\).
Thus (9) holds with absolute error \(O_e(n^{-2})\) for each fixed allowed index, and \(h_e\asymp_B e^2/n\) throughout the indicated ranges.
In the real family \(h_{ke}/h_e\to k^2\) for fixed \(k,e\).
If \(e/n\to t\in[0,\infty)\), then \(h_e/e\to Ht(20+16t)/(1+6t+4t^2)\) in this family, including zero at \(t=0\).

### Large real powers, odd complex powers and the strict obstructions

For real roots the largest branch is \(z_*=\lambda_-^{4e}\).
The other fourth-power branch is relatively separated by at least \(1-\lambda_+/\lambda_-\gg2^{-n}\), since raising a ratio in \((0,1)\) to \(4e\) only decreases it.
All other branches have modulus at most \(\lambda_-^{2e}\), giving relative separation at least \(1-\lambda_-^{-2e}\).
Hence \(4e\rho-n\log2-O(1)\le C_e\le4e\rho\).
After division by \(e\), (17) costs \(O((1+\log(2n)/e)/n^4)\).
This proves the limit \(4H\) whenever \(e/n\to\infty\), without extrapolating (18) or imposing an upper cutoff.

For complex roots and odd \(1\le e\le n\), \(R=|\alpha|^{2e}\ge8-o(1)\).
The angle perturbation after powering is \(O(er^{-n})\).
The second-power separation is \(2R(1+o(1))\) around an odd multiple of \(\pi/2\), while the fourth-power pair has distance comparable to \(R^2er^{-n}\) around a multiple of \(\pi\).
The estimates are uniform.
From either second-power point the other distances are at least \(R^2-R\) or \(R-1\).
Thus the arbitrary-branch bound and (17) give \(h_e\ge\log((R-1)/4)-O((\log(2n)+e)/n^4)\), in particular \(\liminf h_1\ge\log(7/4)>0\).

The radius-\(R\) disk absorbs the second-power pair, and the outer segment pairs the remaining two labels.
Scaling the whole competitor by \(1/R\) subtracts \(\log R\) by homogeneity of every finite diameter.
The rescaled segment has moduli \(R(1+O(er^{-n}))\), length comparable to \(Rer^{-n}\), and kernel bounded below by \(nH+\log R-\log e-O(1)\ge nH/2\).
This use of (5) concerns a compact superset of the unit disk, with no change of the original arithmetic input.
Since \(\log R=O(e)\), the supremum of \(C e u-(nH/2)u^2\) is \(C^2e^2/(2nH)\).
This gives \(h_e\le L_e\le\log R+O(e^2/n)\).
Dividing the two bounds by \(e\) gives \(2H\) in the limit for odd \(e\to\infty,\ e=o(n)\).
Taking odd \(e\to\infty\) with \(e=o(\sqrt n)\) gives \(h_e\to\infty\) and \(h_{2e}\to0\) on the same inputs by (16).
The stronger smallness condition here is essential to this deduction.

The positive lower estimates imply nontorsion wherever asserted, since quadraticity on each fixed Jacobian forces torsion height to vanish.
In the real family \(h_e\to0\) at each fixed \(e\) despite exterior logs tending to \(\log2\).
For \(k\ge2\) no fixed improvement of the ratio bound to \(k^2-\epsilon\) with \(\epsilon>0\) can hold uniformly here, though the limit alone does not determine a strict inequality at each input.
In the complex family \(h_2=80H/n+O(n^{-2})\) and the positive lower bound at one give \(h_2/h_1\to0\), hence strict decrease eventually and failure of every universal positive lower ratio on the stated bounded class.
This compares two curves.
The original measures tend to \(\log4,\log8\), and the fixed inputs \(P_1,P_2\) in the doubling test have bounded positive measures.
Along the varying exponents tending to infinity the powered measure \(e\mu\) diverges.
These examples give no obstruction specific to \(\mu\le1\), no counterexample to a one-exterior-root Salem assertion, and no implication for every hypothetical sequence with \(\mu\to0\).
The unrestricted gap in [Yin's G0001 contract](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) and the [common question linked in v17](../../tasks/Yin_T_G0002_v1.md#contract) remains unresolved here.

### Sources and limits of the review

I accept the established external inputs at statement, normalization and application depth.
I checked the cited source units and relevant primary passages at the following scopes.

* Smy08 (1)–(2) uses the leading coefficient and all roots.
  Sha23, Corollary 7.44, p. 83, has the strict boundary hypothesis and the multiplicity convention of Theorem 7.43.
  Bel17, pp. 6–7, gives cyclotomic degree for every order.
  Hir06, §3.1, Lemmas 10–11, pp. 505–506, concerns a fixed seed and supplies comparison only.
  C0905 v8 supplies the order calculation and trace precedent, while C0858 v12 is a different signature.
* Dim19 v1, Lemma 2.1, Proposition 2.2 and §3, pp. 3–4 and 12–13, matches coefficient reversal, the polynomial square test applied to \(A_eB_e\) and the transfinite diameter convention.
  [Pomerat–Straub v1, Theorem 1.1 and Proposition 1.2](https://arxiv.org/pdf/2406.12010v1#page=1) matches the square case of the series test.
  BNZ22 v3, Corollary 2.3, p. 6, applies at index \(h-1\) to \((f-1)/x\).
  The BR10 and Hun74 units give the formal rank and PID conventions.
  Mah64, Lemma 1 and Theorem 1, pp. 257 and 261, give the determinant and discriminant inequalities.
* [Saff v1, Lemmas 1.6–1.7, Theorems 1.9, 1.12 and 3.1 and (3.14)–(3.22)](https://arxiv.org/pdf/1010.3760v1) matches compactness, energy, capacity and the exterior correction.
  Compact plane supports give metrizable weak convergence of probabilities.
  [Frerick–Müller–Thomaser, Remark 3, p. 695](https://link.springer.com/content/pdf/10.1007/s11118-024-10125-9.pdf#page=11) matches the zero-mass sign with absolute variation integrability.
  [Cherry–Eremenko v2, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743v2#page=5) uses \(2dd^c=\Delta/(2\pi)\) for the Riesz mass.
* I checked the [affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD) on the two charts with affine intersection and [Riemann–Roch and duality](https://stacks.math.columbia.edu/tag/0B5B) on smooth proper geometric fibres.
  Mil86, Theorems 5.1(a), 6.6 and 8.1 and pp. 24, 27–28, provides the effective image, polarization and pointed family up to base twists.
  BLR90, §1.4, Proposition 2, applies over each good discrete valuation ring.
  I checked dJM14 v1, §§3–4, pp. 4–6, against both sections of the height unit below, and [Silverman, AWS 2024, Theorems 5.2, 5.4 and 7.1(a)–(d)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38) for the ample height, quadraticity and continuous local functions up to the indicated normalization.
  Faltings is used as stated in dJM14.

After my own checks I compared [R1243](Yin_R_G1243_v1.md#finding) for the order calculation, [R1497](Yin_R_G1497_v1.md#finding), [R1498](Yin_R_G1498_v1.md#finding) and [R1499](Yin_R_G1499_v1.md#finding) for rank, discriminant and contour inputs, and [R1521](Yin_R_G1521_v1.md#finding), [R1524](Yin_R_G1524_v1.md#finding), [R1525](Yin_R_G1525_v1.md#finding) and [R1528](Yin_R_G1528_v1.md#finding) for the square, heights and common limit.
I used R1525's locators for Schlumprecht, Theorems 1.4.3 and 1.5.1, for complex Hahn–Banach and the maximizing basis.
The separate existence qualification in R1528 does not enter the displayed comparison.
I also compared [R1530](Yin_R_G1530_v1.md#finding), [R1533](Yin_R_G1533_v1.md#finding) and [R1535](Yin_R_G1535_v1.md#finding) on energy, all-root errors and branch projection, and [R1540](Yin_R_G1540_v1.md#finding) on (5) and compact lifting.
The budget qualification there concerns the separate pairing estimates.
I compared [R1541](Yin_R_G1541_v1.md#finding) for the powered hypotheses and (12)–(13) after completing my own derivation.
These checks agree at actual use.
This review covers neither unrelated portions of the dependencies nor later substantive revisions, full original proofs of external theorems, priority or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v17.md#statement) | All hypotheses and conclusions (7)–(9), (16), both signatures, nontorsion, uniform ranges, ratios and sequences. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0858_v17.md#origin) | Mathematical comparisons and roles of the cited constructions only. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G0858_v17.md#roots) | Integer exponents, mod-two argument, trace signs, disk multiplicities, reciprocity, (8) and measures. |
| [Finding](#finding) | [All powers](../../claims/Yin_C_G0858_v17.md#degree) | Real uniqueness, complex phase and torsion exclusion uniformly over exponents. |
| [Finding](#finding) | [Exterior pairs](../../claims/Yin_C_G0858_v17.md#pairs) | Height transfer (17), powered displacements (18), admissibility, filling, winding and lifted energies. |
| [Finding](#finding) | [Green optimization](../../claims/Yin_C_G0858_v17.md#energy) | Both bounds in (19), mass range, inverse, value, uniform errors, transition, fixed powers and positivity. |
| [Finding](#finding) | [Real exponents](../../claims/Yin_C_G0858_v17.md#later) | Nearest distance, arbitrary large powers and both finite transition limits. |
| [Finding](#finding) | [Complex exponents](../../claims/Yin_C_G0858_v17.md#doubling) | Odd range, lower constant, rescaled upper bound, slopes, simultaneous limits and fixed doubling. |
| [Finding](#finding) | [Obstructions](../../claims/Yin_C_G0858_v17.md#limits) | Quantifiers, genuine minima, bounded versus diverging powered measures and limits for the unrestricted question. |
| [Finding](#finding) | [Powered notation](../../claims/Yin_C_G0858_v16.md#statement) | Full positive-measure hypotheses, single theta height, exterior list and capacity definitions. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0858_v16.md#interfaces) | Simple full powers, the two additive comparisons in (12), their sum and (13) for any branch. |
| [Finding](#finding) | [Disk problem](../../claims/Yin_C_G0855_v9.md#statement) | Corrected winding, compact competitors, infimum and normalization. |
| [Finding](#finding) | [Variational formula](../../claims/Yin_C_G0855_v9.md#variation) | Both directions of (5), signed trial, cutoff, equality and unrestricted exterior mass. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0855_v9.md#power) | Continuous surjection of compact plane sets and probability lift in the opening paragraph. |
| [Finding](#finding) | [Classical inputs](../../claims/Yin_C_G0855_v9.md#scope) | Scope of the signed energy and balayage references for (5). |
| [Finding](#finding) | [Disk error](../../claims/Yin_C_G0855_v8.md#statement) | General cut and exterior class, (1)–(2) with even degree and simple orders. |
| [Finding](#finding) | [Circle component](../../claims/Yin_C_G0855_v8.md#disk) | Equilibrium identities (4)–(6), inverse moments and swept domination. |
| [Finding](#finding) | [Signed trial](../../claims/Yin_C_G0855_v8.md#trial) | All roots, constants, graphs, decreasing limit and parity correction. |
| [Finding](#finding) | [Swept energy](../../claims/Yin_C_G0855_v8.md#radial) | Identity for the energy of the exterior part minus its sweep, at contact with the disk. |
| [Finding](#finding) | [Power specialization](../../claims/Yin_C_G0855_v8.md#powers) | Reversed polynomial, minimum, total measure and uniform additive error. |
| [Finding](#finding) | [Equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | Zero-mass sign, extrema and signed trial (5)–(6) for arbitrary eligible compact sets. |
| [Finding](#finding) | [Point sweep](../../claims/Yin_C_G0855_v7.md#disk) | Poisson law and exterior kernel identity (10) with its additive constant. |
| [Finding](#finding) | [Potential theory](../../claims/Yin_C_G0855_v7.md#sources) | Saf10 and FMT24 at the cited general interfaces only. |
| [Finding](#finding) | [Grid approximation](../../claims/Yin_C_G0855_v6.md#argument) | Polygonal boundaries, exterior domain and capacity continuity from above. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Vandermonde equality on general fillings and branch components for finite graphs. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Expected Vandermonde and arcsine energy for a given length. |
| [Finding](#finding) | [Separation sum](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | DC5 for the simple monic integer branch product. |
| [Finding](#finding) | [Path lifts](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | DC6–DC8 with numerator capped at one. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter for compact plane sets. |
| [Finding](#finding) | [Branch projection](../../claims/Yin_C_G0858_v13.md#arch) | Arbitrary selected branch and quarter-distance estimate, plus the containing disk. |
| [Finding](#finding) | [Arithmetic precedent](../../claims/Yin_C_G0905_v8.md#family) | Order of two and alternating trace method only. |
| [Finding](#finding) | [Totient](../../claims/Yin_C_G0094_v1.md#oriented-row-bound-failure) | Inequality (3) for every positive integer. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0858_v12.md#statement) | Single exterior signature only, outside the proof. |
| [Finding](#finding) | [Prime limits](../../claims/Yin_C_G0858_v11.md#statement) | Fixed powered input, nonzero indices, (1) and the capacity minus height portion of (2). |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0858_v11.md#bundles) | Universal bundle, evaluations and adjacent kernels. |
| [Finding](#finding) | [Finite charts](../../claims/Yin_C_G0858_v11.md#charts) | Periodic valuations, generators and rational averages. |
| [Finding](#finding) | [Determinant line](../../claims/Yin_C_G0858_v11.md#volume) | Contraction, signs and quadratic coefficient across zero minors. |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0858_v11.md#theta) | Multiplicity, local equations, bounded residual term and jet transition costs. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0858_v11.md#bounds) | Prime limits, square liminf, finite bad set and discriminant upper bound. |
| [Finding](#finding) | [Complex limit](../../claims/Yin_C_G0858_v10.md#statement) | Identical shifted determinant, coordinate and admissible minimum. |
| [Finding](#finding) | [Harmonic function](../../claims/Yin_C_G0858_v10.md#harmonic) | Normalized periods, poles and projected admissible cut. |
| [Finding](#finding) | [Capacity sign](../../claims/Yin_C_G0858_v10.md#capacity) | Riesz potential, Gaussian sign and both diameter bounds. |
| [Finding](#finding) | [Fixed excess](../../claims/Yin_C_G0858_v10.md#spaces) | Polynomial sections, complementary minor and adjacent contraction. |
| [Finding](#finding) | [Evaluation sizes](../../claims/Yin_C_G0858_v10.md#norms) | Adjacent norms, phase compactness and rank of limits. |
| [Finding](#finding) | [Wedge estimates](../../claims/Yin_C_G0858_v10.md#growth) | Contraction constants, exponent and jets. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0858_v10.md#return) | Returning subsequence, invertible limiting jets and contour upper bound. |
| [Finding](#finding) | [Canonical height](../../claims/Yin_C_G0858_v9.md#statement) | Single divisor, good primes and common nonzero indices. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_G0858_v9.md#translate) | Theta characteristic, effective translate and exclusion of zero. |
| [Finding](#finding) | [Fixed restriction](../../claims/Yin_C_G0858_v9.md#family) | Representing family, base change and absence of vertical components. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving-point test for both jet divisors. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G0858_v9.md#local) | Origin normalization and good-prime valuations through every depth. |
| [Finding](#finding) | [Good sum](../../claims/Yin_C_G0858_v9.md#limit) | Global weights, torsion and approximation on off-divisor multiples. |
| [Finding](#finding) | [Square determinant](../../claims/Yin_C_G0858_v8.md#statement) | Exact plus germ, shift, smooth curve and nonzero indices. |
| [Finding](#finding) | [Two charts](../../claims/Yin_C_G0858_v8.md#model) | Genus, direct images and divisors over characteristic zero and good bases. |
| [Finding](#finding) | [Square jets](../../claims/Yin_C_G0858_v8.md#jets) | Integral polynomial coordinates and good-depth restriction. |
| [Finding](#finding) | [Kernel and Smith counts](../../claims/Yin_C_G0858_v8.md#lifting) | Reversal sign, field test and compatible reductions. |
| [Finding](#finding) | [Taylor columns](../../claims/Yin_C_G0858_v6.md#joint) | Two singleton groups and first \(2h\) rows. |
| [Finding](#finding) | [Capacity comparison](../../claims/Yin_C_G0858_v6.md#contour) | Cauchy extraction, squared Vandermonde and polygonal approximation. |
| [Finding](#finding) | [Fixed-prime inequality](../../claims/Yin_C_G0858_v5.md#scalar) | Square part of (1) and discriminant estimate in (2) for square roots. |
| [Finding](#finding) | [Scaled disks](../../claims/Yin_C_G0858_v5.md#local) | Nonzero residue, Gauss valuation, averaging over all roots and denominator two. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G0858_v5.md#finite) | Reversed primitive vector, differential defect and bound (6). |
| [Finding](#finding) | [Rectangular content](../../claims/Yin_C_G0858_v5.md#smith) | Individual directions, sum and rank transfer at one prime. |
| [Finding](#finding) | [Square extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Sufficiency of a constant-one witness modulo four. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0858_v4.md#construction) | Level congruence, coprime orbits, nonrationality and integral inverse. |
| [Finding](#finding) | [Leading square](../../claims/Yin_C_G0858_v4.md#hankel) | Fixed-place rank sum and equality of lower limits in (4). |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Rational ranks, finite and infinite precision cases, leading blocks and Smith exponents. |
| [Finding](#finding) | [Riesz convention](../../claims/Yin_C_G0345_v904.md#area) | CE11 local potential and mean formulas only. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural total logarithm with multiplicities and leading coefficient. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | Maximum modulus among all conjugates. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of any order. |
| [Finding](#finding) | [Fixed seed](../literature/Hir06/Yin_U001.md#hir06-u001) | Lemmas 10–11 for comparison only. |
| [Finding](#finding) | [Height weights](../literature/dJM14/Yin_U001.md#normalization) | Duplication, local intersection and global sum with one divisor. |
| [Finding](#finding) | [Approximation and quadraticity](../literature/dJM14/Yin_U001.md#approximation) | Fixed places, ample height, multiples and torsion. |
| [Finding](#finding) | [Pointed family](../literature/Mil86/Yin_U001.md#jacobian) | Representability, twists and good abelian schemes. |
| [Finding](#finding) | [Theta divisor](../literature/Mil86/Yin_U001.md#polarization) | Effective locus and principal polarization in the required genus. |
| [Finding](#finding) | [Néron model](../literature/BLR90/Yin_U001.md#good) | Good smooth proper extension over the local base. |
| [Finding](#finding) | [Curve duality](../literature/The26b/Yin_U006.md#the26b-u006) | Riemann–Roch on smooth projective geometric fibres. |
| [Finding](#finding) | [Smith convention](../literature/Hun74/Yin_U005.md#hun74-u005) | Invariant factors over a commutative PID. |
| [Finding](#finding) | [Formal rank](../literature/BR10/Yin_U002.md#formal-hankel-rank) | Algebraic Hankel rank over a field. |
