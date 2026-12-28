---
author: Yin
---

# Which fixed pairs of involutions permit small cost?

<a id="question"></a>
## The two fixed lattices

On 28 December 2026 UTC I tested [fixed integral pairs in S40](../strategies/Yin_S_G0040.md#large-minors) in working draft D68 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a small cost can coexist with positive measure when the integral involutions themselves are prescribed.
I find a Jordan block criterion and the exact infimum at each feasible pair.
One can even prescribe the residue classes of both the form and the functional modulo any integer if these classes have a feasible integral representative.
The [complementary lattice case](#blocks) already permits every monic reciprocal integral polynomial of positive even degree with constant term one.
The remaining problem is to choose a trace polynomial whose reciprocal lift has arbitrarily small positive measure.

<a id="criterion"></a>
## A criterion for a prescribed pair

Fix integral involutions \(S,T\) in dimension \(d\), allowing the identity, and put \(A=ST\).
Call \(H,v\) feasible if \(H\) is symmetric positive definite and integral, \(v\in\mathbb Z^d\), and
\[
 S^\top H S=H,\qquad T^\top(H+vv^\top)T=H+vv^\top.
\]
Write \(c(H,v)=\tfrac12\log(1+v^\top H^{-1}v)\) and \(\mu=m(\chi_A)\) for the total logarithmic Mahler measure with multiplicity.
Feasibility is equivalent to both of the following conditions on the complex Jordan form of \(A\).

1. Each eigenvalue of modulus greater than one has geometric multiplicity one.
2. Each eigenvalue of modulus one has at most one Jordan block of size at least two.

At a feasible pair, the infimum of \(c(H,v)\) is \(\mu\), even using only [common lists](Yin_C_G0958_v1.md#columns) with primitive \(v\) when \(\mu>0\).
In particular, for any feasible data of positive measure a common list for the *same* involutions has strictly smaller cost, by the [strict inequality for rational data](Yin_C_G0958_v1.md#bound).
This can change both \(H\) and \(v\), and places no upper bound on the new minors or the list length.
The [two different lists in C958 v2](Yin_C_G0958_v2.md#tree) address common presentation for the original data.

For necessity let \(w=T^\top v\).
With \(*\) denoting conjugate transpose,
\[
                 A^*HA-H=vv^\top-ww^\top.                              \tag{1}
\]
On \(L_\lambda=\ker(A-\lambda I)\) for \(|\lambda|>1\), the left side is positive definite, proving the first condition.
For \(|\lambda|=1\), the restrictions of \(v^\top,w^\top\) to \(L_\lambda\) agree up to a scalar of modulus one, since their squared absolute values agree.
If \(y\in L_\lambda\) and \(v^\top y=0\), (1) gives \(y^*H(A-\lambda I)=0\).
Thus \(v^\top\) is injective on
\(L_\lambda\cap\operatorname{im}(A-\lambda I)\), whose dimension counts the blocks of size at least two.

<a id="splitting"></a>
## A cyclic summand and a finite group

For sufficiency work in the rational space \(V\) of columns representing linear functionals.
Put \(B=A^\top=T^\top S^\top\), so either transposed involution conjugates \(B\) to \(B^{-1}\).
We need a rational splitting \(V=W\oplus U\) stable under both transposed involutions, with \(B\) cyclic on \(W\) and of finite order on \(U\).
A zero summand is allowed.

Each monic irreducible factor of \(\chi_B\) has absolute constant term one.
If any root has modulus different from one, some root is exterior, so every root of this factor has geometric multiplicity one by conjugacy.
For the remaining irreducible factors, let \(E\) be the sum of their ordinary eigenspaces, taken together over \(\mathbb Q\) by using the kernel of the product of those distinct factors at \(B\).
Then \(B\) acts on \(E\) with bounded positive powers since it is semisimple there with spectrum on the circle.
These powers preserve the full lattice \(E\cap\mathbb Z^d\) in \(E\), so only finitely many occur.
Choose \(r\ge1\) with \(B^r=I\) on \(E\), and put \(N=B^r-I\).
We have \(E=\ker N\) since all roots of unity belong to the second group of factors.

Both \(E\) and \(NV\) are stable under the two involutions by inversion.
On \(E\) and on \(V/NV\) the group they generate is finite, since their product has order dividing \(r\).
Choose an invariant complement \(U\) of \(E\cap NV\) in \(E\), then take \(W\) to be the preimage of an invariant complement of the image of \(U\) in \(V/NV\).
The complements exist by averaging rational inner products over these finite groups.
This gives \(V=W\oplus U\) and \(E\cap W=E\cap NV\).
For each root of unity the dimension of its eigenspace in \(E\cap NV\) counts the nontrivial Jordan blocks, since \(X^r-1\) has simple roots.
The two conditions therefore give at most one block for every eigenvalue of \(B|_W\), as required.

<a id="orbit"></a>
## Centering a single orbit

Suppose \(W\ne0\).
For each eigenvalue \(\lambda\) of \(B|_W\) use the one-dimensional quotient
\(J_\lambda=W_\mathbb C/(B-\lambda I)W_\mathbb C\).
The involutions exchange the quotients for \(\lambda\) and \(\lambda^{-1}\).
At \(1\) their signs agree and at \(-1\) they differ because their product is \(B\).
These signs are taken on the generating quotients even for repeated roots, so the lengths of the blocks impose no additional choice.
Consequently one can choose \(R\in\{S^\top,T^\top\}\) and \(\epsilon=\pm1\) so that \(R\) has sign \(\epsilon\) on every present quotient at \(1,-1\).

The rational \(\epsilon\)-eigenspace of \(R\) in \(W\) has nonzero image in each \(J_\lambda\) after complexification.
At an inverse pair of distinct eigenvalues, take a vector in the first generalized eigenspace with nonzero image and add \(\epsilon\) times its image under \(R\).
At a self-inverse eigenvalue the projection \((I+\epsilon R)/2\) preserves the image in the quotient.
Avoiding finitely many proper subspaces, choose a rational vector in this eigenspace with all quotient images nonzero.
It is cyclic for \(B|_W\), since it generates every single block after projection by polynomials in \(B\).
Scale it to a primitive integral vector \(x\) and put \(x_j=B^jx\) for \(j\in\mathbb Z\).

For large \(k\) take the following list of consecutive columns and one more column \(v_k\).
\[
\begin{array}{c|c|c}
 R & \text{list indices} & v_k\\ \hline
 T^\top & -k,\ldots,k-1 & x_k\\
 S^\top & -k,\ldots,k & x_{k+1}
\end{array}
\]
In the first row \(S^\top,T^\top\) send index \(j\) to \(-1-j,-j\), respectively, with sign \(\epsilon\).
In the second row they send it to \(-j,1-j\) with the same sign.
Thus \(S^\top\) permutes the list up to signs, and \(T^\top\) does so after adjoining \(v_k\).
Adjoin to the original list the finite group orbits of an integral spanning set of \(U\), labelled separately.
The sum \(H_k\) of the outer products of all original columns is positive definite for large \(k\), and \(v_k\) is primitive since \(B\) is unimodular.

In a column basis adapted to \(W\oplus U\), the two Gram sums separate and the \(U\) part cancels in the cost ratio.
In \(W\) use the first \(\dim W\) consecutive columns as a basis.
The remaining columns are power remainders for \(\chi_{B|_W}\), an integral reciprocal or antireciprocal unit polynomial by the rational invariant lattice and inversion.
The [Gram ratio limit in C958 v1](Yin_C_G0958_v1.md#chain) therefore gives
\[
        c(H_k,v_k)\longrightarrow m(\chi_{B|_W})=\mu .
\]
This change of basis is only for evaluating the ratio.
The construction used integral columns throughout and needs no integral splitting of the ambient lattice.
If \(W=0\), take just the finite orbits and \(v=0\).
The [lower bound of C958 v1](Yin_C_G0958_v1.md#bound) proves the stated infimum.

<a id="residues"></a>
## Preserving feasible residue classes

Let \(H_0,v_0\) be any integral feasible data and \(q\ge1\) any integer.
Then the infimum is still \(\mu\) with both \(H\equiv H_0\) and \(v\equiv v_0\pmod q\).
One can also keep the greatest common divisor of the entries of \(v\) unchanged.
This assertion does not require the new data to have a common list.

We first show that for these data one can use \(W=\mathbb Q[B]v_0\) in the [splitting](#splitting).
Over \(\mathbb C\), let \(V_\lambda\) be the generalized \(\lambda\)-eigenspace of \(B\).
The quotient \(V_\lambda/(B-\lambda I)V_\lambda\) identifies by the bilinear pairing with the dual of \(L_\lambda\) above, since \(B-\lambda I\) is the transpose of \(A-\lambda I\) and invertible on every other generalized eigenspace.
Use subscripts \(\lambda\) for the corresponding generalized eigenspace components.
The complexification of \(W\) contains each \((v_0)_\lambda\) by polynomial projection.

For each exterior eigenvalue the restriction of \(v_0^\top\) to \(L_\lambda\) is nonzero by (1).
The same holds throughout its rational conjugacy class, so the component generates the entire block there.
For a root of unity with a block of size at least two, the restriction is nonzero on the bottom eigenvector of that block by [necessity](#criterion).
Thus the component has a nonzero coordinate at the generating end of the corresponding block of \(B\).
Applying \(B-\lambda I\) and its powers generates the full space \((B-\lambda I)V_\lambda\), since all other blocks have size one.
For a semisimple root of unity this last space is zero.
It follows that \(NW=NV\), since \(N=B^r-I\) acts invertibly on the noncyclotomic part and as \(B-\lambda I\) times an invertible polynomial in \(B\) on each root of unity part.

On each root of unity quotient, \(T^\top v_0\) has image proportional to that of \(v_0\) by (1).
Thus the corresponding component of \(T^\top v_0\) lies in \(W_\mathbb C\) because this space contains \((v_0)_\lambda\) and \((B-\lambda I)V_\lambda\).
Since it also contains the noncyclotomic part, \(T^\top v_0\in W\) by rationality.
Inversion now makes \(W\) invariant under both transposed involutions.
Since \(NW=NV\), we have \(W+E=V\).
Take an invariant complement \(U\) of \(E\cap W\) in \(E\).

If \(B\) has finite order, adding large multiples of \(q\) times a positive integral form invariant under both involutions to \(H_0\) gives the result with \(v=v_0\).
Such a form is obtained by summing a Euclidean form over the finite group.
Otherwise \(W\ne0\) and the [centered orbit](#orbit) gives \(H_k,v_k\) with \(v_k\in W\).
The next step permits the cross term between \(v_0\) and \(v_k\).

<a id="cross"></a>
### Solving for a symmetric cross term

Every symmetric tensor \(D_0\in\operatorname{Sym}^2 W\) is a sum of tensors fixed by \(S^\top\) and \(T^\top\), respectively.
Here a tensor is represented by a symmetric matrix, so the action of \(S^\top\) is \(F\mapsto S^\top F S\).
Indeed an annihilator of the sum would be a symmetric bilinear form \(b\) on \(W\) changing sign under both involutions.
This follows by applying the annihilator to the two averaging projections.
Such a form is invariant under \(B\).
On the [cyclic vectors](#orbit) it satisfies
\[
 b(x_i,x_j)=-b(x_{-i},x_{-j})=-b(x_j,x_i),
\]
using \(Rx=\epsilon x\) and then shifting both indices by \(i+j\).
Symmetry forces \(b=0\), proving the assertion over \(\mathbb Q\).

For \(D_0=v_0v_k^\top+v_kv_0^\top\), negate the first summand in the asserted decomposition to obtain a rational symmetric matrix \(F\) fixed under \(S^\top\) with \(F+D_0\) fixed under \(T^\top\).
Then
\[
          v=v_0+t v_k,\qquad H=H_0+tF+t^2H_k
\]
satisfy both invariances exactly.
Take \(t\) through positive multiples of \(q\) times a common denominator of \(F\), so these data are integral with the required residues.
For fixed \(k\), the pair \((H/t^2,v/t)\) tends to \((H_k,v_k)\), proving \(H>0\) eventually and \(c(H,v)\to c(H_k,v_k)\) by scale invariance.
One can take arbitrarily large \(k\) with \(v_k\) independent of \(v_0\), since two consecutive \(v_k\)'s span two dimensions by cyclicity and the infinite order of \(B|_W\).
Put \(g=\gcd(v_0)>0\) and choose a nonzero two-row minor \(a\) of \([v_0/g\ \ v_k]\).
Also impose \(g|a|\mid t\).
Any prime dividing all coordinates of \(v/g\) would divide \(a\) by taking the same minor against \(v_k\), hence divide all coordinates of \(v_0/g\), a contradiction.
Choosing \(k\) first and \(t\) second proves the assertion, with no bound on the size of the entries.

<a id="blocks"></a>
## Complementary integral fixed lattices

In a basis of the two fixed lattices with ranks \(a,b\) and direct sum \(\mathbb Z^{a+b}\), write
\[
 S=\begin{pmatrix}I&C\\0&-I\end{pmatrix},\qquad
 T=\begin{pmatrix}-I&0\\D&I\end{pmatrix},\qquad v=\binom uz ,
\]
where \(C,D\) are integral.
These shapes follow because each involution acts by minus the identity modulo its fixed lattice.
With \(P=H_{11}\) and \(Q=(H+vv^\top)_{22}\), the two equations and positivity are equivalent to
\[
 H=\begin{pmatrix}P&PC/2\\C^\top P/2&Q-zz^\top\end{pmatrix},\quad
 QD=C^\top P+2zu^\top,\quad
 P>0,\quad Q-zz^\top-C^\top PC/4>0 .
\]
Indeed invariance makes the two involutions self-adjoint in their respective metrics and the last condition is the Schur complement.
In integral data \(PC\) and \(QD\) must both be even.
The [residue assertion](#residues) approximates the cost with these constraints simultaneously, once a feasible residue class is given.

Take \(a\le b\), and set \(F(Y)=\det(YI_a-CD)\).
The Schur complement of \((X+1)I_b\) in \(XI-ST\) gives
\[
 \chi_A(X)=(X+1)^{b-a}X^a F(X+2+X^{-1}),\qquad
 \det(I-A)=2^{b-a}F(4).
\]
For \(b<a\) interchange the block sizes and use \(DC\), by interchanging the involutions and conjugating their product.
Thus positive measure is equivalent to a zero of \(F\) outside \([0,4]\), and the [negative determinant test](Yin_C_G0958_v1.md#sign) requires \(F(4)<0\).
If \(F(4)\ne0\) the sign is determined by the parity of the number of real zeros above four, with multiplicity.

For any monic integral \(F\) of degree \(n\ge1\), set \(a=b=n\), \(C=I_n\), and let \(D^\top\) be multiplication by \(Y\) on \(\mathbb Z[Y]/(F)\) in the ascending power basis.
Take \(x=(e_1,0)^\top\) in the two blocks of the dual lattice.
Then \(T^\top x=-x\) and
\[
 B+B^{-1}+2I=\operatorname{diag}(D^\top,D^\top),\qquad
 Bx=((D^\top-I)e_1,e_1)^\top .
\]
The integral span of the orbit contains the whole first block by applying powers of the displayed diagonal matrix to \(x\).
Subtracting first-block vectors from \(Bx\) and repeating gives the second block.
The first \(2n\) consecutive powers applied to \(x\) already give a lattice basis by Cayley–Hamilton and unimodularity.
Thus the even row of the [orbit construction](#orbit) works on the prescribed lattice with primitive \(v_k\), allowing arbitrary multiplicities in \(F\).

Every monic reciprocal integral polynomial of degree \(2n\) and constant term one has this form, since after division by \(X^n\) its symmetric Laurent terms \(X^j+X^{-j}\) are monic integral polynomials in \(X+X^{-1}\) for \(j\ge1\) by the two-step recurrence.
Consequently the infimum of the positive costs with an exterior eigenvalue in this complementary family equals the [unrestricted positive measure infimum](Yin_C_G0958_v1.md#contract), using the irreducible reciprocal reduction there.
An exterior eigenvalue with cost tending to zero in this family would therefore settle the full problem.

<a id="signs"></a>
### Changing signs without losing the integral splitting

For \(C=I_n\), replace \(S\) by \(-S\) and use the unimodular basis change
\[
 L=\begin{pmatrix}I&0\\-2I&-I\end{pmatrix}=L^{-1}.
\]
Multiplication gives the same block pattern with \(C'=I_n\) and \(D'=4I_n-D\).
The data \(L^\top H L,L^\top v\) preserve the cost, while \(\chi_A(X)\) changes to \(\chi_A(-X)\).
A negative value at either endpoint therefore suffices for a negative determinant after choosing the sign of the first involution.
For the [degree-ten example](../ledger/Yin_L_G0462_v150.md#lehmer) the endpoint values at \(1,-1\) are \(-1,1\), respectively.
Here both \(D\) and \(4I-D\) are unimodular and the two signs occur at each sufficiently long length with identical cost.
Since neither endpoint is a root, either row in the [orbit construction](#orbit) is available, and one can change the sign after constructing the list of the chosen length.
This example has fixed positive measure.
If both endpoint values are positive, this operation cannot produce a negative sign.

<a id="gluing"></a>
## Restrictions modulo two on the involutions

For any integral involution \(R\) on a lattice \(L_0\), put \(r_R=\operatorname{rank}_{\mathbb F_2}(R-I\bmod 2)\).
The index of the sum of its two eigenlattices is \(2^{r_R}\).
Indeed \((R-I)y\in 2L_0\) is equivalent to both \((I+R)y/2\) and \((I-R)y/2\) belonging to the lattice.
In the complementary basis \(r_S,r_T\) are the ranks of \(C,D\) modulo two.
For the preceding companion family these are \(n\) and at least \(n-1\), since the first \(n-1\) columns of \(D^\top\) are consecutive basis vectors.

In fact almost maximal ranks are necessary on the part with noncyclotomic spectrum along any sequence with \(\mu\to0^+\).
Let \(L_0\) now be the intersection of \(\mathbb Z^d\) with the sum of the rational primary spaces of all noncyclotomic irreducible factors of \(\chi_A\), and put \(l=\operatorname{rank}L_0\).
Inversion preserves this collection, so both involutions preserve \(L_0\).
Use \(r_S,r_T\) on this lattice.
Both ranks are at most \(l/2\) since the reductions of \(S-I,T-I\) square to zero.
Writing \(A_0=A|_{L_0}\), we have
\[
 (l-r_S-r_T)\log2\le\log|\det(I+A_0)|.
\]
Indeed \(I+A=S(S+T)\) has rank at most \(r_S+r_T\) modulo two on \(L_0\), so row reduction makes at least \(l-r_S-r_T\) rows even.
The determinant is nonzero.

For each noncyclotomic factor \(p\) of degree \(s\) and \(j=\lceil\sqrt s\rceil\), take the [normalized confluent determinant](Yin_C_G0230_v1.md#direct-confluent-vandermonde) on its simple roots and the node \(-1\) of multiplicity \(j\).
Its absolute value is \(|\operatorname{disc}p|^{1/2}|p(-1)|^j\).
With \(h=s+j\), each root column has norm at most \(\sqrt h\max(1,|\alpha|)^{h-1}\), and the column for derivative order \(i\) at \(-1\) has norm at most \(h^{i+1/2}\).
Hadamard's inequality gives
\[
 j\log |p(-1)|\le (h-1)m(p)+\tfrac12(s+j^2)\log h.
\]
Each such \(p\) has positive measure by the bounded powers argument for its companion matrix.
The least \(s\) tends to infinity, since for bounded degree and bounded measure only finitely many monic integer polynomials occur by the elementary symmetric coefficient bounds.
Hence \(\log|p(-1)|=o(s)\) uniformly, and summing with multiplicities gives \(r_S,r_T=l/2-o(l)\).
The ambient ranks are at least these ranks by saturation of \(L_0\), but arbitrary cyclotomic padding can change the ambient proportions.

If either involution is the identity modulo two on \(L_0\), then \(A_0^2\equiv I\bmod2\) and \(A_0^4\equiv I\bmod4\).
Consequently
\[
             4^l\le|\det(A_0^4-I)|\le2^l\exp(4\mu).
\]
This excludes a split eigenlattice for either involution in any shrinking family.
The almost maximal ranks in the companion construction explain why the same argument gives no general obstruction for complementary fixed lattices.
The approximation keeps the spectrum fixed throughout.
It supplies no sequence of integral blocks of unbounded dimension with an exterior root and verified positive total logarithmic measure tending to zero.

## Assessment history

### Decision fixed-pair

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:44 |
| status | proved |
| reason | I accept the Jordan criterion, approximation results and arithmetic tests after the independent check of both the cyclic summand and the tensor argument. Approximation with prescribed residues does not assert a simultaneous common list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed pair](#criterion) | Feasibility, infimum and common lists for the same two lattice involutions. |
| argument | [Necessity](#criterion) | The defect on eigenspaces and the generating end of each Jordan block. |
| argument | [Splitting](#splitting) | Invariant splitting into a cyclic space and a finite group action. |
| argument | [Orbit](#orbit) | Centering the list with the two signs at the self-inverse eigenvalues. |
| statement | [Prescribed residues](#residues) | Simultaneously preserving the two congruences and the content of the functional. |
| argument | [Cyclic summand](#residues) | Using the orbit of the given functional with an invariant complement. |
| argument | [Cross term](#cross) | Symmetric tensor decomposition, positivity, approximation and content. |
| statement | [Complementary lattices](#blocks) | Block tests and realization of the unrestricted infimum. |
| argument | [Companion construction](#blocks) | Gram equations, invertibility at the endpoint and a cyclic integral basis. |
| argument | [Changing signs](#signs) | Integral equivalence, the example and the limits of the sign choice. |
| argument | [Reduction modulo two](#gluing) | Two rank restrictions on the noncyclotomic part. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#statement) | Notation for the forms and the cost. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#bound) | Lower bound with strictness at positive measure for rational data. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Common list convention. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#chain) | Gram ratio for the cyclic summand with multiplicities. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#sign) | Endpoint sign test for comparison. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#contract) | Reduction to even degree reciprocal polynomials for the infimum. |
| dependency | [C958 v2](Yin_C_G0958_v2.md#tree) | Comparison only with the issue of preserving the original data. |
| dependency | [C230 v1](Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized confluent determinant for a multiple node. |
| support | [L462 v150](../ledger/Yin_L_G0462_v150.md#lehmer) | The explicit polynomial for the sign example. |
| review | [R2465](../audits/reviews/Yin_R_G2465_v1.md#finding) | Isolated independent review of the revised text and the stated interfaces including multiplicities, parity and integral constraints. |

## Current assessment

[Selected decision](#decision-fixed-pair)
