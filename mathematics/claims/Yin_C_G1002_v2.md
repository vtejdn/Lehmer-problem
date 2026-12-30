---
author: Yin
---

# Two frequencies for sums of squares on a positive reciprocal family

<a id="origin"></a>
## The choice of a polynomial multiplier

I developed this argument on 30 December 2026 UTC as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S48](../strategies/Yin_S_G0048.md#planes) is whether a polynomial multiplier of bounded logarithmic cost can give a numerator of small joint height on a reciprocal orbit.
The coordinating researcher suggested the geometric sum and a fixed Laurent polynomial evaluated at \(X,X^n\), with the frequency \(n\) allowed to grow with the degree.
The [modified Motzkin family of C1002 v1](Yin_C_G1002_v1.md#family) has an obstruction for scalar multipliers and an integral construction with three squares in the multiplier.
I test the frequency in a multiplier with two squares by allowing it to vary in the [lifting argument of C962 v1](Yin_C_G0962_v1.md#lifting).
The [source note on AP09, Example 2.1](../audits/literature/AP09/readme.md#edition) identifies the Motzkin form and the earlier quadratic multiplier.
The two identities used here are derived below.

<a id="statement"></a>
## The cost at arbitrary positive frequencies

Use probability arclength \(\nu\) on the unit circle, natural logarithms and \(\log^+ u=\log\max(1,u)\) for \(u\ge0\).
For a nonzero Laurent polynomial \(G\), remove a monomial to write the resulting polynomial as \(a\prod_i(X-\alpha_i)\).
The [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) is
\[
 m(G)=\int\log|G|\,d\nu=\log|a|+\sum_i\log^+|\alpha_i|,
\]
with multiplicities.
Write \(G^*(X)=G(X^{-1})\).

Take a power of two \(k>16\), write \(t=X+X^{-1}\) and put
\[
\begin{aligned}
 x&=t-1,\qquad y=X^k+X^{-k},\qquad z=X^{k^2}+X^{-k^2},\\
 M(x,y,z)&=x^4y^2+x^2y^4+z^6-3x^2y^2z^2,\\
 \theta_k&=z^8+2M(x,y,z)+2x^8(x^2+x+1),\\
 g&=8k^2,\qquad P_k=X^g\theta_k,\qquad d=2g=16k^2 .
\end{aligned}                                                        \tag{1}
\]
By [C1002 v1, (8)](Yin_C_G1002_v1.md#statement) and its [power degree argument](Yin_C_G1002_v1.md#powers), \(\theta_k\) is a polynomial in \(t\) positive on the real axis and \(P_k\) is monic, irreducible and reciprocal with constant coefficient one.
Every positive power of each root has degree \(d\), and \(\log(3/2)\le m(P_k)\ll1\).
The review of these inputs is [R2884](../audits/reviews/Yin_R_G2884_v1.md#finding).

Let \(K\subset\mathbb R\) be any totally real number field of degree \(D\), with ring of integers \(\mathcal O_K\).
At each finite prime \(\mathfrak p\) use the [integer order and absolute ideal norm](../audits/literature/BGH21/Yin_U001.md#normalization) to set
\[
 |c|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}c}
 \quad(c\ne0),\qquad |0|_{\mathfrak p}=0 .
\]
Use the maximum over all coefficients of a polynomial or list for \(\|\cdot\|_{\mathfrak p}\).
Consider identities
\[
 q U\theta=\sum_{j=1}^r A_j A_j^*,\qquad
 0\ne U\in\mathcal O_K[X^{\pm1}],\qquad
 0\ne A_j\in K[X^{\pm1}],                                         \tag{2}
\]
with \(r\ge1\) finite, \(q\in K\) totally positive and \(\theta=\theta_k\) unless otherwise specified.
The row spans are unrestricted.
For \(A=(A_1,\ldots,A_r)\) use the [costs of C1002 v1, (1) and (5)](Yin_C_G1002_v1.md#statement)
\[
 \begin{aligned}
 E(A,q)&=\frac1D\sum_{\mathfrak p}
         \log\max\left(1,\frac{\|A\|_{\mathfrak p}^2}{|q|_{\mathfrak p}}\right),\\
 \Gamma(U)&=\frac1D\sum_{\sigma:K\hookrightarrow\mathbb R}
                             \int\log^+|U^\sigma|\,d\nu .
 \end{aligned}                                                     \tag{3}
\]

For each integer \(n\ge1\) put
\[
 \begin{aligned}
 S_n&=\sum_{j=0}^{n-1} X^j,\qquad U_n=1+S_n S_n^*,\\
 V(X,Y)&=(X+X^{-1}-1)^2+(Y+Y^{-1})^2,\qquad V_n=V(X,X^n).
 \end{aligned}
\]
Both multipliers are strictly positive on the circle, with \(\Gamma(U_n)\le\log4\) and \(\Gamma(V_n)\le\log13\).

**Geometric sums.**
For \(U=U_n\) every identity (2) satisfies
\[
                         E(A,q)\ge\log\log d-O(1).                  \tag{4}
\]

**Two squares.**
For \(U=V_n\) the same bound holds whenever \(n\notin\{k,k^2\}\).
At each of \(n=k\) and \(n=k^2=d/16\) there is an identity with \(q=1\), all rows in \(\mathbb Z[t]\), \(E(A,q)=0\) and a row coprime to \(P_k\) after a monomial shift.
The constants in (4) are absolute, independent of \(k,n,K,q,r\) and the rows.

**A fixed Laurent polynomial.**
Fix a totally real field \(F\subset\mathbb R\) and a nonzero \(T\in\mathcal O_F[X^{\pm1},Y^{\pm1}]\) nonnegative on the two-torus in the given embedding.
Take \(K\supseteq F\) as above and \(U=T(X,X^n)\ne0\).
There is a finite set \(\mathcal L_T\subset\mathbb Q^3\) such that every identity (2) satisfies
\[
 \begin{gathered}
 n=a+bk+ck^2\quad\text{for some }(a,b,c)\in\mathcal L_T
 \qquad\text{or}\qquad E(A,q)\ge\log\log d-O_T(1).
 \end{gathered}                                                     \tag{5}
\]
The list may be taken empty if \(T(e^{i\pi/3},Y)>0\) for all \(|Y|=1\).
The list gives a necessary condition for exceptions to the lower bound.
The bound \(\Gamma(U)=O_T(1)\) holds for every nonzero specialization.

**Strict records.**
Let \(m_*(s)\) denote the least positive total logarithmic measure among all nonzero integer polynomials of degree at most \(s\).
On any sequence of [strict records](Yin_C_G0933_v35.md#records) of degree \(d\) with
\[
       0<\mu=m(P)=m_*(d)<m_*(d-1),\qquad \mu\longrightarrow0,
\]
consider \(U_n\) or any nonzero specialization \(T(X,X^n)\) as in (5), including \(V_n\).
Eventually every conjugate of the multiplier is nonzero at every root of \(P\), uniformly in \(n\).
For records without circle roots put \(\theta=\pm X^{-d/2}P>0\) on the circle.
For each identity (2) put \(H=\mu+E(A,q)+\Gamma(U)\).
Then on this part of the sequence
\[
       \log(1/\mu)\le36H-3\log(1+H)+O(1).
\]
On the further selection
\[
       d\ge3,\qquad m_*(\lfloor\sqrt d\rfloor)>e^{1/\log d}\mu
\]
every such identity eventually satisfies
\[
                 E(A,q)\ge \tfrac1{12}\log\log d-O_T(1).            \tag{6}
\]
The constants depending on \(T\) use only the fixed polynomial and its coefficient field, with absolute constants for \(U_n,V_n\).

<a id="cost"></a>
## Circle integrals and the number of row coefficients

In (2) each embedding sends a nonzero Laurent polynomial to a nonzero Laurent polynomial.
Evaluation on the circle sends \((A_j^\sigma)^*\) to the complex conjugate of \(A_j^\sigma\).
Since \(\theta>0\) there and \(\sigma q>0\), each \(U^\sigma\) is nonnegative, with zeros precisely where all the conjugate rows vanish.
The zero sets are finite.
Logarithms of moduli are integrable even there by [Jensen's formula on the closed disk](../audits/literature/Hay59/Yin_U001.md#hay59-u001), applied after removing the lowest monomial so the constant coefficient is nonzero.

We have \(U_n\ge1\) on the circle and the Laurent identity
\[
 (1-X)(1-X)^* U_n
    =4-X-X^{-1}-X^n-X^{-n}=W(X,X^n),\qquad
 W(X,Y)=4-X-X^{-1}-Y-Y^{-1}.                                     \tag{7}
\]
The right side is a sum of the squared moduli of \(1-X\) and \(1-X^n\) on the circle.
Its zero at \(X=1\) causes no loss in integrating the logarithm.
Indeed \(m(1-X)=0\), so
\[
 \Gamma(U_n)=m(U_n)=m(W(X,X^n))
       \le\log\int W(X,X^n)\,d\nu=\log4
\]
by concavity, including \(n=1\).
Multiplying every row by \(1-X\) gives (2) with multiplier \(W(X,X^n)\).
At a finite prime the coefficient maximum is multiplicative by scaling the two factors to have unit maximum and multiplying their nonzero reductions in the Laurent polynomial ring over the residue field.
Thus this operation preserves \(E\) at every prime, since \(\|1-X\|_{\mathfrak p}=1\).

For \(V_n\), a zero of the first square on the circle requires \(X=e^{\pm i\pi/3}\).
Then \(X^n+X^{-n}=2\cos(n\pi/3)\ne0\).
The bounds \(|t-1|\le3\) and \(|X^n+X^{-n}|\le2\) give \(0<V_n\le13\).
For a fixed \(T\) put \(B_T=\max(1,\max_\tau\sum_{p,j}|\tau T_{pj}|)\), where \(T_{pj}\) is the coefficient of \(X^pY^j\) and \(\tau\) runs through the embeddings of \(F\).
Every specialization under every embedding of \(K\) has modulus at most \(B_T\) on the circle, so \(\Gamma(U)\le\log B_T\).

For (2) with \(U=T(X,X^n)\) write \(L=\sum_j\#\operatorname{supp} A_j\), collecting coefficients in each row separately.
This convention includes the rows after multiplication by \(1-X\) when \(T=W\).
For every nonzero row coefficient \(v\), the [product formula and finite cost in C1002 v1](Yin_C_G1002_v1.md#places) give
\[
 \frac1D\sum_\sigma\log\frac{|\sigma v|^2}{\sigma q}
    =-\frac1D\sum_{\mathfrak p}\log\frac{|v|_{\mathfrak p}^2}{|q|_{\mathfrak p}}
    \ge -E(A,q).
\]
The arithmetic mean over \(\sigma\) of each positive ratio on the left is at least \(e^{-E(A,q)}\).
Summing these means and taking the constant coefficient of (2) at every embedding gives
\[
 L e^{-E(A,q)}
 \le \frac1D\sum_\sigma\int U^\sigma\theta_k\,d\nu
 \le B_T \int\theta_k\,d\nu \ll B_T.                               \tag{8}
\]
The last bound uses (1) with \(|x|\le3\), \(|y|,|z|\le2\).
The normalization by \(D\) and the maximum \(B_T\) keep the estimate uniform over all totally real extensions.

<a id="lift"></a>
## Preserving collisions with a variable frequency

Use \(\mathbf b=(1,k,k^2)^{\mathsf T}\).
Let \(\mathcal P\) be the Laurent polynomial in three independent variables obtained from (1) by using their three traces for \(t,y,z\).
Its exponents have coordinate moduli at most ten.
Write \(R\ge1\) for an integer bounding the coordinate moduli in the support of \(T\).
List the actual exponents of all row terms as \(h_1,\ldots,h_L\), and put \(w=(n,h_1,\ldots,h_L)^{\mathsf T}\).

Expand both sides of (2) with \(\theta=\theta_k\) before collecting the products.
Each exponent on the left is
\[
                 (\gamma+p e_1)\cdot\mathbf b+j n
\]
for a term of \(\mathcal P\) with exponent \(\gamma\) and a term of \(T\) with exponent \((p,j)\), where \(e_1=(1,0,0)\).
Each exponent on the right is \(h_i-h_l\) from a common row.
For each pair of terms with equal actual exponents impose their equality, including pairs on the same side.
This gives an integer system
\[
                              D_0 w=D_1\mathbf b .
\]
Each row of \(D_0\) has sum of absolute values at most \(\max(4,2R,R+2)\).
Each entry of \(D_1\) has modulus at most \(20+2R\).
These estimates allow \(n\) to coincide with another frequency and include all cancellations inside the specialized multiplier and the full product.

Take \(C_R=32+4R\), or \(C_R=32\) when \(R\le2\).
Suppose
\[
                              k>C_R^{L+2}.                           \tag{9}
\]
Let \(s=\operatorname{rank}D_0\le L+1\).
Append \(D_1\mathbf b\) to \(s\) independent columns of \(D_0\).
Every minor of order \(s+1\) vanishes and has the form \(c_0+c_1k+c_2k^2\).
The integers \(c_i\) are the corresponding determinants with the last column replaced by one column of \(D_1\).
The product of the Euclidean row lengths bounds each absolute determinant by \(C_R^{s+1}<k\).
Reduction modulo \(k\), division by \(k\) and repetition force all three integers to vanish.
Thus every column of \(D_1\) is in the rational column space of \(D_0\), which also holds directly for full row rank.
This proof includes rank zero.

Choose a rational matrix \(J\) satisfying \(D_0J=D_1\), and put \(v=w-J\mathbf b\), so \(D_0v=0\).
For \(u\in\mathbb R^3,\ \psi\in\mathbb R\), write
\[
 Ju+v\psi=(\ell(u,\psi),\lambda_1(u,\psi),\ldots,\lambda_L(u,\psi))^{\mathsf T},
 \qquad
 \ell(u,\psi)=a u_1+b u_2+c u_3+\delta\psi .
\]
Replace the row term with exponent \(h_i\) by its coefficient times \(e^{i\lambda_i(u,\psi)}\), giving sums \(\widetilde A_j\).
The parameters \(u=\mathbf b t_0,\ \psi=t_0\) recover all the original phases at \(X=e^{it_0}\).
In particular the lifted terms of a row with distinct original exponents remain distinct as functions of all parameters.

At each embedding \(\sigma\) the resulting identity is
\[
 \sigma(q)\, T^\sigma(e^{iu_1},e^{i\ell(u,\psi)})\,
         \mathcal P(e^{iu_1},e^{iu_2},e^{iu_3})
             =\sum_j|\widetilde A_j^\sigma(u,\psi)|^2 .              \tag{10}
\]
Indeed every group with one original exponent has signed coefficient sum zero in \(K\), and the system keeps all phases of the group equal.
Taking \(\sigma\) preserves the cancellation and the negative phases give complex conjugates because the coefficients are real there.
Additional coincidences combine groups with zero signed sums.
The same reasoning applies to groups which disappeared entirely on collecting one side.

If (9) fails, then \(\log k\le (L+2)\log C_R\le 3L\log C_R\).
By (8) and \(d=16k^2\) this gives
\[
                       E(A,q)\ge \log\log d-O_T(1).                 \tag{11}
\]
It remains to determine the frequencies allowed by (10).

<a id="zeros"></a>
## The first terms at all signed singularities

For \(\epsilon_i\in\{1,-1\}\) put
\[
 u_\epsilon=(\epsilon_1\pi/3,\epsilon_2\pi/2,\epsilon_3\pi/2).
\]
For an increment \(w'=(w'_1,w'_2,w'_3)\) of the angles at \(u_\epsilon\), the linear parts of the three trace expressions \(x,y,z\) are
\[
 \xi=-\epsilon_1\sqrt3\,w'_1,\qquad
 \eta=-2\epsilon_2 w'_2,\qquad
 \zeta=-2\epsilon_3 w'_3 .
\]
This change of coordinates is invertible.
The first nonzero homogeneous Taylor term of \(\mathcal P\) there is \(2M(\xi,\eta,\zeta)\) in degree six, since the other terms in (1) have order at least eight.

At fixed \(\psi\) the right side of (10) is a sum of squares of real analytic functions, the real and imaginary parts of the rows.
Whenever the left side has a nonzero first homogeneous term, that term must be the sum of squares of the first terms of the parts with least vanishing order.
Their squares cannot cancel identically over the reals.
If the multiplier were nonzero at \(u_\epsilon\), it would be positive there by (10) and continuity along nearby points with \(\mathcal P>0\).
Such points occur along any direction with \(M(\xi,\eta,\zeta)>0\).
After division by the positive constant and inversion of the linear change we would obtain a sum of real cubic squares for \(M\), excluded by the [coefficient comparison in C962 v1](Yin_C_G0962_v1.md#singularity) at the scope of [R2491](../audits/reviews/Yin_R_G2491_v1.md#finding).
Consequently
\[
         T^\sigma(e^{i\epsilon_1\pi/3},e^{i\ell(u_\epsilon,\psi)})=0
           \quad\text{for all }\sigma,\epsilon,\psi .               \tag{12}
\]
The same conclusion holds after translating any of the three angles by an integral multiple of \(2\pi\), since the trace expressions and their derivatives repeat.

For \(T=W\) the value in (12) is \(3-2\cos\ell(u_\epsilon,\psi)\ge1\).
This rules out (9) and proves (4) by (7) and (11).
The same exclusion works in any embedding in which \(T^\sigma(e^{i\pi/3},Y)>0\) on \(|Y|=1\).

<a id="quartics"></a>
## Necessary equations for the quartic squares

For \(T=V\), (12) says \(\cos\ell(u_\epsilon,\psi)=0\) for every choice of signs and \(\psi\).
Thus \(\delta=0\).
Changing the sign of the second angle changes the phase by \(\pm b\pi\), and changing the third changes it by \(\pm c\pi\).
The differences of zeros of the cosine lie in \(\pi\mathbb Z\), so \(b,c\in\mathbb Z\).

Put \(h=2a/\sqrt3\).
At each \(u_\epsilon\) the second trace in \(V\) has linear part
\[
 -2\sin\ell(u_\epsilon,0)\,(a w'_1+b w'_2+c w'_3)
   =\sin\ell(u_\epsilon,0)\,
      (\epsilon_1 h\xi+\epsilon_2 b\eta+\epsilon_3 c\zeta).
\]
Since \(\sin^2\ell(u_\epsilon,0)=1\), the first term of the left side of (10) is
\[
 2\sigma(q)M(\xi,\eta,\zeta)
 \big(\xi^2+(\epsilon_1 h\xi+\epsilon_2 b\eta+\epsilon_3 c\zeta)^2\big)
\]
in degree eight.
The quadratic factor is nonzero even if its second square vanishes identically.
Taking all signs positive, dividing by \(2\sigma(q)>0\) and naming the independent variables \(x,y,z\), we obtain a necessary sum of real quartic squares for
\[
                       M Q,\qquad Q=x^2+(hx+by+cz)^2.                \tag{13}
\]

In each quartic the coefficients of \(x^4,y^4\) vanish by the zero coefficients of \(x^8,y^8\) in (13).
The coefficients of \(x^6z^2,y^6z^2\) now exclude \(x^3z,y^3z\), and those of \(x^4z^4,y^4z^4\) exclude \(x^2z^2,y^2z^2\).
Every quartic vanishes at all eight sign choices \((\pm1,\pm1,\pm1)\), since \(M\) vanishes there.
Averaging its values against each sign character shows that the coefficients in each parity class sum to zero.
The remaining classes of monomials are
\[
 \{x^3y,xy^3,xyz^2\},\quad \{x^2y^2,z^4\},\quad
 \{x^2yz,yz^3\},\quad \{xy^2z,xz^3\}.
\]
Thus with
\[
 \begin{aligned}
 f_1&=xy(x^2-z^2),& f_2&=xy(y^2-z^2),& f_3&=x^2y^2-z^4,\\
 f_4&=yz(x^2-z^2),& f_5&=xz(y^2-z^2)
 \end{aligned}
\]
the vector of quartics equals \(\sum_{i=1}^5 v_i f_i\) for real coefficient vectors \(v_i\).
Write \(g_{ij}=v_i\cdot v_j\), so \(MQ=\sum_i g_{ii} f_i^2+2\sum_{i<j}g_{ij} f_i f_j\).

The following coefficients suffice.
The first column gives the exponents of \(x,y,z\) in that order.
\[
 \begin{array}{c|c|c}
 (i,j,l)&[x^iy^jz^l]\|\sum_s v_s f_s\|^2 &[x^iy^jz^l]MQ\\ \hline
 (6,2,0)&g_{11}&1+h^2\\
 (2,6,0)&g_{22}&b^2\\
 (0,0,8)&g_{33}&c^2\\
 (0,2,6)&g_{44}&b^2\\
 (2,0,6)&g_{55}&1+h^2\\
 (4,4,0)&2g_{12}+g_{33}&1+h^2+b^2\\
 (3,5,0)&2g_{23}&2hb\\
 (5,2,1)&2g_{14}&2hc\\
 (0,1,7)&2g_{34}&2bc\\
 (2,5,1)&2g_{25}&2bc\\
 (1,4,3)&-2g_{24}&0\\
 (4,1,3)&-2g_{15}&0
 \end{array}                                                       \tag{14}
\]
For example, the coefficient at \((4,4,0)\) comes from the leading monomials in \(2g_{12}f_1 f_2\) and \(g_{33}f_3^2\).
At \((1,4,3)\) only \(xy^3\) in \(f_2\) times \(-yz^3\) in \(f_4\) contributes.
At \((4,1,3)\) the corresponding product is \(x^3y\) in \(f_1\) times \(-xz^3\) in \(f_5\).

If \(b\ne0\), the entries \(g_{33},g_{34},g_{44}\) give \(\|v_3-(c/b)v_4\|^2=0\).
Hence \(hb=g_{23}=(c/b)g_{24}=0\).
If \(b=0\), then \(v_2=v_4=0\), so \(hc=g_{14}=0\) and \(c^2=1+h^2\) by the coefficient at \((4,4,0)\).
Both cases give \(h=0\), hence \(a=0\).

Now \(v_1,v_5\) are orthonormal.
The squared length of the projection of \(v_2\) on their span gives
\[
     \frac{(1+b^2-c^2)^2}{4}+b^2c^2=g_{12}^2+g_{25}^2\le b^2 .
\]
After subtracting \(b^2\) the left side is \((1-b^2-c^2)^2/4\).
Thus \(b^2+c^2=1\).
Recovery of the original frequency with \(\delta=0\) gives \(n=a+bk+ck^2\).
Since \(b,c\) are integers and \(n>0\), this leaves only \(k,k^2\) under (9).
Equation (11) gives the asserted lower bound at every other frequency.

<a id="rows"></a>
## Integral rows at the two frequencies

For the five quartics above we have
\[
 \begin{aligned}
 (x^2+y^2)M&=(f_1+f_2)^2+f_4^2+f_5^2,\\
 (x^2+z^2)M&=f_1^2+f_3^2+f_5^2 .
 \end{aligned}                                                     \tag{15}
\]
Indeed \(f_1+f_2=xy(x^2+y^2-2z^2)\), and on expanding the two right sides one obtains respectively
\[
 \begin{aligned}
 &x^2y^2(x^2+y^2)^2-3x^2y^2(x^2+y^2)z^2+(x^2+y^2)z^6,\\
 &x^6y^2+x^4y^4-2x^4y^2z^2+x^2y^4z^2-3x^2y^2z^4+x^2z^6+z^8 .
 \end{aligned}
\]
These are the indicated products by (1).

Substitute the traces of (1) and take \(w_0=y\) for \(n=k\) or \(w_0=z\) for \(n=k^2\).
Then \(V_n=x^2+w_0^2\).
Use two copies of each row on the corresponding right side of (15) to represent \(2V_nM\).
For the other terms multiply each of
\[
                     z^4,\qquad x^4(x+1),\qquad x^5,\qquad x^4
\]
by each of \(x,w_0\).
Their squared sum is \(V_n(z^8+2x^8(x^2+x+1))\).
The recurrence \(C_0=2,\ C_1=t,\ C_{j+1}=t C_j-C_{j-1}\) gives \(X^j+X^{-j}=C_j(t)\), so all these rows belong to \(\mathbb Z[t]\) and are fixed by the star operation.
Omitting any zero row gives (2) with \(q=1\) and cost zero at every finite prime.
The row \(xz^4\) has trace degree \(1+4k^2<g\), and \(V_n\) has trace degree at most \(2k^2<g\).
Each becomes a nonzero rational polynomial of degree less than \(d\) after a monomial shift.
Irreducibility of \(P_k\) excludes a common root for either polynomial, also after extension of the coefficient field.

<a id="list"></a>
## Finitely many possible linear combinations for a fixed multiplier

We prove (5) for the given embedding of \(F\).
Put \(\omega=e^{i\pi/3}\) and \(\Phi=X^2-X+1\).
First suppose that \(T(\omega,Y)\) vanishes identically.
After a monomial shift, division in \(X\) by the monic \(\Phi\) leaves a remainder of degree at most one with real Laurent coefficients in \(Y\).
Its vanishing at the nonreal \(\omega\) forces both coefficients to vanish.
Repeat to write \(T=\Phi^m T_0\) with \(T_0\in\mathcal O_F[X^{\pm1},Y^{\pm1}]\) and \(T_0(\omega,Y)\ne0\) as a Laurent polynomial.
For \(|Y|=1\) with \(T_0(\omega,Y)\ne0\), the nonnegative real analytic function \(s\mapsto T(e^{is},Y)\) has a zero of exact order \(m\) at \(\pi/3\).
Thus \(m=2j\) is even.
Since \(\Phi^*=X^{-2}\Phi\), we have
\[
              T=(\Phi^j)(\Phi^j)^* T_1,\qquad T_1=X^{2j}T_0 .
\]
The quotient \(T_1\) is nonnegative on the torus by division off the two zero fibres and continuity.
If \(T(\omega,Y)\) was already nonzero as a Laurent polynomial, take \(j=0,\ T_1=T\).

In (2) each row vanishes to order at least \(j\) at both roots of \(\Phi\).
Indeed the left side has order at least \(2j\) along the circle and the order on the right is twice the smallest row order there, by positivity of the leading squared moduli.
This also covers extra vanishing of the specialization of \(T_1\).
Division after shifting the rows by monomials therefore removes \(\Phi^j\) from each row over \(K\).
The [cyclotomic division argument of C1002 v1](Yin_C_G1002_v1.md#multipliers) preserves every finite cost since \(\|\Phi^j\|_{\mathfrak p}=1\).
The new multiplier \(T_1(X,X^n)\) is nonzero and the same division identity holds in every embedding.
Use (8) through (12) afresh with \(T_1\) and its quotient rows.
All new constants depend only on the original \(T\) and \(F\).

Assume (9) holds for these rows.
The set
\[
                 Z=\{Y\in\mathbb C: |Y|=1,\ T_1(\omega,Y)=0\}
\]
is finite and is nonempty by (12).
Varying \(\psi\) at \(u_+=(\pi/3,\pi/2,\pi/2)\) in (12) gives \(\delta=0\).
Thus \(p=(a,b,c)\in\mathbb Q^3\) satisfies \(n=a+bk+ck^2\).
For each coordinate \(i\), translating \(u_+\) by \(2\pi l e_i\) for all integers \(l\) gives
\[
                    e^{i p\cdot u_+} e^{2\pi i l p_i}\in Z .
\]
Each reduced denominator of \(p_i\) is consequently at most \(\#Z\).

We show that the possible vectors \(p\) are bounded.
Otherwise take a sequence with \(r_p=\|p\|_2\to\infty\), passing to a subsequence with \(e^{ip\cdot u_+}=Y_0\) fixed in \(Z\) and \(p/r_p\to p_0\) of norm one.
Write \(B(s,t')\) for the first nonzero homogeneous Taylor term of
\[
                   T_1(\omega e^{is},Y_0 e^{it'})
\]
at the origin.
It exists since the restriction to \(s=0\) is a nonzero analytic function, and it is nonnegative on \(\mathbb R^2\) by scaling along real rays.
Let \(j_0\) be its degree and \(j_1\) the highest exponent of \(t'\) in it, with coefficient \(\beta s^{j_0-j_1}\).
Here \(\beta\ne0\).
For an angular increment \(u'\in\mathbb R^3\), coefficientwise convergence gives
\[
 r_p^{-j_1} B(u'_1,p\cdot u')
       \longrightarrow \beta (u'_1)^{j_0-j_1}(p_0\cdot u')^{j_1}.
                                                                    \tag{16}
\]
The limit is nonzero as a polynomial even when the two linear forms are proportional.
Nonnegativity of \(B(1,t')\) gives \(\beta>0\) and \(j_1\) even, and nonnegativity of the homogeneous \(B\) gives \(j_0\) even.
The right side of (16) is thus a positive constant times a square of a product of real linear forms.

For sufficiently large \(r_p\) the polynomial on the left of (16) is nonzero.
Before normalization it is the first term of the composed multiplier, since higher Taylor degrees under the linear substitution have strictly larger degree or vanish.
Write \(M_+(u')=M(-\sqrt3\,u'_1,-2u'_2,-2u'_3)\).
By (10) at \(u_+\), division of the first term by \(2q r_p^{j_1}>0\) gives a sum of real squares for
\[
                           M_+(u')\, r_p^{-j_1}B(u'_1,p\cdot u').
\]
All summands being squared are homogeneous of degree \((6+j_0)/2\).

For clarity, these sums of squares pass to the coefficientwise limit by a finite-dimensional argument.
Choose a basis \(f\) of the real forms of that degree, regarded as a column of monomials.
Choose as many real evaluation points as basis elements so the matrix of the rows \(f(u')^{\mathsf T}\) is invertible.
Such rows span the full space because a form vanishing everywhere is zero.
Write each sum as \(f^{\mathsf T}G_p f\) with \(G_p\) a positive semidefinite Gram matrix of the coefficients.
Multiplying on the left by the evaluation matrix and on the right by its transpose gives a positive semidefinite matrix whose diagonal entries are the values of the sum at the chosen points.
These are bounded by convergence, so Cauchy–Schwarz bounds every entry.
Applying the inverse matrix and its transpose gives bounded \(G_p\), and a subsequence has positive semidefinite limit.
Diagonalizing that limit gives the required sum of squares.

It follows from (16) that \(M_+\) times a square of a product of real linear forms is a sum of squares.
On the real hyperplane of any such factor, every summand being squared must vanish.
In coordinates with that factor as one variable, the zero constant term in this variable gives divisibility by the factor.
Divide the identity by its square and repeat, including repetitions of proportional factors.
This would express \(M_+\), hence \(M\), as a sum of cubic squares, contrary to the [singularity argument](#zeros).
The vectors \(p\) are bounded, so the denominator bounds give a finite list.
Together with (11) this proves (5).

<a id="records"></a>
## Nonvanishing and pole counts on strict records

Return to the records in the statement.
By [C933 v35, (9)](Yin_C_G0933_v35.md#records) they eventually have even degree, are irreducible monic reciprocal polynomials with constant one, and their roots are nontorsion units of unchanged degree under every positive power.

First take the fixed \(T\) in (5), and form
\[
                   N_T(X,Y)=\prod_{\tau:F\hookrightarrow\mathbb R}T^\tau(X,Y).
\]
Its coefficients are algebraic integers fixed by Galois conjugation, hence rational integers.
If \(T(X,X^n)\ne0\), every conjugate specialization is nonzero since specialization commutes with the embeddings.
Their product is nonzero as a Laurent polynomial.
Its coefficient length is at most \(B_T^{[F:\mathbb Q]}\), and its support is contained in
\[
             \{i+jn: |i|,|j|\le R[F:\mathbb Q],\ i,j\in\mathbb Z\}.
\]
In particular a zero of any conjugate specialization at any root of \(P\) gives an integer relation at that root with two generators, fixed radius and bounded coefficient length.
By [C944 v28, (2)](Yin_C_G0944_v28.md#statement) this forces \(\mu\) to exceed a positive constant depending only on \(T,F\).
This use retains the geometric and arithmetic source limits recorded in [R2532](../audits/reviews/Yin_R_G2532_v1.md#finding), including the external verification and correspondence assumptions for the Witt input.
It excludes all such zeros eventually, simultaneously for every \(n\) and every embedding of \(K\).
For \(U_n\) use the same argument with \(W\) in (7), since a zero of \(U_n\) would also be a zero of that specialization.

For a record without circle roots, reciprocity gives \(X^{-d/2}P\) as a polynomial in \(t\) by grouping opposite exponents and using the recurrence above.
It has constant sign on the circle, so the positive choice of \(\theta\) meets the hypotheses of [C1002 v1, (5)–(7)](Yin_C_G1002_v1.md#rows).
That result gives \(\log r\le H\), the claimed bound for \(\log(1/\mu)\) and the bound \(T_{\rm joint}(A_j^2/q,\theta)\le H\) for each row, where \(T_{\rm joint}\) denotes the [joint torus height of C904 v310](Yin_C_G0904_v310.md#statement).
Indeed at each embedding the circle maximum of the two entries is bounded by \(\theta\max(1,|U^\sigma|)\).
The finite maximum is bounded by \(\max(1,\|A\|_{\mathfrak p}^2/|q|_{\mathfrak p})\), since the denominator is primitive.

At each inverse pair of roots the left side of (2) has simple zeros by nonvanishing of the multiplier.
Common vanishing of every row at both endpoints would give order at least two in each product.
Counting over all rows gives one row meeting at least \(s_0=d/(2r)\) inverse pairs by a nonzero evaluation.
Each such evaluation leaves a pole of \((A_j^2/q)/\theta\), and every nonzero nontorsion pole belongs to this orbit.
These are precisely the pole restrictions for [C904 v310, (2)](Yin_C_G0904_v310.md#statement), at the scope of [R2866](../audits/reviews/Yin_R_G2866_v1.md#finding).

On the stated selection of records, if \(H\ge(\log d)/2\), then \(\log d\ll e^{12H}\) directly.
Otherwise \(r\le e^H<\sqrt d\), so \(s_0>\sqrt d/2\).
The first alternative in that pole estimate gives \(\log d\ll\log(2+s_0)\ll e^{8H}\), and its second gives \(\log d\ll e^{12H}\).
Taking logarithms and using the uniform bound on \(\Gamma(U)\) proves (6).

<a id="limits"></a>
## What the frequency test leaves open

The family (1) has measure bounded away from zero.
Its two integral constructions give no upper bound for the cost on a shrinking sequence of strict records.
The selection by earlier degrees enters only in (6), and (5) concerns the family (1) alone.
On the records the argument leaves open how to supply one identity with sufficiently small simultaneous finite cost.
For a record with a circle root the real Laurent polynomial \(X^{-d/2}P\) changes sign at its simple circle zero, so the positive choice of \(\theta\) used in the pole argument is unavailable.

## Assessment history

### Decision two-frequencies

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:25 |
| status | proved |
| reason | I adopt (1)–(16) and the scope of the strict record corollary after R2889. I checked the free frequency in the lift, positivity at the singular point, the quartic coefficient conditions and both integral constructions. The finite list is a necessary condition in its own family. The use of C944 v28 retains the verification assumptions recorded for its Witt and geometric inputs. The example does not have shrinking measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1002 v2](#statement) | Two exact exceptional frequencies for one positive family, a uniform obstruction for a geometric sum multiplier and a finite list for fixed two-variable multipliers. |
| argument | [Positive part and support](#cost) | Archimedean and finite costs. |
| argument | [Exponent relations](#lift) | Retaining one free frequency in the lift. |
| argument | [Singularities](#zeros) | Where the multiplier must vanish. |
| argument | [Quartic coefficients](#quartics) | Restrictions on the quadratic part of the multiplier. |
| argument | [Two constructions](#rows) | Integral identities at the two allowable positive frequencies. |
| argument | [Fixed polynomial](#list) | Finite candidate list. |
| argument | [Strict records](#records) | Uniform nonvanishing and height consequences. |
| argument | [Scope](#limits) | Unresolved construction on shrinking inputs. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#family) | Modified positive specialization. |
| dependency | [C962 v1](Yin_C_G0962_v1.md#lifting) | Recovering the exponent relations. |
| dependency | [AP09](../audits/literature/AP09/readme.md#edition) | Earlier Motzkin form and multiplier. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#statement) | Finite simultaneous cost. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#powers) | Degrees of positive powers. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite prime conventions. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#places) | Scale and local maxima. |
| dependency | [C962 v1](Yin_C_G0962_v1.md#singularity) | The Motzkin singularity. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#multipliers) | Cyclotomic division. |
| dependency | [C944 v28](Yin_C_G0944_v28.md#statement) | Uniform exclusion on each fixed box at its recorded scope. |
| dependency | [C1002 v1](Yin_C_G1002_v1.md#rows) | Survival in a row at a positive proportion of the roots. |
| dependency | [C904 v310](Yin_C_G0904_v310.md#statement) | Height threshold on selected records. |
| support | [R2884](../audits/reviews/Yin_R_G2884_v1.md#finding) | Arithmetic of the positive family. |
| support | [R2491](../audits/reviews/Yin_R_G2491_v1.md#finding) | Earlier Motzkin inputs. |
| support | [R2532](../audits/reviews/Yin_R_G2532_v1.md#finding) | Scope of the fixed box test. |
| support | [R2866](../audits/reviews/Yin_R_G2866_v1.md#finding) | Selected record comparison. |
| review | [R2889](../audits/reviews/Yin_R_G2889_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-frequencies)
