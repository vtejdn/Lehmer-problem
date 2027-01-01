---
author: Yin
---

# Radial cuts for the three branches of an integral cubic

<a id="origin"></a>
## Which conjugates can one branch omit?

At 2027-01-01T15:40 UTC I began this proof draft for Sheng Yin after investigating the [cubic in S97](../strategies/Yin_S_G0097.md#mechanism) as a strategy delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether one Taylor branch could use so few of the [radial slits in C855 v2](Yin_C_G0855_v2.md#argument) that its integrality would give a contradiction.
The analytic obstruction below applies separately to all three branches and excludes the proposed cubic when the original polynomial has just one exterior root.
The argument assumes the polynomial identity throughout and uses no result on its arithmetic construction.

<a id="statement"></a>
## Necessary conditions on the moving branches

Use natural logarithms, \(u_+=\max(u,0)\), \(\log^+r=(\log r)_+\) for \(r>0\) and normalized arclength \(\lambda=d\theta/(2\pi)\) on the unit circle.
For a nonzero polynomial use the [integral normalization of Den09, arXiv:0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope)
\[
 m\left(c\prod_j(X-z_j)\right)
 =\int\log\left|c\prod_j(X-z_j)\right|\,d\lambda
 =\log|c|+\sum_j\log\max(1,|z_j|).
\]
The last equality follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing the monomial factor at zero.
It counts multiplicities and allows zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with \(P(0)=1\), roots \(\Omega\) and \(\mu=m(P)>0\).
Assume \([\mathbb Q(x^n):\mathbb Q]=d\) for \(x\in\Omega\) and every integer \(n\ge1\).
These hypotheses hold eventually on any shrinking sequence of [strict degree records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
We use that reduction only to identify the application to records.
Put
\[
 P_j(X)=\prod_{x\in\Omega}(1-x^jX),\qquad D_0=P_2P_4,\qquad
 \Lambda=\{x^j:x\in\Omega,\ j=2,4\},\qquad
 E_2=\sum_{x\in\Omega}(\log^+|x|)^2 .
\]
Let \(U,W,B\in\mathbb Z[X]\) satisfy
\[
 U^3-27W^2=D_0B^2,\qquad U(0)=B(0)=1,\qquad W(0)=0,\qquad
 \gcd_{\mathbb Q[X]}(U,W)=1.                                      \tag{1}
\]
Suppose \(Y^3-UY+2W\) is irreducible over \(\mathbb Q(X)\).

Label the germs \(Y_s\) at \(X=0\) by their values \(s\in\{0,1,-1\}\), writing \(Y_+,Y_-\) for the last two.
All three belong to \(\mathbb Z[[X]]\), as do \(Y_0/2\) and \((Y_+-Y_-)/2\).
The finite branch points in the \(X\)-plane are exactly \(\xi_p=1/p\) for \(p\in\Lambda\), with transposition monodromy generating \(S_3\).

Use the [meridians based at zero](#paths) approaching each ray from a fixed side and denote their permutations by \(\tau_p\).
For each sheet \(s\) and each direction in the \(z=1/X\) plane, take the point \(p\in\Lambda\) of largest modulus on that ray with \(\tau_p(s)\ne s\), omitting the ray if there is none.
Write \(A_s\) for this selection.
For any finite \(A\subseteq\Lambda\) and \(0\le\rho\le1\) set
\[
 H_\rho(A)=\{|z|\le\rho\}\cup\bigcup_{p\in A}[0,p],\qquad
 k(A)=|A|,\quad a(A)=\sum_{p\in A}\log^+|p|,\quad
 b(A)=\sum_{p\in A}(\log^+|p|)^2 .
\]
Here \([0,p]\) is the closed straight segment.
The germ \(Y_s(1/z)\) at \(z=\infty\) has single-valued holomorphic continuation throughout \(\widehat{\mathbb C}\setminus H_\rho(A_s)\).
Conversely, if a union of the same disk with finitely many closed radial segments from zero allows such continuation on its complement, it contains \(H_\rho(A_s)\).

For \(A=A_s\), abbreviate \(k=k(A),a=a(A),b=b(A)\).
There is a point of modulus greater than one in \(A\).
For all \(t\ge0\),
\[
 \begin{aligned}
 0\le\log\operatorname{cap}H_0(A)
 &\le\log\operatorname{cap}H_{e^{-t}}(A)\\
 &\le -t+2\sum_{p\in A}\log\cosh\frac{(t+\log|p|)_+}{2}\\
 &\le -t+\frac{kt^2+2at+b}{4},\qquad
                   kb\ge(2-a)_+^2 .
 \end{aligned}                                                       \tag{2}
\]
In particular the sum over the three sheets satisfies
\[
 0\le\sum_s\log\operatorname{cap}H_{e^{-t}}(A_s)
 \le -3t+dt^2+6\mu t+10E_2 \qquad(t\ge0).
\]
Let \(E_{\rm nr}\) denote the part of \(E_2\) from nonreal roots, and let \(r_2\) be the second largest \(\log|x|\) among real roots with \(|x|>1\), or zero if there are fewer than two.
The three branches together and the first two points on the positive ray give respectively
\[
 \boxed{dE_2\ge\frac9{40}(1-2\mu)_+^2},\qquad
 \boxed{d(10E_{\rm nr}+8r_2^2)\ge(1-3\mu)_+^2}.                    \tag{3}
\]
If \(P\) has exactly one root outside the unit circle, no such irreducible cubic exists for any \(\mu>0\).

Measure angular distances in radians on \(\mathbb R/(2\pi\mathbb Z)\).
Let \(g_j\) be the successive cyclic gaps between directions in \(A\), including a single gap of \(2\pi\) for one direction.
Put
\[
 \delta_A(\theta)=\min_{p\in A}
    \big(\operatorname{dist}(\theta,\arg p)+(-\log|p|)_+\big).
\]
Then
\[
 \frac1{8\pi}\sum_j g_j^2
 \le\int\delta_A\,d\lambda
 \le16\log\operatorname{cap}H_1(A)\le4b .                            \tag{4}
\]

For any finite nonempty family of \(N\) such cubics with the same \(P\), identify the three labels in each coordinate with \(\mathbb F_3\) by reduction modulo three.
Use the same meridians in all coordinates.
Write \(c_p\in\mathbb F_3^N\) for the tuple of labels fixed by the respective transpositions at \(p\), \(V\) for the affine span of all \(c_p\), and \(r=\dim V\).
For each affine hyperplane \(L\) of \(V\), select on each ray the outermost \(p\) with \(c_p\notin L\), again omitting empty directions.
The resulting set \(A_L\) satisfies (2) and (4) and contains a point outside the unit circle.
In particular the \(c_p\) with \(|p|>1\) affinely span \(V\), and \(1\le r\le 2d-1\).
If \(0<\mu<1/3\), then
\[
 r(2-6\mu)^2\le9(2d-r)\mu^2,\qquad
 r\le\frac{9d\mu^2}{2(1-3\mu)^2}.                                    \tag{5}
\]

<a id="germs"></a>
## Integral germs and local ramification

The powered lists each have \(d\) distinct members by the degree hypothesis.
They are disjoint by the [orbit separation used in C858 v1](Yin_C_G0858_v1.md#all-place-hankel-budget).
Indeed an intersection would identify two full conjugacy classes, whose maximum moduli are \(R^2\) and \(R^4\) for \(R=\max_{x\in\Omega}|x|>1\).
Thus \(D_0\) has \(2d\) simple zeros.
The \(P_j\) have integer coefficients by symmetry.

The [congruence in C860 v2](Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) uses Dim19, arXiv:1912.12545v1, Lemma 2.1, pp. 3–4, for the monic integral input.
It gives \(P_4-P_2\in4X\mathbb Z[X]\).
To see the integrality of the sign chosen in [C855 v2, before (SC9)](Yin_C_G0855_v2.md#argument), solve
\[
 J+J^2=(P_4-P_2)/(4P_2),\qquad J(0)=0.
\]
Recursion gives \(J\in X\mathbb Z[[X]]\) and \(S=P_2(1+2J)\) satisfies \(S^2=D_0,\ S(0)=1\).

The three roots at zero are simple and hence determine unique holomorphic germs.
The zero branch has the form \(Y_0=2Z\) where \(UZ=4Z^3+W\) determines \(Z\in X\mathbb Z[[X]]\) recursively.
Dividing by \(Y-2Z\) gives the quadratic \(Y^2+2ZY+4Z^2-U\).
Its roots are \(Y_\pm=-Z\pm T\) with \(T(0)=1\) and \(T^2=U-3Z^2\).
The product \((Y_0-Y_+)(Y_0-Y_-)\) is \(12Z^2-U\) by differentiation in \(Y\).
Hence the cubic discriminant is
\[
 4T^2(12Z^2-U)^2=4(U^3-27W^2)=4D_0B^2.
\]
Since \(U-12Z^2\) has constant term one, it is invertible in \(\mathbb Z[[X]]\).
The constant terms determine the sign in
\[
 T=\frac{BS}{U-12Z^2}\in\mathbb Z[[X]],\qquad
 (Y_0-Y_+)(Y_0-Y_-)(Y_+-Y_-)=-2BS .                               \tag{6}
\]
The differences \(Y_0-Y_\pm\) have odd constant term, so their halves fail integrality.

A triple root at any finite point would be zero by the missing quadratic term, forcing \(U=W=0\) there.
Coprimality excludes this.
At a discriminant zero the simple root therefore splits off holomorphically, and its differences from both remaining roots are units locally.
The cubic discriminant is the quadratic discriminant times the square of the derivative of the cubic in \(Y\) at the simple root.
The two discriminants thus have the same order.
Completing the square gives two holomorphic germs for even order and two germs interchanged by a circuit for odd order.
This proves the local assertion, including zeros of \(B\) on \(D_0=0\).
At a collision of even order the two germs are distinct as functions and continuation follows the germ even when the values agree.

<a id="paths"></a>
## Based meridians and the least radial cut

Work first in the finite \(X\)-plane with the germs at zero.
Choose disjoint narrow angular sectors away from the origin about the distinct rays through the \(\xi_p\).
For a point \(\xi_p\), travel radially from zero at a small angular displacement on the chosen side of its ray, then along the circle of radius \(|\xi_p|\) towards \(\xi_p\).
Stop on a sufficiently small circle centered at \(\xi_p\), go once around it positively and return by the reverse path.
This defines the meridian used for \(\tau_p\).
Take the small circle inside the sector, disjoint from the initial radial path and enclosing no other branch point.
Shrinking the sector, displacement and circle on this side preserves the permutation by deformation of the path.
One can use reflected approaches on conjugate nonreal rays.
Conjugation fixes all three initial values and reverses the circuit, which leaves the transposition unchanged.

Local holomorphic labeling away from the \(\xi_p\) gives continuation along every path there.
Indeed at any other point all three roots are represented on a neighborhood by distinct holomorphic germs, as just shown even at crossings.
On overlaps a germ determines its matching label uniquely by analytic identity.
Subdividing a path into such neighborhoods gives continuation, and subdividing a homotopy into small rectangles in the same neighborhoods gives invariance under deformation with fixed ends.

Inverting \(z=1/X\) takes the complement of the closed disk of radius \(\rho\) on the sphere to \(|X|<1/\rho\), with \(X=0\) corresponding to \(z=\infty\).
For \(\rho=0\) this means the whole finite plane.
When \(|p|>\rho\), the segment to \(p\) removes the part of its inverted ray starting at \(\xi_p\) and going out to the boundary.
For \(|p|\le\rho\) it removes nothing further.
All these slit domains contain zero and contract to it radially.
We make no assumption on a germ at \(X=\infty\), which corresponds to the excluded point \(z=0\).

Initially slit every ray from its first branch point in the open \(X\)-disk outwards.
The chosen germ is single valued there by radial contraction and the path argument above.
On a ray consider the first branch point still on the slit and inside the disk.
The germ approaching on the chosen side has a local single-valued continuation about this point precisely when its based meridian fixes the initial germ.
For a root this means that the continuation is the simple root.
For the local criterion, transport the germ along the approach path and undo the transport on the return path.
The resulting test is invariance of the transported germ under the circuit, which generates the loops of a punctured disk by radial retraction onto a circle.
More generally, for a polynomial in finitely many of the root germs, being fixed gives a single-valued function on a small punctured disk.
The roots are locally bounded by the monic equations, so the puncture is removable.

When the meridian fixes the germ, the local continuation agrees with the previous function on the whole small disk cut outwards from the point, since that slit disk is connected and they agree on the approach side.
The two sides therefore glue through the point and along the interval up to the next branch point or the boundary.
Indeed matching germs continue identically through overlapping neighborhoods of every compact subinterval free of branch points.
This argument works successively on all rays, since the approach paths stay within their sectors and the part already crossed is holomorphic.
It also shows that the first point moving a given germ is independent of the side used after all preceding points have been crossed.
If the meridian moves the germ, the path and its small circuit would lie in any proposed finite radial slit domain leaving this point in the interior, after narrowing the approach to avoid additional slit directions.
Single-valued continuation there is impossible.
These two implications prove minimality by inclusion for every \(\rho\), including points on the disk boundary, which are already excluded.

If every \(\tau_p\) fixed one sheet, taking \(\rho=0\) would give an entire root in \(X\).
Where \(|Y|\ge1\) the equation implies \(|Y|^2\le |U|+2|W|\), so polynomial growth and the Taylor coefficient bounds on arbitrarily large circles make this root a polynomial.
Its coefficients are integers by the calculation of the germs, contradicting irreducibility.
There are therefore at least two distinct transpositions, which generate \(S_3\).
In particular each root has nontrivial continuation around some loop and is nonrational.

For distinct labels \(i,j,k\), the product \(Y_iY_j=Y_k^2-U\) has the same stabilizer as \(Y_k\).
Indeed two distinct roots cannot be identically opposite since that would give an identically zero third root, contradicting irreducibility.
Every transposition changes \(Y_i-Y_j\), and every transposition changes the sign of the last product in (6).
More generally a nonrational polynomial expression in the roots with coefficients in \(\mathbb Z[X]\) cannot be fixed by two distinct transpositions.
Otherwise the same gluing and growth arguments give an entire polynomial.
Thus such expressions can omit at most the meridians fixing a single common label.

<a id="capacity"></a>
## The determinant for a specified germ

Let \(F(X)=\sum_{n\ge0}f_nX^n\in\mathbb Z[[X]]\) be a nonrational holomorphic germ with the continuation just proved for a set \(A\) of selected points.
For now take \(F=Y_s\) and \(A=A_s\).
Write
\[
 \Delta_h=\det(f_{i+j+1})_{0\le i,j<h}.
\]
There are arbitrarily large \(h\) with \(\Delta_h\ne0\).
This is the [leading Hankel criterion used in C858 v1](Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs), BNZ22, arXiv:2205.02145v3, Section 2.2, pp. 5–6, Corollary 2.3, applied over \(\mathbb Q\) to \((F-F(0))/X\).
The source determinant \(\Delta_{0,h-1}\) for this series is exactly \(\Delta_h\).

For completeness let \(\mathcal L(X^i)=f_{i+1}\) define a linear functional on \(\mathbb Q[X]\).
Set \(\Delta_0=1\).
If \(\Delta_n\ne0\), there is a unique monic polynomial \(Q\) of degree \(n\) with \(\mathcal L(QX^i)=0\) for \(0\le i<n\).
If all these moments vanished for \(i\ge n\) as well, the coefficients would satisfy the recurrence given by \(Q\), making \(F\) rational.
Take the first \(q\ge n\) with \(\mathcal L(QX^q)\ne0\).
Use the basis of polynomials of degree at most \(q\) consisting of the monomials of degree below \(n\) followed by \(Q,XQ,\ldots,X^{q-n}Q\).
The two blocks for the bilinear form \(\mathcal L(fg)\) are orthogonal since every mixed moment is \(\mathcal L(QX^i)\) for some \(i\le n-1+q-n<q\).
In the second block \(\mathcal L(Q^2 X^{i+j})\) vanishes for \(i+j<q-n\) and equals \(\mathcal L(QX^q)\) at equality.
This block is nonsingular by reversing the columns, proving \(\Delta_{q+1}\ne0\).

Fix \(t\ge0\), put \(K=H_{e^{-t}}(A)\) and use the [capacity normalization of C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) from Dim19, arXiv:1912.12545v1, Section 3, pp. 12–13.
In particular capacity agrees with transfinite diameter and, for this simply connected exterior, with the leading coefficient of its normalized exterior map.
On a positively oriented analytic Jordan curve \(\Gamma\) enclosing \(K\) in the continuation domain,
\[
 f_{j+1}=\frac1{2\pi i}\int_\Gamma F(1/z)z^j\,dz .
\]
The coefficient follows by deformation to a large circle.
Using [C855 v2, (SC6)–(SC7)](Yin_C_G0855_v2.md#argument) gives
\[
 |\Delta_h|\le \frac1{h!}
 \left(\frac{\operatorname{length}(\Gamma)\sup_\Gamma |F(1/z)|}{2\pi}\right)^h
 \max_{z_i\in\Gamma}\prod_{i<j}|z_i-z_j|^2
\]
with \(h\) points in the maximum.
This expands two Vandermonde determinants and permutes the integration variables as in [For19, arXiv:1806.10411v1, p. 2, (1.7)](../audits/literature/For19/readme.md#edition).
On the nonzero indices the left side is at least one.
The maximum raised to \(1/(h(h-1))\) tends to \(\operatorname{cap}\Gamma\) as \(h\) tends to infinity.
With \(F,K,\Gamma\) fixed, divide logarithms by \(h^2\) and pass to the limit in the upper bound along those indices to get \(0\le\log\operatorname{cap}\Gamma\).
For images of circles of radius \(R>1\) under the normalized map from the exterior unit disk to the exterior of \(K\), the capacity of the image curve equals \(R\operatorname{cap}K\) by scaling the leading coefficient.
Letting \(R\downarrow1\) proves \(\log\operatorname{cap}K\ge0\).

Each \(H_\rho(A)\) is compact as a finite union of closed bounded sets.
In particular \(H_1(A)\) contains all \(H_{e^{-n}}(A)\), which decrease to \(H_0(A)\) as the integer \(n\) tends to infinity.
By the [decreasing compact argument in C855 v6, (AC4)](Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence), \(\operatorname{cap}H_0(A)\ge1\).
Indeed for each fixed number of points one can extract a converging subsequence of maximizing tuples in the corresponding power of \(H_1(A)\).
Its limit lies in the same power of \(H_0(A)\) and gives convergence of the finite transfinite diameters.
For each \(n\) the finite diameters decrease to \(\operatorname{cap}H_{e^{-n}}(A)\ge1\) as the number of points increases, so each limiting finite diameter on \(H_0(A)\) is at least one.
Taking the number of points to infinity proves the assertion.

For the upper bound apply [C855 v2, (SC1)–(SC2)](Yin_C_G0855_v2.md#argument) to the common disk of radius \(e^{-t}\).
The increase in log capacity for a single slit of logarithmic length \(v\) is \(2\log\cosh(v/2)\), and the sum of these increases bounds the increase for their union.
Here \(v=(t+\log|p|)_+\), so every neutral or contracting point of \(A\) outside that disk is included.
Integrating \(\tanh u\le u\) for \(u\ge0\) gives \(2\log\cosh(v/2)\le v^2/4\).
Using \(v\le t+\log^+|p|\) now yields the quadratic in (2).
It forces \(k>0\) and \(b>0\), since \(b=0\) gives \(a=0\) and a negative upper bound for small positive \(t\).
Taking \(t=(2-a)_+/k\) proves (2).

<a id="real"></a>
## Adding the three inequalities and crossing the real points

Every \(p\in\Lambda\) moves two labels and therefore occurs in at most two of the sets \(A_s\).
Over the full \(\Lambda\) the count, sum of positive log radii and sum of their squares are \(2d,6\mu,20E_2\), respectively.
Writing \(k_s=k(A_s)\), \(a_s=a(A_s)\), \(b_s=b(A_s)\), we have \(\sum_s k_s\le4d\), \(\sum_s a_s\le12\mu\) and \(\sum_s b_s\le40E_2\).
Adding the three quadratics in (2) gives the asserted bound on the sum of log capacities.
Allowing separate values of \(t\) in (2) and applying Cauchy–Schwarz gives
\[
 (6-12\mu)_+\le \sum_s(2-a_s)_+
 \le\sum_s\sqrt{k_s b_s}
 \le\sqrt{\left(\sum_s k_s\right)\left(\sum_s b_s\right)}
 \le\sqrt{4d\cdot40E_2}.
\]
Squaring gives the first bound of (3).

A nonreal \(x\) cannot have \(x^2\) or \(x^4\) real since its conjugate would have the same power.
All real powered points are positive.
If there is a real exterior root, take the two largest positive real powered points outside the circle.
Their inverses \(\xi_1<\xi_2\) are the first two branch points on the positive \(X\)-axis starting from zero.
Choose the initial sheet \(s\) reaching the simple root at \(\xi_1\) by continuation along that axis.
Any preceding zeros of \(B\) are holomorphic crossings.

The coefficients are real and \(D_0<0\) between \(\xi_1\) and \(\xi_2\), by simplicity and \(D_0(0)=1\).
Away from zeros of \(B\) the discriminant there is negative, so exactly one root is real.
Indeed three distinct real roots have positive discriminant, and for a nonreal pair the squared difference of the pair is negative while the product of the other two squared differences is positive.
Near a zero of \(B\) in the interval the simple root is real by conjugation and uniqueness.
It stays real and simple on a neighborhood and coincides with the unique real root on both punctured sides.
The same reasoning from the inside of the interval identifies the real root with the simple root at each endpoint.
Thus this sheet crosses both \(\xi_1,\xi_2\), so neither point moves it in the radial test.

Every remaining positive log radius on that ray is at most \(4r_2\), since only the real root of largest modulus among real roots could supply larger values and it supplies at most two.
The ray contributes at most one point to \(A_s\).
If there is no real exterior root, use any sheet.
In either case
\[
 (2-6\mu)_+^2\le k_s b_s\le 2d\big(20E_{\rm nr}+16r_2^2\big),
\]
which proves the second bound of (3).
A unique exterior root must be real by conjugation.
Then \(b_s=0\), contradicting the strict positivity in (2) independently of the size of \(\mu\).

<a id="angles"></a>
## Angular gaps and points inside the circle

For \(A\) as in the determinant argument put \(K=H_0(A)\), \(E=H_1(A)\), \(c=\log\operatorname{cap}K\), \(l=\log\operatorname{cap}E\).
By (2), \(0\le c\le l\le b/4\).
Take the equilibrium probabilities \(\nu,\omega\) of \(K,E\) and use
\[
 I(\eta,\sigma)=\iint\log(1/|z-w|)\,d\eta(z)d\sigma(w),\qquad
 I(\eta)=I(\eta,\eta).
\]
Both compacts support probabilities of finite energy, for instance normalized length on any nondegenerate segment in \(K\).
The [minimum and equilibrium identities in C855 v7, (5)](Yin_C_G0855_v7.md#energy) give
\[
 I(\nu)=-c,\qquad I(\omega)=I(\omega,\nu)=I(\omega,\lambda)=-l .
\]
Here \(\lambda\) has energy zero and potential \(-\log\max(1,|z|)\) by the root formula for \(X-z\).
This also gives finiteness of \(I(\nu,\lambda)\).
All these pairings are absolutely integrable since the kernel is bounded below on the compact supports.
As in the [disk comparison in C345 v172](Yin_C_G0345_v172.md#disk), nonnegativity on differences of mass zero and Cauchy–Schwarz give
\[
 I(\nu-\omega)=l-c,\qquad I(\lambda-\omega)=l,\qquad
 I(\nu-\lambda)\le(\sqrt{l-c}+\sqrt l)^2\le4l .                       \tag{7}
\]

Write \(\delta=\delta_A\) and \(M=\int\delta\,d\lambda\).
The minimum of these finitely many angular distance functions with constant offsets is bounded, piecewise linear and \(1\)-Lipschitz in the angle.
Define
\[
 f(e^{u+i\theta})=(\delta(\theta)-|u|)_+,\qquad f(0)=0 .
\]
It is Lipschitz on the plane, since its support is in the compact annulus \(|u|\le\max\delta\) away from zero and in local logarithmic coordinates it is Lipschitz with a uniform bound there.
It vanishes on \(K\).
In fact at \(\theta=\arg p\) we have \(\delta(\theta)\le(-\log|p|)_+\), so every \(u\le\log|p|\) gives zero.
In these coordinates planar area is \(dA_{\rm pl}=e^{2u}du\,d\theta\) and the squared gradient is \(e^{-2u}(f_u^2+f_\theta^2)\).
On \(|u|<\delta(\theta)\) the two squared derivatives are \(1\) and \(|\delta'(\theta)|^2\) almost everywhere, and off this region they vanish almost everywhere.
Thus
\[
 \frac1{2\pi}\int_{\mathbb C}|\nabla f|^2\,dA_{\rm pl}
 =\frac1{2\pi}\int_0^{2\pi}2\delta(\theta)(1+|\delta'(\theta)|^2)\,d\theta
 \le4M .
\]
For the compactly supported mass-zero difference \(\eta=\nu-\lambda\), use the [Dirichlet test inequality of C855 v10](Yin_C_G0855_v10.md#cover) obtained from [C345 v172](Yin_C_G0345_v172.md#disk).
In this normalization the potential \(U^\eta(z)=\int\log(1/|z-w|)\,d\eta(w)\) satisfies \(-\Delta U^\eta=2\pi\eta\) and \(\int|\nabla U^\eta|^2\,dA_{\rm pl}=2\pi I(\eta)\).
Integration by parts for smooth compact tests followed by Cauchy–Schwarz gives the pairing bound, and smoothing the Lipschitz test gives uniform convergence with no increase of the gradient norm.
Thus (7) yields
\[
 M^2=\left|\int f\,d\eta\right|^2
 \le I(\eta)\frac1{2\pi}\int|\nabla f|^2\,dA_{\rm pl}\le16lM .
\]
This gives \(M\le16l\) also when \(M=0\).
On each gap of length \(g_j\), the distance to the nearest selected direction has integral \(g_j^2/4\) against unnormalized angular length.
It is bounded above by \(\delta\), proving (4).

<a id="joint"></a>
## A germ for each affine hyperplane

For the family of cubics the meridian at \(p\) acts on tuples of labels by
\[
                     v\longmapsto 2c_p-v .
\]
Indeed in \(\mathbb F_3\) this map in each coordinate fixes the indicated label and exchanges the other two.
It preserves the affine span \(V\).
There are \(2d\) points \(c_p\) counted with repetitions and their projection to any one coordinate takes at least two values by the monodromy calculation.
Hence \(1\le r\le2d-1\).

Write \(L=\{v\in V:\ell(v)=h\}\) for a nonconstant affine function \(\ell\) on \(V\) with values in \(\mathbb F_3\).
For \(v\in V\) form the integral germ
\[
 T_v(X)=\sum_{j=1}^N 3^{j-1}(1+Y_{j,v_j}(X)),
\]
where \(Y_{j,v_j}\) is the corresponding root germ of cubic \(j\).
The integers \(T_v(0)\) are distinct since their digits in base three are the chosen values \(1+s\in\{0,1,2\}\).
Fix \(v_*\in L\) and put
\[
 Q(T)=\prod_{v\in V\setminus\{v_*\}}(T-T_v(0)),\qquad
 F_h(X)=\sum_{\ell(v)=h} Q(T_v(X)).
\]
Use the same \(Q\) for the other two sums \(F_{h'}\) with \(h'\ne h\).
These three series are integral.
The first has constant term \(Q(T_{v_*}(0))\ne0\) and the other two have constant term zero.

Continuation around the chosen meridian at \(p\) takes \(F_h\) to \(F_{2\ell(c_p)-h}\), by the affine identity \(\ell(2c_p-v)=2\ell(c_p)-\ell(v)\).
If \(c_p\in L\), the permutation of the summands fixes the entire germ.
If \(c_p\notin L\), the new constant term is different.
The latter occurs at some point since the \(c_p\) affinely span \(V\).
It follows that \(F_h\) is nonrational.
The [continuation argument](#paths) for polynomial expressions now gives exactly the selection \(A_L\), and the [determinant](#capacity) and [angular](#angles) arguments apply.
If all exterior labels lay in a proper affine subspace, a hyperplane containing them would have \(b(A_L)=0\), which is impossible.

Order the \(2d\) depths \(w_i=\log^+|p_i|\) in decreasing order, allowing ties.
The first \(r\) labels have affine span of dimension at most \(r-1\), so there is a hyperplane \(L\) containing them.
The first \(r\) points are then excluded from \(A_L\), giving \(k(A_L)\le2d-r\) and
\[
 b(A_L)\le\sum_{i>r}w_i^2
 \le w_{r+1}(6\mu-rw_{r+1})\le\frac{9\mu^2}{r}
\]
by \(\sum_i w_i=6\mu\) and completion of the square.
For \(0<\mu<1/3\), (2) gives \((2-6\mu)^2\le k(A_L)b(A_L)\).
This proves (5).

<a id="limits"></a>
## Scope of the inputs and the remaining question

I use the classical capacity identities at the scope of the [inspection of Dim19 in R1086 v1](../audits/reviews/Yin_R_G1086_v1.md#original-source-checks-and-limits).
That inspection includes the finite argument for the congruence.
The [BNZ22 inspection in R1074 v1](../audits/reviews/Yin_R_G1074_v1.md#hankel-all-place-whole) covers the field and the shifted determinant convention.
The recurrence and the application to each continuation domain are given above.
These sources enter at the indicated passages without a new whole-source proof audit.
The energy argument uses only the general compact-set identities and the signed test inequality from the indicated sections.
It requires neither a prescribed number of circle roots nor a second Laurent expansion.

For C855 v7 I restored the earlier statement heading in memory and reproduced the digest of the proof before the assessment history recorded in [R1530](../audits/reviews/Yin_R_G1530_v1.md#finding).
For C855 v10 I reproduced the digest of the corresponding proof in memory by omitting the four later lines at the Iohvidov and Andréief comparisons, as checked against [R1775](../audits/reviews/Yin_R_G1775_v1.md#finding).
The affected changes leave the energy passages used here unchanged.
The current C933 v35 proof prefix matches the digest in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
These comparisons concern earlier inputs only.

The inequalities constrain the actual permutations after continuation along the specified paths.
For example, suppose the only exterior roots are \(x,\bar x\) with \(x\) nonreal.
With reflected approaches the two meridians for \(x^2,\bar x^2\) fix the same label, and likewise for \(x^4,\bar x^4\).
The label for the squares must differ from the label for the fourth powers, since otherwise one sheet could cross all four points, contrary to (2).
It remains open here whether the arithmetic of (1) could force a sheet with too little exterior square mass for (2) on arbitrary shrinking records.
The dimension bound depends on the span of the actual labels and supplies no construction with large dimension.
The argument gives no unconditional construction on the records and no uniform positive lower bound for their total logarithmic measure.

## Assessment history

### Decision radial-cuts-and-the-real-branch

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:10 |
| status | proved |
| reason | I accept (2) through (5) and the exclusion with one exterior root after R3362 and R3367 at the stated source scope. Each normalized root has integral series and the based continuation selects only the first moving endpoint on each ray. Nonrationality of the selected branch gives infinitely many nonzero shifted determinants, and the same comparison applies to the integral sum detecting a hyperplane of the joint labels. The real sheet simple at the first positive branch point crosses the second as well. If there is a single exterior root this leaves no exterior endpoint for that sheet, contradicting (2) at every positive measure. The actual choice of transpositions on a general record remains uncontrolled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1033 v2](#statement) | Integrality and capacity restrictions for each analytic branch and for hyperplanes of joint labels, including an obstruction with one exterior root. |
| argument | [Three branches](#germs) | Integrality and local transpositions. |
| argument | [Continuation](#paths) | Least radial cuts for the specified germ. |
| argument | [Determinant comparison](#capacity) | The required exterior points. |
| argument | [Real points](#real) | Combined estimates and one exterior root. |
| argument | [Angular coverage](#angles) | Signed energy and radial deficit. |
| argument | [Joint labels](#joint) | Hyperplane test and dimension. |
| argument | [Scope](#limits) | Source and historical qualifications. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C858 v1](Yin_C_G0858_v1.md#all-place-hankel-budget) | Eventual vanishing criterion. |
| dependency | [C860 v2](Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Congruence of the two powered polynomials. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and analytic evidence. |
| dependency | [C858 v1](Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | Analytic source qualifications. |
| dependency | [C855 v6](Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | Decreasing compact sets. |
| dependency | [C855 v7](Yin_C_G0855_v7.md#energy) | Energy convention. |
| dependency | [C345 v172](Yin_C_G0345_v172.md#disk) | Signed energy identities. |
| dependency | [C855 v10](Yin_C_G0855_v10.md#cover) | Lipschitz tests. |
| support | [../audits/literature/For19/readme.md](../audits/literature/For19/readme.md#edition) | Integrated determinant attribution. |
| support | [R1086](../audits/reviews/Yin_R_G1086_v1.md#original-source-checks-and-limits) | Capacity source. |
| support | [R1074](../audits/reviews/Yin_R_G1074_v1.md#hankel-all-place-whole) | Hankel determinant convention. |
| support | [R1530](../audits/reviews/Yin_R_G1530_v1.md#finding) | Historical input and energy. |
| support | [R1775](../audits/reviews/Yin_R_G1775_v1.md#finding) | Historical comparison for the Lipschitz test. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Record digest. |
| review | [R3362](../audits/reviews/Yin_R_G3362_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3367](../audits/reviews/Yin_R_G3367_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-radial-cuts-and-the-real-branch)
