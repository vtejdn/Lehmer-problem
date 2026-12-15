---
author: Yin
---

# A uniform gap for monomial specializations of Hermitian Laurent determinants of bounded measure

A bound on the measure with all variables independent forces a uniform gap for the positive measures of the complete monomial specializations.
The bound may be arbitrarily large but must be fixed across the family.
The matrix size, the number of variables and the substitution exponents can all vary.

<a id="statement"></a>
## The independent measure and the specialization

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                 m(U)=\int_{\mathbb T^d}\log|U(y)|\,dy
\]
for a nonzero Laurent polynomial in \(d\) variables, with natural logarithms and Haar probability measure.
The torus in zero variables is a point.
In one variable the root formula counts multiplicities and includes the leading coefficient after clearing negative powers.
Multiplication by a monomial of coefficient one preserves the measure.
Write \(\log^+ u=\max(0,\log u)\) for \(u>0\) and \(\log^+0=0\).

Take integers \(r\ge0\), \(n\ge1\), put \(X=(X_1,\ldots,X_r)\), and let
\[
  A\in M_n(\mathbb Z[X_1^{\pm1},\ldots,X_r^{\pm1}]),\qquad
  A(X^{-1})^{\mathsf T}=A(X).
\]
Use the [determinant of C934 v1](Yin_C_G0934_v1.md#pencil) with leading coefficient one,
\[
           F_A(z,X)=\det\big((1+z^2)I_n-zA(X)\big).
\]
We use the same notation for principal submatrices, with determinant one for the empty matrix.

**Theorem.**
For every real \(B\ge0\) there is a number \(\delta(B)>0\) with the following property.
For every such \(r,n,A\) with \(m(F_A)\le B\) in the \(r+1\) independent variables, every integer \(s\ge0\) and every \(a_0,\ldots,a_r\in\mathbb Z^s\), put
\[
 G(T)=F_A(T^{a_0},T^{a_1},\ldots,T^{a_r}),\qquad
 T^v=\prod_{j=1}^s T_j^{v_j}\quad(v\in\mathbb Z^s).
\]
Whenever \(G\ne0\) as a Laurent polynomial,
\[
                       m(G)=0\quad\text{or}\quad m(G)\ge\delta(B).       \tag{1}
\]
Each substituting monomial has coefficient one, and the exponent vectors may vanish or satisfy arbitrary integral relations.
No common factor, scalar content or multiplicity is discarded in either measure.

<a id="proof"></a>
## Reduction to a quotient by a principal minor

We will delete boundedly many coordinates so that the remaining principal submatrix \(C\) has all its eigenvalues in \([-2,2]\) on the entire base torus.
We will bound the integral of \(\log\max(|F_A|,|F_C|)\) in terms of \(B\) and obtain a representation of \(F_A/F_C\) by two Laurent polynomials with bounded numbers of terms.
A monomial substitution may annihilate \(F_C\) or both polynomials in that representation.
The first nonzero coefficients under a transverse perturbation will preserve a quotient identity and the required term counts.

For every principal submatrix \(M\), let \(\lambda_j(x)\) be the eigenvalues of \(M(x)\) with multiplicities.
They are real since \(x\in\mathbb T^r\) and \(M(x)\) is Hermitian.
Write
\[
 g(u)=
 \begin{cases}
 0,& |u|\le2,\\
 \operatorname{arcosh}(|u|/2),& |u|>2,
 \end{cases}
 \qquad
 b_M(x)=\sum_j g(\lambda_j(x)).
\]
By [C934 v1, (7)](Yin_C_G0934_v1.md#columns),
\[
                   m(F_M)=\int_{\mathbb T^r} b_M(x)\,dx .               \tag{2}
\]
Indeed the factors in \(z\) are the monic quadratics \(1-\lambda_j(x)z+z^2\), each of logarithmic measure \(g(\lambda_j(x))\).
The [integrability argument of C934 v1](Yin_C_G0934_v1.md#scalar) gives null zero sets and integrable logarithms for all nonzero Laurent polynomials here, and nonnegative measure for the integral ones.
We apply [Tonelli's theorem, Tao11, Theorem 1.7.15, pp. 200–201](../literature/pdf/Tao11--author-preliminary.pdf#page=216) to nonnegative Borel functions on these finite product spaces, separating the two parts of an integrable signed function.

We will use \(b_M(x)\le b_A(x)\), a consequence of [Cauchy interlacing, Tro22, Project 2, Theorem 2.2, p. 218](../audits/reviews/Yin_R_G1630_v1.md#source-completeness-and-decision-scope).
For a real number \(u\), the number of eigenvalues above \(u\) is the largest dimension of a subspace on which the quadratic form of the matrix minus \(uI\) is positive definite.
The spectral subspace above \(u\) has this property, and any larger subspace meets its orthogonal complement nontrivially.
Restriction to a coordinate subspace cannot increase the dimension in this characterization.
Thus, in descending order, each eigenvalue of \(M(x)\) above two is bounded by the eigenvalue of \(A(x)\) of the same rank.
Applying the same argument to \(-M(x)\) and \(-A(x)\) compares the absolute values of the eigenvalues below minus two, also in descending order of absolute value.
This proves the comparison by monotonicity of \(g\) in the absolute value.
We use the [finite Hermitian spectral resolution in Tro22, Notation, PDF p. 12](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) here and below.

<a id="rows"></a>
### A bound on the number of nonzero entries in a row

If a row of \(A\) has \(q>0\) nonzero Laurent entries \(f_1,\ldots,f_q\), its Euclidean length on the torus satisfies
\[
 \sqrt q\left(\prod_{j=1}^q|f_j(x)|\right)^{1/q}
     \le \left(\sum_{j=1}^q|f_j(x)|^2\right)^{1/2}
     \le \|A(x)\|_{\rm op}\le 2e^{b_A(x)}.
\]
The first inequality is the arithmetic-geometric mean inequality for the squares.
The last follows from \(|u|\le2\cosh g(u)\) and the spectral resolution.
Taking logarithms almost everywhere and integrating gives
\[
     \tfrac12\log q\le \tfrac12\log q+\tfrac1q\sum_jm(f_j)
               \le\log2+B.
\]
Thus every row has at most \(\Delta_B=\lfloor4e^{2B}\rfloor\) nonzero entries.
This bound counts matrix positions even when a single entry has many Laurent monomials.

<a id="witness"></a>
### Finding a principal block of norm greater than two on at most ten labels

Suppose a remaining principal submatrix \(M\) has operator norm greater than two somewhere on the base torus.
By continuity of the norm and density of torsion points we can take such a point in \(\mu_N^r\) for some \(N\ge1\), where \(\mu_N\) is the group of \(N\)-th roots of unity.
For \(r=0\) take \(N=1\).
Write \(M(X)=\sum_v M_v X^v\), and on functions on \(\Gamma=(\mathbb Z/N\mathbb Z)^r\) let \(S_v f(y)=f(y+v)\).
The matrix
\[
                       \mathcal M=\sum_v M_v\otimes S_v
\]
is symmetric integral since \(M_{-v}=M_v^{\mathsf T}\) and \(S_v^{\mathsf T}=S_{-v}\).
As in the [finite Fourier decomposition of C934 v1](Yin_C_G0934_v1.md#radius), the characters \(y\mapsto x^y\) for \(x\in\mu_N^r\) form an orthogonal basis by geometric summation.
On the space of vectors with this character in the second coordinate the matrix acts by \(M(x)\), so \(\|\mathcal M\|_{\rm op}>2\).

Among the principal submatrices of \(\mathcal M\) of norm greater than two, choose one of smallest order.
It is a minimal noncyclotomic symmetric integer matrix since its norm is its absolute spectral radius and each one-coordinate deletion has norm at most two.
By [McKee and Smyth, MS12, Theorem 1 and §6](../audits/literature/MS12/Yin_U002.md#ms12-u002), its order is at most ten.
Its indices are pairs \((i,y)\) with \(i\) an original matrix label and \(y\in\Gamma\).
Let \(I\) consist of all first coordinates of these pairs, counting each only once.
Restricting to \(I\times\Gamma\) retains the witness as a principal submatrix, so the restriction still has norm greater than two.
It is the translation matrix of the principal submatrix \(M_I\).
Fourier decomposition again gives a point \(x'\in\mu_N^r\) with \(\|M_I(x')\|_{\rm op}>2\).
Consequently \(b_{M_I}\) is positive on a nonempty open set, since there the norm remains above two.
This also gives positive integral on the point torus.
By (2) and the [independent-variable gap of C934 v1, (3)](Yin_C_G0934_v1.md#pencil),
\[
            |I|\le10,\qquad m(F_{M_I})\ge c_0,\qquad
            c_0=\frac{\log(11/4)}{408}.                               \tag{3}
\]
In this application the entries are integral Laurent polynomials and the determinant is monic in the independent variable \(z\).
The grid is used only to detect positivity, so (3) incurs no factor \(1/|\Gamma|\).

<a id="deletion"></a>
### Deleting the selected labels and their neighbors

Starting with \(M=A\), whenever the preceding construction applies, delete \(I\) and every other remaining label \(j\) for which \(M_{ij}\) is a nonzero Laurent polynomial for some \(i\in I\).
At most \(10(1+\Delta_B)\) labels are deleted at each step.
The process terminates since the size decreases.
Write \(I_1,\ldots,I_l\) for the selected sets before adding neighbors.
All entries of \(A\) between distinct sets \(I_j\) vanish identically, by the deletion at the earlier step and Hermitian symmetry.
Thus the principal submatrix on their union is block diagonal with these blocks.
The comparison following (2), additivity on blocks and (3) give
\[
                        l c_0\le\sum_{j=1}^l m(F_{A_{I_j}})\le m(F_A)\le B .
\]
The final principal submatrix \(C\) has norm at most two everywhere and \(m(F_C)=0\) by (2).
Its codimension \(k\) satisfies
\[
              k\le R_B:=10(1+\Delta_B)\lfloor B/c_0\rfloor .           \tag{4}
\]
This adapts the [coordinate deletion for constant integer matrices in C147 v127](Yin_C_G0147_v127.md#deletion) to whole translation orbits.

<a id="height"></a>
## The height of the determinant and the minor

Use the [pair height of C147 v199, (1)](Yin_C_G0147_v199.md#height) in all the independent variables, as in [C934 v4](Yin_C_G0934_v4.md#comparison).
For nonzero integral Laurent polynomials \(U,V\) on the same torus it satisfies
\[
 h(U,V)=\int\log\max(|U|,|V|)=m(U)+\int\log^+|V/U|.                     \tag{5}
\]
The integrals use Haar probability and the equality holds by taking the pointwise difference off a null set.
The maximum of the two logarithms is integrable since both logarithms are integrable.

Let \(M'\) result from deleting one coordinate \(i\) of a nonempty principal submatrix \(M\).
Fix \(x\in\mathbb T^r\) and put \(L(z)=(1+z^2)I-zM(x)\).
Off the finite zero set of \(\det L(z)\),
\[
 \frac{F_{M'}(z,x)}{F_M(z,x)}
   =(L(z)^{-1})_{ii}
   =\sum_j\frac{q_j}{1-\lambda_j(x)z+z^2},
       \qquad q_j\ge0,\quad\sum_jq_j=1 .                              \tag{6}
\]
Indeed, replacing column \(i\) of \(L(z)\) by the coordinate vector \(e_i\) gives determinant \(F_{M'}(z,x)\) by expansion in that column.
Writing \(e_i=L(z)(L(z)^{-1}e_i)\) and expanding by linearity gives \((L(z)^{-1})_{ii}\det L(z)\), since every other term has a repeated column.
In an orthonormal eigenbasis of \(M(x)\) the \(q_j\) are the squared moduli of the coordinates of \(e_i\).

Choose \(w_j\) with \(w_j+w_j^{-1}=\lambda_j(x)\).
For the rational function \(J(z)=(1-z^2)F_{M'}(z,x)/F_M(z,x)\), (6) gives
\[
       J(z)=\sum_jq_j
         \left(\frac1{1-w_jz}+\frac1{1-w_j^{-1}z}\right)-1 .           \tag{7}
\]
This identity also holds for \(w_j=1,-1\), with two equal summands.
Regard the last term as weight \(-1\) at the node zero.
The sum of the absolute weights is at most three after combining equal nodes.

We use only the analytic estimate [following (4) in C147 v201](Yin_C_G0147_v201.md#transform), with variation bound three.
It yields
\[
             \int_{\mathbb T}\log^+|J(\rho z)|\,d\nu(z)
                   \le K(3),\qquad
             K(b)=2\log\big(1+(1+8\sqrt2)\sqrt b\big),                \tag{8}
\]
where \(\nu\) is probability arclength and \(0<\rho<1\) avoids the finitely many radii at which a denominator in (7) vanishes on the integration circle.
The analytic argument needs no integrality of Taylor coefficients on the fibre.
For a node \(w\) with \(\rho|w|>1\), replace its kernel on the circle by
\[
             \frac1{1-\rho w z}
                  =1-\frac1{1-(\rho w)^{-1}\bar z}.
\]
The resulting constant has modulus at most three.
The terms with \(\rho|w|<1\) use the nodes \(\rho w\) in the variable \(z\), and the reflected terms use \((\rho w)^{-1}\) in the variable \(\bar z\).
Each of these two finite measures has total variation at most three, and both are supported strictly inside the disk.
Splitting each into the positive and negative parts of its real and imaginary parts gives at most eight positive measures.
For each nonzero such measure \(\sigma\) of mass \(b\), the function \(J_\sigma(u)=\int(1-tu)^{-1}\,d\sigma(t)\) has positive real part on the closed disk and \(J_\sigma(0)=b\).
Its principal square root is holomorphic on a neighborhood of the closed disk and has argument in \([-\pi/4,\pi/4]\) on the disk.
Thus \(|J_\sigma|^{1/2}\le\sqrt2\,\Re\sqrt{J_\sigma}\) on the circle, and integrating the Taylor series of the square root gives \(\int |J_\sigma|^{1/2}\,d\nu\le\sqrt{2b}\).
Reflection of the circle preserves the integral.
Subadditivity of the square root gives \(\int |J(\rho z)|^{1/2}\,d\nu\le(1+8\sqrt2)\sqrt3\).
The bound \(\log^+ u\le2\log(1+\sqrt u)\) and concavity give (8).

For each fixed \(x\), take a sequence of allowed radii increasing to one.
The integrands converge off a finite set and are nonnegative, so [Fatou's lemma, Tao11, Corollary 1.4.47, p. 110](../literature/pdf/Tao11--author-preliminary.pdf#page=126) gives the same bound at radius one.
Also
\[
   \int_{\mathbb T}\log^+\frac1{|1-z^2|}\,d\nu
        =\int_{\mathbb T}\log^+|1-z^2|\,d\nu\le\log2
\]
because \(m(1-z^2)=0\).
It follows that the mean of \(\log^+|F_{M'}/F_M|\) in \(z\) is at most \(K(3)+\log2\), uniformly in \(x,M,i\).
The ratios are Borel off the null sets of denominator zeros, where we may set the integrands to zero.
Thus the same bound holds on the product torus without any measurable choices of eigenvectors or radii.

Delete the \(k\) coordinates of (4) one at a time in any order.
The successive determinant ratios telescope to \(F_C/F_A\) almost everywhere.
By subadditivity of the positive logarithm under multiplication, (4) and (5) imply
\[
                  h(F_A,F_C)\le H_B:=B+R_B\big(K(3)+\log2\big).          \tag{9}
\]

<a id="presentation"></a>
## A short presentation in the original exponent lattice

We need the following consequence of [C147 v203, (1)](Yin_C_G0147_v203.md#estimate).
For every \(H\ge0\), if \(d\ge1\) and \(U,V\) are nonzero integer Laurent polynomials in \(Y=(Y_1,\ldots,Y_d)\) with \(h(U,V)\le H\), then there are nonzero integer Laurent polynomials \(P,Q\) in the same variables satisfying
\[
      UQ=VP,\qquad
      \max(\ell(P),\ell(Q))\le L(H):=
        \left\lceil\exp\!\big(\exp(C_1(2+H))\big)\right\rceil .          \tag{10}
\]
Here \(\ell\) denotes the sum of absolute coefficients, and \(C_1>0\) is the absolute constant in that one-variable estimate.
The number of terms in either polynomial is therefore at most \(L(H)\).
There is no requirement that the presentation be reduced.

<a id="projection"></a>
### Choosing a projection after fixing the length bound

For integers \(N\ge1\) let \(e(N)=(1,N,\ldots,N^{d-1})\) and write \(U_N(t)=U(t^{e(N)})\), \(V_N(t)=V(t^{e(N)})\).
Every fixed nonzero integer vector has nonzero pairing with \(e(N)\) for all sufficiently large \(N\), since the pairing is a nonzero polynomial in \(N\).
Thus the original exponents remain distinct within each polynomial for all large \(N\).

We recall the argument of [C934 v4 on specialization of heights](Yin_C_G0934_v4.md#specialization) to specify the order of choices.
For an independent variable \(W\), Jensen's formula in that variable gives \(h(U,V)=m(U+WV)\), and likewise for the projected pair.
For each fixed sufficiently large \(N\), choose an integer \(j(N)>N^{d+1}\) with
\[
          |m(U_N+t^{j(N)}V_N)-h(U_N,V_N)|<1/N .
\]
This is possible by [Lawton's theorem as stated in Den09, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) for the fixed Laurent polynomial \(U_N(t)+W V_N(t)\) and the vector \((1,j)\) as \(j\to\infty\).
The theorem gives convergence of exponential measures, and the limit is positive.
For the vectors \((e(N),j(N))\) the minimum sup norm of a nonzero integral relation also tends to infinity.
In a fixed bounded box of relations a nonzero last coefficient would give a term of magnitude at least \(j(N)\), larger than the combined contribution of the first \(d\) entries for large \(N\).
A zero last coefficient is covered by the fixed-vector observation and finiteness of the box.
Applying the same theorem to the single fixed polynomial \(U+WV\) now gives \(h(U_N,V_N)\to h(U,V)\).

Let \(S\) be the union of the supports of \(U,V\), with support consisting of exponent vectors having nonzero coefficients.
Write \(L=L(H)\).
Fix \(N\) large enough for \(h(U_N,V_N)\le H+1\) and for \(e=e(N)\) to have nonzero pairing with every nonzero vector that is a sum of at most \(2L\) members of \(S-S\).
This is a finite list determined before choosing the short polynomials.
In particular projection is injective on \(S\).
Multiplying \(U_N,V_N\) by one common power of \(t\) clears negative exponents without changing their height or quotient.
C147 v203 now gives nonzero integer polynomials \(P_0,Q_0\) with
\[
                 U_N Q_0=V_N P_0,\qquad
                 \ell(P_0),\ell(Q_0)\le L .                           \tag{11}
\]
The required integral input and probability arclength are exactly those of that estimate.

<a id="collisions"></a>
### Lifting the equalities of exponents

Make one vertex for each nonzero term of \(P_0\) or \(Q_0\), keeping their two lists separate.
There are at most \(2L\) vertices.
At vertex \(i\) denote the term by \(c_i t^{n_i}\) and put
\[
             D_i=
             \begin{cases}
                c_i U,& i\text{ from }Q_0,\\
               -c_i V,& i\text{ from }P_0 .
             \end{cases}
\]
Equation (11) reads \(\sum_i t^{n_i}D_i(t^e)=0\).
Each pair \((i,u)\) with \(u\in\operatorname{supp}D_i\) contributes its coefficient at exponent \(n_i+e\cdot u\).
Join two distinct pairs \((i,u),(j,v)\) having the same exponent by an edge between their vertices, allowing parallel edges.
There are no loops since projection separates \(S\).
Orienting this edge from \(i\) to \(j\) gives the label \(u-v\), negated on reversal, and
\[
                     n_j-n_i=e\cdot(u-v).                             \tag{12}
\]
The labels around every simple cycle sum to zero in \(\mathbb Z^d\).
Indeed their sum pairs to zero with \(e\) by (12) and contains at most \(2L\) differences from \(S-S\), including for a cycle of two parallel edges.

Choose a spanning tree in each component and assign a vector \(p_i\in\mathbb Z^d\) at each vertex by summing the labels along the tree path from a root with assigned vector zero.
Then \(p_j-p_i=u-v\) on every tree edge and also on each remaining edge by the cycle it makes with the tree.
Within a component \(e\cdot p_i-n_i\) is constant by (12).
In particular, distinct terms of the same original polynomial in that component have distinct vectors.
Translate all vectors in each component by a common integer vector chosen to keep them distinct from those of the preceding components.
This is possible since only finitely many translations are excluded at each step and \(d\ge1\).

Obtain \(P,Q\) from \(P_0,Q_0\), respectively, by replacing each \(c_i t^{n_i}\) by \(c_iY^{p_i}\) after these translations.
Both polynomials remain nonzero and their lengths are unchanged.
All terms at any one exponent in the expansion of (11) now occur at a single vector, since every edge gives \(p_i+u=p_j+v\).
Their coefficient sum was zero.
Even if different such groups merge, the coefficient sum at each resulting vector is still zero.
Thus \(UQ-VP=0\) in the original Laurent ring, proving (10).

<a id="resonance"></a>
## Specialization when a denominator vanishes identically

Take \(d=r+1\), \(Y=(z,X)\), \(U=F_A\) and \(V=F_C\).
By (9)–(10) we have \(UQ=VP\) with \(\ell(P),\ell(Q)\le L_B:=L(H_B)\).
First let \(s=1\) and write \(a=(a_0,\ldots,a_r)\), so \(G(t)=U(t^a)\ne0\).
Here we index the \(d\) coordinates by \(0,\ldots,r\), starting with \(z\).

Choose \(w\in\mathbb Z^d\) whose pairing separates the finite union of the supports of \(U,V,P,Q\), for example a sufficiently large choice of \(e(N)\).
For \(E\) among these four polynomials consider
\[
              \widetilde E(t,\xi)=E\big((t^{a_j}(1+\xi)^{w_j})_{0\le j\le r}\big)
                           \in\mathbb Z[t^{\pm1}][[\xi]].
\]
It is nonzero.
Indeed the powers of \(1+\xi\) coming from distinct monomials of \(E\) are distinct.
After shifting all these powers to nonnegative integers by one common factor, they are linearly independent over \(\mathbb Q(t)\) by the invertible change of variable from \(\xi\) to \(1+\xi\).
The common factor is a unit in the series ring.
Write \(b(E)\) for the least power of \(\xi\) with a nonzero coefficient and \(E^\circ(t)\) for that coefficient.
For any \(j\ge0\), a term \(d_uY^u\) contributes only
\(d_u\binom{w\cdot u}{j}t^{a\cdot u}\) to the coefficient of \(\xi^j\), also for a negative exponent of \(1+\xi\).
Consequently
\[
            \#\operatorname{supp}P^\circ,\ \#\operatorname{supp}Q^\circ
                         \le L_B .                                    \tag{13}
\]
We need no bound on their coefficients.
Since the coefficient ring is an integral domain, orders add and first nonzero coefficients multiply.
Here \(b(U)=0\) and \(U^\circ=G\).
The identity of products therefore gives
\[
           b(Q)=b(V)+b(P),\qquad GQ^\circ=V^\circ P^\circ .              \tag{14}
\]
This covers simultaneous vanishing of the specialized numerator and denominator.

We now identify the entire contribution of \(V^\circ\).
Since \(V\) is integral and \(m(V)=0\), [Boyd, Boy81, §5, p. 459](../literature/pdf/Boy81--published.pdf#page=7) gives
\[
                  V(Y)=\pm Y^u\prod_j\Phi_{d_j}(Y^{v_j}),               \tag{15}
\]
with \(d_j\ge1\), \(v_j\ne0\), and \(\Phi_d\) the \(d\)-th cyclotomic polynomial.
This uses the measure-one characterization after removing negative powers by a monomial, as in [C917 v36](Yin_C_G0917_v36.md#half-plane).
Any nonzero constant factors in such a product have absolute value one by nonnegativity of the other measures.
The product may be empty.

For a factor \(\Phi_l(Y^v)\) with \(h=a\cdot v\ne0\) the first coefficient is \(\Phi_l(t^h)\) at order zero.
For \(h>0\) this is the product over all \(j\) with \(j/\gcd(j,h)=l\) of \(\Phi_j(t)\).
Indeed the roots are exactly the roots of unity of these orders, all simple, and the polynomials are monic.
For \(h<0\) inversion preserves the set of primitive \(l\)-th roots and gives the same conclusion with \(|h|\) up to a sign and a power of \(t\).
If \(h=0\) and \(l>1\), the first coefficient is the nonzero integer \(\Phi_l(1)\).
If \(h=0\) and \(l=1\), the factor becomes \((1+\xi)^{w\cdot v}-1\).
Here \(w\cdot v\ne0\), since otherwise \(\widetilde V\) would vanish identically.
The first coefficient is \(w\cdot v\) at order one.
Multiplying these contributions with all multiplicities gives
\[
                   V^\circ=c\,t^b D(t),\qquad
                   c\in\mathbb Z\setminus\{0\},\quad b\in\mathbb Z,      \tag{16}
\]
where \(D\) is a product of cyclotomic polynomials, allowing the empty product.
In particular collapsed factors can contribute a nonunit scalar.
Equations (14) and (16) keep this scalar in the equality
\[
                         \frac{G(t)}{D(t)}
                              =c\,t^b\frac{P^\circ(t)}{Q^\circ(t)} .     \tag{17}
\]

<a id="gap"></a>
## Excluding small positive measures

Use the absolute constants \(c_*,\mu_0>0\) in the [support bound of C147 v204, (2)](Yin_C_G0147_v204.md#separation).
Set
\[
          \delta(B)=\min\left\{\log2,\ \mu_0,\quad
                    \exp\left(-\left(1+\frac{\log L_B}{c_*}\right)^2\right)
                        \right\}>0 .                                  \tag{18}
\]
Suppose \(0<\mu=m(G)<\delta(B)\).
The first and last nonzero coefficients of \(G\) have absolute value at most \(e^\mu<2\) by the root formula in both orientations, so each has absolute value one.
Remove a monomial and a sign to give an ordinary integer polynomial \(G_0\) with constant term one and \(m(G_0)=\mu\).
It has a nontorsion root since otherwise the root formula with leading coefficient of absolute value one would give zero measure.

In C147 v204 take the input pair \((G_0,1)\) with the empty numerator correction and denominator correction \(D\) from (16).
The nontorsion zero belongs to the input quotient and the sum of the two input measures is \(\mu\).
By (17) the ratio \(G_0/D\), up to a nonzero scalar and an integral power of \(t\), is represented by \(P^\circ,Q^\circ\).
Separate monomial shifts clear their negative powers without changing their support sizes.
The cited bound allows these shifts, the scalar, common factors and arbitrary complex coefficients.
Thus (13) gives
\[
               L_B\ge\max\{\#\operatorname{supp}P^\circ,
                                 \#\operatorname{supp}Q^\circ\}
                      >\exp\!\big(c_*\sqrt{\log(1/\mu)}\big)>L_B ,
\]
where the last inequality follows from (18).
This proves (1) in one variable, including constant nonzero specializations.

For \(s\ge2\) and fixed \(G\ne0\), specialize \(T=(t,t^N,\ldots,t^{N^{s-1}})\).
For all sufficiently large \(N\) the result is nonzero by separation of its fixed support, and its logarithmic measure tends to \(m(G)\) by the same Lawton theorem.
Every such substitution composed with the original one is a one-variable monomial substitution of \(F_A\).
The measures lie in the closed set \(\{0\}\cup[\delta(B),\infty)\), hence so does their limit.
For \(s=0\) one may use the constant substitution in one variable.
This finishes the proof of (1).

<a id="scope"></a>
## Consequences and limits of the obstruction

For a sequence of nonzero specializations with \(m(G_i)\to0^+\), (1) would force \(m(F_{A_i})\to\infty\), since even a bounded subsequence would contradict the gap at its bound \(B\).
In particular, suppose the complete specialization is a signed monomial times a cyclotomic product times \(P_i(t)^{h_i}\), with \(h_i\) a positive integer.
The obstruction applies whenever \(0<h_i m(P_i)\to0\).
It retains the full polynomial identity (14) with all arithmetic coefficients and multiplicities, in keeping with the [limitation on rational linear observations in C910 v16](Yin_C_G0910_v16.md#statement).
Divisibility by \(P_i\) alone leaves the contribution of the other factors uncontrolled.

A representation of an input by a monomial specialization alone gives no uniform bound on the independent measure.
The [two-by-two construction of C934 v2, (3)–(4)](Yin_C_G0934_v2.md#polynomial) illustrates the distinction.
The theorem here assumes integral Hermitian Laurent entries and leading coefficient one in \(z\).
It does not cover an arbitrary rational matrix with a clearing factor, or an arbitrary matrix similar to a Hermitian matrix.
A failure of this particular transfer to produce bounded independent measures supplies no sequence of positive integer polynomial measures tending to zero.
The unrestricted Lehmer problem remains open in this argument.

<a id="sources"></a>
## Project proof and scope of the inputs

This candidate proof is a project deduction developed by the assigned research agent for Sheng Yin on 2026-12-15T18:04 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [independent-variable question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The agent proposed comparing arbitrary monomial specializations at bounded independent measure.
The coordinating researcher specified the use of the logarithmic transform estimate for minor ratios and the lifting of the short relation by a graph of exponent collisions.
The [fixed matrix argument](Yin_C_G0147_v127.md#parent) and the [specialization bounds for shifted matrices](Yin_C_G0934_v2.md#statement) provide comparisons.
Here the deletion takes place on the original labels and the short relation is lifted before making the prescribed substitution.
For a related lifting of factorizations by persistent equalities of exponents see [C345 v338](Yin_C_G0345_v338.md#lifting).

The deletion uses the [pencil gap and spectral integral of C934 v1](Yin_C_G0934_v1.md#decision-laurent-matrix-gap) at the scope of [R1932](../audits/reviews/Yin_R_G1932_v1.md#finding).
For the successive minors we use the [analytic estimate of C147 v201](Yin_C_G0147_v201.md#transform) checked in [R1477](../audits/reviews/Yin_R_G1477_v1.md#the-moment-function-and-its-range-of-application).
The [one-variable presentation of C147 v203](Yin_C_G0147_v203.md#estimate) checked in [R1480](../audits/reviews/Yin_R_G1480_v1.md#finding) gives (11).
The [support separation of C147 v204](Yin_C_G0147_v204.md#separation) checked in [R1481](../audits/reviews/Yin_R_G1481_v1.md#finding) applies to (17).
The argument for convergence of the pair heights is included above at its use, independently of any gap for domination of moduli.
The earlier reviews concern their own inputs only.

For the external results we use the cited statements at the indicated scopes.
In MS12, arXiv:0907.0371v1, I checked Theorem 1 on p. 2, the principal submatrix convention on p. 6 and the catalogue locations on pp. 16 and 21–22, using [MS12-U002](../audits/literature/MS12/Yin_U002.md#ms12-u002) for the order bound.
In Tro22, the Winter 2022 Caltech notes, I checked the spectral resolution on PDF p. 12, also covered by [R1934](../audits/reviews/Yin_R_G1934_v1.md#source-and-review-scope).
The interlacing reference identifies the Hermitian compression inequality proved directly after (2).
I used [Den09-U001](../audits/literature/Den09/Yin_U001.md#mahler-measure) for Jensen's formula with circle zeros in §1, pp. 1–2, and checked the Lawton statement on p. 12 of the same preprint, arXiv:0905.0604v1.
I checked the statement of the measure-one characterization in the published Boy81, §5, p. 459, also inspected in [R1558](../audits/reviews/Yin_R_G1558_v1.md#source-completeness-and-inspection-limits), and the two cited measure-theory statements in the author's preliminary edition of Tao11.
These uses rely on the statements and their applicability without a new audit of the source proofs or the matrix classification.

## Assessment history

### Decision bounded-independent-cost

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:24 |
| status | proved |
| reason | Disjoint noncyclotomic principal blocks bound the deletion count. Passing to leading transverse coefficients preserves the necessary quotient through simultaneous vanishing. Any shrinking sequence represented by these entire specializations would have independent measures tending to infinity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Theorem](#statement) | The full specialization theorem under a bound on the measure in the independent variables, with arbitrary monomial relations, nonzero output, all content and all multiplicities. |
| argument | [Reduction](#proof) | Equation (2), logarithmic integrability, monicity and two-sided rank comparison. |
| argument | [Row counts](#rows) | Number of polynomial entries, zero rows, exceptional values and the floor in the bound. |
| argument | [Witness](#witness) | Finite translation matrix, minimal order, projection to original labels and the independent gap (3). |
| argument | [Deletion](#deletion) | Uncoupled principal blocks, summation, neighbor count, codimension (4) and terminal spectrum. |
| argument | [Minor ratios](#height) | Equations (5)–(9), cofactor weights, repeated nodes, reflection, radial limits, measurability and telescoping. |
| argument | [Presentation](#presentation) | Full dimension-free assertion (10) with integer lengths in the original lattice. |
| argument | [Projection](#projection) | Two fixed-input limits, finite exclusions before (11), common monomial shift and constants. |
| argument | [Lifting](#collisions) | Equation (12), parallel edges, integral potentials, component translations, term counts and all cancellations. |
| argument | [Resonance](#resonance) | Equations (13)–(17), arbitrary signed exponents, simultaneous vanishing, cyclotomic multiplicities and nonunit scalars. |
| argument | [Gap](#gap) | Equation (18), endpoint coefficients, nontorsion zero, corrected quotient, strict inequalities and every output dimension. |
| argument | [Transfer limits](#scope) | Bounded subsequences, full powers, arithmetic information, divisibility and the excluded matrix classes. |
| argument | [Inputs](#sources) | Roles and limits of project proofs, comparisons and external statements, including the Jensen locator. |
| dependency | [Pencil](Yin_C_G0934_v1.md#pencil) | Independent variable, clearing factor one and (3) with the first constant. |
| dependency | [Scalar bound](Yin_C_G0934_v1.md#scalar) | Null sets and integrability, quadratic roots and (4)–(5) for integral entries. |
| dependency | [Columns](Yin_C_G0934_v1.md#columns) | Spectral integral (7), convex combinations and (9) at index 17 for integral matrices. |
| dependency | [Radius](Yin_C_G0934_v1.md#radius) | Integer column sums, finite Fourier blocks and the MS12 contradiction. |
| dependency | [Pencil selection](Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Inspected the selected proof and R1932 at the integral independent-variable scope. |
| dependency | [Pair height](Yin_C_G0147_v199.md#height) | Identity (1) with ordinary circle arclength normalized to mass one. |
| dependency | [Transform](Yin_C_G0147_v201.md#transform) | The radial logarithmic estimate after (4) for finite variation three, without integral Taylor coefficients. |
| dependency | [Integer length](Yin_C_G0147_v203.md#estimate) | Presentation part of (1) on normalized arclength for every nonzero integral pair. |
| dependency | [Translates](Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass and shift count in (2). |
| dependency | [Rounding](Yin_C_G0147_v203.md#rounding) | Entropy estimates, mesh, finite output, exact collision and length. |
| dependency | [Length selection](Yin_C_G0147_v203.md#decision-quantitative-pair) | Current arclength qualification and scope of R1480. |
| dependency | [Support](Yin_C_G0147_v204.md#separation) | Equation (2) for arbitrary complex presentations up to scalars and powers, with the full denominator correction. |
| dependency | [Support selection](Yin_C_G0147_v204.md#decision-quantitative-separation) | Selected evidence through (2) only. |
| dependency | [Height convention](Yin_C_G0934_v4.md#comparison) | Multivariable definition and the order of the two arguments. |
| dependency | [Height convergence](Yin_C_G0934_v4.md#specialization) | Diagonal Lawton argument only, independently checked in v6. |
| dependency | [Measure one](Yin_C_G0917_v36.md#half-plane) | Earlier use of Boy81 after clearing Laurent powers only. |
| dependency | [Den09 U001](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Haar convention and recorded Laurent root formula. |
| dependency | [Root formula](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Full coefficient, multiplicities and boundary zeros. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula and boundary convention. |
| dependency | [Lawton](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Sup norm of shortest relations and allowance of zeros. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Preliminary edition, Theorem 1.7.15, pp. 200–201, nonnegative Borel parts on finite product spaces. |
| dependency | [Fatou](../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47, p. 110, nonnegative functions along fixed-fibre radial sequences. |
| dependency | [Tro22](../literature/references.bib) | Caltech ACM 204, Winter 2022, [Notation, PDF p. 12](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) and [Project 2, Theorem 2.2, p. 218](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=231) via the two source checks below. |
| dependency | [Bin22](../literature/pdf/Bin22.pdf#page=1) | 27 October 2022, §1, real eigenvalues and complete unitary diagonalization. |
| dependency | [Minimal order](../audits/literature/MS12/Yin_U002.md#ms12-u002) | Theorem 1 and §6 for arbitrary symmetric integer matrices. |
| dependency | [Matrix gap](../audits/literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2 for the whole reciprocal polynomial in v1. |
| dependency | [Boy81](../literature/pdf/Boy81--published.pdf#page=7) | Published §5, p. 459, integral measure-one factorization, up to sign and monomials. |
| support | [Shifted matrix](Yin_C_G0934_v2.md#statement) | Conventions for the illustrative determinant only. |
| support | [Polynomial example](Yin_C_G0934_v2.md#polynomial) | Equations (3)–(4) as a comparison of the two measures. |
| support | [Observation limit](Yin_C_G0910_v16.md#statement) | Fixed-degree reciprocal hypotheses for the comparison. |
| support | [Constant matrices](Yin_C_G0147_v127.md#deletion) | Comparison of vertex deletion with deletion of entire orbits. |
| support | [Earlier quotient](Yin_C_G0147_v127.md#parent) | Comparison only with the constant-matrix Schur complement. |
| support | [Earlier lifting](Yin_C_G0345_v338.md#lifting) | Comparison only with persistent equalities on a subsequence. |
| support | [R1932](../audits/reviews/Yin_R_G1932_v1.md#finding) | Independent checks of the integral pencil, its first gap and source statements. |
| support | [R1477 transform](../audits/reviews/Yin_R_G1477_v1.md#the-moment-function-and-its-range-of-application) | Reflection and positive-real-part estimate only. |
| support | [R1480](../audits/reviews/Yin_R_G1480_v1.md#finding) | Arclength qualification, analytic separation and quantitative length argument. |
| support | [R1481](../audits/reviews/Yin_R_G1481_v1.md#finding) | Support bound through (2), its complex presentation hypotheses and checked sources. |
| support | [R1630](../audits/reviews/Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22 principal compression locator and ordering convention only. |
| support | [R1934](../audits/reviews/Yin_R_G1934_v1.md#source-and-review-scope) | Tro22 self-adjoint spectral resolution locator only. |
| support | [R1558](../audits/reviews/Yin_R_G1558_v1.md#source-completeness-and-inspection-limits) | Boyd statement, implicit sign and separate Jensen references. |
| review | [R1942](../audits/reviews/Yin_R_G1942_v1.md#finding) | Independent whole-proof review of the principal blocks, resolvent integrals, lifting, resonant substitutions and the fixed-support estimate, including current checks of the earlier quantitative quotient results. |

## Current assessment

[Selected decision](#decision-bounded-independent-cost)
