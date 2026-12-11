---
author: Yin
---

# Independent review of the convex endpoint criterion for an integral complement

At 2026-12-11T03:11 UTC a reviewer for Yin checked all four sections of the fixed G0147 v109 candidate and its cited interfaces.
The reviewer contributed to the earlier v99 torsion-trace sieve and reviewed v97 and v105.
The v109 review was separate from proof development and used the fixed text and dependencies without its developmental discussion, author explanations or earlier findings on this proof.

<a id="finding"></a>
## Strict feasibility, realization, duality and finite norm exclusion

The equivalence with \(m_F<1\), the exact dual formula and both finite norm bounds hold under the stated hypotheses.
The strict condition gives integer Pisot realizations at every sufficiently large absolute norm.
Equality can also permit an unbounded sequence of actual norms, while \(m_F>1\) still permits individual small-norm seeds.

### The form on the complement

At a trace node \(x\), the endpoint difference has multiplier \(1/(2-x)-1/(-2-x)=4/(4-x^2)\).
The invertible operator \(M=4I-X^2\) has precisely one negative eigenvalue.
The \(M\)-orthogonal complement of \(V=W^\perp\) is \(M^{-1}W\), and the value of its form at \(M^{-1}e\) is \(\langle M^{-1}e,e\rangle\).
A negative direction there forces \(V\) to be positive definite, while positive definiteness of \(V\) leaves a negative direction in that complement by inertia.
This also shows why a singular restriction cannot suffice for the strict condition.
Irreducibility of \(B\) and \(\deg F<d\) give \(\gcd(F,B)=1\).
Consequently no eigenline of \(X\) lies in \(V\), so each missing-coordinate condition cuts out a proper hyperplane in \(W\).
The strict negative cone meets the dense set of cyclic vectors.

For exceptional roots, an invariant subspace of the specified multiplicity exists inside each real eigenspace of the self-adjoint complementary compression.
Their sum \(E\) gives \(XE\subset W+E\).
Upon enlarging \(W\), the projection of \(XW\) cannot gain rank and the projection of \(XE\) into the new complement vanishes.
The remaining characteristic polynomial is precisely the integral factor, and the chosen \(e\) has the same endpoint evaluations.
This proves both inequalities for the minimum of dimension plus exceptional degree, using the whole-space convention when the enlargement exhausts the space.

### Interlacing, the affine inequality and the integer construction

At a strict presentation, take the unit coupling direction \(c\) in \(W\).
The deletion of \(c\) splits into \(A\) on \(V\) and the compression on \(W\ominus\mathbb Rc\).
The coupling cannot be zero, since a nonempty invariant \(V\) would contain an eigenvector of \(X\).
A repeated eigenvalue of \(A\) would also give such an eigenvector by taking a vector in its eigenspace that annihilates the cross map.
Weak interlacing of the deletion with the simple spectrum of \(X\) forces a repeated root of \(FQ\) to be an original node.
As \(F\) shares no root with \(B\), its own roots are simple, separate from \(Q\), and occupy distinct open gaps.
The cell inequalities are affine in the nonleading coefficients of \(Q\).
Strict signs are equivalent to one root in each empty open gap, by sign changes and degree.
Every weak solution is the limit of strict ones along a segment to any strict choice, and conversely closed-gap root choices arise by moving their roots from the interiors.
This identifies the compact cell, including repeated roots at shared gap endpoints.
Its distance from each fixed occupied root is positive in every root coordinate, so \(s_fQ(f)>0\) throughout.

The residue of \(B/(FQ)\) at \(f\) is \(-h_f^2\), giving \(h_f^2=|B(f)|/(|F'(f)|\,|Q(f)|)\).
Squaring the full matrix before compression gives \(M_V=\operatorname{diag}(4-f^2)-hh^{\mathsf T}\).
Positive definiteness first forces \(4-f^2>0\), and, after diagonal rescaling, it is equivalent to \(\sum_f h_f^2/(4-f^2)<1\).
This is exactly \(\Psi(Q)<1\), with the same strict sign obtained from the Schur complement in (2).
Kronecker's theorem and the stated totient bound enumerate all relevant torsion-trace minima, with no endpoints needed in this strict case.

If the minimum is strictly less than one, a sufficiently small perturbation into the strict cell preserves this inequality.
All residues at the nodes of \(FQ\) are then strictly negative, so the arrow with their negatives as squared couplings has characteristic polynomial \(B\).
An orthogonal change of basis transfers the plane to the prescribed \(X\).
The central resolvent is \(FQ/B\), so division of the central vector's spectral coordinates by \(Q(x_i)\) gives squared weights \(F(x_i)/(Q(x_i)B'(x_i))\).
For each \(Q\)-root \(u\), applying \(X-uI\) to its coordinate vector gives a nonzero multiple of \(c\).
The partial fractions with polynomial numerators of degree at most \(r-1\) thus recover all the \(Q\)-coordinate directions as well as the center.
For \(r=1\) only the center is needed.
One may first choose rational \(Q\) in the strict cell, then choose a rational polynomial \(b\) in the resulting open cone of cyclic vectors with strict endpoint difference.
Interpolation of the weights gives the rational numerator \(b^2F/Q\bmod B\).
For this direction \(\alpha=-R(2)>\beta=-R(-2)>0\).
After clearing denominators, the integer scaling interval \(((n-1)/\alpha,(n+1)/\beta)\) grows in length with \(n\).
The cited construction therefore gives actual irreducible Pisot minima with the stated complete matching output.

