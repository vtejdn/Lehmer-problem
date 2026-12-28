---
author: Yin
---

# Standard integral orthogonal matrices and two tests on the negative coordinate vectors

<a id="origin"></a>
## Removing the positive lattice from the input

On 28 December 2026 UTC I investigated [the complete cost in S41](../strategies/Yin_S_G0041.md#full-cost) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the joint problem](../tasks/Yin_T_G0002_v1.md#contract).
The [four powers in C959 v6](Yin_C_G0959_v6.md#statement) leave an arbitrary positive definite integral form.
Here both signs use the ordinary coordinate lattice.
With the last coordinate vectors prescribed, one can test their images by integer matrix entries without first finding short vectors in a definite lattice.

<a id="test"></a>
## Two tests in standard coordinates

Use either \(a=1\) or \(a=2\).
Let \(M\) be a semisimple integral matrix of size \(N\) with
\[
  M^\top J M=J,\qquad J=\operatorname{diag}(I_{N-r},-I_r),\qquad 1\le r\le N/2 .
\]
Semisimple means diagonalizable over \(\mathbb C\).
Write \(E\) for the matrix of the last \(r\) coordinate vectors, and require
\[
 \chi_M=(X-1)^k(X+1)^b R^a,\qquad
 \operatorname{ind}_-\left(\sum_{R(z)=0}z^{i-j}\right)_{0\le i,j<\deg R}=r/a.       \tag{1}
\]
Here \(k,b\ge0\) are integers and \(R\) is monic, integral, squarefree and reciprocal with \(R(0)=1\) and \(R(1)R(-1)\ne0\).
The index counts negative eigenvalues with multiplicity.
One may restrict \(b\le4\) for \(a=1\), and \(b\in\{0,2\}\) for \(a=2\).

Let \(\Pi\) be the orthogonal projection for \(J\) onto the complement of \(\ker(I-M)\).
Use either of the following matrices \(W\) with \(r\) columns.
In both cases put \(D=-W^\top J W\) and \(L=-W^\top J M W\).

* Project the coordinate vectors by taking \(W=\Pi E\).
  The condition \(D>0\) is automatic.
* Choose \(j_i\in\{1,2,3,4\}\) separately and take \(W_i=(I-M)^{j_i}E_i\), with subscripts denoting columns.
  Require \(D>0\).

For each choice put
\[
    c=\sum_{i=1}^r\operatorname{arcosh}\sigma_i(D^{-1/2}L D^{-1/2})
\]
using singular values and nonnegative inverse hyperbolic cosines.
Then
\[
                 0<m(R)=m(\chi_M)/a\le c/a .                           \tag{2}
\]
For each of the four combinations of \(a\) and the rule for \(W\), the infimum of \(c/a\) is the infimum of positive total logarithmic Mahler measures in the full problem.

<a id="size"></a>
## Size and auxiliary factors

For every monic irreducible reciprocal \(P\in\mathbb Z[X]\) of degree \(d\) with constant term one and \(m(P)>0\), each test has a sequence with \(c/a\to m(P)\).
The whole sequence for a given test can be taken in one integral orthogonal conjugacy class with fixed exponents when powers are used.
We can take
\[
 \begin{array}{c|c|c}
  a & R & N\\ \hline
  1 & P\ \text{or}\ P\Phi_q\ \text{for an odd prime }q
       & \le 5(\deg R+b)+r+1\\
  2 & P & \le 5(2d+b)+r+1\le 11d+11 .
 \end{array}                                                            \tag{3}
\]
In the prime case \(b=0\).
In particular the double test has the same infimum even on imposing \(N\le11\deg R+11\).
The tests impose no bound on the matrix entries.

<a id="upper"></a>
## Expansion and the projection formula

The [power sum argument](Yin_C_G0959_v6.md#signature) applied to \(R\) counts its distinct exterior roots.
There are \(r/a\) of them, so the real expanding subspace \(V\) for \(M\) has dimension \(r\).
It is totally isotropic by applying negative powers.
The fixed space is orthogonal to \(V\) by the same limit and meets it trivially.
Since \(V^\perp/V\) is positive definite, the fixed space is positive definite.
Indeed one may pair a basis of \(V\) with dual vectors for \(J\), producing a nondegenerate space with \(r\) directions of each sign and positive definite complement.
The projection \(\Pi\) is therefore defined over the rationals and commutes with \(M\).
In the projection case
\[
     D=I_r+((I-\Pi)E)^\top J((I-\Pi)E)\ \ge I_r,\qquad
     L-D=E^\top M E-I_r\ \in\mathbb Z^{r\times r}.                     \tag{4}
\]
For the last equality use \(\Pi(M-I)=M-I=(M-I)\Pi\) and \(E^\top J=-E^\top\).
In either case the [compression bound](Yin_C_G0959_v6.md#bound) now gives singular values at least one and (2).
It only needs a maximal negative space and the expanding spectrum with multiplicities.

<a id="graph"></a>
## A standard lattice with fixed extra directions

Start with the [one or two copies of C959 v5](Yin_C_G0959_v5.md#statement).
Thus an integral unimodular \(K\) of order \(n=a\deg R+b\) gives the lattice with form \(G=K+K^\top\) and isometry \(A=-K^{-1}K^\top\), with characteristic polynomial \((X+1)^bR^a\), no fixed vector and negative index \(r\).
The construction is [semisimple](Yin_C_G0959_v5.md#limits).
Write \(\langle\ ,\ \rangle\) for a lattice pairing.

Use \(n\) integral hyperbolic planes with coordinates \((x,y)\), pairing \(x^\top y'+y^\top x'\).
Embed the lattice primitively by \(u\mapsto(u,Ku)\).
The orthogonal complement consists of \((v,-K^\top v)\).
Over the rationals act by \(A\) on the first graph and by the identity on the complement.
In fact this action is integral.
The first component of the orthogonal projection of \((x,y)\) to the first graph is \(G^{-1}(y+K^\top x)\).
The change of that component is \(-K^{-1}(y+K^\top x)\) by \(G=K(I-A)\), and the change of the second component is \(K\) times this change.
Thus we have an integral isometry, necessarily invertible over the integers.
We will remove \(n-r\) negative directions in the fixed complement.

At a general step the ambient lattice consists of \(h\) hyperbolic planes together with ordinary positive coordinates.
Keep a map giving the first \(h\) coordinates \(x\) in the hyperbolic planes.
The fixed lattice maps onto \(\mathbb Z^h\) under this map, initially by the second graph.
While \(h>r\), its real span has a negative direction since the moving space has negative index \(r\).
Here \(h\ge2\).
There is a negative fixed lattice vector whose first \(h\) coordinates are primitive.

To see this, choose a negative fixed integral vector with nonzero image by rational approximation and scaling.
A unimodular change of the \(x\) coordinates with the inverse transpose change on \(y\) arranges the image to be \((t,0,\ldots,0)\), \(t\ne0\).
A sufficiently large positive multiple of this vector plus a fixed lattice lift of the second coordinate vector is still negative and has primitive image.
Another change of basis makes that image the first coordinate vector.

Let the resulting square be \(-m\).
Adjoin four positive unit vectors fixed by the isometry and add to our vector an integral combination of these of square \(m-1\), by [four squares as used in C959 v3](Yin_C_G0959_v3.md#splitting), using zero if \(m=1\).
Call the resulting vector \(w\).
It has square \(-1\) and pairs to one with \(f=(0,e_1)\) in the hyperbolic planes.
Split off the integral line of \(w\) and restrict the isometry to its orthogonal complement.
All moving vectors remain there.
The new lattice has \(h-1\) hyperbolic planes and ordinary positive coordinates.

The pair \(w,f\) has determinant \(-1\), and inside it the orthogonal complement of \(w\) is the positive unit line of \(w+f\).
For \(u\) in the last \(h-1\) planes and all positive coordinates the vectors \(u-\langle u,w\rangle f\) form the orthogonal complement of the pair, with unchanged pairings.
Indeed a vector orthogonal to \(f\) has first \(x\) coordinate zero and the remaining coefficient of \(f\) is forced by orthogonality to \(w\).
This also shows that the new first coordinates are just the old \(x_2,\ldots,x_h\) on the restricted lattice.
The restricted fixed lattice still maps onto them, since one can choose an original fixed lift and add a multiple of \(w\) to make it orthogonal to \(w\).
This proves the induction.

At \(h=r\) adjoin one further positive unit line fixed by the operator.
Each hyperbolic plane with a positive unit line has an integral orthogonal basis with squares \(1,1,-1\).
For a hyperbolic basis \(e,f\) and unit vector \(u\) use \(e+u,f-u,e-f+u\), whose pairings give this diagonal matrix.
One can reuse a positive line for the next plane, with no requirement that the basis vectors be fixed.
The resulting standard lattice has size
\[
                       2n+3(n-r)+1=5n-3r+1.
\]
Only fixed directions have been added to the moving representation.
The graph lattice is still primitive, since it was primitive before restricting the ambient lattice at each step.

<a id="real"></a>
## Which directions the coordinates must approach

Keep the standard model just constructed, now with operator \(M_0\).
On its moving space use the [real paired blocks](Yin_C_G0959_v6.md#planes).
The same construction works for the repeated roots by choosing a basis on each expanding eigenspace and the dual basis on the contracting one.
For a conjugate pair use the real and imaginary parts with the matching dual bases.
The two matrices on each block are \(\rho O,\rho^{-1} O\) with \(\rho>1\) and \(O\) either a sign or a two-dimensional rotation.
The standard vectors \(u\) of the real half-block give an orthonormal negative list \(v_i=2^{-1/2}(u,-u)\) for the combined block with the off-diagonal identity pairing.
Together these lists have cost \(m(\chi_{M_0})\).

For the projection rule take \(x_i=v_i\).
For the powers rule use the [inverse images argument](Yin_C_G0959_v6.md#powers) with \(-M_0\) on the paired blocks.
Thus for an expanding eigenvalue \(\alpha\) we use \(z=2-\alpha-\alpha^{-1}\ne0\) and choose \(1\le j_i\le4\) on the block with \(\Re(z^{-j_i})>0\).
The inverse images \((I-M_0)^{-j_i}v_i\) on that block are orthogonal with square \(-\Re(z^{-j_i})\).
Normalize them to negative unit vectors \(x_i\).
In both cases the \(x_i\) form a negative orthonormal list in the moving space.
The specified maps on them give the target columns up to individual positive factors.
It will suffice to approximate all the \(x_i\), up to nonzero scalars and additions from the fixed space, by images of the prescribed coordinate vectors under a single integral isometry in each approximation.
Individual labels matter when the powers differ.

<a id="frames"></a>
## A product of seven integral isometries

Adjoin \(4r\) standard positive coordinates fixed by \(M_0\), retaining \(E\) as the last \(r\) coordinates.
We use mutually orthogonal groups of \(r,2r,r\) new coordinates.
Denote by \(F,B_*,G_*\) their coordinate matrices, respectively.
Write \(X_*\) for the matrix of the \(x_i\), and set \(Z=X_*+F\).
Then \(Z^\top J Z=0\).
Below, an isotropic list means a matrix \(Y\) of \(r\) columns satisfying \(Y^\top JY=0\) and \(G_*^\top J Y=0\).
Put
\[
  N_Y=YG_*^\top J-G_*Y^\top J,\qquad
  U_Y(t)=I+tN_Y+\tfrac12t^2N_Y^2 .
\]
We have \(N_Y^\top J=-JN_Y\), \(N_Y^2=-YY^\top J\) and \(N_Y^3=0\).
Thus \(U_Y(t)\) preserves \(J\), with inverse \(U_Y(-t)\).
For rational \(Y\) both matrices are integral whenever \(t\) is a multiple of twice a common denominator of \(N_Y\).

We first choose six real isotropic lists
\[
               Y_i=E+B_* B_i,\qquad B_i^\top B_i=I_r,
                     \qquad 0\le i\le5 ,
\]
where \(B_i\) are \(2r\) by \(r\).
The coefficient of \(t^{14}\) in
\[
                 U_Z(t)U_{Y_5}(t)\cdots U_{Y_0}(t) E                 \tag{5}
\]
is
\[
   (-1/2)^7 Z A_*
            \left(\prod_{i=5,\ldots,1}(I_r-B_i^\top B_{i-1})\right),
       \qquad A_*=X_*^\top J E .
\]
Indeed \(Y_0^\top JE=-I_r\), the next five pairings each give one minus sign, and \(Z^\top JY_5=A_*\).
Projection of the negative space spanned by \(X_*\) onto the negative coordinates is injective, so \(A_*\) is invertible.

We can make the displayed coefficient a nonzero scalar times \(Z\) times a diagonal matrix of signs.
Choose such a sign matrix \(S\) so \(\det(A_*^{-1}S)>0\).
Write the ordinary polar decomposition \(A_*^{-1}S=O P_*\), with \(O\) special orthogonal and \(P_*\) positive definite.
Choose \(\kappa>\|P_*\|\) in operator norm.
There is an orthogonal fourth root \(Q\) of \(O\) with \(\|I-Q\|<1\).
Indeed the real orthogonal normal form pairs the even number of minus signs into rotation blocks and uses rotation angles in \([-\pi,\pi]\).
Dividing these angles by four gives norm at most \(2\sin(\pi/8)<1\) for the difference from the identity.
Take the rightmost factor in the product to be \(P_*/\kappa\) and the other four to be \(Q\).
Each required matrix \(C_i=B_i^\top B_{i-1}\) then has norm less than one.
After choosing \(B_0\) arbitrarily with orthonormal columns, complete \(B_{i-1}\) by another \(r\) orthonormal columns \(B'\) and set
\[
             B_i=B_{i-1} C_i^\top+B'(I-C_i C_i^\top)^{1/2}.
\]
This realizes every pairing and gives the product \(A_*^{-1}S/\kappa\).

<a id="limits"></a>
## Rational approximation and the exact infimum

All the lists in (5) can be approximated simultaneously by rational ones satisfying their own isotropy equations exactly.
For \(X_*\) use rational negative orthonormal lists in the original standard space.
For each \(B_i\) use rational orthonormal lists in its Euclidean space.
To justify both assertions, start with coordinate vectors of the specified sign and bring them successively to the target list by real reflections fixing the vectors already placed.
For two vectors \(v,w\) of the same unit square, reflection normal to \(v-w\) suffices when that difference has nonzero square.
Otherwise \(v+w\) has nonzero square and reflections normal to \(v+w\) and then \(w\) suffice.
Each normal is perpendicular to the earlier targets.
The reflection formula \(y\mapsto y-2\langle y,u\rangle u/\langle u,u\rangle\) varies continuously at each nonisotropic normal \(u\).
Approximate the normals in the resulting product by rational vectors.
The new product is exactly isometric over the rationals and approaches the real product.
Only the within-list equations must be preserved in the approximation.

Take a sequence of these rational choices and positive integers \(t\to\infty\) clearing the indicated denominators of all seven factors at each step.
Denote their product by \(U\).
The lower coefficients of (5) remain bounded since all lists converge.
Hence \(t^{-14}UE\to(-1/2)^7 Z S/\kappa\).
Set \(M=U^{-1}M_0U\), including the added fixed coordinates in \(M_0\).
In the coordinates transported by \(U\), the columns of \(W\) are obtained by applying either the original projection or the chosen powers of \(I-M_0\) to the columns of \(UE\).
Both operations kill the columns of \(F\).
Thus the scaled images tend to nonzero multiples of the \(v_i\) separately.
The limiting span is negative definite, and the cost tends by continuity to \(m(\chi_{M_0})=a m(P)\), since the cost is [independent of the choice of basis in a given negative space](Yin_C_G0959_v6.md#bound).
The size is \(5n+r+1\), which gives (3) since \(r\le d\) for the double construction.
This proves attainability in the limit.
The [reduction to reciprocal irreducible units](Yin_C_G0958_v1.md#contract) and (2) give the asserted infima.

<a id="denominator"></a>
## The rational data in the projection test

For the specific sequences in (3) all minors of the projection matrix \(\Pi\) have a common denominator dividing
\[
                        \Delta=|\det G|=2^b |R(1)|^a .               \tag{6}
\]
Indeed if \(T\) is an integral basis matrix for the embedded moving lattice, including after conjugation, then \(T^\top JT=G\) and \(\Pi=TG^{-1}T^\top J\).
The complementary minor formula for \(G^{-1}\) gives (6) by Cauchy–Binet.
The determinant identity follows from \(G=K(I-A)\).
The same denominator suffices for all minors of any matrix \(B\Pi C\) with integral \(B,C\).
In particular \(\Delta\det D,\Delta\det L\) are integers by (4) and the projection identities.
As in [the determinant bound of C959 v6](Yin_C_G0959_v6.md#bound),
\[
                \Delta\det D\ \ge\ 1/(\cosh c-1),
\]
since \(\det D<|\det L|\le\det D\cosh c\).
The denominator does not grow with the approximating conjugations at fixed input.
The entries of \(D\) may grow, and the result by itself neither constructs small positive measures nor bounds them uniformly away from zero.

## Assessment history

### Decision standard-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:31 |
| status | proved |
| reason | I accept the proof and isolated review. Splitting the fixed directions and approximating the labeled null frames preserve the required negative index and spectrum. The size estimate allows all degrees with just the two scalar types of extra factors in the double construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tests](#test) | Fixed projection or at most four powers, with one or two copies. One conjugacy class for each test, linear dimension in the double construction. |
| support | [Dimension](#size) | One conjugacy class for each test, linear dimension in the double construction. |
| argument | [Upper bound](#upper) | The count with multiplicities, projection and integral difference. |
| argument | [Integral realization](#graph) | Graph action, primitive fixed lifts and removal of the excess negative directions. |
| argument | [Paired spaces](#real) | Real negative unit lists with labels for the two choices. |
| argument | [Isometries](#frames) | Seven factors with prescribed leading column directions. |
| argument | [Limits](#limits) | Rational reflection approximation, simultaneous denominators and infima. |
| argument | [Projection data](#denominator) | The same denominator for all minors in the constructed sequence. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#statement) | Earlier test with an arbitrary positive form. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#signature) | Counting the distinct exterior roots. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#bound) | Compression, change of basis and determinant comparison. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#planes) | Real pairs, including a rotation with its dual. |
| dependency | [C959 v6](Yin_C_G0959_v6.md#powers) | Inverse images with the operator sign reversed. |
| dependency | [C959 v5](Yin_C_G0959_v5.md#statement) | The initial bilinear forms with one or two copies. |
| dependency | [C959 v5](Yin_C_G0959_v5.md#limits) | Semisimplicity of the initial operators. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#splitting) | Four squares. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#contract) | Reduction to reciprocal units. |
| review | [R2473](../audits/reviews/Yin_R_G2473_v1.md#finding) | Independent review of both rules, the four infima, size and denominator. |

## Current assessment

[Selected decision](#decision-standard-coordinates)
