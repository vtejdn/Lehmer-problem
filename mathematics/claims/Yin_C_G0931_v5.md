---
author: Yin
---

# Prices and local approximation of Latin squares on a rectangle

<a id="origin"></a>
## The square of rectangles

On 1 January 2027 UTC I developed this argument as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question arose from the [four-corner Fourier test](../strategies/Yin_S_G0018.md#target-and-mechanism) and the [one-place comparison in Paper I of the arithmetic tensor curve series](../audits/literature/Ope26af/readme.md#price).
The [label transfer in C931 v3](Yin_C_G0931_v3.md#transfer) may repeat an unmatched entry many times.
This matters for the Euclidean norm at an infinite place.

The [Fourier change of basis in C931 v2](Yin_C_G0931_v2.md#inverse) gives an addition table with one input repeated.
I replace addition by a Latin square and adapt the [box of common diagonals in C928 v29](Yin_C_G0928_v29.md#box) to two inputs per cell.
Three different pairs of inputs determine a cell.
A complementary choice at each vertex permits each of these readings on the whole square.
We use the readings to price the exact boundary and a single vertical order to estimate the errors.

<a id="statement"></a>
## A sharp lower bound for arbitrary arrays

Let \(\mathcal A\) have \(N\ge2\) symbols and let \(F:\mathcal A^2\to\mathcal A\) be a Latin square.
Thus fixing either argument makes the map in the other argument a permutation.
Let \(K\) be a number field and let \(\omega_{xy}\in K\) be arbitrary roots of unity, including the choice of all weights equal to one.
Use the four-legged tensor
\[
 T=\sum_{x,y\in\mathcal A}\omega_{xy}\,
       e_x\otimes e_y\otimes e_x\otimes e_{F(x,y)}.
\]
Place its legs in the indicated order at
\[
 X_1=(-1/2,L/2),\quad X_2=(1/2,L/2),\quad
 X_3=(-1/2,-L/2),\quad X_4=(1/2,-L/2)
\]
for a fixed \(L>0\).
Use natural logarithms and write
\[
       D=\sqrt{1+L^2},\qquad C=(L+D)\log N.
\]
Under the [geometric hypotheses](#laws) we have
\[
                       H(T)\ge C.                                      \tag{1}
\]
The lower bound is attained for every \(N,L\) by addition modulo \(N\) with unit weights.
More generally, put \(O=(0,0)\) and place
\[
       Q=\sum_{x,y}\omega_{xy}\,e_x\otimes e_y\otimes e_{F(x,y)}
                     \quad\text{at } O,X_2,X_4.
\]
We have \(H(Q)\ge C/2\) and \(H(T)\le C/2+H(Q)\).
In particular \(H(Q)=C/2\) suffices for equality in (1).
For the [square of \(s^2\) cells](#square) carrying \(T^{\otimes k}\) the boundary tensor \(B\) has height \((2s+1)k\log N\) and satisfies \(s^2 k C\le H(B)\le s^2 k H(T)\).
Thus \(H(B)=s^2 k C\) at every finite \(s,k\) whenever (1) is an equality.

Fix any one place \(v\) of \(K\) and assume also the [one-place height implication](#laws) there.
For any \(a>0\) and arbitrary four-legged \(K\)-arrays \(Z_k\) of the required formats along any unbounded sequence of positive integers \(k\), we have
\[
 \boxed{\quad
   \|T^{\otimes k}-Z_k\|_v\le e^{-ak}\|T\|_v^k
     \quad\Longrightarrow\quad
   \liminf_{k\to\infty}\frac{H(Z_k)}{k}\ge C .
       \quad}                                                         \tag{2}
\]
The norm is Euclidean on all entries at infinity and the maximum absolute entry at a finite place.
There is no support restriction and no condition on the errors at other places.
In particular, whenever \(H(T)\le C\) has been established, every fixed saving \(\delta>0\) in \(H(Z_k)/k\) from \(H(T)\) rules out every positive relative exponential rate at \(v\).
The conclusion for [the Fourier phase at infinity](#fourier) holds for every fixed \(L>0\).
For a general weighted Latin square (2) uses the explicit threshold \(C\) even when equality in (1) is unknown.

<a id="laws"></a>
## Geometric and arithmetic assumptions

We use a single price on based tensors at arbitrary finite lists of planar sites, as in [C931 v2](Yin_C_G0931_v2.md#axioms).
The following assumptions suffice over \(K\), also when the price is the restriction of one over \(\overline{\mathbb Q}\).

* The price is real on nonzero tensors, is \(-\infty\) on zero and vanishes on nonzero tensors at one site.
  It is additive on tensor products and invariant under permuting legs with their sites, inserting or deleting trivial legs and grouping or separating legs at a common site.
  Arbitrary linear maps at individual sites cannot increase it.
* For a finite nonempty set \(S\) of sites, let \(w(S)\) be the semiperimeter of its convex hull, with length for a segment and zero for a point.
  A common label of \(r\) values on \(S\) has price \(w(S)\log r\).
  The price of a sum of \(b\) arrays in the same format on \(S\) is at most the largest summand price plus \(w(S)\log b\).
* For a fixed nonzero tensor, the price is jointly convex, positively homogeneous of degree one and translation invariant in the positions, including coincidences.

For every place \(u\) use the usual absolute value extending that of \(\mathbb Q\) and the local degree weight \(n_u=[K_u:\mathbb Q_{u|\mathbb Q}]/[K:\mathbb Q]\) as in [C931 v2](Yin_C_G0931_v2.md#statement).
Put \(h(B)=\sum_u n_u\log\|B\|_u\) for \(B\ne0\).
At the chosen \(v\) assume that for each fixed nonzero \(K\)-tensor \(B\) at a fixed placement, the existence of arbitrary \(K\)-arrays \(Y_j\) with
\[
 H(Y_j)\le j(H(B)-\eta),\qquad
 \|B^{\otimes j}-Y_j\|_v\le e^{-bj}\|B\|_v^j
\]
for fixed \(b,\eta>0\) and arbitrarily large \(j\) implies \(n_v b\le h(B)\).
We use only targets with roots of unity as their nonzero entries.
This is the singleton hypothesis from [Ope26af, Paper I of 30 December 2026, Theorem 2.2, pp. 14–15](../audits/literature/Ope26af/readme.md#price), in the scope stated here.
Both sets of assumptions apply to the same price.

<a id="flux"></a>
## Pricing an array from its determining indices

We use the proof of [C928 v29, (10)](Yin_C_G0928_v29.md#flux) in the plane.
Write \(g=(\cos\theta,\sin\theta)\) and \(d\sigma=d\theta/2\) on the unit circle.
Then
\[
                    w(S)=\int\max_{z\in S} g\cdot z\,d\sigma(g).
\]
Indeed the projection length of a convex polygon is half the sum of the absolute projections of its edge vectors, by following the two boundary chains between the extreme projections.
Integration of the absolute projection of a vector gives twice its length.
The integral of the projection length is twice the integral of the maximum by symmetry, which gives the formula including the segment and point conventions.

Let a tensor \(B\) have legs of dimensions \(d_j\) at \(z_j\).
Suppose that away from finitely many lines through the origin there is a choice \(J(g)\) constant in each chamber such that projection of the support onto those indices is bijective onto their full product alphabet.
Then
\[
                 H(B)\ge\int\sum_{j\in J(g)}
                         (g\cdot z_j)\log d_j\,d\sigma(g).              \tag{3}
\]
We specify why the cited proof applies here.
The [copying argument of C928 v29, (9)](Yin_C_G0928_v29.md#copy) uses a common label, local maps, rational interpolation, the sum bound and additivity on powers.
It gives the cost increment \((w(S\cup\{z\})-w(S))\log r\) as an upper bound for adding a copy at \(z\) of an \(r\)-valued label readable at every site of \(S\) on the exact support.
All maps in that argument are available over \(K\).
Its interpolation for the two successive extractions uses nonnegative total weights on the surviving support, with polynomially many evaluations at growing powers.
The sum bound above suffices after division by the power.
The remaining placement inequality in the proof of C928 v29, (10) is subadditivity in the list of positions, which follows from convexity at the midpoint and homogeneity.
These are the relevant [geometric assumptions of C928 v29](Yin_C_G0928_v29.md#axioms) with the integral just computed.

In C928 v29, (10) the coefficients on the support are signs.
The proof groups a full copy of the tuple at each auxiliary point and later recovers the full tuple from its determining indices at each outer point.
In both steps a site knowing the tuple can multiply by its coefficient or its reciprocal.
The duplicated tuple carries the coefficient only once.
Thus the same proof gives (3) for arbitrary nonzero coefficients on the support.
This argument will only be used on exact tensors.

<a id="upper"></a>
## The price of a single cell

For \(g=(\xi,\eta)\), consider the pairs \(12,34,24\), where \(ij\) denotes the set of indices \(\{i,j\}\).
Each determines the support of \(T\) bijectively.
The pair \(34\) recovers \(y\) from \(x,F(x,y)\), and \(24\) recovers \(x\) from \(y,F(x,y)\).
Choose the pair with largest projected sum.
The three sums of positions are \((0,L),(0,-L),(1,0)\), so (3) gives
\[
 H(T)\ge \log N\int\max\{L\eta,-L\eta,\xi\}\,d\sigma(g)
       =(L+D)\log N.
\]
The triangle of the three sums has sides \(2L,D,D\).

For \(Q\), every pair of indices determines the third.
Taking the two largest projections in (3) gives the sum of all projections minus the least.
The linear term integrates to zero, and the negative minimum integrates to \(w(\{O,X_2,X_4\})=(L+D)/2\).
This gives \(H(Q)\ge C/2\).
Share \(x\) at \(X_1,X_3,O\) and contract the copy at \(O\) with the first leg of \(Q\).
The result is \(T\) and the additional cost is \(C/2\).

In particular, suppose that along unbounded \(t\) the tensor \(Q^{\otimes t}\) is a sum of at most \(N^t e^{o(t)}\) pure three-legged tensors over \(K\).
Such a sum is a restriction of a common label of that size, using the three vectors of each term as the corresponding images of a basis vector.
Dividing by \(t\) yields \(H(Q)\le C/2\).
The same criterion works over \(\overline{\mathbb Q}\) if the chosen price allows these maps there.

There are two limitations on immediate upper bounds.
Sharing \(x\) with a point \(Z\), taking \(y\) from \(X_2\) to \(Z\) and sending \(F(x,y)\) from \(Z\) to \(X_4\) costs, in units of \(\log N\),
\[
             w(\{X_1,X_3,Z\})+|X_2-Z|+|X_4-Z|.
\]
The local map at \(Z\) can include \(\omega_{xy}\).
By convexity and reflection in the horizontal axis, replacing \(Z\) by its projection onto that axis can only decrease this cost.
At \(Z=(-1/2+t,0)\) it becomes
\[
        L/2+\sqrt{t^2+L^2/4}+2\sqrt{(1-t)^2+L^2/4}.
\]
The first radical plus one copy of the second is at least \(D\) by the triangle inequality for the vectors \((t,L/2)\) and \((1-t,L/2)\), with equality only at \(t=1/2\).
The other copy of the second radical is at least \(L/2\), with equality only at \(t=1\).
Thus even the minimum of this continuous coercive expression exceeds \(L+D\).

Also the Latin condition alone does not give a decomposition of \(Q\) into \(N\) pure tensors at one copy.
For instance use unit weights and the five rows
\[
                 01234,\quad 10342,\quad 23401,\quad 34120,\quad 42013.
\]
The columns are \(01234,10342,23410,34021,42103\), also permutations.
The slice matrices \(M_x e_y=e_{F(x,y)}\) have \(M_0=I\).
A decomposition into five terms would give \(M_x=U D_x V\) with common square matrices \(U,V\) and diagonal \(D_x\).
Since \(M_0=I\), all three factors for \(x=0\) would be invertible and \(M_x=U D_x D_0^{-1}U^{-1}\).
Yet \(M_1 M_2 e_1=e_4\) and \(M_2 M_1 e_1=e_2\).
The example leaves open both the criterion on powers and the upper bound \(H(T)\le C\) in general.

<a id="square"></a>
## The finite square and its boundary

Fix \(s,k\ge1\) and put
\[
 q=N^k,\qquad P=T^{\otimes k},\qquad
 n=s^2,\quad m=(s+1)^2,\quad d=m-n=2s+1 .
\]
The word operation on \(\mathcal A^k\) is again Latin, and the weights are products of roots of unity.
Tile the rectangle centered at the origin of width \(s\) and height \(sL\) by \(s\) rows and \(s\) columns of the original rectangles.
Put a translated \(P\) at each cell, with corner \(i\) at \(c+X_i\) for cell center \(c\).
Allow arbitrary separate signed permutations on legs \(1,2\) of each copy.
Use the same choices throughout any expansion of that copy.

At each vertex \(z\) put a tensor with four legs at \(z\).
Identify the word alphabet by any bijection with \(\mathbb Z/q\mathbb Z\).
The vertex tensor has coefficient one on
\[
                    (-u-w,-w,u,w),\qquad u,w\in\mathbb Z/q\mathbb Z,
\]
and zero elsewhere.
Its leg \(i\) meets corner \(i\) of the cell with \(c+X_i=z\) if such a cell exists.
Contract each such pair at \(z\) and leave all other vertex legs external.
Write \(B\) for the resulting tensor.
The cyclic group is used only at the vertices and imposes no compatibility on the Latin square.

For directions off the lines \(\eta=0\) and \(\xi=\pm L\eta\), use the maximizing cell pair \(J\) from the proof of (1) and the complementary pair \(I\) at every vertex.
The table specifies which indices to read as inputs.
\[
 \begin{array}{c|c|c}
  \text{condition}&J&I\\ \hline
  \eta>0,\ \xi<L\eta &12&34\\
  \eta<0,\ \xi<-L\eta&34&12\\
  \xi>L|\eta|&24&13
 \end{array}
\]
Each pair in the last column takes all possible values and determines \(u,w\) uniquely.
In particular \(13\) gives \(u\) and \(-u-w\).

For every cell, each output index depends only on input indices at strictly higher projection onto \(g\).
For \(J=12\), output \(3\) needs only \(1\), while \(4\) needs \(1,2\) and \(\xi<L\eta\) puts \(1\) above \(4\).
For \(J=34\), output \(1\) needs only \(3\), while \(2\) needs \(3,4\) and \(\xi<-L\eta\) puts \(3\) above \(2\).
For \(J=24\), both inputs are above both outputs.
The separate permutations can be undone or applied at their own indices, and the signs change only coefficients.

Process the vertices in decreasing projection.
For each internal input of a vertex the necessary inputs of the supplying cell have already been assigned at higher vertices.
Thus we can compute that particular cell output even if another input of its cell is still unknown.
This detail is necessary when the two left corners both project above the two right corners.
Once the two inputs at a vertex are known, the vertex gives its two outputs.
Ties between vertices introduce no dependencies.
At the end every cell satisfies its relation, since each partial output calculation agrees with the unique completion from its final pair of inputs.

Consequently any assignment to the external legs of types in \(I\) extends uniquely to the whole square.
Each supported boundary tuple has a single contribution, again a root of unity.
There are \(2m-2n=2d\) external inputs and the same number of external outputs.
For every choice of the signed permutations we have
\[
 |\operatorname{supp} B|=q^{2d},\qquad
 \|B\|_u=
 \begin{cases}
 q^d&u\mid\infty,\\
 1&u\nmid\infty,
 \end{cases}
 \qquad h(B)=d\log q .                                                \tag{4}
\]
Indeed the infinite local degree weights sum to one by counting embeddings with each complex pair counted twice.

Let \(J_\partial(g)\) be those external input legs and let \(z_j\) be the site of leg \(j\).
Subtracting the internally supplied inputs from all vertex inputs gives the exact identity
\[
 \begin{aligned}
 \sum_{j\in J_\partial(g)}g\cdot z_j
 &=2\sum_z g\cdot z-2\sum_c g\cdot c-n\sum_{i\in I}g\cdot X_i\\
 &=n\max\{L\eta,-L\eta,\xi\}.
 \end{aligned}                                                       \tag{5}
\]
Both the vertex and center sets are centrally symmetric, and \(\sum_i X_i=0\).
Hence (3), followed by the price upper bound from the actual contraction, gives
\[
                  nkC\ \le\ H(B)\ \le\ nkH(T).                        \tag{6}
\]
The vertex tensors have price zero.
Whenever \(H(T)=C\) the exact finite square identity is
\[
                 H(B)=s^2(L+D)\log q,\qquad
                 h(B)=(2s+1)\log q .                                  \tag{7}
\]
In particular the lower bound in (6) is attained for every \(s,k,N,L\) and every choice of signed permutations by the addition example below.

<a id="errors"></a>
## Contracting arbitrary errors

Suppose (2) fails.
On a subsequence \(H(Z_k)\le k(C-\delta)\) with \(\delta>0\).
Write \(M=H(T)\), \(E=P-Z_k\), and \(w_0=1+L\).
The sum bound yields \(H(E)\le kM+w_0\log 2\).
Choose \(0<\tau<1\) so small that
\[
                        \tau(M-C+\delta)\le\delta/2.
\]
We allow \(M>C\) throughout.
Expand all \(n\) cells using \(P=Z_k+E\).
Let \(B'\) be the sum of terms with at most \(\tau n\) error cells and let \(R=B-B'\).
The price of a retained term with \(r\) errors is at most
\[
 (n-r)k(C-\delta)+r(kM+w_0\log2)
       \le nk(C-\delta/2)+nw_0\log2 .
\]
The boundary sites have width \(W=s(1+L)\).
Summing at most \(2^n\) terms and using (6) gives
\[
              H(B')\le H(B)-G_k,\qquad
              G_k=nk\delta/2-n(w_0+W)\log2 .                          \tag{8}
\]
Keeping only this fraction of error cells makes the proof independent of equality in (1).

At a finite place \(\|P\|_v=1\), \(\|Z_k\|_v\le1\) and \(\|E\|_v\le e^{-ak}\).
Every summand of each entry of \(R\) contains more than \(\tau n\) errors.
The ultrametric inequality and (4) give
\[
                         \|R\|_v\le e^{-ak\tau n}\|B\|_v .              \tag{9}
\]

At an infinite place use the top pair \(12\) for cell inputs and the bottom pair \(34\) for vertex inputs.
The vertical order first processes the top vertices, then a row of cells, then the next vertices, and continues downward.
Both inputs of every cell now precede both outputs.
Each vertex acts by a permutation matrix from its two inputs to its two outputs.
This order works for arbitrary cell arrays.

Independently at each cell choose the two input permutations uniformly, with independent uniform signs on every basis vector of each input.
For their tensor product \(V\) and the matrix of any cell array \(A\) in this order,
\[
                 \mathbb E(V^* A^* A V)=\frac{\|A\|_v^2}{q^2}I .         \tag{10}
\]
Two different input pairs differ at a leg whose signs eliminate the off-diagonal expectation.
The permutations average each diagonal entry over all \(q^2\) inputs.
This is the [signed permutation calculation of C928 v29, (15)](Yin_C_G0928_v29.md#error) with two incoming legs.

Fix a set \(\mathcal E\) of \(r\) error cells and denote the corresponding contraction by \(B_{\mathcal E}\).
Start with the identity on the \(q^{2d}\) incoming boundary words.
At a cell, condition on the operators already applied and extend the next matrix by the identity on the other registers.
If \(S\) is the map already formed, the conditional expectation of the new squared Euclidean norm is
\[
        \operatorname{tr}\big(S^*(\mathbb E(V^*A^*AV)\otimes I)S\big)
              =\frac{\|A\|_v^2}{q^2}\|S\|_v^2
\]
by (10), after ordering the two active registers first.
The new input permutations are independent of all preceding operations.
Each vertex preserves the norm.
Since \(\|E\|_v\le qe^{-ak}\) and \(\|Z_k\|_v\le2q\), this gives
\[
              \mathbb E\|B_{\mathcal E}\|_v^2
                        \le q^{2d}4^{n-r}e^{-2akr}.
\]
Taking square roots to bound the first moments and summing over the discarded terms yields
\[
          \mathbb E\|R\|_v
           \le q^d\sum_{r>\tau n}\binom nr 2^{n-r}e^{-akr}
           \le q^d 3^n e^{-ak\tau n}.
\]
No independence between different terms is required.
By (4) there is one choice with
\[
                  \|R\|_v\le \|B\|_v e^{-\beta_k},\qquad
                  \beta_k=ak\tau n-n\log3 .                           \tag{11}
\]
The same choice satisfies (5), (6) and (8).
At finite places (9) implies (11) as well.

<a id="powers"></a>
## Applying the comparison to a fixed boundary tensor

First choose \(s\) so large that
\[
                       n_v a\tau s^2/2>(2s+1)\log N .
\]
All constants in (8) and (11) apart from \(k\) are now fixed.
Choose one sufficiently large \(k\) on the subsequence and fix the permutations from (11).
We can ensure \(G_k,\beta_k>0\) and
\[
           G_k/2-2W\log2>0,\qquad
           n_v(\beta_k/2-2\log2)>d k\log N=h(B).
\]
Thus \(H(R)\le H(B)+W\log2\) by subtraction and \(\|B'\|_v\le2\|B\|_v\).

Use the [fixed-target argument of C928 v29](Yin_C_G0928_v29.md#power).
In \((B'+R)^{\otimes j}\) let \(Y_j\) be the sum of words containing at least \(j/2\) copies of \(B'\).
Each retained word saves at least \(jG_k/2\) on its \(B'\) factors and incurs at most \(jW\log2\) on the others.
There are at most \(2^j\) words, all at the fixed sites, so
\[
 H(Y_j)\le j(H(B)-G_k/2+2W\log2).
\]
The discarded words each use more than \(j/2\) copies of \(R\).
The entry norms multiply on tensor products, giving
\[
 \|B^{\otimes j}-Y_j\|_v
       \le \|B\|_v^j \exp\big(j(-\beta_k/2+2\log2)\big).
\]
These estimates contradict the one-place implication for this fixed \(B\).
This proves (2).

<a id="fourier"></a>
## Addition and the Fourier phase

Take \(\mathcal A=\mathbb Z/N\mathbb Z\), \(F(x,y)=x+y\) and \(\omega_{xy}=1\).
Over \(K(\zeta)\) for a primitive \(N\)-th root \(\zeta\), the identity
\[
           {\bf1}_{z=x+y}=\frac1N\sum_{u\in\mathcal A}
                                  \zeta^{ux}\zeta^{uy}\zeta^{-uz}
\]
follows by summing a geometric series.
It expresses \(Q\) as a sum of \(N\) pure tensors.
To apply the criterion over \(K\), take the \(t\)-th power of this decomposition first.
Expand each of the three vectors of every resulting pure tensor in a fixed \(K\)-basis of \(K(\zeta)\) of size \(b_0\).
Apply a \(K\)-linear functional sending \(1\) to \(1\) to each scalar coefficient in the resulting expression, including the products of the basis elements.
The entries of \(Q^{\otimes t}\) lie in \(K\), so this gives the same tensor with at most \(b_0^3 N^t\) pure terms over \(K\).
Hence \(H(T)=C\) and (7) holds, with no change of field in the height implication.
The same reasoning applies to separate permutations of the three alphabets and to weights \(a_x b_y c_{F(x,y)}\) with nonzero factors in \(K\) and root-of-unity products, by invertible maps on the three legs of \(Q\).

Now assume \(\zeta\in K\) and let \(U=(\zeta^{xy})_{x,y\in\mathcal A}\).
The Fourier phase is the diagonal operator \(C_U(e_x\otimes e_y)=\zeta^{xy}e_x\otimes e_y\) at the same four corners.
For \(S_x e_y=e_{x+y}\) we have
\[
        U S_x=\operatorname{diag}(\zeta^{xu})_{u\in\mathcal A}\,U,
        \qquad T=(I\otimes U^{-1})C_U(I\otimes U).
\]
These are separate invertible changes on the second and fourth legs.
They give \(H(C_U)=C\), recovering the rectangle value of [Ope26o, 24 November 2026, Theorem 2.2, pp. 6–10](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001) under the stated laws.
At every infinite place \(U^*U=NI\) by the same geometric sum.
Thus the two scalar normalizations cancel, and the conjugation on arbitrary arrays, also in every power, preserves the Euclidean entry norm.
For every \(a>0\), (2) therefore implies
\[
 \|C_U^{\otimes k}-Z_k\|_v\le N^k e^{-ak}
       \quad\Longrightarrow\quad
 \liminf_{k\to\infty} H(Z_k)/k\ge (L+D)\log N
                      \qquad(v\mid\infty).
\]
All changes of basis use entries of \(K\).
At a finite place with \(|N|_v=1\), both \(U\) and \(U^{-1}\) have integral entries, so the same conjugation and its inverse are contractions for the maximum norm.
This also gives (2) for the phase at these places.

<a id="scope"></a>
## Scope of the comparison

The Latin square result applies at every single place, including the primes dividing \(N\).
At those primes the inverse Fourier matrix contains the denominator \(N\), so the argument transferring the relative precision to the phase stops there.
The [finite-place argument in C931 v3](Yin_C_G0931_v3.md#statement) addresses this separate loss.
At infinity the square argument permits unmatched array entries with no coloring condition.
The directional decoding is used on \(B\) alone, and no label is copied from an error array.

For general Latin squares the remaining price question is whether \(H(T)\le C\) holds beyond the sufficient conditions above.
If \(H(T)>C\), (2) leaves open savings with limiting price per copy between \(C\) and \(H(T)\).
The estimates concern local approximation in the indicated formats and give no uniform positive lower bound for the total logarithmic Mahler measure of integer polynomials.

## Assessment history

### Decision latin-square-sweeps

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:06 |
| status | proved |
| reason | I accept the proof under the stated assumptions after R3174 and R3177. The determining projections on the boundary work also in the chamber where one cell output is available before both inputs. Averaging over signed permutations controls unrestricted errors for one common choice of the boundary. The argument forces the displayed threshold for general weights and squares. Equality with the actual price requires an additional upper bound and holds in the specified addition example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v5](#statement) | The geometric and approximation lower bounds for weighted Latin squares and the conditional exact square identities. |
| argument | [Price laws](#laws) | Geometric hypotheses and one-place height implication. |
| argument | [Determining indices](#flux) | Extensions of the projection integral to weighted support. |
| argument | [Single cell](#upper) | The exact lower bound and comparison with three sites. |
| argument | [Boundary tensor](#square) | Complementary vertex conditions and directional determination. |
| argument | [Arbitrary arrays](#errors) | Contraction and the size of unrestricted errors. |
| argument | [Fixed boundary](#powers) | Freezing a single target for the height test. |
| argument | [Fourier phase](#fourier) | Transfer through the addition table at infinity. |
| argument | [Limitations](#scope) | The role of sharpness for the single cell. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#axioms) | The single price assumptions. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#statement) | Valuation conventions. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#inverse) | The change to addition. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#axioms) | The compatible geometric assumptions. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#copy) | The shared-label price increment. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#flux) | The original projection bound. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#error) | The conditional expectation used here. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#power) | The fixed-target argument. |
| dependency | [Ope26af](../audits/literature/Ope26af/readme.md#price) | The precise one-place hypothesis used conditionally. |
| support | [Ope26o](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001) | Exact Fourier rectangle comparison. |
| support | [C931 v3](Yin_C_G0931_v3.md#transfer) | The earlier transfer for finite places. |
| support | [C931 v3](Yin_C_G0931_v3.md#statement) | The separate finite precision bound. |
| support | [C928 v29](Yin_C_G0928_v29.md#box) | The earlier boundary construction. |
| support | [Ope26af](../audits/literature/Ope26af/Yin_U001.md#ope26af-u001) | The height test under a stipulated homogeneous extension and the rational dyadic bound. |
| review | [R3174](../audits/reviews/Yin_R_G3174_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3177](../audits/reviews/Yin_R_G3177_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-latin-square-sweeps)
