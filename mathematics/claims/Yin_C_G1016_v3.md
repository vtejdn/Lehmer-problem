---
author: Yin
---

# A lower bound for the Mahler measure of a derivative resultant at arbitrary output widths

<a id="origin"></a>
## The derivative in an output variable

On 31 December 2026 UTC the coordinating researcher for Sheng Yin asked me as agent-S to test the derivative resultant in [S80](../strategies/Yin_S_G0080.md#test) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I developed this candidate proof as a project deduction on the subsequent assignment at 2026-12-31T10:03 UTC.
The [angular derivative calculation of C345 v352](Yin_C_G0345_v352.md#resultant), [adopted in v353](Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed), retains a resultant in the integral of a logarithm of speeds.
For a rational function the [Wronskian estimate of C345 v919](Yin_C_G0345_v919.md#wronskian) and its [extension in C904 v290](Yin_C_G0904_v290.md#wronskian) recover a scale determined by initial coefficients on smaller circles.
Here the scale is the entire width of one output variable on the original torus.
These are comparisons of methods.
I use the [complete norm calculation of C1016 v1](Yin_C_G1016_v1.md#statement) for the application to records.

The idea is to evaluate polynomials at equally spaced points in one output variable, using more points than the width.
Irreducibility gives an integral minor of full row size.
If a root in the parameter stays very close to a constant on a short arc, many orthogonal directions contribute very little to that determinant.
A second integral resultant controls the variation of the coefficient norm needed to find such arcs.

<a id="statement"></a>
## The bound and its consequences for complete products

Use natural logarithms and total logarithmic Mahler measure \(m\) with probability Haar measure on each circle.
Write \(Z=(X,Y)\), allowing \(Y\) to be absent.
Take a primitive integer Laurent polynomial irreducible over \(\mathbb Q\) in the Laurent ring.
Translate its support by a monomial so that the minimum exponent in every variable is zero and write
\[
 F(T,Z)=\sum_{j=0}^r a_j(Z)T^j,\qquad a_0a_r\ne0,\qquad r\ge1,\qquad I=m(F).
\]
Require a positive output width and choose \(X\) of largest output width, with either choice allowed in a tie.
Write \(L=\deg_X F\), so \(L\ge1\) and \(\deg_Y F\le L\) when present.
With formal degrees \(r,r\) put
\[
 R=\operatorname{Res}_T(F,XF_X).
\]
Then \(R\ne0\) and for an absolute constant \(C\),
\[
                  \boxed{r\log L-m(R)\le C r^{50}(1+I).}             \tag{1}
\]
In particular this holds when the exponent differences generate the full lattice.
The proof of (1) requires no condition on their index or rank.

For any fixed finite list \(\alpha_1,\ldots,\alpha_N\in\mathbb C\), \(N\ge1\), let \(\beta_1,\ldots,\beta_r\) be the roots of \(F(T,Z)\) on a fiber of full degree with distinct roots.
We omit the null sets of degree loss, repeated roots and exact contact in the integral.
Use the chordal distance
\[
          \chi(t,b)=\frac{|t-b|}{\sqrt{1+|t|^2}\sqrt{1+|b|^2}} .
\]
Then
\[
 \mathbb E_Z\sum_{\ell=1}^r\log\frac1{\min_i\chi(\beta_\ell,\alpha_i)}
                  \ll r^{50}(1+I)+r\log(2Nr).                        \tag{2}
\]
This also bounds the mean logarithm of the reciprocal of the smallest distance over both lists.

For the application take a monic reciprocal unit polynomial \(P\) which is a [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records).
Thus its positive measure \(\mu=m(P)\) is minimal through its degree \(d\ge2\) and strictly below the minimum through \(d-1\).
It is irreducible, with distinct roots \(\alpha_i\), and has constant term one.
Set
\[
 D=\prod_{i=1}^d F(\alpha_i,Z),\qquad c=\operatorname{cont}(D)>0,\qquad D_0=D/c,
 \qquad B_P=d(\log(2d)+\mu),\qquad U=r^{50}(1+I)+r\log(2dr).
\]
Here \(c\) is the positive greatest common divisor of the integer coefficients and all factors count with multiplicity.
For \(1\le r\le d\),
\[
                    \boxed{|m(D_0)-dI-r\mu|\ll U+\sqrt{B_P U}.}       \tag{3}
\]
All implied constants in (1)–(3) are absolute, uniformly in both output widths and all coefficients.
In (2) they are also independent of the locations of the targets.

Along shrinking records \(d\to\infty\), \(\mu\to0^+\), suppose that the real span of the exponent differences of \(F\) has dimension at least two.
For any fixed \(C_0>0\) and \(a\ge0\), if \(r\le C_0(\log(2d))^a\), then
\[
                       m(D_0)=(1+o(1))dI\longrightarrow\infty .        \tag{4}
\]
The same divergence holds for every \(\lambda^dD\) with \(\lambda\in\mathbb Q^\times\) and \(\lambda^dD\) integral.
There is no uniform hypothesis on evaluations at the parameter circle.

<a id="inputs"></a>
## Conventions and polynomial identities

I use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral normalization.
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by removing the monomial at zero and using [Hay59, electronic TIFR edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
It gives \(m(A)=\log|a|+\sum_j\log^+|z_j|\) for leading coefficient \(a\) and roots \(z_j\), including boundary zeros, with \(\log^+ x=\log\max(1,x)\).
We use the same centered disk formula after translation and dilation.
I use the product integral in [Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201](../audits/literature/Tao11/Yin_U001.md#fubini) for nonnegative Borel functions on the finite or sigma-finite spaces below, separately on the two parts when integrable.
These uses rely on the indicated retained inspections.

A nonzero polynomial has a null zero set on a torus by induction over coordinates.
Its logarithm has bounded positive part there, and integrating in one coordinate bounds the mean below by the log modulus of its leading coefficient.
Induction thus gives integrability and the lower bound by the log modulus of the coefficient obtained by taking successive highest powers.
This applies also with fixed positive radii by scaling the variables.
In particular \(m(H)\ge0\) for any nonzero integer Laurent polynomial \(H\).
Multiplication by a Laurent monomial preserves the torus measure and changes the complete product by a signed monomial since \(P\) is monic with unit constant term.

We use the [determinant calculation of C954 v1](Yin_C_G0954_v1.md#comparison).
At full first degree \(n\), leading coefficient \(a\) and roots \(b_i\), the absolute resultant with second polynomial \(H\) of formal degree \(k\) is \(|a|^k\prod_i|H(b_i)|\).
The \(k\) shifted first-polynomial columns contribute the leading coefficient power and multiplication by \(H\) in the quotient gives the remaining determinant even for repeated roots.
We bound a determinant by the product of column lengths, since successive orthogonal projections off the preceding columns can only shorten the vectors and the product of the residual lengths is its absolute value.

The [polynomial reductions of C1016 v1](Yin_C_G1016_v1.md#inputs) apply with our normalization.
In particular \(F\) has no variable divisor, is irreducible in the ordinary rational polynomial ring and is irreducible in \(T\) over \(\mathbb Q(Z)\).
Indeed its coefficients in \(T\) have no nonconstant common factor, and clearing denominators and removing contents works by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) over the unique factorization domain \(\mathbb Q[Z]\).
For every complex \(t\), \(F(t,Z)\) is nonzero as a polynomial, since otherwise \(t\) is algebraic and its minimal polynomial divides all coefficients in the expansion in \(Z\).
This would contradict irreducibility and positive output width.
The same reasoning as in [C1016 v1 on moving roots](Yin_C_G1016_v1.md#contact) gives \(R\ne0\).
Indeed divisibility of \(XF_X\) by \(F\) over the fraction field in \(T\) would give divisibility in the polynomial ring by primitivity, then a constant quotient by the coordinate degrees, impossible at the two extreme \(X\)-exponents.
Also
\[
                   \Theta=\operatorname{Res}_T(F,F_T)\ne0
\]
by separability, with formal degrees \(r,r-1\).

Write \(\mathbf a=(a_0,\ldots,a_r)\),
\(g=\log\|\mathbf a\|_2\), \(h=\mathbb E_Z g\), and
\[
                 p=2rg+r\log(2r)-\log|a_r\Theta|.
\]
For \(Y\) absent use a one-point probability space for its values.
The coefficient bound from the product of linear factors and the determinant bound give
\[
 \begin{split}
 0\le h&\le I+r\log 2,\\
 p&\ge0,\qquad \mathbb E_Z p\le2rh+r\log(2r).
 \end{split}                                                         \tag{5}
\]
In fact \(\|\mathbf a\|_2\le |a_r|\prod_\ell(1+|\beta_\ell|)\) almost everywhere, and any nonzero coefficient gives the lower bound on \(h\) after integration.
The \(r\) derivative columns for \(\Theta\) have lengths at most \(r e^g\) and its other \(r-1\) columns have length \(e^g\).
Use \(m(a_r\Theta)\ge0\) after integration.

<a id="energy"></a>
## Variation of the coefficient norm in one output

Over \(\mathbb Q(Y)[X]\) the \(a_j\) are relatively prime by primitivity and clearing denominators.
A polynomial combination equal to one over that ring and the presence of a nonzero coefficient at \(X^L\) show that for all but finitely many \(Y\) on the circle the vector has no common finite zero and its leading vector at degree \(L\) is nonzero.
Omit also the finite set where \(a_r\Theta R\) is identically zero in \(X\).
When \(Y\) is absent no omission is necessary.
For each remaining \(y\) put
\[
 h_y=\int_{\mathbb T}g(X,y)\,dX,\quad g_\infty=\log\|[X^L]\mathbf a(X,y)\|_2,
 \quad G=g-L\log^+|X|,\quad
 E_y=\frac1{2\pi}\int_{\mathbb C}|\nabla G|^2\,dA ,
\]
where \(dA\) is plane area and the derivatives are in the real coordinates of \(X\).
Here and below \(dX\) on the circle means probability arclength.
We will use
\[
                              \mathbb E_y E_y\le2Lh .                \tag{6}
\]

Let \(u,v\) be independent vectors of \(r+1\) independent complex variables of density \(\pi^{-1}e^{-|z|^2}\) with respect to area.
Put \(A_u=\sum_j u_j a_j\) and \(\kappa=\mathbb E\log|u_0|\).
The absolute log moment is finite by integration in polar coordinates.
The joint density depends only on squared Euclidean norm and unitary changes preserve volume.
Rotating a given nonzero linear functional to a coordinate gives
\[
 \mathbb E_u\log|A_u(X)|=g(X,y)+\kappa,\qquad
 \mathbb E_u\log|[X^L]A_u|=g_\infty+\kappa .
\]
The corresponding absolute moments are bounded by the absolute values of \(g,g_\infty\), respectively, plus \(\mathbb E|\log|u_0||\).

Let \(\rho\) be the expected counting measure of all zeros of \(A_u\) with multiplicity, at fixed \(y\).
The leading coefficient is nonzero almost surely, so its mass is \(L\).
The root multiset depends continuously on coefficients at full degree.
Indeed disjoint small circles around the distinct roots preserve the multiplicity counts under small perturbations by [Sha23, notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
This gives measurability for continuous tests and then Borel sets by approximation of open sets from below and closure under complements and disjoint countable unions.
The circle formula and the absolute moment bounds give
\[
                     \int\log^+|X|\,d\rho=h_y-g_\infty.
\]
We have \(d\rho=(2\pi)^{-1}\Delta g\,dA\), where \(\Delta\) here denotes the plane Laplacian.
For a smooth compactly supported test function \(\varphi\), integrating \(\log|X-b|\,\Delta\varphi\) over the plane gives \(2\pi\varphi(b)\).
Indeed outside a circle of radius \(\epsilon\) centered at \(b\), integration by parts twice leaves the boundary average times \(2\pi\) and a term \(O(\epsilon|\log\epsilon|)\).
Apply this to the factors of \(A_u\), then average using the absolute moment bound on the compact support.
The constant \(\kappa\) integrates to zero against \(\Delta\varphi\), giving the asserted identity since \(g\) is smooth.
In particular \(g\) is subharmonic.
Its disk mean dominates the center value, also directly by applying the centered log mean inequality to the scalar polynomial for a unit linear functional attaining the norm at the center.
The same argument applies after a holomorphic change of coordinates.

At infinity \(G=g_\infty+O_y(1/|X|)\) and \(\nabla G=O_y(1/|X|^2)\) by the reversed coefficient vector near zero.
Integration by parts on the two sides of the unit circle therefore gives
\[
 E_y=Lh_y-\int G\,d\rho
     =2Lh_y-Lg_\infty-\int g\,d\rho .                                \tag{7}
\]
The inner radial derivative of \(G\) minus the outer derivative is \(L\) at radius one and the term from the large outer circle tends to zero.
Both integrals on the right exist by boundedness of \(G\) and the log moment of \(\rho\).

Now \(S=\operatorname{Res}_X(A_u,A_v)\) with formal degrees \(L,L\) is a nonzero integer polynomial in \(Y,u,v\).
For a regular \(y\) choose a first combination of full degree and avoid the finitely many nontrivial linear conditions on the second combination at its zeros and at infinity.
This proves nonvanishing.
Averaging first in \(v\) in the resultant formula, then in \(u\), gives
\[
             \mathbb E_{u,v}\log|S|
             = Lg_\infty+\int g\,d\rho+2L\kappa .                     \tag{8}
\]
The positive part of \(\log|S|\) is integrable jointly by polynomial growth.
Conditional on the moduli of all entries of \(u,v\), their phases are independent uniform variables.
Taking successive leading coefficients in the phases and \(Y\) gives a lower bound for the phase mean by the logarithm of the modulus of one fixed monomial including its nonzero integer coefficient.
Its degrees in the two vectors are \(L,L\), so the joint mean is at least \(2L\kappa\).
This proves integrability of the negative part as well.
Integrating (7) using (8) proves (6).

<a id="grid"></a>
## A full row rank matrix over the polynomial ring

We first treat \(L\ge2r\).
Set \(q=\lfloor L/r\rfloor\), \(n=L+q\) and take an independent indeterminate \(\tau\).
In the monomial bases use the matrix of
\[
  (H,J)\longmapsto H+FJ\pmod{X^n-\tau},\qquad
  \begin{array}{ll}
    \deg_X H<L, &\deg_T H<2r,\\
    \deg_X J<n, &\deg_T J<r .
  \end{array}                                                        \tag{9}
\]
The target has degrees \(<n\) in \(X\) and \(<2r\) in \(T\).
The entries are in \(\mathbb Z[Y,\tau]\), omitting \(Y\) as appropriate.
We claim that all \(2rn\) rows are independent over \(K_0=\mathbb Q(Y,\tau)\).

In \(K_0[X]/(X^n-\tau)\) pair two elements by the coefficient of \(X^{n-1}\) in the product of their representatives of degree \(<n\).
Reduction gives the same coefficient, since a term wrapping around could contribute to it only from degree at least \(2n-1\).
Thus the monomial bases paired in opposite orders are dual, and the pairing is compatible with multiplication in the quotient.
For a row functional annihilating the \(H\)-columns let \(w_j\) represent its \(T^j\) component in this pairing.
Annihilation forces the last \(L\) coefficients of each \(w_j\) to vanish, so \(\deg w_j<q\).
Annihilation of the \(J\)-columns then gives
\[
                 \sum_{j=0}^r a_j w_{j+k}=0,\qquad 0\le k<r .        \tag{10}
\]
These equalities in the quotient hold in \(K_0[X]\) because \(L+q-1<n\).

The field \(K_0(X)[T]/(F)\) has dimension \(r\) over \(K_0(X)\).
Indeed adjoining the independent \(\tau\) preserves the earlier irreducibility, since a factorization after clearing contents over \(\mathbb Q(X,Y)[\tau]\) would have total \(\tau\)-degree zero in the product.
If the functional is nonzero, its first \(r\) entries are not all zero by (10).
Define the nonzero linear functional \(\lambda\) on this field by \(\lambda(T^j)=w_j\) for \(0\le j<r\), writing \(T\) also for its residue class.
The field relation and (10) imply \(\lambda(T^j)=w_j\) through \(2r-1\).
For every nonzero field element \(b\), multiplication by \(b\) is onto, so \(\lambda(b\,\cdot)\) is nonzero.
Thus the matrix \((w_{j+k})_{0\le j,k<r}\) of the pairing \(\lambda(b b')\) is nonsingular.
Taking the signed maximal minors of the \(r\) by \(r+1\) matrix in (10) gives a nonzero polynomial vector proportional to \(\mathbf a\), since expansion with a repeated row gives zero and the kernel has dimension one.
Each minor has degree at most \(r(q-1)<L\).
The scalar of proportionality is polynomial in \(X\) because a polynomial combination of the \(a_j\) equals one over \(K_0[X]\).
Some \(a_j\) has degree \(L\), a contradiction.

The \(nr\) columns for \(J\) are independent.
Indeed multiplication by \(F\) is injective on the indicated \(J\)'s after evaluation at the distinct roots of \(X^n=\tau\), since the coefficient combination equal to one excludes an identically zero fiber there.
Complete those columns by \(nr\) of the \(H\)-columns to a nonzero maximal minor \(M_0\in\mathbb Z[Y,\tau]\).

<a id="volume"></a>
## The volume after projection

Take \(|\tau|=1\) and \(x_\nu=\gamma e^{2\pi i\nu/n}\), \(0\le\nu<n\), with \(\gamma^n=\tau\).
For measurability use the argument of \(\tau\) in \([0,2\pi)\) divided by \(n\).
Evaluation divided by \(\sqrt n\) is unitary on the coefficient space of degree \(<n\), since the sums of nonconstant powers of the \(n\)-th roots of unity of absolute exponent below \(n\) vanish.
Transform the target and the \(J\)-domain by this unitary map.
For the selected minor all the \(J\)-columns are present, so the modulus of its determinant is unchanged.
The new \(J\)-map consists of blocks of multiplication by \(F(T,x_\nu,y)\) on polynomials of degree \(<r\), with coefficient norms.
Denote by
\[
 {\cal K}_\nu=\left(F(T,x_\nu,y)\mathbb C[T]_{<r}\right)^\perp
                   \subset\mathbb C[T]_{<2r},\qquad
 {\cal K}=\bigoplus_\nu{\cal K}_\nu
\]
the orthogonal complements.
For regular \(y\) each \({\cal K}_\nu\) has dimension \(r\), so \({\cal K}\) has dimension \(nr\).
The \(H\)-map is \(P_L\otimes\mathrm{Id}_{2r}\) with
\[
                 (P_L)_{\nu j}=x_\nu^j/\sqrt n,\qquad 0\le j<L .
\]
Let \(U_0\) be its orthogonal projection to \({\cal K}\) with codomain \({\cal K}\), and put \(V=(\det_{\cal K} U_0U_0^*)^{1/2}\).
Then \(\|U_0\|\le1\) and \(0\le V\le1\).

In orthonormal coordinates adapted to the range of the \(J\)-map and its orthogonal complement the determinant splits into the volume of the \(J\)-columns and the determinant of the selected projected \(H\)-columns.
The first volume is at most \(\prod_\nu e^{r g(x_\nu,y)}\) by the lengths of the shifted copies of \(F\).
The second determinant has modulus at most \(V\), since expanding the Gram determinant of the rows by multilinearity gives the sum of squared moduli of all maximal minors, with repeated column indices canceling.
In particular
\[
                   |M_0|\le V\exp\left(r\sum_\nu g(x_\nu,y)\right).
\]
The projection matrices depend measurably on the inputs, for instance by subtracting the projection \(J_0(J_0^*J_0)^{-1}J_0^*\) for the transformed \(J\)-map \(J_0\).
The determinant on \({\cal K}\) is also the full determinant after adjoining the identity on the orthogonal complement.
All quantities can be modified on null exceptional sets.
As \(\tau\) varies uniformly the sum over the grid integrates to \(n\) times the circle mean by partition into \(n\) equal arcs.
Since \(m(M_0)\ge0\), it follows that
\[
          W(y)=\mathbb E_\tau[-\log V]\ge0,\qquad
          \mathbb E_y W(y)\le nrh .                                 \tag{11}
\]
In particular the projected map has full row rank almost everywhere.
For the remainder of the proof also omit from the regular parameters the finitely many \(y\) where the selected minor vanishes identically in \(\tau\).
For every remaining \(y\), \(W(y)<\infty\) by the same minor inequality, since \(g(\cdot,y)\) is bounded on the circle and the nonzero minor has integrable logarithm there.

<a id="frequencies"></a>
## Vectors supported on consecutive grid points

Fix \(B=K(r+1)\) with a sufficiently large absolute constant \(K\).
In the estimates with powers of \(B\) displayed, all implicit constants are absolute and independent of \(K\).
We specify the inequalities which require increasing \(K\), so a single choice suffices.
Put \(\delta=q/n\), with \(1/(4r)\le\delta\le1/2\).
Suppose \(B^{10}/4\le k\le n\).
On any \(k\) consecutive grid indices in cyclic order there is a subspace of dimension \(\lfloor k/B^5\rfloor\) consisting of vectors \(b\) for which
\[
                         \|P_L^* b\|_2\le e^{-k/B^3}\|b\|_2 .         \tag{12}
\]
Here the adjoint takes only the first \(L\) frequencies.

We first record an arc estimate.
On an arc \(J\) of angular length \(0<\ell\le2\pi\), for each \(a\in\mathbb C\),
\[
 \operatorname{avg}_{t\in J}\log|e^{it}-a|
                    \ge\log\max(1,|a|)+\log\ell-C .                  \tag{13}
\]
If \(|a|\le1/2\) or \(|a|\ge2\) the distance is at least half the larger radius.
Otherwise, writing \(s\) for angular distance to \(\arg a\) in \([0,\pi]\), the squared distance \((1-|a|)^2+4|a|\sin^2(s/2)\) gives a lower bound \(c_1s\) for the distance with absolute \(c_1>0\).
The proportion where \(s<\ell e^{-t}\) is at most \(\min(1,2e^{-t})\) for \(t\ge0\).
Integrating this bound proves (13).

In the proof of (12) alone use \(p\) for the following integer exponent.
Take the coefficient vectors of
\[
        A(z)=\left(\frac{1+z}{2}\right)^p C_1(z),\qquad
        p=\lfloor k/2\rfloor,\quad \deg C_1<b_0=\lfloor k/B^5\rfloor .
\]
Their degree is below \(k\) and multiplication is injective.
For a block starting at \(\nu_0\) put \(b_{\nu_0+j}=e^{ij\varphi}[z^j]A\), indices taken modulo \(n\), with zero outside the block.
Choose \(\varphi=2\pi(L+(q-1)/2)/n\).
Up to phases, the retained entries of \(P_L^* b\) are \(A(e^{i(\varphi-2\pi j/n)})/\sqrt n\), \(0\le j<L\).
All these arguments have angular distance at least \(\pi\delta\) from zero.
There \(|(1+z)/2|\le e^{-\delta^2}\), since \(\log\cos t\le-t^2/2\) for \(0\le t<\pi/2\) by integrating \(\tan t\ge t\).
Orthogonality on the entire shifted grid gives
\[
                         \|P_L^*b\|_2\le e^{-p\delta^2}\|C_1\|_2 ,
\]
where polynomial norms denote coefficient norms.

On \(|t|\le\delta/10\) the same factor has log modulus at least \(-\delta^2/100\), by \(\cos(t/2)\ge1-t^2/8\).
For \(C_1\ne0\) the mean log modulus on this arc is at least \(m(C_1)-b_0\log(C/\delta)\) by (13) on the factors.
Also \(\|C_1\|_2\le 2^{b_0} e^{m(C_1)}\).
Integrating \(|A|^2\) on the full circle gives its squared coefficient norm by orthogonality.
Restrict to the small arc and bound its quadratic mean below by its geometric mean to get
\[
 \|b\|_2=\|A\|_2\ge
 \sqrt{\delta/(10\pi)}\,
 \exp\left(-p\delta^2/100-b_0\log(C'/\delta)\right)\|C_1\|_2 .
\]
The logarithm of the ratio in (12) is therefore at most
\[
       -0.99p\delta^2+b_0\log(C'/\delta)+\tfrac12\log(10\pi/\delta).
\]
Here \(p\ge k/3\), \(\delta\ge1/(4r)\), \(b_0\le k/B^5\) and \(k\ge B^{10}/4\).
The positive terms divided by \(k\) are \(O(B^{-5}\log(C''r))\), while the negative term divided by \(k\) is at most \(-c_2/r^2\) with absolute \(c_2>0\).
This gives (12) for the chosen sufficiently large \(K\).

<a id="lines"></a>
## An estimate for logarithms on segments

Write \(\mathbb D_j=\{|z|<j\}\), \(z=x+iv\) and \(\log^-|H|=\max(0,-\log|H|)\).
If \(H\) is holomorphic on \(\mathbb D_8\), \(\log|H|\le A_1\) and \(\log|H(z_0)|\ge-A_2\) at a point of \(\overline{\mathbb D}_1\), where \(A_1,A_2\ge0\), then
\[
 \begin{split}
 \sup_{|v|\le1}\int_{-1}^1\log^-|H(x+iv)|\,dx&\ll A_1+A_2,\\
 \int_{-1/4}^{1/4}\sup_{|x|\le1/2}\log^-|H(x+iv)|\,dv&\ll A_1+A_2 .
 \end{split}                                                         \tag{14}
\]
The centered disk formula at \(z_0\) with radius six bounds the number of zeros in \(\mathbb D_4\), counted with multiplicity, by \((A_1+A_2)/\log(6/5)\).
Divide out the factors \(4(z-a)/(16-\bar a z)\) for these zeros.
Each has modulus one on the radius four circle and at most one inside by the squared distance identity.
The resulting holomorphic function \(H_1\) has no zeros in \(\mathbb D_4\) and has modulus at most \(e^{A_1}\) there by the maximum modulus property.
That property follows here from the circle mean of the power series on small disks at an interior maximum.
Thus \(A_1-\log|H_1|\) is nonnegative harmonic with value at most \(A_1+A_2\) at \(z_0\).
Its values on \(\overline{\mathbb D}_2\) are at most a fixed multiple of this by the Poisson formula on the radius three disk.
Indeed the kernel \((9-|z|^2)/|3e^{it}-z|^2\) there is between \(1/5\) and \(5\) for \(|z|\le2\).
The formula for this zero-free logarithm follows by taking real parts of its analytic logarithm and integrating its power series against the geometric series of the kernel, as in the [zero-free calculation of Hay59, p. 2](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Each removed factor contributes at most \(\log(6/|z-a|)\) in \(\overline{\mathbb D}_2\).
For the first line integrate using \(|z-a|\ge|x-\Re a|\), for the second using \(|z-a|\ge|v-\Im a|\).
Both cost a bounded amount per zero since \(\int_0^1-\log t\,dt=1\).
This proves (14).

<a id="scales"></a>
## Local estimates at an output phase

Fix a regular \(y\) as in the [variation estimate](#energy) and the [projection argument](#volume).
Restore the function \(p\) of (5).
Write
\[
 u(Z)=\big(2rg(Z)+r\log L-\log|R(Z)|\big)_+,\qquad
 X(z)=e^{i(\theta+sz)},\qquad w=Ls,\qquad
 B^{10}\le w,\quad s\le s_0=2^{-10}.
\]
Thus \(x\in[-1,1]\) gives the arc \(J(\theta,s)\) of angular radius \(s\) about \(\theta\).
Use \(g,G,p,u\) also for the compositions with \((X(z),y)\), and let \(b\) be the area mean of \(g\) on \(\mathbb D_{32}\).
We test the two inequalities
\[
 \frac1{2\pi}\int_{\mathbb D_{32}}|\nabla G|^2\,dA\le w^2,\qquad
 \max_{|z|\le1}\log|L^{-r}R(X(z),y)|\ge 2rb-B^{30}w .                \tag{15}
\]
The derivatives here are in \(z\).
The chart is injective on \(\mathbb D_{32}\), since \(64s<2\pi\), and its Jacobian is the squared factor multiplying lengths.
Consequently the energy in (15) equals the part of \(E_y\) on its image.

Assume first the energy inequality.
In this chart \(L\log^+|X|=w(-v)_+\), so \(\int_{\mathbb D_{32}}|\nabla g|^2\ll w^2\).
It follows that
\[
 \int_{\mathbb D_{32}}|g-b|\,dA\ll w,\qquad
 \sup_{\mathbb D_{16}}(g-b)\ll w,\qquad
 \int_{-1}^1|g(x)-b|\,dx\ll w.                                      \tag{16}
\]
For the first inequality average \(|g(z)-g(z')|\) over the two points in the disk and integrate the gradient along the segment joining them.
On the first half, for each fixed \(z'\) the change \(z\mapsto (1-t)z+tz'\) has Jacobian at least \(1/4\).
On the second half interchange the two points.
The diameter and area are fixed, so the bound follows from the quadratic integral of the gradient by Cauchy–Schwarz.
The second inequality follows by taking disk means of \(g\) of radius eight at the given centers.
For the third average the inequality
\[
 |g(x)-b|\le |g(x+iv)-b|+\int_0^1|\partial_v g(x+it)|\,dt
\]
over \(0\le v\le1\) and integrate in \(x\).

Define
\[
 f(z,T)=e^{-b}F(T,X(z),y),\qquad Q(z,T)=w^{-1}\partial_z f(z,T),\qquad
 {\cal R}=\operatorname{Res}_T(f,Q)=i^r e^{-2rb} L^{-r}R(X(z),y).
\]
The last equality uses the formal degrees \(r,r\) and \(\partial_z X=isX\).
On \(\mathbb D_8\) both coefficient norms are at most \(e^{Bw}\) by (16).
For the derivative use the first Fourier coefficient on the radius one circle about each point, which equals the derivative by the power series, and \(w\ge1\).
Thus \(\log|{\cal R}|\le B^3 w\) by the determinant bound.
When both tests in (15) hold, (14) applied to \({\cal R}\) and \(u=(2r(g-b)-\log|{\cal R}|)_+\) give
\[
                         \int_{-1}^1 u(x)\,dx\le B^{31}w .            \tag{17}
\]

<a id="branches"></a>
## Following one root when the normalized resultant is small

Suppose now that the first test in (15) holds and the second fails.
We claim that either \(\int_{-1}^1 p(x)\,dx>w\) or there is a fixed \(t_0\in\mathbb C\) satisfying
\[
       \sup_{-1\le x\le1}\frac{|f(x,t_0)|}{(1+|t_0|^2)^{r/2}}
                                  \le e^{-B^{15}w}.                  \tag{18}
\]
Assume the integral of \(p\) is at most \(w\).
Write \(A=[T^r]f\) and \(\Theta_f=\operatorname{Res}_T(f,f_T)\).
Then
\[
               \log|A\Theta_f|=2r(g-b)+r\log(2r)-p .
\]
By (16) and averaging \(2r|g-b|+p\) on the real segment there is a point with \(\log|A\Theta_f|\ge-B^4 w\).
On \(\mathbb D_8\) the log moduli of \(A,\Theta_f,A\Theta_f\) are at most \(B^3 w\).
Applying (14) to the product shows that outside a subset of length less than \(1/8\) of \([-1/4,1/4]\) the height \(v\) satisfies
\[
        \log|A(x+iv)|,\ \log|\Theta_f(x+iv)|\ge-B^6w
                         \qquad (|x|\le1/2).                        \tag{19}
\]
Indeed the integral of the supremum of the negative log of the product is \(O(B^4w)\).
Use threshold \(B^6w/2\) and the separate upper bounds.

Off the zeros of \(A\Theta_f\), label the roots \(t_j(z)\) locally.
The disk comparison cited in [the variation estimate](#energy) gives continuous simple roots there.
Subtracting the polynomial equations at nearby points, using the divided difference in \(T\) which tends to \(f_T(z,t_j)\ne0\), gives complex differentiability with
\[
                        t'_j=-w Q(z,t_j)/f_T(z,t_j).
\]
Labels continue along each segment satisfying (19), by covering it with finitely many neighborhoods of simple roots and matching the values on successive subintervals.
We need control of the variation of each branch quantity even if there are many ramification points nearby.

Put
\[
 H_j=A^r Q(z,t_j),\qquad M=B^{25}w,\qquad
 \psi(t)=\int_0^1(t-a)_+\,6a(1-a)\,da,\qquad v_j=\psi(M+\log|H_j|).
\]
At a zero of \(H_j\) put \(v_j=0\).
The bound
\[
                |At_j|\le |A|+\max_{\ell<r}|[T^\ell]f|
\]
follows for \(|t_j|>1\) by summing the geometric series of the lower terms in \(f(z,t_j)=0\), and for smaller roots follows from \(|At_j|\le |A|\).
Consequently \(\log|H_j|\le B^3 w\) on the regular part of \(\mathbb D_5\), by writing its terms using \(A^{r-\ell}(At_j)^\ell\).
This bound holds up to arbitrary proximity to a leading coefficient zero.
The function \(\psi\) is nondecreasing, convex and twice continuously differentiable, with \(t_+-1\le\psi(t)\le t_+\) and \(\psi(t)=0\) for \(t\le0\).
Thus \(v_j\) is identically zero near every zero of \(H_j\) within a chart.
Elsewhere the harmonicity of \(\log|H_j|\) and the chain rule give \(\Delta v_j\ge0\).
The sums
\[
                 S_0=\sum_j v_j^2,\qquad S_1=\sum_j|\nabla v_j|^2
\]
are single-valued on the regular part since the label changes are permutations.
They satisfy \(0\le S_0\le4rM^2\) and \(\Delta S_0\ge2S_1\) there.

For completeness the possible punctures cost no additional factor in
\[
                          \int_{\mathbb D_2} S_1\,dA\ll rM^2.         \tag{20}
\]
Take a nonnegative smooth cutoff equal to one on \(\overline{\mathbb D}_2\), supported in \(\mathbb D_3\) and at most one.
The zeros of \(A\Theta_f\) in \(\overline{\mathbb D}_4\) are finite by nonvanishing as a function and isolation of zeros.
For each such point \(z_*\) multiply the cutoff by a smooth radial factor zero for \(|z-z_*|\le\epsilon^2\) and one for \(|z-z_*|\ge\epsilon\), with a fixed smooth transition as a function of \(\log(|z-z_*|/\epsilon^2)/\log(1/\epsilon)\).
For sufficiently small \(\epsilon\) the transition disks are disjoint.
On a transition annulus of radius \(\rho\) the gradient is \(O(1/(\rho\log(1/\epsilon)))\) and the Laplacian is \(O(1/(\rho^2\log^2(1/\epsilon)))\), since \(\log\rho\) is harmonic.
Their area integrals tend to zero at each point, the latter being \(O(1/\log(1/\epsilon))\).
For the fixed input the number of points is finite.
The integral of the absolute Laplacian of the product cutoff is therefore bounded by that of the original cutoff plus \(o(1)\).
Test \(\Delta S_0\ge2S_1\) against this product and integrate by parts twice on its regular support.
The bound for \(S_0\) gives (20) first on every compact subset of the punctured disk after passage to the limit, then by exhaustion.
The constant is independent of the number and spacing of punctures.

By (20) and averaging over \([-1/4,1/4]\), we can choose a height satisfying (19) on which
\[
               \int_{-1/2}^{1/2}\sum_j |\partial_x v_j(x+iv)|\,dx
                                  \ll r M .
\]
Indeed the integral of \(S_1\) on the segment is \(O(rM^2)\) outside a further subset of length less than \(1/8\), and Cauchy–Schwarz gives the displayed bound.
All sums here are measurable on the regular part by local labeling.
Divide the segment into \(\lceil B^3\rceil\) equal pieces.
On some piece the last integral is at most \(M/4\).
At its starting point
\[
                     \prod_j H_j=A^{r^2-r}{\cal R}.
\]
Since \(\log|{\cal R}|<-B^{30}w\) on \(\overline{\mathbb D}_1\), the log modulus of the product is at most \(-B^{30}w+(r^2-r)Bw<-rM\).
Some \(v_j\) therefore starts at zero.
Continue this same label along the piece.
We have \(v_j\le M/4\) there and hence \(\log|H_j|\le-3M/4+1\le-2M/3\).

Along the chosen line, (19) and the bound on \(At_j\) give \(\log^+|t_j|\le 2B^6w\) for all labels.
The coefficient estimate gives \(\log|f_T(z,t_j)|\le B^8w\).
Since \(\Theta_f=A^{r-1}\prod_j f_T(z,t_j)\), the lower estimate in (19) now gives \(\log|f_T(z,t_j)|\ge-B^{10}w\) for every label.
For the continued root it follows that
\[
              |t'_j|\le w e^{-2M/3+rB^6w+B^{10}w}\le e^{-M/2}.
\]
Let \(t_0\) be its initial value.
Throughout this piece \(|t_0-t_j|\le e^{-M/2}\).
Expanding each difference \(t_0^\ell-t_j^\ell\) and using the upper bounds for both roots and the coefficients gives
\[
      \log\left|f(z,t_0)/(1+|t_0|^2)^{r/2}\right|\le-M/3 .
\]
Indeed the sum multiplying \(|t_0-t_j|\) is at most \(r^2 e^{Bw+2r B^6w}\).
On all of \(\mathbb D_8\) this holomorphic function of \(z\) has log modulus at most \(B^3w\), since \(|t_0|^\ell/(1+|t_0|^2)^{r/2}\le1\) for \(0\le\ell\le r\).
If (18) failed at any real point, (14) would bound its integrated negative log modulus along our horizontal segment by \(O(B^{15}w)\).
The chosen piece contributes at least \(M/(3\lceil B^3\rceil)\), which exceeds that bound for the fixed sufficiently large \(K\).
This proves (18).

<a id="intervals"></a>
## The volume cost of an almost constant root

Fix an arc as above for which (16) and (18) hold.
For every shift except endpoint coincidences the arc contains \(k\) consecutive grid points with
\[
                     ns/\pi-1\le k\le ns/\pi+1,\qquad w/4\le k\le w.
\]
Use \(n\le2L\) and \(w\ge B^{10}\) here.
Call a point on the arc exceptional for this count when \(g<b-B^9w\).
By (16) the angular length of this set is \(O(s/B^9)\).
The expected number of exceptional grid points is thus \(O(ns/B^9)\).
With probability at least \(1/2\) fewer than \(k/(4B^5)\) of the grid points in the arc are exceptional, using \(k\ge w/4\) to make the probability estimate with a fixed threshold.
For this regular \(y\) we discard the finitely many shifts with degree loss, repeated roots or vanishing selected minor.

At each remaining nonexceptional point, (18) gives
\[
 \frac{|F(t_0,x_\nu,y)|}{(1+|t_0|^2)^{r/2}\|\mathbf a(x_\nu,y)\|_2}
                        \le e^{-B^{15}w+B^9w}.
\]
The left side equals
\[
 \frac{|a_r|\prod_\ell\sqrt{1+|\beta_\ell|^2}}{\|\mathbf a\|_2}
                    \prod_\ell\chi(t_0,\beta_\ell).
\]
The prefactor is at least \(2^{-r/2}\) since \(1+|\beta|\le\sqrt{2}\sqrt{1+|\beta|^2}\).
Some root at this point therefore satisfies \(\chi(t_0,\beta_\ell)\le e^{-B^{12}w}\).

In the Hilbert space of polynomials of degree \(<2r\) with the coefficient inner product linear in its first argument use the unit vector
\[
                       e(t)=\frac{(1,\bar t,\ldots,\bar t^{2r-1})}
                                   {(\sum_{j=0}^{2r-1}|t|^{2j})^{1/2}} .
\]
Taking the inner product against this vector evaluates at \(t\) divided by the denominator.
Thus \(e(\beta_\ell)\in{\cal K}_\nu\).
After a phase adjustment the chosen vector is within \(e^{-B^{11}w}\) of \(e(t_0)\) in norm.
To verify this choose between the coordinate and its reciprocal so that the initial modulus is at most one.
Reciprocation preserves \(\chi\) and reverses the vector up to phase.
At distance below \(1/4\) the other coordinate has modulus below two, since between moduli at most one and at least two the minimum chordal distance is \(1/\sqrt{10}\).
The ordinary distance in the chart is at most \(\sqrt{10}\chi\).
On that disk the difference of the unnormalized vectors is bounded by \(C^r\) times the ordinary distance by subtracting powers.
Normalizing vectors of norm at least one increases this bound by at most a factor two by the triangle inequality.
This proves the assertion, including the case of zero in the chosen chart.

For a shift satisfying the count, impose vanishing at the exceptional grid points on the subspace in (12).
At least \(k/(2B^5)\) dimensions remain, since \(k\ge B^{10}/4\).
Send each vector \(b'\) of this subspace into \({\cal K}\) by taking at index \(\nu\) its entry times the chosen phase-adjusted unit vector, and put zero outside the nonexceptional indices of the arc.
This is a linear isometry on the subspace.
Replacing every chosen unit vector by \(e(t_0)\) changes the image in the ambient space by at most \(e^{-B^{11}w}\|b'\|_2\).
The adjoint on \({\cal K}\) is the restriction of \(P_L^*\otimes\mathrm{Id}_{2r}\), a contraction.
On the replacement this ambient map gives \((P_L^* b')\otimes e(t_0)\).
Consequently \(U_0^*\) has norm at most \(2e^{-k/B^3}\) on the isometric image.

For any finite family of disjoint arcs with these properties, take the successful arcs for each shift.
Their images are mutually orthogonal by the disjoint coordinate supports.
Extend orthonormal bases of these images to one of \({\cal K}\).
The volume of the images of this basis by \(U_0^*\) is \(V\), so bounding by the product of their lengths and using \(\|U_0^*\|\le1\) elsewhere gives
\[
             -\log V\ge\sum_{\rm successful}
                            \frac{k}{2B^5}\left(\frac{k}{B^3}-\log 2\right).
\]
The success event just uses the count of exceptional points and the exclusion of finitely many shifts.
It is measurable and has probability at least \(1/2\) separately for each arc.
No joint success is required.
Averaging and using \(k\ge w/4\) yields
\[
                           \sum_{\rm arcs} w^2\le B^{10} W(y).         \tag{21}
\]
The choices of roots and unit vectors enter a pointwise inequality for the measurable volume.
They need no simultaneous selection as functions of the shift.

<a id="cover"></a>
## Summing over radii without choosing disks across slices

If \(Ls_0<B^{10}\), then \(m(R)\ge0\) gives (1) directly since \(r\log L\le rL\).
Otherwise take the finite sequence \(s_j=2^{-j}s_0\) for \(j\ge0\) with \(Ls_j\ge B^{10}\).
In particular \(L\ge2r\).
A scale fails at a center if one of (15) fails.
Write \(w_j=Ls_j\).
All tests are measurable in \((\theta,y)\).
In fact on the open set of regular \(y\) used in (6) the disk integral in (15) is continuous.
The coefficient vector is nonvanishing on the chart, with a uniform lower bound on compact parameter neighborhoods.
The nonsmooth term \(w_j(-v)_+\) has a bounded gradient independent of the center and of \(y\) off the fixed line \(v=0\).
The remaining derivatives vary continuously and are locally uniformly bounded.
The maximum in (15) is the logarithm of a positive maximum of a continuous modulus on a fixed compact disk and hence is continuous as well.

Fix any regular \(y\) as in (21).
For every finite collection of failed centers and scales whose disks of angular radius \(32s\) in the logarithmic coordinate are disjoint, we have
\[
           \sum w^2\le A(y),\qquad
 A(y)=E_y+C_3 L\int_{\mathbb T} p(X,y)\,dX+B^{10} W(y) .              \tag{22}
\]
These disks are taken on the cylinder with real coordinate modulo \(2\pi\) and imaginary coordinate unrestricted, followed by \(z\mapsto e^{iz}\).
The energy failures cost at most \(E_y\) by disjointness and the change of variables in (15).
With the first test true, if \(\int_{-1}^1 p(x)\,dx>w\) in the scaled coordinate, the original arc integral in probability measure exceeds \(sw/(2\pi)=w^2/(2\pi L)\).
The arcs are disjoint, so take \(C_3=2\pi\).
The remaining failures satisfy (16) and (18), and (21) applies.
The right side is a single nonnegative measurable function of \(y\).
Equations (5), (6), (11) and \(n\le2L\) give
\[
                        \mathbb E_y A(y)\ll B^{12}L(1+h).            \tag{23}
\]

Let \(E\) consist of all regular centers with a failure at some scale \(s\ge s_0/128\).
It is open in the product torus by the continuity just proved and the openness of the regular parameters.
On each fixed slice select disjoint open disks of radii \(32s\) from this family in decreasing order of radius, taking a maximal disjoint collection at each radius among those remaining disjoint from the previous choices.
There are finitely many radii and a finite bound on the number of disjoint disks, by their base arcs and the positive least radius.
Successively adding any available disk at a given radius therefore terminates.
Every omitted center is within angular distance \(64s\) of a selected center of scale \(s\) at least as large as its own.
Thus the slice measure of \(E\) is at most \(C\sum s\ll A(y)/L^2\) by (22) and \(s\ge s_0/128\).
It follows that
\[
                              |E|\ll B^{12}(1+h)/L .                \tag{24}
\]

For each center outside \(E\) with some failure, use its largest failed scale.
Apply the same disjoint selection to these disks.
At every selected center the scale \(128s\) occurs in our sequence and both tests hold there.
The arc of radius \(128s\) covers all centers assigned to this disk by the preceding distance bound.
By (17) its integral of \(u\) in the original probability measure is at most \(C B^{31} w^2/L\), since the size and the value of \(w\) are both multiplied by \(128\).
Hence all such centers cost at most \(C B^{31} A(y)/L\).

For centers with no failure let \(s_*\) be the smallest scale.
Take a maximal disjoint collection of arcs of radius \(s_*/2\) with these centers.
There are \(O(1/s_*)\) of them and the arcs of radius \(s_*\) cover all these centers.
Inequality (17) gives total cost \(O(B^{31}Ls_*)=O(B^{41})\), since \(Ls_*<2B^{10}\).
The omitted nonregular slices are null.
All the sets of centers used on the left are measurable by the finite tests.
The bounds on the right hold for each eligible slice using only \(A(y)\) and constants, so no measurability of a choice of disjoint collections in \(y\) is required.
Integrating the slice inequalities yields
\[
                             \int_{E^c}u\ll B^{43}(1+h).             \tag{25}
\]

<a id="oscillation"></a>
## Controlling the remaining phases in both coordinates

We show for every axis-parallel square \(Q_0\) in the angular coordinates, or interval for one output, that
\[
                   \operatorname{avg}_{Q_0}|u-u_{Q_0}|\ll rL ,
                 \qquad u_{Q_0}=\operatorname{avg}_{Q_0}u .          \tag{26}
\]
First consider \(\log|e^{it}-a|\) on an arc of length \(\ell\).
If the minimum distance to \(a\) is at least \(\ell\), the maximum is at most twice the minimum by the triangle inequality.
Otherwise the maximum is at most \(2\ell\), and (13) bounds the mean logarithm below by \(\log\ell-C\).
In both cases the gap from the supremum to the mean is bounded by an absolute constant.
The mean absolute deviation is at most twice that gap.
Adding the estimates on the linear factors gives the bound \(Cj\) for the logarithm of any nonzero polynomial of degree at most \(j\) on an arc.

For a polynomial in two outputs with degrees \(j_1,j_2\), the mean absolute deviation on a square is bounded by the mean absolute difference between two independent uniform points of that square.
Change the first coordinate and then the second in this difference.
The preceding one-dimensional bounds apply on almost every slice, with at most a factor two from the two copies around the slice mean, giving \(O(j_1+j_2)\).
For \(g\) use the [expectation of the logarithm of a scalar combination](#energy).
The constant \(\kappa\) cancels from the differences.
The absolute moments there and integrability of \(g\) justify the averages.
Almost surely the scalar combination is a nonzero polynomial of degrees at most \(L,L\).
Thus the mean deviation of \(g\) is \(O(L)\), while that of \(\log|R|\) is \(O(rL)\) since each output degree of \(R\) is at most \(2rL\) by the determinant.
Taking the positive part is 1-Lipschitz and increases a bound on mean absolute deviation by at most a factor two by comparison with the positive part of the old mean.
This proves (26).
Here we used the choice of a largest output width.

If \(|E|>1/2\), (24) implies \(L\ll B^{12}(1+h)\).
Then \(r\log L-m(R)\le r L\) suffices.
Suppose \(|E|\le1/2\) and let \(b_0'\in\{1,2\}\) denote the number of output variables.
Subdivide the angular cube \([0,2\pi)^{b_0'}\) dyadically, using half-open cubes at every level.
Select all inclusion-maximal dyadic cubes \(Q\) with \(|Q\cap E|>|Q|/2\).
They are disjoint and proper because the entire cube fails the strict test.
They cover \(E\) up to a null set since \(E\) is open and every sufficiently fine cube containing a given interior point is contained in \(E\).
Each such cube has a dyadic parent of density at most \(1/2\) by maximality.

Different parents can coincide or be nested.
Among the distinct parents retain only the inclusion-maximal ones \(J\).
Every discarded parent lies in a retained one since each has only finitely many ancestors.
The retained parents are disjoint and still cover the selected cubes.
For each retained \(J\) there is an original selected child \(Q_J\) with \(|J|=2^{b_0'}|Q_J|\).
These chosen children are disjoint, so
\[
                \sum_J |J|\le 2^{b_0'+1}|E|,\qquad
                |J\setminus E|\ge |J|/2 .
\]
For \(u\ge0\), integrating \(u_J\le u+|u-u_J|\) on \(J\setminus E\) and applying (26) gives
\[
                  \int_Ju\le 2\int_{J\setminus E}u+C rL |J| .
\]
Consequently \(\int_E u\ll\int_{E^c}u+rL|E|\).
By (24)–(25) this bounds the total integral of \(u\) by \(C B^{43}(1+h)\).
Since \(h\ge0\),
\[
                r\log L-m(R)\le 2rh+r\log L-m(R)\le\int u .
\]
Together with the two cases settled directly by \(rL\), (5) and \(B=K(r+1)\), this proves (1), with room in the exponent \(50\).

<a id="contacts"></a>
## Summing distances over all parameter roots

Write \(\Delta_T=\operatorname{disc}_T F\) with value one in degree one, and
\[
 M_\ell=\log^+\frac1{\min_i|\beta_\ell-\alpha_i|},\qquad M=\sum_\ell M_\ell .
\]
By [C1016 v1, (9)–(11)](Yin_C_G1016_v1.md#contact) we have
\[
 \begin{split}
 m(\Delta_T)&\le r\log r+2(r-1)I,\\
 \mathbb E_Z M&\le 2r\log(64NrL)+2m(\Delta_T)+4I-2m(R).
 \end{split}                                                         \tag{27}
\]
We spell out the scope of the substitution of an arbitrary list of length \(N\) for the orbit in that calculation.
Each \(F(\alpha_i,Z)\) is a nonzero polynomial by [the input reductions](#inputs).
Removing the zeros of their product together with those of \(a_0a_r\Delta_T R\) therefore removes only a null set.
The moving roots, their derivative formula and the bound of \(2r^2L\) visits to almost every level of either real projection in that proof involve only \(F\).
The weight for a projection \(\rho\) is now
\[
       \frac{1+\sum_{i=1}^N |t-\rho(\alpha_i)|^{-1/2}}{\max(1,|t|)^2}.
\]
It has integral at most \(4+8N\) by splitting each translated term at distance one and dominates \(e^{M_\ell/2}/\max(1,|\beta_\ell|)^2\) at \(t=\rho(\beta_\ell)\).
On the open intervals where a projected derivative is nonzero, ordinary substitution along the projection counts the visits with this weight.
The complement contributes zero for that derivative in the original integral, so constant projections and infinite values of the majorant there require no product of zero with infinity.
Adding the two projections as in the cited proof gives
\(\mathbb E_Z\sum_\ell v_\ell e^{M_\ell/2}\le64Nr^2 L\) for \(v_\ell=|\partial_\theta\beta_\ell|/\max(1,|\beta_\ell|)^2\).
All symmetric quantities are measurable by local labeling.
The speed product is \(|R|\exp(-2m_T F)/|\Delta_T|\) at the given output by (11) there, so its logarithm is integrable.
Let \(V_1\) be the arithmetic mean of the positive summands \(v_\ell e^{M_\ell/2}\).
Then \(r\log V_1\ge\log|R|-\log|\Delta_T|-2m_T F+M/2\), and \(\log^+ V_1\le V_1\) is integrable by the preceding estimate.
This bounds the negative log part by an integrable function and proves integrability of \(M\).
Concavity of the logarithm gives exactly (27), with no use of separation or arithmetic of the targets.

The two width terms combine as \(2(r\log L-m(R))\).
Applying (1) in (27) gives
\[
                      \mathbb E_Z M\ll r^{50}(1+I)+r\log(2Nr).         \tag{28}
\]
For \(b\ne t\), \(\sqrt{1+|b|^2}\le\sqrt{1+|t|^2}+|b-t|\) implies
\[
            \chi(t,b)^{-1}
             \le 4\max(1,|t|)^2\max(1,|t-b|^{-1}).
\]
Also \(\mathbb E_Z\sum_\ell\log^+|\beta_\ell|=I-m(a_r)\le I\).
Taking the maximum over \(b=\alpha_i\), then summing in \(t=\beta_\ell\) and averaging, proves (2).

<a id="norm"></a>
## The complete product at a strict record

We apply [C1016 v1 on the two signed measures, (12)–(15)](Yin_C_G1016_v1.md#energy) with \(N=d\) and exactly the roots of \(P\).
The use of separate radii for the two lists there extends the [comparison at one point of C904 v290](Yin_C_G0904_v290.md#energy).
The [finite estimate of C1016 v1, (1)](Yin_C_G1016_v1.md#finite) uses the two independent copies and integer primitivity as assumed here.
The product \(D\) is the nonzero integer resultant of \(P,F\) by [C1016 v1 on polynomial identities](Yin_C_G1016_v1.md#inputs).
Here (28) replaces the estimate of the mean of \(M\) containing \(\log L\) in the energy argument.
All radii in that argument are unchanged.
In particular its first self energy is bounded in mean by \(O(B_P+\mathbb E M)\).
The second has mean at most
\[
        r\log(4d)+\mathbb E M-m(\Delta_T)+2rI-2m(a_r)+r^2/(2d)
                          \ll U .
\]
Both subtracted measures are nonnegative by integrality, and \(r\le d\).
By the mixed energy identity (14) there and Cauchy–Schwarz as in that proof,
\[
                 |m(D)-dI-r\mu|\ll r+\sqrt{(B_P+U)U}.
\]
The bound at the finite places and the [discriminant estimate (5) there](Yin_C_G1016_v1.md#inputs) give
\[
 \log c\le2rI+\sqrt{2rI\log|\operatorname{disc}P|}
          \ll U+\sqrt{B_P U}.
\]
Subtracting \(\log c\) from \(m(D)\) proves (3).

Under the dimension hypothesis, [C1016 v1, (16)](Yin_C_G1016_v1.md#width) gives \(I\gg1/\log(2r)\).
It applies to the parent family by the [descent to the difference lattice of each geometric factor in C954 v4](Yin_C_G0954_v4.md#lattice) and the [positive directional width bound there](Yin_C_G0954_v4.md#statement).
For an orbit of \(s\) factors the inputs to that bound are height \(I/s\), support dimension at least two and positive integral width \(r/s\) from the \(T\)-coordinate.
Thus the hypothesis concerns the original exponent differences and allows a nonsaturated lattice.

Let \(r\le C_0(\log(2d))^a\) along the shrinking records.
Then \(r\le d\) eventually, \(B_P\ll d\log(2d)\), and
\[
 \begin{aligned}
 \frac{U}{dI}
 &\ll \frac{r^{50}(1+\log(2r))+r\log(2dr)\log(2r)}d,\\
 \frac{B_P U}{d^2 I^2}
 &\ll \frac{\log(2d)}d
      \left(r^{50}(\log(2r)+\log^2(2r))+r\log(2dr)\log^2(2r)\right).
 \end{aligned}
\]
Both right sides tend to zero uniformly in the output widths and coefficients.
Moreover \(r\mu/(dI)\ll r\mu\log(2r)/d\to0\) and \(dI\gg d/\log(2r)\to\infty\).
This gives (4).
Since \(D_0\) is primitive, integrality of \(\lambda^dD\) forces \(\lambda^dc\) to be a nonzero integer by a linear combination of its primitive coefficients.
Therefore \(m(\lambda^dD)=m(D_0)+\log|\lambda^dc|\ge m(D_0)\).

<a id="example"></a>
## Equal output widths and equality in the leading term

Let \(r\ge2\), \(L\ge6\), \(B_0=1+Y+Y^L\), and
\[
                  F=T^r+XT+XB_0+X^L .
\]
It is monic in \(T\) and primitive.
Apply [Hun74, Theorem III.6.15, pp. 164–165](../audits/literature/Hun74/readme.md#eisenstein) at the irreducible element \(X\) of \(\mathbb Q[X,Y]\).
All lower coefficients are divisible by \(X\) and the constant coefficient is divisible just once.
Equivalently, monic factors of positive degree would both reduce to powers of \(T\) modulo \(X\), forcing their constant coefficients to contribute \(X^2\).
Thus \(F\) is irreducible, with no common coefficient factor or variable divisor.
All minima are zero.
The terms \(XT,X\) give the unit difference in \(T\), the terms \(XY,X\) give that in \(Y\), and \(T^r,X\) together with the first difference give that in \(X\).
Both output widths equal \(L\), and \(I\le\log 6\) by the triangle inequality on the torus.

Although \(XF_X=X(T+B_0+LX^{L-1})\) has actual \(T\)-degree one, the additional leading powers for the formal degree contribute one by monicity.
Thus
\[
                 R=(-X)^r\left[(-B_0-LX^{L-1})^r-(L-1)X^L\right].
\]
For every \(|Y|=1\), on \(|X|=1\) the first term in brackets has modulus at least \((L-3)^r>L-1\).
All its \(r(L-1)\) zeros are inside the disk since \(|B_0|\le3<L\).
The [strict disk comparison of Sha23, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) applies to these entire functions and preserves that count.
The bracket has degree \(r(L-1)>L\) and leading coefficient of modulus \(L^r\).
The one-variable formula followed by averaging in \(Y\) gives \(m(R)=r\log L\).

<a id="limits"></a>
## Scope of the exclusion

The estimates concern the largest output width in (1) and the entire primitive norm in (3)–(4).
They give no lower bound for a single factor selected from that norm.
The power of \(r\) in the error leaves the range \(r=d-1\) outside the asymptotic argument.
The [split norm of C1016 v1](Yin_C_G1016_v1.md#split) already has measure \(2\mu\) at that parameter degree, with both output widths one.
The [disk condition of S80](../strategies/Yin_S_G0080.md#mechanism) still requires a construction producing an integral equation of small measure with a nonzero transverse coefficient on a sufficiently large disk.

## Assessment history

### Decision arbitrary-output-widths

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:34 |
| status | proved |
| reason | I adopt (1) through (4) and the equal width example after R3101 and R3102. I checked the shifted grid rank argument over the parameter field, the volume of the chosen minor, continuation of the branch on a segment, the integral estimate across the punctures and the use of maximal parents in the phase integral. I also checked the coefficient of the logarithm of the derivative resultant in the speed product, so the two occurrences of the largest width cancel. This removes the output width restriction on the complete primitive norm comparison without a condition on the first terms. The asymptotic requires the stated support dimension and parameter range. Neither a lower bound for a single factor nor an estimate covering all large parameter degrees follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1016 v3](#statement) | A derivative resultant in a largest output coordinate recovers the full logarithmic width up to a polynomial cost in the parameter degree and measure. This bounds the mean logarithmic approach to arbitrary targets and gives a comparison of the complete norm and the independent integral at unrestricted output widths. |
| argument | [Conventions](#inputs) | Formal degrees and irreducibility over the rational function field. |
| argument | [Variation](#energy) | Integrated energy of the coefficient norm from an integral resultant. |
| argument | [Rank](#grid) | Recurrence and the nondegenerate pairing on a field. |
| argument | [Projected determinant](#volume) | Integral minor containing all multiplication columns. |
| argument | [Fourier projections](#frequencies) | Many small directions supported on one interval. |
| argument | [Holomorphic functions](#lines) | Integrated estimates on segments. |
| argument | [Radii](#scales) | First local estimates and the alternative tests. |
| argument | [Root variation](#branches) | Following one root and controlling variation at punctures. |
| argument | [Cost of a fixed root](#intervals) | Small singular directions on a shifted grid. |
| argument | [Covering](#cover) | Disjoint disks at selected radii and averaged cost. |
| argument | [Exceptional phases](#oscillation) | Mean deviation and the choice of a largest output width. |
| argument | [Moving roots](#contacts) | Cancellation of the derivative scale in the speed product. |
| argument | [Complete product](#norm) | Finite and infinite contributions and the uniform consequence. |
| argument | [Example](#example) | Equality at equal output widths. |
| argument | [Scope](#limits) | Parameter degree and factor selection. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#statement) | Parameters and the primitive product. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#inputs) | Resultant and discriminant conventions. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#contact) | Root speeds and counts on projected lines. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#energy) | Comparison on the two signed measures. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#finite) | Overlap at the finite places. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#width) | Support dimension in the lower bound. |
| dependency | [C1016 v1](Yin_C_G1016_v1.md#split) | Limitation at parameter degree d minus one. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen and the zero-free calculation. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integration. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#comparison) | Formal resultant. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitivity. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Stability of root counts. |
| dependency | [C954 v4](Yin_C_G0954_v4.md#lattice) | Descent to the difference lattice. |
| dependency | [C954 v4](Yin_C_G0954_v4.md#statement) | Positive directional width. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#eisenstein) | Irreducibility in the example. |
| support | [C345 v352](Yin_C_G0345_v352.md#resultant) | Earlier angular derivative estimate. |
| support | [C345 v353](Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) | Selection of the earlier estimate. |
| support | [C345 v919](Yin_C_G0345_v919.md#wronskian) | Earlier recovery on a smaller circle. |
| support | [C904 v290](Yin_C_G0904_v290.md#wronskian) | Scale for a quotient. |
| support | [C904 v290](Yin_C_G0904_v290.md#energy) | Mixed energy at one point. |
| review | [R3101](../audits/reviews/Yin_R_G3101_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3102](../audits/reviews/Yin_R_G3102_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-output-widths)