### Convex minimization and its dual

Each term in root coordinates has log Hessian diagonal with entries \((t_j-f)^{-2}>0\), so each positive term and their sum are strictly convex for \(r>1\).
The ordered gap labels remove any ambiguity from repeated endpoint roots.
Weighted arithmetic-geometric mean applied to the positive summands gives the dual expression as a lower bound for \(\log m_F\), with zero weights handled by continuity.
At the unique minimizer the normalized summands give strictly positive multipliers and equality in that bound.
The coordinate derivative of \(\log\Psi\) is the negative of \(\sum_f\lambda_f/(t_j-f)\) with these multipliers.
The minimizing box inequalities, including their one-sided endpoint versions, are exactly the maximizing conditions for each concave one-variable logarithmic sum.
This gives attainment and equality in (4).
The derivative is strictly decreasing away from its poles and has a fixed sign beyond the extreme \(F\)-roots.
Thus at most one empty gap in each complementary component can have an interior optimum.
For \(r=1\) the parameter tuple is empty, and normalization of the summands still attains the entropy formula.

### The actual-norm bounds and equality

For \(m_F=1+\epsilon>1\), every presenting deletion has \(\det M_V\le-\epsilon\prod_f(4-f^2)\).
The positive diagonal minus rank one has precisely one negative square and is nonsingular.
The complementary \(M\)-orthogonal space is therefore positive definite, as is \(D_W=P_W M^{-1}|_W\).
The complementary determinant identity gives \(\det D_W=\det M_V/\det M>0\).
Bounding its other \(r-1\) eigenvalues by \(\|M^{-1}\|\) gives \(\lambda_{\min}(D_W)\ge\eta\), also when \(r=1\).
For an actual unscaled vector the endpoint inequalities imply \(4\eta\|e\|^2\le R_e(2)-R_e(-2)\le2\).
Then \(n-1\le -R_e(2)\le\|(2I-X)^{-1}\|\|e\|^2\), proving (5).
When \(|f|\ge2\), the squared coupling \(h_f^2\) stays positive at that node for every deletion, and the maximum of \(|Q(f)|\) gives the claimed uniform \(\kappa>0\).
Testing the node direction gives \(\lambda_{\min}(M_V)\le-\kappa\), and interlacing bounds every remaining eigenvalue below by \(\lambda_2(M)>0\).
The determinant estimate follows with \(\lambda_2(M)^{h-1}\), including \(h=1\).

For \(B=y^2-y-4\), \(B(2)=-2\), \(B(-2)=2\), and the degree-two trace has an interior conjugate with negative quadratic lift discriminant.
At \(f=-1,0,1\) direct evaluation gives \(m_F=2/3,1,4/3\), respectively.
At \(f=0\), \(C=ny\) gives \(R(2)=R(-2)=-n\), and the inverse-equation differences at \(z=1,-1\) are \(1,-1\).
Thus the ordinary strict root-location argument applies at every \(n\ge1\) even though the projective endpoint difference is zero.
At \(f=1\), a positive mass \(j\) gives endpoint values \(-j/2,-3j/2\), so the two unscaled inequalities yield \(j\le2\) and then \(n\le2\).
The choice \(j=n=1\) gives strict branch signs and an actual seed.
As independent exact checks, the quadratic examples reproduce the stated complete matching identities at norms \(1,4,11\) in the equality case.
A degree-five symmetric arrow with deletion nodes \(-1,1,0,2\), central diagonal \(2\) and all couplings one gives \(M_V=\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) for \(F=y^2-1\) and the same value \(\Psi=2/3\) by the residue formula.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Endpoint form and exceptional directions](../../claims/Yin_C_G0147_v109.md#complement) | Inertia, cyclic directions, exceptional eigenspaces with multiplicity and minimum-dimension cost. |
| [Finding](#finding) | [Convex cell and arrow](../../claims/Yin_C_G0147_v109.md#arrow) | Weak and strict interlacing, nodal multiplicities, residues and square compression, affine test, rational choice and actual seed construction. |
| [Finding](#finding) | [Dual formula](../../claims/Yin_C_G0147_v109.md#dual) | Strict convexity, entropy lower bound, sharpness at the minimizing tuple, box endpoints and critical-point placement. |
| [Finding](#finding) | [Norm bounds and equality](../../claims/Yin_C_G0147_v109.md#boundary) | Both determinant estimates, actual unscaled endpoints, norms and the three explicit cases of strict, equal or excessive minimum. |
| [Finding](#finding) | [Bounded exceptional spectrum](../../claims/Yin_C_G0147_v97.md#gap) | Rank-one presentations with an integral factor of prescribed complementary degree and multiplicity. |
| [Finding](#finding) | [Torsion-order bound](../../claims/Yin_C_G0147_v99.md#sieve) | Finite list of trace minima under the degree bound, including the separate endpoint convention. |
| [Finding](#finding) | [Interlacer realization](../../claims/Yin_C_G0147_v105.md#interlacer) | Positivity of spectral weights, their complementary polynomial and rational interpolated numerator. |
| [Finding](#finding) | [Integer Pisot realization](../../claims/Yin_C_G0147_v105.md#realizations) | Open scaling interval, strict branch signs, irreducibility and exact matching output. |
| [Finding](#finding) | [Unscaled endpoint inequalities](../../claims/Yin_C_G0147_v105.md#residue) | Finite allowance \(R_e(2)-R_e(-2)\le2\) for genuine seeds and its absolute-norm use. |
