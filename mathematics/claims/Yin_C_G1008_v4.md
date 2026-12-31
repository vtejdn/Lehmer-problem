---
author: Yin
---

# Multiplicities in signed monomial determinants and Wronskians

<a id="origin"></a>
## Can one input force many large orders of vanishing?

On 31 December 2026 UTC I developed this argument as a delegated proof writer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
By the [signed determinant estimate in C1008 v1](Yin_C_G1008_v1.md#limits), a sequence of determinants of size \(n\to\infty\) with nontorsion zeros of orders \(k\) satisfying \(k/(n\log n)\to\infty\) would give arbitrarily small positive logarithmic measures.
The [construction question in S73](../strategies/Yin_S_G0073.md#mechanism) asks whether signs and repeated exponents can force this growth.
A tensor decomposition at the zero already determines how the orders add.
A different construction puts derivatives of one polynomial in a Hankel matrix.
Here the integrality of the coefficient vectors constrains how many derivatives one can use, even when sums of exponents coincide.

<a id="statement"></a>
## Orders under tensor products and differentiation

Use natural logarithms and the [integral normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), with the [root formula deduced from Jensen's formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) in the form
\[
 m\left(c\prod_i(z-\gamma_i)\right)
     =\log|c|+\sum_i\log\max(1,|\gamma_i|),\qquad c\ne0 .
\]
Count roots with multiplicity.
Write \(\operatorname{ord}_\alpha\) for the order of vanishing at \(\alpha\in\mathbb C^\times\).
A nontorsion point has infinite multiplicative order.
All implied constants below are absolute.

**Signs, rank and tensor products.**
Let \(M\) have size \(n\ge1\) and entries \(\epsilon_{ij}z^{a_i b_j}\), with \(\epsilon_{ij}\in\{0,1,-1\}\) and \(a_i,b_j\) nonnegative integers.
Repeated exponents are allowed.
Assume \(\det M\ne0\) as a polynomial and put \(k=\operatorname{ord}_\alpha\det M\), \(\rho=\operatorname{rank} M(\alpha)\).
One can realize \(\det M\) up to a nonzero integer factor by a matrix of the same form of size \(2n\) with all signs nonzero.
For every \(\alpha\ne0\),
\[
 \frac{k}{n}\ \ge\ \sum_{h\ge1}\left(1-\frac{h\rho}{n}\right)_+
             \ \ge\ \frac{n/\rho-1}{2},\qquad x_+=\max(x,0).       \tag{1}
\]

Suppose \(\alpha\) is nontorsion and \(M(\alpha)\) becomes \(\bigotimes_{i=1}^t B_i\) after row and column permutations and nonzero row and column scalings over \(\mathbb C\).
Here \(t\ge1\), the \(B_i\) are square of sizes \(n_i\ge1\), and \(\prod_i n_i=n\).
In each \(B_i\) choose a nonzero entry.
In the permuted polynomial matrix take the slice \(M_i(z)\) varying the row and column of factor \(i\) and fixing all other indices at the chosen entries.
All these slices have nonzero determinants as polynomials.
Writing \(k_i=\operatorname{ord}_\alpha\det M_i\) and \(\rho_i=\operatorname{rank} M_i(\alpha)\), we have
\[
 \rho=\prod_i\rho_i,\qquad
 \frac{k}{n}=\sum_i\frac{k_i}{n_i},\qquad
 \frac{k}{n\log n}\le
 \max_{i:\,n_i>1}\frac{k_i}{n_i\log n_i}\quad(n>1).               \tag{2}
\]
For a direct sum of square blocks in place of the tensor product, take the corresponding diagonal blocks of the permuted polynomial matrix for \(M_i\).
The last inequality of (2) holds with \(n=\sum_i n_i>1\) if at least one block has size greater than one.
A direct sum of blocks of size one has \(k=0\).

**Integral Wronskians.**
Write \(\theta=z\,d/dz\).
Suppose \(r\ge1\), \(f_1,\ldots,f_r\in\mathbb C[z]\), \(T\in\operatorname{GL}_r(\mathbb C)\) is constant and
\[
 A(z)=T\big(\theta^i f_j(z)\big)_{0\le i<r,\ 1\le j\le r}
     \in\operatorname{Mat}_r(\mathbb Z[z]),\qquad \det A\ne0 .
\]
Let \(H\ge1\) bound the absolute values of all scalar coefficients of \(A\).
Let \(e_1<\cdots<e_L\) be the exponents with nonzero coefficient matrix.
These are exactly the exponents in the union of the supports of the \(f_j\).
Then \(L\ge r\), and with \(s=L-r\) and \(q=\lfloor\min(r,s)/2\rfloor\) we have
\[
 \operatorname{ord}_\alpha\det A\le r(L-r),\qquad
 q^2\log 2\le 2r\log(H\sqrt r).                                    \tag{3}
\]
In particular
\[
 L\ge2r\ \Longrightarrow\ r\ll\log(2H),\qquad
 L<2r\ \Longrightarrow\ s\ll\sqrt{r\log(2Hr)}.                    \tag{4}
\]
For \(s>0\) the [complementary minors](#dual) give exactly the same ratios of products of minors used in (3).
Even for \(s=2\) and bounded \(H\) these ratios can grow exponentially in \(r\).

**Realization by signed monomials.**
Consider a representation
\[
 A(z)=U\operatorname{diag}(z^{b_1},\ldots,z^{b_N})V,\qquad
 U\in\{0,1,-1\}^{r\times N},\quad V\in\{0,1,-1\}^{N\times r},       \tag{5}
\]
where the \(b_j\) are nonnegative integers and \(\det A\ne0\).
The representation gives a signed monomial determinant with all signs nonzero of size \(n=2(N+r)\) equal to a nonzero integer times \(\det A\).
Here \(r\le N\), \(H=N\) is admissible and \(L\le N\) after collecting like powers.
If \(A\) is also an integral Wronskian as above and \(L\ge2r\), then
\[
                   \operatorname{ord}_\alpha\det A\ll N\log(2N).    \tag{6}
\]

**Derivatives of a common polynomial.**
For \(f=\sum_{\ell=1}^L c_\ell z^{e_\ell}\) with \(c_\ell\in\mathbb C^\times\) and distinct nonnegative exponents in increasing order, put
\[
 B_j(f)=\big(\theta^{u+v}f\big)_{0\le u,v<j},\qquad
 H_j=\det B_j(f)\quad(1\le j\le L),\qquad H_0=1 .
\]
Every \(H_j\) is a nonzero polynomial and \(H_L\) is a nonzero constant times a monomial.
For \(1\le r\le L\) and \(K=\operatorname{ord}_\alpha f\),
\[
 K\ge r-1\quad\Longrightarrow\quad
               \operatorname{ord}_\alpha H_r=r(K-r+1).              \tag{7}
\]
If \(f\in\mathbb Q[z]\) and its root \(\alpha\) has a reciprocal minimal polynomial with a conjugate off the unit circle, then
\[
                              L\ge 2K+1.                            \tag{8}
\]
Suppose \(A=T B_r(f) S\) has a representation (5), with \(T,S\in\operatorname{GL}_r(\mathbb C)\) constant and \(f\in\mathbb Q[z]\).
At every nontorsion point with \(K\ge r-1\), (6) holds for \(\det A\) and \(H_r\).

For every \(f\) as in the definition of \(B_j(f)\), set \(k_j=\operatorname{ord}_\alpha H_j\).
If \(a<b\) are consecutive members of \(\{j\in\{0,\ldots,L\}\mid k_j=0\}\), then
\[
                        k_j=(j-a)(b-j)\qquad(a\le j\le b).          \tag{9}
\]
The [interior interval test](#limits) concerns the remaining possibility \(1\le a<r<b\le L\) for rational \(f\) with \(L<2r\) in the realization (5).

<a id="signs"></a>
## Filling zero entries and sharing powers of the variable

Let \(E\) agree with \(z^{a_i b_j}\) at the zero positions of \(M\) and be zero elsewhere.
Choose a nonsingular constant sign matrix \(C\) of size \(n\).
For instance start with all entries equal to one and change the diagonal entries from the second onwards to minus one.
Subtracting the first row from each later row gives determinant \((-2)^{n-1}\).
Now
\[
 \det\begin{pmatrix}E+M&E-M\\ C&C\end{pmatrix}
                  =2^n\det M\det C .                               \tag{10}
\]
Indeed subtracting the second block column from the first leaves \(2M\) above zero.
The upper rows retain their exponents, the lower rows have exponent zero and the column list is repeated twice.
Every entry is a signed monomial.

For (5) write \(D=\operatorname{diag}(z^{b_j})\).
The matrix
\[
                       \begin{pmatrix}0&UD\\ V&I_N\end{pmatrix}
\]
has row exponents one on the first \(r\) rows and zero on the last \(N\) rows.
Its column exponents are \(r\) zeros followed by the \(b_j\).
Subtract \(UD\) times the lower block of rows from the upper block to obtain determinant \((-1)^r\det A\).
Apply (10) at size \(N+r\).
The rank over \(\mathbb C(z)\) gives \(r\le N\).
Each coefficient matrix of \(A\) is the sum of the outer products of column \(j\) of \(U\) and row \(j\) of \(V\) over one exponent class.
This proves the coefficient and support bounds even with repeated exponents and cancellation.

<a id="rank"></a>
## A rank drop forces vanishing in the determinant

Set \(z=\alpha e^t\), a local coordinate change with nonzero derivative at zero.
With \(P=\operatorname{diag}(a_i)\) and \(Q=\operatorname{diag}(b_j)\), the coefficient of \(t^u\) in \(M(\alpha e^t)\) is
\[
                      \frac{P^u M(\alpha)Q^u}{u!}.
\]
It has rank at most \(\rho\), including at \(u=0\) where both powers are identities.
Also \(\rho\ge1\) since some entry is a nonzero monomial.
In the determinant expansion by multilinearity in the columns, consider a nonzero term using column degrees \(u_1,\ldots,u_n\).
For each \(h\ge1\) the columns with degree below \(h\) lie in a sum of \(h\) spaces of dimension at most \(\rho\).
Independence forces at least \((n-h\rho)_+\) degrees to be at least \(h\).
Summing these counts bounds \(\sum_i u_i\) from below and proves the first inequality of (1).
For \(x=n/\rho\) and \(\delta=x-\lfloor x\rfloor\), the sum in (1) equals \((x-1)/2+\delta(1-\delta)/(2x)\).

<a id="tensor"></a>
## Recovering a tensor identity from a single value

Use the permuted matrix and index its rows and columns by tuples.
The support of \(M(z)\) equals its support at \(\alpha\), since a nonzero monomial stays nonzero there.
By hypothesis this is the product of the supports of the \(B_i\).
Each \(M_i(\alpha)\) is obtained from \(B_i\) by nonzero row and column scalings, with the fixed entries of the other factors contributing a nonzero scalar.
Thus \(P(z)=\bigotimes_i M_i(z)\) has the same support as \(M(z)\), and \(P(\alpha)\) and \(M(\alpha)\) differ by nonzero row and column scalings.

On each edge of the bipartite graph of this support put the quotient \(M_{uv}(z)/P_{uv}(z)\).
Each quotient is a signed Laurent monomial.
On each cycle the product of alternate quotients divided by the product of the others has value one at \(\alpha\).
If \(\pm\alpha^d=1\) for an integer \(d\), squaring and using infinite multiplicative order gives \(d=0\) and then the sign is positive.
Hence every such cycle product is identically one.
In each component assign the value one to one vertex and propagate signed Laurent monomials along a spanning tree so that the two endpoint values multiply to the edge quotient.
The cycle identity for each remaining edge gives the same equality there.
This gives diagonal row and column scalings from \(P(z)\) to \(M(z)\) that are units at \(\alpha\).

For square matrices \(X,Y\) of sizes \(p,q\), factor \(X\otimes Y=(X\otimes I_q)(I_p\otimes Y)\).
A permutation of the basis makes the first factor a direct sum of \(q\) copies of \(X\), and the second consists of \(p\) copies of \(Y\).
Thus the determinant is \((\det X)^q(\det Y)^p\).
Reducing each matrix by invertible row and column operations to an identity block and zeros also gives the product formula for ranks.
Accounting for the initial permutations and the diagonal scalings, we obtain
\[
             \det M(z)=\pm z^d\prod_i(\det M_i(z))^{n/n_i}
                   \qquad(d\in\mathbb Z).
\]
Each slice inherits the original form by restriction of the two exponent lists, and the product is nonzero.
A factor of size one has order zero.
Taking orders and using \(\log n=\sum_i\log n_i\) proves (2).
If the direct sum occurs at \(\alpha\) after permutations and nonzero row and column scalings, each off-block zero already holds identically by the monomial form.
For a direct sum the orders add and \(\sum_i n_i\log n_i\le n\log n\), proving its bound.

In particular, a common size bound on the singular tensor factors bounds their number.
Indeed (1) and (2) give
\[
                  \frac{\prod_i(n_i/\rho_i)-1}{2}
                            \le \sum_i k_i/n_i .
\]
If all singular factors have size at most an integer \(D\ge2\), each contributes at least \(D/(D-1)\) to the product.
Each corresponding slice determinant has at most \(D!\) terms after collecting powers, hence has order at most \(D!-1\) at \(\alpha\) by the Vandermonde calculation below.
All nonsingular factors contribute one to the product and zero to the sum.
The exponential lower bound and linear upper bound in the number of singular factors bound that number in terms of \(D\).

<a id="orders"></a>
## Orders of a Wronskian

Use \(v_h(x)=(1,x,\ldots,x^{h-1})^{\mathsf T}\) for \(h\ge1\).
The coefficient matrix at \(e\) of the integral Wronskian in the statement is
\[
              T v_r(e)\big([z^e]f_1,\ldots,[z^e]f_r\big).          \tag{11}
\]
This gives the asserted support.
The \(f_j\) are linearly independent since any constant relation would annihilate the corresponding combination of columns.
Their span therefore has dimension \(r\le L\).

In the coordinate \(z=\alpha e^t\), \(\theta\) becomes \(d/dt\).
On polynomials supported on the \(e_\ell\), the first \(L\) derivatives at zero, starting with order zero, have matrix with columns \(\alpha^{e_\ell}v_L(e_\ell)\).
Its determinant is \(\prod_\ell\alpha^{e_\ell}\prod_{i<j}(e_j-e_i)\ne0\).
Here and below I use the Vandermonde formula and its monic polynomial variant in [Kra99, arXiv v3, §2.1, p. 5, (2.1)–(2.2)](../literature/pdf/Kra99--arxiv-v3.pdf#page=5).
I checked the product formula and its proof by divisibility and coefficient comparison there.
Replacing the successive powers by monic polynomials of the same degrees is a triangular change with diagonal entries one.

Column elimination on the first \(L\) derivatives of the \(f_j\) at zero in the \(t\) coordinate gives a new basis with distinct initial orders \(0\le u_1<\cdots<u_r<L\).
This only changes the Wronskian by a nonzero constant.
If the new functions have leading terms \(d_j t^{u_j}\), factor \(t^{u_j}\) from column \(j\) and \(t^{-i}\) from row \(i\) in Laurent series.
The residual entries are regular with constant coefficients \(d_j(u_j)_i\), where \((x)_i=\prod_{h=0}^{i-1}(x-h)\) and \((x)_0=1\).
This includes \(i>u_j\), when that constant is zero.
The residual determinant at zero is \(\prod_j d_j\prod_{p<j}(u_j-u_p)\ne0\).
It follows that
\[
             \operatorname{ord}_\alpha\det A
                =\sum_j u_j-\binom r2\le r(L-r),                   \tag{12}
\]
where the largest possible orders are \(L-r,\ldots,L-1\).
This argument also gives a nonzero Wronskian for any independent list with finite monomial support.

<a id="minors"></a>
## Four groups of exponents

Choose one nonzero column \(w_\ell\) of each nonzero coefficient matrix in (11).
The resulting \(r\)-by-\(L\) matrix \(W\) has integer entries of absolute value at most \(H\), and
\[
           w_\ell=\lambda_\ell T v_r(e_\ell),\qquad \lambda_\ell\ne0 .
\]
For \(I\subseteq\{1,\ldots,L\}\) put \(\mathcal V(I)=\prod_{i<j,\ i,j\in I}(e_j-e_i)\).
For \(|I|=r\) the absolute maximal minor on these columns satisfies
\[
  1\le\Delta_I=|\det T|\,\mathcal V(I)\prod_{\ell\in I}|\lambda_\ell|
                 \le (H\sqrt r)^r.                                 \tag{13}
\]
The lower bound uses nonvanishing and integrality.
The upper bound follows by orthogonalizing the columns, each of norm at most \(H\sqrt r\).
This is the singleton block case of [Nay18, arXiv:1704.05421v2, Theorem 1.1, pp. 1–2](../audits/literature/Nay18/readme.md#edition) on their positive definite Gram matrix, after taking square roots.

Take any integer \(p\ge1\) with \(2p\le\min(r,L-r)\).
Choose four disjoint groups \(G_1,G_2,G_3,G_4\) of \(p\) indices each, in increasing order from one group to the next.
Choose a common set \(F\) of \(r-2p\) other indices, possible since \(r+2p\le L\).
Write \(\Delta_{ij}=\Delta_{F\cup G_i\cup G_j}\).
In the ratio
\[
             R=\frac{\Delta_{13}\Delta_{24}}
                    {\sqrt{\Delta_{12}\Delta_{34}\Delta_{14}\Delta_{23}}}
\]
all scalar weights, factors involving \(F\) and differences within one group cancel by (13).
For one node from each group with respective exponents \(a<b<c<d\), use
\[
 (c-a)(d-b)=(b-a)(d-c)+(d-a)(c-b)
             \ge2\sqrt{(b-a)(d-c)(d-a)(c-b)} .
\]
Multiplying over the \(p^4\) choices counts each difference between two groups \(p^2\) times.
Thus \(R^{p^2}\ge 2^{p^4}\), and (13) gives
\[
                         2^{p^2}\le R\le(H\sqrt r)^{2r}.             \tag{14}
\]
Take \(p=q\) when \(q>0\).
For \(q=0\) the second bound of (3) is immediate.
If \(L\ge2r\) and \(r\ge2\), then \(q=\lfloor r/2\rfloor\ge r/3\), giving \(r\ll\log(2H)+\log r\).
Absorb the logarithm for large \(r\) and include bounded \(r\) by increasing the constant.
If \(L<2r\), use \(s\le2q+1\) to obtain the other bound of (4).
Together with (12) and the bounds after (5), this proves (6).

<a id="dual"></a>
## What the orthogonal complement preserves

Suppose \(s=L-r>0\).
Set \(P(x)=\prod_{\ell=1}^L(x-e_\ell)\) and form the \(s\)-by-\(L\) matrix \(\widehat W\) with columns
\[
                \widehat w_\ell=\frac{v_s(e_\ell)}
                                      {\lambda_\ell P'(e_\ell)} .
\]
For \(0\le h\le L-2\), interpolation of \(x^h\) at the \(L\) nodes gives
\[
       x^h=\sum_\ell e_\ell^h\frac{P(x)}{(x-e_\ell)P'(e_\ell)},
             \qquad \sum_\ell\frac{e_\ell^h}{P'(e_\ell)}=0 .
\]
The first equality follows by evaluating both sides at every node, and the second compares coefficients of \(x^{L-1}\).
Since the largest sum of the two row degrees is \(r+s-2\), we have \(W\widehat W^{\mathsf T}=0\).
The rank of \(\widehat W\) is \(s\) by Vandermonde independence.
As \(W\) is real, these rows span the orthogonal complement of its row space in \(\mathbb C^L\).

Put \(E=\{1,\ldots,L\}\), let \(|J|=s\) and set \(I=E\setminus J\).
The factors in \(\prod_{j\in J}|P'(e_j)|\) count pairs inside \(J\) twice and pairs between \(I\) and \(J\) once.
Thus this product equals \(\mathcal V(J)\mathcal V(E)/\mathcal V(I)\), giving
\[
       \widehat\Delta_J
       =\frac{\mathcal V(J)}{\prod_{j\in J}|\lambda_j P'(e_j)|}
       =\frac{\Delta_I}{|\det T|\,\mathcal V(E)\prod_{\ell\in E}|\lambda_\ell|}.
                                                                        \tag{15}
\]
Changing the basis of the complement multiplies all its absolute maximal minors by the same positive constant.
For the same four groups, use the \(s-2p\) indices outside the groups and \(F\) as the common set on the complementary side.
Taking complements interchanges the pairs \(13,24\), the pairs \(12,34\) and the pairs \(14,23\).
The two ratios \(R\) therefore agree exactly, and the construction of the common sets works in both directions.
The ratio of the largest to the smallest absolute maximal minor is also unchanged.
The available upper bound from (13) on this last ratio is \((H\sqrt r)^r\).

<a id="example"></a>
## Exponential growth in complementary dimension two

Take \(r\ge3\), \(L=r+2\) and index the nodes by \(j=0,\ldots,r+1\) with \(e_j=2^j\).
Let \(W_0\) have rows indexed by \(0\le i<r\), with entries \(2,-3,1\) in positions \(i,i+1,i+2\) and zero elsewhere.
Its first \(r\) columns are upper triangular with diagonal entries two.
Its kernel is spanned by \((1)_j\) and \((2^j)_j\), since both vectors satisfy the recurrence and the kernel has dimension two.
The matrix with columns \(v_r(e_j)/P'(e_j)\) for \(P(x)=\prod_{j=0}^{r+1}(x-e_j)\) has the same kernel by the interpolation calculation.
Hence there is a constant invertible rational \(T_0\) taking these columns to the columns of \(W_0\).

With \(D=\operatorname{diag}(z^{e_j})\), the integral matrix
\[
         A=W_0 D W_0^{\mathsf T}
           =T_0 B_r\left(\sum_j\frac{z^{e_j}}{P'(e_j)^2}\right)
                    T_0^{\mathsf T}
\]
has coefficient height at most nine and is invertible at \(z=1\) by the full row rank of \(W_0\).
Write \(W_0=X_1+X_2+X_3\) with ternary entries by splitting each entry into three summands.
Expanding the product as the nine terms \(X_u D X_v^{\mathsf T}\) and concatenating their columns and rows gives (5) with \(N=9L\).

Each chosen coefficient column in (11) is a nonzero multiple of the corresponding column of \(W_0\).
Such scalings cancel in \(R\), so use the complementary basis with columns \((1,e_j)^{\mathsf T}\) for \(W_0\).
For the four singleton groups with exponents \(1,2,x,2x\), where \(x=2^r\), their ratio is
\[
                    R=\frac{2(x-1)^2}{\sqrt{x(2x-1)(x-2)}}
                      \sim\sqrt{2x}.
\]
An integral basis of the complement with entries bounded polynomially in \(N\) would have minors of size two with polynomial upper bounds and absolute values at least one.
This contradicts the displayed growth of \(R\).
This example tests the height estimate alone.

<a id="trigger"></a>
## The multiplicity inherited from one polynomial

The coefficient matrix of \(B_j(f)\) at \(e_\ell\) is \(c_\ell v_j(e_\ell)v_j(e_\ell)^{\mathsf T}\).
The coefficient vectors of \(f,\theta f,\ldots,\theta^{j-1}f\) are independent for \(j\le L\), since a relation would give a polynomial of degree below \(j\) vanishing on all \(L\) nodes.
The calculation of (12) proves \(H_j\ne0\).
For \(j=L\), with \(E=\{1,\ldots,L\}\), factoring the matrix as a Vandermonde matrix times \(\operatorname{diag}(c_\ell z^{e_\ell})\) times the transpose of the Vandermonde matrix gives
\[
                        H_L=\mathcal V(E)^2\prod_\ell c_\ell z^{e_\ell}.
\]
In the coordinate \(z=\alpha e^t\), when \(K\ge r-1\) the orders of the first \(r\) successive derivatives starting with \(f\) are \(K,K-1,\ldots,K-r+1\).
They are distinct and their leading coefficients are nonzero.
Using these orders in (12) gives (7).

Now let \(f\) have rational coefficients and suppose the minimal polynomial of its root \(\alpha\) is reciprocal with a conjugate off the unit circle.
By reciprocity choose a conjugate \(\gamma\) with \(|\gamma|>1\).
Then \(\beta=1/\bar\gamma\) is also a conjugate.
Both have multiplicity \(K\) in \(f\) by factorization over \(\mathbb Q\) and separability.
Put \(c=\log(\gamma/\beta)=\log|\gamma|^2>0\).
The equations \(\theta^i f(\gamma)=\theta^i f(\beta)=0\) for \(0\le i<K\) say that the nonzero vector \((c_\ell\beta^{e_\ell})_\ell\) is annihilated by the matrix of values at \(e_\ell\) of
\[
              x^i,\quad e^{cx}x^i\qquad(0\le i<K).                   \tag{16}
\]
At any \(2K\) distinct real nodes this square evaluation matrix is invertible.
Indeed a singular real matrix would give real polynomials \(P,Q\) of degrees below \(K\), at least one nonzero, such that \(P(x)+e^{cx}Q(x)\) vanishes at those nodes.
If \(Q=0\) the degree bound is impossible.
Otherwise \(K\) applications of Rolle's theorem give at least \(K\) distinct real zeros of
\[
                       e^{cx}(d/dx+c)^K Q(x).
\]
The polynomial factor has the degree of \(Q\) and leading coefficient multiplied by \(c^K\), a contradiction.
For \(L\le2K\) we could add nodes to obtain a square matrix, so the original columns would be independent even over \(\mathbb C\).
This contradicts (16) and proves (8).

<a id="measure"></a>
## The cases needed for small positive measure

Suppose \(A=T B_r(f)S\) has (5) with \(f\) rational as in the statement.
Multiplication on the right by \(S\) just takes constant linear combinations of the \(r\) functions in the Wronskian.
Every coefficient matrix at \(e_\ell\) stays nonzero under both multiplications, and \(\det A=(\det T)(\det S)H_r\).
For \(K=r-1\) the order in (7) is zero.
For \(K\ge r\) and \(\alpha\) nontorsion we have \(k=\operatorname{ord}_\alpha\det A>0\).

Let \(F\) be the primitive irreducible integer polynomial of \(\alpha\) with positive leading coefficient.
For the full signed matrix of size \(n=2(N+r)\) constructed from (5), the order of its determinant at \(\alpha\) is \(k\).
Separability gives divisibility by \(F^k\) over \(\mathbb Q\), and [Gauss's lemma, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) gives divisibility over \(\mathbb Z\) since \(F^k\) is primitive.
Thus [C1008 v1, the signed determinant estimate](Yin_C_G1008_v1.md#limits) gives
\[
                         0<k\,m(F)\le \tfrac12 n\log n.             \tag{17}
\]
If \(F\) is nonmonic, \(m(F)\ge\log 2\).
If \(F\) is monic and nonreciprocal, apply [Smy71, published edition, main theorem, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) to the algebraic integer \(\alpha\ne0,1\).
It gives \(m(F)\ge\log\theta_0\) for the real root \(\theta_0>1\) of \(x^3-x-1\).
The [source inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) covers the full published proof.
In both cases (17) gives (6) since \(n\le4N\).
For monic reciprocal \(F\), positivity in (17) and the root formula give a conjugate outside the unit circle.
Now (8) gives \(L\ge2K+1\ge2r+1\), so (6) follows from the integral Wronskian estimate.
This proves the bound for all the stated nontorsion points with \(K\ge r-1\).

<a id="interval"></a>
## Orders between two nonvanishing Hankel determinants

For \(1\le j<L\) we have
\[
            H_{j-1}H_{j+1}=H_j\theta^2 H_j-(\theta H_j)^2.           \tag{18}
\]
The underlying determinant identity is [Kra23, arXiv v5, Proposition 2, (3.3), p. 9](../literature/pdf/Kra23--arxiv-v5.pdf#page=9).
I checked the statement for two ordered row deletions and two ordered column deletions.
Here both pairs are the last two indices of \(B_{j+1}(f)\).
For completeness, eliminate against the first \(j-1\) rows and columns over \(\mathbb C(z)\), possible because \(H_{j-1}\ne0\).
For \(j=1\) use the empty leading block.
If \(D\) is the remaining two by two matrix, the full determinant is \(H_{j-1}\det D\), and keeping just one of these two rows and one of these two columns gives \(H_{j-1}\) times the corresponding entry of \(D\).
Taking the determinant of these four minors gives \(H_{j-1}H_{j+1}\).

Keeping index \(j-1\) on both sides, with indices starting at zero, gives \(H_j\).
Differentiating \(H_j\) by rows with \(\theta\) shifts each differentiated row to the next, so only the last row contributes.
The minor keeping row \(j\) and column \(j-1\) is therefore \(\theta H_j\), and the transpose gives the other off-diagonal entry.
Differentiating that row-shifted minor by columns shifts only the last column in the surviving term, giving \(\theta^2H_j\) for the minor keeping index \(j\) on both sides.
This proves (18).

If \(H_j(\alpha e^t)=d t^{k_j}+O(t^{k_j+1})\) with \(d\ne0\) and \(k_j>0\), the leading term on the right of (18) is \(-k_j d^2t^{2k_j-2}\), including for \(k_j=1\).
Consequently \(k_{j-1}+k_{j+1}=2k_j-2\).
The endpoints \(0,L\) have order zero.
Between consecutive zero orders \(a,b\), the difference between \(k_j\) and \((j-a)(b-j)\) has zero second difference and vanishes at both ends.
This proves (9).

<a id="limits"></a>
## The remaining interval test

When \(A=T B_r(f)S\) has the representation (5), a positive order \(k_r\) with \(a=0\) in (9) gives \(K=k_1=b-1\ge r\).
This is precisely a case covered by (7) and the bound following (8).
Conversely, from a positive \(k_r\) alone one cannot infer \(K\ge r\).
For example \(f=1+z-z^2\) has \(H_2=z(1-4z-z^2)\).
At \(\alpha=\sqrt5-2\) we have \(0<\alpha<1\), \(f(\alpha)=5\alpha\ne0\), \(k_2=1\) and \(k_3=0\).

Here \(B_2(f)\) itself has (5) with \(N=6\).
The nodes zero and one each use one outer product.
At node two write \(v_2(2)=(1,1)^{\mathsf T}+(0,1)^{\mathsf T}\) and use the four outer products in the expansion of \(-v_2(2)v_2(2)^{\mathsf T}\).

The remaining test for rational \(f\) in this construction is to find or exclude a sequence with \(A=T B_r(f)S\) as in (5), nontorsion \(\alpha\), \(N\to\infty\), and
\[
 L<2r,\qquad 1\le a<r<b\le L,\qquad
                  \frac{(r-a)(b-r)}{N\log(2N)}\longrightarrow\infty ,
\]
where \(a,b\) are consecutive indices of order zero at that same point.
Since \(2N\le n\le4N\), (9), (10) and (17) would then give primitive integer factors of positive total logarithmic measure tending to zero.
The numerical bounds alone allow, for instance, \(s=\lfloor\sqrt r\rfloor\), \(L=r+s\), \(N=9L\), \(H=N\), \(a=\lfloor3r/4\rfloor\) and \(b=r+\lfloor s/2\rfloor\) for large \(r\).
These choices satisfy (3)–(4) with the proposed order of size \(r^{3/2}\).
They supply no polynomial or matrices realizing that interval.
The four-group argument on the complement repeats (14) by (15).
Whether the interval can occur with the required signed realization remains open here.
The bounds above leave the general multiplicity question for signed monomial determinants unresolved.

## Assessment history

### Decision tensor-and-wronskian

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:45 |
| status | proved |
| reason | I adopt (1) through (9) with the realization and coefficient hypotheses as written after R3035. The cycle argument requires a point of infinite order and preserves the zero pattern. I checked the exponent count, the four ordered groups in the minors, and the division into the reciprocal and positive gap cases. Consecutive nonvanishing Hankel determinants delimit a residual problem even when the first one after index zero is nonzero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v4](#statement) | Tensor products at a nontorsion point preserve the stated normalized upper bound. An integral Wronskian with many exponents has a coefficient constraint. The order of each Hankel determinant is determined by the two surrounding nonvanishing indices. |
| argument | [Sign matrices](#signs) | Conversion and the cost of sharing exponents. |
| argument | [Rank drop](#rank) | Multiplicity from successive derivatives. |
| argument | [Tensor products](#tensor) | The identity at one point extends by cycles. |
| argument | [Wronskian orders](#orders) | The size of the support controls the largest orders. |
| argument | [Ordered minors](#minors) | The cross ratio controls the coefficient size. |
| argument | [Complementary minors](#dual) | The same cross ratio in the smaller dimension. |
| argument | [Example](#example) | Exponential ratios in dimension two. |
| argument | [One polynomial](#trigger) | Orders inherited from a common zero and a bound using reciprocal conjugates. |
| argument | [Measure](#measure) | Excluding the cases with an independent positive gap. |
| argument | [Hankel determinants](#interval) | The exact order between nonvanishing indices. |
| argument | [Scope](#limits) | The asymmetric interval is still possible. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#limits) | Construction threshold. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable Jensen formula. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Determinant estimate. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The nonreciprocal gap. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Inspected proof and qualifications. |
| review | [R3035](../audits/reviews/Yin_R_G3035_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-tensor-and-wronskian)
