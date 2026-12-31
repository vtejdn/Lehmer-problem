---
author: Yin
---

# Interior intervals of Hankel determinants and the cost of a ternary representation

<a id="origin"></a>
## Which intervals can occur with short ternary matrices?

On 31 December 2026 UTC I developed this argument as a delegated proof writer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [determinant construction in S73](../strategies/Yin_S_G0073.md#mechanism) seeks a nontorsion zero whose order grows faster than the logarithmic measure bound for the determinant.
The [remaining question in C1008 v4](Yin_C_G1008_v4.md#limits) concerns a long interval of vanishing Hankel determinants extending much farther to the left of the chosen index than to its right.
Following the suggestion in the assignment, I interpolate the moment weights and compare their conjugates.
I also identify the two rational spaces whose bases determine the exact cost.
A conditional construction tests how much one can learn from the maximal minors of these spaces.

<a id="statement"></a>
## Interpolation, multiplicity and simultaneous choices of bases

Use natural logarithms and the [Haar probability integral of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable deduction](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, TIFR edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m\left(c\prod_i(z-\gamma_i)\right)=\log|c|+\sum_i\log\max(1,|\gamma_i|),\qquad c\ne0 .
\]
Roots count with multiplicity and Laurent monomials with coefficient one have measure zero in this logarithmic convention.

Let \(E\subset\mathbb Z\) have \(L\ge2\) elements in increasing order and take
\[
 f(z)=\sum_{e\in E}c_ez^e,\qquad c_e\in\mathbb Q^\times,\qquad
 D(t)=\prod_{e\in E}(t-e),\qquad B(z)=\sum_{e\in E} B_e z^e,\qquad
 B_e=\frac{1}{c_eD'(e)^2}.
\]
Write \(\theta=z\,d/dz\), \(v_j(t)=(1,t,\ldots,t^{j-1})^{\mathsf T}\), and
\[
 M_j(f)=(\theta^{i+l}f)_{0\le i,l<j},\qquad H_j=\det M_j(f)
 \quad(1\le j\le L),\qquad H_0=1 .
\]
Fix \(1\le r<L\) and put \(s=L-r\).

**Interior intervals.**
Suppose \(\alpha\in\mathbb C^\times\) has infinite multiplicative order and \(a,b\) are consecutive members of \(\{j\in\{0,\ldots,L\}\mid H_j(\alpha)\ne0\}\) with \(1\le a<r<b\le L\).
Then \(\alpha\) is algebraic and [C1008 v4, (9)](Yin_C_G1008_v4.md#interval) gives
\[
 k=\operatorname{ord}_\alpha H_r=(r-a)(b-r).                         \tag{1}
\]
There are polynomials \(q,p\in\mathbb Q(\alpha)[t]\) with \(q\) monic such that
\[
 \deg q=a,\qquad \deg p=L-b,\qquad
 p(e)=c_e\alpha^e D'(e)q(e)\quad(e\in E).                            \tag{2}
\]
Their monic greatest common divisor is the product of \(t-e\) over the \(g\) nodes where \(q(e)=0\).
If two conjugates of \(\alpha\) have positive real quotient different from one, then
\[
                         2(b-a)+3g\le L+1.                         \tag{3}
\]
This includes a reciprocal minimal polynomial with a conjugate off the unit circle.
For \(b=L\) one has \(a=L-1-\operatorname{ord}_{\alpha^{-1}} B\).
Conversely, if \(\nu=\operatorname{ord}_{\alpha^{-1}}B\) and \(1\le L-1-\nu<r<L\), the interval containing \(r\) has \(a=L-1-\nu\) and \(b=L\).

**Exact cost.**
For any \(f,r\) as above, independently of \(\alpha\), let \(N_{\min}\) be the least width \(N\) in
\[
 T M_r(f) S=U\operatorname{diag}(z^{d_1},\ldots,z^{d_N})V,\qquad
 T,S\in\operatorname{GL}_r(\mathbb C),                               \tag{4}
\]
where \(T,S\) are constant, \(d_i\in\mathbb Z\) may repeat and \(U,V\) have sizes \(r\times N,N\times r\) with entries in \(\{0,1,-1\}\).
For \(x\in(\mathbb Q^\times)^E\) define
\[
 K_s(x)=\left\{w\in\mathbb Q^E\,\middle|\,
          \sum_{e\in E}x_e e^j w_e=0\quad(0\le j<s)\right\}.
\]
For \(x_e y_e=B_e\) at every node, let \(X,Y\) run over integer matrices whose rows are bases over \(\mathbb Q\) of \(K_s(x),K_s(y)\), respectively.
No generation of the full integer lattices is required.
Denote their columns by \(X_e,Y_e\) and the maximum absolute entry of a vector by \(\|\cdot\|_\infty\).
Then
\[
 \mathcal N(x,y)=\min_{X,Y}\sum_{e\in E}\|X_e\|_\infty\|Y_e\|_\infty,
 \qquad
 \boxed{N_{\min}=\min_{\substack{x,y\in(\mathbb Q^\times)^E\\ x_e y_e=B_e\ (e\in E)}}
                    \mathcal N(x,y).}                              \tag{5}
\]
Let \(h_s(x)\) be the logarithm of the largest absolute maximal minor of a rational row basis of \(K_s(x)\) after scaling the whole list of minors to relatively prime integers.
A basis change multiplies the list by a common nonzero rational, so this is well defined.
If \(\mathcal N(x,y)\le N\), then
\[
                 \max(h_s(x),h_s(y))\le r\log(N/\sqrt r).           \tag{6}
\]
For \(L<2r\) and a representation (4) we have \(s^2\ll r\log(2N)\).
In this range \(r-a\le A s\) in (1) gives \(k\ll A N\log(2N)\) for any \(A>0\).

**Equality and a conditional family.**
Equality in (3) occurs with \(b=L\), \(g=0\), \(f(\alpha)\ne0\) and \(k/(L\log(2L))\to\infty\) in the [quadratic examples](#quadratic).
There \(\log N_{\min}\gg s\log L\).

Fix a monic irreducible reciprocal \(P\in\mathbb Z[z]\) of degree \(d\) with \(\mu=m(P)>0\) and a root \(\alpha\) of modulus greater than one.
For every sufficiently large integer \(u\) depending on \(P\), there are data as above with nonnegative exponents, \(B\in\mathbb Z[z]\), \(f(\alpha)\ne0\) and
\[
 \begin{gathered}
  2u+2\le L\ll_P u,\qquad
  s=\left\lceil\frac{L\log(2L)}{u\sqrt\mu}\right\rceil,\qquad r=L-s,\qquad L<2r,\\
  1\le a<r<b=L,\qquad \nu=\operatorname{ord}_{\alpha^{-1}}B\ge u,\qquad
  k=s(\nu+1-s)\ge\frac{L\log(2L)}{2\sqrt\mu}.
 \end{gathered}                                                       \tag{7}
\]
For \(x_e=1,\ y_e=B_e\) these same data satisfy
\[
 \max(h_s(x),h_s(y))\le 4\sqrt\mu\,L\log(2L)+o_P(L\log(2L)),
 \qquad \mathcal N(x,y)\ge 2^s.                                     \tag{8}
\]
The limit in the error term is taken first as \(u\to\infty\) for fixed \(P\).
Thus if such \(P\) exist with \(\mu\to0^+\), one can have \(k/(L\log(2L))\to\infty\) and both heights \(o(L\log(2L))\) while the cost for this particular choice of weights grows faster than every fixed power of \(L\).
The estimate from below in (8) concerns the inner minimum in (5).
All implied constants without a subscript are absolute.

<a id="interval"></a>
## The nonvanishing indices and the moment equations

For any integer \(h\) the binomial formula gives
\[
 M_j(z^h f)=z^h R_j(h)M_j(f)R_j(h)^{\mathsf T},\qquad
 R_j(h)_{il}=\binom il h^{i-l}\quad(0\le l\le i<j)
\]
with zero entries above the diagonal and diagonal entries one.
Indeed \(\theta^i(z^h f)=z^h(\theta+h)^i f\), and the row and column shifts combine to give \((\theta+h)^{i+l}\) at \((i,l)\).
Thus \(H_j\) gains the factor \(z^{hj}\), and (4) retains its width with \(T R_r(h)^{-1}\), \(R_r(h)^{-\mathsf T} S\) and exponents \(d_i+h\).
Choose \(h\) large enough for all exponents in use to become nonnegative.
The [nonvanishing calculation of C1008 v4](Yin_C_G1008_v4.md#trigger) shows that every \(H_j\) is a nonzero Laurent polynomial and \(H_L(\alpha)\ne0\).
Here \(H_r(\alpha)=0\) in the interior case, proving algebraicity after clearing negative powers.
This shift also justifies (1) for the stated Laurent inputs.

Put \(w_e=c_e\alpha^e\) and \(\ell(G)=\sum_e w_e G(e)\).
The matrix \(M_j(f)(\alpha)\) represents the bilinear pairing \(\ell(G_1G_2)\) in the monomial basis of degrees below \(j\).
Invertibility at \(a\) gives a unique monic \(q\) of degree \(a\) with \(\ell(qt^i)=0\) for \(0\le i<a\) by solving for its lower coefficients.
Let \(m\) be the first index with \(\ell(qt^m)\ne0\).
We have \(a\le m\le L-1\), since the first \(L\) moments determine the vector \((w_eq(e))_e\) by [Vandermonde inversion](Yin_C_G1008_v4.md#orders), and \(q\) cannot vanish at all nodes.
For \(a<j\le m\), the nonzero \(q\) is in the kernel of the pairing at size \(j\).
At size \(m+1\) use the ordered basis
\[
             1,t,\ldots,t^{a-1},\ q,tq,\ldots,t^{m-a}q .
\]
The cross terms vanish because their moments against \(q\) have indices at most \(m-1\).
The second diagonal block has entries \(\ell(q^2t^{i+l})\) for \(0\le i,l\le m-a\).
These vanish for \(i+l<m-a\) and equal \(\ell(qt^m)\) for \(i+l=m-a\), by monicity.
Reversing the columns makes the block triangular with nonzero diagonal.
Thus \(H_{m+1}(\alpha)\ne0\), so \(m=b-1\).

Define \(p\) by
\[
 \frac{p(t)}{D(t)}=\sum_{e\in E}\frac{w_e q(e)}{t-e}
                   =\sum_{j\ge0}\ell(qt^j)t^{-j-1} .                \tag{9}
\]
The last equality is an expansion at infinity.
Multiplication by \(D\) gives a polynomial, and the first nonzero term has index \(b-1\), so \(\deg p=L-b\).
Evaluation after multiplication gives (2).

If \(p,q\) share a root outside \(E\), divide both by its linear factor over \(\mathbb C\).
The resulting polynomials \(p_1,q_1\) still satisfy the node equations in (2) with the same weights.
The same is true on dividing by \(t-e_0\) if both have a zero of order at least two at \(e_0\in E\), because then both quotients vanish at \(e_0\).
In either case (9) holds for the quotients by interpolation of \(p_1\) at the \(L\) nodes.
Now \(\deg p_1=L-b-1\), so the expansion starts at \(t^{-b-1}\), giving \(\ell(q_1t^j)=0\) for \(0\le j<a\).
This contradicts \(H_a(\alpha)\ne0\) since \(q_1\ne0\) has degree below \(a\).
At every node \(p(e)=0\) exactly when \(q(e)=0\), proving the claim about their common divisor.

<a id="conjugates"></a>
## Comparing two sets of interpolated values

Write \(p_0,q_0\) for the quotients by the monic common divisor.
The excluded \(g\) nodes are the same under every embedding of \(\mathbb Q(\alpha)\) because the nodes are rational.
Use subscripts \(\gamma,\eta\) for the images of \(p_0,q_0\) under embeddings sending \(\alpha\) to \(\gamma,\eta\), respectively.
At all other nodes the factors \(c_eD'(e)\) cancel and
\[
       (\gamma/\eta)^e p_\eta(e)q_\gamma(e)=p_\gamma(e)q_\eta(e).
\]
Each polynomial product has degree \(n=a+L-b-2g\).
For \(c=\log(\gamma/\eta)\in\mathbb R\setminus\{0\}\) the two sides are values of \(\exp(ct)R(t)\) and \(S(t)\).
Take real or imaginary parts of the coefficients so that the resulting real \(R\) is nonzero.
The [Rolle argument in C1008 v4, (16)](Yin_C_G1008_v4.md#trigger) applies with degree bound \(n\).
Indeed \(n+1\) derivatives kill \(S\) and leave \(\exp(ct)(d/dt+c)^{n+1}R\) with a nonzero polynomial factor of degree at most \(n\).
At least \(2n+2\) real zeros of the difference would force at least \(n+1\) zeros of that factor.
Hence \(L-g\le2n+1\), which is (3).
For a reciprocal minimal polynomial as in the statement take \(|\gamma|>1\) and \(\eta=1/\bar\gamma\), giving quotient \(|\gamma|^2\).

<a id="endpoint"></a>
## Recovering the interval ending at the last determinant

Let \(Q\) be the polynomial of degree below \(L\) determined by
\[
 Q(e)=\frac{1}{w_eD'(e)}=B_e\alpha^{-e}D'(e),\qquad
 \frac{Q(t)}{D(t)}=\sum_{e\in E}\frac{B_e\alpha^{-e}}{t-e}.          \tag{10}
\]
The second identity follows by matching residues, or by multiplying through by \(D(t)\) and evaluating at all nodes.
The coefficient of \(t^{-j-1}\) on the right is \((\theta^jB)(\alpha^{-1})\).
Since \(\alpha^{-1}\ne0\), its first nonzero index is \(\nu\), as seen in the local coordinate \(z=\alpha^{-1}\exp(t)\).
Thus \(\deg Q=L-1-\nu\).
When \(b=L\), (2) has constant nonzero \(p\), so \(Q=q/p\) and \(\deg Q=a\).

Conversely put \(a=L-1-\nu\) in the indicated range.
Use the [interpolation calculation in C1008 v4](Yin_C_G1008_v4.md#dual) and also interpolate \(t^{L-1}\) itself.
Comparison of the coefficients of \(t^{L-1}\) gives
\[
 \ell(Qt^j)=\sum_{e\in E}\frac{e^j}{D'(e)}
       =\begin{cases}0&0\le j<L-1,\\1&j=L-1.\end{cases}
\]
It follows that \(H_j(\alpha)=0\) for \(a<j<L\).
At size \(L\) use the [preceding block calculation](#interval) with \(m=L-1\) and the monic rescaling of \(Q\).
The second block is invertible and the cross terms vanish.
Since \(H_L(\alpha)\ne0\), the first block is also invertible, proving \(H_a(\alpha)\ne0\).

<a id="weights"></a>
## Rational weights from the coefficient matrices

For \(x\in(\mathbb Q^\times)^E\) put
\[
             W(x)=\left(\frac{v_r(e)}{x_eD'(e)}\right)_{e\in E},
\]
where the displayed vectors are columns.
The rows belong to \(K_s(x)\) since their products with the defining rows sum to \(\sum_e e^j/D'(e)=0\) for degrees through \(r+s-2=L-2\).
The \(s\) defining rows are independent, and \(W(x)\) has rank \(r\) by the same Vandermonde formula.
Thus its rows are a basis and each column is nonzero.
Every other rational row basis is obtained by an invertible rational left multiplication.
Clearing row denominators produces admissible integral bases for (5).

Suppose (4) holds.
The coefficient at \(e\in E\) is the nonzero rank-one integer matrix
\[
                   A_e=c_e T v_r(e)v_r(e)^{\mathsf T}S .
\]
If \(n_e\) indices in (4) have \(d_i=e\), each entry of \(A_e\) has absolute value at most \(n_e\).
Terms at exponents outside \(E\) sum to zero.
Divide a nonzero column of \(A_e\) by the positive greatest common divisor of its entries to obtain a primitive integer vector \(X_e\).
All columns are rational multiples of \(X_e\), and each multiplier is integral since its reduced denominator divides every entry of \(X_e\).
Thus \(A_e=X_eY_e^{\mathsf T}\) for an integer vector \(Y_e\), with
\[
  \|X_e\|_\infty\|Y_e\|_\infty=\max_{i,l}|(A_e)_{il}|\le n_e.
\]
Writing \(X,Y\) for the corresponding column matrices, the column and row lines give scalars
\[
       X_e=\lambda_e T v_r(e),\qquad Y_e=\rho_e S^{\mathsf T}v_r(e),
       \qquad \lambda_e\rho_e=c_e.                                  \tag{11}
\]

We can choose the scalars rational by rescaling \(T,S\) inversely.
For \(r=1\) take the new \(T=1\), the new \(S\) equal to the old scalar product \(TS\), and \(\lambda_e=X_e,\ \rho_e=c_e/X_e\).
For \(r\ge2\) take \(I\subset E\) of size \(r\), with \(V_I\) the matrix of columns \(v_r(i)\) for \(i\in I\).
For \(e\notin I\) the \(i\)-th coordinate in the basis \(X_I\) is
\[
      (X_I^{-1}X_e)_i
        =\frac{\lambda_e}{\lambda_i}(V_I^{-1}v_r(e))_i
        =\frac{\lambda_e}{\lambda_i}
           \prod_{j\in I\setminus\{i\}}\frac{e-j}{i-j}.
\]
The product follows by interpolation of each component of \(v_r\).
It is rational and nonzero, and the left side is rational because \(X_I\) is integral and invertible.
There is at least one node outside \(I\), so comparison first with that node and then with a fixed \(i_0\in I\) proves \(\lambda_e/\lambda_{i_0}\in\mathbb Q^\times\) for every \(e\).
Multiply \(T\) by \(\lambda_{i_0}\) and divide \(S\) by it.
The new \(\lambda_e\) are the indicated ratios and the new \(\rho_e=c_e/\lambda_e\) are rational as well.

With these choices set
\[
                  x_e=\frac1{\lambda_eD'(e)},\qquad
                  y_e=\frac1{\rho_eD'(e)} .
\]
Then \(x_e y_e=B_e\), and (11) gives \(X=T W(x)\), \(Y=S^{\mathsf T} W(y)\).
Each matrix consists of \(r\) independent rational rows satisfying the required equations, hence gives a rational basis.
Their cost is at most \(\sum_{e\in E} n_e\le N\).

<a id="cost"></a>
## Realizing the minimum and bounding the minors

Given \(x,y,X,Y\) in (5), choose invertible rational \(T,S\) with \(X=T W(x)\), \(Y=S^{\mathsf T} W(y)\).
The equality \(1/(x_e y_e D'(e)^2)=c_e\) gives
\[
                 X\operatorname{diag}(z^e)_{e\in E}Y^{\mathsf T}
                    =T M_r(f)S .
\]
For an integer vector \(v\), sum the vectors with entries \(\operatorname{sgn}(v_i)\mathbf 1_{\{|v_i|\ge j\}}\) over \(1\le j\le\|v\|_\infty\).
The sum equals \(v\) and each summand is ternary.
Using this expansion on both sides of \(X_eY_e^{\mathsf T}\) gives \(\|X_e\|_\infty\|Y_e\|_\infty\) ternary outer products with exponent \(e\).
Concatenation realizes (4).
Both minima in (5) exist since the sets of costs are nonempty sets of positive integers, taking for instance \(x_e=1,\ y_e=B_e\).
Together with the [coefficient factorization](#weights) this proves (5) and \(L\le N_{\min}\).

For \(\mathcal N(x,y)\le N\) use bases attaining this minimum.
Their columns are nonzero and integral, so each of \(\sum_e\|X_e\|_\infty,\sum_e\|Y_e\|_\infty\) is at most \(N\).
On any \(r\) columns \(I\) the [column norm bound of C1008 v4, (13)](Yin_C_G1008_v4.md#minors) applied before taking a common maximum gives
\[
              |\det X_I|\le r^{r/2}\prod_{i\in I}\|X_i\|_\infty
                              \le r^{r/2}(N/r)^r .
\]
The last step uses the arithmetic mean of the \(r\) norms.
Removing the common divisor can only decrease the maximum, and the same proof for \(Y\) gives (6).

For later use put \(\Delta(J)=\prod_{i<j,\ i,j\in J}(j-i)\).
For \(I=E\setminus J,\ |J|=s\), the [complementary formula in C1008 v4, (15)](Yin_C_G1008_v4.md#dual) gives
\[
 \det W(x)_I=
 (-1)^{\binom r2+\#\{(i,j)\in I\times J\,\mid\,i<j\}}
 \frac{\Delta(J)\prod_{j\in J}x_j}{\Delta(E)\prod_{e\in E}x_e}.       \tag{12}
\]
Indeed the sign counts the negative factors of \(\prod_{i\in I}D'(i)\) and the Vandermonde on \(I\) is positive in increasing order.
Thus for integral \(x\), the absolute primitive minors are bounded by the corresponding \(\Delta(J)\prod_{j\in J}|x_j|\).

After the [common exponent shift](#interval), write \(f_h=z^h f\).
The right basis change takes constant linear combinations of \(f_h,\theta f_h,\ldots,\theta^{r-1}f_h\).
This gives the integral Wronskian of C1008 v4 with coefficient bound \(H=N\) and support size \(L\), since both basis changes preserve every nonzero coefficient matrix.
For \(L<2r\) apply [C1008 v4, (4)–(5)](Yin_C_G1008_v4.md#statement) to get \(s^2\ll r\log(2Nr)\ll r\log(2N)\) since \(r\le N\).
Now \(b-r\le s\) and (1) give the asserted estimate when \(r-a\le A s\).

<a id="quadratic"></a>
## Equality in the conjugate bound

For an integer \(u\ge1\) set
\[
  T_u=4u+2,\qquad P_u(z)=z^2-T_u z+1,\qquad B=P_u^u,
  \qquad E=\{0,\ldots,2u\},\qquad c_e=\frac1{B_eD'(e)^2}.
\]
The two roots are \(\alpha>1\) and \(\alpha^{-1}\in(0,1)\).
A rational root of this monic integer quadratic would be an integer dividing one, and neither sign is a root.
Thus \(P_u\) is irreducible, \(\alpha=T_u-\alpha^{-1}>4u+1\), and \(m(P_u)=\log\alpha\).
Since \(B(-z)=(1+T_u z+z^2)^u\), the sign of \(B_e\) is \((-1)^e\) and \(|B_e|\ge\binom{2u}{e}\) by comparison with \((1+z)^{2u}\).
In particular all the prescribed coefficients exist.

Here \(D'(e)=(-1)^{2u-e}e!(2u-e)!\) and \(B_{2u}=1\).
Relative to the absolute leading term of \(f(\alpha)\), the sum of the absolute values of its other terms is
\[
 \sum_{j=1}^{2u}\frac{\binom{2u}{j}^2}{|B_{2u-j}|\alpha^j}
 \le (1+\alpha^{-1})^{2u}-1<\exp(1/2)-1<1 .
\]
This proves \(f(\alpha)\ne0\).
Take \(s=\lfloor\sqrt u\rfloor\) and \(r=2u+1-s\).
Since \(\nu=u\), (10) gives \(a=u<r<b=L=2u+1<2r\) and \(g=0\) because \(p\) is constant.
Thus (3) is an equality and \(k=s(u+1-s)\) has order \(u^{3/2}\) as \(u\to\infty\).

In a minimizing representation (4) each entry has modulus at most \(N_{\min}\) on the unit circle.
The row norm bound used in [C1008 v1](Yin_C_G1008_v1.md#limits) therefore gives \(|\det(T M_r(f)S)|\le(N_{\min}\sqrt r)^r\) there.
The determinant is integral and has order \(k\) at \(\alpha\).
As in [C1008 v4, (17)](Yin_C_G1008_v4.md#measure), remove a Laurent monomial and use separability to obtain divisibility by \(P_u^k\) over the rationals.
Since \(P_u^k\) is monic, division of the integral polynomial gives an integral quotient, of nonnegative logarithmic measure.
Consequently
\[
        k\log\alpha\le r\log(N_{\min}\sqrt r)\le\tfrac32 r\log N_{\min}.
\]
Since \(k/r\gg s\) and \(\alpha>4u+1\), this proves \(\log N_{\min}\gg s\log L\).

<a id="volume"></a>
## A multiple of a prescribed polynomial with bounded coefficients

Fix \(P,d,\mu,\alpha\) as in (7).
Choose a positive integer \(C\) so large that
\[
           \frac{d^2}{C}\log\frac{\exp(1)(C+d)}{d}\le\mu .           \tag{13}
\]
This is possible since \(d\) is fixed and \(\mu>0\).
For a positive integer \(u\) put \(M=Cu,\ n=(C+d)u\).
Multiplication by \(P^u\) on polynomials of degree below \(M\), in ascending coefficient order, has an integral \(n\times M\) matrix \(A\) of rank \(M\).
We bound the covolume \(V_A\) of \(A\mathbb Z^M\) in its \(M\)-dimensional real span with the induced Euclidean volume.

I use the ordinary Cauchy–Binet formula in [Kni14, arXiv v3, (1), p. 1](../audits/literature/Kni14/readme.md#edition).
I checked the statement with transpose and matching row sets in that edition.
Only the multiplication identity is needed and the following expansion gives it here.
For a product with inner dimension \(l\ge M\), expand an \(M\)-rowed square minor by multilinearity in its columns.
Repeated inner indices give zero, and grouping the permutations of each \(M\)-element inner set gives the product of the two corresponding minors with increasing index orders.
This works also for complex factors with no conjugation.
For the final real \(A\), the square of the volume of its column parallelepiped is \(\det(A^{\mathsf T}A)\), as seen by writing the columns in orthonormal coordinates in their span.
Thus \(V_A\) is the Euclidean norm of its list of \(M\)-rowed minors.

Factor multiplication by \(P^u\) into \(du\) successive multiplications by \(z-\beta\), with each root of \(P\) used \(u\) times.
A step from \(l\) to \(l+1\) coefficients has entries \(-\beta\) and \(1\) in rows \(j,j+1\) of column \(j\), with all other entries zero.
In a nonzero term of a square minor the chosen row indices must increase with the column indices, since the allowed pairs of successive rows overlap in at most one row and repetitions are forbidden.
There is at most one such term, so every minor of size \(M\) has absolute value at most \(\max(1,|\beta|)^M\).
The multiplication identity expresses the new list of maximal minors as a matrix times the old list.
The matrix has \(\binom{l+1}{M}\) rows and \(\binom{l}{M}\) columns indexed by the output and input row sets, and entries equal to the corresponding minors of this step.
The Euclidean norm increases by a factor at most
\[
 \sqrt{\binom{l+1}{M}\binom{l}{M}}\max(1,|\beta|)^M
                  \le\binom{n}{M}\max(1,|\beta|)^M ,
\]
since the sum of absolute input coordinates is at most \(\sqrt{\binom{l}{M}}\) times their Euclidean norm.
Starting with the identity of size \(M\), whose list consists of one entry equal to one, gives
\[
 V_A\le\binom{n}{M}^{du}\exp(Mu\mu),\qquad
 \frac{\log V_A}{M}\le
 u\left(\mu+\frac{d^2}{C}\log\frac{\exp(1)(C+d)}{d}\right)\le 2\mu u . \tag{14}
\]
Here monicity gives \(\sum_\beta\log\max(1,|\beta|)=\mu\) over the roots of \(P\) once.
For the binomial bound take \(h=du=n-M\) and use \(\binom{n}{h}(h/n)^h\le(1+h/n)^n\le\exp(h)\).

Use a closed cube of side \(2V_A^{1/M}\) in orthonormal coordinates of the span.
Its volume is \(2^M V_A>V_A\).
This is the strict difference argument of [C147 v227](Yin_C_G0147_v227.md#lattice), with attribution to [Fuk19, Spring 2019, §1.3, Theorems 1.3.1–1.3.2, pp. 10–11](../audits/literature/Fuk19/readme.md#edition).
I checked the strict volume proof for the unit lattice there.
For the present lattice integrate the number of translates of a point lying in the cube over a half-open fundamental parallelepiped.
Its lattice translates partition the span, so the integral equals the cube volume and the mean exceeds one.
Two distinct points in the cube therefore differ by a nonzero lattice vector.
Its length is at most \(2\sqrt M V_A^{1/M}\).
This vector gives a nonzero \(F\in P^u\mathbb Z[z]\) with
\[
          \deg F<n,\qquad \log\|F\|_\infty
          \le \log(2\sqrt M)+2\mu u\le3\mu u                         \tag{15}
\]
for all sufficiently large \(u\) at fixed \(P\), where the norm refers to coefficients.

<a id="copies"></a>
## Two translates with a nonzero first determinant

Write \(F=\sum_{e\in E_0} F_e z^e\) on its actual support of size \(l\) and put \(D_0(t)=\prod_{e\in E_0}(t-e)\).
Reciprocity gives \(P(\alpha^{-1})=0\), so \(\nu_0=\operatorname{ord}_{\alpha^{-1}}F\ge u\).
The first \(l\) Euler derivatives starting at order zero have the invertible evaluation matrix with columns \(\alpha^{-e}v_l(e)\) at \(\alpha^{-1}\).
Hence \(u+1\le\nu_0+1\le l\le n\).

For an odd integer \(J>n\) and \(\lambda\in\{1,2\}\) put
\[
           B(z)=F(z)(1+\lambda z^J),\qquad
           E=E_0\cup(E_0+J),\qquad D(t)=D_0(t)D_0(t-J).
\]
The two supports are disjoint, \(L=2l\), and \(\|B\|_\infty\le2\|F\|_\infty\).
For \(u\) sufficiently large we have \(2|\alpha|^{-J}<1\) for every \(J>n\), so \(\nu=\operatorname{ord}_{\alpha^{-1}}B=\nu_0\).
Define \(c_e=1/(B_eD'(e)^2)\) for every \(e\in E\).
The identities \(D'(e)=D_0'(e)D_0(e-J)\) and \(D'(e+J)=D_0(e+J)D_0'(e)\) for \(e\in E_0\) give
\[
 f(\alpha)=R(J)+\frac{\alpha^J}{\lambda}R(-J),\qquad
 R(t)=\sum_{e\in E_0}\frac{\alpha^e}{F_e D_0'(e)^2 D_0(e-t)^2}.     \tag{16}
\]
At \(t=\max E_0-\min E_0\) only the term with \(e=\max E_0\) has a pole.
Its numerator is nonzero and the argument of \(D_0\) equals its simple root \(\min E_0\), giving a pole of order two.
Thus \(R\) is nonzero.
Clearing denominators by \(\prod_{e\in E_0}D_0(e-t)^2\) gives a nonzero polynomial of degree at most \(2l^2\).
None of the first \(2l^2+1\) odd integers greater than \(n\) is a pole of either \(R(t)\) or \(R(-t)\).
Choose one of them with \(R(J)\ne0\), so \(J\le n+4l^2+2\).
Multiplying (16) by \(\lambda\) gives a linear expression in \(\lambda\) with nonzero slope \(R(J)\), so at most one of the two choices makes \(f(\alpha)\) zero.
This gives \(f(\alpha)\ne0\) and \(\max E\ll_P u^2\).

Take \(s,r\) as in (7).
Since \(2u+2\le L\le 2(C+d)u\), we have \(s=O_P(\log(2u))\), hence \(1\le s\le u/2\) for sufficiently large \(u\).
Then \(L<2r\) and \(a=L-1-\nu\ge l\ge1\) since \(\nu\le l-1\).
Also \(r-a=\nu+1-s\ge u/2\).
The [endpoint calculation](#endpoint) applies, giving \(b=L\) and \(k=s(\nu+1-s)\ge su/2\).
This proves (7).

<a id="parity"></a>
## The size of the minors and a restriction from evaluation at minus one

For \(x_e=1,\ y_e=B_e\), use (12) and bound each difference of nodes by \(R_E=\max E-\min E\).
By (15) and the disjoint supports, \(\log\|B\|_\infty\le 3\mu u+\log 2\le4\mu u\) for sufficiently large \(u\).
Using \(R_E\ll_P u^2\) and the ceiling in (7) gives
\[
 \begin{aligned}
 \max(h_s(x),h_s(y))
 &\le \binom{s}{2}\log R_E+s\log\|B\|_\infty\\
 &\le \binom{s}{2}\log R_E+4\mu u s\\
 &\le 4\sqrt\mu\, L\log(2L)+4\mu u+O_P((\log(2u))^3).
 \end{aligned}
\]
The last two terms are \(o_P(L\log(2L))\).
The common scaling in the definition of the primitive minors is essential here.

For any integral basis \(X\) of the stated kind for \(K_s(x)\), each row gives an integer polynomial \(G(z)=\sum_{e\in E}X_{ie}z^e\) with \((\theta^jG)(1)=0\) for \(0\le j<s\).
Hence \((z-1)^s\mid G\) over the integers by the order at one and division by a monic polynomial.
At least one such row has \(G(-1)\ne0\).
Otherwise \(((-1)^e)_{e\in E}\) would annihilate the basis and therefore belong to the span of the \(s\) defining rows by the rank calculation for \(K_s(x)\).
This would give a polynomial of degree below \(s\) taking values \((-1)^e\) at all nodes.
Since \(J\) is odd, every pair \(e,e+J\) contributes one even and one odd node.
There are \(l\ge s\) even nodes, so the polynomial would be identically one and fail at the odd nodes.
For a row with \(G(-1)\ne0\), every admissible \(Y\) satisfies
\[
  2^s\le |G(-1)|\le \sum_{e\in E}|X_{ie}|
                 \le\sum_{e\in E}\|X_e\|_\infty\|Y_e\|_\infty ,
\]
since every column of \(Y\) is a nonzero integer vector.
This proves (8).

Along a hypothetical sequence of the indicated \(P\) with \(\mu\to0^+\), choose \(u\) for each \(P\) sufficiently large that \(u\to\infty\) and the error in (8) divided by \(L\log(2L)\) tends to zero.
Then (7) gives the asserted unbounded ratio and (8) gives the two small heights.
Moreover \(s/\log(2L)\ge L/(u\sqrt\mu)\ge 2/\sqrt\mu\), proving the growth assertion for \(\mathcal N(x,y)\).

<a id="limits"></a>
## The remaining simultaneous realization question

The construction in (7) starts with the prescribed \(P\) and uses its positive measure in (13) and in the choice of \(s\).
The limit with both small heights assumes the existence of inputs with measures tending to zero.
The divisibility argument at minus one uses \(x_e=1\) at every node.
Changing \(x_e\) also changes \(y_e=B_e/x_e\), and the row polynomials used there can lose their required vanishing at one.
The first open step for these examples is to control the minimum in (5) over both weights and both bases.
In particular, it remains to test whether a different factorization permits \(\mathcal N(x,y)=O(L)\) with an absolute constant along such a sequence.
The height estimates alone supply no such bases.

For the general interior question, the [signed realization of C1008 v4](Yin_C_G1008_v4.md#signs) has size \(2(N+r)\le4N\) after shifting the powers.
Its [measure bound](Yin_C_G1008_v4.md#measure) would turn any sequence realizing \(k/(N\log(2N))\to\infty\) into primitive integer factors of positive total logarithmic measure tending to zero.
Neither this realization nor the uniform bound \(k=O(N\log(2N))\) for all interior intervals follows here.

## Assessment history

### Decision interior-cost

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:08 |
| status | proved |
| reason | I adopt (1) through (8) at their stated scopes after R3040. I checked the common factors of the interpolation polynomials, the reciprocal conjugates, the scaling in the two kernel bases and the nonvanishing choice in the two translates. The lower bound from parity is tied to one factorization. The small height of the maximal minors in (8) is compatible with high multiplicity conditional on the specified small measure inputs. The outer minimum is still open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v6](#statement) | A comparison of two conjugates limits the gap between Hankel indices. The least direct ternary width is a simultaneous cost of two weighted moment kernels. A fixed split can cost much more than its largest normalized minors suggest. |
| argument | [Moment conditions](#interval) | Interpolation at all exponent nodes. |
| argument | [Conjugate comparison](#conjugates) | Real exponential functions and the root count. |
| argument | [Last interval](#endpoint) | Moment inversion at the reciprocal point. |
| argument | [Rational weights](#weights) | Factorizing the rank one coefficients. |
| argument | [Ternary cost](#cost) | The two bases and all maximal minors. |
| argument | [Quadratic example](#quadratic) | Equality in the conjugate inequality. |
| argument | [Integral multiple](#volume) | A small polynomial containing the prescribed power. |
| argument | [Two translates](#copies) | Nonvanishing of the first determinant. |
| argument | [Costs and parity](#parity) | An obstruction for the specified split. |
| argument | [Scope](#limits) | The minimum over rational factorizations. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#statement) | Hankel determinant orders and coefficient restrictions. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#dual) | Complementary minors. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#measure) | Cases with an independent gap. |
| dependency | [C1008 v4](Yin_C_G1008_v4.md#signs) | Realization and size. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#limits) | Threshold for the construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum including the leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Kni14](../audits/literature/Kni14/readme.md#edition) | Cauchy–Binet formula. |
| dependency | [Fuk19](../audits/literature/Fuk19/readme.md#edition) | Strict volume comparison. |
| support | [C147 v227](Yin_C_G0147_v227.md#lattice) | Earlier volume argument. |
| review | [R3040](../audits/reviews/Yin_R_G3040_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-interior-cost)
