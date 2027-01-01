---
author: Yin
---

# Arbitrary finite-place errors for a Fourier rectangle

<a id="origin"></a>
## Preserving precision during the transfer of a label

On 1 January 2027 UTC I investigated the [prescribed price comparison](../audits/literature/Ope26af/readme.md#price) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [four-corner test](../strategies/Yin_S_G0018.md#target-and-mechanism) uses a matrix twice indexed by each spatial label.
[The earlier precision bound](Yin_C_G0931_v2.md#statement) for powers requires the approximating tensor to have these same matches.
Here the finite-place argument lets the four indices of the approximant vary independently.
In particular it covers a replacement that mixes the index spaces at each site by arbitrary local linear maps.

I adapt [the copying construction of Ope26i, Proposition 5.2, pp. 23–24](../literature/pdf/Ope26i.pdf#page=23).
Its specialization by powers of a parameter uses nonnegativity on the matched support.
I extract a coefficient instead.
This controls the error at the finite place even on entries outside that support.
To account for the pair of wires left over from copying, I use four families of straight wires in the comparison with the swap.

<a id="statement"></a>
## Matrix threshold for unrestricted arrays at finite places

Use the [notation and fields](Yin_C_G0931_v2.md#statement) of C931 v2 and assume exactly [its price hypotheses](Yin_C_G0931_v2.md#axioms), including the one-place height implication for unrestricted arrays.
The results here are conditional on these hypotheses.
In particular \(F\) contains a primitive \(N\)-th root \(\zeta\), \(N\ge2\),
\[
 U_{xy}=\zeta^{xy},\qquad M_{xy}=b_x c_y U_{xy},\qquad
 b_x,c_y\in F^\times,\qquad T=C_M .
\]
The left legs at \(A,A'\) match in \(x\), and the right legs at \(B,B'\) match in \(y\).
The rectangle has height \(L>0\) and horizontal width one.
Thus for \(D=\sqrt{1+L^2}\) we have \(H(T)=(L+D)\log N\).
Take any finite place \(v\) with \(|p|_v=1/p\) above the rational prime \(p\).
Suppose for some \(a,\delta>0\) and unbounded positive integers \(k\) there are arbitrary four-legged \(F\)-arrays \(Z_k\) satisfying
\[
  H(Z_k)\le k(H(T)-\delta),\qquad
  \|T^{\otimes k}-Z_k\|_v\le \|T\|_v^k e^{-ak},                         \tag{1}
\]
where the norm is the maximum absolute entry.
Then
\[
   \boxed{\quad a\le A_v=\log\|M\|_v-\frac1N\log|\det M|_v .\quad}        \tag{2}
\]
In particular at the character table itself no positive rate is possible away from primes dividing \(N\).
At a prime dividing \(N\) the upper bound there is \(-(\log|N|_v)/2\).
The constants in (2) are sharp as suprema over positive \(L\) and \(\delta\) in the sense of the [attainability statement of v2](Yin_C_G0931_v2.md#sharp).

For simultaneous tests as in v2, one may now use arbitrary approximants at the finite places and the following broader class at infinity.
In a given power let \(q=N^k\).
Form one graph on the \(q\) row words by joining different \(x,x'\) when some entry with these two row labels in the approximant is nonzero.
Define the column graph in the same manner.
At an infinite place assume both graphs can be colored with \(\exp(o(k))\) colors.
Then
\[
                   \sum_{v\in V} n_v a_v\le h(T)-\tfrac12\log N         \tag{3}
\]
for the local degree weights \(n_v\), projective height \(h\) and selected finite list of places \(V\) of v2, using the Euclidean entry norm at infinity.
The coloring condition includes off-diagonal entries with a sublinear number of differing letters in each pair.
There is no restriction on the support at the finite places.

<a id="extra"></a>
## The crossing with additional straight wires

We first extend [C931 v2, (4)](Yin_C_G0931_v2.md#grid) at a finite place.
Write \(G=(\mathbb Z/N\mathbb Z)^k\).
Let \(Y\subseteq G\) satisfy \(\log|Y|=\log q+o(k)\).
Use the permutation tensor
\[
                      (x,y)\mapsto (y,x+y),\qquad x\in G,\quad y\in Y,
\]
at \(Rp,Rr,-Rr,-Rp\) with \(p,r\) nonparallel unit vectors and fixed \(R>0\).
Tensor it with two independent straight wires of dimension \(q\) on the segments \([A,A']\) and \([B,B']\) of length \(L\).
Call the product \(P\).
The new wires are separate factors even if their directions coincide.
For any \(F\)-arrays \(Z\) of this format with \(\|P-Z\|_v\le e^{-\gamma k}\) for some \(\gamma>0\), we have
\[
        \liminf \frac{H(Z)}{\log q}\ge 4R+2L .                          \tag{4}
\]

Here is the boundary calculation.
In a single copy each of the four wires has an input endpoint and an output endpoint.
The first two go from \(Rp\) to \(-Rp\) and \(Rr\) to \(-Rr\), and on the two new wires orient from top to bottom.
Let \(d_i\) be the corresponding input minus output displacement, \(1\le i\le4\), and let \(q_i\) be the sizes \(q,|Y|,q,q\) in this order.
The price of \(P\) is \(\sum_i|d_i|\log q_i\), by the character basis change on the first wire and copying to the crossing, as in v2.
Use \(s^4\) translates indexed by \(u\in\{1,\ldots,s\}^4\), translating by \(\sum_i u_i d_i\).
For \(u_i>1\) contract the \(i\)-th output at \(u\) with the \(i\)-th input at \(u-e_i\), at the identical site.
Possible further coincidences of sites simply group legs and allow those same contractions.
All connections run down in the sum of the four indices, so they give a circuit with no loops.

The external tensor \(P_s\) has \(s^3\) wires of each kind with ends \(s|d_i|\) apart.
At each first-family wire the total action translates its input by the sum of the crossing second-family labels.
Changing basis at its external ends only, we get a product of the straight wires times a product of characters at their crossings.
These changes of basis are available for the geometric price in characteristic zero.
The character at each crossing can be imposed and removed there with no extra price by copying on the two segments.
The action in the original bases is a permutation, hence
\[
       H(P_s)=s^4 H(P),\qquad h(P_s)=\tfrac12 s^3\sum_i\log q_i
                                          \le 2s^3\log q .             \tag{5}
\]
At a finite place its maximum norm is one.

If (4) failed, on a subsequence \(H(Z)\le H(P)-\delta_0 k\) for some \(\delta_0>0\).
Contract the errors \(P-Z\) at all \(s^4\) translates to give \(E_s\) of maximum norm at most \(\exp(-\gamma k s^4)\).
Every other term of the expansion of \(P_s\) has a \(Z\) saving \(\delta_0 k\) somewhere, and each error costs at most \(H(P)+O(1)\).
Therefore \(H(P_s-E_s)\le H(P)-\delta_0 k+(s^4-1)H(P)+O_s(1)\) and \(H(E_s)\le H(P_s)+O_s(1)\), with \(R,L\) fixed.
Choose \(s\) so large that \(n_v\gamma s^4/2>2s^3\log N\), then take one sufficiently large \(k\) and hold it fixed.
The sum of words in \((P_s-E_s)+E_s\) at power \(j\) with at least half the letters equal to \(P_s-E_s\) gives a saving at least \(j(\delta_0 k/2-O_s(1))\) from \(jH(P_s)\).
The error has norm at most \(\exp(-j\gamma k s^4/2)\).
This contradicts the one-place implication and (5), proving (4).

<a id="transfer"></a>
## A linear map on all entries

Suppose a tensor has legs at \(A,A'\) indexed by words with \(k\) letters from an alphabet of size \(N\).
We want to move the \(A\) leg to \(Z\), keeping the \(A'\) leg, and to produce a new \(q\)-wire on \(A,A'\).
Write \(w(A,A',Z)\) for the semiperimeter of the triangle, using the segment convention of v2.
There is an \(F\)-linear map \(\mathcal R\) on the full array such that

* on the subspace where the two labels match, \(\mathcal R\) gives exactly this move and the new wire,
* on every input the maximum entry norm at every finite place does not increase,
* at fixed sites and fixed \(N\) one has
\[
           H(\mathcal R X)\le H(X)+w(A,A',Z)\log q+o(k).               \tag{6}
\]

Here the placement of all other legs is fixed.
Divide the \(k\) letters into groups of size \(\lfloor\sqrt{k}\rfloor\) and a possible shorter last group.
In each group of size \(b\) identify its words with \(0,\ldots,Q-1\), where \(Q=N^b\).
For this group write \(h,h'\) for the original labels at \(A,A'\), \(u,u'\) for the new wire labels at these sites, and \(g\) for the new label at \(Z\).
Keep the original labels temporarily.
Impose on the new entries
\[
                  g=h+u'-u                                           \tag{7}
\]
as an ordinary integer equation.
The indicator of (7) is the coefficient of degree \(2(Q-1)\) in the product of the three monomials of degrees
\(Q-1-h+u,\ Q-1-u',\ g\), respectively.
Each is local to one site.
The product has degree at most \(4(Q-1)\), so interpolation at \(4Q-3\) distinct nonzero rational numbers gives the indicator as a sum of that many products of local functions.
This is implemented by adjoining a common label on \(A,A',Z\), then applying linear maps to the three sites, using the label to choose the evaluation point and including the interpolation factor at one site.
The price added over the groups is at most \(w(A,A',Z)(\log q+O(\sqrt k))\).

On the resulting support, for each group put
\[
                W=g^2-h^2+2hu-2h'u'=(g-h)^2+2(h-h')u'.              \tag{8}
\]
The left expression is a sum of three local integer weights.
Retain precisely the entries with \(\sum W=0\), the sum taken over all groups together.
To do this multiply local basis vectors by powers of a nonzero parameter using the local summands on the left.
The resulting Laurent polynomial has exponents of absolute value \(O(k N^{2\sqrt k})\).
Its constant coefficient is a linear combination of \(O(k N^{2\sqrt k})\) evaluations by ordinary polynomial interpolation after multiplication by a monomial.
The logarithm of this count is \(o(k)\).
The ordinary sum rule bounds the added price by \(o(k)\) on these fixed sites.
This extraction allows negative weights in (8).

Finally sum out the old \(h\) labels at \(A\).
Given any output index, (7) determines each \(h\) uniquely if it exists.
Every output entry is thus either one old entry or zero.
This proves the finite norm assertion irrespective of the denominators used during interpolation.
On matched inputs the sum of the weights is a sum of squares.
Its vanishing forces \(g=h=h'\) and \(u=u'\) in every group, with free common wire labels as claimed.
This proves (6).

<a id="positions"></a>
## Using the second phase at the required positions

Take first \(M=U\).
Suppose (1) holds with
\[
                       a>\lambda_v=-\tfrac12\log|N|_v.
\]
Use the coordinates
\[
 \begin{array}{ll}
 A=(-1/2,L/2),& B=(1/2,L/2),\\
 A'=(-1/2,-L/2),&B'=(1/2,-L/2)
 \end{array}
\]
and the two unit vectors \(p=(A-B')/D,\ r=(B-A')/D\).
In this use \(p\) denotes a direction.
Choose \(R>0\) large and hold it fixed.
Apply (6) to both pairs, moving \(A\) to \(Rp\) and \(B\) to \(Rr\).
The exact input becomes \(C_{U^{\otimes k}}\) at \(Rp,Rr,A',B'\) times the two straight wires of (4).
The transformed approximation has maximum norm error at most \(e^{-ak}\), and its price is at most
\[
        H(Z_k)+\big(w(A,A',Rp)+w(B,B',Rr)\big)\log q+o_R(k).            \tag{9}
\]
Here \(o_R(k)/k\to0\) for each fixed \(R\).

Use [the inverse transform and restriction of C931 v2, (6)–(7)](Yin_C_G0931_v2.md#inverse) on the moved legs, leaving the two auxiliary wires untouched.
For precision, take \(0<\epsilon<a-\lambda_v\).
Insert a projection \(P_k\) of rank \(q(1-o(1))\) on the second incoming register before its inverse transform.
The maximum norm of the inverse Fourier matrix times \(P_k\) is at most \(e^{k(\lambda_v+\epsilon)}\) by diagonalizing the one-letter matrix and retaining typical products of the elementary divisors.
The forward Fourier matrix is integral.
The next subtraction and negation are exactly a permutation matrix on the two registers, hence integral on arbitrary inputs even if obtained using nonintegral changes of basis.
Restriction on the second input and first output using a unit minor of \(P_k\) gives the subset \(Y\) and the permutation of (4) on the exact input.
For an arbitrary error array, the same maps increase the maximum norm by a factor at most \(e^{k(\lambda_v+\epsilon)}\).
This estimate uses only matrix multiplication at a finite place and the ultrametric inequality, so it remains valid on every slice of the error at the two new wire labels.
The resulting error has norm at most \(\exp(-k(a-\lambda_v-\epsilon))\).

The subtraction is implemented by a second exact phase in input and output order \(A',B',-Rr,-Rp\) with separate changes of basis.
The other changes are local and the contraction with the first phase occurs at the two coincident positions \(A',B'\).
To bound this second price put \(O=(0,-L)\).
The same construction as [the two triangles in v2](Yin_C_G0931_v2.md#axioms) gives the upper bound
\[
          \big(w(A',-Rr,O)+w(B',-Rp,O)\big)\log q .                     \tag{10}
\]
It is important that \(O\) can be chosen independently of the first phase.

The large-\(R\) expansions of the two costs in (9) and the two in (10), before multiplication by \(\log q\), are
\[
 \begin{aligned}
 w(A,A',Rp)+w(B,B',Rr)
     &=2R+L-\tfrac12\big(p\cdot(A+A')+r\cdot(B+B')\big)+o(1),\\
 w(A',-Rr,O)+w(B',-Rp,O)
     &=2R+\tfrac12\big(r\cdot A'+p\cdot B'+(p+r)\cdot O
                            +|A'-O|+|B'-O|\big)+o(1)\\
     &=2R+\tfrac12(p+r)\cdot(A'+B')+o(1).
 \end{aligned}
\]
Indeed \(A'-O=(D/2)p,\ B'-O=(D/2)r\).
The sum of the four costs is
\(4R+L-\tfrac12(p\cdot(A-B')+r\cdot(B-A'))+o(1)=4R+L-D+o(1)\).
Apply (4) at each fixed \(R\), first letting \(k\) tend to infinity along the given powers.
Then letting \(R\) tend to infinity yields
\[
                  \liminf \frac{H(Z_k)}{\log q}\ge L+D.
\]
This contradicts (1).

<a id="weights"></a>
## Nonconstant weights and support at infinity

For arbitrary nonzero weights, use [the translation cover of v2](Yin_C_G0931_v2.md#weights).
We spell out the change of scope.
On a set of row words of density tending to one divide by their row weights of modulus at least \(e^{k(B_v-\epsilon)}\), where \(B_v=N^{-1}\sum\log|b_x|_v\).
Use the analogous column words with mean \(C_v=N^{-1}\sum\log|c_y|_v\).
Restrict both the input and output legs to these sets.
Apply the inverse weights only on the two input legs.
This takes the target to a subrectangle of the unweighted phase and multiplies the maximum error norm by at most \(e^{-k(B_v+C_v-2\epsilon)}\).
The bound holds on every entry with surviving input and output labels, even if they differ.

Translate the two sets to cover \(G\) and refine into disjoint partitions using \(O(k)\) parts each as in v2.
Correct the phases on the input legs, translate both copies of each index and retain the blocks with both copies in the same part of their respective partitions.
Sum these restricted tensors after zero extension.
The ideal sum is exactly the full unweighted phase.
An unmatched entry outside the retained blocks of the approximant has zero target entry.
The maximum error thus still obeys the preceding bound, and the total price exceeds \(H(Z_k)\) by at most \(O_L(\log(k+1))\).
Since \(N^{-1}\log|\det M|_v=B_v+C_v-\lambda_v\), violation of (2) would give a rate strictly greater than \(\lambda_v\) for the unweighted phase for sufficiently small \(\epsilon>0\).
The strict price saving survives.
This proves (2).

At an infinite place, keep only entries for which the two row labels have the same color and the two column labels have the same color in the two proper colorings.
All other entries of the target are zero.
The retained tensor is a diagonal operator by the definition of the graphs.
It is a sum of at most \(\exp(o(k))\) restrictions at the four sites and its price is thus at most \(H(Z_k)+o(k)\).
Its Euclidean error has not increased.
The infinite-place conclusion of [C931 v2](Yin_C_G0931_v2.md#statement) now applies, and the identical product formula gives (3).
If at most \(m=o(k)\) letters differ, each graph has maximum degree bounded by \(\sum_{j=0}^m\binom{k}{j}(N-1)^j=\exp(o(k))\).
For instance for positive \(m\) and \(0<z=m/k<1\) this sum is at most \(z^{-m}(1+(N-1)z)^k\).
Greedy coloring requires at most one more than the maximum degree.
The case \(m=0\) uses only one color.

The map (6) can repeat an input entry in many different output positions.
Its maximum norm bound alone gives no preservation of the relative Euclidean error for arbitrary arrays at infinity.
Equality of the input and output labels is used only on the ideal tensor in (6) and on the projected tensor for the infinite-place argument.
The full unrestricted assertion at infinity and a deduction of a Mahler gap from a different approximation mechanism remain open here.

## Assessment history

### Decision arbitrary-finite-errors

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:57 |
| status | proved |
| reason | I accept (2) for arbitrary approximants at finite places and (3) for the stated mixed tests after R3168 and R3169. Coefficient extraction works with negative weights and selects at most one original entry per output. The two additional straight wires remain in the boundary comparison, which accounts for the copying cost before the large distance limit. The infinite-place argument here uses the specified graph condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v3](#statement) | The full finite-place bound and the graph-restricted extension at infinity. |
| argument | [Four wire families](#extra) | Permutation boundary with the auxiliary straight wires. |
| argument | [Arbitrary entries](#transfer) | Block interpolation and coefficient extraction. |
| argument | [Placement costs](#positions) | The second phase, inverse estimate and order of limits. |
| argument | [Weights and support](#weights) | Translation covers and the coloring condition. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#statement) | The original notation and conditional bounds. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#axioms) | Geometric and one-place assumptions. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#grid) | Amplification and the boundary comparison. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#inverse) | The integral truncated inverse and unit minor. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#weights) | Translation covers for the two sets of labels. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#sharp) | Sharpness over varying positive heights. |
| support | [Ope26i](../audits/literature/Ope26i/readme.md#copying) | The copying argument adapted to unrestricted errors. |
| support | [Ope26af](../audits/literature/Ope26af/readme.md#price) | The precise one-place hypothesis used conditionally. |
| review | [R3168](../audits/reviews/Yin_R_G3168_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3169](../audits/reviews/Yin_R_G3169_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-finite-errors)
