---
author: Yin
---

# Precision of unrestricted approximation on a Fourier rectangle

<a id="origin"></a>
## The remaining infinite places

On 1 January 2027 UTC I investigated the [new price comparison](../audits/literature/Ope26af/readme.md#price) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question concerns [the four-corner Fourier test](../strategies/Yin_S_G0018.md#target-and-mechanism).
The [finite-place argument](Yin_C_G0931_v3.md#transfer) can repeat an unmatched entry many times.
There is no corresponding Euclidean norm estimate in that argument.

I use a circuit of many copies of the unweighted phase.
I pair it with the inverse acting on the other side of a matrix.
The resulting action by conjugation transports two families of indices along the diagonals and keeps two more families within bounded distance of their original columns.
The straight wires at the boundary recover the full price to leading order.
A typical choice of local phases and translations controls the errors without assuming that any two indices of an error agree.

<a id="statement"></a>
## Sharp upper bounds for arbitrary four-legged approximants

Use [the notation of C931 v2](Yin_C_G0931_v2.md#statement) with its [explicit assumptions on a single price](Yin_C_G0931_v2.md#axioms).
In particular these include the one-place height implication for unrestricted arrays.
The theorem here is conditional on those assumptions.
Use natural logarithms and write
\[
  U_{xy}=\zeta^{xy},\quad M_{xy}=b_x c_y U_{xy},\quad
  T=C_M,\quad C_M(e_x\otimes e_y)=M_{xy}\,e_x\otimes e_y .
\]
Here \(x,y\in\mathbb Z/N\mathbb Z,\ N\ge2\), the number field \(F\) contains the primitive \(N\)-th root \(\zeta\), and every \(b_x,c_y\) belongs to \(F^\times\).
Use the top left and right corners as inputs and the bottom left and right corners as outputs of the rectangle of width one and height \(L>0\).
Put \(D=\sqrt{1+L^2}\).
By [C931 v2, (9)](Yin_C_G0931_v2.md#forces) one has \(H(T)=(L+D)\log N\).

At a place \(v\) take \(\chi_v=1\) at infinity and zero otherwise, with entry norm Euclidean at infinity and maximum at finite places.
Write \(\ell_v=\log\|\cdot\|_v\).
Let \(a,\delta>0\).
Suppose that along unbounded positive integers \(k\) there exist arbitrary \(F\)-arrays \(Z_k\) at these four sites, of the format of \(T^{\otimes k}\), with
\[
   H(Z_k)\le k(H(T)-\delta),\qquad
   \ell_v(T^{\otimes k}-Z_k)\le k(\ell_v(T)-a).                        \tag{1}
\]
Then
\[
 \boxed{\quad a\le A_v=\ell_v(M)-\frac1N\log|\det M|_v
                                     -\frac{\chi_v}2\log N .\quad}      \tag{2}
\]
Consequently any finite list of such tests satisfies
\[
               \sum_{v\in V} n_v a_v\le h(T)-\tfrac12\log N,            \tag{3}
\]
where \(n_v\) is the local degree divided by the field degree and \(h(T)=\sum_v n_v\ell_v(T)\).
The discounts, approximants and even the unbounded sets of powers can depend on the place.
The right side of (3) is the supremum when one varies the list, the positive height of the rectangle and the discount, even with one common discount and common powers at each test.
At the unweighted phase the archimedean rates in (1) are impossible for every \(L>0\).

[The finite-place theorem](Yin_C_G0931_v3.md#statement) gives (2) at all finite places.
We prove the assertion at infinity first for the unweighted phase.
In fact the infinite-place argument for this phase uses only additivity, the local map and sum rules, translation invariance, the prices of straight wires, an exact upper bound \(H(C_U)\le(L+D)\log N\), and the one-place implication on permutation tensors with \(F\)-approximants.
The upper bound follows from the price of shared labels on triangles by [C931 v2, (3)](Yin_C_G0931_v2.md#axioms).
The circuit below also proves the reverse bound independently of the height test.

<a id="circuit"></a>
## A layer of neighboring phases

Fix an infinite place and embed \(F\) in \(\mathbb C\) accordingly.
Let \(q=N^k,\ G=(\mathbb Z/N\mathbb Z)^k\) with the usual dot product modulo \(N\).
Write \(C=C_{U^{\otimes k}}\), with diagonal entries \(\zeta^{x\cdot y}\).
Its Euclidean entry norm is \(q\).
Suppose (1) holds for the unweighted phase.
Write \(Z=Z_k,\ E=C-Z\).
In particular
\[
       \|E\|_v\le q e^{-ak},\qquad \|Z\|_v\le 2q,\qquad
       H(E)\le H(C)+O_L(1),\qquad H(C)\le(L+D)\log q.                     \tag{4}
\]
The price estimate follows from the ordinary sum inequality at the four sites.

Use columns \(1,\ldots,n\) one unit apart with two registers \(a_i,b_i\in G\) at each column \(i\).
A layer goes vertically down by distance \(L\).
The symbol \(a_i\) here denotes a register value, distinct from the rate \(a\).
Apply the diagonal operator of phase
\[
  \zeta^{\ \sum_{i=1}^{n-1}(a_i+b_i)\cdot a_{i+1}
                   -\sum_{i=1}^n b_i\cdot a_i}.                        \tag{5}
\]
Then on every first register apply the transform with entries \(\zeta^{-x\cdot y}\).
In Euclidean norm computations normalize these transforms by \(1/\sqrt q\), making them unitary by character orthogonality.
Throughout the proof the scalar normalizations can be omitted over \(F\), since they cancel exactly with those of the inverse circuit.

To implement (5), apply the last sum by local phases and replace \((a_i,b_i)\) locally by \((a_i,a_i+b_i)\).
For each \(1\le i<n\) use \(C\) between the second register of column \(i\) and the first register of column \(i+1\).
Undo the replacements locally at the output.
The first register of column one and the second register of column \(n\) go straight down on two extra wires.
At the inputs of each \(C\), after the local replacements, we also allow independent translations and character multiplications on its two registers.
These are unitary and can be absorbed at the sites.
They will be chosen later.
Thus each layer costs at most
\[
                       ((n-1)(L+D)+2L)\log q .
\]

Take \(s\) layers, contracting coincident registers.
Write \(B\) for the resulting exact operator and \(m=s(n-1)\) for its number of neighboring phases.
Alongside \(B\) apply \(B^{-{\mathsf T}}\), the transpose of its inverse, with the same input and output sites.
The latter has the same price upper bound, since the inverse transpose acts in the original order of factors, and the inverse phase can be obtained by negating one label at both ends.
The total upper bound is
\[
                    U_0=2s((n-1)(L+D)+2L)\log q .                      \tag{6}
\]
After identifying a matrix with the vector of its entries, the joint action is \(W\mapsto BWB^{-1}\).
We will replace only the first copy \(B\) by an approximation.

<a id="motion"></a>
## Four families of matrix indices

For the lattice interpretation compare [GUWZ10, Definition II.6, p. 7](../audits/literature/GUWZ10/readme.md#motion).
There gliders are observables translated by a cellular automaton.
Here both the rule with two registers per column and the required almost complete set of independent matrix indices are verified directly over \(\mathbb Z/N\mathbb Z\).

For an array \(x\) of register values write
\(X(r)e_x=e_{x+r}\) and \(Z(t)e_x=\zeta^{t\cdot x}e_x\), with the dot product summed over the columns.
The letter \(Z\) with an argument denotes this operator.
A matrix on our registers has an orthogonal basis in the Euclidean entry norm given by
\[
                    X(v)Z(w)\otimes X(u)Z(z).
\]
Here the first two labels concern the first registers, and the last two the second registers.
Different translations have disjoint support and different characters on the same support are orthogonal.
Every such matrix has norm \(q^n\), the square root of the dimension of the space on which it acts.
Products have the sum of the labels and a scalar of modulus one.

Write \(S\) for the right shift of the column indices.
For labels away from the endpoints one layer sends the label under conjugation to
\[
   \mathcal L(v,w,u,z)=
     \big((S+S^{-1})v+w+(S-I)u,\ -v,\ u,\ z+(S^{-1}-I)v\big).          \tag{7}
\]
Indeed the phase in (5) adds to the character labels the coefficients of the linear part of the change in its exponent on translating the inputs by \(v,u\).
These coefficients are \((S+S^{-1})v+(S-I)u\) and \((S^{-1}-I)v\).
The remaining constant contributes only a scalar.
The last transform on the first registers sends a translation to a character with negative label and a character to a translation with positive label.
The additional local choices before each phase affect only the scalars, since translations and character multiplications commute with all the displayed basis matrices up to scalar.
The intermediate local replacement in (5) is an invertible linear change of register coordinates and hence permutes the translation and character labels by the change and its inverse transpose.
All these scalars belong to \(F\) and have modulus one.

For a label \(f\) supported on a single column use the following four tuples and extend by additivity to all finitely supported \(f\).
\[
\begin{array}{ll}
 R(f)=(f,-S^{-1}f,0,-S^{-1}f),& J(f)=(f,-Sf,0,f),\\
 K(f)=(f,-f,(S^{-1}-I)f,0),& V(f)=(0,0,0,f).
\end{array}
\]
By substitution in (7),
\[
 \begin{aligned}
   \mathcal L R(f)&=R(Sf), &\mathcal L J(f)&=J(S^{-1}f),\\
   \mathcal L K(f)&=K(f)+V((S^{-1}-I)f),&
   \mathcal L V(f)&=V(f).
 \end{aligned}                                                         \tag{8}
\]
After \(s\) layers the coefficient of the added term at \(K\) is \(s\), taken modulo \(N\).
No division by \(s\) is needed.

The map \((f,g,h,t)\mapsto R(f)+J(g)+K(h)+V(t)\) on finitely supported column sequences is injective.
If its value is zero then \((S^{-1}-I)h=0\) gives \(h=0\) by finite support.
Next \(f+g=0\) and \((S-S^{-1})f=0\) give \(f=g=0\) and then \(t=0\).
This holds for composite \(N\) as well.
After any number of steps in the interior, (8) preserves injectivity.

<a id="boundary"></a>
## Extracting the straight wires

Choose an integer \(b\ge4\), take \(s\) a positive multiple of \(b\), and take \(n>2s\) a multiple of \(b\).
Partition the columns into consecutive blocks of length \(b\).
At the top and bottom move all legs within each block to the point above or below the first column of that block, preserving their height.
The price increase for the two circuits combined is at most \(8nb\log q\) by [the individual movement bound](Yin_C_G0931_v2.md#axioms).
Use as input blocks those fully contained in \([s+1,n-s]\).
In each input block retain all but the first and last column as centers of single-column labels \(f\) in (8).
There are
\[
                    d=(n-2s)(1-2/b)
\]
retained centers.
For every layer before the last, the supports of their propagated tuples are disjoint from the two outermost columns whenever a further application of (7) is needed.
In fact the first retained center is \(s+2\), and the leftmost support after \(j\le s-1\) steps is at least \(s+1-j\ge2\).
The other endpoint obeys the reversed inequality.
After \(s\) steps the outputs for \(R,J\) are in the blocks shifted by \(s,-s\) columns, and the outputs for \(K,V\) stay in the original block.

Here is the basis choice at the boundary, including the scalar factors.
For each center and family use the indicated matrix for each of the \(q\) choices of its label, with the identity for zero.
At the top multiply these matrices in a fixed order within each block, taking the identity there if the block is unused.
They give an orthogonal list in that block by injectivity and character orthogonality.
At the bottom use the exact images of the individual matrices under conjugation by \(B\), keeping their scalars from the circuit and representing each on its destination block.
Take their products there in the induced order.
One may order the input blocks first and use their internal orders within this list.
Products across distinct output blocks commute since they have disjoint supports.
Thus the product of the output matrices is the exact image of the input product, including all scalars.
The output lists are also orthogonal in each block, since a coincidence of two labels there with all other output blocks fixed would contradict injectivity.
For each fixed block the number of input or output labels can be smaller than the full matrix dimension.

Send the coordinate basis into the indicated input products.
At the bottom apply the adjoints of the corresponding output inclusions divided by the squared norm of one product in that block, namely \(q^{2b}\).
These maps are defined over \(F\) even when the image of \(F\) at the chosen embedding is not preserved by complex conjugation, since only roots of unity and rational numbers occur.
In the composite all inclusion and projection norm factors cancel globally.
Thus this extraction cannot increase Euclidean entry norm, since the maps with the scalar factors split equally are isometries and adjoints of isometries.

The extracted ideal operator \(P\) is now the permutation of the \(4d\) independent \(q\)-valued coordinates specified in (8), using the image lists for the output coordinates.
In particular the extra \(V\) term on a \(K\) label is built into the chosen output basis.
Each center gives two straight wires of length \(sD\) and two of length \(sL\).
The product law for independent wires and the number of nonzero entries give
\[
            H(P)=2sd(L+D)\log q,\qquad
            \ell_v(P)=h(P)=2d\log q .                                 \tag{9}
\]
All nonzero entries are one.

<a id="error"></a>
## Errors through the layers

Expand the \(m\) phases of the first circuit as \(Z+E\).
Keep the words with at least \(m/2\) uses of \(Z\), and use the exact second circuit, movement and extraction on their sum.
Denote the resulting approximation of \(P\) by \(Y\).
For fixed \(n,s,b\) the price satisfies
\[
             H(Y)\le U_0-\delta km/2+8nb\log q+O_{n,s,L}(1).           \tag{10}
\]
Indeed each kept term has the indicated saving by (4).
All contractions in the circuit are at coincident sites.
Summation uses at most \(2^m\) terms on sites of bounded width for fixed \(n,s,L\).

Choose the translations and character multiplications before the phases independently and uniformly on each incoming register.
For any matrix \(W\) acting on the two registers, let \(V_0\) be the tensor product of the two random local maps there.
Then
\[
          \mathbb E(V_0^* W^*W V_0)=\frac{\|W\|_v^2}{q^2}\,I .
\]
Averaging characters kills all off-diagonal entries and translations average all diagonal entries.
The same identity holds with identities on the other registers.
It uses only the character sum over the full group.

For a fixed omitted word compute its first circuit in time order, starting with the identity on the \(2n\) registers.
The simultaneous gates on disjoint registers may be ordered arbitrarily within each layer.
The intervening maps are unitary with the chosen normalization.
Conditioning on the preceding choices, the next gate \(W\), including its random input maps, multiplies the expected squared norm accumulated so far by \(\|W\|_v^2/q^2\).
Every omitted word has at least \(m/2\) errors.
Its first circuit thus has expected squared Euclidean entry norm at most
\(q^{2n}4^m e^{-akm}\).
The second circuit has norm \(q^n\) for every choice, even though its entries depend on all the choices.
Extraction does not increase norm for any choice.
Taking expectations of the norms, using Cauchy–Schwarz and summing over at most \(2^m\) words shows that some choice satisfies
\[
        \|P-Y\|_v\le q^{2n}4^m e^{-akm/2}.                             \tag{11}
\]
The chosen maps can depend on \(k\).
The exact permutation, its price and its height are independent of them.
In particular no entrywise support condition on the error was used.

<a id="choice"></a>
## A fixed tensor at the height test

We choose the finite geometry before taking \(k\) large.
For example let \(b\) increase through integers with \(s=b^2,\ n=b^4\).
Then \(d/n\to1,\ m/(sn)\to1\), and
\[
    \frac{U_0+8nb\log q-H(P)}{km}
       =\frac{2s((n-1-d)(L+D)+2L)+8nb}{m}\log N \longrightarrow0 .
\]
For the reverse geometric bound use the exact circuit with no replacements, for example at \(k=1\).
If \(H(C_U)\) were smaller than \((L+D)\log N\) by a positive constant, (6) could be decreased by twice that constant times \(m\), including the exact inverse transpose.
After movement and extraction this would fall below (9) for large \(b\).
This proves the claimed equality independently of the one-place comparison.
Now return to (10) and (11).
Fix a choice for which the displayed quotient is less than \(\delta/8\) and for which
\[
     \frac{am}{2}-2n\log N>\frac{am}{3},\qquad
                  n_v\,\frac{am}{8}> 2n\log N .                       \tag{12}
\]
This is possible since the place weight is fixed and strictly positive.
Then (9) through (11) imply on the tail of the given powers
\[
     H(Y)\le H(P)-\delta km/4,\qquad
     \|P-Y\|_v\le e^{-akm/4}\|P\|_v .
\]
In fact the latter inequality also holds with the right side replaced by \(e^{-akm/4}\) for all sufficiently large \(k\), by the first inequality of (12).

For clarity set \(J_0=P-Y\).
If \(J_0=0\) there is already a contradiction.
Otherwise \(H(J_0)\le H(P)+O_{n,s,L}(1)\) by the ordinary sum inequality and \(\|Y\|_v\le2\|P\|_v\).
Choose one sufficiently large \(k\) and now keep it fixed.
In \(P^{\otimes j}\) retain words in \(Y,J_0\) containing at least \(j/2\) copies of \(Y\).
Their sum has price at most
\[
                   j\big(H(P)-\delta km/8+O_{n,s,L}(1)\big).
\]
The omitted words have total relative error at most
\(\exp(j(-akm/8+\log4))\).
The factors from summation are independent of \(k\) in the two exponents since the sites are already fixed.
The price saving is strictly positive and the weighted rate exceeds \(2dk\log N=h(P)\) for sufficiently large fixed \(k\), by the strict inequality in (12).
This contradicts the one-place height implication applied to this fixed \(P\).
The contradiction proves the assertion at the unweighted phase.

<a id="weights"></a>
## Arbitrary weights and totals

Suppose now that (2) fails at infinity for \(M\).
Write \(B_v,C_v\) for the mean logarithms of the single-letter row and column weights at \(v\), respectively.
Then \(A_v=\ell_v(M)-\log N-B_v-C_v\) by [C931 v2, (10)](Yin_C_G0931_v2.md#weights).
For \(0<3\epsilon<a-A_v\), restrict both row legs to the same words of row weight modulus at least \(e^{k(B_v-\epsilon)}\), and both column legs to the analogous column words.
Divide out the weights on the two input legs.
The resulting Euclidean error divided by \(q\) is at most \(e^{-\epsilon k}\).
Indeed restriction deletes entries and the two scalings have product operator norm at most \(e^{-k(B_v+C_v-2\epsilon)}\).

Each set has density tending to one.
Use the [translation cover of v2](Yin_C_G0931_v2.md#weights) to partition the two word groups into \(O(k)\) parts each, every part contained in a translate of the corresponding set.
Translate both copies of each index, correct the separate character factors on the inputs and keep the entries with both row labels in the selected row part and both column labels in the selected column part.
After zero extension, summing over the pairs of parts restores the full unweighted ideal phase.
Entries of an approximant outside the selected blocks can be deleted this way since the exact tensor vanishes there.
The relative error is at most \(O(k^2)e^{-\epsilon k}\) by the triangle inequality.
The price has increased by at most \(O_L(\log(k+1))\).
The unweighted impossibility just proved applies with a smaller positive rate and discount.

Thus (2) holds at every place.
Summing uses the product formula for \(\det M\) and the unit total weight of the archimedean places as in [C931 v2](Yin_C_G0931_v2.md#weights).
The [attaining approximants there](Yin_C_G0931_v2.md#sharp) are allowed here and approach (3) as a supremum.
For the [cyclic and negacyclic grids](Yin_C_G0931_v2.md#grids) satisfying the nonvanishing hypothesis, the same coefficient bound \(\tfrac12\log N+\log\|Q_0\|_2\) follows even for arbitrary four-legged approximants in the splitting field.
The loss relative to height precedes any comparison of the polynomial with equal-degree controls.
The statement leaves open a changed tensor under descent, joint arithmetic constraints on several tensors, and a uniform gap for positive Mahler measure.

## Assessment history

### Decision arbitrary-errors-at-all-places

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:57 |
| status | proved |
| reason | I accept the bounds with arbitrary four-legged approximants under the stated price assumptions after R3170 and R3171. The finite set V of v2 counts each place once. The movement rule on finite supports separates the four families over every cyclic modulus. The inverse transpose follows the same ordering, only the forward circuit is approximated, and the extraction is a contraction in Euclidean norm. Geometry is fixed before the power used in the one-place comparison. This result leaves the existence of the stated joint laws and a uniform Mahler gap open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v4](#statement) | Unrestricted local and summed precision and the weaker assumptions for the unweighted phase at infinity. |
| argument | [Two circuits](#circuit) | The neighboring phases and the inverse transpose. |
| argument | [Conjugation](#motion) | Four independent families over the cyclic ring. |
| argument | [Boundary coordinates](#boundary) | Separated supports and recovery of straight wires. |
| argument | [Random local changes](#error) | Expected Euclidean error and common selection. |
| argument | [Fixed height test](#choice) | Geometry, price equality and power amplification. |
| argument | [General weights](#weights) | Restoring the table and summing over a set of places. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#statement) | Set of places, entry norms and field conventions. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#axioms) | Geometric and height hypotheses and the movement estimate. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#forces) | Exact geometric price. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#weights) | Weight removal and product formula. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#sharp) | The simultaneous lower constructions. |
| dependency | [C931 v2](Yin_C_G0931_v2.md#grids) | The two signed grid applications. |
| dependency | [C931 v3](Yin_C_G0931_v3.md#statement) | The unrestricted finite-place theorem. |
| support | [GUWZ10](../audits/literature/GUWZ10/readme.md#motion) | Comparison with translated observables in the binary setting. |
| support | [C931 v3](Yin_C_G0931_v3.md#transfer) | The earlier maximum norm operation. |
| support | [Ope26af](../audits/literature/Ope26af/readme.md#price) | The precise one-place hypothesis used conditionally. |
| review | [R3170](../audits/reviews/Yin_R_G3170_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3171](../audits/reviews/Yin_R_G3171_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-errors-at-all-places)
