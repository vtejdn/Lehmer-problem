---
author: Yin
---

# Total logarithmic expansion and the slopes of an invariant lattice

<a id="statement"></a>
## Simultaneous control of the jumps in the canonical filtration

**Definition.** Let \(L\) be a Euclidean lattice of rank \(n\ge1\).
Write \(\operatorname{vol} J\) for the covolume of a sublattice \(J\) in its real span, with \(\operatorname{vol}0=1\).
A sublattice is primitive if it contains every lattice vector in its rational span.
Saturating a sublattice means taking all lattice vectors in its rational span.
For a primitive sublattice use the quotient metric given by orthogonal projection.
Put \(V=L\otimes\mathbb Q\).
A rational subspace \(W\) carries the primitive lattice \(L\cap W\).

The slope of a nonzero lattice is its log covolume divided by its rank.
Call the lattice semistable if every nonzero sublattice has slope at least that of the lattice.
Take the lower convex polygon of the points \((\operatorname{rank}J,\log\operatorname{vol}J)\) for \(J\subseteq L\).
Its vertices give the canonical filtration
\[
  0=F_0\subset F_1\subset\cdots\subset F_b=L,\qquad
  V_i=F_i\otimes\mathbb Q,\qquad M_i=F_i/F_{i-1}.
\]
Write \(\lambda_i\) for the slope of \(M_i\), so \(\lambda_1<\cdots<\lambda_b\).
We give the [filtration argument](#filtration) below.

**Definition.** For a real linear map \(B\) between Euclidean spaces define
\[
 E(B)=\log\max_{0\le k\le\operatorname{rank} B}\|\wedge^k B\|
     =\sum_{s_j(B)>1}\log s_j(B),
\]
where the norms are operator norms for the induced Euclidean metrics, \(s_j(B)\) are the singular values and \(\wedge^0 B\) has norm one.
Indeed in singular vector bases the largest product of \(k\) singular values is the norm at degree \(k\).
A lattice automorphism means an invertible integral map with integral inverse.
It is normal if its real extension commutes with its Euclidean adjoint.
For a normal automorphism \(T\) the singular values are the moduli of the eigenvalues with multiplicity.
Thus \(E(T)=m(P_T)\) for its characteristic polynomial \(P_T\), with the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract).

