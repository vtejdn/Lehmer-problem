---
author: Yin
---

# Three signed reciprocal pairs in a rational relation on six powers

<a id="origin"></a>
## The two ends of a six-term relation

On 1 January 2027 UTC I developed this proof draft for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer question](../tasks/Yin_T_G0002_v1.md#contract).
The [five-term reduction](Yin_C_G0901_v622.md#polygon) uses [opposite edges](Yin_C_G0901_v622.md#pentagon) of a reciprocal divisor to restrict the positions of the terms.
Here the two terms between two binomial edges can have different heights.
Eliminating the nearer term on a common branch gives a polynomial with at most four terms on the edge.
Its multiplicity bounds the denominator of the two relative heights unless the whole relation is reciprocal up to sign.
The [triangular faces in L462 v202](../ledger/Yin_L_G0462_v202.md#isogenies) suggested the argument in dimension three, which we give below for the actual varying polynomials.

<a id="statement"></a>
## Necessary positions, coefficients and estimates at large conjugates

Use natural logarithms and the [Haar probability normalization of Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(X)=a\prod_i(X-\gamma_i)\) and an algebraic number \(\alpha\) with primitive integer minimal polynomial \(P_\alpha\) of positive leading coefficient, put
\[
 m(P)=\log|a|+\sum_i\log\max(1,|\gamma_i|),\qquad
 h(\alpha)=\frac{m(P_\alpha)}{[\mathbb Q(\alpha):\mathbb Q]} .
\]
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing zero roots, with multiplicities retained and boundary roots allowed.
We use the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Consider any sequence of nonzero algebraic numbers \(\alpha\) of infinite multiplicative order with \(0<\mu=m(P_\alpha)\to0\).
At each index choose any nonzero rational relation on at most six distinct integral powers of \(\alpha\).
Discard terms with zero coefficient and scale to a primitive integer coefficient vector.
There are no restrictions on the coefficient sizes, the common dilation of the exponent differences or the degrees of powers.

Write \(\mathcal A=\mathbb Q^{\rm ab}\) and put
\[
 D=\min_{q\ge1}[\mathcal A(\alpha^q):\mathcal A],\qquad
 \ell=\frac{[\mathcal A(\alpha):\mathcal A]}D,\qquad
 e=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q],\qquad
 z=\alpha^\ell,\qquad d=[\mathbb Q(z):\mathbb Q].
\]
Here \(\ell\) is a positive integer.
The following conclusions hold on the tail of the entire sequence.
Both \(\alpha\) and \(z\) are units conjugate over \(\mathbb Q\) to their inverses, and
\[
 \begin{gathered}
 D\to\infty,\qquad e\ll(\log D)^4,\qquad
 [\mathbb Q(\alpha):\mathbb Q(z)]=\ell,\qquad d=eD,\qquad
 m(P_z)=d h(z)=\mu,\\
 {}[\mathbb Q(z^a):\mathbb Q]\ge D\qquad(0\ne a\in\mathbb Z).
 \end{gathered}                                                     \tag{1}
\]
The relation has exactly six terms, which we write as \(\sum_{j=0}^5 q_j\alpha^{N_j}=0\) with \(N_0<\cdots<N_5\).
Every proper sublist of the powers is rationally independent.
Set
\[
 n_j=(N_j-N_0)/\ell,\qquad W=n_5,\qquad k=n_1,\qquad t=n_2,\qquad
 F(X)=\sum_{j=0}^5 q_j X^{n_j}.
\]
All \(n_j\) are integers, \(F(z)=0\), and for one sign \(\epsilon\in\{1,-1\}\) at each index,
\[
 \boxed{\quad (n_j)_{j=0}^5=(0,k,t,W-t,W-k,W),\qquad
              q_j=\epsilon q_{5-j}\quad(0\le j\le5).\quad}           \tag{2}
\]
In particular \(N_j+N_{5-j}=N_0+N_5\).
For \(L=\log\max_j|q_j|\) and \(H=1+\log d+\log\|F\|_1\), where \(\|F\|_1=\sum_j|q_j|\), we have
\[
 W=D^{1+o(1)},\qquad \log d\sim\log D,\qquad
 \log d\ll L\asymp H\asymp Wh(z)\le D^{o(1)} .                       \tag{3}
\]
The upper bound \(D^{o(1)}\) means at most \(D^\eta\) eventually for every fixed \(\eta>0\).

There is an absolute \(0<\delta<1/4\) for which
\[
 \boxed{\quad k/W\ll\mu^2,\qquad 0<k<\delta W,\qquad
              2\delta W<t<W/2,\qquad |q_4|>|q_5|.\quad}              \tag{4}
\]
Thus \(F\) is a multiple of \(P_z\) in \(\mathbb Z[X]\) with two terms at each end, both differences equal to \(k\), and the remaining terms in \([\delta W,(1-\delta)W]\).
In particular \(1+\log d+\log\|F\|_1\le CWh(z)\) for an absolute \(C>0\) at these same two ends.

For each complex embedding \(\tau\) of \(\mathbb Q(z)\) let \(\gamma=\tau z\), \(u_\tau=\log|\gamma|\), and put \(\lambda=\max_\tau u_\tau\).
Then
\[
 d\lambda\ge\frac1{20\mu},\qquad
 d\sum_{u_\tau\ge 1/(40d\mu)}u_\tau^2\ge\frac1{40}.                  \tag{5}
\]
Both ends give the same rational number \(R=-q_4/q_5=-q_1/q_0\).
For every \(u_\tau>0\),
\[
 \begin{aligned}
 |q_5\gamma^k+q_4|&=|q_0\gamma^k+q_1|
       \le 4\exp\bigl(L-(t-k)u_\tau\bigr),\\
 |1-R\gamma^{-k}|&\le \|F\|_1\exp(-t u_\tau).
 \end{aligned}                                                       \tag{6}
\]
In particular for \(W u_\tau\ge4H/\delta\) the second error is at most \(\exp(-3\delta W u_\tau/4)\), and
\[
 \left|(\gamma/|\gamma|)^k-R/|R|\right|
              \le 2\exp(-3\delta W u_\tau/4).
\]
For every fixed \(c>0\) this condition holds eventually at all \(u_\tau\ge c/d\), where
\[
 |q_5\gamma^k+q_4|\le4\exp(L-c\delta W/d)=o(d^{-A})
                  \quad\text{for every fixed }A>0.                  \tag{7}
\]
The constants in (1)–(6) are absolute.
The source qualifications for the inputs are [given below](#scope).

<a id="compression"></a>
## Passing to the power of least relative degree

Both extreme coefficients of \(P_\alpha\) have absolute value at most \(\exp\mu<2\) eventually, so \(\alpha\) is a unit.
By [Smy71, published edition, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), its inverse is a conjugate once \(\exp\mu\) is below the real root greater than one of \(X^3-X-1\).
Here \(\alpha\) is an algebraic integer distinct from \(0,1\).
The same embedding inverts \(z\).

Apply [C944 v6, (3)–(4)](Yin_C_G0944_v6.md#compression) at a power attaining \(D\).
This gives the integrality of \(\ell\), the two degree identities and \(d h(z)=\mu\).
Every nonzero power of \(z\) has degree \(D\) over \(\mathcal A\) by inclusion and minimality.
The [rational-base deduction from AD07, Theorem 1.3](../audits/literature/AD07/Yin_U001.md#rational-base) applied to \(z\) over \(\mathcal A\) gives
\[
 \mu/e=D h(z)\gg\frac{(\log\log(5D))^3}{(\log(2D))^4}.
\]
This forces \(D\to\infty\), \(e\ll(\log D)^4\) and \(h(z)\gg1/(D(\log D)^4)\), proving (1).

By [C901 v625, (1)](Yin_C_G0901_v625.md#statement) every list of at most five distinct integral powers is eventually independent over \(\mathbb Q\).
Thus the given relation has six terms and no proper nonempty zero subsum.
The list of powers has rank five.
Grouping by residues modulo \(\ell\) gives a separate vanishing sum in each occupied residue since \(1,\alpha,\ldots,\alpha^{\ell-1}\) are independent over \(\mathbb Q(z)\).
There is only one residue, and division by \(\alpha^{N_0}\) gives the claimed integer exponents and \(F(z)=0\).
The rational kernel of the list is unchanged.

Apply [C944 v6, (1)](Yin_C_G0944_v6.md#statement) and [C944 v7, (1)](Yin_C_G0944_v7.md#statement) with six terms and rational coefficient ratios to the original span \(\ell W\).
Primitivity identifies the projective coefficient height with \(L\), and \(\ell W h(\alpha)=Wh(z)\).
It follows that \(\log D\ll L\), \(\log D\ll Wh(z)\) and \(Wh(z)\le D^{o(1)}\).
The lower bound on \(h(z)\) and \(W\ge d\) give \(W=D^{1+o(1)}\).

For clarity we give the [minor comparison](Yin_C_G0944_v6.md#dependence) and [gap comparison](Yin_C_G0944_v6.md#coefficients) at the actual six terms.
The rows \(((\tau z)^{n_j})_{j=0}^5\) have rank five by applying the invertible embedding matrix of the power basis to the rational coordinate matrix.
The signed maximal minors of five independent rows are proportional to \((q_j)_j\).
Over a splitting field their local maximum is bounded by the product of the row maxima with an extra \(5!\) at infinity.
Summing with the absolute height weights and using \(h(\tau z)=h(z)\) bounds \(L\) by \(\log(5!)+5Wh(z)\).
For \(0\le j<5\), the nonzero algebraic integer
\[
 U_j=\sum_{i>j}q_i z^{n_i-n_{j+1}}
    =-\sum_{i\le j}q_i z^{n_i-n_{j+1}}
\]
has conjugate modulus at most \(\|F\|_1\) for \(|\tau z|\le1\) and at most \(\|F\|_1|\tau z|^{-(n_{j+1}-n_j)}\) otherwise.
Its absolute norm is at least one, so \((n_{j+1}-n_j)h(z)\le\log\|F\|_1\).
Summing and using \(L\le\log\|F\|_1\le L+\log6\) gives (3).

<a id="lift"></a>
## A divisor through the lifted point

For (2) we work on an arbitrary infinite subsequence and pass to further subsequences.
Apply [C944 v4, (6)](Yin_C_G0944_v4.md#coordinates) over \(\mathbb Q\) at \(z\) with span (3).
There are fixed \(2\le r\le5\) and \(\rho>0\), integral rows \(b_j\) and an integral column \(w\) satisfying
\[
 b_0=0,\quad b_j w=n_j,\quad \operatorname{span}_{\mathbb R}\{b_j\}=\mathbb R^r,
 \qquad
 \max_j\|b_j\|_\infty\le D^{o(1)},\quad \|w\|_2=D^{1+o(1)},\quad
 \min_{0\ne v\in\mathbb Z^r,\ vw=0}\|v\|_\infty\ge D^\rho .
                                                                    \tag{8}
\]
Indeed rank one would give an equation of degree at most \(D^{o(1)}\) at a nonzero power of \(z\), contrary to (1).
Write \(Z^b=\prod_i Z_i^{b_i}\) for a row \(b\), and set
\[
 G(Z)=\sum_{j=0}^5 q_j Z^{b_j},\qquad p=(z^{w_1},\ldots,z^{w_r}).
\]
Then \(G(T^w)=F(T)\) and \(G(p)=0\).
Choose an irreducible rational Laurent factor \(J\) of \(G\) vanishing at \(p\).
By the [coset argument in C944 v4](Yin_C_G0944_v4.md#component), \(J\) has full affine rank.
Indeed translate one of its exponents to zero and group \(G\) by cosets of the lattice generated by the differences in the support of \(J\).
Each group is \(J\) times the corresponding part of the quotient and vanishes at \(p\).
There can be only one group, so all differences \(b_i-b_j\) belong to that lattice.

Write \(\mathcal N(U)\) for the convex hull of the exponent rows of a Laurent polynomial \(U\ne0\).
We use the product rule attributed to Ostrowski in [GL01, author copy, §2.1, Lemma 1, p. 3](../audits/literature/GL01/readme.md#edition).
The terms maximizing any given functional in the two factors multiply to a nonzero polynomial.
The maxima therefore add, giving \(\mathcal N(UV)=\mathcal N(U)+\mathcal N(V)\), and a maximizing face is the sum of the two maximizing faces.
In particular widths add, and the coordinate widths of \(J\) are at most \(D^{o(1)}\).

<a id="cuts"></a>
## Reciprocity before specialization

We use the [basis construction](Yin_C_G0901_v622.md#basis) and [proper cuts](Yin_C_G0901_v622.md#cuts) of C901 v622 with the six distinct pairings in (8).
Let \(\iota\) act by inverting all variables.
Both \(J\) and \(J^\iota\) vanish at every conjugate of \(p\) by rationality and (1).
There are at least \(D\) distinct such tuples since some coordinate is a nonzero power of \(z\).

Suppose that \(J,J^\iota\) are nonassociate on a further infinite subsequence.
They are coprime over \(\overline{\mathbb Q}\).
Otherwise normalize any common irreducible factor by translating its lexicographically least exponent to zero and making that coefficient one.
The product of its distinct normalized Galois conjugates is a rational nonunit dividing both, with rational quotients, contrary to rational irreducibility and nonassociation.
Translate each polynomial to coordinate minima zero, so both total degrees are at most \(D^{o(1)}\).
By the [projective section estimate in C345 v1000](Yin_C_G0345_v1000.md#cuts), their intersection in the torus has components of dimension \(r-2\) with sum of degrees at most \(D^{o(1)}\).
This estimate uses [Vak25, draft of 21 October 2025, Exercise 18.6.J, p. 520](../audits/literature/Vak25/readme.md#edition) at the [recorded statement check](Yin_C_G0345_v1000.md#decision-width-and-prescribed-residue).
We take degrees of projective closures under \(Z\mapsto[1:Z_1:\cdots:Z_r]\).
Each proper hypersurface cut of degree \(B\) on an integral component of positive dimension lowers dimension by one and bounds the sum of the resulting degrees by \(B\) times the old degree, discarding boundary components.

Divide \(w\) by its positive gcd to obtain \(w_0\).
The lattice \(\{v\in\mathbb Z^r:vw_0=0\}\) has a basis \(v_1,\ldots,v_{r-1}\) with
\[
 \prod_i\|v_i\|_2\ll_r\|w_0\|_2,\qquad \|v_i\|_2\ge D^\rho
\]
by the cited basis construction and (8).
The equations \(Z^{v_i}=1\) cut out exactly the torus \(\{T^{w_0}:T\in\overline{\mathbb Q}^{\times}\}\) since a row pairing to one with \(w_0\) completes the basis to a unimodular matrix.
The restriction of \(G\) to this torus has six distinct powers, so the common locus there with \(J=0\) is finite.
All conjugates of \(p\) lie on this torus.

On each remaining positive-dimensional component we cut by one of the equations \(Z^{v_i}=1\) which does not hold identically there.
Such an equation exists by finiteness, and no index repeats on a branch.
Put \(B_i=\sqrt r\|v_i\|_2\), which bounds the degree after clearing monomials.
Divide the degree of each component by the product of the \(B_i\) used on its branch.
The sum of these quotients cannot increase under the cuts.
The branch leading to each terminal point uses at most \(r-2\) indices, so its denominator is at most \(D^{-\rho}\prod_i B_i\ll_r D^{-\rho}\|w_0\|_2\).
This also holds for \(r=2\) with an empty product on the branch.
We count at most \(D^{1-\rho+o(1)}\) points, contradicting the \(D\) conjugates.
Thus \(J^\iota\) is associate to \(J\) on the tail of the chosen subsequence.

The polytope \(Q=\mathcal N(J)\) is centrally symmetric and has at least \(2r\) vertices because the opposite vertex differences span \(\mathbb R^r\).
Write \(P=\mathcal N(G)=Q+Q'\) with \(Q'=\mathcal N(G/J)\).
Each vertex of \(Q\) is exposed alone by an open set of functionals.
One can perturb such a functional in that set to expose a single vertex of \(Q'\) too.
In any decomposition of the exposed vertex of \(P\), both summands must maximize the functional, giving uniqueness of the decomposition.
Consequently \(2r\le6\).

<a id="octahedron"></a>
## Triangular faces in dimension three

If \(r=3\), both \(P\) and \(Q\) have exactly six vertices and every support point of \(G\) is a vertex.
The three opposite pairs of \(Q\) give three independent directions from its center, making \(Q\) an affine octahedron.
For a vertex of either polytope its closed normal cone consists of the functionals maximized there.
Each vertex cone of \(P\) lies in the cone of its summand vertex in \(Q\).
There is exactly one such cone of \(P\) for each vertex of \(Q\) by the vertex count.
It contains the dense subset of the interior of the latter cone where the maximizing vertex of \(Q'\) is unique.
By closure the two cones coincide.
Thus \(P\) has the face incidences of an octahedron, since the vertices of each exposed face are exactly those whose cones contain the exposing functional.

For each vertex \(x\) of \(P\) write \(x=s_x+s'_x\) with \(s_x\in Q\) and \(s'_x\in Q'\).
On an oriented edge \(xy\) the two summand faces are parallel segments or points, so
\[
 s_y-s_x=\lambda_{xy}(y-x),\qquad 0\le\lambda_{xy}\le1 .
\]
On a triangle the three such differences sum to zero.
Independence of two edge directions gives equality of the three ratios.
At any vertex, two incident edges whose other endpoints are nonopposite lie on a common triangle.
When the other endpoints are opposite, an incident edge to the third pair joins them by two triangles.
The edge graph is connected, so all ratios equal one number \(\lambda_0\).
It follows that \(s_x-\lambda_0 x\) is constant.
Every vertex of either summand occurs in a vertex decomposition by perturbing an exposing functional.
Hence \(Q,Q'\) are translates of \(\lambda_0P,(1-\lambda_0)P\), respectively.
Here \(\lambda_0>0\) by full dimension.

If \(Q'\) is not a point, both summands have positive scale.
On a triangular face the two maximizing polynomials would then both be nonunits, and their product a trinomial with independent exponent differences.
Such a trinomial is irreducible even over \(\mathbb C\) in the ambient Laurent ring.
Indeed remove a monomial and complete the two differences to a rational row basis.
Right multiplication by a positive integer \(m\) times the inverse basis matrix, clearing denominators, is an injective integral map on the exponent lattice.
It preserves each nonunit because its distinct terms stay distinct.
The transformed trinomial is \(a+bX^m+cY^m\) with \(abc\ne0\).

Here is the monic case of [Eisenstein's criterion, Hun74, Theorem III.6.15, pp. 164–165](../audits/literature/Hun74/readme.md#eisenstein), as in the [triangle argument of C901 v632](Yin_C_G0901_v632.md#triangle).
Divide by \(c\) and regard the polynomial as monic in \(Y\) over the Laurent ring in \(X\) and the third variable.
A factorization in the Laurent ring can first be shifted to minimum \(Y\)-degree zero in each factor and then scaled to two monic polynomials since the leading coefficients multiply to one.
At a simple nonzero root \(\xi\) of \(a+bX^m\), reduction modulo \(X-\xi\) gives the product \(Y^m\).
Both monic factors reduce to powers of \(Y\), as is seen over the fraction field of the remaining variable.
If both degrees are positive, both constant terms are divisible by \(X-\xi\), contradicting the simple root.
A degree zero monic factor is a unit.
This proves the assertion and forces \(Q'\) to be a point.
Thus \(G\) is associate to \(J\).

<a id="edge"></a>
## A common branch at an edge of the polygon

Let \(r=2\).
Choose a primitive integral normal to any edge of \(Q\).
The opposite normal exposes an edge too, and addition of faces gives edges of \(P\) at both extremes.
Complete the normal to a unimodular pair of columns by the integer Euclidean algorithm, taking it as the \(Y\)-degree column.
Translate the minimum \(Y\)-degree to zero and call the resulting polynomial \(U(X,Y)\), allowing Laurent powers of \(X\).
Let \(N=\deg_Y U\) and set
\[
 A(X)=U(X,0),\qquad B(X)=[Y^N]U,\qquad
 U^*(X,Y)=Y^N U(X^{-1},Y^{-1}).
\]
Write \(A^\iota(X)=A(X^{-1})\) and similarly for the other row polynomials.
We shall show that either \(G\) is associate to \(G^\iota\) or all the occupied \(Y\)-degrees lie in
\[
                  \{jN/m:0\le j\le m\}
            \quad\text{for one }m\in\{1,2,3,4\}.                     \tag{8a}
\]
Here \(j\) ranges over integers.

Each extreme row contains at least two terms.
If there is no interior term take \(m=1\).
Otherwise one extreme row is a binomial, and by reversing the normal if necessary we may take it to be \(A\).
Reversing the heights preserves (8a).
Let \(J_0\) be the image of \(J\) shifted to minimum \(Y\)-degree zero.
Since \(J\mid G\) and \(J\mid G^\iota\), both \(U,U^*\) are multiples of \(J_0\) in \(\mathbb Q[X^{\pm1}][Y]\) by additivity of minima.
The bottom row of \(J_0\) has at least two terms.
Choose a nonzero root \(\xi\) of that row over \(\overline{\mathbb Q}\).
Then \(A(\xi)=B^\iota(\xi)=0\), and \(A'(\xi)\ne0\) since \(A\) is a binomial.

There is a unique \(x(Y)\in\overline{\mathbb Q}[[Y]]\) with \(x(0)=\xi\) and \(U(x(Y),Y)=0\).
Indeed at each positive order the new coefficient occurs with multiplier \(A'(\xi)\), and \(x(Y)\) is invertible since \(\xi\ne0\).
The quotient \(U/J_0\) is nonzero at \((\xi,0)\) by the product rule for the \(X\)-derivative.
Thus \(J_0(x(Y),Y)=U^*(x(Y),Y)=0\).
If \(x(Y)\) were constant, every row of \(J_0\) would vanish at \(\xi\), so the minimal polynomial of \(\xi\) over \(\mathbb Q\) would divide \(J_0\).
That is impossible by rational irreducibility in the unimodular coordinates and full affine rank.
Put \(s=\operatorname{ord}_Y(x(Y)-\xi)\), a finite positive integer.
For every nonzero Laurent polynomial \(V(X)\) with algebraic coefficients,
\[
             \operatorname{ord}_Y V(x(Y))=s\operatorname{ord}_\xi V
\]
by factoring out the power of \(X-\xi\).
A Laurent polynomial with \(a\) nonzero terms has order at most \(a-1\) at any nonzero root.
Indeed vanishing of the first \(a\) evaluations of \((X\,d/dX)^j\), starting with \(j=0\), would annihilate the vector of the terms evaluated there by the invertible Vandermonde matrix on their distinct exponents.

<a id="levels"></a>
## One occupied intermediate height

If there is just one interior term, write
\[
              U=A+cX^uY^i+BY^N,\qquad 0<i<N .
\]
Then \(s=i\) from \(U(x(Y),Y)=0\).
The top row is a trinomial, so \(a=\operatorname{ord}_\xi B^\iota\) is one or two.
In \(U^*\) the middle term has order \(N-i<N\), forcing \(as=N-i\).
Thus \(N=(a+1)i\).

Suppose both interior terms have the same height \(i\), so \(U=A+M(X)Y^i+BY^N\) with \(A,M,B\) binomials.
If \(M(\xi)\ne0\), then \(s=i\).
Since \(B^\iota\) has a simple root at \(\xi\), the reversed equation forces \(M^\iota(\xi)\ne0\) and \(s=N-i\).
If \(M(\xi)=0\), the middle term has order at least \(s+i\), so \(s\ge N\).
The reversed equation now forces \(M^\iota(\xi)=0\).
For a binomial with exponent difference \(a>0\) these two zeros give \(\xi^a=\xi^{-a}\).
Thus \(\xi\) is a root of unity and \(B(\xi)=0\) by complex conjugation of \(B^\iota(\xi)=0\) with rational coefficients.
This gives \(U(\xi,Y)=0\) identically, contradicting uniqueness of the nonconstant branch.
Hence \(N=2i\) in the equal-height case.

<a id="elimination"></a>
## Two different intermediate heights

The last possibility is
\[
 U=A+cX^uY^i+fX^vY^j+BY^N,\qquad 0<i<j<N,\quad cf\ne0 ,
\]
where \(A,B\) are binomials.
Comparing the first orders on the common branch for \(U,U^*\) gives \(s=i=N-j\).
The terms of height \(i\) cancel in
\[
 \begin{aligned}
 fX^{-v}U-cX^u U^*
      &=V_0(X)+(f^2-c^2)Y^j+V_N(X)Y^N,\\
 V_0&=fX^{-v}A-cX^u B^\iota,\qquad
 V_N=fX^{-v}B-cX^u A^\iota .
 \end{aligned}                                                       \tag{9}
\]
If \(V_0=0\) identically, evaluating on the branch first gives \(f^2=c^2\) since \(j<N\), then \(V_N=0\) since every nonzero row has finite order on the branch.
Thus \(U=(c/f)X^{u+v}U^*\), and undoing the unimodular change and translation shows that \(G\) is associate to \(G^\iota\).

Otherwise \(V_0\) has at most four terms and vanishes at \(\xi\), so \(1\le a=\operatorname{ord}_\xi V_0\le3\).
If \(f^2\ne c^2\), the order of the middle term in (9) gives \(ai=j=N-i\), and \(N/i\) is three or four.
If \(f^2=c^2\), then \(V_N\ne0\) and
\[
                   ai=N+i\operatorname{ord}_\xi V_N .
\]
Here \(N/i\) is an integer greater than two and at most three.
This proves (8a) in all cases.

<a id="box"></a>
## Two integral steps for the original positions

Suppose \(G\) is not associate to \(G^\iota\).
Choose two independent primitive edge normals of \(Q\).
For each one, subtract the minimum height and multiply by the corresponding \(m/N\) in (8a).
These two coordinates together give an injective affine map taking the six rows to integral points \(p_j\) in \([0,4]^2\).
The actual widths \(N\) need no uniform bound.

Let \(\Lambda\) be the rank two lattice generated by the differences \(p_i-p_j\).
Choose a basis \((a,c),(0,b)\) with \(a,b>0\), \(0\le c<b\), by taking the positive generator of the first coordinate image, lifting it and reducing the second coordinate modulo the positive generator of the vertical kernel.
For any difference \((x,y)=u(a,c)+v(0,b)\) we have
\[
 |u|\le4,\qquad |v|\le (4+4(b-1))/b=4 .
\]
Thus the two basis coordinates of \(p_j-p_0\) each have range of width at most four, since the bounds apply to every pair.
The inverse linear part of the affine map followed by pairing with \(w\) sends each \(p_i-p_j\) to \(n_i-n_j\).
It defines an integer homomorphism on \(\Lambda\).
Taking its values \(a_1,a_2\) on this basis and subtracting the separate coordinate minima, we get
\[
 F(T)=T^{a_0}P_0(T^{a_1},T^{a_2}),\qquad
 P_0\in\mathbb Q[X,Y],\qquad \deg_X P_0,\deg_Y P_0\le4
\]
for some integer \(a_0\).
The specialization has the original six distinct exponents up to translation and is nonzero.
By [C901 v628, (1)](Yin_C_G0901_v628.md#statement) with partial degree bound four, rational field and both phases one, its vanishing at \(z\) forces \(m(P_z)\ge\kappa_{4,1}>0\).
This contradicts (1) on an infinite subsequence.

We have now obtained \(G=\epsilon Z^bG^\iota\) in both possible dimensions, with \(\epsilon^2=1\) by applying inversion twice.
Specializing at \(T^w\) gives \(F(T)=\epsilon T^{bw}F(T^{-1})\), and comparing the extremes gives \(bw=W\).
This proves (2) on a further subsequence of every infinite subsequence.
An infinite subsequence of failures would contradict that conclusion, so (2) holds on the original tail.

<a id="example"></a>
## What a symmetric summand alone permits

For each integer \(M>2\) the six vertices
\[
 (0,0),\ (M,0),\ (M,1),\ (M-1,3),\ (1,3),\ (0,1)
\]
bound the sum of \([0,M-2]\times[0,1]\) and the triangle with vertices \((0,0),(2,0),(1,2)\).
Indeed the bottom horizontal edge has length \(M\), both vertical edges have length one and the two sloping edges lead to the horizontal top of length \(M-2\).
The unequal horizontal lengths exclude central symmetry.
A full-dimensional irreducible rational reciprocal divisor with horizontal edges would force \(2i=N\) by the [equal-height argument](#levels).
Here the two intermediate vertices have height \(i=1\) and the top has height \(N=3\).

Even the specialized positions can escape every fixed box.
Put \(Q_M=2^M\) and pair with \((Q_M,Q_M+1)^{\mathsf T}\), whose shortest nonzero integral annihilator in maximum norm has length \(Q_M+1\) by coprimality.
Thus the positions are distinct for large \(M\).
In a translated box of fixed partial degrees \(B\) any three differences have a nonzero integral relation of bounded size.
Indeed the three coordinate rows in \([-B,B]^2\) have a relation given by signed minors in rank two.
In rank one choose a nonzero column and two entries \(x,y\) of it with \(x\ne0\).
The coefficients \(y,-x\) on the corresponding rows give a relation since both columns are proportional to the chosen one.
A zero row suffices in rank zero.
For the three differences \((M,0),(0,1),(1,3)\) from the origin, any such bounded relation after pairing would already hold before pairing since its sum of rows has size \(O_B(M)<Q_M+1\).
Their primitive relation is \((1,3M,-M)\), which precludes a fixed bound.
This example tests only the geometric hypothesis and supplies no shrinking algebraic numbers.

<a id="ends"></a>
## Separation of the two outer pairs from the middle

Use [C855 v2, (SC17) and (SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent) at the nontorsion unit \(z\) of actual degree \(d\).
Finite places contribute zero and each nonreal pair counts twice.
Inversion permutes the conjugates and reverses the signs of \(u_\tau\), so
\[
 \frac1{20d}\le\frac12\sum_\tau u_\tau^2
       =\sum_{u_\tau>0}u_\tau^2\le\lambda\sum_{u_\tau>0}u_\tau
       =\lambda\mu .
\]
The positive terms with \(u_\tau<1/(40d\mu)\) contribute at most \(\mu/(40d\mu)\) to the sum of squares.
This proves (5).

At an embedding with \(u_\tau=\lambda\) the leading term has modulus at least \(\exp(W\lambda)\) and the other five each have modulus at most \(\exp(L+(W-k)\lambda)\) by (2).
It follows from (3) and (5) that
\[
        \frac kW\le\frac{L+\log5}{W\lambda}
                   \ll \frac{h(z)}{\lambda}\le20\mu^2 .
\]
Take \(\sigma\) from [C901 v631, (1)](Yin_C_G0901_v631.md#statement) for three pairs and put \(\delta=\sigma/4\).
The three positive distances from \(W/2\) are \(W/2-t,W/2-k,W/2\).
They are distinct and the smallest is positive by (2) and the strict ordering.
The [half-integer form of the same result](Yin_C_G0901_v631.md#extension) applies also for odd \(W\).
Indeed if \(\theta^2=z\), then \(h(\theta)=h(z)/2\) and \([\mathbb Q(\theta):\mathbb Q]\le2d\), so \(m(P_\theta)\le\mu\).
Dividing \(F(\theta^2)=0\) by \(\theta^W\) gives the three signed pairs at exponents \(\pm(W-2t),\pm(W-2k),\pm W\).
Thus \(W/2-t\ge(1-\sigma)W/2\) would give independence for small \(\mu\).
Consequently \(t>2\delta W\) and eventually \(k<\delta W\).
As \(P_z\) is monic, division of \(F\) by \(P_z\) over the integers has zero remainder by minimality.
Together with (3), this verifies both isolated pairs and their coefficient bound without removing any further common dilation.

<a id="large"></a>
## Simultaneous estimates at both ends

For \(\gamma=\tau z\) with \(u_\tau>0\) use \(F(\gamma)=F(\gamma^{-1})=0\).
Dividing the first equation by \(\gamma^{W-k}\) isolates \(q_5\gamma^k+q_4\), and multiplying the second by \(\gamma^k\) isolates \(q_0\gamma^k+q_1\).
In each case the four other powers have exponents at most \(-(t-k)\).
The two isolated expressions agree up to the sign in (2).
Bounding the four coefficients individually, then by their sum after division by \(q_5\gamma^k\) or \(q_0\gamma^k\), proves (6).
In particular \(\log\|F\|_1\le H\) and \(t>\delta W\) give the asserted relative error for \(W u_\tau\ge4H/\delta\).
For \(v=R\gamma^{-k}\ne0\) we have \(|1-v/|v||\le|1-v|+\bigl||v|-1\bigr|\le2|1-v|\).
Multiplication by \((\gamma/|\gamma|)^k\) gives the angular estimate.

For every fixed \(c>0\), (3) gives \(cW/d=cWh(z)/\mu\gg_c H/\mu\).
Since \(t-k>\delta W\) and \(H\ge\log d\), (7) follows.
In particular \(c=(\log2)/8\) gives the upper bound \(4\exp(L-\sigma W\log2/(32d))\) for the first error in (6) on that set.
At \(u_\tau=\lambda\) this applies eventually by (5).
If \(|q_4|\le|q_5|\), then
\[
 |q_5\gamma^k+q_4|\ge |q_5|(\exp(k\lambda)-1)
             \ge\lambda\ge1/(20d\mu),
\]
contradicting (7).
This proves the remaining assertion of (4).
Hence both end differences are \(k\), their ratio in lowest terms is \(1/1\), and both rational targets equal \(R\) with \(|R|>1\).

<a id="scope"></a>
## Scope of the inputs and remaining question

The relative height bound uses the [fixed quadratic base and the corrected final estimates for AD07](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates) in ESI preprint 1848, Theorem 1.3, manuscript p. 3 and pp. 19–23, with an unspecified absolute constant.
The local inspection of the last estimates leaves the underlying determinant and ramification inputs at their recorded scope.
The [second moment estimate](Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) retains the [capacity and arithmetic inputs of C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) at the scope of [R1086](../audits/reviews/Yin_R_G1086_v1.md#raw-p2-whole), including ordinary norm descent.
Only the unconditional estimate for units is used here.

The span and independence results retain the [arithmetic Jacobian input of Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence) at statement and applicability depth.
The external comparison of the final theorem supplies no separate challenge comparison for that declaration.
The [ND26 inspections of Hexagon 2612.05226v1](../audits/literature/ND26/readme.md#independent) retain the [two Witt steps](../audits/literature/Ser26/Yin_U001.md#verification) with their mathematical transcription, pinned source, matching solution export, assumed release correspondence and reported external build and kernel checks.
The export traversal supplies no type check.
The [source limits in C901 v625](Yin_C_G0901_v625.md#scope), [C901 v628](Yin_C_G0901_v628.md#scope) and [C901 v631](Yin_C_G0901_v631.md#limits) remain in force.
In particular the uses of [Dim19 v1, Theorem 1](../audits/literature/Smy08/Yin_U001.md#smy08-house) in the earlier arguments retain statement-level evidence.
I used the local inspections without repeating external proof or kernel checks.

In particular there is an absolute positive lower bound for \(m(P_\alpha)>0\) at roots of six-term rational Laurent polynomials failing signed reciprocity, since otherwise a shrinking sequence would violate (2).
The position bounds in the signed case allow a middle pair far from both outer pairs.
The estimates at the two ends impose the same approximation with the same power.
They leave open the exclusion of those signed relations and the existence of a suitable multiple for an unrestricted shrinking sequence.

## Assessment history

### Decision six-terms-force-three-pairs

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:29 |
| status | proved |
| reason | I accept (1) through (7), the geometric control and the restricted gap after R3270 and R3271. The cut count preserves the actual varying exponent widths. The triangular faces force rigidity in dimension three. The common formal branch in dimension two controls the interior rows in each independent direction. Taking a basis of the difference group then gives the required bounded box in the original exponents. The arithmetic Jacobian, asymmetric height and Witt statements and the separate house estimate retain their recorded verification limits. I infer signed reciprocity for a putative shrinking sequence and a gap in its absence. The remaining three pairs use the same end power and target. Their exclusion and the supply of a relation on general records remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v2](#statement) | Shape of a rational relation on at most six powers along shrinking sequences, actual coefficient and angular bounds, and a positive gap for roots when signed reciprocity fails. |
| argument | [Degrees and scale](#compression) | Irreducibility of the dependence, power compression, span and coefficient heights. |
| argument | [Exponent directions](#lift) | Lift to bounded dimension with slowly growing widths. |
| argument | [Common factor](#cuts) | Proper sections, reciprocity and the bound on dimension. |
| argument | [Dimension three](#octahedron) | Triangular faces and irreducibility. |
| argument | [Planar branch](#edge) | Choice of the edge root, formal solution and nonconstancy. |
| argument | [Interior heights](#levels) | One term or a common interior height. |
| argument | [Two interior heights](#elimination) | Cancellation and order comparison on the same formal branch. |
| argument | [Original positions](#box) | Returning both bounded coordinates to integer exponents. |
| argument | [Geometric control](#example) | Failure of the polygon condition alone. |
| argument | [Two end differences](#ends) | Normalized largest modulus and exclusion of three clustered pairs. |
| argument | [Angles](#large) | Uniform approximation at the same embeddings and target. |
| argument | [Source scope and gap](#scope) | Inherited verification limits and consequence outside signed reciprocity. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure from roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Nonreciprocal gap. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#compression) | Power degree, field and measure after compression. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | Height estimate over the abelian closure. |
| dependency | [C901 v625](Yin_C_G0901_v625.md#statement) | Exclusion through five terms. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#statement) | Lower bounds on span and coefficient height. |
| dependency | [C944 v7](Yin_C_G0944_v7.md#statement) | Upper bounds on span. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#dependence) | Minimal dependence. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#coefficients) | Relation between coefficient height and span. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#coordinates) | Separating directions with a growing minimum relation. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#component) | Full dimensionality by grouping terms. |
| dependency | [../audits/literature/GL01/readme.md](../audits/literature/GL01/readme.md#edition) | Geometry of exponent directions. |
| dependency | [C901 v622](Yin_C_G0901_v622.md#basis) | Orthogonal rows for cutting the torus. |
| dependency | [C901 v622](Yin_C_G0901_v622.md#cuts) | Proper sections and the actual number of conjugates. |
| dependency | [C345 v1000](Yin_C_G0345_v1000.md#cuts) | Projective degree comparison. |
| dependency | [../audits/literature/Vak25/readme.md](../audits/literature/Vak25/readme.md#edition) | Proper section dimension. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#eisenstein) | Irreducibility at a simple zero. |
| dependency | [C901 v632](Yin_C_G0901_v632.md#triangle) | Triangle argument. |
| dependency | [C901 v628](Yin_C_G0901_v628.md#statement) | Factor bound for the fixed box after returning to integer positions. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Second moment on the compressed root. |
| dependency | [C901 v631](Yin_C_G0901_v631.md#statement) | Exclusion of three pairs at comparable large positions. |
| dependency | [C901 v631](Yin_C_G0901_v631.md#extension) | Half integer centers. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#fixed-base-estimates) | Height bounds at the recorded base. |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence) | Scope of the arithmetic Jacobian evidence. |
| dependency | [../audits/literature/ND26/readme.md](../audits/literature/ND26/readme.md#independent) | Verification limits for the asymmetric height result. |
| dependency | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | Scope of the Witt evidence. |
| dependency | [C901 v625](Yin_C_G0901_v625.md#scope) | Qualifications on the five term gap. |
| dependency | [C901 v628](Yin_C_G0901_v628.md#scope) | Qualifications on the two direction result. |
| dependency | [C901 v631](Yin_C_G0901_v631.md#limits) | Qualifications on the three pairs estimate. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | Dimitrov at the recorded statement scope. |
| support | [C901 v622](Yin_C_G0901_v622.md#polygon) | Starting geometry in the earlier five term argument. |
| support | [C901 v622](Yin_C_G0901_v622.md#pentagon) | Earlier comparison along the two edges. |
| support | [../ledger/Yin_L_G0462_v202.md](../ledger/Yin_L_G0462_v202.md#isogenies) | Motivation for the triangular faces. |
| support | [R1086](../audits/reviews/Yin_R_G1086_v1.md#raw-p2-whole) | Prior review of the second moment input. |
| review | [R3270](../audits/reviews/Yin_R_G3270_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3271](../audits/reviews/Yin_R_G3271_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-six-terms-force-three-pairs)
