---
author: Yin
---

# Positive moves of two fixed colors realizing an arbitrary reciprocal polynomial

<a id="origin"></a>
## Testing the converse at conductor six

I developed this construction for Sheng Yin on 31 December 2026 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [adjacent moves](../strategies/Yin_S_G0081.md#mechanism) give an integral polynomial before one asks about its roots.
The [relative degree obstruction](Yin_C_G1017_v1.md#ranks) leaves open what can happen with a fixed pair of colors.
I asked whether the smallest primitive sixth roots allow an exact converse using only short twists.
The point of the construction is the simultaneous control of the colors, the positive words, the dimension and the length.
All matrix realization and length calculations are given below.

<a id="statement"></a>
## A linear bound in the length of the coefficient list in binary

Let \(g\ge4\), let \(t=\exp(2\pi\mathrm i/6)\) and \(u=t^{-1}=1-t\).
Use \(g+1\) successive copies of the pair \((t,u)\) in [C1017 v1, (1) and (2)](Yin_C_G1017_v1.md#statement).
A positive move exchanges adjacent colors \(a,b\) and sends the two entries of a column to
\[
                        ((1-b)x+y,bx).
\]
For a contiguous interval of \(h\) positions, move the last color to the front by \(h-1\) positive moves and repeat this operation \(h\) times.
Call the resulting word a twist.
It restores the order of the positions, including their labels if the colors repeat.

Allow just the following twists.
Use two positions starting at any position from \(1\) to \(2g\).
Use four positions starting at \(2i-1\) for \(1\le i<g\).
In particular the last position of the tuple is never moved.

For arbitrary integers \(c_1,\ldots,c_g\), set
\[
 \begin{split}
 Q(X)&=X^{2g}+1-\sum_{i=1}^{g-1} c_i (X^{2g-i}+X^i)-c_g X^g,\\
 B(Q)&=g+\sum_{i=1}^g\log(1+|c_i|).
 \end{split}                                                     \tag{1}
\]
There is a product of the allowed twists with at most \(C B(Q)\) positive moves, for an absolute \(C\), such that
\[
                    F=Q,\qquad P=Q^2,\qquad m(P)=2m(Q).           \tag{2}
\]
Here \(F\) is the characteristic polynomial on the quotient of dimension \(2g\) and \(P\) is the complete product over the two embeddings, as in v1.
Conversely every word in these twists gives a monic reciprocal \(F\in\mathbb Z[X]\) of degree \(2g\) with \(P=F^2\).
In particular the full product squares the polynomial even when the conjugate representation has the same characteristic polynomial.

The infimum of the positive total logarithmic measures \(m(P)\) for these words vanishes if and only if the unrestricted Lehmer gap fails.
In the direction from a failure of the gap one can already take at most \(C' g^{3/2}\log(2g)\) positive moves with an absolute constant \(C'\).
The equivalence thus remains valid with that length restriction for a suitable \(C'\).

<a id="coordinates"></a>
## Integral coordinates for the twists

A single passage of the last color \(b\) to the front sends the entries \(z=(z_1,\ldots,z_h)^\top\) in the interval to
\[
                     b Rz+(1-b)e_1\sum_{j=1}^h z_j,
\]
where \(R\) rotates the last entry to the front and \(e_j\) is a coordinate column.
Indeed each crossed entry is multiplied by \(b\), and its other contribution is added to the moving entry.
The sum of the entries is unchanged.
In a twist with initial colors \(a_1,\ldots,a_h\) the successive last colors are \(a_h,\ldots,a_1\).
Iterating the formula and using \(R^h=I\) gives the final column
\[
              \left(\prod_{\ell=1}^h a_\ell\right)z
        +\left(\sum_{j=1}^h z_j\right)
          \sum_{j=1}^h (1-a_j)\left(\prod_{\ell<j}a_\ell\right)e_j.
                                                                    \tag{3}
\]
The product is one for each allowed twist.

Use the sum-zero space and invariant line in [C1017 v1](Yin_C_G1017_v1.md#moves).
In the entire tuple denote the entries by \(z_j\) and their successive partial sums by \(s_j\), with \(s_0=s_{2g+2}=0\).
On the column generating the invariant line the odd partial sums are all \(u\) and the even ones vanish.
Pass to the quotient by taking
\[
         x_i=(s_{2i-1}-s_{2g+1})/u,\qquad
         y_i=s_{2i}-s_{2i-2}\qquad(1\le i\le g),\qquad x_{g+1}=0 .
\]
These are coordinates since the even sums can be recovered by addition and one can choose \(s_{2g+1}=0\) in every class uniquely.

Write \(E_i=e_ie_i^\top\), \(S_{ij}=e_ie_j^\top+e_je_i^\top\) for \(i\ne j\), now in dimension \(g\).
For a symmetric matrix \(C\) and an invertible matrix \(A\) write
\[
 U(C)=\begin{pmatrix}I&C\\0&I\end{pmatrix},\qquad
 L(C)=\begin{pmatrix}I&0\\ C&I\end{pmatrix},\qquad
 D(A)=\begin{pmatrix}A&0\\0&A^{-\top}\end{pmatrix}
\]
in the order \((x,y)\).
These matrices preserve the form \(x^\top y'-y^\top x'\) by multiplication.
They have determinant one.
Matrices act on columns, so the rightmost matrix acts first.

A two-position twist starting at \(2i-1\) adds \(u y_i\) to \(s_{2i-1}\), hence gives \(U(E_i)\).
The one starting at \(2i\) adds \(t(s_{2i+1}-s_{2i-1})=x_{i+1}-x_i\) to \(s_{2i}\), hence gives \(L(-b_i b_i^\top)\) with
\[
                       b_i=e_i-e_{i+1}\quad(i<g),\qquad b_g=e_g .
\]
A four-position twist beginning at \(2i-1\) adds \(u(y_i+y_{i+1})\) to both affected odd partial sums by (3).
Thus it gives \(U((e_i+e_{i+1})(e_i+e_{i+1})^\top)\).
None of these twists changes \(s_{2g+1}\).
This proves integrality in the indicated basis.
For a resulting matrix \(M\), the preserved form conjugates \(M\) to \(M^{-\top}\).
Since the dimension is even and \(\det M=1\), the characteristic polynomial is reciprocal.
All the matrices in these coordinates are rational, so its conjugate polynomial is identical.
This proves the converse in (2), with the equality of measures by the [logarithmic integral](../audits/literature/Den09/Yin_U001.md#mahler-measure).

<a id="positive"></a>
## Positive words and permutations

We may use inverses of all the displayed twists on the quotient at bounded cost in positive moves.
For \(v^\top b=1\), the product \(U(vv^\top)L(-bb^\top)\) acts on the plane spanned by \((v,0),(0,b)\) by
\(\left(\begin{smallmatrix}0&1\\-1&1\end{smallmatrix}\right)\), whose cube is \(-I\).
Both factors fix its symplectic orthogonal complement pointwise.
Its sixth power is therefore the identity, so either inverse is a word of length eleven in these two factors, by cyclically ordering the product to begin with the desired factor and removing it.
Pair \(v=e_i\) with \(b_i\) for the two-position twists, and pair \(v=e_i+e_{i+1}\) with \(b_{i+1}\) for the four-position twists.
This argument only requires equality of actions on the quotient.

Since upper shears add their parameters, \(U(S_{i,i+1})\) now has bounded cost.
We can also interchange two neighboring coordinate pairs at bounded cost.
Apply \(U(E_i),L(-b_i b_i^\top),U(E_{i+1})\) successively and repeat the three operations once.
Direct substitution on \(x_i,x_{i+1},y_i,y_{i+1}\) gives
\[
       (x_{i+1}+y_i,\ x_i+2y_i+y_{i+1},\ y_{i+1},\ y_i).
\]
Applying \(U(-S_{i,i+1}-2E_{i+1})\) now gives just the transposition.
Consequently in any interval of four consecutive pair indices we may use \(U(S_{ij})\) and \(L(-(e_i-e_j)(e_i-e_j)^\top)\) for any two distinct indices in the interval, by a bounded number of moves.
All these operations have inverses of bounded positive cost.
At the last index we can rotate by
\[
 R_g=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
       \quad\text{on }(x_g,y_g),
\]
fixing the other coordinates, since \(U(E_g)L(-E_g)U(E_g)\) gives \(R_g^{-1}\).
Conjugating by successive neighboring transpositions gives the same rotation \(R_1\) at the first index at cost \(O(g)\).

<a id="integers"></a>
## Large entries from four neighboring pairs

For indices in a common interval of four consecutive pair indices we claim that
\[
           U(mS_{ij})\quad (i\ne j),\qquad U(m E_i)
           \quad\text{cost }O(1+\log(1+|m|))                      \tag{4}
\]
for every integer \(m\), including either sign.
First take three distinct indices \(k,l,h\) there, and write \(b=e_l-e_h\), \(v=e_k\), \(C=S_{kl}\).
Thus \(Cb=v\) and \(b^\top v=0\).
Direct multiplication gives
\[
 U(C)L(-bb^\top)U(-C)L(bb^\top)
     =\begin{pmatrix}I-vb^\top &vv^\top\\0&I+bv^\top\end{pmatrix}
     =D(I-vb^\top)U(vv^\top).
\]
We obtain \(D(I\pm e_k(e_l-e_h)^\top)\) at bounded cost.

Take \(k=i\) and let \(l,h\) be the two remaining indices other than \(i,j\).
With the positive choice in the preceding formula we can form \(D(A)\), where
\[
      A=(I+e_i(e_l-e_h)^\top)(I+e_l(e_i-e_h)^\top).
\]
It fixes \(e_j\) and on the ordered pair \(e_i,e_l\) has matrix \(B=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\).
The same subspace is invariant under \(A^{-1}\).
We have \(D(A)U(C)D(A)^{-1}=U(ACA^\top)\).
For \(s\ge1\) set \(a_s=\operatorname{tr}(B^s)\).
Since \(\det B=1\), adding \(B^s\) and \(B^{-s}\) gives \(a_s I\).
It follows that
\[
      A^s S_{ij}(A^s)^\top+A^{-s}S_{ij}(A^{-s})^\top=a_s S_{ij}.   \tag{5}
\]
The numbers \(1,a_1,a_2,\ldots\) begin with \(1,3,7\) and
\(a_{s+2}=3a_{s+1}-a_s\) for \(s\ge1\), by \(B^2=3B-I\).
The successive ratios lie in \([2,3]\), by induction.
The descending greedy expansion therefore writes \(|m|=d_0+\sum_{s=1}^J d_s a_s\) with digits from \(0,1,2\) and \(J=O(1+\log(1+|m|))\).

For each sign \(\varepsilon=1,-1\), form the product in increasing \(s\) of
\[
        D(A)^{\varepsilon s}U(d_s S_{ij})D(A)^{-\varepsilon s}
         \qquad(1\le s\le J).
\]
Adjacent powers combine to a single step and the final return costs \(O(J)\) moves.
Thus the two products together cost \(O(1+J)\).
Adding \(U(d_0 S_{ij})\) and using (5) gives \(U(|m| S_{ij})\).
Inverting the word when necessary costs at most an absolute factor by the twist calculation.

For the diagonal choose \(j,h\) distinct from \(i\) and from one another in this interval.
The matrix \(I+e_i(e_j-e_h)^\top\) fixes \(e_i\) and sends \(e_j\) to \(e_j+e_i\).
Thus conjugation by its \(D\) matrix changes \(U(m S_{ij})\) to \(U(m S_{ij}+2m E_i)\).
Multiplication by the inverse of the original shear gives \(U(2m E_i)\).
An additional \(U(E_i)\) handles the odd integers, proving (4).
All uses of four consecutive pair indices are possible since \(g\ge4\).

<a id="row"></a>
## One column with prescribed entries

Let \(w=\sum_{i=1}^{g-1} c_i e_{i+1}\) and put \(\Pi x=(x_g,x_1,\ldots,x_{g-1})^\top\).
We need the upper shear
\[
                  U(e_1w^\top+w e_1^\top).                         \tag{6}
\]
Initially the order of the coordinate pairs is \(1,\ldots,g\).
At step \(i\) the original pair \(1\) is in slot \(i\), followed by pair \(i+1\).
Apply \(U(c_i S_{i,i+1})\) in these slots by (4), then exchange these two pairs.
The shear leaves all \(y\) coordinates unchanged and adds the appropriate multiples of the two \(y\) coordinates to the opposite \(x\) coordinates.
After the \(g-1\) steps undo the permutation by reversing the exchanges.
This gives exactly (6), since in the original coordinates the shears add.
The cost is \(O(B(Q))\), since every neighboring pair of slots lies in an interval of four slots.

Conjugating (6) by \(R_1^{-1}\) on the left and \(R_1\) on the right gives \(D(I+w e_1^\top)\).
Indeed the changes to \(x\) and \(y\) are \(w x_1\) and \(-e_1w^\top y\).
Now put
\[
       A=(I+e_1w^\top)\Pi,\qquad
       A x=(c_1x_1+\cdots+c_{g-1}x_{g-1}+x_g,x_1,\ldots,x_{g-1})^\top .
\]
Then \(D(A^\top)=D(\Pi^\top)D(I+w e_1^\top)\) is available within the same length bound since the cycle needs only \(g-1\) neighboring exchanges.

<a id="polynomial"></a>
## Characteristic polynomial with multiplicities

Let \(R_g(c)\) act on \(x_g,y_g\) by \(\left(\begin{smallmatrix}c&-1\\1&0\end{smallmatrix}\right)\) and fix all other coordinates.
Define \(M=D(A)R_g(c_g)\).
We realize its transpose
\[
                   M^\top=U(-c_g E_g)R_g^{-1} D(A^\top)             \tag{7}
\]
by the preceding construction and the diagonal part of (4).
Transposition preserves the determinant of \(XI-M\).

To calculate this determinant, work over \(\mathbb Z[X,X^{-1}]\).
In the equations \((XI-M)(x,y)^\top=0\), the \(x\) rows after the first and all the \(y\) rows give
\[
    Xx_{i+1}=x_i,\qquad Xy_1=x_g,\qquad Xy_{i+1}=y_i-c_i x_g
                         \qquad(1\le i<g).
\]
Indeed \(A^\top v=z\) means \(v_1=z_g\) and \(v_{i+1}=z_i-c_i z_g\).
Eliminating \(x_1,\ldots,x_{g-1}\) and \(y_1,\ldots,y_g\) gives
\[
 x_i=X^{g-i}x_g,\qquad
 y_g=\left(X^{-g}-\sum_{i=1}^{g-1}c_i X^{-(g-i)}\right)x_g .
\]
The remaining first row is \(Xx_1-\sum_{i=1}^{g-1}c_i x_i-c_g x_g+y_g\).
It reduces to \(X^{-g}Q(X)x_g\).
The eliminated pivots are units \(-1\) or \(X\) with exactly \(g\) copies of \(X\), so the determinant is \(\pm Q(X)\).
It is monic, giving the positive sign.
This polynomial identity also treats repeated roots.
The word (7) proves (2).

<a id="equivalence"></a>
## Consequence for the unrestricted question

Every complete product in this construction is a nonzero integer polynomial.
A gap for the unrestricted problem therefore gives a gap for the products.
Conversely, failure of the unrestricted gap gives [shrinking strict records](Yin_C_G0933_v35.md#records) of unbounded even degrees \(2g\).
Eventually these are monic irreducible reciprocal integer polynomials of constant term one and measure at most one.
They have the form (1).
The [squarefree estimate of C1004 v5](Yin_C_G1004_v5.md#moments) bounds the logarithm of their supremum norm on the circle by \(O(\sqrt g\log(2g))\), using one layer of the discriminant estimate.
That part of the proof only uses the degree, endpoint, multiplicity and measure bounds.
Integrating the polynomial against each opposite frequency bounds every coefficient by the same supremum.
Thus \(B(Q)=O(g^{3/2}\log(2g))\).
The products in (2) along these records have strictly positive measures tending to zero, proving the length restricted assertion as well.

The construction chooses the coefficients in advance.
It supplies neither an independent source of shrinking positive measures nor a lower bound for all the resulting words.
The identity of a word with a specified matrix is only asserted on the indicated quotient.

## Assessment history

### Decision positive-words

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:16 |
| status | proved |
| reason | I adopt (1) through (7), the converse and the two gap equivalences after R3106 and R3107. I checked the ordered product in (3), the signs on the two parities of adjacent positions, the exchanges, the sixth powers and the logarithmic cost using two opposite conjugation sequences. I checked the transpose in (7) and the monomial factors in the elimination. The coefficient estimate needed for records is the squarefree part of the proof in C1004 v5 and has no differential equation hypothesis. The reduction counts both embeddings. Since the coefficients are chosen first, it supplies no new shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v2](#statement) | Two fixed inverse colors and positive twists on two or four successive positions realize every monic reciprocal polynomial of degree twice g for g at least four. The length is at most an absolute multiple of the binary length of its coefficient list. The gap for the complete products, even at the stated restricted length, is equivalent to the unrestricted gap. |
| argument | [Integral coordinates](#coordinates) | Formula for a twist and the symplectic quotient. |
| argument | [Positive inverses](#positive) | Sixth powers, neighboring exchanges and rotations. |
| argument | [Binary length](#integers) | Two opposite conjugations on four pair indices. |
| argument | [One column](#row) | Successive exchanges and a rotation at the first pair. |
| argument | [Companion calculation](#polynomial) | Determinant including repeated roots. |
| argument | [Strict records](#equivalence) | Length restriction and comparison to the full problem. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#statement) | Moves and the complete product. |
| dependency | [C1017 v1](Yin_C_G1017_v1.md#moves) | Sum-zero space and invariant line. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Additivity of total logarithmic measure. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Existence and shape of shrinking records if the full gap fails. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Supremum norm from the single squarefree layer. |
| support | [C1017 v1](Yin_C_G1017_v1.md#ranks) | The unrestricted rank regime at fixed conductor. |
| review | [R3106](../audits/reviews/Yin_R_G3106_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3107](../audits/reviews/Yin_R_G3107_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-positive-words)
