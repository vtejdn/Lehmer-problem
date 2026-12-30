---
author: Yin
---

# An integral relation among columns of a rational matrix lifted to a number field

<a id="origin"></a>
## Recovering a relation without a field degree bound

On 30 December 2026 UTC I developed this argument for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question arises from [periodic trace lifts](../strategies/Yin_S_G0068.md#full-grid).
In [C939 v2](Yin_C_G0939_v2.md#statement) a rational representative was obtained with a bound on the relative degree over the cyclotomic field and a moment assumption.
Here I recover one signed relation on an arbitrary rational matrix from estimates on the volumes of graphs of lifted matrices.
The field degree does not enter the estimates.

For the choice of a rational subspace I use the greatest minimizer idea of [Polishchuk and Ryan, PR26, arXiv v1, Theorem 3.1, pp. 6–7](https://arxiv.org/pdf/2612.00906v1#page=6), also discussed in [C926 v2](Yin_C_G0926_v2.md#window).
I include a height after translating by each graph in the orbit and give the proof.
The height will measure the real volume of a subgroup with the specified rational residues.

<a id="statement"></a>
## A test for a signed relation

Use natural logarithms and the Euclidean norms at complex embeddings.
For an \(m\)-by-\(k\) complex matrix put
\[
      q(A)=\tfrac12\log\det(I_k+A^*A)
          =\tfrac12\sum_j\log(1+s_j(A)^2)
\]
where the \(s_j\) are the singular values.
Let \(k\ge1\), \(1\le m\le4k\) and \(R\in\mathbb Q^{m\times k}\).
Let \(K\subset\mathbb C\) be any number field with ring of integers \(\mathcal O_K\), and take \(F\in K^{m\times k}\) satisfying
\[
                   F-R\in\mathcal O_K^{m\times k}.                     \tag{1}
\]
Use independent uniform complex embeddings \(\sigma,\tau\) of \(K\), counting both members of every complex pair.
Set \(\eta=10^{-11}\).
Assume
\[
 \Pr_\sigma\{q(F^\sigma)\le\eta k\}\ge\tfrac12,\qquad
          D_F=\mathbb E_{\sigma,\tau}q(F^\sigma-F^\tau)\le\eta k.      \tag{2}
\]
Then there is some \(x\in\{-1,0,1\}^k\setminus\{0\}\) with
\[
                  \boxed{\quad\|R x\|_{\mathbb R^m/\mathbb Z^m,\infty}
                              <1/16.\quad}                           \tag{3}
\]
Here the norm means the largest of the distances of the \(m\) coordinates to the nearest integer.
The numerical constants are convenient choices.

<a id="graphs"></a>
## Matrix volumes and ranks

Write \(\Gamma_A=\{(x,Ax)\}\) for a graph and \(S_A(x,y)=(x,y+Ax)\) for a shear.
The squared norm of the exterior product of the graph columns of \(\binom{I_k}{A}\) is \(\det(I_k+A^*A)\).
Expansion by coordinates gives
\[
               e^{2q(A)}=\sum_{I,J:\ |I|=|J|}|\det A_{I,J}|^2,       \tag{4}
\]
including the empty minor.
This follows also by expanding the Gram determinant as in [Kni14, arXiv v3, Theorem 7 and Corollary 8, p. 16](../audits/literature/Kni14/readme.md#edition).

We use three consequences.
First, restricting an operator to a subspace or projecting the output orthogonally cannot increase \(q\), as is seen by choosing orthonormal bases and keeping only the relevant minors.
Second,
\[
 q(A+B)\le 2q(A)+2q(B),\qquad q(tA)\le t^2q(A)\quad(t\ge1).           \tag{5}
\]
Indeed \((A+B)^*(A+B)\le 2A^*A+2B^*B\).
For positive semidefinite \(X,Y\),
\(\det(I+X+Y)\le\det(I+X)\det(I+Y)\).
Factor out \(I+X\) and use that the remaining determinant is the determinant of \(I+Y^{1/2}(I+X)^{-1}Y^{1/2}\), by the common nonzero eigenvalues of a product and the reversed product.
Use monotonicity of the determinant on positive definite matrices, which follows by conjugating the smaller matrix to the identity.
The scaling bound follows from \(\log(1+t^2u)\le t^2\log(1+u)\) for \(u\ge0\), by integration in \(u\).

Third, for a matrix \(A\) of algebraic integers of rank \(r\),
\[
                         \mathbb E_\sigma q(A^\sigma)
                                     \ge \tfrac r2\log 2.            \tag{6}
\]
In fact choose \(r\) independent columns.
For each subset there is a nonzero minor with precisely those columns, giving at least \(2^r\) nonzero minors in (4).
The embedding mean of the log modulus of each of these minors is nonnegative by the integer norm.
Apply the arithmetic-geometric mean inequality to the indicated summands at each embedding and average logarithms.
The same reasoning with one nonzero maximal minor gives
\[
                       \mathbb E_\sigma q(tA^\sigma)\ge r\log t
                                      \qquad(t\ge1),                  \tag{7}
\]
for a real scaling outside the embeddings.

<a id="height"></a>
## A submodular height on subspaces

Extend \(K\) to a finite Galois field with group \(\mathcal G\) over \(\mathbb Q\), retaining \(K\) for the larger field.
All the hypotheses persist since embeddings repeat equally often.
For a \(K\)-subspace \(W\) in \(K^{k+m}\) take the nonzero exterior product \(w\) of a basis and define
\[
 h(W)=\mathbb E_\sigma\log\|w^\sigma\|_2+
       \frac1{[K:\mathbb Q]}\sum_{\mathfrak p}
                       \log\max_I|w_I|_{\mathfrak p}.                \tag{8}
\]
Use \(\log|a|_{\mathfrak p}=-\operatorname{ord}_{\mathfrak p}(a)\log N\mathfrak p\) at a finite prime, with absolute value zero at zero, in [the height convention of BGH21](../audits/literature/BGH21/Yin_U001.md#normalization).
The product formula applied to any nonzero coordinate proves nonnegativity and removes any common scalar.
Use the empty product for the zero subspace.

For subspaces \(U,W\) one has
\[
                  h(U+W)+h(U\cap W)\le h(U)+h(W).                    \tag{9}
\]
Use a basis \(c\) of the intersection, extended by lists \(u,w'\) respectively for \(U,W\).
At an infinite place first remove the components of these two lists in the span of \(c\).
The volume of the combined projected lists is at most the product of their volumes, since further orthogonal projection can only decrease volume.
This gives the required local inequality with the common factor from \(c\) on each side.
At a finite prime, use an invertible integral change of ambient coordinates with integral inverse over the local ring to put the span of \(c\) in the first coordinates.
Such a change follows by taking a vector divided by a coordinate of largest absolute value, clearing its other coordinates by row operations and continuing in the remaining coordinates.
The change preserves exterior maximum norms since it and its inverse have integral minors.
After removing the common determinant of \(c\), the local inequality is the ultrametric inequality for the minors of two lists combined, expanded along the first list.
Sum the local inequalities.

There are only finitely many subspaces of bounded height for fixed ambient dimensions and fixed \(K\).
Normalize an exterior coordinate to one.
The heights of the remaining entries are bounded by (8).
For an entry the norm of its denominator ideal is bounded, and multiplying by this positive integer clears the denominator since it annihilates the finite quotient by that ideal.
The archimedean absolute values are also bounded separately since the field is fixed.
Thus the resulting algebraic integers have bounded degrees and bounded integer minimal polynomial coefficients by elementary symmetric functions.
This gives only finitely many normalized exterior vectors and hence subspaces, as each subspace is the set of vectors whose exterior product with the given vector is zero.

<a id="choice"></a>
## A rational subspace selected using all embeddings

For two subspaces let
\[
        d(U,W)=\dim U+\dim W-2\dim(U\cap W).
\]
With \(U\) fixed this is submodular in \(W\).
Indeed the dimension term is modular and the sum of the intersections of \(U\) with two subspaces lies in its intersection with their sum.
Taking dimensions gives the required inequality, with the opposite sign for the dimension of the intersection.

Over all \(K\)-subspaces of \(K^{k+m}\) minimize
\[
       \Phi(W)=\mathbb E_{\tau\in\mathcal G}
            \left[d(W,\Gamma_{F^\tau})+ h(S_{-F^\tau}W)\right].       \tag{10}
\]
The minimum exists by finiteness at bounded height, using even just the term with \(\tau\) the identity.
Each shear is invertible, so (9) makes (10) submodular.
The sum and the intersection of two minimizers are again minimizers.
A minimizer of greatest dimension therefore contains all the others.
Every element of \(\mathcal G\) preserves the objective by permutation of the terms and invariance of (8).
Hence the greatest minimizer \(W\) is stable under \(\mathcal G\).
It has a rational basis because its unique reduced row echelon basis is fixed.

Use \(\Gamma_F\) as competitor.
For each \(\tau\), \(F-F^\tau\) is integral by (1).
The height of its graph is the mean of \(q\) over the embeddings by (4), since its graph has an integral exterior vector with a coordinate one.
The distance from \(\Gamma_F\) to \(\Gamma_{F^\tau}\) is twice the rank of the difference.
Apply (6), and use that \((\sigma,\sigma\tau)\) ranges uniformly over \(\mathcal G^2\) for independent uniform \(\sigma,\tau\).
For \(W\) rational all terms in its objective are equal.
This proves
\[
       d(W,\Gamma_F)+h(S_{-F}W)
           \le (1+4/\log2)D_F\le7\eta k.                             \tag{11}
\]

<a id="residues"></a>
## Volume with the rational residue conditions

Use the real subspace from a rational basis of \(W\).
Let \(D\) be its projection on the first \(k\) coordinates and \(V\) the space of \(y\) with \((0,y)\in W\).
Write \(b=\dim D\), \(v=\dim V\).
They satisfy
\[
                       b\ge(1-7\eta)k,\qquad v\le7\eta k               \tag{12}
\]
since projection is injective on the intersection with the graph and its kernel on \(W\) intersects the graph trivially.
Use the same subspaces over \(\mathbb C\) when needed.
There is a real linear map \(B:D\to V^\perp\) with
\[
                     W=\{(x,Bx+y):x\in D,\ y\in V\}.
\]
It is obtained by orthogonal projection of the second coordinate of a lift of \(x\).
Denote the projection onto \(V^\perp\) by \(\Pi\).

In \(W\) take the discrete subgroup of full rank
\[
           L=W\cap\{(x,y):x\in\mathbb Z^k,\ y-Rx\in\mathbb Z^m\}.
\]
Indeed \(S_{-R}L=S_{-R}W\cap\mathbb Z^{k+m}\), of full rank in the rational subspace \(S_{-R}W\) by clearing denominators of a basis.
Take \(w\) the exterior vector of a basis of \(L\) over \(\mathbb Z\).
The exterior vector \(S_{-R}w\), writing the shear also for its action on the exterior power, is integral and primitive.
For if its maximal minors all vanished modulo some prime, a nonzero combination modulo that prime of the corresponding basis vectors would be divisible by the prime in the ambient integer group.
Division would give another point in \(S_{-R}L\), contrary to the basis property.
Thus the exterior maximum norm is one at every finite prime.
By (1) the two shears \(S_{R-F}\) and \(S_{F-R}\) are integral.
It follows that the same finite norms of \(S_{-F}w\) are one.

Let \(\exp(a)\) be the Euclidean norm of the component of \(w\) with \(b\) coordinates from the first group and \(v\) from the second.
This component is unchanged under a shear on the second group.
Indeed no component with more than \(b\) first coordinates occurs.
The indicated component is nonzero by the definition of \(D,V\), and for \(S_{-R}w\) it has integer coordinates.
Consequently \(a\ge0\).
Using orthonormal bases of \(D,V\) for the graph description and a common scaling factor of modulus \(\exp(a)\) for \(w\), the Gram formula gives
\[
    \log\|S_{-F^\sigma}w\|_2
          =a+q\big(B-\Pi F^\sigma|_D\big).
\]
In fact the vertical components in \(V\) can be removed from the first \(b\) graph columns by the last \(v\) basis vectors.
This leaves the orthogonal sum of the new graph and \(V\).
The scale is determined by the unchanged component with \(b\) first coordinates.

It follows from (8), (11) and the finite norms that
\[
                   a+\mathbb E_\sigma q(B-\Pi F^\sigma|_D)
                            \le7\eta k.
\]
Among the embeddings in the first event of (2) choose one with \(q(B-\Pi F^\sigma|_D)\le14\eta k\), possible by the mean bound.
Equation (5) now gives
\[
                          a\le7\eta k,\qquad q(B)\le30\eta k.         \tag{13}
\]
The second bound uses contraction under restriction and projection.

<a id="volume"></a>
## Finding two points in one box

Put \(t=8,\ u=1/256\), and scale the first group of coordinates by \(1/t\) and the second by \(1/u\).
Denote this map by \(J\).
The volume of a fundamental parallelepiped of \(JL\) in \(JW\), computed from the scaled graph, has logarithm
\[
 \log\operatorname{vol}(JL)
       =a-b\log t-v\log u+q((t/u)B)
       \le7\eta k-(1-7\eta)k\log 8+
             7\eta k\log256+2048^2\cdot30\eta k
       <-k\log 7.                                                    \tag{14}
\]
Here we used (5), (12) and (13).
The mean of
\(\sum_{\ell\in JL}\exp(-\pi\|z+\ell\|_2^2)\)
over a uniform translate \(z\) in a fundamental parallelepiped exceeds \(7^k\).
Indeed the integral of the sum is one by tiling \(JW\) and using the Gaussian integral in orthonormal coordinates.

Suppose (3) fails.
In any translate of \(L\), partition each first coordinate into half-open intervals \([2j,2j+2)\) and each second coordinate into half-open intervals \([(j-1/2)/16,(j+1/2)/16)\), for integers \(j\).
There is at most one point of the translate in each product box.
Two such points would differ by \((x,y)\in L\) with ternary \(x\) and \(\|y\|_\infty<1/16\).
If \(x\ne0\) this gives (3), and otherwise \(y\) is integral and hence zero.

Sum the supremum of the scaled Gaussian over the boxes in the original coordinates.
For one first coordinate the sum of suprema is at most
\[
           2+2\sum_{j\ge1}e^{-\pi(2j/t)^2}\le 2+t/2=6
\]
by comparison with the integral.
For one second coordinate it is at most
\[
            1+2\sum_{j\ge1}e^{-\pi(16(j-1/2))^2}<1.01 ,
\]
using \(16(j-1/2)\ge8j\).
The resulting bound on the Gaussian sum in every translate of \(JL\) is \(6^k(1.01)^{4k}<7^k\), contradicting (14) and the mean calculation.
This proves (3).

The relation concerns the original rational classes modulo one.
It need not be an exact zero, and this result constructs no rational matrix with small Fourier norm.

## Assessment history

### Decision signed-column-relation

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:17 |
| status | proved |
| reason | I adopt (1)–(14) after R2936. I checked the Galois invariance of the objective with a translated height, the rational subgroup with the specified residues, and the normalization of its volume by a primitive exterior vector. The argument selects one embedding only after estimating the common rational component. It does not impose a field degree bound or recover a full rational lift of bounded norm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C939 v3](#statement) | A typical small graph volume and small mean log volumes for differences of conjugates imply a nonzero signed relation within one sixteenth of an integer in every row. |
| argument | [Graph volumes](#graphs) | Gram expansion, rank and scaling. |
| argument | [Subspaces](#height) | Submodular height and finiteness for the fixed field. |
| argument | [Greatest minimizer](#choice) | Invariant objective and rational descent. |
| argument | [Finite places](#residues) | Primitive exterior vector and real volume with the prescribed residues. |
| argument | [Box count](#volume) | Anisotropic scaling and a signed relation. |
| dependency | [Kni14](../audits/literature/Kni14/readme.md#edition) | Gram expansion by minors. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Height and prime ideal exponents. |
| support | [C926 v2](Yin_C_G0926_v2.md#window) | Greatest minimizer for a finite list, with the PR26 orbit argument adapted here using heights. |
| support | [C939 v2](Yin_C_G0939_v2.md#statement) | Earlier rational recovery at bounded relative degree. |
| review | [R2936](../audits/reviews/Yin_R_G2936_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-signed-column-relation)
