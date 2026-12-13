---
author: Yin
---

# Frobenius matching and the leading cost of rational graphs over a fixed field

<a id="statement"></a>
## The coefficient for arbitrary lifts

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\) with monic minimal polynomial \(P\).
Put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Z[\alpha]\), \(T=m_\alpha\), \(\Delta=|\operatorname{disc}P|\) and \(\mu=m(P)>0\) in the [total logarithmic normalization](../tasks/Yin_T_G0002_v1.md#contract).
Here \(m_\alpha\) denotes multiplication by \(\alpha\), and positivity follows from [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
Fix a prime \(p\) for which \(P\) has squarefree reduction and write \(L_p=L\otimes\mathbb Z_p\).
For \(k\ge1\) set \(q=p^k\), \(a=p^{k-1}\).
We allow every rational linear isomorphism \(A:K\to K\) satisfying
\[
          A L_p=L_p,\qquad
          (AT^a-T^{pa}A)L_p\subseteq qL_p.
\]
Use any two Euclidean metrics of covolume one on \(L\) making \(T\) normal, one on the source and one on the target.
Both metrics and \(A\) may vary with \(k\).
Take the [full graph lattice and its height](Yin_C_G0926_v1.md#graph)
\[
 \begin{split}
 D_A&=L\cap A^{-1}L,\qquad G_A=\{(x,Ax):x\in D_A\},\\
 dH_g(A)&=\log\operatorname{vol}G_A
       =\log[L:D_A]+\tfrac12\log\det(\mathrm{Id}+A^*A).
 \end{split}
\]
The graph metric is induced by the orthogonal sum.
In particular \(H_g(A)\ge0\), and the index retains all denominators away from \(p\).

**Definition.**
Let \(E\) be the splitting field of \(P\) over \(\mathbb Q\), with roots \(\alpha_1,\ldots,\alpha_d\).
For each place \(v\mid p\), let \(s_v\) be the permutation with \(\overline{\alpha_{s_v(j)}}=\overline{\alpha_j}^{\,p}\) in the residue field at \(v\).
Define
\[
 w_v=\frac{[E_v:\mathbb Q_p]}{[E:\mathbb Q]},\qquad
 \beta_{ij}=\sum_{\substack{v\mid p\\s_v(j)=i}}w_v,\qquad
 \beta_*=\max_{1\le i,j\le d}\beta_{ij}.
\]
Thus \(\beta_*\) is the largest probability of a particular matched source row for a specified target row.

**Candidate statement.**
For every fixed \(P,p\) as above,
\[
 \boxed{\displaystyle
 \liminf_{k\to\infty}\ \inf_{A,\ \text{metrics}}
             \frac{H_g(A)}{k\log p}\ \ge\ \frac{1-\sqrt{\beta_*}}{2}.} \tag{8}
\]
For each \(\varepsilon>0\) this gives the lower coefficient \((1-\sqrt{\beta_*})/2-\varepsilon\) for all \(k\ge k_0(P,p,\varepsilon)\), simultaneously for all the allowed maps and metrics.
The [powered bases and coefficient congruence](Yin_C_G0926_v2.md#local) supply an admissible map for every \(k\).
For example, the ordinary embedding metric rescaled to covolume one on each copy makes \(T\) normal.
No numerical bound on \(\mu/d\) is assumed.
For every integer \(N\ge2\),
\[
 \boxed{\displaystyle
       \beta_*\log p\le\frac{\log N}{N-1}
                           +(N-1)\frac{(p+1)\mu}{d}.}               \tag{9}
\]
Consequently, for fixed \(p\) and any sequence of such minima of bounded total measure and growing degree, the lower bounds in (8) tend to \(1/2\) after taking the precision limit separately on each input.
The [finite estimate (15)](#finite) holds at every \(k\) with lower coefficient \((1-\beta_*)/4\) and additive loss \((\log\Delta)/(4d)\).
By the [height comparison](Yin_C_G0926_v2.md#statement), (8) holds also for \(h(A)/d\) in place of \(H_g(A)\), and (15) transfers with the additional loss \(\tfrac12\log2\).

<a id="local"></a>
## Places, permutations and congruent rows

We use the absolute values of [Xia24, arXiv v3, §2.1, p. 7](../audits/literature/Xia24/Yin_U001.md#almost).
For a place \(v\mid l\) at any rational prime \(l\), set \(w_v=[E_v:\mathbb Q_l]/[E:\mathbb Q]\) and take
\[
              |x|_v=l^{-w_v\nu_v(x)},\qquad \nu_v(l)=1 .
\]
At an infinite place put \(w_v=[E_v:\mathbb R]/[E:\mathbb Q]\) and \(|x|_v=|\iota_v(x)|^{w_v}\) for a corresponding complex embedding.
These give the product formula, and the weights above any one rational place sum to one.
For coordinates \(x=(x_i)\) over \(E\) write \(\|x\|_v=\max_i|x_i|_v\), \(h([x])=\sum_v\log\|x\|_v\) for \(x\ne0\), and \(h_{\rm abs}(u)=h([1:u])\).

Since \(p\nmid\Delta\), every difference of two distinct roots is a unit at every \(v\mid p\).
The \(p\)-power map permutes the reduced roots.
Inertia fixes all roots since it acts trivially on residues, so the splitting field is unramified at \(p\) as in the [distinct-reduction argument](Yin_C_G0162_v2.md#finite-pool).
In particular \(\nu_v\) is integer valued on \(E_v^\times\), and equality of residues at \(v\mid p\) means congruence modulo \(p\) in \(\mathcal O_v\), the valuation ring of \(E_v\).
For comparison with the [ordered-pair fractions](Yin_C_G0162_v2.md#statement), fix one place \(v_0\mid p\).
A uniform \(g\in\operatorname{Gal}(E/\mathbb Q)\) gives \(gv_0\) with probabilities \(w_v\), since all places above \(p\) are conjugate and have the same local degree.
The event \(s_{gv_0}(j)=i\) says that the pair \(g^{-1}(\alpha_j,\alpha_i)\) has second residue equal to the \(p\)-th power of the first at \(v_0\).
The pair is uniform on the orbit of \((\alpha_j,\alpha_i)\), so the probability is the compatible fraction there.

For (9) fix \(i,j\) and put \(\eta=\alpha_j^p/\alpha_i\).
This is a unit, with \(h_{\rm abs}(\eta)\le(p+1)\mu/d\) by the product formula and the equality \(h_{\rm abs}(\alpha_i)=\mu/d\) for every conjugate.
Here the finite absolute values of each root are one, and the infinite contributions average the positive logarithms over all roots.
The unit \(\eta\) is nontorsion since a torsion relation would equate the heights \(p\mu/d\) and \(\mu/d\).
The Vandermonde determinant on \(1,\eta,\ldots,\eta^{N-1}\) is therefore a nonzero algebraic integer.
Every pairwise difference has valuation at least one at each \(v\mid p\) matching \(j\) to \(i\).
At an infinite embedding, row \(t\), \(0\le t<N\), has Euclidean norm at most \(\sqrt N\max(1,|\iota_v\eta|)^{t(N-1)}\).
Hadamard's inequality and the product formula give
\[
 \binom N2\beta_{ij}\log p
 \le\frac N2\log N+(N-1)\binom N2 h_{\rm abs}(\eta).
\]
Division and maximization prove (9).
For example \(N=\lceil\sqrt{d\log(2d)}\rceil\) gives \(\beta_*=O_{p,M_0}(\sqrt{\log(2d)/d})\) when \(\mu\le M_0\).

Choose a \(\mathbb Z\)-basis \(x_1,\ldots,x_d\) of \(D_A\) and put \(y_t=Ax_t\in L\).
For \(\tau_i:K\to E\) sending \(\alpha\) to \(\alpha_i\), write
\[
 X_{it}=\tau_i(x_t),\qquad Y_{jt}=\tau_j(y_t),\qquad
                         Z=\begin{pmatrix}X\\Y\end{pmatrix}.
\]
All entries are algebraic integers.
In a basis of \(L\), the entries of \(A\) have a common denominator prime to \(p\) since \(A\) preserves \(L_p\).
Thus \(D_A\) contains a prime-to-\(p\) multiple of \(L\) and \(D_A\otimes\mathbb Z_p=L_p\).
The power-basis evaluation matrix is invertible over \(\mathcal O_v\) by its Vandermonde determinant.
Hence \(X,Y\) are invertible over \(\mathcal O_v\) for every \(v\mid p\).

For each such \(v\), the rows satisfy
\[
          Y_j\equiv c_{j,v}X_{s_v(j)}\pmod{p^k\mathcal O_v^d},
                 \qquad c_{j,v}\in\mathcal O_v^\times .
\]
Indeed \(1,\alpha^a,\ldots,\alpha^{(d-1)a}\) is a basis of \(L_p\), since modulo \(p\) it is the image of the power basis under iterated Frobenius on the product of residue fields.
Write \(x_t=f_t(\alpha^a)\) with coefficients in \(\mathbb Z_p\).
Iteration of the assumed intertwining congruence gives \(A(T^a)^b\equiv(T^{pa})^b A\bmod p^k\) for every \(b\ge0\).
Apply the linear combination specified by \(f_t\) to \(1\) to obtain \(y_t\equiv f_t(\alpha^{pa})A(1)\bmod p^kL_p\).
The equality \(\alpha_j^p\equiv\alpha_{s_v(j)}\bmod p\mathcal O_v\) gains one digit under each \(p\)-th powering by the binomial theorem, including for \(p=2\).
Consequently \(\alpha_j^{pa}\equiv\alpha_{s_v(j)}^a\bmod p^k\mathcal O_v\).
Taking \(c_{j,v}\) to be the \(j\)-th evaluation of \(A(1)\) proves the row relation, and invertibility modulo \(p\) of \(Y\) makes these scalars units.
Only the permutations will enter the choice of linear forms.

<a id="balanced"></a>
## Plücker coordinates and the two normal metrics

Let \(w\in\wedge^d E^{2d}\) be the exterior product of the columns of \(Z\), so its coordinates are the \(d\)-row minors.
For an even integer \(m\ge2\) take
\[
             \mathcal V=(\wedge^d E^{2d})^{\otimes m}
\]
with its basis of tensors of increasing coordinate wedges.
At a complex embedding give this basis the standard orthonormal metric.

**Definition.**
The weight of a basis tensor is the list of the total occurrence counts of its \(2d\) row indices.
Let \(\pi\) be coordinate projection onto the balanced weight, in which every count equals \(m/2\).
Put \(z=\pi(w^{\otimes m})\).
This vector has integral coordinates over \(E\), including the nonzero coordinate \((\det X)^{m/2}(\det Y)^{m/2}\).

In the complexification with its induced Hermitian metric, multiplication by \(\alpha\) has distinct eigenvalues \(\alpha_i\).
Normality makes their eigenspaces orthogonal.
In embedding coordinates the two squared norms therefore have positive diagonal weights \(u_i^2\) and \(v_i^2\), respectively.
Conjugate weights agree within each copy because the metrics are real.
Taking the Gram determinant of the power basis on each copy gives
\[
                \prod_i u_i=\prod_i v_i=\Delta^{-1/2}.
\]
The matrix obtained by scaling the \(X\)-rows by \(u_i\) and the \(Y\)-rows by \(v_i\) has column exterior norm \(\operatorname{vol}G_A\).
Every balanced tensor coordinate acquires exactly the factor \((\prod_i u_i\prod_i v_i)^{m/2}=\Delta^{-m/2}\).
At another embedding of \(E\) the two root lists are permuted together, so one can permute the scales with them.
Orthogonal projection cannot increase the tensor norm.
Thus at every infinite embedding, in ordinary Euclidean norm,
\[
       \boxed{\displaystyle
          \log\|\iota_v z\|_2\le mdH_g(A)+\tfrac m2\log\Delta .}      \tag{10}
\]
This bound pays for every denominator through \(G_A\), with no dependence on the condition numbers of the two metrics.

<a id="operators"></a>
## Row operations and divisibility at a matching

We give the linear algebra on \(\mathcal V\) directly.
For a \(2d\)-square matrix \(g\) let \(\mathcal R(g)\) apply \(g\) to every vector in every wedge and extend by linearity.
It respects products.
For a matrix \(M\) write \(\mathcal D(M)\) for the coefficient of \(t\) in \(\mathcal R(\mathrm{Id}+tM)\).
This operator sums the terms in which \(M\) acts at just one vector position.
For the matrix unit \(e_{ab}\) taking the \(b\)-th basis vector to the \(a\)-th and killing all others, write \(E_{ab}=\mathcal D(e_{ab})\).
Thus \(E_{aa}\) counts occurrences of \(a\).
For \(a\ne b\), the operator \(E_{ab}\) replaces one \(b\) by \(a\), with the sign for reordering the wedge and zero for repeated indices.
Reversing the replacement shows \(E_{ab}^*=E_{ba}\) in the coordinate metric.

One can carry out the next two expansions on ordinary tensors and then pass to the exterior quotient in each group of \(d\) positions.
In the commutator of two such sums the actions at different positions cancel.
The same-position terms give
\[
 [\mathcal D(M),\mathcal D(N)]=\mathcal D(MN-NM),\qquad
 [E_{ab},E_{cd}]=\delta_{bc}E_{ad}-\delta_{da}E_{cb}.
\]
For \(a\ne b\) we also have \(\mathcal R(\mathrm{Id}+t e_{ab})=\sum_{h\ge0}t^h E_{ab}^h/h!\).
Indeed a repeated replacement at the same position gives zero, and each set of \(h\) distinct positions occurs in all \(h!\) orders.
The sum is finite.

For the source row \(i\) and target row \(d+j\), set
\[
 R_{ij}=E_{i,d+j},\qquad F_{ij}=E_{d+j,i},\qquad
 H_{ij}=E_{ii}-E_{d+j,d+j},\qquad C_{ij}=F_{ij}R_{ij}.
\]
For one pair suppress \(i,j\).
We have \([R,F]=H\), \([H,R]=2R\), and \(C=R^*R\) preserves the balanced space.
There \(H=0\).
If \(Cu=\lambda u\) for a nonzero balanced vector, then
\[
                H R^t u=2t R^t u,\qquad
                FR R^t u=(\lambda-t(t+1))R^t u .
\]
The second identity follows by induction from \(FRR=RFR-HR\).
At the last \(t=b\) with \(R^t u\ne0\) we have \(FR R^b u=0\).
Thus \(\lambda=b(b+1)\), \(0\le b\le m/2\), and \(R^{b+1}u=0\).
The upper bound follows from the initial count of the target row.

For a fixed \(v\mid p\), use the \(d\) disjoint pairs \((s_v(j),d+j)\).
Operators belonging to different pairs commute by the displayed commutator identity.
The self-adjoint \(C_{s_v(j),j}\) have a simultaneous orthogonal eigenbasis on the balanced space, obtained by diagonalizing successively inside the preceding eigenspaces.
The matrices and all eigenvalues are rational, so each joint eigenspace has a rational basis by linear elimination.
Ordinary orthogonalization without unit normalization and clearing denominators give an orthogonal basis of integral vectors, fixed independently of \(A,k\) and the metrics.

For a member \(u\) of this basis let \(b_j(b_j+1)\) be its eigenvalue for pair \(j\), with \(b_j\ge0\), and put \(B_v(u)=\sum_j b_j\).
Use the bilinear coordinate pairing \(u^{\mathsf T}z\) over \(E\).
We claim, with \(\nu_v(0)=+\infty\),
\[
 \boxed{\displaystyle
  \nu_v(u^{\mathsf T}z)
       \ge k\big(dm/2-B_v(u)\big)-O_{d,m,p,u}(1).}                 \tag{11}
\]

In \(E_v\) apply the shear
\[
             g=\prod_{j=1}^d(\mathrm{Id}-c_{j,v}e_{d+j,s_v(j)})
\]
to \(Z\).
Its target rows are all divisible by \(p^k\) by the [row congruences](#local).
If \(w'\) is the wedge of its columns, a coordinate of \((w')^{\otimes m}\) with \(h\) target occurrences is divisible by \(p^{kh}\), by the determinant expansion in each factor.
Since \(u\) is balanced,
\[
 u^{\mathsf T}z=u^{\mathsf T}w^{\otimes m}
    =\big(\mathcal R(g^{-1})^{\mathsf T}u\big)^{\mathsf T}(w')^{\otimes m},
 \qquad
 \mathcal R(g^{-1})^{\mathsf T}u
     =\prod_{j=1}^d\exp(c_{j,v}R_{s_v(j),j})u .
\]
The transpose formula follows from the finite expansions and the transpose relation for the replacement matrices.
For each \(j\), powers above \(b_j\) vanish even after acting by the other commuting factors.
Each surviving term has at least \(dm/2-\sum_j b_j\) target occurrences.
Its coefficients have valuations bounded below independently of \(k\) and the units \(c_{j,v}\), since the only possible denominators in the displayed expansions are fixed factorials.
This proves (11).

<a id="sum"></a>
## Summing the operator costs

Let \(\mathcal W\subset\mathcal V\) be the span over \(E\) of all \(m\)-th tensor powers of decomposable \(d\)-vectors.
It is invariant under \(\mathcal R(g)\) for invertible \(g\).
It is also invariant under \(\mathcal D(M)\), since one can recover the linear coefficient of the polynomial \(\mathcal R(\mathrm{Id}+tM)\) by interpolation at sufficiently many \(t\in E\) for which \(\mathrm{Id}+tM\) is invertible.
Each individual weight projection preserves \(\mathcal W\).
Indeed the projection onto count \(c\) at index \(a\) is the polynomial in \(E_{aa}\) with value one at \(c\) and zero at all other integers in \([0,m]\), and these projections commute.
In particular \(z\) belongs to the balanced part \(\mathcal W_0=\pi\mathcal W\).
Each \(C_{ij}\) preserves \(\mathcal W_0\) since it restores the initial counts.

On \(\mathcal W\) we have the exact identity
\[
           \boxed{\displaystyle
                \sum_{a,b=1}^{2d}E_{ab}E_{ba}=dm(m+d)\,\mathrm{Id}.} \tag{12}
\]
To prove it, conjugating \(\mathcal D(M)\) by \(\mathcal R(g)\) gives \(\mathcal D(gMg^{-1})\) by comparing the linear coefficients.
In the conjugated sum the coefficient of \(E_{ij}E_{hl}\) is
\[
 \sum_{a,b} g_{ia}(g^{-1})_{bj}\,g_{hb}(g^{-1})_{al}
                      =\delta_{il}\delta_{hj}.
\]
Thus the sum commutes with every \(\mathcal R(g)\).
Write \(w_0=(e_1\wedge\cdots\wedge e_d)^{\otimes m}\) in the standard vector basis.
The diagonal terms on \(w_0\) give \(dm^2w_0\).
For \(a\ne b\), the first action \(E_{ba}\) is nonzero only for \(a\le d<b\).
In that case it makes one replacement in any of the \(m\) wedges and \(E_{ab}\) must reverse that same replacement with the same sign.
These \(d^2\) terms give \(d^2m w_0\).
The translates of \(w_0\) span \(\mathcal W\) by completing each independent list of \(d\) vectors to a basis.
This proves (12).

Use a fixed embedding \(E\hookrightarrow\mathbb C\) for the next quadratic form estimates.
On \(\mathcal W_0\) the diagonal terms total \(2d(m/2)^2=dm^2/2\).
Every term \(E_{ab}E_{ba}\) is positive semidefinite, and its difference from \(E_{ba}E_{ab}\) vanishes on balanced vectors by the commutator formula.
Keeping both directions of all source-target pairs in (12) therefore gives
\[
             \boxed{\displaystyle
             \sum_{i,j=1}^d C_{ij}
             \le\left(\frac{dm^2}{4}+\frac{d^2m}{2}\right)\mathrm{Id}
                  \quad\text{on }\mathcal W_0.}                    \tag{13}
\]

Denote by \(D_v\) the self-adjoint operator on the balanced space with eigenvalue \(B_v(u)\) on the joint eigenvectors above.
It preserves \(\mathcal W_0\) since each \(b_j\) is a polynomial function on the finite spectrum of the corresponding \(C_{s_v(j),j}\).
In the joint eigenbasis, Cauchy–Schwarz gives
\[
            D_v^2\le d\sum_j C_{s_v(j),j}
\]
because \((\sum_j b_j)^2\le d\sum_j b_j(b_j+1)\).
For a unit vector \(x\in\mathcal W_0\), now over \(\mathbb C\), we have
\[
 \left(\sum_{v\mid p}w_v\langle D_vx,x\rangle\right)^2
 \le\sum_{v\mid p}w_v\|D_vx\|^2
 \le d\sum_{i,j}\beta_{ij}\langle C_{ij}x,x\rangle
 \le d\beta_*\left(\frac{dm^2}{4}+\frac{d^2m}{2}\right).
\]
Here the first inequality uses \(\sum_{v\mid p}w_v=1\).
Thus
\[
 \boxed{\displaystyle
 \sum_{v\mid p}w_vD_v
 \le \frac{dm}{2}\sqrt{\beta_*(1+2d/m)}\,\mathrm{Id}
                 \quad\text{on }\mathcal W_0 .}                    \tag{14}
\]
Only the permutation probabilities enter the sum.
No joint diagonalization for different places is used.

<a id="restrictions"></a>
## Independent forms on every fixed subspace

Let \(U\subseteq\mathcal W_0\) be any fixed \(E\)-linear subspace of dimension \(r\ge1\).
Extend it to a complex subspace at the embedding used for (14) and write \(P_U\) for the orthogonal projection onto that subspace.
For each \(v\mid p\), order the integral orthogonal basis \(u_1,\ldots,u_s\) of the entire balanced space by nondecreasing costs \(B_v(u_i)\).
Scan the covectors \(u_i^{\mathsf T}\), retaining each one whose restriction to \(U\) increases the span of the retained restrictions.
All restrictions together span \(U^*\), so the retained set \(I_v\) has size \(r\).

For every prefix of length \(h\) the count \(\#(I_v\cap[1,h])\) is the rank of the restricted prefix over \(E\).
It equals the complex rank of the orthogonal projection \(Q_h\) onto the first \(h\) basis vectors restricted to \(U\).
Indeed the basis is real rational, so its transpose covectors have the same kernel as the corresponding Hermitian coordinate forms, and extension of scalars preserves rank.
The positive contraction \(P_UQ_hP_U\) on \(U\) has this rank, by the identity \(\langle P_UQ_hP_U x,x\rangle=\|Q_hx\|^2\) for \(x\in U\).
Consequently
\[
  \#(I_v\cap[1,h])\ge\operatorname{Tr}(P_UQ_hP_U)
       =\sum_{i\le h}\|P_U(u_i/\|u_i\|)\|^2 .
\]
At \(h=s\) both sides are \(r\).
Summation by parts against the nondecreasing costs now gives
\[
 \sum_{i\in I_v} B_v(u_i)
 \le \sum_{i=1}^{s}B_v(u_i)\|P_U(u_i/\|u_i\|)\|^2
 =\operatorname{Tr}(P_U D_v P_U).
\]
In fact the difference between the right and left sums is the sum of each prefix excess times the next cost jump.
Combining with (14) proves
\[
 \sum_{v\mid p}w_v\sum_{i\in I_v}
               \big(dm/2-B_v(u_i)\big)
 \ge rdm\,c_m,\qquad
 c_m=\frac{1-\sqrt{\beta_*(1+2d/m)}}2 .
\]
This choice of forms depends only on the fixed data \(P,p,m,U\) and the place.
The basis vectors selected at a place need not lie in \(U\).

<a id="subspace"></a>
## The precision limit and exceptional hyperplanes

We use Schmidt's Subspace Theorem in the number-field form of [Xia24, arXiv:2110.01751v3, Theorem 2.1, p. 8](../audits/literature/Xia24/Yin_U001.md#subspace-and-unit-equations), with the [normalization on p. 7](../literature/pdf/Xia24--arxiv-v3.pdf#page=7).
For a number field \(E\), a finite set \(S\) of places, \(r\ge2\) and a fixed basis \(L_{1,v},\ldots,L_{r,v}\) of linear forms over \(E\) at each \(v\in S\), a fixed positive excess proportional to the projective height in
\[
 \sum_{v\in S}\sum_{i=1}^r
       \log\frac{\|x\|_v}{|L_{i,v}(x)|_v}
                  \ge (r+\delta)h([x])+O(1),\qquad \delta>0,
\]
places the solutions in a finite union of proper projective hyperplanes over \(E\).
We invoke this theorem at statement and applicability depth, using the indicated version and the existing source inspection.
The original proof of the theorem has not been audited here.

Fix \(P,p,m\) throughout the following argument.
If \(c_m\le0\), nonnegativity of \(H_g\) gives the desired bound with coefficient \(c_m\).
Otherwise fix \(0<\varepsilon<c_m\).
Suppose there are arbitrarily large integer precisions with admissible maps and metrics satisfying
\[
                      H_g(A)\le(c_m-\varepsilon)k\log p .
\]
Take one such choice at each of a strictly increasing sequence of precisions.
The vectors \(z\ne0\) all lie in the same \(\mathcal W_0\).
Choose an \(E\)-subspace \(U\) of smallest dimension containing infinitely many members of the sequence, counting indices, and keep just those indices.
Such a dimension exists among \(1,\ldots,\dim_E\mathcal W_0\).
Each proper \(E\)-subspace of \(U\) contains only finitely many of the retained indices.

Choose \(r=\dim_E U\) original tensor coordinates inducing a linear isomorphism \(J:U\to E^r\) by a nonzero minor of a basis matrix.
Put \(x=Jz\).
The coordinates of \(x\) are algebraic integers, and \(x\ne0\).
Take \(S\) to consist of all infinite places and all \(v\mid p\).
At infinity use the coordinate forms in \(E^r\).
For \(v\mid p\) use the \(r\) forms \(u_i^{\mathsf T}J^{-1}\), \(i\in I_v\), from the [restricted bases](#restrictions).
They are fixed and independent at each place.
We may discard the finitely many indices where any selected form vanishes, by minimality of \(U\).

Write \(t=k\log p\).
At infinity (10) gives
\[
 \sum_{v\mid\infty}\log\|x\|_v\le mdH_g(A)+\tfrac m2\log\Delta.
\]
At \(v\mid p\), (11) gives \(\log|u_i^{\mathsf T}J^{-1}x|_v\le-w_v t(dm/2-B_v(u_i))+O_{P,p,m,U}(1)\).
Summing these bounds with the restricted costs yields
\[
 \sum_{v\in S}\sum_{i=1}^r\log |L_{i,v}(x)|_v
 \le rmdH_g(A)-rdm\,c_m t+O_{P,p,m,U}(1)
 \le -rdm\,\varepsilon t+O_{P,p,m,U}(1).
\]
All constants here are independent of \(A\), the two metrics and the row multipliers.
Since \(x\) is integral at all finite places,
\[
 0\le h([x])\le\sum_{v\in S}\log\|x\|_v
       \le md(c_m-\varepsilon)t+\tfrac m2\log\Delta .
\]
The lower bound follows from the product formula on any nonzero coordinate.
This handles common factors of the coordinates without a choice of primitive projective representative.

For \(r=1\) the forms are fixed nonzero scalar multiples of the coordinate.
The product formula gives \(\sum_{v\in S}\log|x|_v\ge0\), so the sum of the logarithms of the forms is bounded below by the fixed sum for their scalar factors.
This contradicts the preceding negative bound for large \(t\).
For \(r\ge2\), subtracting the bound for the forms from \(r\sum_{v\in S}\log\|x\|_v\) gives at least
\[
                r h([x])+rdm\,\varepsilon t-O_{P,p,m,U}(1).
\]
For instance, take \(\delta=r\varepsilon/(2c_m)>0\).
The last expression exceeds \((r+\delta)h([x])\) by a quantity tending to infinity, even if the heights remain bounded.
The Subspace Theorem puts all sufficiently late points in finitely many proper hyperplanes.
Their inverse images under \(J\) are proper \(E\)-subspaces of \(U\), contradicting minimality.
This proves the limiting lower bound with \(c_m\) for each fixed even \(m\).

Put \(c_\infty=(1-\sqrt{\beta_*})/2\).
For any \(0<\xi<c_\infty\), first choose a fixed even \(m\) with \(c_m>c_\infty-\xi/2\), possible since \(c_m\to c_\infty\).
Then \(0<\xi/2<c_m\), so the fixed-\(m\) conclusion with \(\varepsilon=\xi/2\) gives \(H_g(A)>(c_\infty-\xi)k\log p\) for all sufficiently large \(k\).
When \(\xi\ge c_\infty\) the weak lower bound with coefficient \(c_\infty-\xi\) follows from nonnegativity, including when \(\beta_*=1\).
This proves (8).
The argument supplies no threshold uniform over fields of growing degree.

<a id="finite"></a>
## Two complementary minors at finite precision

For every admissible input, map and pair of metrics and every \(k\ge1\),
\[
 \boxed{\displaystyle
          H_g(A)\ge\frac{1-\beta_*}{4}\log q
                         -\frac{\log\Delta}{4d}.}                    \tag{15}
\]
This estimate uses the [local row relations](#local) and the [balanced bound](#balanced) for \(m=2\).
It does not require the Subspace Theorem.

Fix \(v_0\mid p\) and write \(s_0=s_{v_0}\).
Independently for each \(j\) choose with equal probabilities one of the two row indices \(s_0(j),d+j\).
Let \(I\) be the \(d\) chosen indices and \(I^c\) the others.
Both square minors of \(Z\) on these two sets are units at \(v_0\), since modulo that place each takes exactly one unit multiple of each row of \(X\).
Their product \(M_I\) is a nonzero algebraic integer.

At \(v\mid p\), let \(N_v(I)\) count the pairs \(s_v(j),d+j\) whose two indices lie in the same one of the two sets.
For every such pair subtract the indicated unit multiple of its source row from its target row within the relevant minor.
These row operations involve disjoint pairs, so \(\nu_v(M_I)\ge k N_v(I)\).
When \(s_v(j)=s_0(j)\) the pair is always split.
Otherwise the two row choices come from different independent trials and agree in set membership with probability \(1/2\).
Thus
\[
 \mathbb E\sum_{v\mid p} w_v N_v(I)
     =\tfrac12\sum_{j=1}^d(1-\beta_{s_0(j),j})
     \ge \tfrac d2(1-\beta_*).
\]

For each of \(I,I^c\) take the Vandermonde product of the roots labeling its source rows and separately the Vandermonde product of the roots labeling its target rows.
Denote by \(J_I\) the product of these four factors, with any fixed ordering and empty products equal to one.
The quotient \(M_I/J_I\) is an algebraic integer.
Indeed each \(x_t,y_t\) belongs to \(\mathbb Z[\alpha]\), so replace its evaluations by the corresponding integer polynomial evaluated at an indeterminate for each row.
In each determinant use separate variables for source rows and target rows, even for equal root labels across the two lists.
Two rows from the same list coincide when their variables coincide.
The determinant polynomial is therefore divisible by each corresponding linear difference over \(\mathbb Z\).
The differences for distinct unordered pairs are nonassociate prime polynomials, since quotienting by any one identifies two variables in an integral polynomial ring.
Their product divides the determinant before specialization, proving the assertion.
All factors of \(J_I\) are units at places over \(p\).

At each complex embedding, two specified distinct source rows belong to the same set with probability \(1/2\), and the same holds for two target rows.
The full Vandermonde on either list has absolute value \(\sqrt\Delta\).
By linearity of expectation on the logarithms,
\[
 \mathbb E\sum_{v\mid\infty}\log|J_I|_v
     =\tfrac12\log\Delta .
\]
The product \(M_I\) is a balanced tensor coordinate for \(m=2\), hence \(\sum_{v\mid\infty}\log|M_I|_v\le2dH_g(A)+\log\Delta\) by (10).
The product formula on \(M_I/J_I\), integrality elsewhere, and the valuation bound at \(p\) now give
\[
 \frac d2(1-\beta_*)\log q
 \le \mathbb E\sum_{v\mid\infty}\log|M_I/J_I|_v
 \le 2dH_g(A)+\tfrac12\log\Delta .
\]
This is (15).

For comparison, Hadamard on the power basis gives \(\log\Delta\le d\log d+2(d-1)\mu\), since the row at \(\alpha_i\) has norm at most \(\sqrt d\max(1,|\alpha_i|)^{d-1}\).
By (9) and (15), at fixed \(p\) and bounded \(\mu\), if \(d\to\infty\) and \(\log q/\log d\to\infty\) simultaneously, then \(H_g(A)/\log q\ge1/4-o(1)\) uniformly over all admissible choices.

<a id="scope"></a>
## Provenance, source scope and limits

This candidate is a project deduction for Yin's [Lehmer Task](../tasks/Yin_T_G0001_v1.md#contract), proposed and developed by the research delegate at 2026-12-12T18:36 UTC for the [question on the graph coefficient](../strategies/Yin_S_G0016.md#threshold).
The [earlier precision estimate](Yin_C_G0926_v2.md#statement) controls arbitrary lifts by commutators with the original action.
Here the proposed argument uses balanced Plücker coordinates, divisibility under disjoint row operations and the restriction of the resulting forms to every fixed subspace.
The matching probabilities in (9) and both graph estimates retain the original degree.

The comparison with varying subspaces was motivated by Emmanuel Breuillard and Nicolas de Saxcé, [*A subspace theorem for manifolds*](https://ems.press/content/serial-article-files/48218#page=23), J. Eur. Math. Soc. 26 (2024), 4273–4313, Theorem 7 and §§2.1–2.2, pp. 4294–4296.
Their parametric theorem concerns successive minima for a fixed flow and a good measure.
We use no conclusion of that theorem here.
For the two-row operator calculation see also Pavel Etingof et al., [*Introduction to representation theory*](https://math.mit.edu/~etingof/representationtheorybook.pdf#page=45), MIT online text, §2.15, Problem 2.15.1, especially parts (b), (f) and (g), pp. 37–38, on the raising and lowering relations and the Casimir operator.
The operator arguments above prove the needed identities directly, including the normalization of (12).
The external Diophantine input in (8) is the fixed-forms theorem specified in the [exceptional-subspace argument](#subspace).

The fixed-\(P\) order of quantifiers in (8) permits a new multiplier and new metrics at every precision, with the field, its root coordinates and the prime held fixed.
Neither finiteness of the exceptional collections nor (9) makes the threshold in (8) uniform in \(P\).
The estimate gives no bounded additive error at coefficient \(1/2\).
The finite bound (15) retains its discriminant cost and does not settle a fixed fractional saving under unrestricted joint growth of degree and precision.
Neither argument addresses repeated reduction or yields a gap for the unrestricted total Mahler measure.

## Assessment history

### Decision fixed-field-leading-cost

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:59 |
| status | proved |
| reason | The balanced tensor coordinates retain the metric normalization. The restrictions of the row operations bound the divisibility cost on every fixed exceptional subspace, and complementary minors give a separate estimate before taking a limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Leading bound](#statement) | Fixed field and prime, arbitrary lifts, multipliers and normal metrics. Complementary minors and the full discriminant loss. |
| argument | [Local matching](#local) | Weighted probabilities, distinct reductions and row congruences. |
| argument | [Balanced coordinates](#balanced) | Nonvanishing, all embeddings and both metric costs. |
| argument | [Operators](#operators) | Commutators, eigenvalues, shear and valuations. |
| argument | [Sum](#sum) | Quadratic representation identity, positivity and matching average. |
| argument | [Restrictions](#restrictions) | Independent forms on each subspace and the trace comparison. |
| argument | [Subspace Theorem](#subspace) | Minimal subspace, product formula and order of limits. |
| argument | [Finite estimate](#finite) | Divisibility, alternating factors, expectations and norms. |
| dependency | [Graph height](Yin_C_G0926_v1.md#graph) | Index and Gram determinant. |
| dependency | [Power bases](Yin_C_G0926_v2.md#local) | Original order and existence at each precision. |
| dependency | [Congruence](Yin_C_G0911_v1.md#digits) | Powered polynomials modulo the specified prime power. |
| dependency | [Splitting field](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Local degrees and inertia. |
| dependency | [Subspace Theorem](../audits/literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | Fixed forms over a number field with the normalized absolute values. |
| review | [Independent review](../audits/reviews/Yin_R_G1496_v1.md#finding) | Whole proof of (8)–(15) with its nonuniform threshold. |

## Current assessment

[Selected decision](#decision-fixed-field-leading-cost)
