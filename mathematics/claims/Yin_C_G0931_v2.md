---
author: Yin
---

# Precision of approximation on weighted Fourier rectangles

<a id="origin"></a>
## Local errors in the diagonal operators of the Fourier test

I developed this test on 1 January 2027 UTC for Sheng Yin after the request to study [the new arithmetic tensor curve papers](../audits/literature/Ope26ae/readme.md#version), under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much precision can actually be gained from [the four-corner Fourier placement](../strategies/Yin_S_G0018.md#target-and-mechanism) if the approximants may depend on the place.
The earlier [grid calculation](Yin_C_G0931_v1.md#statement) compares prices without taking this supremum.
The [matrix and common diagonal investigation](Yin_C_G0928_v29.md#box) by a strategy delegate suggested amplifying errors on a box with a boundary of small height and truncating inverses at a typical elementary divisor.
I use straight crossing wires in such a box, with one family of wires carrying a subset of a group.
This permits removal of a single inverse Fourier matrix at a finite place dividing the group order.
I give all the arguments here for crossings.
The proof also adapts the exact swap and supporting functional argument of [Ope26o](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001).

<a id="statement"></a>
## A loss of half the logarithm of the order

Use natural logarithms.
Let \(N\ge2\), let \(F\) be a number field containing a primitive \(N\)-th root \(\zeta\), and set
\[
  U=(\zeta^{xy})_{x,y\in\mathbb Z/N\mathbb Z},\qquad
  M_{xy}=b_x\,\zeta^{xy}\,c_y,\qquad b_x,c_y\in F^\times .
\]
For a matrix \(D\) the four-legged tensor \(C_D\) acts by
\[
             e_x\otimes e_y\longmapsto D_{xy}\,e_x\otimes e_y .
\]
Take its two row legs at the left corners of a rectangle of height \(L>0\), its column legs at the right corners, and its horizontal width one.
Use \(T=C_M\).
For a place \(v\) of \(F\) take the usual absolute values extending those on \(\mathbb Q\), \(n_v=[F_v:\mathbb Q_{v|\mathbb Q}]/[F:\mathbb Q]\), and set
\[
    \ell_v(Z)=\log\|Z\|_v,\qquad h(Z)=\sum_v n_v\ell_v(Z)\quad (Z\ne0).
\]
Here the entry norm is Euclidean at infinity and maximum at finite places.
Write \(\ell_v(0)=-\infty\).
The entry norms of \(D\) and \(C_D\) coincide.
We use the [product formula and field normalization](Yin_C_G0904_v313.md#places).
Use any one price \(H\) satisfying the [hypotheses below](#axioms).
In particular all uses of the arithmetic comparison are conditional on that hypothesis.

Take a finite set \(V\) of places, \(a_v>0\) for \(v\in V\), and \(\delta>0\).
Suppose for arbitrarily large common integers \(k\) there are matrices \(D_{v,k}\) over \(F\) of size \(N^k\) satisfying
\[
 \begin{split}
        H(C_{D_{v,k}})&\le k(H(T)-\delta),\\
        \ell_v(T^{\otimes k}-C_{D_{v,k}})&\le k(\ell_v(T)-a_v).
 \end{split}                                                           \tag{1}
\]
The column and row labels in the power are words.
There are no restrictions on the entries of the approximating matrices at other places.
Write \(\chi_v=1\) at infinity and zero otherwise.
Then
\[
 \boxed{\quad a_v\le A_v:=\ell_v(M)-\frac1N\log|\det M|_v
                          -\frac{\chi_v}{2}\log N,\qquad
        \sum_{v\in V} n_v a_v\le h(T)-\frac12\log N .\quad}              \tag{2}
\]
The individual bound also holds along separate unbounded sets of powers.
The \(A_v\) are nonnegative, vanish outside finitely many places and do not depend on \(L\).
For \(U\) itself they equal zero at infinity and \(-(\log|N|_v)/2\) at finite places.

Conversely, for any finite list of places with \(A_v>0\), any fixed \(0<a_v<A_v\) are attained in (1) at all sufficiently small fixed positive heights \(L\), with one \(\delta>0\) and all sufficiently large \(k\).
This also holds for every fixed \(L>0\) if none of the places is above a prime dividing \(N\).
The empty list has total zero.
In particular the supremum of the weighted sum over these placements, sets and discounts equals the right side of (2).
No assertion of attainment at the endpoints is made.

These bounds concern diagonal-operator approximants \(C_D\) at the four sites, allowing arbitrary matrices \(D\).
The one-place comparisons with crossing wires used in the proof allow unrestricted errors there.
The transfer to (2) uses the matched labels of the approximant.

<a id="axioms"></a>
## The assumptions on one price

Use a price over \(\overline{\mathbb Q}\) for based tensors with legs placed at points of the Euclidean plane.
Require the following properties in the units of [Ope26o, Theorem 2.1, pp. 6–7](../literature/pdf/Ope26o.pdf#page=6) multiplied by \(\log 2\).
They apply with arbitrarily many legs and sites.

* Group legs at a common site and allow arbitrary linear maps at each site without increase in price.
  Trivial legs can be inserted or deleted freely and legs can be permuted with their positions.
  The price is real on nonzero tensors, \(-\infty\) on zero, additive under tensor product and zero for any nonzero tensor on one site.
* For a finite set \(S\) of sites write \(w(S)\) for half the perimeter of its convex hull, using length for a segment.
  A common label of \(q\) values on \(S\) costs \(w(S)\log q\).
  The exponential of the price divided by \(w(S)>0\) is subadditive under ordinary sums on \(S\).
* For a fixed nonzero tensor the price is jointly convex, positively homogeneous and translation invariant in the positions.
  If two legs at \(A,A'\) match in a label of \(q\) values throughout the support, appending a copy at \(Z\) increases the price by at most
  \[
               \tfrac12(|Z-A|+|Z-A'|-|A-A'|)\log q .
  \]
  In particular one may copy this label anywhere on the segment at no extra price.

Require also the one-place height implication of [Ope26af, Paper I, Theorem 2.2, pp. 14–15](../audits/literature/Ope26af/readme.md#price).
For a **fixed** tensor \(B\ne0\) over \(F\) and a fixed placement, if for arbitrarily large \(j\) one has \(F\)-arrays \(B_j\) with
\[
 H(B_j)\le j(H(B)-\eta),\qquad
 \ell_v(B^{\otimes j}-B_j)\le j(\ell_v(B)-b)
\]
for fixed \(b,\eta>0\), then \(n_v b\le h(B)\).
This is assumed for unrestricted arrays with the required formats.
When working over a larger fixed number field, we assume the same implication there.
We use no identification between prices chosen in different papers.
The conclusions are implications of the listed properties for a single price.

We record two immediate bounds.
The movement of one leg of dimension \(q\) by distance \(D\) costs at most \(D\log q\) in either direction by a wire of dimension \(q\) and contraction at the original point.
Also for any matrix of size \(r\) by \(s\) at the rectangle,
\[
     H(C_D)\le \frac{L+\sqrt{1+L^2}}2(\log r+\log s).                     \tag{3}
\]
Indeed share the row label between its corners and the center, share the column label between its corners and the center, then evaluate the entries at the center.
Each triangle has half perimeter \((L+\sqrt{1+L^2})/2\), as in [C931 v1](Yin_C_G0931_v1.md#prices).

<a id="grid"></a>
## Exponentially accurate crossings

Fix two nonparallel unit vectors \(p,r\) in the plane.
Let \(q=N^k,\ G=(\mathbb Z/N\mathbb Z)^k\).
We use four sites in order \(p,r,-r,-p\), so that the first and fourth legs are opposite and the second and third legs are opposite.
The second input ranges over a nonempty \(Y\subseteq G\) of size \(l\) with \(\log l=\log q+o(k)\), and the first ranges over \(G\).
Consider the following operators \(B_0\) over \(F\), which may vary with \(k\).

* At infinity use a weighted swap \(e_x\otimes e_y\mapsto u_{xy}\, e_y\otimes e_x\), with all weights roots of unity.
* At a finite place use the permutation \(e_x\otimes e_y\mapsto e_y\otimes e_{x+y}\).

Both have price \(2(\log q+\log l)\).
Indeed the two opposite wires carry the two labels, and one can multiply by a nonzero weight or its inverse at their intersection for free by copying.
The permutation becomes a weighted swap by Fourier changes of basis on the first input and last output, since translations of \(G\) are simultaneously diagonal in its character basis.
Such changes are used for geometric price only.

Suppose along a subsequence there are tensors \(Z\) of this format with
\[
            \|B_0-Z\|_v\le e^{-\gamma k}\|B_0\|_v,\qquad \gamma>0 .
\]
Then
\[
             \liminf_{k\to\infty}\frac{H(Z)}{\log q}\ge4                 \tag{4}
\]
along this subsequence.
To prove it, suppose \(H(Z)\le H(B_0)-\delta_0 k\) for such a subsequence with \(\delta_0>0\).
The error \(E=B_0-Z\) has price at most \(H(B_0)+O(1)\), by subadditivity after exponentiation.
If the error is zero the alleged saving is already impossible.

Take an integer \(s\ge1\) and use \(s^2\) crossings in a square array.
Place their centers at \(2ip+2jr\), \(1\le i,j\le s\).
Connect outgoing legs to the coincident incoming legs of adjacent crossings, so inputs flow in the directions \(-p,-r\).
There are \(s\) straight wires of each kind with external ends at distance \(2s\) from each other.
At a finite place no further maps are needed.
At infinity we allow a signed permutation on each incoming leg of each crossing, applied in the same way to \(B_0,Z,E\).
This does not change any individual price.
Write \(B\) for the boundary tensor after contracting the copies of \(B_0\), and \(E_*\) for the contraction with \(E\) at every crossing.

At infinity each label travels along its own wire up to permutations, and each intersection contributes a weight of modulus one at all embeddings.
The total weight factors as a product of functions of the two incident wire labels at each intersection.
Such factors and their inverses can be evaluated there at no cost by copying.
At a finite place each \(y\) passes unchanged and each \(x\) is translated by the sum of the \(s\) labels on the crossing wires.
Fourier changes on just the external \(x\) legs turn this into straight wires with a product of character weights at the intersections.
Consequently
\[
               H(B)=s^2 H(B_0),\qquad h(B)=\frac{s}{2}\log(ql).          \tag{5}
\]
For the height, in the original bases there is exactly one nonzero entry for each input tuple, always a root of unity, including one for the permutation.
Each finite norm equals one.

At a finite place the maximum norm of \(E_*\) is at most \(\exp(-\gamma k s^2)\) by the ultrametric inequality, since every term uses \(s^2\) errors.
At infinity choose the signed permutations independently and uniformly on the two incoming legs at each crossing.
View each error as a matrix on its two input indices, with outputs reordered along their wires.
For the tensor product \(V\) of the two signed permutations at one crossing,
\[
           \mathbb E(V^*E^* E V)=\frac{\|E\|_v^2}{ql}\,I .
\]
Independent signs kill off-diagonal entries and the permutations average all diagonal entries.
Process the crossings in order of decreasing \(i+j\), starting with the identity operator on all the input wires.
At each step the new matrix acts on two wires and as the identity on the others.
Conditioning on the preceding choices, the last identity multiplies the expected squared Euclidean entry norm accumulated so far by \(\|E\|_v^2/(ql)\le e^{-2\gamma k}\).
Thus for some choice of signs and permutations,
\[
                 \|E_*\|_v\le e^{-\gamma k s^2}\|B\|_v .
\]
The estimate holds at the selected place, and the geometric and height calculations above hold for every choice.

Put \(Z_*=B-E_*\).
On expanding the \(s^2\) factors \(B_0=Z+E\), each term remaining contains at least one \(Z\).
Thus
\[
       H(Z_*)\le H(B)-\delta_0 k+O_s(1),\qquad
       H(E_*)\le H(B)+O_s(1).
\]
Here contractions occur at coincident sites, and the numbers of terms and the width of the entire array of sites depend only on \(s,p,r\).
If \(E_*=0\) we already have a contradiction for large \(k\).
Otherwise fix \(s\) so large that \(n_v\gamma s^2/2>s\log N\).
Take one sufficiently large \(k\) on the subsequence, keeping it fixed from now on.

In \(B^{\otimes j}\) retain all words in \(Z_*,E_*\) using \(Z_*\) at least \(j/2\) times.
The price of the sum is at most \(j(H(B)-\delta_0 k/2+O_s(1))\), since there are at most \(2^j\) terms.
The omitted words have relative norm in total at most \(\exp(j(-\gamma k s^2/2+O_s(1)))\), using \(\|Z_*\|_v\le2\|B\|_v\) and the triangle inequality.
Both bounds give fixed positive savings for this \(B\), and the weighted precision exceeds \(s k\log N\ge h(B)\) by (5) and the order of choices.
This contradicts the one-place height implication and proves (4).

<a id="inverse"></a>
## Paying for only one inverse transform

We first apply (1) with \(M=U\).
Write \(U_k=U^{\otimes k}\) and \(D=D_{v,k}\).
The operator \(C_{U_k}\) is conjugate on the second register to
\[
                         (x,y)\longmapsto(x,y+x)
\]
by the character basis.
More precisely let \(Q=U_k\) acting on columns.
If \(S_x e_y=e_{y+x}\), then \(Q S_x=\operatorname{diag}(\zeta^{x\cdot u})_{u\in G} Q\).
Thus the change is \(Q\) before the phase and \(Q^{-1}\) after it.
Equally, using \(Q^{-1}\) before and \(Q\) after with the phase negated in its first label realizes the same addition.
Use this second version on \(D\) with the same relabeling on both copies of the input label \(x\).
Follow the addition by an exact subtraction on the other register, \((u,v')\mapsto(u-v',v')\), and negate its first output.
The subtraction uses a second exact phase \(C_{U_k}\) by the same calculation with the registers interchanged.
On the exact input the composite is
\[
                           (x,y)\longmapsto (y,x+y),                    \tag{6}
\]
as in [Ope26o, Lemma 2.3, p. 8](../literature/pdf/Ope26o.pdf#page=8).
In particular all coordinate changes act separately on registers before, between or after the two phases.

At infinity \(Q/\sqrt q\) is unitary by character orthogonality.
The scalar factors in each conjugation cancel.
Turning (6) into the weighted swap by Fourier conjugation of the translations on the \(x\)-wire uses another such pair.
Therefore the Euclidean entry norm of the difference from the weighted swap is at most \(q e^{-k a_v}\), from (1), since \(C_{U_k}\) and the weighted swap both have norm \(q\).
All changes can use \(Q,Q^{-1}\) over \(F\) since the scalar normalizations cancel.
This gives the hypothesis of (4) with \(l=q\).

At a finite place put \(\lambda_v=-(\log|N|_v)/2\).
Suppose \(a_v>\lambda_v\), and fix \(0<\epsilon<a_v-\lambda_v\).
We can find a projection \(P_k\) on \(F^q\) integral at \(v\), of rank \(q(1-o(1))\), with
\[
                        \|Q^{-1}P_k\|_v\le e^{k(\lambda_v+\epsilon)}.
                                                                         \tag{7}
\]
Indeed diagonalize the single matrix \(U\) by row and column changes integral and invertible at \(v\), always using an entry of largest modulus as pivot.
Such elimination uses only elements of \(F\).
The mean logarithm of the moduli of the diagonal entries is \(-\lambda_v\), since \(U^2\) is \(N\) times a permutation matrix.
In the product diagonal bases retain entries of modulus at least \(e^{-k(\lambda_v+\epsilon)}\).
The excluded fraction is \(o(1)\), since the mean of \(k\) independent uniform draws of the single-entry logarithm has variance \(O(1/k)\).
Take \(P_k\) to be the coordinate projection in the output basis transported back.
The change matrices and their inverses have entries of modulus at most one, proving (7).

Precompose the entire comparison on the second input with \(P_k\).
On the ideal operator the result is (6) with this precomposition.
The error now has maximum norm at most
\(\exp(-k(a_v-\lambda_v-\epsilon))\), since (7) pays for the first inverse, the next \(Q\) has integral entries, and the entire exact subtraction followed by negation is a permutation.
No entry estimate for the factors of this latter permutation is needed.

Let \(l=\operatorname{rank}P_k\).
Choose \(l\) columns and \(l\) rows \(Y\) giving a unit minor of \(P_k\).
Such a minor exists since the projection is conjugate by an integral change with integral inverse to a coordinate projection.
On the second input inject \(F^l\) into the chosen columns using the inverse of this minor.
Restrict the first output in (6) to the rows \(Y\).
The coefficient at each \(y\in Y\) is then the prescribed coordinate of the input in \(F^l\), since the first output is exactly that register.
The last output is translated by this same \(y\).
This gives the permutation in (4) with the stated subset and leaves the error bound intact.
All maps at the external legs of the two-phase operator can be absorbed as local restrictions.
The two internal dimensions remain \(q\).

<a id="forces"></a>
## Passing from the crossing back to the phase

We detail the application of [Ope26o, Proposition 2.4, pp. 9–10](../literature/pdf/Ope26o.pdf#page=9), since here the dimension grows and the price comparison at the crossing uses (4).
We claim for either construction leading to (4) that
\[
           \liminf \frac{H(C_D;A,B,A',B')}{\log q}
                      \ \ge\ L+\sqrt{1+L^2}                            \tag{8}
\]
at the given rectangle.
In this section \(A,B\) denote the two upper corners and \(A',B'\) the two lower corners.

For a nonzero tensor, write \(h\) for its price as a function of its list of positions, divided by \(\log q\).
This is a continuous sublinear function.
Its supporting vectors \(g=(g_i)\) satisfy \(\sum g_i\cdot x_i\le h(x)\) for every placement.
They form a compact convex set whose support function is \(h\), by finite dimensional separation.
Indeed a supporting linear form at any given placement can be obtained by separating the epigraph from points strictly below it and passing to the boundary, with slopes bounded by the coordinate Lipschitz bounds.
Moving one leg bounds \(|g_i|\) by the logarithm of its dimension divided by \(\log q\), at most one for the phase and external legs here.
Also \(\sum g_i=0\) by translation.

For the output of a contraction, extend any supporting vector by zero at the internal sites.
It is the sum of supporting vectors of the two tensors with opposite internal components.
To see this, give the two ends of each contracting wire the same arbitrary position.
The sum of the two prices bounds the output price and is the support function of the image of the product of their compact convex sets under addition at the internal sites.
The extended vector belongs to that image by separation.
Linear maps on the external or internal legs may be absorbed into the incident tensors, and a supporting vector after separate restrictions is still valid for the original tensor before restriction.
In particular the argument applies also to the injection and selection on the smaller \(Y\) in the finite case.

Place the composite at \(p,r,-r,-p\).
By (4), a maximizing supporting vector there converges componentwise to \(p,r,-r,-p\).
Indeed each scalar product is at most one, and their sum tends to four.
Pass to a subsequence so that the lifted internal vectors converge as well.
The limiting vectors for the two phases then have the form
\[
             (p,r,-u,-v'),\qquad (u,v',-r,-p),\qquad u+v'=p+r.
\]
We give the disk constraint explicitly.
Grouping the two column legs of \(C_D\) at the same site gives a tensor of rank at most \(q\), by summing once for each row label.
A three-legged tensor of rank at most \(q\) is a restriction of a common label, so for any ordering of the three legs its normalized price is at most the semiperimeter of their triangle.
This last function is the support function of triples
\((a_i-a_{i-1})_{i\in\mathbb Z/3}\) with \(|a_i|\le1/2\), by maximizing each dot product with the corresponding directed edge.
All partial sums of any supporting triple therefore lie in a disk of radius \(1/2\).
Use the cyclic order starting with the input row leg and the output row leg of the first phase.
It puts \(0,p,p-u\) in such a disk in the limit.
The center is \(p/2\), so \(|u-p/2|\le1/2\).
Grouping the row legs of the second phase and starting with the output and input column legs puts \(0,-p,v'-p\) in a disk centered at \(-p/2\), so \(|v'-p/2|\le1/2\).
Their midpoint \((p+r)/2\) is on the boundary of the common disk for \(u,v'\), forcing both to equal that midpoint.

For any fixed \(R>0\), use the first lifted vector at the placement \(Rp,Rr,A',B'\).
The limiting lower bound there is
\(2R-(p+r)\cdot(A'+B')/2\).
From the original rectangle one can copy each matched label to its new input location and then erase its old input by summing that leg.
The price increase divided by \(\log q\) is at most
\[
     2R-\tfrac12\big(p\cdot(A+A')+r\cdot(B+B')
                      +|A-A'|+|B-B'|\big)+o(1)
\]
as \(R\to\infty\), uniformly in \(k\) by the copying rule.
Subtract and let \(R\to\infty\).
The lower bound back at the rectangle is
\[
      \tfrac12\big(|A-A'|+|B-B'|+p\cdot(A-B')+r\cdot(B-A')\big).
\]
Choose \(p,r\) along the two crossed diagonals, which are nonparallel since \(L>0\).
Starting on any subsequence realizing the lower limit proves (8).

For the exact phase the same proof uses the exact weighted swap, of normalized price four.
Together with (3) and additivity on powers, this gives
\[
             H(C_U)=(L+\sqrt{1+L^2})\log N=H(C_M),                       \tag{9}
\]
since the nonzero weights can be applied and removed on the input legs.
For approximants (8) contradicts the strict saving in (1).
This proves that at \(U\) no positive rate is possible at infinity and no rate above \(\lambda_v\) is possible at a finite place.

<a id="weights"></a>
## Removing the row and column weights at one place

Fix a place \(v\).
Let \(b(x)\) and \(c(y)\) denote the products of the corresponding weights on a word \(x,y\in G\).
Put
\[
       B_v=\frac1N\sum_x\log|b_x|_v,\qquad
       C_v=\frac1N\sum_y\log|c_y|_v ,
\]
where the displayed sums use single letters.
The matrix \(U\) squared is \(N\) times a permutation matrix, so
\[
 A_v=\ell_v(M)-\chi_v\log N-B_v-C_v+\lambda_v,\qquad
 \lambda_v=
 \begin{cases}
     0,&v\mid\infty,\\
     -\tfrac12\log|N|_v,&v\nmid\infty .
 \end{cases}                                                          \tag{10}
\]
At a finite place the logarithm of the maximum entry is the sum of the two maximal weight logarithms.
At infinity \(\ell_v(M)=\log\|b\|_2+\log\|c\|_2\) for the single-letter vectors.
The arithmetic-geometric mean inequality for the squared moduli proves \(A_v\ge0\) there, and nonnegativity at a finite place is immediate.

Suppose (1) holds at \(v\) with \(a_v>A_v\).
Take \(\epsilon>0\) with \(a_v>A_v+3\epsilon\).
Use the row words with \(\log|b(x)|_v\ge k(B_v-\epsilon)\) and the analogous column words for \(c\).
Each set has fraction tending to one by the variance calculation used for (7).
Restrict \(D_{v,k}\) to those rows and columns, and divide by their weights.
This acts on the legs of its diagonal operator by separate restrictions and scalings.
The target matrix on this subrectangle becomes the corresponding part of \(U_k\).
On dividing the absolute error by \(\|U_k\|_v=\exp(k\chi_v\log N)\), the bound in (1) now gives at most
\[
     \exp\big(k(\ell_v(M)-\chi_v\log N-a_v-B_v-C_v+2\epsilon)\big)
                   \le e^{-k(\lambda_v+\epsilon)}.                     \tag{11}
\]

Each of the two sets of words covers \(G\) by at most \(O(k)\) translates.
Indeed for any subset of density at least \(1/2\), independent uniform translates in number \(\lceil\log_2 q\rceil+1\) leave fewer than one point uncovered in expectation.
Refine each cover to a disjoint partition by assigning each word to its first covering translate.
Translations in the two coordinates of \(U_k\) introduce only separate root of unity factors in the rows and columns and one further scalar by bilinearity of \(x\cdot y\).
These factors are units at every place, with modulus one at infinity.

The \(O(k^2)\) translated submatrices after restriction to the partition, phase correction and zero extension give one full approximation of \(U_k\) by summation.
The respective diagonal operators are restrictions of \(C_{D_{v,k}}\).
The sum costs at most \(H(C_{D_{v,k}})+O_L(\log(k+1))\).
Its relative error is at most \(O(k^2)e^{-k(\lambda_v+\epsilon)}\) by (11).
This contradicts the just established unweighted bound with price saving \(\delta/2\).
Consequently \(a_v\le A_v\) as claimed.
The product formula applied to \(\det M\), the total weight one of the infinite places, and \(A_v=0\) outside finitely many places give
\[
       \sum_{v\in V} n_v a_v\le\sum_v n_v A_v=h(T)-\tfrac12\log N.
\]

<a id="sharp"></a>
## Attaining rates below the bounds

For \(v\) with \(\lambda_v=0\) take any \(0<a_v<A_v\) and \(0<2\epsilon<A_v-a_v\).
In the matrix of \(T^{\otimes k}\) retain all rows with \(\log|b(x)|_v>k(B_v+\epsilon)\) and all columns with \(\log|c(y)|_v>k(C_v+\epsilon)\), keeping their intersection only once.
The fractions of rows and columns selected are \(O(e^{-\eta k})\) for some \(\eta>0\).
Indeed if \(X\) is a centered single-letter weight logarithm then \(\log\mathbb E e^{sX}=O(s^2)\) near zero by Taylor expansion of a finite sum.
Use a small positive \(s\) for which this is less than \(s\epsilon/2\) and bound the count by summing the exponential over all words.
On the omitted entries the absolute value is at most \(\exp(k(B_v+C_v+2\epsilon))\).
Passing to Euclidean entry norm at infinity costs at most a factor \(q\), so the error bound in (1) follows from (10).
The retained matrix is a sum of two rectangular pieces, one with few rows and the other with few columns.
By (3), zero extension and the ordinary sum inequality their combined price saves a fixed positive multiple of \(k\) from (9).
Here and below empty pieces are simply omitted.

Now let \(v\) be finite with \(\lambda_v>0\) and \(0<a_v<A_v\).
Put \(b_v=N^{-1}\log|\det M|_v\).
Diagonalize \(M\) by integral changes with integral inverses at this place as for (7).
The diagonal logarithms have mean \(b_v\).
Retaining only the diagonal products at length \(k\) with log modulus greater than \(k(b_v+\epsilon)\), for \(\epsilon<A_v-a_v\) positive, gives a matrix of rank at most \(q e^{-\eta k}\) for some \(\eta>0\) on a tail, by the same exponential bound.
Reversing the changes leaves an error in the original matrix of norm at most \(\exp(k(b_v+\epsilon))\).
At height zero the price of its approximating matrix in diagonal-operator format is its log rank, since each pair of matched labels is grouped and duplicated coordinates can be removed or inserted for free.
Moving each of the four legs by \(L/2\) costs at most \(2L\log q\) in total.
Hence at every sufficiently small fixed \(L>0\) the resulting price is at most \(\log q-\eta k/2\).
This gives a strict saving by (9).

These constructions use separate \(F\)-matrices for a common sufficiently large \(k\).
Take the minimum of the finitely many positive discounts at a common allowed \(L\).
This proves all the attainability and supremum statements, including the case in which the sum is zero.

<a id="grids"></a>
## The coefficient loss on the two grids

Let \(Q_0\in\mathbb Z[X]\) be nonzero of degree less than \(N\) with no zeros on \(z^N=\varepsilon\), \(\varepsilon\in\{1,-1\}\).
Take the field to contain \(\zeta\) and \(\rho\) with \(\rho^N=\varepsilon\).
Use \(b_x=Q_0(\rho\zeta^x)\), \(c_y=\rho^y\) on representatives \(0\le y<N\).
The resulting \(M\) is the unnormalized evaluation matrix in [C931 v1, (1)](Yin_C_G0931_v1.md#argument).
Its height and feasible rates are unchanged by any common nonzero field scalar, by the product formula and rescaling each approximant at the same power.
In particular the dyadic normalizations there are allowed over a field containing the scalar.

For every embedding the grid is permuted, so orthogonality gives
\[
           \|M\|_v=N\|Q_0\|_2\qquad (v\mid\infty)
\]
where the norm on the right is the Euclidean coefficient norm.
Indeed the sum of squared grid values is \(N\|Q_0\|_2^2\), and every row has \(N\) entries of the same modulus.
The finite log norms are nonpositive.
Thus (2) gives
\[
       \sum_{v\in V} n_v a_v
        \le h(T)-\tfrac12\log N
        \le \tfrac12\log N+\log\|Q_0\|_2.                             \tag{12}
\]
The entire loss \((\log N)/2\) in the first inequality persists even if one optimizes over positive rectangle heights and uses different approximating matrices at every place.
For \(Q_0=1\) and dyadic \(N\), all the possible precision is over two, with supremal weighted sum \((\log N)/2\) over the allowed heights.

The result gives an obstruction on the actual one-copy placements in the splitting field, including both signs of the grid.
It rules out reaching the projective height through this class of power approximations even before asking for a distinction between the [padded and unpadded examples](Yin_C_G0931_v1.md#controls).
The argument uses no condition on the Mahler measure of the input.
It does not estimate a general four-legged approximant with unmatched labels, a map mixing the legs in the descent to a smaller field, or a test of another arithmetic functional.

## Assessment history

### Decision matched-rectangle-rates

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:56 |
| status | proved |
| reason | I accept (1) through (12) in the sense of the stated hypotheses and implications after R3165 and R3166. The amplified comparisons permit unrestricted errors at a crossing. The transport back to the rectangle uses matched indices. The elementary divisors pay for one inverse at the bad primes. Attainment is a supremum with the indicated order of choices. I do not identify different externally constructed prices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v2](#statement) | The sharp local and total bounds for weighted character tables with matched approximants. |
| argument | [Single price](#axioms) | The geometric assumptions and the one-place height implication. |
| argument | [Crossing wires](#grid) | The price of a sufficiently accurate boundary approximation. |
| argument | [One inverse](#inverse) | Truncated elementary divisors and a unit minor. |
| argument | [Rectangle price](#forces) | Supporting vectors and the two disk constraints. |
| argument | [Weight removal](#weights) | Translation covers and the product formula. |
| argument | [Sharpness](#sharp) | Explicit approximants with a common discount. |
| argument | [Two signed grids](#grids) | The coefficient bound in the splitting field. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Normalization and the product formula. |
| dependency | [Ope26af](../audits/literature/Ope26af/readme.md#price) | The precise one-place hypothesis used conditionally. |
| dependency | [C931 v1](Yin_C_G0931_v1.md#argument) | The signed evaluation matrices. |
| dependency | [C931 v1](Yin_C_G0931_v1.md#prices) | The shared-label construction at the center. |
| support | [Ope26o](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001) | Exact swap and supporting functional arguments adapted here. |
| support | [C928 v29](Yin_C_G0928_v29.md#box) | Use of a large boundary comparison. |
| support | [C931 v1](Yin_C_G0931_v1.md#controls) | Scope of the examples. |
| review | [R3165](../audits/reviews/Yin_R_G3165_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3166](../audits/reviews/Yin_R_G3166_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-matched-rectangle-rates)