For every lattice automorphism \(T\), put \(r_i=\dim_{\mathbb Q}((V_i+TV_i)/V_i)\).
Then
\[
 \boxed{\displaystyle
     \sum_{i=1}^{b-1}r_i(\lambda_{i+1}-\lambda_i)\le E(T).}         \tag{1}
\]
If no proper nonzero vertex subspace is \(T\)-invariant, every \(r_i\) in this sum is positive.
In particular, for normal \(T\) acting irreducibly over \(\mathbb Q\),
\[
                         \lambda_b-\lambda_1\le m(P_T).          \tag{2}
\]
The bound can vanish on the left for every invariant lattice and every normal metric of a single [nontorsion reciprocal unit](#quartic).
The [application to two summands](#graph) instead uses the position of the invariant subspaces in a congruence lattice.

<a id="filtration"></a>
## The canonical filtration and quotient bounds

We use the slope convention of Daniel R. Grayson, [Gra84, *Reduction theory using semistability*](https://www.graysonfamily.org/dan/Papers/ReductionTheoryI.pdf), §1, Lemma 1.8, Definitions 1.9–1.10, Theorem 1.12, Lemma 1.15, Discussion 1.16 and Theorem 1.18 through Definition 1.23, printed pp. 605–610.
Observation 1.22 treats an irreducible group of isometries.
See the [finite-fibre argument for arbitrary subgroups](../audits/literature/Gra84/Yin_U001.md#finite-fibres) in Lemma 1.15.
Here is the elementary lattice argument for the facts we need.

For fixed rank, sublattices of bounded covolume give bounded integral exterior vectors by wedging bases.
A nonzero such vector determines the rational span, and passage to the primitive lattice in that span can only decrease volume.
The exterior lattice has finitely many vectors in a bounded ball, so each rank has a minimum and every vertex is attained by a primitive lattice.
For rational subspaces put \(l(W)=\log\operatorname{vol}(L\cap W)\).
Then
\[
             l(U+W)+l(U\cap W)\le l(U)+l(W).                     \tag{3}
\]
Indeed volumes multiply across a primitive sublattice and its quotient by a block triangular determinant in orthogonal coordinates.
Projecting \(L\cap W\) perpendicular to \(U\) kills \(L\cap U\cap W\) and contracts the quotient volume, since the projection from the orthogonal complement of \(U\cap W\) in \(W\) has norm at most one.
The projected image gives the quotient of \((L\cap U)+(L\cap W)\) by \(L\cap U\).
Saturating the sum inside \(L\cap(U+W)\) proves (3).

For a real \(c\) strictly between the two slopes adjacent to a vertex, the minimizers of \(l(W)-c\dim W\) all have that vertex rank.
For the endpoints take \(c\) outside the slope range.
By (3) the minimizers are closed under sums and intersections, so there is only one.
If \(c<c'\) and \(U,W\) are the respective minimizers, compare \(U\) with \(U\cap W\) at \(c\) and \(W\) with \(U+W\) at \(c'\).
Adding and using (3) gives \((c'-c)(\dim U-\dim(U\cap W))\le0\).
This gives the chain.

A sublattice of \(M_i\) lifts to a lattice between \(F_{i-1}\) and \(F_i\).
The polygon at the rank of the lift lies on the segment of slope \(\lambda_i\), so division by \(\operatorname{vol}F_{i-1}\) proves semistability of \(M_i\).
For the whole lattice every rank-\(k\) sublattice has log volume at least \(k\lambda_1\).
Every rank-\(k\) quotient by a primitive kernel has log volume at most \(k\lambda_b\), by subtracting the kernel bound given by the polygon at rank \(n-k\) from \(\log\operatorname{vol}L\).

If \(M\) is semistable of slope \(\lambda\), a nonzero decomposable integral vector of \(\wedge^k M\) has norm at least \(e^{k\lambda}\).
Indeed its rational line has primitive generator the wedge of a basis of the saturated \(k\)-plane lattice, as one sees by completing that basis in \(M\).
The analogous lower bound for \(\wedge^k M^*\) is \(e^{-k\lambda}\).
A primitive rank-\(k\) sublattice of the dual is the dual of the quotient by its common kernel in \(M\), by basis extension and the quotient metric.
The quotient bound just proved gives the assertion.
Both conventions include \(k=0\).

<a id="crossings"></a>
## One exterior power for all the cuts

Choose bases of the graded lattices \(M_i\) and lift them to an adapted integral basis of \(L\).
In such coordinates the operator \(T\) has a factorization \(B_2 P B_1^{-1}\) over \(\mathbb Q\), where \(B_1,B_2\) are invertible block upper triangular and \(P\) is a permutation matrix.
This is the common basis property for two flags ([Tay92, Theorem 5.2, April 2021 edition, Chapter 5, pp. 28–31](../literature/pdf/Tay92--april2021.pdf#page=36)), applied after refining to maximal flags.
To see this, put \(H_{ij}=V_i\cap T^{-1}V_j\) and choose a rational complement \(W_{ij}\) of \(H_{i-1,j}+H_{i,j-1}\) in \(H_{ij}\), for \(1\le i,j\le b\).
Induction gives
\[
                       H_{ij}=\bigoplus_{u\le i,\ v\le j}W_{uv},
\]
since the two preceding rectangles intersect in \(H_{i-1,j-1}\).
Order bases of \(W_{ij}\) by \(i\) in the source and their images by \(j\) in the target.
Both bases respect the flag, proving the factorization.
For a nonzero entry of \(P\) taking a source coordinate in block \(u\) to a target coordinate in block \(v\), assign the increase \(\lambda_v-\lambda_u\) to its position.
Exactly \(r_i\) positions have \(u\le i<v\), by taking the rank of \(V_i\to V/V_i\) induced by \(T\).
The sum \(D\) of all strictly positive increases is therefore the left side of (1).

Let \(k\) be the number of positions of strictly positive increase.
For \(k=0\) the assertion follows from \(E(T)\ge0\).
For \(k>0\) use the decomposition of \(\wedge^k(\bigoplus_i M_i)\) into components
\[
                 \mathcal M_{\mathbf a}=\bigotimes_i\wedge^{a_i} M_i,
        \qquad |\mathbf a|=k,\qquad w(\mathbf a)=\sum_i a_i\lambda_i.
\]
We use the corresponding decompositions after extension of scalars.
A block from \(\mathbf a\) to \(\mathbf b\) has increase \(w(\mathbf b)-w(\mathbf a)\).
In \(\wedge^k P\) the unique choice of \(k\) positions attaining \(D\) is the set of all positions of strictly positive increase.
Every other choice drops at least one strictly positive increase in favor of a nonpositive one.
Write \(\mathbf a,\mathbf b\) for the source and target counts of this choice.

The exterior power of a block upper triangular matrix cannot increase weight.
A term preserving weight must keep every factor in its original block because the slopes strictly increase.
Hence the component of increase \(D\) in \(\wedge^k T\) is obtained from the unique maximizing matrix entry of \(\wedge^k P\) by the diagonal blocks of the two triangular factors.
It is nonzero and of rank one from \(\mathcal M_{\mathbf a}\) to \(\mathcal M_{\mathbf b}\).
Its tensor description consists of a rational decomposable covector in each source block and a rational decomposable vector in each target block.
These assertions use only the restrictions of the two diagonal actions to the respective exterior powers.
There is no contribution of any other pair of component indices at increase \(D\).

In the original integral lifts this component has integral entries, since it is a submatrix of the integral exterior power.
In each of its rational tensor factors choose a primitive integral generator of the line.
The tensor product of these generators is primitive, since each generator can be completed to a lattice basis of its factor.
Consequently the remaining scalar is a nonzero integer, even though the triangular factors need only be rational.
Now replace the lifts by the orthogonal representatives of the same quotient bases.
The change matrices are block upper triangular over \(\mathbb R\) with identity diagonal blocks.
The same weight argument leaves the entire component of increase \(D\) unchanged.
In this splitting the components are mutually orthogonal and have the tensor product metrics.
The operator norm of the rank-one component is at least
\[
           \prod_i e^{b_i\lambda_i}\prod_i e^{-a_i\lambda_i}=e^D
\]
by the preceding decomposable vector bounds.
It is a restriction followed by orthogonal projection of \(\wedge^k T\), proving (1).

<a id="quartic"></a>
## A reciprocal quartic with semistability for every normal realization

Let
\[
 P(Z)=Z^4-3Z^3+5Z^2-3Z+1,\qquad
 t=(3+\sqrt{-3})/2,\qquad F=\mathbb Q(t).
\]
Choose a root \(\alpha\) of \(Z^2-tZ+1\) and put \(K=\mathbb Q(\alpha)\).
Here \(t=\alpha+\alpha^{-1}\), \(t^2-3t+3=0\) and \(|t^2-4|^2=13\).
The discriminant \(t^2-4\) cannot be a square in \(F\), since its norm would be a rational square.
Multiplying the two conjugate quadratics gives the irreducible \(P\).
The trace \(t\) is nonreal, so \(\alpha\) is off the circle.
In fact all positive powers of \(\alpha\) retain degree four.
Indeed
\[
 |\alpha|^2+|\alpha|^{-2}=\frac{3+\sqrt{13}}2,\qquad
 \frac{\alpha}{\overline\alpha}+\frac{\overline\alpha}{\alpha}
       =\frac{3-\sqrt{13}}2
\]
by adding and subtracting \(|\alpha+\alpha^{-1}|^2=3\) and \(|\alpha-\alpha^{-1}|^2=\sqrt{13}\).
The second value has a conjugate above two, impossible for the sum of a root of unity and its inverse.
This excludes collisions between roots of equal modulus after powering.

We claim that every Euclidean lattice of rank four with a normal automorphism of characteristic polynomial \(P\) is semistable.
Identify its rational space with \(K\), where the operator is multiplication by \(\alpha\).
This is possible since every nonzero vector generates the irreducible rational representation.
The lattice is a module over
\[
 O=\mathbb Z[\alpha]=R+R\alpha,\qquad R=\mathbb Z[t]=\mathbb Z[(1+\sqrt{-3})/2],
\]
since \(\alpha^{-1}\in O\).
Clearing the denominators of a lattice basis in a basis of \(O\) scales the lattice to an ideal \(I\subset O\) of index \(h\).
Write \(x_1,x_2\) for the images of \(x\in K\) under the two embeddings over the specified embedding of \(F\), sending \(\alpha\) to \(\alpha,\alpha^{-1}\), respectively.
A normal metric, up to common scaling, has squared norm
\[
                 \|x\|^2=2(s^2|x_1|^2+s^{-2}|x_2|^2),\qquad s>0.
\]
Indeed the two real planes for the distinct conjugate pairs are orthogonal by normality, and on each plane a nonreal normal scalar acts as a dilation and rotation, forcing the metric there to be a multiple of the complex Euclidean metric.

The real area of \(R\) in \(\mathbb C\) is \(\sqrt3/2\).
The map from the two \(R\)-coordinates of \(O\) to its two complex embeddings has complex determinant \(\alpha^{-1}-\alpha\), so its real volume factor is \(\sqrt{13}\).
The metric contributes another factor of four.
Hence \(\operatorname{vol}I=3\sqrt{13}\,h=\sqrt{117}\,h\).
For \(0\ne x\in I\) the inclusion \(xO\subset I\) gives \(|N_{K/\mathbb Q}x|=|x_1x_2|^2\ge h\).
Thus \(\|x\|^2\ge4\sqrt h>(\operatorname{vol}I)^{1/2}\).
The same rank-one argument applies to the dual lattice with the adjoint automorphism, which is normal with characteristic polynomial \(P\).
For a primitive rank-three sublattice \(J\), the rank-one annihilator in the dual has volume \(\operatorname{vol}J/\operatorname{vol}I\).
Since \(\operatorname{vol}(I^*)=(\operatorname{vol}I)^{-1}\), the rank-one bound on the annihilator gives \(\operatorname{vol}J>(\operatorname{vol}I)^{3/4}\).
Passing to a sublattice of finite index only increases volume.

For rationally independent \(x,y\in I\), put
\[
 A_0=|x_1y_2-x_2y_1|^2,\qquad B_0=|x_1\overline{y_2}-\overline{x_2}y_1|^2,
 \qquad u_i=\Im(x_i\overline{y_i}).
\]
The real Gram determinant gives
\[
 \|x\wedge y\|^2=4(s^4 u_1^2+s^{-4}u_2^2)+2(A_0+B_0)
                    \ \ge\ 4\max(A_0,B_0),
\]
since \(A_0-B_0=-4u_1u_2\).
For \(F\)-independent \(x,y\) the same two-coordinate volume calculation as for \(O\) gives
\([O:Rx+Ry]=A_0/\sqrt{13}\ge h\).
For \(F\)-dependent \(x,y\), the lattice \(I\cap Fx\) has rank two because it contains \(Rx\).
Its first embedding is discrete, since the two embeddings on this line are fixed complex multiples of the same \(F\)-coordinate.
Choose a nonzero \(c\in I\cap Fx\) minimizing \(|c_1|\).
Every element of \(F\) is within distance \(\sqrt3/2\) of an element of \(R\), by rounding both coordinates in the displayed basis of \(R\).
Apply this to \(x/c,y/c\).
A nonzero remainder after multiplication by \(c\) would contradict minimality.
Thus \(x=uc,y=vc\) for \(u,v\in R\), and
\[
 B_0=|N_{K/\mathbb Q}c|\,|u\overline v-\overline u v|^2\ge3h,
\]
because the second factor is three times the square of a nonzero integer determinant.
In either case \(\|x\wedge y\|^2\ge12h>\operatorname{vol}I\).
All proper ranks therefore satisfy the slope inequality.
This disproves the assertion that some invariant lattice and normal metric must exhibit a positive slope jump for every nontorsion reciprocal unit.

<a id="graph"></a>
## The volume of a graph in a congruence lattice

**Definition.** Let \(L_1,L_2\) have rank \(d\) and covolume one, with normal lattice automorphisms \(X,Y\) having distinct irreducible characteristic polynomials \(Q,R\), respectively.
Put \(M=m(Q)+m(R)\).
For a prime \(p\) and \(q=p^k\), \(k\ge1\), let \(A\) be a rational isomorphism between the two rational spaces inducing an isomorphism \(L_1\otimes\mathbb Z_p\to L_2\otimes\mathbb Z_p\) with
\[
                               YA\equiv AX\pmod q .
\]
Congruences mean that the difference maps the source \(p\)-adic lattice into \(q\) times the target \(p\)-adic lattice.
Define
\[
 \begin{split}
 \Gamma&=\{(x,y)\in L_1\oplus L_2:y\equiv Ax\pmod q\},\\
 D_A&=L_1\cap A^{-1}L_2,\qquad I_A=[L_1:D_A],\\
 G_A&=\{(x,Ax):x\in D_A\},\\
 H_g(A)&=\frac1d\log\operatorname{vol}G_A
       =\frac{1}{d}\left(\log I_A+\frac12\sum_{\ell=1}^d\log(1+s_\ell(A)^2)\right).
 \end{split}                                                       \tag{4}
\]
The graph formula follows from its Gram operator \(\mathrm{Id}+A^*A\) on the first space.
Then
\[
                    \boxed{H_g(A)\ge\tfrac12(\log q-M).}           \tag{5}
\]

Indeed \(\Gamma\) has index \(q^d\) by surjectivity of the reduction map \((x,y)\mapsto y-Ax\), and \(S=X\oplus Y\) preserves it by the congruence and unimodularity.
By coprimality, polynomial expressions in \(S\) over \(\mathbb Q\) give the two coordinate projections.
Thus the only nonzero proper invariant rational subspaces are the two summands.
Their intersections with \(\Gamma\) are the respective \(qL_i\), of slope \(\log q\) because \(A\) is invertible modulo \(q\).
A proper nonzero vertex has slope from the origin strictly below the overall slope \(\tfrac12\log q\).
Hence all proper cuts contribute in (1), and the slope range is at most \(E(S)=M\).
Repeat each slope of the polygon according to its horizontal length.
The means of the first and last \(d\) entries differ by at most \(M\), and their average is \(\tfrac12\log q\).
The first mean is the polygon ordinate at rank \(d\) divided by \(d\).
It bounds \(H_g(A)\) from below because \(G_A\subset\Gamma\) has rank \(d\).
This proves (5).

<a id="powers"></a>
## A sufficient condition for the unrestricted gap

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\) with minimum \(P\) such that every positive power still has degree \(d\).
Its measure is positive by [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
Put \(\mu=m(P)>0\).
For \(a=p^j\), \(j\ge0\), take
\[
 Q=P_{[a]},\qquad R=P_{[pa]},\qquad q=p^{j+1},\qquad M=(p+1)a\mu ,
\]
where the subscript powers the whole root list.
Degree preservation makes the two polynomials irreducible, and the distinct measures \(a\mu\) and \(pa\mu\) make them different.
The [coefficient congruence](Yin_C_G0911_v1.md#digits) gives \(Q\equiv R\bmod q\).
Multiplication by the respective roots on the two monogenic orders in their power bases therefore admits the identification of those bases as a lift \(A\) in (4).
Both maps are normal in embedding metrics, which may be scaled separately to covolume one.
This existence argument allows repeated roots modulo \(p\).
It gives no small graph volume.

Fix \(p\) and \(u>0\).
For each input with \(0<\mu<u\), take \(a=p^j\) least with \(a\mu\ge u\).
Then \(M<p(p+1)u\).
A sufficient condition for a uniform positive [Lehmer gap](../tasks/Yin_T_G0002_v1.md#contract) is the following assertion.
On a subsequence of every hypothetical sequence of reciprocal degree-preserving units with \(\mu\to0^+\), there are realizations and maps as in (4) for these \(Q,R,q\) with
\[
                     \tfrac12\log q-H_g(A)\longrightarrow+\infty .
\]
In particular a fixed positive saving in the coefficient of \(\log q\) suffices.
Indeed failure of the unrestricted gap supplies such a sequence of units by the [factor selection and degree descent](Yin_C_G0911_v1.md#digits), and (5) bounds the displayed difference by \(M/2\).
No construction of such lifts is given here.
A monic rational input with a genuine denominator cannot be the characteristic polynomial of a lattice automorphism.
An integral input with appended cyclotomic factors can have additional invariant subspaces, so the two-summand argument requires the irreducible cores.

<a id="transverse"></a>
## Transverse iterates and the rank-one difference

Resume the general setting of (4).
For \(n\ge1\) the graph and its image under \(S^n\) have complementary spans exactly when \(Y^nA-AX^n\) is invertible.
In this case
\[
 q^d\le I_A^2|\det(Y^nA-AX^n)|
                 \le \exp\big(2dH_g(A)+nM\big).                    \tag{6}
\]
Determinants between the two spaces here and below are taken in covolume-one lattice bases, equivalently in orthonormal bases up to sign.
Indeed the middle expression is the covolume of \(G_A+S^nG_A\).
For a basis matrix \(C\) of \(D_A\) the two lifted column blocks have matrix
\[
                  \begin{pmatrix} C & X^nC\\ AC & Y^nAC\end{pmatrix}.
\]
Subtracting \(A\) times the first block row from the second proves the identity.
This sum is a full sublattice of \(\Gamma\), and its volume is at most the product of the two graph volumes by orthogonal projection.
The second graph volume is at most \(e^{nM}\operatorname{vol}G_A\) by the exterior norm of \(S^n\).
Thus the saving in the preceding condition is at most \(nM/(2d)\) whenever transversality holds at \(n\).

If \(\operatorname{rank}(YA-AX)=1\), then transversality holds at \(n=d\), with the exact identity
\[
          |\det(Y^d A-A X^d)|=|\det A|\,|\operatorname{Res}(Q,R)|. \tag{7}
\]
To see this, diagonalize over \(\mathbb C\), with roots \(x_i\) of \(Q\) and \(y_j\) of \(R\).
The ratio of determinants in (7) is unchanged by the two changes of basis.
The rank-one factorization gives \(A_{ji}=u_jv_i/(y_j-x_i)\) in these coordinates.
All \(u_j,v_i\) are nonzero since \(A\) is invertible.
After removing the row and column factors, \(Y^dA-AX^d\) has entries
\[
                  \frac{y_j^d-x_i^d}{y_j-x_i}
                  =\sum_{\ell=0}^{d-1}y_j^{d-1-\ell}x_i^\ell .
\]
Its determinant after removal is, up to sign, the product of the two Vandermonde determinants.
For \(A\) after removal one gets the same product divided, up to sign, by \(\prod_{j,i}(y_j-x_i)\).
This is Cauchy's double alternant in Christian Krattenthaler, [Kra99, *Advanced Determinant Calculus*](https://arxiv.org/pdf/math/9902004#page=6), §2.1, p. 6, (2.7), with the second list negated.
Indeed clearing the denominator makes the determinant alternating in each list and of total degree \(d(d-1)\), so only a constant multiplies the two Vandermondes.
Setting \(y_i=x_i\) in the cleared polynomial leaves only the identity permutation and gives the constant up to sign.
This proves (7).
For the identification of the two powered bases above, the companion matrices differ only in their last columns and are distinct, giving rank one.
Also \(I_A^2|\det A|=I_A[L_2:AD_A]\ge1\), so (6) and (7) retain the full resultant as a lower bound for the middle volume at \(n=d\) in this case.

<a id="ranks"></a>
## Ranks required to detect instability at a smaller power

For \(Q,R\) as in the [power construction](#powers), put
\[
 D_Q=d/|\operatorname{disc}Q|^{1/d},\qquad
 D_R=d/|\operatorname{disc}R|^{1/d},\qquad D_*=\min(D_Q,D_R).
\]
In every realization in (4), a primitive sublattice of \(q^{-1/2}\Gamma\) of rank \(k\) and volume strictly below one must satisfy
\[
                         \min(k,2d-k)>D_*/q .                        \tag{8}
\]

For \(0\ne v\in L_1\) the vectors \(v,Xv,\ldots,X^{d-1}v\) are independent by irreducibility.
Their volume is at least one.
In an orthonormal eigenbasis of the complexification write \(v=(v_i)\).
The same volume is \(|\operatorname{disc}Q|^{1/2}\prod_i|v_i|\) by the Vandermonde determinant.
The arithmetic–geometric mean inequality gives \(\|v\|^2\ge D_Q\).
This applies also to the adjoint acting on \(L_1^*\), and likewise to \(L_2,L_2^*\) with \(R\).
The inclusions \(q(L_1\oplus L_2)\subseteq\Gamma\subseteq L_1\oplus L_2\) now bound the shortest nonzero length in both \(q^{-1/2}\Gamma\) and its dual from below by \(\sqrt{D_*/q}\).

A lattice of rank \(k\) and covolume below one has a nonzero vector of length below \(\sqrt k\).
Indeed the open unit cube in orthonormal coordinates in its span has volume greater than the covolume, so integration of its translated indicators over a fundamental parallelepiped gives two distinct points equal modulo the lattice.
Their difference has every coordinate strictly between \(-1\) and \(1\).
This is the cube case of the [volume argument](Yin_C_G0147_v205.md#application).
The ambient scaled lattice has volume one, so the annihilator of the primitive sublattice in the dual has the same volume as that sublattice by the quotient identity.
Applying the cube bound twice proves (8).

For fixed \(p\) now take \(a=p^j\) with \(a\le\mu^{-1/2}<pa\).
Along any sequence as above with \(\mu\to0^+\), both powered measures are comparable to \(\sqrt\mu\) with constants depending on \(p\).
The [discriminant estimate](Yin_C_G0219_v10.md#bound) applied separately to \(Q,R\) therefore gives \(\log D_*\gg_p(\log(1/\mu))^2\).
Since \(q=pa\), the lower bound in (8) grows faster than every fixed power of \(1/\mu\).
This restriction does not produce a sublattice of volume below one.

<a id="scope"></a>
## Scope and inputs

This project deduction for Yin's [unrestricted problem](../tasks/Yin_T_G0001_v1.md#contract) was proposed and developed by the strategy delegate on 2026-12-12 UTC.
The filtration facts and double alternant are attributed above and proved here at the needed scope.
The power application uses the indicated reduction and congruence, and only the last asymptotic rank restriction uses the discriminant estimate.
Neither the quartic nor the graph inequalities settle the existence of the required graph volumes.

## Assessment history

### Decision simultaneous-slope-bound

| Field | Value |
| --- | --- |
| date | 2026-12-12T17:56 |
| status | proved |
| reason | The largest weight increase in one exterior power counts every cut with its actual crossing rank. Its integral component survives the change to orthogonal representatives, and the graph application has no invariant proper vertex. A single invariant lattice need not exhibit any instability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Slope bound](#statement) | Equations (1)–(2) with the stated signs and normalizations. The all-power, all-lattice and all-normal-metric example. Rational maps, local identification and the bound (5). Existence of congruence lifts and a sufficient saving for the full problem. The determinant bounds and the exact rank-one formula. Both rank restrictions and growth at the smaller power. |
| argument | [Canonical filtration](#filtration) | Primitive minima, submodularity, slopes, quotients and duals. |
| argument | [All cuts](#crossings) | Two flags, the integral rank-one component, the orthogonal splitting and its norm. |
| argument | [Quartic](#quartic) | Relative quadratic, both embedding planes, covolumes in every proper rank. |
| argument | [Graph](#graph) | Index, invariance, exclusion of the two summands and the middle ordinate. |
| argument | [Powers](#powers) | Companion identification, degree-preserving reduction and quantifiers of the test. |
| argument | [Transversality](#transverse) | Two graph volumes, Vandermonde and Cauchy determinants. |
| argument | [Ranks](#ranks) | Orbit volume, shortest vectors in both lattices, cube and discriminant bounds. |
| dependency | [Power comparison](Yin_C_G0911_v1.md#digits) | Reduction to reciprocal endpoints and full congruence. |
| dependency | [Discriminant bound](Yin_C_G0219_v10.md#bound) | Both powered minima at the smaller scale only. |
| dependency | [Volume argument](Yin_C_G0147_v205.md#application) | Unit cube after lattice normalization, strict volume. |
| review | [Whole independent review](../audits/reviews/Yin_R_G1491_v1.md#finding) | All estimates, examples and dependencies, with the original source caveat superseded by the recheck. |
| review | [Source recheck](../audits/reviews/Yin_R_G1491_v1.md#source-recheck) | Grayson, Lemma 1.15, finite-to-one assignment in the printed scan and use of saturation. |

### Decision current-lattice-argument

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:18 |
| status | proved |
| reason | I accept the current text on the full independent check in R2462. The earlier candidate fingerprint in R1491 differs from the one obtained for the present text before assessment. I do not infer a mathematical change from that difference or rely on an identification of the two texts. The graph volume saving remains a sufficient condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Slope bound](#statement) | Equations (1)–(2) with the stated signs and normalizations. The all-power, all-lattice and all-normal-metric example. Rational maps, local identification and the bound (5). Existence of congruence lifts and a sufficient saving for the full problem. The determinant bounds and the exact rank-one formula. Both rank restrictions and growth at the smaller power. |
| argument | [Canonical filtration](#filtration) | Primitive minima, submodularity, slopes, quotients and duals. |
| argument | [All cuts](#crossings) | Two flags, the integral rank-one component, the orthogonal splitting and its norm. |
| argument | [Quartic](#quartic) | Relative quadratic, both embedding planes, covolumes in every proper rank. |
| argument | [Graph](#graph) | Index, invariance, exclusion of the two summands and the middle ordinate. |
| argument | [Powers](#powers) | Companion identification, degree-preserving reduction and quantifiers of the test. |
| argument | [Transversality](#transverse) | Two graph volumes, Vandermonde and Cauchy determinants. |
| argument | [Ranks](#ranks) | Orbit volume, shortest vectors in both lattices, cube and discriminant bounds. |
| dependency | [Power comparison](Yin_C_G0911_v1.md#digits) | Reduction to reciprocal endpoints and full congruence. |
| dependency | [Discriminant bound](Yin_C_G0219_v10.md#bound) | Both powered minima at the smaller scale only. |
| dependency | [Volume argument](Yin_C_G0147_v205.md#application) | Unit cube after lattice normalization, strict volume. |
| support | [Gra84](../audits/literature/Gra84/Yin_U001.md#gra84-u001) | Conventions and comparison with the filtration argument proved here. |
| support | [Finite fibres](../audits/literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 for arbitrary subgroups. |
| support | [Tay92](../literature/pdf/Tay92--april2021.pdf#page=36) | Common basis property for two flags. |
| support | [Kra99](../audits/literature/Kra99/readme.md#cauchy) | Comparison with the double alternant in (2.7). |
| support | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker's theorem for a nontorsion algebraic unit. |
| review | [R2462](../audits/reviews/Yin_R_G2462_v1.md#finding) | Isolated independent check of the full current argument, dependencies and source evidence. |

## Current assessment

[Selected decision](#decision-current-lattice-argument)
