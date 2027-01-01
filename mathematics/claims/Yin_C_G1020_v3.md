---
author: Yin
---

# Integral Lorentz isometries and the size of the spatial block after stabilization

<a id="origin"></a>
## How much can an added cycle help?

On 31 December 2026 UTC I developed this argument for Sheng Yin in [the investigation of the spatial entries](../strategies/Yin_S_G0084.md#bounds) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [odd skew pencil](Yin_C_G1020_v1.md#statement) gives an integral polynomial before its roots are specified.
The [bound in terms of its interior](Yin_C_G1020_v2.md#statement) motivates the inverse question of choosing coordinates and additional factors of measure zero for a given spectrum.
The proof below uses the pencil identities and root count in C1020 v1 and is independent of the bound in C1020 v2.

The main agent supplied the reverse Cayley observation and the characteristic vector for the application of Gross and McMullen.
I use their realization theorem for that application and give project deductions for the dimension bound, necessary spectral conditions and examples.
The dimension argument follows the added orthonormal vectors in an arbitrary integral Lorentz basis.
Within each group of equal time coordinates, pairwise differences have squared length two.
In a large group each vector is a common vector plus a signed spatial coordinate vector.
The two cases of the proof depend on how often that common vector is null.

<a id="statement"></a>
## Bounds with a negative signed cycle and with prescribed factors

Use the lattice \(\mathbb Z^{n+1}\) with form \(\langle x,y\rangle=x^\top Dy\), where \(D=\operatorname{diag}(-1,I_n)\) and \(n\ge1\).
An integral Lorentz basis is a lattice basis with this Gram matrix.
Write
\[
 A=\begin{pmatrix}0&v^\top\\-v&C\end{pmatrix},\qquad T=DA,\qquad
 P(z)=2^{-n}\det((z+1)D+(z-1)A),\qquad h=2^{-n}\det(D+A).
\]
There is a bijection between integral skew-symmetric \(A\) with every off-diagonal entry odd and \(h=1\), and integral isometries \(M\) with \(\det(I-M)=-2\).
The formulas are
\[
 T=2(I-M)^{-1}-I,\qquad M=I-2(I+T)^{-1},
 \qquad P(z)=\det(zI-M).                                             \tag{1}
\]
In this case \(P\) is monic and its roots off the circle are a simple pair \(\lambda,\lambda^{-1}\) with \(\lambda>1\).
Put \(r=(\lambda+1)/(\lambda-1)\) and take any \(K\ge1\) with \(\max_{i,j}|C_{ij}|\le K\).
For every unit-circle eigenvalue \(e^{i\theta}\) and for \(0<x<1\), \(u=(1-x)/(1+x)\), we have
\[
 \begin{aligned}
 r&\le nK+\sqrt3(1+nK),&
 |\cot(\theta/2)|&\le nK+\sqrt3(1+nK),\\
 |P(x)|&\ge\frac{1+x^n}{1+u}\,
              \frac{|1-r^2u^2|}{1+u^2K^2n^2}.
 \end{aligned}                                                       \tag{2}
\]
Both the bound for \(r\) and the estimate on the interval hold even in the absence of unit-circle eigenvalues.

Let \(L_0\) be an integral lattice of rank \(d\) with one negative and \(d-1\) positive directions and let \(M_0\) be an integral isometry with \(\det(I-M_0)=-1\).
On \(\mathbb Z^\ell\) with its positive standard form, a negative signed cycle \(Q_\ell\) cyclically permutes the \(\ell\ge1\) coordinate vectors with signs of product \(-1\).
Consider the orthogonal direct sum over the integers
\[
             (L_0,M_0)\ \perp\ (\mathbb Z^\ell,Q_\ell).
\]
Suppose it admits an integral Lorentz basis with \(\max|C_{ij}|\le K\) in (1) and \(1<\lambda\le\Lambda\), where \(\Lambda>1\).
There is a constant \(B(K,\Lambda)\) such that the same \((L_0,M_0)\) still has a presentation with this bound on the spatial block after replacing the cycle by one of length
\[
                       1\le\ell'\le\min\{\ell,B(K,\Lambda)d\}.         \tag{3}
\]
In fact one can delete just the added unit vectors of time coordinate zero.
The bound is uniform as \(\lambda\) decreases to one.

For \(S(z)=\det(zI-M_0)\) the resulting necessary conditions include
\[
 |\cot(\theta/2)|\ll_{K,\Lambda}d
 \quad(S(e^{i\theta})=0),\qquad
 |S(x_0)|\gg_{K,\Lambda,x_0}d^{-2}
 \quad(0<x_0<1/\Lambda).                                             \tag{4}
\]
Here a Salem polynomial is a monic irreducible reciprocal integer polynomial with exactly two roots off the unit circle, both real and positive.
Every such polynomial of degree \(d=8k+2\), \(k\ge0\), with \(S(1)=-1\) and \(S(-1)=1\) admits the [even lattice realization with a negative cycle](#realization) used here.
This existence statement places no bound on \(K\).

For comparison, for every \(j\ge5\) put
\[
 \begin{aligned}
 F_j(z)&=z^{j-2}(z^3-4z^2+3z-1)+1-4z+3z^2-z^3,\\
 G_j(z)&=F_j(z)\Phi_6(z)^{4j},\qquad \Phi_6(z)=z^2-z+1 .
 \end{aligned}
\]
Both have presentations (1).
The exterior roots \(\lambda_j\) are the same for the two polynomials at each \(j\), are distinct Salem numbers of degree at least four and lie in \((3,7/2)\).
Their total logarithmic measures satisfy \(m(F_j)=m(G_j)=\log\lambda_j\).
The polynomial \(F_j\) has a presentation with \(K=1\).
Every presentation (1) of \(G_j\) satisfies
\[
                         K\gg (4/3)^{2j}/j .                          \tag{5}
\]
The implied constant in (5) is absolute.
The prescribed factors in \(G_j\) are essential to this comparison.
For a fixed even realization of \(S\) as above, [adjoining an increasing number of the order-six summands](#limits) also forces unbounded spatial entries even with a freely chosen direct negative cycle.

<a id="cayley"></a>
## The sign of the determinant and integrality in both directions

For skew \(A\) the identity \(T^\top D=-DT\) gives
\((T-I)^\top D(T-I)=(T+I)^\top D(T+I)\).
When \(h=1\), \(\det(I+T)=\det D\det(D+A)=-2^n\).
The matrix \(M=(T-I)(T+I)^{-1}\) is therefore an isometry.
Every entry of \(I+T\) is odd, so each minor of order \(n\) is divisible by \(2^{n-1}\) by subtracting one row from the others in the minor.
The cofactor formula gives \(2(I+T)^{-1}\) integral, and
\(\det(I-M)=2^{n+1}/(-2^n)=-2\).

Conversely, take an integral isometry with this last determinant.
The matrix \(T=(I+M)(I-M)^{-1}\) is skew-adjoint for \(D\), since multiplying \(T^\top D+DT\) on the left by \((I-M)^\top\) and on the right by \(I-M\) gives \(2(D-M^\top DM)=0\).
Thus \(A=DT\) is skew and \(I+T=-\operatorname{adj}(I-M)\) is integral.
Modulo two, \(I-M\) is singular and its adjugate has rank at most one.
Indeed, rank at most \(n-1\) makes all cofactors zero, and at rank \(n\) the adjugate has image in a one-dimensional kernel.
The diagonal of \(I+T\) consists of ones since \(DT\) is skew.
Over \(\mathbb F_2\) a rank-one matrix with this diagonal has every entry one.
This gives the required odd entries and
\[
                  \det(D+A)=-\det(I+T)=-2^{n+1}/(-2)=2^n .
\]
The transformations in (1) are inverse, and
\[
 (z+1)I+(z-1)T=2(zI-M)(I-M)^{-1}
\]
gives the characteristic polynomial with positive leading coefficient after multiplying by \(2^{-n}\det D\).
We use the [complete root count in C1020 v1](Yin_C_G1020_v1.md#roots) at \(h=1\).

<a id="estimates"></a>
## The displacement of the time vector

Let \(e_0,e_1,\ldots,e_n\) denote the given Lorentz basis, with \(e_0\) the time vector.
Use the Euclidean norm for coordinate columns and the induced operator norm for matrices.
On a positive subspace the norm from the Lorentz form will be written \(|y|_+=\sqrt{\langle y,y\rangle}\).
Put
\[
 B_0=I+C,\qquad R=I-2B_0^{-1},\qquad
 w=B_0^{-1}v,\qquad \eta=(rI+C)^{-1}v,\qquad q=2^{1-n}\det B_0 .
\]
By the [index formula](Yin_C_G1020_v1.md#index) and the [identities up to (10) in C1020 v1](Yin_C_G1020_v1.md#chains) with \(t=1/r\) and \(h=1\), \(q\) is a positive integer and
\[
 v^\top w=\|w\|^2=1+2/q,\qquad
 v^\top\eta=r,\qquad \|\eta\|=1,\qquad
 \|\eta-w\|^2=2/(\lambda q).                                         \tag{6}
\]
The scalar left after eliminating \(B_0\) in \(I+T\) is \(1-v^\top w=-2/q\).
Since \(v^\top B_0^{-1}=w^\top B_0^\top B_0^{-1}=-w^\top R\), block inversion in (1) gives
\[
 M=\operatorname{diag}(1,R)+q\binom{1}{w}
                  \begin{pmatrix}1&-w^\top R\end{pmatrix},\qquad
 Me_0=(p,qw),\qquad p=q+1 .                                         \tag{7}
\]
In particular \(qw\) is integral.
We have
\[
 \|v\|\le\sqrt3(1+nK),\qquad
 r-1\le 2/q+\sqrt{2/(\lambda q)}\,\|v\|,\qquad
 q\ll_\Lambda\|v\|^2\quad(\lambda\le\Lambda).                         \tag{8}
\]
The first bound uses \(v=B_0w\) and \(\|C\|_{\rm op}\le nK\).
The second follows by subtracting the first two scalar products in (6).
For the last use \(r-1\ge2/(\Lambda-1)\), absorbing bounded \(q\) since \(\|v\|\ge1\).

The eigenvalues of \(T\) corresponding to \(\lambda,\lambda^{-1}\) are \(-r,r\).
On \(e^{i\theta}\ne1\) the eigenvalue is \(i\cot(\theta/2)\).
Since \(\|T\|_{\rm op}\le\|v\|+\|C\|_{\rm op}\), this proves the first line of (2).

The eigenvectors of \(M\) for \(\lambda,\lambda^{-1}\) are real null vectors.
Two independent null vectors cannot be orthogonal in this signature, as follows by equality in the Euclidean scalar product bound for their spatial parts.
They span a plane of signature \((1,1)\) and its orthogonal complement is positive and invariant under both \(M\) and \(T\).
The isometry \(M\) preserves the future cone, since it scales a future null eigenvector by a positive number.
Indeed the scalar product with that eigenvector is negative on future timelike vectors and positive on past timelike vectors.
The inverse also preserves the future cone.
On the plane \(T^2=r^2I\), so \(\langle Ty,Ty\rangle=-r^2\langle y,y\rangle\) there.
For any timelike \(y\), splitting it over the plane and its positive complement gives
\[
                        \langle Ty,Ty\rangle\ge-r^2\langle y,y\rangle .
                                                                        \tag{9}
\]

<a id="values"></a>
## A lower bound inside the unit interval

For \(u=(1-x)/(1+x)\), factor \(1+x=2/(1+u)\) out of the pencil and eliminate the spatial block.
In the notation of [C1020 v1, (8)–(9)](Yin_C_G1020_v1.md#roots), this gives
\[
 P(x)=-\frac{2}{(1+u)^{n+1}}\det(I+uC)(1-f(u)),\qquad
 f(u)=\sum_\theta\frac{c_\theta u^2}{1+u^2\theta}.
\]
Transposition replaces \(I-uC\) by \(I+uC\) in the determinant and quadratic value.
Here \(\theta\) runs through the distinct eigenvalues of \(C^\top C\), and \(c_\theta\) is the squared projection length of \(v\) at \(\theta\).
Since \(f(1/r)=1\), subtraction gives
\[
 1-f(u)=(1-r^2u^2)\sum_\theta
                \frac{c_\theta}{(r^2+\theta)(1+u^2\theta)},\qquad
 \sum_\theta\frac{c_\theta}{r^2+\theta}=1 .
\]
Thus the sum multiplying \(1-r^2u^2\) is at least \(1/(1+u^2n^2K^2)\).

Every even-order principal submatrix of \(C\) reduces modulo two to \(I+J\) with \(J\) the all-ones matrix of that size.
As \(J^2=0\) over \(\mathbb F_2\) in even size, this reduction is invertible.
The determinant of the integral submatrix is positive since the eigenvalues of this real skew matrix occur in nonzero conjugate pairs.
The odd-order determinants vanish by transposition.
Expanding in principal minors, including the empty determinant, gives
\[
               \det(I+uC)\ge\frac{(1+u)^n+(1-u)^n}{2}.
\]
Together the estimates give the second line of (2).

<a id="realization"></a>
## A specified even complement for the Salem polynomial

Let \(S\) be as in the Salem application of the statement.
We use the [author copy of GM02 dated 1 January 2002](../audits/literature/GM02/readme.md#author-copy), printed pp. 1–2, PDF pp. 2–3.
I accept [Theorem 1.2 on printed p. 1](../audits/literature/GM02/Yin_U001.md#unimodular-realization) for this application.
I checked the statement and signature conventions in those pages and used the [recorded scope of inspection](../audits/literature/GM02/Yin_U001.md#gm02-u001) without reviewing the source proof.
The [unramified condition](../audits/literature/GM02/Yin_U001.md#unramified-reciprocal) follows from the two endpoint values.
In the notation of that theorem \(2n_{\rm GM}=8k+2\), \(s=1\) and \((p_{\rm GM},q_{\rm GM})=(8k+1,1)\).
The signature entries sum to \(8k+2\), are both odd and at least one, and their difference is divisible by eight.

In the standard lattice with Gram matrix \(\operatorname{diag}(-1,I_{8k+2})\) take
\[
                  a=(2k+1,2k-1,\underbrace{1,\ldots,1}_{8k+1}).
\]
Its square is \(-(2k+1)^2+(2k-1)^2+8k+1=1\).
Every coordinate is odd, so it is characteristic, meaning \(\langle a,y\rangle\equiv\langle y,y\rangle\bmod 2\) for every lattice vector \(y\).
The integral projection \(y\mapsto\langle y,a\rangle a\) gives an orthogonal direct sum of \(\mathbb Za\) and the integral complement \(L_0=a^\perp\).
The complement is even by the congruence, unimodular by the direct sum and of signature \((8k+1,1)\) with the positive index first.
Apply the theorem to this lattice to obtain \(M_0\) with characteristic polynomial \(S\).
Extending by \(a\mapsto-a\) gives determinant \(S(1)\cdot2=-2\) for \(I-M\).
Adjoining another \(\ell-1\) standard positive lines and using a negative signed cycle on the \(\ell\) lines gives characteristic polynomial \(S(z)(z^\ell+1)\) and the same determinant at one.
This argument starts with \(S\) and gives no bound for the entries of the resulting Cayley matrix.

<a id="deletion"></a>
## Deleting the added vectors of time coordinate zero

We now prove (3) for the stated general \(L_0\).
The characteristic polynomial of \(Q_\ell\) is \(z^\ell+1\), since a coordinate vector and its first \(\ell-1\) iterates are a basis and \(Q_\ell^\ell=-I\).
Consequently \(\det(I-M)=-2\) and the exterior pair belongs to \(M_0\).
More generally an added signed permutation under these determinant conditions can have only one cycle, since a positive cycle contributes zero at one and each negative cycle contributes two.

The initial lattice \(L_0\) is even.
Indeed \(I-M_0\) maps \(L_0\) onto itself by its determinant, and
\[
 \langle (I-M_0)y,(I-M_0)y\rangle
            =2\langle y,y\rangle-2\langle y,M_0y\rangle
\]
is even for all \(y\in L_0\).
If all added orthonormal vectors have time coordinate zero, \(e_0\) belongs to \(L_0\) by the integral direct sum, contradicting its square \(-1\).

Write \(W\) for the added summand and \(T_Q\) for the restriction of \(T\) to it.
The geometric sum gives
\[
 T_Q=(I+Q_\ell)(I-Q_\ell)^{-1}
                    =\sum_{i=1}^{\ell-1}Q_\ell^i .                   \tag{10}
\]
Choose the signs and order of its basis so that \(Q_\ell g_j=g_{j+1}\) for \(j<\ell\) and \(Q_\ell g_\ell=-g_1\).
Then (10) has ones strictly below the diagonal and minus ones strictly above.
Restricting to any nonempty subsequence of the basis gives the same formula for the shorter negative cycle in the inherited order, including the zero matrix for length one.
Changing the signs of the original vectors conjugates this matrix by a diagonal sign matrix and its restriction by the restricted sign matrix.
Equivalently the new transition signs are the products of the old signs along the arcs between successive retained vectors.
Their product remains \(-1\).

Each added vector with time coordinate zero is an integral spatial unit vector, hence a signed basis vector.
Deleting these spatial coordinates leaves an integral Lorentz basis for their orthogonal complement.
Compressing \(T\) to this complement keeps its restriction to \(L_0\) and gives the shorter transform on \(W\) by (10).
In the retained Lorentz basis the new spatial block is a principal submatrix of \(C\).
Thus the bound \(K\) survives even when the deleted coordinate lines were not invariant under \(M\).

<a id="projection"></a>
## Bounds for the time coordinates of the retained vectors

Use \(\ell,n,M\) for the data after deletion, with \(n+1=d+\ell\).
Reorient the retained vectors separately so
\[
 g_j=b_j e_0+p_j,\qquad b_j\in\mathbb Z_{>0},\quad
 p_j\in\mathbb Z^n,\qquad
 b=(b_j)_{j=1}^\ell,\quad \sigma=\|b\|^2,\quad X=(p_1\ \cdots\ p_\ell).
\]
Spatial vectors are identified with their columns in \(e_1,\ldots,e_n\).
The action in the reoriented basis is still a negative signed cycle.
All subsequent estimates on \(W\) allow these changed signs.
Orthogonality gives \(X^\top X=I+bb^\top\).
The projection of \(e_0\) on \(W\) has coordinates \(-b\).
Its projection \(y\) on the real span of \(L_0\) has square \(-1-\sigma\).

By (7) the displacement \((M-I)e_0\) has square \(2q\), and \(Te_0\) has square \(\|v\|^2\).
The contributions of \(L_0\) to both squares are nonnegative.
For the displacement this follows from \(\langle y,My\rangle\le\langle y,y\rangle\), since \(M\) preserves the time orientation.
Indeed writing \(My=\alpha y+y'\) with \(y'\perp y\) gives \(\alpha>0\) and \(\alpha^2\ge1\) by the common negative square.
For \(Ty\) use (9).
We obtain
\[
             \|(I-Q_\ell)b\|^2\le2q,\qquad
             \|T_Q b\|^2\le\|v\|^2 .
\]
The same displacement bound holds with \(Q_\ell^{-1}\).
Since \(I+T_Q=2(I-Q_\ell)^{-1}\) and \(T_Q\) is skew,
\[
 2\sigma=((I-Q_\ell)^\top b)^\top (I+T_Q)b,\qquad
 4\sigma^2\le 2q(\sigma+\|v\|^2).
                                                                        \tag{11}
\]
Here \(\|(I-Q_\ell)^\top b\|=\|(I-Q_\ell)b\|\) by orthogonality.
It follows from (8) and (11) that \(\sigma\ll_{K,\Lambda}n^2\).

Suppose contrary to (3) that for fixed \(K,\Lambda\) there is a sequence after deletion with \(n/d\to\infty\).
Then \(n\to\infty\) and \(\ell=n-o(n)\).
All estimates below refer to this sequence or specified subsequences.

<a id="groups"></a>
## Equal time coordinates and their spatial differences

For a value \(\beta\) of \(b_j\), write \(J_\beta=\{j:b_j=\beta\}\) and \(m_\beta=|J_\beta|\).
Call a group large if \(\beta\le n^{3/4}\) and \(m_\beta\ge n^{1/8}\).
The groups outside this selection account for \(O_{K,\Lambda}(n^{1/2})+O(n^{7/8})=o(n)\) members by the bound on \(\sigma\) and the number of possible positive integers \(\beta\le n^{3/4}\).

For sufficiently large \(n\), each large group admits an integral vector \(u_\beta=\beta e_0+s_\beta\), signs \(\epsilon_j\) and distinct spatial indices \(i_j\) such that
\[
             g_j=u_\beta+\epsilon_j e_{i_j}
                    \quad(j\in J_\beta).                             \tag{12}
\]
To see this, fix one member \(g_*\).
The differences \(g_j-g_*\) for the other members are integral spatial vectors of squared norm two, with pairwise scalar products one.
Each has two entries equal to signs, and two supports meet in exactly one coordinate with the same sign there.
Indeed coincident supports give an even scalar product and disjoint supports give zero.
With at least four supports they all contain one common index.
For if two are \(\{a,b\},\{a,c\}\), a third avoiding \(a\) must be \(\{b,c\}\), and no fourth distinct pair meets these three in exactly one element each.
Subtract the common signed coordinate from each difference and incorporate it in \(u_\beta\) by adding it to \(g_*\).
This gives (12), with the opposite sign at that coordinate for \(g_*\).
Write \(I_\beta=\{i_j:j\in J_\beta\}\).
The sets \(I_\beta\) are disjoint between large groups.
In fact differences from different groups are orthogonal, while a common index would allow a difference from each group with supports meeting just there, by choosing two distinct other indices.

Taking squares in (12) gives
\[
 c_\beta=-\langle u_\beta,u_\beta\rangle/2
                =\epsilon_j(s_\beta)_{i_j}\in\mathbb Z .
                                                                        \tag{13}
\]
In particular a common vector can have nonzero square.
For \(\xi=Xb/(1+\sigma)\) we have \(\|\xi\|^2=\sigma/(1+\sigma)\) and
\[
 (X-\xi b^\top)^\top(X-\xi b^\top)
                = I-\frac{bb^\top}{1+\sigma}.
\]
Thus the operator norm of \(X-\xi b^\top\) is at most one.
Average its columns over \(J_\beta\) and use (12).
The mean of the signed coordinate vectors has norm \(m_\beta^{-1/2}\), so
\[
                 \|s_\beta-\beta\xi\|\le 2/\sqrt{m_\beta}.            \tag{14}
\]

<a id="nonzero"></a>
## Groups whose common vector has nonzero square

Suppose along a subsequence at least \(\delta n\) members belong to large groups with \(c_\beta\ne0\), for some \(\delta>0\).
Equations (13) and (14) give \(|\xi_i|\ge 1/(2\beta)\) on \(I_\beta\) for such groups when \(n\) is large.
Since the sets are disjoint and \(\|\xi\|\le1\), at most \(4a^2 n\) of these members have \(\beta<a\sqrt n\).
At most \(O_{K,\Lambda}(n/A^2)\) have \(\beta>A\sqrt n\) by the bound on \(\sigma\).
Choose fixed \(0<a<A\) so at least \(\delta n/2\) remain in the interval.
In particular \(\sigma\gg n^2\) on this subsequence.

Choose a group in the interval among these remaining groups and write \(\beta_*,s_*,u_*\) for its data.
All ratios between time coordinates in this interval are bounded above and below by positive constants.
Equation (14) gives \(\|s_*-(\beta_*/\beta)s_\beta\|=o(1)\) uniformly over the remaining groups.
Thus \(s_*\) is nonzero on the union of their \(I_\beta\), since the comparison entries there have modulus at least \(a/A\).
Also \(\|s_*\|=O(\sqrt n)\) by (14).
Consequently some nonzero integer \(L\) of bounded absolute value occurs among the entries of \(s_*\) at least \(\gamma n\) times for a fixed \(\gamma>0\).
Indeed one fixed upper cutoff on the entry magnitudes leaves at least \(\delta n/4\) nonzero entries by the squared norm bound, and there are only finitely many integer values left.
The value \(L\) may depend on the member of the sequence.

For every fixed \(D_1>0\), consider all large groups with \(\beta\le D_1\sqrt n\), including those with \(c_\beta=0\).
Uniformly over these groups,
\[
           \|s_\beta-(\beta/\beta_*)s_*\|=o(1).
\]
On the \(\gamma n\) or more coordinates equal to \(L\) in \(s_*\), integrality therefore gives
\(\operatorname{dist}(L\beta/\beta_*,\mathbb Z)=o(n^{-1/2})\).
Multiplying by the integer \(\beta_*=O(\sqrt n)\) gives \(L\beta=h_\beta\beta_*\) exactly for some integer \(h_\beta\).
The integral vector \(Ls_\beta-h_\beta s_*\) has norm \(o(1)\) and vanishes.
Thus \(Lu_\beta=h_\beta u_*\).

Let \(I\) be the union of \(I_\beta\) over all large groups whose \(u_\beta\) lies on the line of \(u_*\).
The complement \(I^c\) in \(\{1,\ldots,n\}\) has size \(o(n)\).
Indeed for each fixed \(D_1\) the upper limit of \(|I^c|/n\) is at most a constant times \(D_1^{-2}\) by the bound on \(\sigma\), and \(D_1\) can be arbitrarily large.
For every vector \(z\) in the real span of \(L_0\) the spatial restriction \(z_I\) lies in one fixed line.
This follows from \(0=\langle z,g_j\rangle\) in (12), which gives
\(z_{i_j}=-\epsilon_j(\beta/\beta_*)\langle z,u_*\rangle\) for \(i_j\in I\).

Put \(y_0=y/\sqrt{1+\sigma}\), \(b_0=|Ty_0|_+\) and \(z=Ty_0/b_0\).
We have \(b_0\ge r\) by (9).
Since \(Ty_0\) lies in the span of \(L_0\) and is orthogonal to \(y_0\), it is orthogonal to \(e_0\), so \(z\) is a spatial unit vector.
The vector \(Tz\) lies in that same span and \(\langle Tz,y_0\rangle=-b_0\) by skew-adjointness.
Its square is at least \(-b_0^2\) by the positive complement of \(y_0\), and \(\langle Tz,e_0\rangle=-b_0\sqrt{1+\sigma}\).
Its spatial part therefore satisfies
\[
                       \|Cz\|^2\ge b_0^2\sigma.                     \tag{15}
\]
Both \(z_I\) and \((Cz)_I\) lie on the fixed line just obtained.
Projecting to that line kills \(C_{I,I} z_I\) by skew symmetry, also when \(z_I=0\).
The entry bound now gives
\[
 \|(Cz)_I\|\le K\sqrt{|I||I^c|},\qquad
 \|(Cz)_{I^c}\|\le K\sqrt{n|I^c|}.
\]
This contradicts (15) and \(\sigma\gg n^2\).
Consequently all but \(o(n)\) of the added vectors belong to large groups with null \(u_\beta\).

<a id="null"></a>
## A common integral null direction

From the large groups with null \(u_\beta\) omit those for which \(m_\beta\beta<32n^{3/4}\).
Summing \(32n^{3/4}/\beta\) over the possible positive integers \(\beta\) omits only \(O(n^{3/4}\log n)\) members.
For any two of the remaining groups, \(\|s_\beta\|=\beta\) and (14) gives
\[
 \begin{aligned}
 -2\langle u_\beta,u_{\beta'}\rangle
    &=\beta\beta'\|s_\beta/\beta-s_{\beta'}/\beta'\|^2\\
    &\le 8\left(\frac{\beta'}{\beta m_\beta}
                    +\frac{\beta}{\beta' m_{\beta'}}\right)\le\frac12 .
 \end{aligned}
\]
The left side is an integer and hence zero.
The spatial parts divided by their respective time coordinates coincide.
Choose the primitive integral future null vector \(u=a e_0+s\) on this ray, so \(a\ge1\) and \(\|s\|=a\).
Every integral vector on the ray is a positive integral multiple of \(u\) by primitivity.
Write \(\mathcal J\) for the retained members and \(I=\{i_j:j\in\mathcal J\}\) for their spatial indices in this case.
Then
\[
 \begin{gathered}
 g_j=k_j u+\epsilon_j e_{i_j},\qquad b_j=a k_j,\qquad
 k_j\in\mathbb Z_{>0}\quad(j\in\mathcal J),\\
 H^2=\sum_{j\in\mathcal J} k_j^2\ge |I|=n-o(n),\qquad
 \sigma\ge a^2 H^2,\qquad s_I=0 .
 \end{gathered}                                                       \tag{16}
\]
The last equality uses (13) in every retained group.

Put \(L_\pm=-\langle M^{\pm1}e_0,u\rangle>0\) and write \(M^{\pm1}e_0=p e_0+d_\pm\).
The time coordinates agree by the isometry identity, and \(\|d_\pm\|^2=p^2-1\).
Because \(s_I=0\), the unit vector \(s/a\) is supported on \(I^c\) and the component of \(d_\pm\) along it has signed coordinate \(p-L_\pm/a\).
Thus
\[
 \|(d_\pm)_I\|^2\le p^2-1-(p-L_\pm/a)^2\le 2pL_\pm/a.
\]
The projection of \(M^{\pm1}e_0-e_0\) onto \(W\) has norm at most \(\sqrt{2q}\) by the displacement estimate preceding (11).
Its coefficient at \(g_j\) for \(j\in\mathcal J\) is
\(k_j(a-L_\pm)+\epsilon_j(d_\pm)_{i_j}\).
Taking norms and then factoring \(L_\pm/a-1\) gives
\[
 H|L_\pm-a|\le\sqrt{2q}+\sqrt{2pL_\pm/a},\qquad
 \left|\sqrt{L_\pm/a}-1\right|\le\frac{\sqrt{2p}}{aH}.
                                                                        \tag{17}
\]

<a id="separation"></a>
## The displacement of the null vector

The integer \(c=-\langle u,Mu\rangle\) is positive.
Both vectors are future null, so equality to zero would make them proportional by equality in the Euclidean scalar product bound.
The integral isometry has integral inverse \(DM^\top D\), hence preserves primitive vectors.
Proportionality would then imply \(Mu=u\), contradicting \(\det(I-M)=-2\).

We claim
\[
                       \sqrt{c(p+1)}\le a+\sqrt{L_+L_-}.             \tag{18}
\]
Adjoin one orthogonal positive unit vector \(e\) over the reals and set \(X_1=e_0+e\), \(X_2=Me_0-e\).
Set \(D_2=-\langle X_1,X_2\rangle=p+1\) for this pair of future null vectors.
For a future null vector \(z\), set \(a_i(z)=-\langle z,X_i\rangle\ge0\).
Write
\[
        z=\frac{a_2(z)X_1+a_1(z)X_2}{D_2}+z^\perp,\qquad
        |z^\perp|_+^2=\frac{2a_1(z)a_2(z)}{D_2}.
\]
The orthogonal complement of this null pair is positive.
Bounding the scalar product of the perpendicular parts for \(z,z'\) from below by minus the product of their norms gives
\[
 -D_2\langle z,z'\rangle
 \le\left(\sqrt{a_1(z)a_2(z')}+\sqrt{a_2(z)a_1(z')}\right)^2 .
\]
For \(u,Mu\) the two pairs of coefficients are \((a,L_+)\) and \((L_-,a)\), proving (18).

Since \(c\ge1\), (17) and (18) imply
\[
 \sqrt p\le 2a+\frac{2\sqrt{2p}}{H}+\frac{2p}{aH^2}.
\]
For large \(H\) the middle term is at most \(\sqrt p/2\).
At least one of the two remaining terms must then be at least \(\sqrt p/4\).
Thus either \(p\le64a^2\) or \(p\ge a^2 H^4/64\).
In the first case (11) gives
\[
          \|v\|^2\ge 2\sigma^2/q-\sigma\gg \sigma^2/a^2
                         \ge a^2H^4 ,
\]
where \(\sigma/a^2\ge H^2\to\infty\).
In the second case (8) gives \(\|v\|^2\gg_\Lambda a^2 H^4\).
In either case (16) forces \(\|v\|^2\gg_\Lambda n^2\).

By (7), \(d_+=qw\).
The spatial bound before (17) and then (17) give
\[
           \|w_I\|\le\frac{\sqrt{2p}}{q}
                     \left(1+\frac{\sqrt{2p}}{aH}\right)
                     \ll q^{-1/2}+(aH)^{-1}.
\]
If \(q\le a^2H^2\), the integral coordinates of \(qw\) satisfy \(|qw_i|\le(qw_i)^2\), so \(\|w_I\|_1\le q\|w_I\|^2\ll1\).
If \(q>a^2H^2\), use \(\|w_I\|_1\le\sqrt{|I|}\|w_I\|\ll1\) from (16).
The complementary set has size \(o(n)\) and \(\|w\|\le\sqrt3\), giving \(\|w\|_1=o(\sqrt n)\).
Now \(\|v\|_\infty\le K\|w\|_1\) since \(v=(I+C)w\).
This gives \(\|v\|^2=o(n^2)\), the final contradiction.

The ratios \(n/d\) after deletion are therefore bounded in terms of \(K,\Lambda\), proving (3).
Apply (2) to \(P(z)=S(z)(z^{\ell'}+1)\) in the shortened dimension.
For \(0<x_0<1/\Lambda\), \(r\ge(\Lambda+1)/(\Lambda-1)\) and \(u=(1-x_0)/(1+x_0)>(\Lambda-1)/(\Lambda+1)\).
Thus \(r^2u^2-1\) has a positive lower bound depending only on \(\Lambda,x_0\).
Using \(1+x_0^{\ell'}\le2\) gives (4).

<a id="family"></a>
## Distinct Salem numbers with spatial entries of absolute value one

Take \(n=j\ge5\), let \(C\) have every entry above the diagonal equal to one, and take \(v=(1,-1,1,\ldots,1)^\top\).
In \(B_0=I+C\), subtract row \(i+1\) from row \(i\) in order \(i=1,\ldots,j-1\).
The first \(j-1\) resulting rows are \(2e_i^\top\) in spatial coordinates, and the last diagonal entry is one.
Thus \(\det B_0=2^{j-1}\), \(q=1\), and for a spatial column \(b\),
\[
 (B_0^{-1}b)_i=(b_i-b_{i+1})/2\quad(i<j),\qquad
 (B_0^{-1}b)_j=(b_1+b_j)/2 .
\]
The last formula follows from the last row after summing the differences.
Consequently \(w=e_1-e_2+e_j\), \(v^\top w=3\), and eliminating \(B_0\) in \(D+A\) gives \(h=2^{-j}2^{j-1}(-1+3)=1\).
The matrix \(R\) of (7) acts by \(Rb=(b_2,\ldots,b_j,-b_1)^\top\), so \(R^j=-I\) and \(\det(zI-R)=z^j+1\).

For (7) at \(q=1\), expand the determinant after the rank-one change.
In \(\det(H-ab^\top)\) for invertible \(H\), multilinearity keeps only terms with at most one changed column and gives \(\det H(1-b^\top H^{-1}a)\).
With \(H=\operatorname{diag}(z-1,zI-R)\), use
\((z^j+1)R(zI-R)^{-1}=\sum_{i=1}^j z^{j-i}R^i\).
The resulting polynomial identity is
\[
 P(z)=(z-2)(z^j+1)+(z-1)\sum_{i=1}^j z^{j-i}w^\top R^i w .
\]
For \(1\le i<j\), overlaps of the three support indices modulo \(j\) occur only at \(1,2,j-2,j-1\).
The first two scalar products are \(-2,1\), using \(Re_1=-e_j\), \(Re_2=e_1\) and \(Re_j=e_{j-1}\).
The other two in the displayed order are \(-1,2\), since \(R^{j-i}=-R^{-i}\).
The last scalar product at \(i=j\) is \(-3\).
Hence
\[
 P(z)=(z-2)(z^j+1)+(z-1)(-2z^{j-1}+z^{j-2}-z^2+2z-3)=F_j(z).
\]

Write \(A_1(z)=z^3-4z^2+3z-1\) and \(A_2(z)=1-4z+3z^2-z^3\).
At \(3\) their values are \(-1,-11\), and at \(7/2\) they are \(27/8,-153/8\).
Thus \(F_j(3)<0<F_j(7/2)\).
The exterior root is unique by (1) and the [pencil root count](Yin_C_G1020_v1.md#roots).
Since \(A_2'(x)=-1-3(x-1)^2\), we have \(A_2(\lambda_j)<0\) and
\[
        F_{j+1}(\lambda_j)=(1-\lambda_j)A_2(\lambda_j)>0.
\]
As \(F_{j+1}(3)<0\), uniqueness gives \(\lambda_{j+1}<\lambda_j\).

The minimal polynomial of \(\lambda_j\) is monic integral and divides \(F_j\), whose constant term is one.
The conjugates have product of absolute value one, so they include the sole interior root \(\lambda_j^{-1}\).
The remaining conjugates lie on the circle and come in reciprocal pairs by complex conjugation, since \(1,-1\) cannot be conjugate to \(\lambda_j\).
This gives a reciprocal minimal polynomial.
Its degree cannot be two because \(3<\lambda_j+\lambda_j^{-1}<4\).
This proves the assertion about the Salem numbers without requiring \(F_j\) itself to be irreducible.

<a id="six"></a>
## A positive even summand of order six

In Euclidean dimension eight set
\[
 D_8=\left\{b\in\mathbb Z^8\mid\sum_i b_i\in2\mathbb Z\right\},\qquad
 u_8=(1/2,\ldots,1/2),\qquad E=D_8+\mathbb Z u_8 .
\]
The lattice \(D_8\) is even since the square of every integral coordinate has the parity of that coordinate.
The vector \(u_8\) pairs integrally with it and \(\|u_8\|^2=2\).
Thus \(E\) is even and integral.
It is unimodular since \(D_8\) has index two in both \(\mathbb Z^8\) and \(E\).
Define
\[
 J_4=\begin{pmatrix}
 0&1&1&1\\
 -1&0&1&-1\\
 -1&-1&0&1\\
 -1&1&-1&0
 \end{pmatrix},\qquad
 H_4=I_4+J_4,\qquad U_8=\tfrac12\operatorname{diag}(H_4,H_4).
\]
The rows of \(J_4\) are pairwise orthogonal of squared length three and \(J_4^\top=-J_4\), so \(J_4^2=-3I_4\).
It follows that \(U_8\) is orthogonal and \(U_8^2-U_8+I=0\).
For \(b\in D_8\) its two four-coordinate sums have the same parity.
As every entry of \(H_4\) is odd, \(U_8 b\) has either all integral or all half-integral coordinates.
The column sums of \(H_4\) are \((-2,2,2,2)\), so the total coordinate sum of \(U_8 b\) is even.
In the half-integral case subtract \(u_8\), of coordinate sum four, to get an element of \(D_8\).
The row sums of \(H_4\) give \(U_8 u_8=(1,0,0,0,1,0,0,0)^\top\in D_8\).
This proves \(U_8 E\subset E\) and \(U_8^{-1}=I-U_8\) gives equality.
The two roots of \(\Phi_6\) are nonreal conjugates and primitive sixth roots, so the characteristic polynomial is \(\Phi_6^4\) and \(\det(I-U_8)=1\).

To keep a standard integral Lorentz basis after adjoining \(E\), replace the old time line together with \(E\) by the nine vectors
\[
 (3,u_8+2e_1),\qquad (1,e_1+e_i)\quad(2\le i\le8),\qquad (1,u_8)
\]
where the \(e_i\) in the spatial components are the Euclidean coordinate vectors in dimension eight.
The first spatial part has square eight and pairs to three with each of the others.
The other spatial parts have square two and pair to one at distinct indices.
The Gram matrix is \(\operatorname{diag}(-1,I_8)\).
All nine vectors belong to the lattice and the Gram determinant has absolute value one, so the integral orthogonal expansion in them gives the entire lattice.
The old time line need not be invariant under the isometry for this basis change.
Repeatedly applying the construction to (1) for \(F_j\) and adjoining \(j\) copies of \((E,U_8)\) realizes \(G_j\) on the standard lattice with \(\det(I-M)=-2\).

We use total logarithmic Mahler measure with the [natural logarithm and Haar probability normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula with the leading coefficient](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Both \(F_j\) and \(G_j\) are monic with exactly the same exterior root of multiplicity one, giving \(m(F_j)=m(G_j)=\log\lambda_j\).

For every presentation of \(G_j\) in (1), \(n=9j\).
Take \(x=1/2\), so \(u=1/3\), \(1<r<2\), and \(1-r^2u^2>5/9\).
Since \(A_1(1/2)=A_2(1/2)=-3/8\),
\[
       |G_j(1/2)|=\frac38(1+2^{2-j})(3/4)^{4j}.
\]
Equation (2) bounds this from below by an absolute positive constant times \(1/(K^2j^2)\).
This proves (5) for any realization of the prescribed characteristic polynomial on the standard lattice, regardless of how its invariant subspaces meet the integral lattice.

<a id="limits"></a>
## What the freedom to stabilize leaves open

The value bound and the dimension bound also apply together.
Fix any \(S\) and isometry from the [even complement construction](#realization).
Adjoin \(b\) copies of \((E,U_8)\) to the even lattice and take the integral orthogonal direct sum with a negative signed cycle of arbitrary length.
Such presentations exist by the displayed basis changes.
For this prescribed sequence of even lattices and isometries the least possible spatial entry bound tends to infinity as \(b\to\infty\), even allowing the length of the cycle and the integral Lorentz basis to vary.
Indeed a fixed bound along a subsequence would give (4) at rank \(d+8b\) for the polynomial \(S\Phi_6^{4b}\).
For any fixed \(0<x_0<1/\lambda\) we can take \(\Lambda=\lambda\) there.
Since \(0<\Phi_6(x_0)<1\), the values decay exponentially, contradicting (4).

For a sequence of the specified Salem polynomials \(S\) with \(1<\lambda\le\Lambda\), a conjugate on the unit circle of argument \(0<|\theta|=o(1/d)\) would violate the first bound of (4), since \(|\theta\cot(\theta/2)|\to2\).
A sequence with \(d^2|S(x_0)|\to0\) for fixed \(0<x_0<1/\Lambda\) would violate the second.
Neither sequence is supplied here.
The dimension argument needs an integral orthogonal summand generated by the added unit vectors.
An even positive summand has no such vectors, and a decomposition over the rationals need not split the integral lattice.
The example (5) retains mandatory factors which may be omitted if only the Salem number is prescribed.
It remains open here whether arbitrary choices of additional factors of measure zero and integral realizations can always give bounded spatial entries for the indicated Salem inputs.

## Assessment history

### Decision negative-cycle

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:03 |
| status | proved |
| reason | I accept (1) through (5) after R3122 and R3124. The integral direct sum permits deletion of coordinate vectors and keeps the isometry of the original summand. In the repeated null case the displacement is a positive integer, which prevents unbounded ratios after deletion. The paired examples force large entries for a prescribed polynomial while the same exterior root admits a small presentation after dropping the added factors. No necessity is inferred for unrestricted integral gluing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1020 v3](#statement) | The Cayley correspondence, spectral estimates, shortening for a direct cycle, realization and calibration. |
| argument | [Cayley transform](#cayley) | Integrality and both directions with the sign of the determinant. |
| argument | [Displacement](#estimates) | The time vector and the bound on the eigenvalues. |
| argument | [Interval values](#values) | The lower bound at positive real arguments less than one. |
| argument | [Even complement](#realization) | The endpoint hypotheses and the given signature. |
| argument | [Shortening](#deletion) | Deleting the unit vectors of time coordinate zero. |
| argument | [Projection](#projection) | The remaining time coordinates and their size. |
| argument | [Grouping](#groups) | Differences of coordinates of equal time. |
| argument | [Nonzero square](#nonzero) | The bound away from the null case. |
| argument | [Null direction](#null) | The integral common vector and its displacement data. |
| argument | [Separation](#separation) | The positive integer displacement and the dimension estimate. |
| argument | [Small entries](#family) | The transitive spatial block and the exterior root. |
| argument | [Order six](#six) | The even summand and the forced size for a prescribed polynomial. |
| argument | [Scope](#limits) | The fixed padding obstruction and conditional spectral tests. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#statement) | The odd pencil and its normalization. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#index) | The integral index identity. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#roots) | The exterior pair and the positive leading coefficient. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#chains) | The identities through (10) at positive leading coefficient one. |
| dependency | [GM02](../audits/literature/GM02/Yin_U001.md#unramified-reciprocal) | The two endpoint conditions and the sign convention. |
| dependency | [GM02](../audits/literature/GM02/Yin_U001.md#unimodular-realization) | The existence of an even lattice isometry at the stated signature. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one variable root convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen computation. |
| support | [C1020 v2](Yin_C_G1020_v2.md#statement) | The earlier motivation for testing spatial entries. |
| support | [GM02 edition](../audits/literature/GM02/readme.md#author-copy) | The edition used for the realization. |
| support | [GM02](../audits/literature/GM02/Yin_U001.md#gm02-u001) | The limits of the recorded theorem inspection. |
| review | [R3122](../audits/reviews/Yin_R_G3122_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3124](../audits/reviews/Yin_R_G3124_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-negative-cycle)
