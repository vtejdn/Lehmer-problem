---
author: Yin
---

# A uniform Mahler measure bound for rational parametrizations with unit modulus on the imaginary axis

<a id="origin"></a>
## Comparing harmonic functions at the real and finite places

On 31 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S76](../strategies/Yin_S_G0076.md#mechanism) is whether the measures of these curves can tend to zero when the number of directions grows.
I use the [fiber integral of C1012 v1](Yin_C_G1012_v1.md#cost) and the [residue discs of C1012 v2](Yin_C_G1012_v2.md#tree) with the same piecewise linear function of the two potentials at every place.
The changes of formula for the median of three harmonic functions recover the full integral over a monomial projection.
At a prime the corresponding difference of energies is a sum of squares of integers.

<a id="statement"></a>
## Bounds for the primitive equation and identities for the projections

Let \(r_1,\ldots,r_n\) be distinct positive real numbers and let \(w_i=(a_i,b_i)\in\mathbb Z^2\setminus\{0\}\) span \(\mathbb R^2\).
Set
\[
 h_i(t)=\frac{t-r_i}{t+r_i},\quad
 f=\prod_i h_i^{a_i},\quad g=\prod_i h_i^{b_i},\quad
 e=[\mathbb C(t):\mathbb C(f,g)],\quad
 N=\#\{\mathbb R w_i:1\le i\le n\}.
\]
Write \(q_{ij}=|r_i-r_j|/(r_i+r_j)\) for \(i\ne j\).
The simultaneous rows are the conditions
\[
 \prod_{j\ne i}q_{ij}^{\det(w_i,w_j)}=1
                  \qquad(1\le i\le n).                              \tag{1}
\]

For **rational nodes** let \(F\) be the primitive irreducible integral equation of \((f,g)\), up to sign and with any monomial removed.
Use total logarithmic Mahler measure \(m\) with natural logarithms and Haar probability.
Then
\[
 \boxed{\quad m(F)\ge\frac1{128},\qquad
           N\ge3\ \Longrightarrow\ m(F)\ge\log 2.\quad}             \tag{2}
\]
For rational nodes satisfying (1) the stronger conclusion is
\[
                 N\ge3\ \Longrightarrow\ m(F)>\log 3.              \tag{3}
\]
These estimates allow arbitrary covering degree \(e\).

For **real nodes** define \(H=\{t:\Re t>0\}\), \(H^*=H\setminus\{r_1,\ldots,r_n\}\) and
\[
 G_i=-\log|h_i|,\qquad V=\sum_i w_iG_i=-(\log|f|,\log|g|).
\]
For an integral row \(l=(l_1,l_2)\) put \(P_l=f^{l_1}g^{l_2}\).
For every pair of integral rows \(l,k\) with determinant \(\pm1\), define
\[
 \mathcal I(l,k)=\frac1{2e}\int_{\mathbb T}
       \sum_{P_l(t)=\zeta}\big|\log|P_k(t)|\big|\,d\mu(\zeta),       \tag{4}
\]
where \(\mu\) is Haar probability and the sum counts all projective preimages with multiplicities outside finitely many exceptional phases.
Under (1), the common value of these finite integrals is
\[
 \boxed{\displaystyle
 \mathcal I(l,k)=\frac1{2\pi e}
     \int_{H^*\cap\{l(V)=0\}} |k(V)|\,|\nabla l(V)|\,ds
 =\frac1{2\pi^2 e}\int_{H^*}|V|^2|\nabla\arg V|^2\,dA.}             \tag{5}
\]
Here \(ds\) is arclength, \(dA\) is Euclidean area and the last integrand is set to zero at \(V=0\).
For rational nodes under (1) the common value equals \(m(F)\).
The [real example](#example) satisfies (1) with \(e=1\), \(N=3\) and common values bounded above and below by positive constant multiples of a parameter \(s\to0\).

For the arithmetic identity assume rational nodes and (1).
For any unimodular pair of integral rows \(\alpha,\beta\) set
\[
 \Phi(w)=\operatorname{median}(0,\alpha(w),\beta(w)),\quad
 c_i=\Phi(w_i),\quad M=\Phi(V),\quad Y=\sum_i c_i G_i .
\]
Multiply the nodes and parameter by a common positive integer to make the nodes integral.
This preserves the functions in the new parameter and preserves the displayed plane integrals by change of scale.
At each rational prime \(p\) form the tree of nonempty residue discs in \(Z=\{\pm r_i\}\) by intersecting \(Z\) with the classes modulo \(p^j\) at depth \(j=0,\ldots,L_p\).
Take \(L_p\) larger than every \(v_p(z-z')\) for distinct \(z,z'\in Z\), where \(v_p(p)=1\).
Each disc at positive depth joins its containing disc at the previous depth by an edge of length one.
Retain each depth separately, with the whole set at depth zero as root.
Write \(s_{r_i}=w_i,\ s_{-r_i}=-w_i\) and define
\[
 W_C=\sum_{z\in C}s_z,\qquad
 d_C=\sum_{z\in C}\Phi(s_z)-\Phi(W_C),\qquad
 D_p(\Phi)=\frac12\sum_{C\ {\rm nonroot}}d_C^2 .
\]
Then
\[
 \boxed{\displaystyle
 e\,m(F)=\frac1{2\pi}\int_{H^*}|\nabla(M-Y)|^2\,dA
                         +\sum_p D_p(\Phi)\log p.}                 \tag{6}
\]
The plane term is finite and strictly positive.
The \(D_p(\Phi)\) are nonnegative integers of finite support with \(D_2(\Phi)\ne1\).
All of them vanish for every such median if and only if \(N=2\).

<a id="charts"></a>
## The coefficient and the degree in a monomial chart

The orders of \(P_l\) at \(\pm r_i\) are \(\pm l(w_i)\).
Every nonzero row gives a nonconstant rational function by spanning.
In particular \(e\) is finite by the rational function degree formula used [below](#descent).
A unimodular change to \(P_l,P_k\) has an integral inverse on the torus, so the generated field and \(e\) are unchanged.

For rational nodes I use [C1012 v1, (6)](Yin_C_G1012_v1.md#cost) at the scope of [R3052](../audits/reviews/Yin_R_G3052_v1.md#finding).
Its rational case applies to the new order vectors \((l(w_i),k(w_i))\), still nonzero and spanning.
It gives the sum of (4) and the measure of the leading coefficient in the second variable.
The divisor \(e\) counts the repetitions of each root of the equation in the generic fiber, and the divisor two comes from averaging the positive parts under reflection.
By the [monomial substitution in C1012 v2](Yin_C_G1012_v2.md#equation) the primitive equation in the new variables is the inverse substitution in \(F\) up to sign and a Laurent monomial.
Its measure is unchanged since the linear map on angles modulo \(2\pi\) is bijective with absolute determinant one.
The coefficient of the highest power of the second variable represents a proper face, since this variable has positive width.
Under (1) its measure is zero by the [face result of C1012 v2](Yin_C_G1012_v2.md#faces) with [R3058](../audits/reviews/Yin_R_G3058_v1.md#finding).
Indeed the rows persist since all determinants change by the same sign.
The one-variable coefficient and its face in two variables have the same integral since the extra monomial has modulus one.
Thus the full fiber term (4) equals \(m(F)\).

I use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral normalization and logarithmic integrability of a nonzero Laurent polynomial.
The [one-variable root sum](../audits/literature/Den09/Yin_U001.md#root-formula-scope) in the two cited arguments follows from [Hay59, TIFR electronic text, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
After a monomial at zero is removed, adding the interior corrections to the logarithm of the absolute constant term gives the logarithm of the absolute leading coefficient plus the sum of \(\log^+\) of the root moduli with multiplicities.
Circle zeros have integrable logarithms and zero correction.
I checked these passages for the indicated uses, including the boundary argument in Hay59.

<a id="arcs"></a>
## Level curves and integration along the fibers

We work with real nodes.
The following local facts apply to every nonzero integral linear form \(l\).
On \(H^*\) the function \(l(V)=-\log|P_l|\) is harmonic.
At a point where \(P_l\) is finite and nonzero we can take a local logarithm by expanding \(\log(1+z)\) after dividing by the value at the point.
At a zero of \(l(V)\), subtract the constant term from this holomorphic logarithm.
In a centered coordinate \(z\) the difference is \(z^j b(z)\) with \(j\ge1\) and \(b(0)\ne0\), since \(P_l\) is nonconstant.
The coordinate \(z b(z)^{1/j}\), using a local root given by the binomial series, has nonzero derivative.
For completeness, after rescaling such a coordinate is \(z+R(z)\) with \(R(0)=R'(0)=0\).
On a sufficiently small closed disk of radius \(\rho\) we have \(|R'|\le1/2\).
For a target of modulus less than \(\rho/2\), subtracting \(R(z)\) from the target and iterating gives a unique inverse by geometric convergence on the disk.
The inverse is holomorphic by the difference quotient and the lower bound \(1/2\) on the ratio of image distance to original distance.
In the new coordinate the level set consists of the \(j\) lines on which the real part of the \(j\)-th power vanishes.

In particular the level consists locally of finitely many regular real analytic arcs, including the branches through critical points.
Its critical points are among the finitely many zeros of the derivative of \(P_l\) in local coordinates.
At \(r_i\) with \(l(w_i)\ne0\) there is no such level nearby.
When \(l(w_i)=0\) the factor at \(i\) cancels.
Then \(l\) is a scalar multiple of \(w\mapsto\det(w_i,w)\), so (1) gives \(|P_l(r_i)|=1\).
The preceding description then extends the arcs to the node.
It also applies on the imaginary axis and in the coordinate \(1/t\) at infinity, where \(P_l(\infty)=1\).
Along the imaginary axis the whole vector \(V\) vanishes.
One of the local arcs there is the axis itself, and an interior arc can meet it only at a critical point.

These descriptions allow a finite subdivision for any fixed finite collection of the levels on a compact region with circular and straight boundaries.
Indeed one can cover the region by finitely many small neighborhoods in which the incident branches are regular analytic graphs after a rotation and the other levels are absent.
For two incident branches project onto a direction having nonzero dot product with both tangents.
The two graph functions then agree locally or have isolated intersections by their convergent power series.
Shrinking around each center separates all distinct incident branches except at that center.
One may take the neighborhoods to be small disks since distance from the center increases along each outgoing regular half-branch near the center.
The finite cover thus gives finitely many arc pieces, with coincident arcs counted once.
The same reasoning applies to the added boundaries.
For limiting integrals use
\[
 \Omega_{R,\epsilon}=\{t\in H: |t|<R,\ |t-r_i|>\epsilon
                                      \text{ for all }i\}
\]
with disjoint deleted closed disks inside the half-disk.
For large \(R\) and small \(\epsilon\) the circular boundaries cut the incident branches transversely by the same distance argument at the nodes and at infinity.

On a regular arc of \(l(V)=0\), write a local logarithm of \(P_l\) as \(-l(V)+i\varphi\).
Differentiating a holomorphic function in the two coordinate directions gives a quarter turn between the gradients of its real and imaginary parts.
Thus \(|d\varphi/ds|=|\nabla l(V)|\).
Remove from the phase circle the critical values on it, the value at infinity and the images on it of all marked points \(\pm r_i\).
Over each remaining open interval the preimages are regular branches.
Indeed local inverses continue along the interval since the projective line is compact and each limiting fiber consists of finitely many separate regular inverse neighborhoods.
More explicitly, a sufficiently small neighborhood of a target is covered by these inverse branches alone, since the compact complement of the chosen neighborhoods misses that target in its image.
Successive continuation along compact subintervals gives each branch exactly once from a chosen starting fiber.
Reflection \(t\mapsto-\bar t\) preserves the phase since \(h_i(-\bar t)=1/\overline{h_i(t)}\).
The two open half-planes have equal weights and the fixed axis has weight zero.
A branch meeting the axis stays on it by uniqueness of the local inverse.

Changing variables from phase to arclength on these branches gives the first equality in (5), with the factor two from reflection and \(d\varphi/(2\pi)\) from circle probability.
This change can first be made on closed subintervals and then extended by increasing limits for nonnegative integrands.
Each omitted phase has only finitely many preimages.
Near a node on the cut, \(\nabla l(V)\) is bounded and \(|k(V)|=O(1+|\log|t-r_i||)\), which is integrable along each regular branch up to that point.
At infinity use the coordinate \(1/t\), in which the gradient norm times arclength is unchanged because the two length factors cancel.
Both potentials extend there.
This proves finiteness including at the exceptional phases in the sense of the integral.

<a id="angle"></a>
## The flux of the angular derivative

In plane coordinates write \(J=V_1\nabla V_2-V_2\nabla V_1\).
Harmonicity gives \(\operatorname{div}J=0\) on \(H^*\).
Where \(V\ne0\), differentiation of the polar angle gives \(\nabla\arg V=J/|V|^2\).
In particular \(|J|^2/|V|^2\le|\nabla V_1|^2+|\nabla V_2|^2\) there.
For a fixed \(l\) take the angle \(\theta\) counterclockwise from a ray of \(\ker l\), reduced modulo \(\pi\) into \((0,\pi)\) off the cut \(l(V)=0\).
Then
\[
             \operatorname{div}(\theta J)=|J|^2/|V|^2 .
\]

We give the integration details also for the piecewise harmonic calculation below.
On a bounded punctured region split along the specified arcs, integrate the divergence on the smooth pieces and add the outward fluxes from both sides of each interior arc.
This formula follows by integrating each coordinate derivative on intervals cut out by lines parallel to that coordinate axis.
For almost every such line there are finitely many transverse cuts, since each compact analytic arc can be split into finitely many monotone pieces for the transverse coordinate or has constant transverse coordinate.
The endpoint contributions integrate to the corresponding signed normal component times arclength by the graph parametrization.
On the truncated region the fields and their first partial derivatives on the open pieces are bounded.
For \(\theta J\) this follows from \(|\partial_a\theta\, J_b|\le |J|^2/|V|^2\) for either pair of coordinate indices and the gradient bound above.
For the median calculation each piece uses one of three smooth formulas extending to its closure.
Thus the integrations by intervals are absolutely convergent, and the traces described below give their endpoint terms.
The finitely many endpoints or crossings can also be deleted in disks whose boundary fluxes tend to zero.
This argument permits a common arc of several levels and uses just the two actual traces there.

At a regular point of the cut with \(V\ne0\), unimodularity gives
\[
          |J|=|k(V)|\,|\nabla l(V)| .
\]
Indeed \(l(V)\nabla k(V)-k(V)\nabla l(V)=\det(l,k)J\), where the determinant uses the two rows.
Here \(J/|J|\) points from the side with limiting angle \(\pi\) to the side with limiting angle zero, since the unreduced angle increases in that direction.
The total outward flux density from the two pieces is \(\pi|J|\).
At every common zero of the two potentials \(J=0\), and \(\theta J\) tends to zero by boundedness of \(\theta\).
This handles whole common arcs as well as isolated zeros.
The cut has area zero, and near common zeros away from nodes the gradient bound above controls the area integrand.
The imaginary axis has zero flux since \(V=0\) there.

Write \(G_{ij}=-\log q_{ij}\).
Taking the logarithm in (1) gives a scalar \(\lambda_i\) with
\[
 \sum_{j\ne i}G_{ij}w_j=\lambda_i w_i .
\]
For \(\rho=|t-r_i|\) put \(\ell_i=\log(2r_i/\rho)\).
The nonsingular terms are real analytic and
\[
        V=w_i(\ell_i+\lambda_i)+O(\rho),\qquad
        \nabla V=w_i\nabla \ell_i+O(1),                                \tag{7}
\]
where the second expression is componentwise.
The two leading vectors are parallel, so \(J=O(1+|\log\rho|)\).
The flux on the deleted circle tends to zero even when the cut ends at the node.
At infinity \(V=O(1/|t|)\) and \(\nabla V=O(1/|t|^2)\), so the outer flux also tends to zero.
Passing to the limit in the divergence integral by nonnegativity gives
\[
 \int_{H^*}|V|^2|\nabla\arg V|^2\,dA
     =\pi\int_{H^*\cap\{l(V)=0\}} |k(V)|\,|\nabla l(V)|\,ds .
\]
This proves (5) for every unimodular chart directly.

<a id="median"></a>
## The plane integral for the median

Put \(x=\alpha(V)\), \(y=\beta(V)\).
The median is odd and satisfies \(\Phi(a w)=a\Phi(w)\) for every real \(a\), since a reversal of order preserves the middle entry.
It is Lipschitz since changing all three entries by at most \(\delta\) changes their median by at most \(\delta\).
On \(H^*\) the function \(M\) is locally Lipschitz and equals one of \(0,x,y\) on each region cut out by \(x=0,y=0,x=y\).
The three defining linear forms are nonzero.
The open pieces cover the domain up to a set of area zero and determine the gradient almost everywhere.

On each piece the field
\[
           B=M\nabla M-2M\nabla Y+Y\nabla Y
\]
has divergence \(|\nabla(M-Y)|^2\), because \(M\) and \(Y\) are harmonic there.
The last two terms are continuous across all switches.
On \(x=0\) or \(y=0\) we have \(M=0\), so the first term has zero traces.
Whenever two switching levels coincide along an arc, \(x=y=0\) there and this same conclusion applies.
On \(x=y>0\) the median is locally the smaller entry.
With the normal pointing from \(x<y\) to \(x>y\), the two outward derivatives sum to \(|\nabla(x-y)|\).
On \(x=y<0\) the larger entry gives the negative of that sum.
Multiplication by \(M=x\) in both cases gives the total outward flux density \(|x|\,|\nabla(x-y)|\).
At critical points and intersections we use the [arc integration argument](#angle).
The rows \(l=\alpha-\beta,\ k=\alpha\) have determinant \(\det(\alpha,\beta)\).
Conversely any unimodular \(l,k\) arise by taking \(\alpha=k,\ \beta=k-l\).
By (5) the integral of the switching flux is \(2\pi e\,\mathcal I(l,k)\).

The field vanishes on the axis in the sense of traces since both \(M,Y\) vanish there and the derivatives on the pieces are locally bounded.
The outer flux tends to zero by the bounds at infinity in the [angular calculation](#angle).
At a node, (7) gives
\[
 M=c_i(\ell_i+\lambda_i)+O(\rho),\qquad
 Y=c_i\ell_i+\sum_{j\ne i}G_{ij}c_j+O(\rho).
\]
On each incident piece the two outward normal derivatives on the deleted circle equal \(c_i/\rho+O(1)\).
Indeed the three entries have leading coefficients \(0,\alpha(w_i),\beta(w_i)\) multiplying \(\ell_i+\lambda_i\).
For small \(\rho\) entries with distinct coefficients have their order fixed.
Every entry that can be chosen has coefficient \(c_i\), even in a tie, and its remaining term has bounded derivatives.
Thus \(B\) has outward normal component \(c_i(Y-M)/\rho+O(1+|\log\rho|)\).
The gradient difference is bounded near the node on each piece for the same reason.
After integrating the circles and passing to the limit we obtain
\[
 \frac1{2\pi}\int_{H^*}|\nabla(M-Y)|^2\,dA
 =e\,\mathcal I(l,k)+\sum_{i\ne j}G_{ij}c_ic_j-\sum_i\lambda_i c_i^2 .
                                                                    \tag{8}
\]
The double sum counts both orders.

For rational nodes with (1), the common cost is \(m(F)>0\) by [C1012 v1, (1)](Yin_C_G1012_v1.md#statement).
The positive switching integral therefore gives at least one regular point of \(x=y\) with \(x\ne0\) and \(\nabla(x-y)\ne0\).
If the plane energy in (8) vanished, continuity on the two open sides would give \(\nabla M=\nabla Y\) throughout each side near this point.
Smoothness of \(Y\) would force equal limits, contradicting the jump \(\pm\nabla(x-y)\ne0\).
This gives strict positivity.

<a id="finite"></a>
## Squared differences on the residue discs

Use rational nodes and (1).
Normalize \(v_p(p)=1\) and put \(\nu_{ij}=v_p(q_{ij})\).
Taking valuations gives
\[
                \sum_{j\ne i}\nu_{ij}w_j=\lambda_{p,i}w_i
\]
for a rational scalar \(\lambda_{p,i}\).
For the calculation at one prime this collinearity alone suffices.
Use the [tree of C1012 v2](Yin_C_G1012_v2.md#tree) with edges of length one before any subdivision.
Define \(V_p,Y_p\) to vanish at the root and have increments
\[
      \Delta_C V_p=W_C,\qquad
      \Delta_C Y_p=\sum_{z\in C}\Phi(s_z)
\]
from the parent into each nonroot \(C\).
At the leaf \(r_i\) their values are
\[
 \begin{aligned}
 V_p(r_i)&=(L_p-v_p(2r_i)+\lambda_{p,i})w_i,\\
 Y_p(r_i)&=(L_p-v_p(2r_i))c_i+\sum_{j\ne i}\nu_{ij}c_j .
 \end{aligned}                                                       \tag{9}
\]
Negation sends each disc to its opposite and negates every increment on the corresponding path.
In particular the values at \(-r_i\) are the negatives of those in (9).
Indeed common paths for distinct leaves have length \(v_p(z-z')\), so pairing the two signed leaves for \(j\ne i\) gives \(\nu_{ij}\), and the opposite leaf at the same index gives the subtraction \(v_p(2r_i)\).

Let \(M_p=\Phi(V_p)\).
For a nonroot disc \(C\), summing \(\det(s_z,V_p(z))=0\) over its leaves gives \(\det(W_C,V_p(C))=0\), since each edge strictly below \(C\) contributes \(\det(W_E,W_E)=0\) for the corresponding child disc \(E\).
Subtracting \(W_C\) also gives collinearity with the parent value.
Consequently
\[
                  \Delta_C M_p=\Phi(W_C).
\]
This follows from linearity on each whole line, also for an edge crossing zero or with both endpoints zero.
At every internal vertex with nonzero \(V_p\) all incident increments of \(V_p\) are collinear with that value.
Their incoming sum equals the outgoing sum by the partition into children, so the same conservation holds for \(M_p\).
At an internal vertex where conservation for \(M_p\) could fail, \(M_p\) itself vanishes.

For scalar functions \(A,B'\) vanishing at the root, expand \(\sum_C\Delta_C A\,\Delta_C B'\) by collecting the coefficients of \(A\) at each nonroot vertex.
The coefficient is the incoming increment of \(B'\) minus the sum of its outgoing increments.
All sums of increments below run over nonroot discs.
Using \(A=M_p\) with \(B'=M_p,Y_p\) in turn gives
\[
 \sum_C(\Delta_C M_p)^2
    =\sum_{z\in Z}M_p(z)\Phi(s_z)
    =\sum_C\Delta_C M_p\,\Delta_C Y_p.
\]
At leaves both incoming increments equal \(\Phi(s_z)\), and \(Y_p\) satisfies conservation at all internal vertices other than the root.
Taking \(A=B'=Y_p\) in the same expansion and using (9) now yields
\[
 \begin{aligned}
 D_p(\Phi)
 &=\tfrac12\sum_C(\Delta_C Y_p-\Delta_C M_p)^2\\
 &=\tfrac12\sum_{z\in Z}\Phi(s_z)(Y_p(z)-M_p(z))\\
 &=\sum_{i\ne j}\nu_{ij}c_ic_j-\sum_i\lambda_{p,i}c_i^2 .
 \end{aligned}                                                       \tag{10}
\]
The two signs cancel the factor \(1/2\), and the equal terminal terms cancel even at \(p=2\).
This also proves independence of the depth and the common integral scaling.

Each \(d_C\) is integral and \(d_{-C}=-d_C\).
A disc fixed by negation has discrepancy zero.
The factor \(1/2\) therefore leaves a sum of integer squares, one for each pair of distinct opposite discs.
For all but finitely many primes all signed nodes are distinct modulo \(p\), so every nonroot disc is a singleton with zero discrepancy.
Unique factorization of \(q_{ij}\) gives
\[
 \sum_p\nu_{ij}\log p=-G_{ij},\qquad
 \sum_p\lambda_{p,i}\log p=-\lambda_i,
\]
the second equality following by summation against \(w_j\) and \(w_i\ne0\).
Adding (10) with weights \(\log p\) to (8) proves (6).

<a id="binary"></a>
## The first possible contribution at a prime

At an internal disc \(C\) with \(V_p(C)\ne0\) the conservation just proved gives \(d_C=\sum_{E}d_E\), summing over children.
Suppose \(D_2(\Phi)=1\).
Just one pair \(C,-C\) has nonzero discrepancies, each of absolute value one.
The disc \(C\) is internal since singleton discrepancies vanish.
Its children have zero discrepancy, forcing \(V_2(C)=0\).
Its parent \(P\) also has zero voltage.
Indeed a parent fixed by negation has zero voltage by antisymmetry, including the root.
Otherwise \(-C\) has a different parent, so conservation at \(P\) with nonzero voltage would give \(0=d_P=d_C\).
It follows that \(W_C=0\).
There are at most two children modulo the next power of two, so their slopes are zero or an opposite pair.
Oddness gives \(\sum_E\Phi(W_E)=0\).
Since all \(d_E=0\), this gives \(d_C=0\), a contradiction.

For a check at three use the [local example of C1012 v2](Yin_C_G1012_v2.md#return) with \(r=(1,4,13)\), \(w_1=(-2,-2)\), \(w_2=(1,0)\), \(w_3=(0,1)\).
Here \(\nu_{12},\nu_{13},\nu_{23}\) are \(1,1,2\), respectively, and the valuation rows hold at three.
Take precisely \(\alpha(a,b)=a,\ \beta(a,b)=b\), so \(\Phi(a,b)=\operatorname{median}(0,a,b)\) and \((c_1,c_2,c_3)=(-2,0,0)\).
The disc \(1\bmod 3\) has \(W_C=(-1,-1)\) and \(d_C=-2-(-1)=-1\).
Its child \(4\bmod 9\) has \(W_C=(1,1)\) and \(d_C=0-1=-1\).
Their negatives give \(+1\) each and every other nonroot discrepancy is zero.
Thus \(D_3(\Phi)=2\).
The first global row product is \((7/10)^2\), so this checks only the local calculation.

<a id="lines"></a>
## Separating the lines of the charges

Suppose \(D_p(\Phi)=0\) for every prime and every unimodular median.
All increments agree, hence \(Y_p=M_p\).
At the leaves, (9) then gives
\[
           \sum_{j\ne i}\nu_{ij}\Phi(w_j)=\lambda_{p,i}\Phi(w_i).   \tag{11}
\]
Ordinary linear forms satisfy (11) by the valuation rows.

On the finitely many represented lines the restrictions of these medians and linear forms span all functions linear on each individual line.
To prove this choose a primitive representative for each line.
For a line different from both axes choose signs of the coordinate axes so its representative has positive coordinates \((a,b)\) in that quadrant.
Since \(a,b\) are coprime, multiplication by \(b\) permutes the residue classes modulo \(a\).
Choose \(1\le s\le a\) with \(sb\equiv1\bmod a\), taking \(s=1\) if \(a=1\), and set \(t=(sb-1)/a\).
Then \(0\le t<b\), and \(u=(s,t), v=(a-s,b-t)\) are nonnegative vectors with determinant one and sum \((a,b)\).
The dual basis in the original coordinates is integral unimodular.
Its median is one at the chosen representative and zero outside the open cone of \(u,v\) and its negative.
Any other primitive representative in these cones has strictly larger sum of absolute coordinates, since after orientation it is \(i u+j v\) with positive integers \(i,j\) and at least one greater than one.
These medians vanish on the axes.
Starting with the largest coordinate sum and subtracting already isolated values therefore isolates each line other than the axes.
The two coordinate forms, corrected on all lines other than the axes, handle any represented axes.
Real linear combinations preserve (11).

Fix a represented line \(L\) with primitive generator \(u_L\), write \(w_j=z_j u_L\) on it and let \(n_L\) count these nodes.
Use in (11) the function taking \(z_j u_L\) to \(z_j\) and vanishing on the other lines.
Summing with weights \(\log p\) shows that
\[
       B_L(t)=\sum_{w_j\in L}z_j\log\left|\frac{t-r_j}{t+r_j}\right|
\]
vanishes at all \(n-n_L\) nodes off \(L\).
It also vanishes at zero and in the limit at positive infinity.
Its derivative
\[
                B_L'(t)=\sum_{w_j\in L}\frac{2z_j r_j}{t^2-r_j^2}
\]
has at most \(n_L-1\) positive zeros.
The common numerator in \(t^2\) has degree at most \(n_L-1\) and is nonzero by the distinct simple poles with nonzero residues.
Of the \(n-n_L+1\) intervals between the specified zeros, at most \(n_L\) contain a singularity of \(B_L\).
Each remaining interval contains a derivative zero by the interior extremum property for equal endpoint values, using \(1/t\) as coordinate on the last interval.
Thus \(n-2n_L+1\le n_L-1\), or \(3n_L\ge n+2\).
Three distinct lines would require more than \(n\) nodes, proving \(N=2\).

Conversely if \(N=2\), a linear form agrees with \(\Phi\) on both lines by prescribing its values on two independent generators.
Every nonzero slope \(W_C\) lies on a represented line.
Indeed an open portion of its edge has nonzero voltage collinear with the slope, and the corresponding component of nonzero voltage contains a leaf on that line by the [component argument of C1012 v2](Yin_C_G1012_v2.md#tree), extending the terminal depth if needed.
Thus the same linear form computes \(\Phi(W_C)\), so every \(d_C=0\).

<a id="descent"></a>
## Passing to a parameter of covering degree one

For rational nodes apply [Mil22, Kea Books, Theorem 9.19 and Lemma 9.24, pp. 153–154](../audits/literature/Mil22/readme.md#subfield) to \(\mathbb Q\subsetneq\mathbb Q(f,g)\subseteq\mathbb Q(t)\).
I checked the statements for an arbitrary ground field and use them without a review of the book's proofs.
The [two-generator proof in C977 v1](Yin_C_G0977_v1.md#parameter) checked in [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding) also applies over \(\mathbb Q\), since the common polynomial gcd, separability and the tower law there require no algebraic closure of the ground field in characteristic zero.
Thus \(\mathbb Q(f,g)=\mathbb Q(s)\) for some \(s\in\mathbb Q(t)\).
The involution \(t\mapsto-t\) inverts \(f,g\) and acts nontrivially on this field since \(f\) is nonconstant.
Its image of \(s\) generates the same field, hence has degree one in \(s\) by the degree formula.
The resulting rational fractional linear involution fixes the rational point \(s(\infty)\) by evaluation on the projective line.
Move that point to infinity over \(\mathbb Q\).
An affine nonidentity involution has the form \(s\mapsto b-s\), so subtracting \(b/2\) gives
\[
           s(\infty)=\infty,\quad s(-t)=-s(t),\quad
           f=f_0(s),\quad g=g_0(s),\qquad f_0,g_0\in\mathbb Q(s).
\]
The rational expressions in both directions also give \(\mathbb C(f,g)=\mathbb C(s)\), so the degree of \(s(t)\) is \(e\).

Since \(s(\infty)=\infty\), the two functions downstairs have value one at infinity.
The identities \(f_0(-s)=1/f_0(s)\) and \(g_0(-s)=1/g_0(s)\) follow by substituting the transcendental element \(s(t)\).
At zero and infinity their orders vanish since negation fixes the point and inversion reverses orders.
Every point with nonzero order vector has a preimage under \(s\), since the homogeneous fiber equation has positive degree over \(\mathbb C\) with no base point.
At any preimage the order vector is multiplied by the positive local degree, by substitution of a power times a nonvanishing factor in local coordinates.
Consequently all such preimages are signed nodes, and every signed node occurs this way.
All marked points downstairs are therefore rational as images of rational points under \(s\) and come in opposite pairs with opposite orders.
Taking the positive members with their order vectors gives exactly the original product form for \(f_0,g_0\), since the divisors determine the functions up to constants fixed at infinity.
This preserves \(N\) and spanning.
The relation ideals agree by transcendence of \(s\), and \(\mathbb Q(f_0,g_0)=\mathbb Q(s)\) gives covering degree one also over \(\mathbb C\).

Condition (1) descends as well.
At a positive node with order vector \(w=(a,b)\) the character \(f^{-b}g^a\) has order zero and its absolute value is precisely the row product, since the exponent at \(j\) is \(\det(w,w_j)\).
At the negative node the analogous character with the negative order vector gives the same absolute value by inversion.
For a downstairs order vector \(w\) and local degree \(d\), the upstairs character attached to \(dw\) is the pullback of the \(d\)-th power of the downstairs character.
Evaluating the regular nonzero values gives the downstairs row by taking the positive \(d\)-th root.

<a id="bound"></a>
## The lower bounds

Suppose \(N\ge3\) and (1) holds for rational nodes.
Apply (6) to the descended parametrization.
By the [separation of the lines](#lines) some median has a positive \(D_p\).
For \(p=2\) it contributes at least \(2\log 2\) by the [binary calculation](#binary), and for \(p\ge3\) at least \(\log 3\).
Strict positivity of the plane term gives (3).
Without assuming (1), a measure below \(\log 2\) forces (1) by [C1012 v1, (2)](Yin_C_G1012_v1.md#faces).
This proves the second assertion in (2).

If \(N=2\) and \(m(F)<\log 2\), the same necessity and [C1012 v2](Yin_C_G1012_v2.md#faces) give a two-dimensional polygon with exactly two opposite pairs of edge normals.
It is a parallelogram since opposite edges are parallel.
Choose one edge vector \(b\) and an integral normal \(u\) to the adjacent edge with \(u\cdot b>0\).
The full width is \(W_u=u\cdot b\).
The primitive equation is integral and irreducible over \(\mathbb Q\) with two-dimensional support, so [C954 v1, (14)](Yin_C_G0954_v1.md#width) applies with no coefficient variables, as checked in [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding).
It gives \(m(F)\ge1/(32(3+1))=1/128\).
Since \(\log 2>1/128\), this finishes (2).

<a id="example"></a>
## Small projected integrals for real nodes

Set \(G(s)=\log((1+s)/(1-s))\) for \(0<s<1\).
Choose even positive integers \(j\to\infty\) and \(s\to0\) with \(G(s)/G(s^2)=j\).
Indeed the ratio is continuous and asymptotic to \(1/s\), so it crosses \(j\) between \(1/(2j)\) and \(2/j\) for large \(j\).
Take
\[
     r=(s,1,1/s),\qquad w_1=(1,0),\quad w_2=(0,1),\quad w_3=(-1,-j).
\]
Here \(G_{12}=G_{23}=G(s)\), \(G_{13}=G(s^2)\), and the corresponding determinants are \(1,1,-j\).
Thus all three rows hold.
The degrees of \(f,g\) are \(2,j+1\) by the pole orders, so \(e\) divides both by the degree formula and equals one.

Use \(l=(1,0), k=(0,1)\).
Within \(H^*\) equality of \(|h_1|\) and \(|h_3|\) reduces to \(|t|^2=1\) by cross multiplication and \(\Re t>0\).
On this semicircle omit the node \(t=1\).
For \(t=\exp(i\theta)\) and \(0<|\theta|<\pi/2\) we have
\[
 \begin{aligned}
 |\nabla\log|f||&=\left|\frac{2s}{t^2-s^2}
                   -\frac{2/s}{t^2-1/s^2}\right|
                \le\frac{4s}{1-s^2},\\
 |\log|g||&\le \big|\log|\tan(\theta/2)|\big|+jG(s).
 \end{aligned}
\]
Indeed \(|h_2|=|\tan(\theta/2)|\) and
\[
   G_3=\tfrac12\log\frac{1+s^2+2s\cos\theta}{1+s^2-2s\cos\theta}
        \le G(s).
\]
Here \(jG(s)=G(s)^2/G(s^2)\to2\) and the logarithmic singularity is integrable.
Thus (5) gives the upper bound \(O(s)\).
For a matching positive lower bound, take a fixed small closed interval of positive angles where \(-\log|\tan(\theta/2)|>4\).
There \(|\log|g||\ge 4-jG(s)>1\) for small \(s\).
The displayed gradient divided by \(s\) tends uniformly there to \(2|t^{-2}+1|=4\cos\theta>0\).
Hence all projections have the same value bounded above and below by positive constant multiples of \(s\).
The nodes cannot all be rational for sufficiently large \(j\) by (3) and the equality of the projected cost with \(m(F)\) in the rational case.

<a id="limits"></a>
## Scope of the obstruction

The real example concerns only the analytic integrals (4) and (5).
It makes no assertion about the leading coefficient or conjugate components of an integral equation for those parameters.
The rational bound excludes a sequence of the specified primitive curves with positive measures tending to zero.
A reduction from unrestricted univariate polynomials of small positive measure to these curves remains unavailable here.

## Assessment history

### Decision uniform-rational-gap

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:34 |
| status | proved |
| reason | I adopt (2) through (6), the assertions about finite discrepancies and the real example after R3067 and R3068. I checked the flux with both signs of the median, the cancellation of the regular parts on the small circles, the normalization of the two half-planes and of both signs of the rational nodes, and the exclusion of a unit discrepancy at two. Descent preserves the order directions and the row conditions and removes the covering multiplier before the lower bound. The real family only controls projected integrals. These results rule out the proposed rational construction at any number of directions. They supply no general reduction from all integer polynomials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1012 v4](#statement) | Rational nodes in this two-dimensional parametrization have measure at least 1/128. With three or more lines the lower bound is log two, and under the simultaneous equations the measure exceeds log three. The analytic formula and the real example specify why finite places matter. |
| argument | [Monomial charts](#charts) | Leading coefficients and the whole fiber count. |
| argument | [Level curves](#arcs) | Handling critical points and the change to the phase variable. |
| argument | [Angular formula](#angle) | Flux along a cut and its normalization for real nodes. |
| argument | [Median](#median) | Plane energy and the sign of the interior term. |
| argument | [Finite places](#finite) | Integer sums of squares from the residue discs. |
| argument | [The prime two](#binary) | Exclusion of a single discrepancy of size one. |
| argument | [Line projections](#lines) | Separating the lines and counting distinct real zeros. |
| argument | [Covering degree](#descent) | An exact rational parameter of degree one and the row products. |
| argument | [Lower bounds](#bound) | Choice of a nonzero finite term or a full width. |
| argument | [Real example](#example) | Small integrals and equality of the different projections. |
| argument | [Scope](#limits) | Arithmetic hypotheses and the limits of the example. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#cost) | Integral of the complete fiber. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#tree) | Voltage collinearity and components. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#equation) | Unimodular charts. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#faces) | Vanishing face measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus convention and integrability. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable calculation. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#statement) | Positive cost and geometric obstruction. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#subfield) | Subfield and degree formulas. |
| dependency | [C977 v1](Yin_C_G0977_v1.md#parameter) | Rational common parameter. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#faces) | Row necessity. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#width) | Bound at a full edge width. |
| support | [C1012 v2](Yin_C_G1012_v2.md#return) | Return to zero at three. |
| support | [R3052](../audits/reviews/Yin_R_G3052_v1.md#finding) | Prior projection review. |
| support | [R3058](../audits/reviews/Yin_R_G3058_v1.md#finding) | Prior face and tree review. |
| support | [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding) | Prior common parameter review. |
| support | [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding) | Width review. |
| review | [R3067](../audits/reviews/Yin_R_G3067_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3068](../audits/reviews/Yin_R_G3068_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-rational-gap)
