---
author: Yin
---

# Exact precision for rational multiplication on a signed cyclic grid

<a id="origin"></a>
## Preserving the four sites over the base field

On 1 January 2027 UTC I investigated [the new prescribed price test](../audits/literature/Ope26af/readme.md#price) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S18](../strategies/Yin_S_G0018.md#next-step) concerns the price, the bad primes and two equal-degree controls.
The [earlier Gaussian coordinates](Yin_C_G0931_v1.md#coordinates) change the output coordinates of an evaluation matrix before duplicating its labels.
Here a shift on a power basis acts on two already separate legs.
The resulting integral tensor has full rectangle price.
At a prime dividing the order, changing the basis separately in every cell of a large network would charge too much for the inverse Fourier transform.

I use the square construction with complementary conditions at vertices developed by a strategy delegate for [C931 v5](Yin_C_G0931_v5.md#square).
I give the required weighted version below.
Its new arithmetic step is to shift the arguments of the polynomial independently in the cells.
A single choice balances the logarithms of all boundary coefficients at all relevant places.
Only the boundary pays for the change of basis.
The [matrix formula of C928 v29](Yin_C_G0928_v29.md#statement) then provides rational approximants reaching every smaller positive rate at sufficiently small rectangle height.

<a id="statement"></a>
## The rational tensor and its local rates

Take \(N\ge2,\ \epsilon\in\{1,-1\}\) and \(0\ne Q\in\mathbb Z[z]\) of degree less than \(N\).
Suppose \(Q\) does not vanish at any \(t^N=\epsilon\).
Write
\[
  R=\left|\prod_{t^N=\epsilon}Q(t)\right|,\qquad
  c=\gcd\{\text{coefficients of }Q\}>0,\qquad
  C=\|Q\|_{\mathrm{coeff},2}.
\]
In the ring \(\mathbb Q[z]/(z^N-\epsilon)\) use the basis \(e_j=z^j,\ 0\le j<N\).
The four-legged tensor studied here has the integral action
\[
               T_Q(e_i\otimes e_j)=e_i\otimes Q(z)z^{i+j}.              \tag{1}
\]
Put the inputs at the upper corners and outputs at the lower corners of a rectangle of width one and height \(L>0\), in the order left, right in each row.
Take one price \(H\) under the [geometric and one-place hypotheses of C931 v2](Yin_C_G0931_v2.md#axioms), using the one-place implication on a fixed splitting field \(F\) containing a primitive \(N\)-th root \(\zeta\) and a number \(\rho\) with \(\rho^N=\epsilon\).
All price conclusions are conditional on these hypotheses.
In particular the one-place height implication is used on weighted boundary tensors over \(F\), including at the bad primes.
Use natural logarithms, the Euclidean entry norm at infinity and maximum entry norm at the finite places, with \(|p|_p=1/p\).

Put \(D=\sqrt{1+L^2}\).
Then \(H(T_Q)=(L+D)\log N\).
For a rational place \(v\), any fixed \(a,\delta>0\) and unbounded positive integers \(k\), suppose that arbitrary rational arrays \(Z_k\) at the four sites satisfy
\[
 H(Z_k)\le k(H(T_Q)-\delta),\qquad
 \|T_Q^{\otimes k}-Z_k\|_v\le \|T_Q\|_v^k e^{-ak}.                       \tag{2}
\]
Then \(a\le A_v\) where
\[
 \boxed{\quad A_\infty=\log C-\frac1N\log R,\qquad
          A_p=\left(\frac{\operatorname{ord}_p R}{N}
                      -\operatorname{ord}_p c\right)\log p .\quad}     \tag{3}
\]
Here \(R\) is a positive integer.
The bounds are nonnegative.
There is no extra term at primes dividing \(N\).

For every finite list with \(0<a_v<A_v\), (2) holds at each sufficiently small fixed \(L>0\) with one positive discount and rational arrays for all sufficiently large common powers, chosen separately at each place.
If the list includes no finite prime dividing \(N\), this holds at every fixed \(L>0\).
Thus the suprema over finite lists of places, positive heights and discounts, allowing the empty list, are
\[
 \begin{aligned}
 \sup\sum_v a_v &=\log(C/c)=h(T_Q)-\log N,\\
 \sup\sum_{p\ \mathrm{finite}} a_p &= N^{-1}\log R-\log c .
 \end{aligned}                                                         \tag{4}
\]
Here the second line uses only finite places.
The same reasoning permits any subset of places, summing the corresponding \(A_v\).
These are suprema, with no assertion of attainment at the endpoints.

For the two [equal-degree controls \(A,B\) of C931 v1](Yin_C_G0931_v1.md#controls), the difference of the first suprema is
\[
        \frac12\log\frac{54K+4}{42K-4}\ \longrightarrow\
                                   \frac12\log(9/7).                   \tag{5}
\]
This holds on both signs of every dyadic grid with \(N>\deg A\).
Their individual infinite-place suprema also differ for every such grid for all sufficiently large \(K\).
The difference in (5) measures the coefficients.
The finite sum in (4) retains the full resultant question.

<a id="coordinates"></a>
## A controlled addition and its character coordinates

Let \(S\) send \(e_j\) to \(e_{j+1\bmod N}\).
Conjugating multiplication by \(z\) on the power basis by \(e_j\mapsto\rho^j e_j\) gives \(\rho S\), including the wrap since \(\rho^N=\epsilon\).
Conjugate (1) on its second register this way and remove the resulting factor \(\rho^i\) at the first input.
This gives the operator
\[
       P(e_i\otimes e_j)=e_i\otimes Q(\rho S)e_{i+j\bmod N}.
\]
The changes are separate, invertible and isometric at all places.
In particular the same changes apply to arbitrary errors.
The character matrix \(U=(\zeta^{ij})\) satisfies \(USU^{-1}=\operatorname{diag}(\zeta^t)\).
Thus \(R\) is the absolute determinant of multiplication by \(Q\) on the original integral basis.
Conjugation on just the second register gives the diagonal operator of [C931 v2](Yin_C_G0931_v2.md#forces) with matrix \((\zeta^{it} b_t)_{i,t}\), where \(b_t=Q(\rho\zeta^t)\).
This proves the exact price since all \(b_t\) are nonzero.
Conjugating on both registers by \(U\) gives the weighted permutation
\[
                  (r,t)\longmapsto (r-t,t)
                  \quad\text{with coefficient }b_t.                   \tag{6}
\]
Indeed multiplying the first register by \(\zeta^{it}\) before its character transform sends frequency \(r\) to \(r-t\) in this convention.

Let \(u\) be a place of \(F\), \(\chi_u=1\) at infinity and zero otherwise, and \(n_u=[F_u:\mathbb Q_{u|\mathbb Q}]/[F:\mathbb Q]\).
Put \(\ell_u(X)=\log\|X\|_u\) and \(h(X)=\sum n_u\ell_u(X)\).
We use the [product formula and extension conventions](Yin_C_G0928_v29.md#norms).
At every place above a rational \(v\) write
\[
          \mu_u=\frac1N\sum_t\log |b_t|_u=\frac1N\log |R|_v .
\]
Each of the \(N^2\) output columns of (1) consists, off the forced zeros, of the coefficients of \(Q\) up to signs and permutation.
Consequently
\[
   \ell_\infty(T_Q)=\log N+\log C,\qquad
   \ell_p(T_Q)=\log|c|_p,\qquad
   A_v=\ell_u(P)-\chi_u\log N-\mu_u .                                  \tag{7}
\]
For \(A_p\ge0\), note that \(c^N\) divides \(R\).
For \(A_\infty\ge0\), character orthogonality gives \(N^{-1}\sum |b_t|^2=C^2\), and we use the arithmetic-geometric mean inequality.

<a id="square"></a>
## The square and the determining sets of the boundary

Use \(q=N^k,\ G=(\mathbb Z/N\mathbb Z)^k\) and \(P_k=P^{\otimes k}\).
Tile an \(s\) by \(s\) square array of width-one, height-\(L\) rectangles, with
\(m=s^2\) cells, \((s+1)^2\) vertices and \(d=(s+1)^2-m=2s+1\).
Number the corners of a cell top left, top right, bottom left, bottom right by \(1,2,3,4\).
Place \(P_k\) in each cell.
At each vertex put the local permutation with inputs at ports \(3,4\) and outputs at \(1,2\),
\[
                         (u,w)\longmapsto(-u-w,-w).
\]
Connect port \(j\) to the cell with corner \(j\) there, if present.
The unconnected ports are external.
There are \(d\) external legs of each type, since exactly \(m\) ports of each type are connected.
In vertical order the array is a circuit on \(2d\) registers of dimension \(q\), with inputs of types \(3,4\) at the boundary.
At each vertex or cell two arriving registers are replaced by two outgoing ones.
A register already at an external output can be held fixed while the rest are processed.
All checks at the vertices cost zero.

We allow two modifications of the cells.
Both use only translations and multiplications by characters on individual registers.
In the physical basis of \(P_k\) first allow arbitrary such input operations, one on each input.
These operations become translations and character multiplications also in the character basis, by direct Fourier conjugation.
As a second modification choose \(h\in G\) for the cell.
In character coordinates immediately before (6) translate its second input by \(h\).
After (6) translate its first output by \(h\) and its second output by \(-h\).
This does not change the permutation in (6).
It replaces the coefficient by
\[
                        \prod_{\nu=1}^k b_{t_\nu+h_\nu},              \tag{8}
\]
where \(t\) is the second input after the first modification.
In the physical basis these compensating translations are character multiplications, so also integral isometries at every finite place.
The two modifications are made identically on the approximant and its error whenever we compare with \(P_k\).

Write \(B\) for the exact physical boundary matrix.
Conjugate every register by \(U^{\otimes k}\).
The internal changes cancel, leaving only conjugations on the boundary of \(B\), giving a matrix \(\widehat B\).
The vertex operation in the new coordinates sends \((u,w)\) to \((-u,u-w)\), since the inverse transpose acts on characters.
The cells now have support (6) with input translations from the first modification, and all their weights are nonzero.
Thus \(\widehat B\) has exactly \(q^{2d}\) nonzero entries, one in each row and column.
Each is a product of the \(m\) weights (8) and a root of unity.
The permutation of the boundary indices and all the arguments \(t\) before the \(h\) shifts are independent of these shifts.

We claim that for every such choice,
\[
           H(B)=H(\widehat B)=m(L+D)\log q.                            \tag{9}
\]
The contraction gives the upper bound.
For the reverse use the projection integral of [C928 v29, (10)](Yin_C_G0928_v29.md#flux), derived there from [the label copying bound](Yin_C_G0928_v29.md#copy) and the geometry of [Ope26j, Lemma 7.1](../literature/pdf/Ope26j.pdf#page=22).
In that proof the nonzero signs can be replaced by arbitrary nonzero coefficients.
At a site knowing the entire tuple one inserts the coefficient by multiplying its basis vector by that scalar, and cancels it by the reciprocal.
All other steps, including the copying bound, depend only on the support and geometry.
The planar measure in that formula integrates the support function to the half perimeter, with a segment assigned its length as in [C928 v29](Yin_C_G0928_v29.md#axioms).

For a generic unit direction \(g=(\xi,\eta)\), select two cell inputs \(J\) and use the complementary pair \(I\) as vertex inputs.
The choices for \(\widehat B\) are
\[
 \begin{array}{c|c|c}
 \text{condition}& J & I\\ \hline
 \eta>0,\ -\xi<L\eta & 12&34\\
 \eta<0,\ -\xi<-L\eta&34&12\\
 -\xi>L|\eta|&13&24 .
 \end{array}
\]
In each case the indicated vertex inputs determine its other two labels by the transformed vertex rule.
Each cell output uses only inputs that have strictly larger projection on \(g\).
For \(12\), output \(4\) uses only \(2\) and output \(3\) uses both \(1,2\), by (6).
For \(34\), output \(2\) uses only \(4\) and output \(1\) uses both \(3,4\).
For \(13\), both outputs on the right can use the two higher inputs on the left.
Input translations do not affect these dependencies.
Therefore processing vertices in decreasing projection order shows that the external ports of types \(I\) determine the full boundary tuple.
They have exactly \(q^{2d}\) possible assignments, so projection onto them is bijective.

Let \(X_j\) be the corner offsets from a cell center, with positive vertical axis pointing up.
For this direction the sum of determining external projections is twice the sum of all vertex projections minus twice the sum of all cell center projections minus
\(m\sum_{j\in I} g\cdot X_j\).
This subtracts exactly the connected ports of types \(I\).
The first two sums integrate to zero by symmetry.
The remaining term equals \(m\sum_{j\in J}g\cdot X_j=m\max\{L\eta,-L\eta,-\xi\}\).
The triangle with vertices \((0,L),(0,-L),(-1,0)\) has half perimeter \(L+D\).
Multiplication by \(\log q\) in the projection integral proves (9).

<a id="balance"></a>
## Simultaneous bounds on the boundary height

Fix \(\tau>0\).
For all sufficiently large \(s\) we can choose the second modifications so that every nonzero entry \(b\) of \(\widehat B\) satisfies simultaneously
\[
             \big|\log |b|_u-km\mu_u\big|\le km\tau                    \tag{10}
\]
at all places of \(F\).
In fact the success probability tends to one as \(s\) increases, uniformly in \(k\ge1\) and in the first modifications.
Outside a fixed finite set \(\mathcal S\) consisting of the infinite places, places over primes dividing \(N\) and places at which some \(b_t\) is a nonunit, both sides inside the absolute value are zero.

Indeed condition on the first modifications and choose the \(h\)'s independently and uniformly in each cell.
For any one of the \(q^{2d}\) boundary inputs, the arguments before these shifts are fixed.
The log modulus of its coefficient at \(u\) is the sum of \(km\) independent draws from the uniform list \((\log|b_t|_u)_t\).
For a centered draw \(X\) the finite list gives \(\log\mathbb E e^{rX}=O(r^2)\) as \(r\to0\) by Taylor expansion.
Taking a small positive \(r\) and bounding the exponential moment on either tail, using both signs of \(X\), bounds the failure probability for this input by \(2e^{-\gamma km}\) for some \(\gamma>0\) uniform on \(\mathcal S\).
The total failure probability is at most \(2|\mathcal S|\exp(2dk\log N-\gamma km)\), proving the claim.

The change back to the physical basis costs only on the external registers.
At infinity normalized Fourier transforms are unitary and their scalar factors cancel.
At a finite place a forward transform has maximum entry norm at most one and an inverse at most \(|N|_u^{-k}\).
There are \(2d\) input and \(2d\) output registers.
The reverse change has the same bounds, so (10) gives
\[
 \big|\ell_u(B)-km\mu_u-\chi_u d\log q\big|
           \le km\tau+2dk\,|\log|N|_u|\,(1-\chi_u).                   \tag{11}
\]
Outside \(\mathcal S\) we have equality to zero for the expression inside the absolute value.
As \(\sum_u n_u\mu_u=0\) and
\(\sum_{u\ \mathrm{finite}}n_u|\log|N|_u|=\log N\), we obtain
\[
              h(B)\le km\tau\sum_{u\in\mathcal S} n_u+3dk\log N .      \tag{12}
\]
The sum of the place weights in this formula is fixed with the original input.
In particular the bound divided by \(km\) can be made arbitrarily small without varying the number field.

<a id="error"></a>
## The precision bound

Suppose (2) holds at \(v\) with \(a>A_v\).
Fix a place \(u\) above \(v\) and set \(\eta=a-A_v>0\).
Use the change of (1) to the physical basis of \(P\) and write \(P_k=Z+E\) with \(Z\) the changed approximant.
By (7),
\[
  \|E\|_u\le q^{\chi_u}e^{k(\mu_u-\eta)},\qquad
  H(Z)\le H(P_k)-k\delta,\qquad H(E)\le H(P_k)+O_L(1).                 \tag{13}
\]
The last bound is ordinary subadditivity after exponentiation.
Use the same modifications as for \(P_k\) and let \(E_*\) be the physical boundary with an error at every cell.
At a finite place all vertex and individual register maps have maximum entry norm at most one.
The ultrametric inequality gives \(\|E_*\|_u\le e^{km(\mu_u-\eta)}\).

At infinity choose the first input operations independently and uniformly from translations followed by character multiplications on each register.
Choose the second modifications independently as above.
Given all second modifications, the matrix at each cell for the all-error circuit is \(W V_0\) where \(W\) has norm \(\|E\|_u\) and \(V_0\) is the independent product of the two random first operations.
Indeed the second modifications are unitary and can be included in \(W\).
Averaging characters kills the off-diagonal entries and translations average the diagonal, so
\[
           \mathbb E(V_0^*W^*WV_0)=q^{-2}\|E\|_u^2 I .
\]
In vertical order start with the identity on the boundary inputs.
The vertices preserve Euclidean norm.
At each cell, conditioning on the previous choices, the expected squared norm accumulated so far is multiplied by \(q^{-2}\|E\|_u^2\).
This follows from the displayed identity tensored with identities on the other registers.
It gives
\[
         \mathbb E\|E_*\|_u^2\le q^{2d} e^{2km(\mu_u-\eta)} .
\]
Consequently for every sufficiently large \(s\) there is one choice satisfying (10) at all places and also
\[
                \|E_*\|_u\le 2q^{\chi_u d}e^{km(\mu_u-\eta)}.          \tag{14}
\]
The failure probability for this last bound is at most \(1/4\) by the second moment and is zero at a finite place.
The conditional bound for (10) gives an unconditional failure probability below \(1/4\) for large \(s\).
No independence between the two success events is required.

Choose \(\tau<\eta/8\) so small that \(\tau\sum_{w\in\mathcal S} n_w<n_u\eta/16\), where on the right \(u\) is the selected place.
Then choose \(s\) large enough for the choices above and
\[
            2d\log N<m\eta/8,\qquad 3d\log N<n_u m\eta/16 .
\]
Equations (11), (12) and (14) imply on the tail of the given powers
\[
     \|E_*\|_u\le e^{-km\eta/2}\|B\|_u,\qquad
     h(B)<n_u km\eta/8.                                                \tag{15}
\]
By expanding in \(Z,E\), each term in \(B-E_*\) uses a discounted cell.
All \(m\) cells are at fixed sites with (13) and all vertices are local.
Thus (9) gives
\[
 H(B-E_*)\le H(B)-k\delta+O_{s,L}(1),\qquad
 H(E_*)\le H(B)+O_{s,L}(1).
\]
If \(E_*=0\), the first bound is impossible for large \(k\).
Otherwise fix one sufficiently large available \(k\), together with \(B\) and all modifications.
In \(B^{\otimes j}\) retain words with at least \(j/2\) uses of \(B-E_*\) in the expansion using \(B-E_*,E_*\).
Their sum has price at most \(j(H(B)-k\delta/2+O_{s,L}(1))\).
Since \(\|B-E_*\|_u\le2\|B\|_u\), the discarded sum has relative error at most
\(\exp(j(-km\eta/4+\log4))\).
All constants from summation are independent of \(k\) in these exponents.
For sufficiently large fixed \(k\) the discount is positive and the weighted precision exceeds \(h(B)\) by (15).
This contradicts the one-place implication on this fixed \(F\)-tensor.
It proves (3) including primes dividing \(N\).
The proof of the upper bound also covers \(F\)-approximants at any one place \(u\) of the stated splitting field.

<a id="attain"></a>
## Reaching all smaller rates over the rationals

First collapse the two left legs to their midpoint and the two right legs to theirs.
The matrix of the tensor between the two sites has disjoint row positions for the left labels \((i,i)\).
For a fixed \(i\) its right vector consists of the columns of \(M_Q S_\epsilon^i\), where \(M_Q\) is multiplication by \(Q\) and \(S_\epsilon\) multiplication by \(z\) in (1).
These are the signed cyclic translates of the vector \(M_Q e_i\).
In fact the first column equals \(M_Q e_i\), and column \(j\) is \(S_\epsilon^j M_Q e_i\).
Thus up to zero padding and transposition the matrix is \(M_Q\) followed by the common map
\[
                        x\longmapsto(S_\epsilon^j x)_{0\le j<N}.
\]
It has rank \(N\) and its nonzero singular values at infinity are those of \(M_Q\) multiplied by \(\sqrt N\).
At a finite prime integral row operations with integral inverses reduce the common map to an identity and zeros by subtracting the appropriate transforms of the first component.
Consequently its nonzero elementary divisors are those of \(M_Q\) at every prime.
The mean log modulus for \(M_Q\) equals \(N^{-1}\log|R|_v\).
Applying the [two-site formula of C928 v29, (2)–(3)](Yin_C_G0928_v29.md#statement) with rank \(N\) and distance one to this rational matrix gives exactly (3) as the limiting thresholds, since at infinity the mean log singular value of the collapsed matrix includes \(\tfrac12\log N\).

For a finite list of strictly smaller positive rates the matrix argument supplies rational approximants of log rank at most \(k(\log N-\delta_0)\), with a single \(\delta_0>0\) and all sufficiently large \(k\).
Reshaping them on the rectangle does not change any entry norm.
Moving all four legs out again costs at most \(2Lk\log N\) by [the individual movement bound](Yin_C_G0931_v2.md#axioms).
Taking \(2L\log N<\delta_0/2\) gives (2) with a positive common discount.

<a id="fixed"></a>
## Fixed positive rectangle heights away from the order

We next keep \(L>0\) arbitrary and use \(u\mid v\) at infinity or above \(p\nmid N\).
In the character coordinates on just the second register the target is \(C_{( \zeta^{it} b_t)}\).
At infinity the normalized changes are unitary with cancelling scalars, and at \(p\nmid N\) the changes and their inverses are integral.
The previous twisting by powers of \(\rho\) is isometric in both cases.
These statements also apply to differences of arbitrary arrays.

Take \(0<a_v<a'_v<A_v\).
Use the [retained columns of C931 v2](Yin_C_G0931_v2.md#sharp) at \(u\), or directly retain only the words in the second label with log weight greater than \(k(\mu_u+\varepsilon)\), where \(0<\varepsilon<A_v-a'_v\).
There are at most \(q e^{-\gamma k}\) retained words for some \(\gamma>0\), by the same upper tail estimate as in (10).
The omitted part has norm at most \(q^{\chi_u}e^{k(\mu_u+\varepsilon)}\), which gives the required relative rate \(a'_v\) by (7).
In the original coordinates the retained array is obtained by acting on the two shared labels of sizes \(q\) and at most \(q e^{-\gamma k}\) on the two respective triangles through the center, evaluating the entries there and applying the coordinate changes at the external legs.
This realization uses five sites including the center.
Each triangle has half perimeter \((L+D)/2\).
By [C931 v2, (3)](Yin_C_G0931_v2.md#axioms) the cost saves at least \(k\gamma(L+D)/2\) from \(kH(T_Q)\).

We justify rational approximation with this cost up to a bounded additive term.
The entries of all five maps are in the fixed completion \(F_u\).
Choose a basis \(e_1=1,e_2,\ldots,e_t\) of \(F_u\) over \(\mathbb Q_v\) and the coordinate functional \(\pi\) at \(e_1\).
It fixes \(\mathbb Q_v\) and is bounded.
For instance on the compact set of coefficient tuples of maximum norm one the modulus of \(\sum e_j x_j\) has a positive minimum by independence.
Compactness at a finite prime follows by successively taking subsequences constant modulo every fixed power of the prime in the unit ball.
This proves the bound after scaling by a largest coefficient.
Applied entrywise, \(\pi\) increases either of the required entry norms by at most its fixed bound.

Expand the five maps in this basis.
All shared-label tensors are rational.
Applying \(\pi\) to the output therefore gives a sum of at most \(t^5\) realizations over \(\mathbb Q_v\) with the same two label sizes, multiplying each by the first coordinate of the product of its five basis elements.
No bound on the individual entries in this decomposition is necessary.
For each fixed \(k\), approximate the five maps and these coefficients in each summand by rational ones.
Multilinearity and density allow the additional error to be less than \(\|T_Q\|_v^k e^{-k a'_v}\).
These choices give actual rational arrays within the required error at rate \(a_v\) on a tail, since the original target is rational and the bound on \(\pi\) is fixed.
Their sum costs only \(O_{F,L}(1)\) more than the maximum summand price.
Taking the minimum of the surviving discounts for a finite list proves the fixed-height assertion.

<a id="controls"></a>
## The coefficient and resultant contributions on the controls

The formula \(h(T_Q)=\log N+\log(C/c)\) follows from (7).
Only finitely many of the \(A_p\) can be positive.
Summing (3) and using the lower constructions proves both suprema in (4), including zero.
For an individual place of zero bound we take the supremum to be zero by allowing that place to be omitted.

Now use exactly [C931 v1, (5)–(6)](Yin_C_G0931_v1.md#controls).
The polynomials are
\[
  A=Q_{9K,\ell},\qquad B=Q_{K,\ell}\Phi_{15}(z^{K\ell}),\qquad
  Q_{h,\ell}=(1+z^{\ell+2}-2z^{\ell+1})
                  \sum_{j=0}^{h-1}z^{j\ell}-2z .
\]
They are monic, have the same degree, do not vanish on either dyadic grid and have squared coefficient norms \(54K+4,\ 42K-4\), respectively.
The first is a Salem minimum and the second has extra cyclotomic factors under [the stated Salem construction](Yin_C_G0147_v64.md#salem).
These facts give (5).

For the infinite-place distinction write \(R_A,R_B\) for the corresponding positive integral resultants.
One has
\[
                       R_A\le 8^N .                                   \tag{16}
\]
Indeed
\[
 (1-z^\ell)Q_{h,\ell}
   =1-2z+z^{\ell+2}-z^{h\ell}
               -z^{(h+1)\ell+2}+2z^{(h+1)\ell+1}.
\]
The right side has modulus at most eight on the circle.
The odd power \(\ell\) permutes each dyadic grid.
On the negative grid the product of \(|1-t^\ell|\) is two.
On the positive grid omit \(1\), use the product \(N\) from \((z^N-1)/(z-1)\) evaluated at one and then \(|A(1)|=2\).
This proves (16).

Reduce \((54K+4)/(42K-4)=u/w\) to lowest positive terms.
The common divisor divides \(42(54K+4)-54(42K-4)=384\), so \(u\) tends to infinity.
By (3) equality at the infinite place would imply
\[
                R_A/R_B=(u/w)^{N/2}
\]
and hence \(u^{N/2}\mid R_A\), since the dyadic \(N\) is even.
This contradicts (16) when \(u>64\).
The argument proves inequality of the infinite-place thresholds at every such grid, without a uniform lower bound on their difference.

The total precision separates the controls by the fixed limiting amount in (5) while both measures approach \(\log 2\).
The calculation also shows what the comparison alone can supply.
The gap between projective height and total precision is exactly \(\log N\) for every polynomial in the theorem.
The finite sum alone measures the normalized integer determinant after removing content.
A lower bound for this sum at a useful grid still needs arithmetic information on that determinant.
Neither the proof nor the separation of these controls implies a uniform lower bound on positive logarithmic Mahler measure.

## Assessment history

### Decision rational-signed-grid-precision

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:06 |
| status | proved |
| reason | I accept (1) through (16) with the explicit price assumptions after R3172 and R3173. In the sums each place is counted once. The compensated shifts leave the paths fixed in character coordinates. They allow all relevant places to be bounded for one boundary, while the actual errors use isometries inside the physical circuit. Only the outside legs pay for a bad prime. The two constructions of rational approximants justify the distinct statements about fixed height and small height. I retain the conditional scope of the price test, including the need for the same extension. The coefficient separation in (5) does not give a Mahler gap. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v6](#statement) | Exact local and total precision suprema for the integral tensor of multiplication on the signed grid, including all primes dividing the order. |
| argument | [Power basis and characters](#coordinates) | Physical and character actions on the two registers and their norm formulas. |
| argument | [Weighted square](#square) | The dual vertex maps, determining projections and exact boundary price. |
| argument | [Height of the boundary](#balance) | One choice of translations across all relevant places. |
| argument | [Physical errors](#error) | The simultaneous choice, discount and contradiction for a fixed boundary. |
| argument | [Small rectangle heights](#attain) | The collapsed matrix and rational lower constructions. |
| argument | [Fixed heights](#fixed) | Transfer through a completion and rational approximation over the base field. |
| argument | [Arithmetic consequences](#controls) | Separation and the remaining determinant estimate. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#axioms) | The assumed price and one-place comparison, movement cost and triangle estimate. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#forces) | The exact geometric price of the character table. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#sharp) | The retained-label construction at places away from the order. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#norms) | Absolute values, local degrees and product formula. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#statement) | The limiting thresholds and simultaneous matrix constructions. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#copy) | The price increment for readers of an exact common label. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#flux) | The determining projection estimate adapted to nonzero weights. |
| dependency | [C928 v29](Yin_C_G0928_v29.md#axioms) | Planar width normalization. |
| dependency | [C931 v1](Yin_C_G0931_v1.md#controls) | Exact control polynomials and their coefficient norms. |
| dependency | [C147 v64](Yin_C_G0147_v64.md#salem) | Hypotheses for the underlying Salem family. |
| dependency | [Ope26af](../audits/literature/Ope26af/readme.md#price) | The precise one-place hypothesis used conditionally. |
| support | [C931 v5](Yin_C_G0931_v5.md#square) | Origin of the square and complementary vertex construction. |
| support | [C931 v1](Yin_C_G0931_v1.md#coordinates) | Scope of the earlier coordinate test. |
| support | [Ope26j](../literature/pdf/Ope26j.pdf#page=22) | Earlier method of determining projections. |
| support | [Ope26af](../audits/literature/Ope26af/Yin_U001.md#ope26af-u001) | The height test under a stipulated homogeneous extension and the rational dyadic bound. |
| review | [R3172](../audits/reviews/Yin_R_G3172_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3173](../audits/reviews/Yin_R_G3173_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-signed-grid-precision)
