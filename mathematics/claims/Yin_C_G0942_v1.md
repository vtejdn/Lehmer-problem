---
author: Yin
---

# Signed matchings and the exterior square of a perturbation of a lattice isometry

<a id="origin"></a>
## Origin and question

On 2026-12-27 UTC the strategy agent for Sheng Yin proposed the two cyclic shifts, the exchanges, the realization by spaced exponents and the slope argument in §3 of its return for S1.
Yin's proof delegate develops these arguments here for the [individual Lehmer problem](../tasks/Yin_T_G0001_v1.md#contract) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a small total logarithmic expansion of the perturbation can produce characteristic polynomials of small positive measure.
All the determinant identities below follow from the finite matrices themselves.

<a id="statement"></a>
## Realization at equality and reduction under strict inequality

For a nonzero polynomial \(f(X)=c\prod_j(X-\alpha_j)\) write
\[
 m(f)=\log|c|+\sum_j\log\max(1,|\alpha_j|).
\]
All logarithms are natural and the roots count with multiplicity.
Write \(\chi_A(X)=\det(XI-A)\) and \(F_A(z)=\det(I-zA)\).
For an integral endomorphism \(A\), let \(Q_A\) be the monic quotient of \(\chi_A\) after removing all powers of \(X\) and all cyclotomic factors with their full multiplicities.
Thus \(Q_A\) contains every nonzero eigenvalue that is not a root of unity, with its algebraic multiplicity.
For a real linear map \(B\) write \(s_1(B)\ge s_2(B)\ge\cdots\) for the singular values, extending by zeros, and use the [expansion convention of C926 v1](Yin_C_G0926_v1.md#statement)
\[
 E(B)=\sum_j\log\max(1,s_j(B)),\qquad
 \|\wedge^2 B\|=s_1(B)s_2(B).
\]
The exterior norm identity follows by wedging orthonormal singular bases, with norm zero in rank below two.

**The finite model.**
Let \(N\ge1\), let \(Se_j=e_{j+1\bmod N}\) on indices \(0,\ldots,N-1\), and set
\[
 U=S\oplus S,\qquad
 B=\begin{pmatrix}0&D\\ e_0e_{N-1}^{\mathsf T}&0\end{pmatrix},
 \qquad A=U+B.
\]
A signed partial permutation \(D\) has entries in \(\{0,1,-1\}\) with at most one nonzero entry in each row and each column.
Write \((a,b,\sigma)\) for an assignment \(D_{N-1-a,b}=\sigma\in\{1,-1\}\).
Then
\[
 F_A(z)=(1-z^N)^2-\sum_{(a,b,\sigma)}\sigma z^{a+b+2}.                 \tag{1}
\]
Exchanging columns within any disjoint pairs of assignments while retaining the signs on the rows adds the sum of
\[
 z^2(\sigma z^a-\tau z^{a'})(z^b-z^{b'})                             \tag{2}
\]
over the exchanged pairs \((a,b,\sigma),(a',b',\tau)\).
The [centered form](#exchange) realizes signed second differences at any available disjoint pairs on a common antidiagonal.

Give the lattice \(\mathbb Z^N\oplus\mathbb Z^N\) orthogonal coordinate vectors of lengths \(1\) and \(R>1\) in the two respective summands.
Then \(U\) is an isometry, \(E(B)=\log R\) and \(\|\wedge^2 B\|=1\) whenever \(D\ne0\).
For every monic reciprocal \(P(z)=\sum_{j=0}^d p_j z^j\in\mathbb Z[z]\) of positive even degree with \(p_0=1\), and every integer \(h\ge2+\max_j|p_j|\), the model with \(N=dh\) admits \(D\ne0\) such that
\[
 F_A(z)=P(z^{2h}),\qquad \chi_A(X)=P(X^{2h}),\qquad m(\chi_A)=m(P).     \tag{3}
\]
The constant target \(P=1\) has a separate realization of \(F_A=1\) with \(N=3\).
For every fixed \(R>1\), a positive gap for all these finite models with \(D\ne0\) is [equivalent to the unrestricted gap](#limits).

**The strict inequality.**
Let \(L\) be any Euclidean lattice of finite positive rank, \(U\) a linear isometry preserving \(L\), and \(B\) any endomorphism of \(L\).
Suppose \(\|\wedge^2 B\|<1\).
There is a Euclidean lattice of the same rank with a lattice isometry \(U'\) and an integral endomorphism \(B'\) satisfying
\[
 \operatorname{rank} B'\le1,\qquad \|B'\|\le\|B\|,\qquad
 \chi_{U'+B'}=\chi_{U+B}.                                            \tag{4}
\]
For each finite \(C\ge0\), if also \(\|B\|\le C\), then \(Q_{U+B}\) is the complete noncyclotomic part of a monic integer polynomial with nonzero constant coefficient and coefficient length at most \(H(C)\).
Here length is the sum of the absolute values of the coefficients.
In particular \(m(\chi_{U+B})=0\) or \(m(\chi_{U+B})\ge\eta(C)>0\), uniformly in the dimension, lattice, metric, order of \(U\) and distance of \(\|\wedge^2 B\|\) from one.

<a id="det"></a>
## Determinant of the two shifts

Put \(H=I-zS\) and \(J=e_0e_{N-1}^{\mathsf T}\).
The cyclic basis \(e_0,Se_0,\ldots,S^{N-1}e_0\) gives \(\det H=1-z^N\), and \(S^N=I\) gives
\[
 H^{-1}=\frac{\sum_{a=0}^{N-1}z^aS^a}{1-z^N}
\]
over \(\mathbb Q(z)\).
Block elimination gives
\[
 \begin{pmatrix} I&0\\zJH^{-1}&I\end{pmatrix}
 \begin{pmatrix}H&-zD\\-zJ&H\end{pmatrix}
 =
 \begin{pmatrix}H&-zD\\0&H-z^2JH^{-1}D\end{pmatrix}.
\]
The multiplier has determinant one.
Factoring \(H\) on the right in the bottom diagonal block yields
\[
 F_A=(\det H)^2\det(I-z^2JH^{-1}DH^{-1})
     =(1-z^N)^2(1-z^2e_{N-1}^{\mathsf T}H^{-1}DH^{-1}e_0).
\]
Indeed \(\det(I+uv^{\mathsf T})=1+v^{\mathsf T}u\) by multilinearity, since replacing two columns by multiples of \(u\) gives zero.
For \(0\le a,b<N\) one has \(e_{N-1}^{\mathsf T}S^a=e_{N-1-a}^{\mathsf T}\) and \(S^be_0=e_b\).
Substitution cancels both denominators and proves (1) as a polynomial identity, including at the roots of \(1-z^N\).

<a id="exchange"></a>
## Disjoint signed exchanges

Replace \((a,b,\sigma),(a',b',\tau)\) by \((a,b',\sigma),(a',b,\tau)\).
The two rows remain occupied once each, and the set of occupied columns stays fixed.
By (1) the new determinant minus the old one is
\[
 \sigma z^{a+b+2}+\tau z^{a'+b'+2}
 -\sigma z^{a+b'+2}-\tau z^{a'+b+2}
 =z^2(\sigma z^a-\tau z^{a'})(z^b-z^{b'}).
\]
If the signs travel with the columns, the new signs in the same row order are \(\tau,\sigma\), giving \(z^2(z^a-z^{a'})(\sigma z^b-\tau z^{b'})\).
Distinct pairs sharing no assignment occupy disjoint rows and disjoint columns by the partial permutation property.
Their contributions add for every subset by the linear occurrence of \(D\) in (1).

In particular, take integers \(c\) and \(t_i>0\), signs \(\varepsilon_i\in\{1,-1\}\), and pairs
\[
 (a_i,b_i,\varepsilon_i),\quad(a_i+t_i,b_i-t_i,\varepsilon_i),
 \qquad a_i+b_i+2=c.
\]
Require all the displayed row parameters to be distinct and all the column parameters to be distinct, each in \([0,N-1]\).
For a subset \(T\) of the pairs let \(A_T\) use precisely those exchanges, with all other assignments fixed.
The old exponents of a pair are \(c,c\), and the new ones are \(c-t_i,c+t_i\), so
\[
 F_{A_T}-F_{A_\varnothing}
 =\sum_{i\in T}\varepsilon_i(2z^c-z^{c-t_i}-z^{c+t_i})
 =-\sum_{i\in T}\varepsilon_i z^{c-t_i}(1-z^{t_i})^2.                \tag{5}
\]
Reversing the initial and final assignments reverses the corresponding sign.
For example, for odd \(N\ge5\) take \(c=N\), \(a_i=i-1\), \(b_i=N-1-i\), \(t_i=N-2i\) for \(1\le i\le(N-1)/2\).
The second assignment then has parameters \(b_i,a_i\), and the two lists \(a_i,b_i\) partition \(0,\ldots,N-2\).
This gives simultaneous independent choices in the finite model.

<a id="target"></a>
## The metric and the coefficients of the target

In orthonormal coordinates \(B\) sends one unit vector of the first copy to a vector of length \(R\) in the second.
Each occupied column of \(D\) gives one unit vector of the second copy whose image has length \(R^{-1}\) in the first.
All these images are mutually orthogonal and all remaining coordinate images vanish.
The nonzero singular values are therefore \(R\) once and \(R^{-1}\) once per assignment.
For \(D=0\) the exterior square vanishes.

For \(d\ge2\) as in (3) set
\[
 k_j=-p_j-2\mathbf 1_{\{2j=d\}},\qquad 1\le j<d.
\]
For \(k_j\ne0\) assign sign \(\operatorname{sgn}k_j\) to the entries with parameters
\[
 a=jh-1+t,\qquad b=jh-1-t,\qquad 0\le t<|k_j|.
\]
Since \(|k_j|\le h\), the row parameters belong to \([jh-1,(j+1)h-2]\) and the columns to \([(j-1)h,jh-1]\).
Each list stays in \([0,N-1]\), has distinct entries for fixed \(j\), and uses disjoint intervals for different \(j\).
Every exponent \(a+b+2\) in this group equals \(2jh\).
Consequently (1) gives
\[
 (1-z^{dh})^2-\sum_{j=1}^{d-1}k_j z^{2jh}=P(z^{2h}),
\]
since the adjustment at \(j=d/2\) cancels the middle term of the square.
If all \(k_j\) vanish, use \((0,1,1),(1,0,-1)\) to obtain two canceling terms at exponent three.
This ensures \(D\ne0\) also for \(P=(1-z^{d/2})^2\).
For \(P=1\) the formula \(N=dh\) would give zero length.
At \(N=3\) the assignments \((0,1,-1),(1,0,-1),(2,2,1)\) give \(F_A=(1-z^3)^2+2z^3-z^6=1\) and \(\chi_A=X^6\).

For positive \(d\), reversal in degree \(2N\) and reciprocity give \(\chi_A(X)=X^{2N}F_A(1/X)=P(X^{2h})\).
Each root \(\alpha\) of \(P\) contributes \(2h\) roots of modulus \(|\alpha|^{1/(2h)}\) per occurrence, proving the measure identity in (3).

<a id="factors"></a>
## Rational composition factors and their metrics

We turn to the strict inequality.
The group of lattice isometries is finite since the image of each basis vector lies in a bounded ball containing finitely many lattice points.
An isometric endomorphism preserving a full lattice maps it onto itself, since its determinant has absolute value one.
In particular \(U\) has finite order.

Take a maximal strictly increasing flag
\[
 0=V_0\subset V_1\subset\cdots\subset V_m=L\otimes\mathbb Q
\]
of rational subspaces invariant under both \(U\) and \(B\).
Such a flag exists by finite dimension.
Any proper nonzero common invariant rational subspace of a successive quotient would lift to a refinement.
Put \(L_i=L\cap V_i\) and \(W_i=V_i\otimes_{\mathbb Q}\mathbb R\).
Clearing denominators in a rational basis shows that \(L_i\) spans \(W_i\), and \(L_i\) is primitive since a nonzero integral multiple lying in \(V_i\) forces the vector itself to lie there.
Identify the quotient \(L_i/L_{i-1}\) with its orthogonal projection to \(E_i=W_i\cap W_{i-1}^{\perp}\).
Extending a basis of \(L_{i-1}\) to one of \(L_i\) gives a projected basis of a full lattice in \(E_i\).
This construction uses the quotient metric even when the orthogonal representatives have irrational coordinates in a lattice basis.

Write \(P_i\) for orthogonal projection onto \(E_i\).
The induced integral maps are \(U_i=P_iU|_{E_i}\) and \(B_i=P_iB|_{E_i}\), since both original maps preserve \(L_i\) and \(L_{i-1}\).
The isometry \(U\) preserves \(W_{i-1}\) onto itself and hence also preserves \(E_i\), so \(U_i\) is an isometry.
For \(k=1,2\), restriction and orthogonal projection on exterior powers give \(\|\wedge^k B_i\|\le\|\wedge^k B\|\).
For \(i<j\) take unit vectors \(x\in E_i\), \(y\in E_j\) attaining the respective diagonal norms.
Since \(Bx\in W_i\) has no \(E_j\)-component, the projection of \(Bx\wedge By\) onto \(E_i\wedge E_j\) equals \(B_ix\wedge B_jy\).
The two factors there are orthogonal, whence
\[
                  \|B_i\|\,\|B_j\|\le\|\wedge^2 B\|.                \tag{6}
\]
The common block triangular form gives \(\chi_{U+B}=\prod_i\chi_{U_i+B_i}\) with all multiplicities.

<a id="vol"></a>
## Volume bounds on a single factor

Fix one factor lattice \(\Lambda=L_i/L_{i-1}\) with isometry \(U_i\) and \(T=B_i\ne0\).
Use the [canonical filtration and quotient estimates of C926 v1](Yin_C_G0926_v1.md#filtration) with the [log covolume convention of Grayson](../audits/literature/Gra84/Yin_U001.md#gra84-u001).
Write \(\ell(M)\) for the logarithm of the covolume of \(M\) in its real span, with \(\ell(0)=0\).
Take the lower convex polygon of the points \((\operatorname{rank}M,\ell(M))\) for sublattices \(M\subseteq\Lambda\).
The primitive sublattices at the successive vertices
\[
 0=F_0\subset F_1\subset\cdots\subset F_b=\Lambda
\]
are the unique covolume minimizers at their respective ranks, so \(U_i\) preserves each of them.
Each \(F_j/F_{j-1}\) is semistable of slope \(\lambda_j\), its log covolume divided by its rank, with \(\lambda_1<\cdots<\lambda_b\) when \(b>1\).
Semistability means that every nonzero sublattice has slope at least that of the whole lattice.
Set \(\alpha=\lambda_1,\ \beta=\lambda_b,\ w=\beta-\alpha\).

For \(0\le p<q\le b\), every rank-\(k\) sublattice of \(F_q/F_p\) has log covolume at least \(k\lambda_{p+1}\) and every rank-\(k\) quotient by a primitive kernel has log covolume at most \(k\lambda_q\).
Indeed lift the sublattice to \(F_q\) and subtract \(\ell(F_p)\) from the lower polygon bound at the lifted rank.
For a quotient, lift its kernel and subtract the polygon bound there from \(\ell(F_q)\).
These differences use the initial and terminal segments respectively of the polygon between the two vertices.
The volume identities follow by extending a primitive basis and taking the resulting block triangular determinant in orthogonal coordinates.
Successive quotient metrics agree with the direct quotient metric because projecting off the first subspace and then off the image of the second removes their sum.

For any nonzero integral map \(D_0:M\to M'\) between such lattices, write \(k=\operatorname{rank}D_0\) and \(K_0=M\cap\ker D_0\).
The kernel is rational in lattice coordinates, so \(K_0\) is primitive and spans the real kernel.
The actual image \(D_0 M\) is a full lattice in its span, being a subgroup of \(M'\) spanning that space.
The induced map from the orthogonal quotient by the kernel has the nonzero singular values of \(D_0\) and maps a quotient lattice basis to an image lattice basis.
Consequently
\[
 \log\prod_{j=1}^k s_j(D_0)=\ell(D_0M)-\ell(M/K_0).                  \tag{7}
\]
If all rank-\(k\) sublattices of \(M'\) have log covolume at least \(k v\) and all rank-\(k\) quotients of \(M\) at most \(k u\), then \(\|D_0\|\ge e^{v-u}\) by (7).

<a id="cuts"></a>
## The first sublattice and the last quotient

We show \(\|T\|\ge e^w\).
For \(b=1\) this follows from (7) with \(u=v=\alpha\).
Suppose \(b>1\), put \(F=F_1,\ G=F_{b-1}\), and write \(\pi_G:\Lambda\to\Lambda/G\) for the quotient map.
Neither \(F\) nor \(G\) has \(T\)-invariant rational span, by the common irreducibility and their invariance under \(U_i\).

Suppose \(\pi_GT|_F=0\), so \(TF\subseteq G\).
For \(b=2\) this would give \(TF\subseteq F\).
For \(b>2\) the integral maps
\[
 H_1:F\longrightarrow G/F,\quad x\longmapsto Tx+F,\qquad
 H_2:G/F\longrightarrow\Lambda/G,\quad y+F\longmapsto Ty+G
\]
are well defined since \(TF\subseteq G\).
They are both nonzero, since vanishing would make \(F\) or \(G\) invariant under \(T\), respectively.
Applying (7) to the indicated segments gives
\[
       \|H_1\|\ge e^{\lambda_2-\alpha},\qquad
       \|H_2\|\ge e^{\beta-\lambda_{b-1}}.
\]
Let \(M=G_{\mathbb R}\cap F_{\mathbb R}^{\perp}\) and \(Z=G_{\mathbb R}^{\perp}\) in \(\Lambda_{\mathbb R}\), using subscripts for real spans.
Take unit \(x\in F_{\mathbb R}\) and \(y\in M\) attaining the norms of the two maps in these orthogonal representatives.
Since \(Tx\in G_{\mathbb R}\), its projection on \(Z\) vanishes.
The projection of \(Tx\wedge Ty\) on \(M\wedge Z\) is therefore \(H_1x\wedge H_2(y+F_{\mathbb R})\) in the quotient identifications.
It has norm \(\|H_1\|\,\|H_2\|>1\), contradicting \(\|\wedge^2 T\|<1\).
Thus \(\pi_GT|_F\ne0\).
Applying (7) to this map from the first to the last semistable segment gives \(\|T\|\ge\|\pi_GT|_F\|\ge e^w\).

<a id="rank"></a>
## The volume of the image and the source modulo the kernel

Write \(r=\operatorname{rank}T\), \(I=T\Lambda\), \(K=\Lambda\cap\ker T\) and \(Q=\Lambda/K\).
We claim
\[
                  \ell(I)\ge r\alpha+w,\qquad
                  \ell(Q)\le r\beta-w.                              \tag{8}
\]
When \(w=0\) these are exactly the sublattice and quotient bounds for \(\Lambda\).

For \(w>0\), let \(u=\operatorname{rank}\pi_G I\ge1\) by the nonzero map just proved.
The lattice \(I\cap G\) is primitive in \(I\) as the kernel of the projection to \(\Lambda/G\).
The spans of \(I\) and \(G\) are rational, so their real intersection is spanned by \(I\cap G\) by clearing denominators in both lattices.
Projection perpendicular to \(G_{\mathbb R}\) induces a contraction from the quotient of the span of \(I\) by the span of \(I\cap G\) onto the span of \(\pi_G I\).
It takes the quotient lattice bijectively to \(\pi_G I\), so it can only decrease volume.
Thus
\[
 \ell(I)\ge\ell(I\cap G)+\ell(\pi_G I)
           \ge(r-u)\alpha+u\beta\ge r\alpha+w.
\]
Here the second summand uses semistability of \(\Lambda/G\), and \(I\) itself need not be saturated.

Let \(\rho:\Lambda\to Q\) be the quotient and \(J\) the saturation of \(\rho F\) in \(Q\).
Its rank \(v\) is positive since \(TF\ne0\).
Projection perpendicular to \(K_{\mathbb R}\) contracts the volume of \(F/(F\cap K)\) onto \(\rho F\), and saturation divides volume by the finite index \([J:\rho F]\).
Semistability of \(F\) therefore gives
\[
                \ell(J)\le\ell(\rho F)\le\ell(F/(F\cap K))\le v\alpha .
\]
The quotient \(Q/J\) is isometric to \(\Lambda/\rho^{-1}J\) with primitive kernel, so
\[
             \ell(Q)=\ell(J)+\ell(Q/J)\le v\alpha+(r-v)\beta\le r\beta-w.
\]
This proves (8).

Combining (7) and (8) yields \(\prod_{j=1}^r s_j(T)\ge e^{-(r-2)w}\).
If \(r\ge2\), write \(s_j=s_j(T)\).
Since \(s_1s_2<1\) and \(s_1\ge e^w\),
\[
 \prod_{j=1}^r s_j\le s_1s_2^{\,r-1}<s_1^{\,2-r}\le e^{-(r-2)w}.
\]
This contradiction proves \(r=1\), with \(\|T\|\ge1\).

By (6) at most one \(B_i\) is nonzero.
On the orthogonal direct sum of the factor lattices take \(U'=\bigoplus_i U_i\) and \(B'=\bigoplus_i B_i\).
The rank bound follows by addition, the norm bound by taking the maximum, and the characteristic polynomial identity by the triangular factorization.
This proves (4).
Every factor with \(B_i=0\) contributes only roots of unity since \(U_i\) has finite order.

<a id="parent"></a>
## Complete parents, including singular matrices

Put \(A'=U'+B'\) and \(Q_*=Q_{U+B}=Q_{A'}\).
If \(Q_*=1\), the constant parent \(P_*=1\) suffices and the measure is zero.
Otherwise \(B'\) has rank one.
In a basis of the direct sum lattice, \(A'\) and \(U'\) are integral and the induced positive definite metric makes \(U'\) an isometry and \(\|B'\|\le C\).
If \(A'\) is nonsingular, condition 3 of [C147 v59](Yin_C_G0147_v59.md#equivalence) holds with \(r=1\) and this very metric.
Its implication to condition 1 gives the asserted parent with length bounded solely in terms of \(C\).
When \(A'\) is singular, its zero eigenvalue prevents direct application of condition 3.

We give the rank-one calculation from the [determinant expansion](Yin_C_G0147_v59.md#slices) and [denominator clearing](Yin_C_G0147_v59.md#parent) allowing zero roots.
Let \(n\) be the order of \(U'\) and put \(b_j=\operatorname{tr}(B'(U')^j)\).
These are periodic integers since both matrices are integral in the lattice basis and \((U')^n=I\).
Write \(B'x=u\langle v,x\rangle\) over the reals with \(\|u\|\|v\|=\|B'\|\).
For the complex orthogonal spectral projections \(P_\gamma\) of \(U'\), indexed by the characters \(\gamma\) of \(\mathbb Z/n\mathbb Z\), one has \((U')^j=\sum_\gamma\gamma(j)P_\gamma\).
Orthogonality of the characters gives \(\widehat b(\gamma)=n^{-1}\sum_{j=0}^{n-1}b_j\overline{\gamma(j)}=\operatorname{tr}(B'P_\gamma)\).
The trace is \(v^*P_\gamma u=(P_\gamma v)^*P_\gamma u\) since the projection is self-adjoint and idempotent.
Thus
\[
 \sum_\gamma|\widehat b(\gamma)|
 \le\sum_\gamma\|P_\gamma u\|\|P_\gamma v\|
 \le\|u\|\|v\|\le C.
\]
By [Sanders, Theorem 1.1](../audits/literature/San20/Yin_U001.md#san20-u001), applied at \(\max(1,C)\), \(b\) is a sum of \(l\) signed coset indicators with \(l\) bounded in terms of \(C\).
Write the cosets as \(j\equiv a_k\bmod t_k\) with \(t_k\mid n\), \(0\le a_k<t_k\) and signs \(\delta_k\).
Factoring \(I-zU'\) on the right and using the rank-one determinant formula gives
\[
 \frac{F_{A'}(z)}{F_{U'}(z)}
 =1-z\operatorname{tr}\big(B'(I-zU')^{-1}\big)
 =1-z\sum_{j\ge0} b_j z^j
 =1-\sum_{k=1}^l\frac{\delta_k z^{a_k+1}}{1-z^{t_k}}.
\]
The series identity holds formally at zero by summing each progression.
Multiplication by \(D_*(z)=\prod_{k=1}^l(1-z^{t_k})\) gives an integer polynomial \(V\) with constant coefficient one and length at most \((1+l)2^l\), since each term retains at most \(l\) binomials.
The empty product is one.

In \(VF_{U'}=D_*F_{A'}\) both \(F_{U'}\) and \(D_*\) have only roots of unity.
The factorization \(F_{A'}=\prod_\lambda(1-z\lambda)\) over the eigenvalues with multiplicity shows that a zero eigenvalue contributes the constant one.
Every nonzero nontorsion eigenvalue therefore occurs reciprocally in \(V\) with exactly its original multiplicity, and \(V\) has no other nontorsion roots.
Reversing in the actual degree gives the monic integer parent \(P_*(X)=X^{\deg V}V(1/X)\) with nonzero constant coefficient, unchanged length and complete noncyclotomic part \(Q_*\).
This also yields one bound \(H(C)\) for both cases.

Powers of \(X\) and monic cyclotomic factors have measure zero, so
\[
                 m(\chi_{U+B})=m(Q_*)=m(P_*).
\]
Since each nonzero integer coefficient contributes at least one to length, the parent has at most \(K_C=\max(2,\lceil H(C)\rceil)\) nonzero terms.
The [univariate consequence of Dobrowolski and Smyth, Theorem 2](../audits/literature/DS17/Yin_U001.md#ds17-u001) gives the claimed alternative with \(\eta(C)=\eta_{K_C}\).
This use concerns the measure of the whole parent and requires no assertion about factors of sparse polynomials with other nontorsion cofactors.

<a id="limits"></a>
## Consequences and limits for the construction

For fixed \(R>1\), a uniform positive gap for the equality models with \(D\ne0\) is equivalent to the unrestricted gap.
One implication holds because the characteristic polynomials are monic integral.
For the converse, a sequence violating the unrestricted gap would eventually have \(0<m(f)<\log 2\).
Strip the zero roots and choose the sign so the leading coefficient is positive.
Both the leading coefficient and the absolute constant coefficient are bounded above by \(e^{m(f)}<2\) by the root formula, so the resulting polynomial \(g\) is monic with \(g(0)=\pm1\).
Its degree \(d_0\) is positive.
Then \(P(z)=g(0)g(z)z^{d_0}g(1/z)\) is monic reciprocal of degree \(2d_0\) with constant coefficient one.
Reversal preserves measure by \(\max(1,|\alpha|)=|\alpha|\max(1,|\alpha|^{-1})\) for each nonzero root, so \(m(P)=2m(f)\).
Applying (3) at the same \(R\) would yield positive measures tending to zero.

Even for \(P(z)=z^2-kz+1\), \(k\ge3\) integral, the measure \(\log((k+\sqrt{k^2-4})/2)\) tends to infinity while \(R\) may tend to one.
Thus \(E(B)\) can tend to zero without any upper bound on the resulting measure.
Equation (5) controls coefficients exactly and gives no estimate of the measure after many exchanges.
The construction preserves the input measure in (3) and supplies no sequence of positive measures tending to zero.

The strict inequality controls the diagonal maps on the rational factors.
For example, with the same two coordinate lengths take \(U=I\) and \(B(x,y)=(y,0)\) on two copies of \(\mathbb Z^N\), \(N\ge2\).
Here \(B\) has rank \(N\), \(\|\wedge^2 B\|=R^{-2}\) and \(\chi_{U+B}=(X-1)^{2N}\).
The gap above uses a fixed operator norm bound in addition to the strict inequality.
The dependence on Sanders's theorem and the fixed-support gap is at the statement scope of the linked source inspections.
The unrestricted alternative remains open in this argument.

## Assessment history

### Decision exterior-threshold

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:41 |
| status | proved |
| reason | I accept (1) through (4) and the two gap statements after R2350.
The two metric improvements in the rank bound survive projection and saturation and the separate period calculation covers a singular sum.
At equality the signed matching construction preserves the original whole measure.
Thus the strict bound with bounded norm yields a gap and its equality case still contains all reciprocal targets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C942 v1](#statement) | Signed matching realizations and the rank reduction with a strict bound on the exterior square. |
| argument | [Two shifts](#det) | The determinant and the sign of each entry. |
| argument | [Exchanges](#exchange) | The change from swapping two assignments. |
| argument | [Realization](#target) | Metric costs, disjoint supports and power substitution. |
| argument | [Composition factors](#factors) | The orthogonal model and the product bound between different factors. |
| argument | [Volumes](#vol) | Lower bounds for the determinant of the induced image map. |
| argument | [Extreme slopes](#cuts) | Nonvanishing of the first to last map on a nonzero factor. |
| argument | [Rank bound](#rank) | Two slope savings and the full characteristic polynomial. |
| argument | [Parent polynomial](#parent) | Periodic traces and clearing denominators even in the singular case. |
| argument | [Threshold](#limits) | Equivalence at equality and scope of the strict bound. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#filtration) | Rational flags and the slope bounds for sublattices and quotients. |
| dependency | [Gra84](../audits/literature/Gra84/Yin_U001.md#gra84-u001) | The slope filtration at the recorded scope. |
| dependency | [C147 v59](Yin_C_G0147_v59.md#equivalence) | The complete parent implication with nonzero constant coefficient. |
| dependency | [C147 v59](Yin_C_G0147_v59.md#slices) | The period calculation for the rank one case. |
| dependency | [C147 v59](Yin_C_G0147_v59.md#parent) | The denominator argument with multiplicities. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#san20-u001) | The integral coset decomposition of a bounded Fourier norm sequence. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | The gap for a whole parent of bounded support. |
| review | [R2350](../audits/reviews/Yin_R_G2350_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exterior-threshold)
