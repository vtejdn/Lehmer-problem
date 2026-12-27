---
author: Yin
---

# The entropy cost of changing integral controls at a neutral boundary

<a id="origin"></a>
## Question and method

I developed this argument as a delegate for Sheng Yin on 27 December 2026 UTC under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract), its [active decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S30](../strategies/Yin_S_G0030.md#mechanism) is whether a stationary integer correction of small entropy can preserve a bias in a nonzero character.
With the original control columns, [C319 v4](Yin_C_G0319_v4.md#integer) uses consecutive integral observations to rule out a positive limiting excess in the [test of C319 v3, (13)](Yin_C_G0319_v3.md#test) when the number of expanding roots stays bounded.
For general control columns the uniform vectors need no longer test consecutive observations.
A smaller central projection might preserve more bias, but its inverse enters the correction cost.

In the Salem case I found that averaging factorizations of a Hankel matrix over the times of appreciable bias pairs the two uniform boundary vectors with the inverse projection in the entropy estimate.
The coordinating researcher suggested using [real recovery in C319 v4](Yin_C_G0319_v4.md#escape) and trimming the interval at both ends to treat any bounded number of expanding roots.
The averaging below keeps all the original weights after this trimming.

<a id="statement"></a>
## The comparison for arbitrary central coordinates

Let \(P(X)=X^d+\sum_{i=0}^{d-1}p_iX^i\) range over monic irreducible integer polynomials with \(|p_0|=1\) and total logarithmic Mahler measure
\[
             \mu=\sum_{P(\alpha)=0}\log^+|\alpha|\longrightarrow0^+.
\]
Use natural logarithms and suppose the number \(\nu\) of roots of modulus greater than one is bounded by a fixed \(m_0\).
The degrees tend to infinity since the coefficient of \(X^{d-i}\) for each \(0\le i\le d\) is bounded in absolute value by \(\binom di e^\mu\), leaving only finitely many possibilities at bounded degree.
Each root is an algebraic integer distinct from zero and one by the hypotheses.
Since \(e^\mu\) is eventually below the real root greater than one of \(X^3-X-1\), [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity.
We work from now on with these reciprocal polynomials, for which the number \(r=d-2\nu\) of roots on the unit circle is eventually positive and \(r/d\to1\).

Use the [companion coordinates of C319 v3](Yin_C_G0319_v3.md#state),
\[
 T(x_0,\ldots,x_{d-1})^{\mathsf T}
    =(x_1,\ldots,x_{d-1},-\textstyle\sum_i p_i x_i)^{\mathsf T},
 \qquad b=(0,\ldots,0,1)^{\mathsf T}.
\]
The matrix \(T\) is invertible over the integers and has the distinct roots of \(P\) as eigenvalues, with eigenvectors \((1,\alpha,\ldots,\alpha^{d-1})^{\mathsf T}\).
Write \(\pi_-,\pi_0,\pi_+\) for its real spectral projections for moduli below, equal to and above one, respectively.
Write \(b_\sigma=\pi_\sigma b\) for the corresponding components, \(E_0=\pi_0\mathbb R^d\) and \(R=T|_{E_0}\).

Choose any integer \(L\ge d\), any real linear isomorphism \(D\) from \(\mathbb R^r\) onto \(E_0\) and any nonzero integral row \(\ell\) of length \(d\).
Set
\[
 \begin{split}
 Q&=D^{-1}R^LD,\qquad F_h=D^{-1}R^h b_0,\qquad U_h=\ell R^hD,\\
 K&=2+\|Q\|_\infty+\|Q^{-1}\|_\infty
      +\max_{1\le a\le r}
       \left(\frac{\mu}{2}\sum_{h=0}^{L-1}|(F_h)_a|^2\right)^{1/2}.
 \end{split}                                                        \tag{1}
\]
The matrix norm here is the maximum absolute row sum.
The columns \(F_h\) and rows \(U_h\) are defined for all integer \(h\).
Put
\[
 \begin{split}
 u_h^\pm&=\ell T^h b_\pm,\qquad z_h=\ell R^h b_0,\qquad
 a_h=\ell T^h b=u_h^++u_h^-+z_h\in\mathbb Z,\\
 f(x)&=1-\cos(2\pi x),\qquad
 T_j=\sum_{h<j} f(u_h^+)+\sum_{h\ge j} f(u_h^-),\\
 J_j&=\prod_{a=1}^r
   \left|\operatorname{sinc}((U_j)_a)
          \operatorname{sinc}((U_{j-L})_a)\right|^2,\qquad
 w_j=J_j\exp(-\mu T_j/2),
 \end{split}                                                        \tag{2}
\]
where \(\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)\) with value one at zero.
Both tails converge by exponential decay at fixed input.

**Proposition.**
For every sequence as above and arbitrary choices of \(L,D,\ell\) along it,
\[
 \boxed{\displaystyle
 \limsup_{\mu\to0^+}
 \left(\frac1L\sum_{j=0}^{L-1}w_j
       -\frac r{\mu L}\bigl(1+\log(1+2K)\bigr)\right)\le0.}           \tag{3}
\]
There are no restrictions on the size of the character or on the singular values of \(D\).
In particular, when \(D=\pi_0Y\) for integral controls \(Y\) in the last \(d\) positions, (3) rules out a fixed positive excess of the [interior lower estimate](#interior) over the [entropy allowance](#rate) divided by \(\mu\).
The numerical sum in (3) includes every time in the block and omits the loss from the hyperbolic part of the corrections.

<a id="controls"></a>
## Realizing the control columns by integer corrections

Take \(Y\in\mathbb Z^{d\times r}\) with \(D=\pi_0Y\) an isomorphism onto \(E_0\).
Let
\[
          \mathcal B=[T^{d-1}b,\ldots,Tb,b],\qquad N=\mathcal B^{-1}Y.
\]
For \(0\le i<d\), the first nonzero entry of \(T^i b\) is one in position \(d-i\), numbering from one, since each application of \(T\) shifts the first nonzero entry one place to the left until it reaches the first position.
Thus \(\mathcal B\) is triangular with diagonal entries one and \(N\) is integral.
In the recursion
\[
             s_{j+1}=Ts_j+b(W_j+C_j),                               \tag{4}
\]
putting the digits \(Nc_k\) in chronological order at \((k+1)L-d,\ldots,(k+1)L-1\) adds exactly \(Yc_k\) to the next state at the boundary, for \(c_k\in\mathbb Z^r\).
The central increment is \(Dc_k\).

Here are the changes to the [two uniform vectors in C319 v3](Yin_C_G0319_v3.md#boundary).
Start with independent Poisson variables \(W_j^+\) of mean \(\mu/4\) on the whole integer line, before applying a random shift.
For the block beginning at \(kL\) put \(g_k=\sum_{i=0}^{L-1}F_{L-1-i}W^+_{kL+i}\).
Use two independent vectors \(\xi_k,\eta_k\) uniform on \([-1/2,1/2)^r\) at a boundary, and prescribe
\[
 \pi_0s^+_{kL}=D\xi_k+R^{-L}D\eta_k .
\]
With brackets denoting reduction coordinate by coordinate to this cube, choose \(\eta_{k+1}\) independently uniform and set
\[
 \begin{split}
 \xi_{k+1}&=[Q\xi_k+\eta_k+g_k-Q^{-1}\eta_{k+1}],\\
 c_k^+&=\xi_{k+1}+Q^{-1}\eta_{k+1}-Q\xi_k-\eta_k-g_k\in\mathbb Z^r .
 \end{split}                                                        \tag{5}
\]
Use \(Nc_k^+\) at the indicated positions and zero elsewhere to define \(C^+\).
Multiplying the second equation by \(D\) shows that the central recursion with \(W^++C^+\) reaches the prescribed next boundary.

Conditional on the entire input, translation of the uniform \(\eta_k\) modulo the cube makes \(\xi_{k+1}\) uniform independently of \(\xi_k,\eta_{k+1}\).
The reverse transition therefore chooses \(\xi_k\) independently uniform and sets \(\eta_k=[\xi_{k+1}+Q^{-1}\eta_{k+1}-Q\xi_k-g_k]\).
These two transitions give the same conditional joint law at adjacent boundaries.
Start from an independent uniform pair at zero and use independent innovations in the two directions, conditional on the input.
Moving the starting boundary one step to the left preserves the law on any finite interval containing both boundaries by the adjacent joint law and conditional independence of the two sides given their common boundary.
Iteration and restriction give the forward law from the left end of every finite interval.
Each pair is independent of the entire input, and the forward law on an interval uses only its own input blocks, giving joint invariance under block shifts.

Use an independent copy with superscript minus and subtract the two realizations, writing \(W=W^+-W^-\), \(C=C^+-C^-\) and \(c_k=c_k^+-c_k^-\).
For each copy complete (4) on the hyperbolic spaces with the sum
\[
 \sum_{i\in\mathbb Z}G_{j-1-i}(W_i^\pm+C_i^\pm),\qquad
 G_h=\begin{cases}T^hb_-&h\ge0,\\-T^hb_+&h<0.\end{cases}
\]
At fixed \(P,L,Y\), (5) gives uniformly bounded first moments of the correction vectors in each copy.
The sum converges absolutely almost surely and in first mean by exponential decay, and subtraction of consecutive sums verifies the recursion on these spaces.
The central part also has bounded first moments at fixed input since each block starts from a bounded central state and has only \(L\) steps.
A common independent shift of the copies, uniform on \(\{0,\ldots,L-1\}\), now gives joint stationarity.
We retain the names \(W,C\) for the shifted differences.
The shifted input still has independent entries, each the difference of two independent Poisson variables of mean \(\mu/4\).
The first coordinate process \(x\) of the shifted state difference satisfies \(P(S)x=W+C\) with \((Sx)_j=x_{j+1}\), since (4) places \(x_j,\ldots,x_{j+d-1}\) in the state.

<a id="rate"></a>
## The entropy allowance still counts \(r\) entries

Subtracting (5) for the two copies bounds each coordinate of \(c_k\) in first absolute moment by \(K\).
Indeed the cube differences have maximum norm at most one, and independence gives variance \((\mu/2)\sum_{h=0}^{L-1}|(F_h)_a|^2\) for coordinate \(a\) of the centered input difference in \(g_k\).
As in the [entropy estimate of C319 v3](Yin_C_G0319_v3.md#rate), comparison with weights \(\exp(-|n|/K)\) on the integers gives
\[
 H((c_k)_a)\le 1+\log(1+2K),
\]
since their sum is \(1+2/(\exp(1/K)-1)\le1+2K\).
Here \(H\) is Shannon entropy in nats.
Conditional on the shift, a length \(n\) block of \(C\) is a deterministic function of at most \(n/L+2\) vectors \(c_k\), regardless of the size of \(N\).
The shift costs at most \(\log L\) for the whole observation.
Subadditivity and the [stationary entropy convention of C319 v3](Yin_C_G0319_v3.md#statement) give
\[
             h(C)=\lim_{n\to\infty}\frac{H(C_{[0,n-1]})}{n}
             \le\frac rL\bigl(1+\log(1+2K)\bigr).                    \tag{6}
\]
The limit is taken at each fixed input.

<a id="interior"></a>
## The lower estimate for a character

Write \(e(t)=\exp(2\pi\mathrm i t)\), \(B(X)=\sum_{i=0}^{d-1}\ell_{i+1}X^i\), and use \(s_j^+\) before the shift.
Then \(P\nmid B\), and the independent copies and common shift give the exact identity
\[
 \mathbb E e((B(S)x)_0)=\frac1L\sum_{j=0}^{L-1}
                           |\mathbb E e(\ell s_j^+)|^2.              \tag{7}
\]
For \(0\le j\le L-d\), no correction from the current block has entered the central state at \(j\).
In particular the digit at \(L-d\) first acts at \(L-d+1\).
Temporarily omit all hyperbolic contributions from the corrections.
The central part of the observed state in the plus copy is then
\[
            U_j\xi_0+U_{j-L}\eta_0+
                 \sum_{i=0}^{j-1}z_{j-1-i}W_i^+ .
\]
The two uniform vectors are independent of each other and of the input.
Since \(\int_{-1/2}^{1/2} e(tu)\,du=\operatorname{sinc}(t)\), their contribution to the squared modulus is \(J_j\).
Including the hyperbolic input, the coefficient of \(W_i^+\), with \(h=j-1-i\), is
\[
       \begin{cases}
           -u_h^+& h<0,\\
           u_h^-+z_h=a_h-u_h^+&0\le h<j,\\
           u_h^-&h\ge j .
       \end{cases}
\]
Since \(a_h\) is integral and \(f\) is even and periodic of period one, the sum of \(f\) on these coefficients equals \(T_j\), as in [C319 v4](Yin_C_G0319_v4.md#application).
The Poisson series gives \(|\mathbb E e(tW_i^+)|^2=\exp(-\mu f(t)/2)\).
Independence, first for finite sums and then by bounded convergence, gives \(w_j\) for the squared modulus with the corrections omitted on the hyperbolic spaces.

To restore those terms, put
\[
 \Gamma_h(Y)=
 \begin{cases}T^h\pi_-Y&h\ge0,\\-T^h\pi_+Y&h<0,\end{cases}
 \qquad
 E_j(Y)=2\pi K\sum_{n\in\mathbb Z}\sum_{a=1}^r
                 \|(\ell\Gamma_{j-nL}(Y))_a\|_{\mathbb T},            \tag{8}
\]
where \(\|\cdot\|_{\mathbb T}\) denotes distance to the nearest integer.
The sum converges by exponential decay at fixed input.
For the block ending just before \(nL\), the digits occur at \(nL-d+i\), \(0\le i<d\).
When \(n\le0\) they are all in the past, and when \(n\ge1\) they are all at or after \(j\).
In either case the exponents in the hyperbolic sum are \(j-nL+d-1-i\).
Factoring out \(T^{j-nL}\), commuting the spectral projection with \(T\) and using \(\mathcal B N=Y\) gives the contribution \(\Gamma_{j-nL}(Y)c_{n-1}\) to the state difference.
Because the digits of \(c_{n-1}\) are integral, \(|e(tc)-1|\le2\pi|c|\|t\|_{\mathbb T}\) for each such digit \(c\).
The triangle inequality and the first moment bound above therefore give
\[
             \big|\,|\mathbb E e(\ell s_j^+)|^2-w_j\big|\le E_j(Y).
\]
This comparison uses the expectation for the difference of the copies and needs no independence of the corrections from the other terms.

Thus the analogue of the [lower estimate in C319 v3](Yin_C_G0319_v3.md#test) satisfies
\[
  \mathcal L_Y=\frac1L\sum_{j=0}^{L-d}\max\{0,w_j-E_j(Y)\}
  \le \mathbb E e((B(S)x)_0),\qquad
  \mathcal L_Y\le\frac1L\sum_{j=0}^{L-1}w_j.                          \tag{9}
\]
The first inequality uses (7) and the nonnegativity of the other summands.
The second only uses (8) and \(w_j\ge0\).
The [character bound of C319 v3, (2)](Yin_C_G0319_v3.md#statement) applies at \(t=\mu\) with input polynomial one, by (4), stationarity and integrability.
With \(p_P\) the pressure defined there, it gives
\[
       \mathcal L_Y\le\frac{2p_P(\mu)}{\mu}
                    +\frac r{\mu L}\bigl(1+\log(1+2K)\bigr).
\]
We prove (3) without using this pressure bound.

<a id="interval"></a>
## An interval with small real hyperbolic contributions

Suppose along a subsequence that the difference in (3) is at least a fixed \(0<\delta<1\).
Put
\[
 A=\{0\le j<L:w_j\ge\delta/2\},\qquad
 W_A=\sum_{j\in A}w_j,\qquad l=\min A,\quad k=\max A,\quad M=k-l+1 .
\]
The omitted weights sum to at most \(\delta L/2\), so \(A\) is nonempty.
Since \(0\le w_j\le1\), the scaled quantities satisfy
\[
  \tau=\frac{\mu L}{d}\ge s=\frac{\mu M}{d}
       \ge \beta=\frac{\mu W_A}{d}
       \ge\frac rd\bigl(1+\log(1+2K)\bigr)+\frac{\delta\tau}{2}.      \tag{10}
\]
In particular \(\beta\ge1\) eventually since \(K\ge2\) and \(r/d\to1\).
Thus \(M/d\to\infty\) and \(\mu M\to\infty\).

By the weights at \(k\) and \(l\) and the bound \(J_j\le1\),
\[
 \mu\sum_{h\le k-1} f(u_h^+)\le2\log(2/\delta),\qquad
 \mu\sum_{h\ge l} f(u_h^-)\le2\log(2/\delta).
\]
Take \(p=\lceil\sqrt{M/\mu}\rceil\), so \(p/M\to0\) and \(\mu p\to\infty\).
The [real recovery assertion of C319 v4](Yin_C_G0319_v4.md#escape) applies to \(u_h^+\) with endpoint \(k-1\) and to \(u_{-h}^-\) with endpoint \(-l\).
Indeed each is a real sum of at most \(m_0\) exponentials, with distinct bases and conjugate pairs of coefficients and bases from the real spectral decomposition.
The bases are the expanding roots or the inverses of contracting roots, all with logarithmic moduli in \((0,\mu]\) by reciprocity and the definition of \(\mu\).
Using margins \(p-1\) and \(p\), respectively, yields
\[
       \epsilon_M=\max_{l+p\le h\le k-p}
                     (|u_h^+|+|u_h^-|)=o(1).                        \tag{11}
\]

Set
\[
 n_0=l+p,\qquad
 q=\left\lfloor\frac{M-2p-d+1}{d}\right\rfloor,\qquad m=qd.
\]
Eventually \(q\ge1\), \(q\sim M/d\) and \(m\sim M\).
Consider the real \(d\) by \(m\) matrices
\[
 H=(a_{n_0+i+h})_{0\le i<d,\ 0\le h<m},\qquad
 Z=(z_{n_0+i+h})_{0\le i<d,\ 0\le h<m}.
\]
Their indices run from \(l+p\) to \(n_0+d+m-2\le k-p\).
Each exponential in the difference gives a matrix of rank at most one over the complex numbers by factoring the row and column powers.
Since the rank of a real matrix is unchanged by complexification, (11) gives
\[
       \operatorname{rank}(H-Z)\le2m_0,\qquad
       \|H-Z\|_F\le\sqrt{dm}\,\epsilon_M,                            \tag{12}
\]
where \(\|\cdot\|_F\) denotes the square root of the sum of squared entries.

<a id="average"></a>
## Averaging the two factorizations over the original times

For every real \(x\),
\[
                  |\operatorname{sinc}(x)|^2\le(1+x^2)^{-1}.
\]
For \(|x|\ge1/2\) this follows from \(\pi^2x^2\ge1+x^2\).
For \(|x|\le1/2\), integrate \(1-\cos(\pi xt)\ge2x^2t^2\) over \(0\le t\le1\), using concavity of sine on \([0,\pi/2]\).
This gives \(0\le\operatorname{sinc}(x)\le1-2x^2/3\le(1+x^2)^{-1/2}\), the last inequality following from the tangent bound at zero for \(v\mapsto(1+v)^{-1/2}\).
Multiplying the scalar estimates and using \(\prod_i(1+x_i^2)\ge1+\sum_i x_i^2\) gives, together with (1),
\[
 w_j\bigl(\|U_j\|_2^2+\|U_{j-L}\|_2^2\bigr)\le1,\qquad
       \sum_{h=0}^{L-1}\|F_h\|_2^2\le\frac{2rK^2}{\mu}.               \tag{13}
\]

Keep \(A,W_A,l,k\) unchanged despite the margins in (11).
For each integer \(l-d+1\le t\le k\), let \(B_t\) have \(d\) rows and \(2r\) columns, with row \(i\) given by
\[
  (B_t)_{i,\cdot}=
  \begin{cases}
   \dfrac{w_{i+t}}{W_A}(U_{i+t},U_{i+t-L})&i+t\in A,\\
   0&i+t\notin A .
  \end{cases}
\]
Let \(C_t\) have \(2r\) rows and \(m\) columns, with column \(h\) given for \(v=n_0+h-t\) by
\[
       (C_t)_{\cdot,h}=
       \begin{cases}
           \begin{pmatrix}F_v\\0\end{pmatrix}&v\ge0,\\[2pt]
           \begin{pmatrix}0\\F_{v+L}\end{pmatrix}&v<0 .
       \end{cases}
\]
Indeed \(1-M+p\le v\le p+m+d-2\le M-p-1\), so \(-L<v<L\).
For each fixed \(t\), the resulting indices of \(F\) are distinct since the \(m\le L\) consecutive values of \(v\) are distinct modulo \(L\).

For every included row the product before weighting is \(U_{i+t}F_v\) or \(U_{i+t-L}F_{v+L}\).
Both equal \(z_{n_0+i+h}\) since \(U_jF_v=\ell R^jDD^{-1}R^vb_0=z_{j+v}\) and the two changes of index cancel.
For each fixed \(i\), the indices \(i+t\) include every element of \(A\) exactly once, since \(j-i\) lies in the prescribed range of \(t\) for every \(j\in A\).
It follows that
\[
 \begin{split}
 Z&=\sum_t B_tC_t,\\
 \sum_t\|B_t\|_F^2
  &=\frac{d}{W_A^2}\sum_{j\in A}w_j^2
                     (\|U_j\|_2^2+\|U_{j-L}\|_2^2)\le\frac d{W_A},\\
 \sum_t\|C_t\|_F^2&\le(M+d)\frac{2rK^2}{\mu}.
 \end{split}                                                        \tag{14}
\]
Here (13) bounds both sums, and there are \(M+d-1\) translations.
The averaging requires no consecutive run in \(A\).

<a id="determinant"></a>
## Growth of the integer matrix

We adapt the [initial pairing in C933 v114](Yin_C_G0933_v114.md#initial) and the [rectangular Hankel argument in C933 v146](Yin_C_G0933_v146.md#optimality).
Here the matrix has integer entries and we need no periodic point.
Let \(H_0\) consist of the first \(d\) columns of \(H\).
It represents in the power basis of \(\mathbb Q[X]/(P)\) the bilinear form
\[
           (g,h)\longmapsto\ell T^{n_0} g(T)h(T)b.
\]
This form is well defined since \(P(T)=0\) by diagonalization.
The functional \(g\mapsto\ell T^{n_0}g(T)b\) is nonzero because \(\ell T^{n_0}\ne0\) and the columns of \(\mathcal B\) form a basis.
Multiplication by every nonzero class in this field is onto, so the form has zero kernel.
Consequently \(|\det H_0|\ge1\).

Write \(A_P\) for multiplication by \(X\) in the ascending power basis and \(v_h\) for the coefficient column of \(X^h\bmod P\).
Let \(V\) have rows \(v_h^{\mathsf T}\), \(0\le h<m\).
Reduction modulo \(P\) gives \(H=H_0V^{\mathsf T}\).
The \(q\) successive blocks of \(d\) rows of \(V\) are \((A_P^{\mathsf T})^{jd}\), \(0\le j<q\), since the first block is the identity.
As in the [Gram estimate of C933 v114](Yin_C_G0933_v114.md#gram),
\[
 \det(V^{\mathsf T}V)\ge
            \prod_{P(\alpha)=0}\sum_{j=0}^{q-1}|\alpha|^{2jd}.        \tag{15}
\]
Indeed the evaluation rows at the distinct roots are left eigenvectors of \(A_P\) and form a basis by the Vandermonde determinant.
Orthonormalizing the corresponding eigenvectors of \(A_P^{\mathsf T}\) in order preserves their successive invariant spans, giving an upper triangular matrix by a unitary change of basis.
Apply this change to every block by one common right unitary and a block diagonal left unitary, preserving the determinant of the Hermitian Gram matrix.
Upon orthogonalizing column \(i\) against earlier columns, its diagonal coordinate in every block stays unchanged because those earlier columns vanish there.
The Gram determinant is the product of the squared residual norms since subtracting earlier columns has determinant one.
This gives (15).

For each expanding root put \(\gamma=\log|\alpha|\).
Its factor in (15) and that of its inverse have product
\[
 e^{2(m-d)\gamma}
       \left(\sum_{j=0}^{q-1}e^{-2\gamma dj}\right)^2
 \ \ge\ e^{2(m-d)\gamma}\frac{q^2}{(1+2\mu m)^2}.
\]
In fact the decreasing sum dominates the integral of \(e^{-2\gamma dx}\) from zero to \(q\), which equals \(q(1-e^{-2\gamma m})/(2\gamma m)\).
Use \(1-e^{-x}\ge x/(1+x)\) for \(x\ge0\) and \(\gamma\le\mu\).
Each neutral factor equals \(q\), and the sum of the \(\nu\) expanding logarithms equals \(\mu\).
Using \(\det(HH^{\mathsf T})=|\det H_0|^2\det(V^{\mathsf T}V)\), \(r+2\nu=d\) and \(\nu\le m_0\) gives
\[
   \det(HH^{\mathsf T})^{1/(2d)}
    \ge\frac{\sqrt q\,\exp((m-d)\mu/d)}
                   {(1+2\mu m)^{m_0/d}}.                            \tag{16}
\]

<a id="comparison"></a>
## Comparing the determinant with the two quadratic bounds

We give the matrix comparison directly.
Since \(H_0\) is invertible, \(G=HH^{\mathsf T}\) is positive definite.
Use the positive square root in an orthonormal eigenbasis and set \(O=G^{-1/2}H\).
Then \(OO^{\mathsf T}=I_d\) and \(HO^{\mathsf T}=G^{1/2}\).
With the real matrix inner product \(\langle X,Y\rangle=\operatorname{tr}(XY^{\mathsf T})\), the arithmetic and geometric means of the eigenvalues of \(G^{1/2}\) give
\[
               d\,\det(G)^{1/(2d)}
                    \le\operatorname{tr}(G^{1/2})=\langle H,O\rangle.
\]
For each \(t\),
\[
 |\langle B_t C_t,O\rangle|
   =|\langle B_t,OC_t^{\mathsf T}\rangle|
   \le \|B_t\|_F\|C_t\|_F ,
\]
since multiplication by \(O\) takes inner products with orthonormal rows and cannot increase the Euclidean norm of a column.
Let \(\Pi\) be the orthogonal projection onto the column space of \(H-Z\).
Then
\[
 \|\Pi O\|_F^2=\operatorname{tr}(\Pi OO^{\mathsf T}\Pi)
                =\operatorname{rank}(H-Z)\le2m_0,
 \qquad
 |\langle H-Z,O\rangle|=|\langle H-Z,\Pi O\rangle|
                   \le\sqrt{2m_0dm}\,\epsilon_M .
\]
Combining (12), (14) and (16) with Cauchy–Schwarz in \(t\) yields
\[
 d\sqrt q\,\frac{\exp((m-d)\mu/d)}{(1+2\mu m)^{m_0/d}}
 \le K\sqrt{\frac{2dr(M+d)}{\mu W_A}}+\sqrt{2m_0dm}\,\epsilon_M.      \tag{17}
\]
The bound on the number of expanding roots enters both the real recovery and the rank estimate for the discarded part.

Divide (17) by \(d\sqrt q\).
The second term becomes \(\sqrt{2m_0}\,\epsilon_M=o(1)\), and the first becomes
\[
        K\sqrt{\frac{2}{\beta}\frac rd\frac{M+d}{qd}}
              =(1+o(1))K\sqrt{\frac2\beta}.
\]
By (10) this sum is at most \(2K\) eventually, since \(\beta\ge1\) and \(K\ge2\).
The floors and margins cost
\[
  0\le s-\frac{(m-d)\mu}{d}
        \le \frac{2\mu p}{d}+3\mu=o(s),
\]
using \(p=o(M)\) and \(s\ge1\).
Also
\[
  \frac{m_0}{d}\log(1+2\mu m)
  \le\frac{m_0}{d}\bigl(\log(1+2d)+\log\tau\bigr)=o(\tau),
\]
since \(m\le M\), \(1\le s\le\tau\), \(d\to\infty\) and \(m_0\) is fixed.
Taking logarithms now gives
\[
                    s\le\log(2K)+o(\tau).
\]
But (10) gives \(1+\log(1+2K)=O(\tau)\), and \(1-r/d\le2m_0/d\).
Substitution back into (10) yields
\[
             s\ge 1+\log(1+2K)+\frac{\delta\tau}{2}-o(\tau),
\]
a contradiction since \(\log(1+2K)\ge\log(2K)\).
This proves (3).

<a id="scope"></a>
## Scope of the obstruction

For the integral controls, (9) and (3) exclude a strictly positive limiting excess of \(\mathcal L_Y\) over the right side of (6) divided by \(\mu\), even if the losses \(E_j(Y)\) are set to zero in the numerical test.
In particular, if the right side of (6) is \(o(\mu)\), the full numerical average of the \(w_j\) tends to zero.
The compensation comes from the same \(D^{-1}\) in the input variance and in the two factorizations of every central observation.

The comparison concerns the specified entropy upper bound and character lower estimate.
It leaves open the use of a smaller bound on the actual entropy rate, a direct estimate of the exact expectation in (7), or other boundary laws.
The argument assumes a bounded number of expanding roots and includes the Salem case.
It establishes neither the existence nor the exclusion of shrinking sequences and leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision arbitrary-controls

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:22 |
| status | proved |
| reason | I accept the proof after R2269. The review formed its initial findings before looking up prior decisions, and the later display of adjacent material in those files did not supply a proof premise. The factorization retains every good time after trimming and the reciprocal pairs give the stated determinant bound. This excludes the specified allowance for arbitrary controls under the bounded exterior count hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v5](#statement) | The numerical obstruction for every real central isomorphism and its application to integral control columns. |
| argument | [Change of controls](#controls) | Implementation by the last d impulses. |
| argument | [Block cost](#rate) | Entropy of the correction vectors before digit expansion. |
| argument | [Interior observations](#interior) | The actual contribution and retained hyperbolic cost. |
| argument | [Selected times](#interval) | Trimming both ends using real recovery. |
| argument | [Hankel factorization](#average) | Averaging with both boundary windows and the inverse coordinates. |
| argument | [Gram estimate](#determinant) | The integral determinant and all paired geometric sums. |
| argument | [Matrix bounds](#comparison) | Combining the determinant and the averaged estimates. |
| argument | [Limits](#scope) | The restriction on the entropy and character estimates tested. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Eventual reciprocity. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#state) | Companion coordinates. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#boundary) | The two boundary transitions. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#rate) | Block entropy calculation. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#test) | Character estimate. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#statement) | The stationary pressure comparison. |
| dependency | [C319 v4](Yin_C_G0319_v4.md#escape) | Real recovery for boundedly many exponential terms. |
| dependency | [C319 v4](Yin_C_G0319_v4.md#application) | The two tails of the character cost. |
| dependency | [C933 v114](Yin_C_G0933_v114.md#initial) | The initial Hankel matrix. |
| dependency | [C933 v146](Yin_C_G0933_v146.md#optimality) | The rectangular factorization. |
| dependency | [C933 v114](Yin_C_G0933_v114.md#gram) | The triangular Gram bound. |
| review | [R2269](../audits/reviews/Yin_R_G2269_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-controls)
