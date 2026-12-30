---
author: Yin
---

# Exterior roots forced by moving one cluster of cyclotomic arguments

<a id="origin"></a>
## Can the radial cost be confined to the moved cluster?

On 30 December 2026 UTC I proposed this test as a strategy delegate for Sheng Yin and developed the proof in a subsequent assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [construction question in S41](../strategies/Yin_S_G0041.md#circulant) asks for integral outputs with an exterior root and vanishing total expansion, starting from data available before the small spectrum is known.
In the [rational example of C993 v1](Yin_C_G0993_v1.md#example) the exterior contribution tends to zero and clearing the leading coefficient costs \(3\log g\).
Here we start from the primitive roots of orders three through a given bound, each taken twice, and move a large group of them near one.
We allow changes in the other arguments with bounded total displacement.

The [bounded length theorem of C345 v1004](Yin_C_G0345_v1004.md#statement) already gives a gap for positive measures of primitive integer divisors of the nontorsion part when the parent in \(\mathbb Z[z]\) has bounded sum of absolute coefficients.
For [aligned cyclotomic differences](Yin_C_G0345_v934.md#statement), the [rational pencil theorem](Yin_C_G0345_v1036.md#statement) gives a gap for the whole difference after common division, since the two inputs have measure zero.
The test below places conditions directly on the arguments and radii of the output.
The integral Euler exponents force a bound on the differences of power sums over a range determined by the angular displacements.
On this range the exterior roots must account for a large change in those sums.
We measure their contribution first by the angular derivative of a finite Blaschke product and then by eliminating selected exterior powers with a polynomial with nonnegative coefficients.

<a id="statement"></a>
## Two restrictions on the same exterior roots

Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(b\prod_j(z-\beta_j)\right)
       =\log|b|+\sum_j\log\max(1,|\beta_j|),\qquad b\ne0.
\]
Count every root with its multiplicity throughout.
For a nonzero complex number let its folded argument be the absolute value of its principal argument in radians, in \([0,\pi]\).

Consider a sequence of monic reciprocal \(P\in\mathbb Z[z]\) of constant term one and monic cyclotomic products \(C\) of the same degree and constant term one.
Assume \(0<\mu=m(P)\to0\).
The degrees, the coefficients, the orders and the multiplicities may vary.
We need no irreducibility, degree preservation under powers or coprimality between \(P\) and \(C\).

Match the full root lists of \(C\) and \(P\) by any bijection and denote the corresponding folded arguments by \(\theta_j,\psi_j\).
Suppose there is a set \(E\) of matched indices and a sign \(\sigma\in\{-1,1\}\) such that
\[
 \begin{gathered}
   0\le\theta_j,\psi_j\le\rho,\qquad
   \sigma(\psi_j-\theta_j)\ge0\quad(j\in E),\qquad
   \sum_{j\notin E}|\psi_j-\theta_j|\le B,\\
   a=\frac{\sigma}{2}\sum_{j\in E}(\psi_j^2-\theta_j^2)
      =\frac12\sum_{j\in E}|\psi_j^2-\theta_j^2|>0,\qquad
   a\to0,\qquad \rho/a\to0 .
 \end{gathered}
\]
Here \(B\ge0\) is fixed, \(0<\rho\le\pi\), and the sign may change between inputs.
In particular \(\sum_{j\in E}|\psi_j-\theta_j|\ge a/\rho\to\infty\).

Write the exterior occurrences of \(P\) as \(\gamma=\exp(u_\gamma+i\phi_\gamma)\), where \(u_\gamma>0\) and \(-\pi<\phi_\gamma\le\pi\).
Thus \(\sum_\gamma u_\gamma=\mu\).
For sufficiently late inputs put
\[
 \begin{gathered}
 L=\log(1/\mu),\qquad T=\min(L,\log(1/a)),\qquad
 R=\min\{T^{1/20},\sqrt{a/\rho}\},\\
 c_0=1024(1+B),\qquad c_0\le c\le R,\qquad
 H=\lfloor c/a\rfloor,\qquad
 S_H=\{\gamma:u_\gamma\ge L/(2H)\}.
 \end{gathered}
\]
Then eventually, uniformly in the indicated real \(c\), with an absolute implied constant,
\[
 \boxed{\quad
     \sum_{\gamma\in S_H}\frac{u_\gamma}{u_\gamma^2+\phi_\gamma^2}
                   \gg H,\qquad
     \sum_{\substack{\gamma\in S_H\\|\phi_\gamma|\ge1/H}}
                         \frac1{|\phi_\gamma|}>\frac{H}{16\pi}.
       \quad}                                                       \tag{1}
\]
In particular \(\gg L\) occurrences in \(S_H\) satisfy
\(u_\gamma^2+\phi_\gamma^2\ll\mu/H\), and \(\mu\gg_B aL^2\).
Across the indicated values of \(H\), at least a constant times \(\log R\) exterior occurrences satisfy both
\[
             |\phi_\gamma|\ge a/R,\qquad u_\gamma\ge aL/(2R).        \tag{2}
\]
These occurrences lie outside \([0,\rho]\) in folded argument.
Consequently the hypotheses are incompatible with \(u_\gamma=O(a)\) outside that interval up to boundedly many exceptions.

The [Farey family](#farey) below gives \(a\asymp(\log N)/N\).
For this choice of reference and a particular matching we construct [real reciprocal polynomials](#real) with measure \(1/\log N\), equal absolute logarithmic radii and exact coefficient agreement with \(C\) through degree \(\lfloor a^{-1/2}/16\rfloor\).

<a id="traces"></a>
## Separating the argument and radius contributions

For \(n\ge1\) set
\[
 \begin{aligned}
 y_n&=-[z^n]\log(P/C)
      =\frac1n\left(\sum_{P(\beta)=0}\beta^n-\sum_{C(\zeta)=0}\zeta^n\right),\\
 r_{F,n}&=\frac1n\sum_{\gamma\in F}
                    (\gamma^n-\bar\gamma^{-n}),\qquad
 r_n=r_{\{\text{all exterior occurrences}\},n},\qquad x_n=y_n-r_n .
 \end{aligned}                                                      \tag{3}
\]
Here \(F\) denotes a submultiset of the exterior occurrences, with the original multiplicities retained when a cutoff selects a whole group of equal roots.
The logarithm is a germ vanishing at zero.
Reciprocity gives \(P(z)=\prod_\beta(1-\beta z)\), and the inverse pairs of roots of \(C\) and its constant term give the corresponding identity for \(C\).
At roots \(1,-1\) inversion fixes each occurrence.

The [formal binomial expansion of C147 v198](Yin_C_G0147_v198.md#gap) gives
\[
              P/C=\prod_{j\ge1}(1-z^j)^{e_j},\qquad
              e_j\in\mathbb Z,\qquad
              y_n=(Je)_n=\sum_{l\mid n} e_{n/l}/l .                 \tag{4}
\]
Indeed \(P/C\) is an integral series with constant one.
After dividing out the terms of lower index, negate the coefficient at index \(j\) to obtain \(e_j\).
Taking the formal logarithm yields (4).

The subtraction in (3) replaces each exterior \(\gamma\) by \(1/\bar\gamma\) in the power sum.
With \(v_j=|\log|\beta_j||\) we have \(\sum_j v_j=2\mu\) by reciprocity.
The full lists before and after reflection are invariant under conjugation, so we may take real parts before splitting the matched sums.
This allows arbitrary matchings even when \(E\) separates two conjugates.
Thus
\[
 \begin{aligned}
 x_n&=h_n+b_n+q_n,\\
 h_n&=\frac1n\sum_{j\in E}(\cos(n\psi_j)-\cos(n\theta_j)),&
 b_n&=\frac1n\sum_{j\notin E}(\cos(n\psi_j)-\cos(n\theta_j)),\\
 q_n&=\frac1n\sum_j(e^{-nv_j}-1)\cos(n\psi_j).
 \end{aligned}                                                      \tag{5}
\]
In particular \(|b_n|\le B\) and \(|q_n|\le2\mu\).
For the exceptional terms use the oriented integrals
\[
 h_n=-\sum_{j\in E}\int_{\theta_j}^{\psi_j}\sin(nt)\,dt
     =-n\sum_{j\in E}\int_{\theta_j}^{\psi_j}\int_0^t\cos(nw)\,dw\,dt .
\]
Since \(|1-\cos(nw)|\le(n\rho)^2/2\) there,
\[
                  |h_n+\sigma an|\le an(n\rho)^2/2 .                \tag{6}
\]
We have \(H\rho\le R\rho/a\le\sqrt{\rho/a}=o(1)\), \(aH\in[c-a,c]\) and \(H\to\infty\), uniformly over all the cutoffs used in (1).

<a id="interpolation"></a>
## Measures for the reflected coefficients

Use probability arclength \(\nu\) on the unit circle, \(\widehat\lambda(n)=\int z^{-n}\,d\lambda(z)\) and the [norm in C917 v105, (1)](Yin_C_G0917_v105.md#measure),
\[
 W_M(w)=\max_{1\le m\le M}
    \inf\{\|\lambda\|_{\rm TV}:\widehat\lambda(n)=(n/m)w_n
                                  \text{ for }1\le n\le m\}.
\]
The cutoffs \(M,m\) are positive integers.
Each infimum permits its own finite complex Borel measure with all other coefficients free.
We will construct analytic polynomials of zero constant term whose boundary densities meet these conditions for \(x\) at cost \(O(1+B+am)\).

For \(z=e^{it}\) the probability \((\delta_z+\delta_{\bar z})/2\) has coefficients \(\cos(nt)\).
The measure \((\delta_{\bar z}-\delta_z)/(2i)\) has coefficients \(\sin(nt)\) and variation at most one.
Integration along the oriented intervals in (5) represents \(b_n\) by a measure of variation at most \(B\).
The double integral for \(h_n/n\) gives a measure of variation at most
\(\sum_{j\in E}|\int_{\theta_j}^{\psi_j}t\,dt|=a\).

For \(s>0\) the Poisson probability with density
\[
           \frac{1-e^{-2s}}{|1-e^{-s}z|^2}
\]
has coefficients \(e^{-s|n|}\) by the geometric series.
At \(s=0\) use the point mass at one.
Translate this probability by the two points of arguments \(\pm\psi_j\), average and integrate with a minus sign from \(s=0\) to \(s=v_j\).
The coefficient at \(n>0\) is \((e^{-nv_j}-1)\cos(n\psi_j)/n\).
Summing gives a single measure for \(q_n\) of variation at most \(2\mu\).

Take a fixed smooth compactly supported function \(\chi\) equal to one on \([-1,1]\).
The symbols \(f_j(t)=(\max(t,0))^j\chi(t)\), \(j=1,2\), sampled at \(n/m\) have convolution kernels of uniformly bounded \(L^1(\nu)\) norm.
Indeed their coefficients have absolute sum \(O(m)\) and their second differences have absolute sum \(O(1/m)\) by integrating first derivative differences over intervals of length \(1/m\) and using the bounded variation of the derivative, including the corner at zero.
Multiplying by \((1-z)^2\) gives the kernel bound \(O(\min(m,1/(m|1-z|^2)))\), as in the [multiplier estimate in C917 v105](Yin_C_G0917_v105.md#bands).
Apply \(f_1\) to the measures for \(b,q\) and \(m f_2\) to the measure for \(h_n/n\).
Their sum is a polynomial \(X_m\) in positive frequencies with
\[
        [z^n]X_m=(n/m)x_n\quad(1\le n\le m),\qquad
        \|X_m\|_1\ll B+2\mu+ma .                                   \tag{7}
\]
All function norms below use \(\nu\).

<a id="poles"></a>
## Removing the exterior poles at each cutoff

We give the finite calculation used in the [first crossing argument of C917 v109](Yin_C_G0917_v109.md#exterior), adapting the threshold to \(a\) and \(\mu\).
For a submultiset \(F\) of the exterior roots put
\[
 D_F(z)=\prod_{\gamma\in F}\frac{1-\gamma z}{1-\bar\gamma^{-1}z},
 \qquad U_F=\sum_{\gamma\in F}u_\gamma .
\]
This product is analytic near the closed disk, with \(D_F(0)=1\) and constant boundary modulus \(e^{U_F}\).
The empty product is one.
Parseval and expansion of the logarithmic derivative at zero give
\[
 \|D_F-1\|_2^2=e^{2U_F}-1,\qquad
             -zD_F'(z)=D_F(z)\sum_{n\ge1} n r_{F,n}z^n ,            \tag{8}
\]
where the second identity holds as germs.
For \(|z|=1\) the logarithmic derivative is
\[
 \frac{zD_F'(z)}{D_F(z)}
  =\sum_{\gamma\in F}\frac{1-|\gamma|^{-2}}{|z-1/\gamma|^2}
  \ge0,\qquad
 \|zD_F'\|_1=e^{U_F}|F| .                                           \tag{9}
\]
This is the [finite Blaschke formula of GMR18, arXiv v2, p. 14, (7.2)–(7.3)](../audits/literature/GMR18/Yin_U001.md#gmr18-u001) with zeros \(1/\gamma\).
Indeed each factor is a constant times \((z-w)/(1-\bar w z)\) for \(w=1/\gamma\).
On the circle \((z-w)(1-\bar w z)=z|z-w|^2\), giving the displayed term by differentiation, and each Poisson kernel has integral one.

For an integer \(m\le H\) use \(F_m=\{\gamma:m u_\gamma\ge1\}\), \(D_m=D_{F_m}\) and let \(F_m^c\) be the complementary list among all exterior occurrences.
Thus \(|F_m|/m\le\mu\).
For \(\gamma\in F_m^c\) its contribution to \(r_{F_m^c,n}\) for \(1\le n\le m\) equals
\[
 e^{in\phi_\gamma}\int_0^{u_\gamma}(e^{ns}+e^{-ns})\,ds
 =e^{in\phi_\gamma}\int_0^{u_\gamma}
         e^{ms}\big(e^{-s|n-m|}+e^{-s|n+m|}\big)\,ds .
\]
As in [C917 v104](Yin_C_G0917_v104.md#multiplier), multiply the Poisson probability at \(s\) by \(z^m+z^{-m}\), multiply by \(e^{ms}\), then translate by \(e^{-i\phi_\gamma}\).
Integration in \(s\) costs at most \(2\exp(1)u_\gamma\) in variation because \(m u_\gamma<1\).
Summing and applying \(f_1\) at scale \(m\) gives an analytic polynomial \(Z_m\) with zero constant, coefficients \((n/m)r_{F_m^c,n}\) through \(m\) and \(\|Z_m\|_1\ll\mu\).

Set
\[
 Y_m(z)=\sum_{n=1}^m(n/m)y_nz^n,\qquad
 P_m=D_m(X_m+Z_m)-zD_m'/m .
\]
The last summand accounts for \(F_m\) by (8).
Equations (7) and (9) give the counterpart of [C917 v106, (2)](Yin_C_G0917_v106.md#bounds),
\[
            P_m\equiv D_mY_m\pmod {z^{m+1}},\qquad
            \|P_m\|_1\ll 1+B+R .                                   \tag{10}
\]
In particular the bound includes the coefficient of order \(m\).
For the norm estimate the derivative term costs \(e^{U_{F_m}}|F_m|/m\le e^\mu\mu\) and the other terms cost at most \(e^\mu(\|X_m\|_1+\|Z_m\|_1)\).
The list \(F_m\) here depends on \(m\).
We will use the separate cutoff \(L/(2H)\) of (1) after bounding the \(y_n\).

<a id="crossing"></a>
## Controlling the differences of power sums through the prescribed order

For real \(s\ge1\) let \(I_s=(s/2,s]\cap\mathbb N\) and define
\[
 A_M=\max_{1\le s\le M}\sum_{j\in I_s}|e_j|,\qquad V=e^{T/32}.
\]
By [C917 v109, (1)](Yin_C_G0917_v109.md#statement), for every finite signed integer list through an integer \(M\ge1\) with \(A_M\) sufficiently large,
\[
 W_M(Je)>\Psi(\log(2+A_M)),\qquad
                  \Psi(t)=t^{1/10}/(\log t)^3 .                     \tag{11}
\]
The threshold is uniform in \(M\).
We use the estimate for \(Je\) at the first excess of \(V\).
The exterior list in (3) is finite, is invariant under conjugation and has weight one at every occurrence.
It has total depth \(\mu>0\), so the list is nonempty and every distinct base has positive combined weight.
With this list the endpoint in the second assertion of v109 is \(H_*=\min\{n\ge1:|r_n|>4/\sqrt\mu\}\).
We use only (11) and the transfer in (10), so no comparison between \(H\) and \(H_*\) is required.
The [review of v109](../audits/reviews/Yin_R_G1691_v1.md#finding) concerns that fixed input.

Suppose \(A_H>V\).
Since \(I_s\subseteq I_{\lfloor s\rfloor}\), there is a first integer \(M\le H\) with \(\sum_{j\in I_M}|e_j|>V\).
For \(m<M\) one has \(\|Y_m\|_2\ll V\).
Indeed in (4) the column from an index \(j\le m\) contributes \((j/m)e_j\) at each of its \(\lfloor m/j\rfloor\) multiples in \(Y_m\).
Its quadratic norm is at most \(|e_j|\sqrt{j/m}\).
Summing on successive halves of \([1,m]\) gives the assertion by a geometric series, as in the [column estimate of C917 v105](Yin_C_G0917_v105.md#indices).
For \(m=M\) the same estimate holds for \(Y_M-e_M z^M\), since after deletion of \(M\) the last interval lies in \(I_{M-1}\) if \(M>1\), and the earlier list is empty for \(M=1\).
By (10) and \(D_M(0)=1\),
\[
 |e_M|\le\|P_M\|_1+\|D_M\|_2\|Y_M-e_M z^M\|_2\ll V ,
\]
using \(1+B+R=o(V)\).
Thus \(V<A_M\ll V\) and \(\|Y_m\|_2\ll V\) for every \(m\le M\).

The density \(P_m+(1-D_m)Y_m\) has all the prescribed coefficients of \(Y_m\) through \(m\).
By (8), (10) and Cauchy–Schwarz its norm in \(L^1\) is \(O(1+B+R+\sqrt\mu V)\).
Hence
\[
 W_M(y)\ll 1+B+R+\sqrt\mu V=o\big(T^{1/10}/(\log T)^3\big)
\]
since \(R\le T^{1/20}\), \(T\le L\) and \(T\to\infty\).
But (4) gives an integer list on exactly this prefix and \(\log(2+A_M)=T/32+O(1)\), contradicting (11).

We have proved \(A_H\le V\).
The column bound now gives
\[
 \boxed{\quad \max_{m\le H}|y_m|\ll V,\qquad
         \left(\sum_{n\le H} n^2|y_n|^2\right)^{1/2}\ll HV .\quad}   \tag{12}
\]
Indeed each \(y_m\) is the last coefficient of \(Y_m\).
Here \(V\le a^{-1/32}=o(\sqrt H)\) and \(V\le\mu^{-1/32}\).
Both estimates will matter.

<a id="derivative"></a>
## The angular derivative at one

Fix \(H\) from the statement and write \(S=S_H\), \(D=D_S\).
For \(1\le n\le H\), the exterior terms left out of \(S\) satisfy
\[
 |r_n-r_{S,n}|\le\sum_{\gamma\notin S}2u_\gamma e^{nu_\gamma}
                    \le2\mu e^{L/2}=2\sqrt\mu .                     \tag{13}
\]
Use the polynomials
\[
      A(z)=a\sum_{n=1}^H n^2z^n,\qquad
      G(z)=\sum_{n=1}^H n r_{S,n}z^n .
\]
By (3), (5) and (6),
\[
 n r_{S,n}-\sigma a n^2
       =n y_n-n(b_n+q_n+r_n-r_{S,n})-n(h_n+\sigma an).
\]
Since \(\|A\|_2\ge aH^{5/2}/\sqrt5\), (12) and (13) give
\[
 \|G-\sigma A\|_2
    \le O(HV)+(B+2\mu+2\sqrt\mu)H^{3/2}
                     +(H\rho)^2\|A\|_2/2 .                         \tag{14}
\]
Write \(\Pi_H\) for the orthogonal projection in \(L^2(\nu)\) onto powers \(1\) through \(H\) of \(z\).
Equation (8) gives \(\Pi_H(DG)=-\Pi_H(zD')\) and
\(\|\Pi_H(zD')\|_2\le H\|D-1\|_2\ll H\sqrt\mu\).
Multiplication by \(D\) costs at most \(e^\mu\) in \(L^2\).
Consequently
\[
       \frac{\|\Pi_H(DA)\|_2}{\|A\|_2}
           \le\frac{\sqrt5 B}{aH}+o(1)<\frac14                    \tag{15}
\]
eventually, using \(aH\ge c_0-a\), \(V=o(\sqrt H)\) and \(H\rho=o(1)\).
The sign has disappeared because \(|\sigma|=1\).

The mass of \(A\) is concentrated near one.
Multiplication by \(1-z\) gives a polynomial of coefficient length \(2aH^2\) by telescoping the differences of \(n^2\).
Thus \(|A(e^{it})|\le 2aH^2/|1-e^{it}|\) and, for \(J_0\ge1\),
\[
 \int_{J_0/H<|t|\le\pi}|A(e^{it})|^2\,\frac{dt}{2\pi}
          \ll a^2 H^5/J_0\ll\|A\|_2^2/J_0 .
\]
Fix an absolute \(J_0\) large enough for the norm on this complement to be at most \(\|A\|_2/16\).

For every \(\gamma\in S\) we have \(L/(2H)\le u_\gamma\le\mu\).
In particular \(|1-1/\gamma|\ge1-e^{-u_\gamma}\ge L/(4H)\) eventually.
On \(|t|\le J_0/H\), the triangle inequality gives
\(|e^{it}-1/\gamma|\ge |1-1/\gamma|/2\) for all sufficiently large \(L\).
Since
\[
  |1-1/\gamma|^2=(1-e^{-u_\gamma})^2+
                         2e^{-u_\gamma}(1-\cos\phi_\gamma)
                     \asymp u_\gamma^2+\phi_\gamma^2 ,
\]
(9) bounds \(|dD(e^{it})/dt|\) there by an absolute multiple of
\(Q=\sum_{\gamma\in S}u_\gamma/(u_\gamma^2+\phi_\gamma^2)\).
If \(Q\le\epsilon H\) for a sufficiently small absolute \(\epsilon>0\), then \(|D(e^{it})-D(1)|\le1/4\) on this arc.
On its complement use \(|D-D(1)|\le2e^\mu\le4\).
Together the bounds give \(\|(D-D(1))A\|_2\le\|A\|_2/2\).
Since \(\Pi_H A=A\) and \(|D(1)|=e^{U_S}\ge1\), this contradicts (15) and proves the first inequality in (1).

<a id="elimination"></a>
## Eliminating exterior powers at angles at least \(1/H\)

Keep \(S=S_H\) and let \(F=\{\gamma\in S:|\phi_\gamma|\ge1/H\}\).
Suppose \(\sum_{\gamma\in F}|\phi_\gamma|^{-1}\le H/(16\pi)\).
For \(\gamma\in F\) write \(t=|\phi_\gamma|\) and \(u=u_\gamma\).
If \(t<\pi\), put \(d=\lceil\pi/t\rceil\).
The polynomial
\[
    \sin t-\sin(dt)e^{-(d-1)u}z^{d-1}
                     +\sin((d-1)t)e^{-du}z^d
\]
has nonnegative coefficients and positive constant term, since \((d-1)t<\pi\le dt<2\pi\).
It vanishes at \(\gamma\) by
\(\sin(dt)e^{i(d-1)t}-\sin((d-1)t)e^{idt}=\sin t\) and conjugation.
At \(t=\pi\) use \(1+e^{-u}z\).
In both cases the degree is at most \(2\pi/t\).
Normalize each polynomial by its value at one and multiply over \(F\), using one for an empty list.
This gives
\[
        K(z)=\sum_{j=0}^b p_j z^j,\qquad
        b\le H/8,\quad p_j\ge0,\quad\sum_jp_j=1,\quad
                       K(\gamma)=0\quad(\gamma\in F).               \tag{16}
\]

For \(n\ge1\) with \(n+b\le H\) set
\[
              M_n=\sum_{j=0}^b p_j(n+j)y_{n+j}.
\]
On every interval of such integers, \(\|(M_n)\|_{\ell^2}\ll HV\) by (12) and the triangle inequality applied to the translates.
Also \(|M_n|\ll HV\) pointwise.
By (3), (5), (13) and (16),
\[
 \begin{aligned}
 M_n&=\sum_jp_j(n+j)(h_{n+j}+b_{n+j})+U_n+o(H),\\
 U_n&=\sum_{\gamma\in S\setminus F}\sum_jp_j
              e^{(n+j)u_\gamma}\cos((n+j)\phi_\gamma).
 \end{aligned}                                                      \tag{17}
\]
Indeed the expanding terms of \(F\) give \(\gamma^n K(\gamma)=0\).
The remaining list is conjugation invariant.
The contracting terms of all of \(S\) cost at most \(|S|\le2\mu H/L\) in the average, and \(q\) and the omitted exterior terms cost at most \(H(2\mu+2\sqrt\mu)\).
These estimates give the uniform error in (17).

Take \(n_*=\lfloor3H/4\rfloor\).
Every cosine in \(U_n\) lies in \([\cos 1,1]\) since \(n+j\le H\).
From (6), (12) and (17) we have \(0\le U_{n_*}\ll H(V+B+R)\).
For \(H/4\le n\le H/2\) we have \(n_*-n\ge H/5\) eventually.
Comparing the same \(j,\gamma\) at both indices gives
\[
        0\le U_n\le(\cos 1)^{-1}e^{-L/10}U_{n_*}=o(H),
\]
since \(V\le e^{L/32}\).
On this interval the \(h\) terms in (17) have common sign \(-\sigma\) by (6).
Their absolute contribution is at least \((1-o(1))aH^2/16\), while that of the \(b_{n+j}\) terms is at most \(BH\).
It follows from \(aH\ge c_0-a\) that \(|M_n|\gg aH^2\) throughout.
This forces a quadratic norm \(\gg aH^{5/2}\), contradicting \(O(HV)\) as \(V=o(\sqrt H)\).
This proves the second inequality in (1).

<a id="counts"></a>
## How many roots must occur at these depths?

Let \(\epsilon>0\) be an absolute lower bound for \(Q/H\) from the [derivative estimate](#derivative).
The terms with \(u_\gamma^2+\phi_\gamma^2>D_0\mu/H\) contribute at most \(H/D_0\) to \(Q\).
Take \(D_0=2/\epsilon\).
Each remaining summand is at most \(1/u_\gamma\le2H/L\), so there are at least \(\epsilon L/4\) remaining occurrences.
Summing their depths at \(c=c_0\) gives \(\mu\gg_B aL^2\).

Now take \(H_j=\lfloor 2^j c_0/a\rfloor\) for integers \(j\ge0\) with \(2^j c_0\le R\).
Divide the second inequality in (1) by \(H_j\) and sum over these indices.
Each contributing root satisfies (2) since \(H_j\le R/a\).
At its first contributing index its weight \(1/(H_j|\phi_\gamma|)\) is at most one.
The sum of its weights is at most two because \(H_{j+1}\ge2H_j\).
There are \(\gg\log R\) indices for all sufficiently late inputs with \(B\) fixed.
This proves the count in (2).
Finally \(\rho R/a\le\sqrt{\rho/a}\to0\) and \(L/R\to\infty\), which gives the claimed exclusion even with a bounded number of exceptions.

<a id="farey"></a>
## Moving the arguments of primitive roots through order \(N\)

For positive integers \(N\to\infty\) take
\[
  C_N(z)=\prod_{q=3}^N\Phi_q(z)^2,\qquad
  s=(\log N)^{1/3},\qquad \rho=2\pi s/N .
\]
Here \(\Phi_q\) is the monic product over primitive roots of order \(q\), with integer coefficients by [Bel17, notes of 12 April 2017, pp. 3 and 6, Theorem 7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
The inspected definition and integrality proof there suffice for these two facts.
For \(q\ge3\) the roots come in distinct conjugate pairs with product one.
Let \(\Theta_N\) consist of the positive arguments \(2\pi p/q\) with \(3\le q\le N\), \(1\le p<q/2\), \(\gcd(p,q)=1\), and set \(k_N=|\Theta_N|\).
Each such angle gives four folded occurrences in \(C_N\), so its degree is \(4k_N\).

Take \(E\) to consist of every occurrence with \(\theta_j\in[\rho/4,\rho/2]\) and require
\[
        \psi_j-\theta_j\in[\rho/8,\rho/4]\quad(j\in E),\qquad
        \sum_{j\notin E}|\psi_j-\theta_j|\le B .                    \tag{18}
\]
Every moved angle in \(E\) lies in \([0,3\rho/4]\).
There are \(\asymp Ns\) such occurrences.
For the upper bound \(p\le s/2\) and \(q\le N\).
For the lower bound take the rectangle \(s/4\le p\le3s/8\), \(3N/4\le q\le N\).
It lies in the desired range for large \(N\).
Its side lengths are \(s/8,N/4\), and the number of integer pairs is \(sN/32+O(N+s)\).
Every pair with a common divisor greater than one is counted among the pairs divisible in both coordinates by some \(2\le l\le3s/8\).
Their number is at most
\[
 \sum_{2\le l\le3s/8}
     \left(\frac{s}{8l}+1\right)\left(\frac{N}{4l}+1\right)
 \le \frac{sN}{32}\sum_{l\ge2}\frac1{l^2}+O(N\log(2s)+s\log(2s)).
\]
The series is strictly less than one by comparison with \(1/(l(l-1))\).
The error is \(o(Ns)\), giving the lower bound.

Consequently, uniformly in the shifts allowed by (18),
\[
 \sum_{j\in E}|\psi_j-\theta_j|\asymp s^2,\qquad
 a\asymp Ns\rho^2\asymp\frac{\log N}{N},\qquad
 \rho/a\asymp s^{-2}.
\]
Thus (1) and (2) apply to any monic reciprocal integer outputs of constant one and degree \(4k_N\) satisfying (18) with \(0<\mu\to0\).
For fixed \(B\), fixed \(D_1>0\) and a fixed nonnegative integer \(d_0\), this excludes such a sequence if at most \(d_0\) exterior occurrences with \(|\phi_\gamma|>\rho\) have \(u_\gamma>D_1(\log N)/N\).
The exclusion imposes no extra bound on the depths with \(|\phi_\gamma|\le\rho\).

<a id="real"></a>
## A real comparison with a prescribed initial interval

For all sufficiently large \(N\) we construct a monic real reciprocal \(P_N\) of degree \(4k_N\) and constant term one with total displacement \(o(1)\) off \(E\).
The construction satisfies (18) eventually for every fixed \(B>0\) and gives
\[
  m(P_N)=1/\log N,\qquad
  P_N\equiv C_N\pmod{z^{K+1}},\qquad
             K=\left\lfloor \frac{1}{16\sqrt a}\right\rfloor .       \tag{19}
\]
Fix a common displacement \(\rho/8\) on \(E\).
Write \(\Theta_E=\Theta_N\cap[\rho/4,\rho/2]\) and
\(\psi(\theta)=\theta+\rho/8\) for \(\theta\in\Theta_E\).
This determines
\(a=2\sum_{\theta\in\Theta_E}(\psi(\theta)^2-\theta^2)\)
by the four occurrences per argument.
For every \(\theta\in\Theta_N\) use the four roots
\[
             \exp(\pm v\ \pm i\psi(\theta)),\qquad
                 v=\frac1{2k_N\log N},
\]
with both signs independent.
The full list is invariant under conjugation and inversion and each quartet has product one.
Its two exterior roots contribute \(2v\), proving the measure assertion for any choices of the other real angles.
Furthermore \(k_N\gg Ns\), so \(v=o(a)\) and \(k_Nv^2=o(a)\).

At all other angles start with \(\psi(\theta)=\theta\).
Allow additional shifts \(\delta_j\) only at
\[
             t_j=\pi j/(K+1),\qquad 1\le j\le K .
\]
The reduced denominator of \(t_j/(2\pi)\) lies between \(3\) and \(2(K+1)\le N\) for large \(N\).
Also \(t_1>\rho\) eventually since \(K\rho\to0\).
Thus these are distinct available members of \(\Theta_N\setminus\Theta_E\).
Put \(\psi(t_j)=t_j+\delta_j\).

The power sum of order \(n\) of a quartet is \(4\cosh(nv)\cos(n\psi(\theta))\).
To match the first \(K\) power sums of \(C_N\), divide by \(4n\cosh(nv)\) and solve
\[
 \begin{aligned}
 F_n(\delta)&=\sum_{j=1}^K
       \frac{\cos(n(t_j+\delta_j))-\cos(nt_j)}{n}=\eta_n,\\
 \eta_n&=\frac{1/\cosh(nv)-1}{n}\sum_{\theta\in\Theta_N}\cos(n\theta)
       -\sum_{\theta\in\Theta_E}
               \frac{\cos(n\psi(\theta))-\cos(n\theta)}{n},
                        \qquad 1\le n\le K .
 \end{aligned}                                                      \tag{20}
\]
For \(x\ge0\), \(1-1/\cosh x\le x^2/2\) by integrating \(\tanh x/\cosh x\le x\).
The second sum in \(\eta_n\) has absolute value at most \(na/4\) by \(|\sin(nt)|\le nt\) for \(t\ge0\).
Hence \(|\eta_n|\le n(k_Nv^2/2+a/4)\le na\) eventually, so \(\|\eta\|_2\le aK^{3/2}\) in Euclidean norm.

<a id="contraction"></a>
## Solving the simultaneous equations for the angles

Let \(S_{nj}=\sin(nt_j)\) for \(1\le n,j\le K\) and write \(F(\delta)=-S\delta+E_0(\delta)\).
We have \(SS^\top=(K+1)I/2\).
Extend the notation \(t_j=\pi j/(K+1)\) to all integers \(j\) in the following calculation.
For \(1\le n,l\le K\), summing
\(2\sin(nt_j)\sin(lt_j)=\cos((n-l)t_j)-\cos((n+l)t_j)\)
over \(0\le j<2(K+1)\) gives \(2(K+1)\mathbf 1_{n=l}\) by geometric summation.
The frequency sum lies strictly between zero and \(2(K+1)\), and only equal frequencies give a zero difference.
The products vanish at \(j=0,K+1\) and reflection doubles the sum over \(1\le j\le K\).
This proves the identity and \(\|S^{-1}\|=\sqrt{2/(K+1)}\).

The \((n,j)\) entry of the derivative of \(E_0\) is \(\sin(nt_j)-\sin(n(t_j+\delta_j))\), of modulus at most \(n|\delta_j|\).
The operator norm is therefore at most \(K^{3/2}\|\delta\|_2\) by the sum of the squared entries.
On the closed Euclidean ball of radius \(r=4aK\) centered at zero, define
\[
                \mathcal F(\delta)=S^{-1}(E_0(\delta)-\eta).
\]
On every segment inside the ball the derivative bound gives a Lipschitz constant at most
\[
         \sqrt2 K r=4\sqrt2\,aK^2\le4\sqrt2/256<1/4 ,
\]
and \(\|\mathcal F(0)\|_2\le\sqrt2\,aK<r/2\).
Thus it maps the ball into itself.
Successive differences of the iterates from zero are bounded by a geometric sequence with ratio \(1/4\).
The iterates are Cauchy and converge in the closed ball, and the limit is a fixed point by continuity.
This solves (20).

Since \(r(K+1)\le8aK^2\le1/32\) for \(K\ge1\), all the adjusted angles remain in \((0,\pi)\).
The total displacement outside \(E\), including multiplicities, is at most
\[
                4\sqrt K\,r=16aK^{3/2}=O(a^{1/4})=o(1).
\]
For the resulting polynomial, the formal logarithm in (3) vanishes through order \(K\) by (20).
Exponentiation proves (19).
Also, in the [power convention of C993 v1](Yin_C_G0993_v1.md#statement), multiplication at \(z,-z\) gives
\[
 (P_N)_{[2]}(z^2)=P_N(z)P_N(-z)
        \equiv C_N(z)C_N(-z)=(C_N)_{[2]}(z^2)\pmod{z^{K+1}} .
\]
Thus the squared lists agree in coefficients through order \(\lfloor K/2\rfloor\) in their own variable.
Here \(K\asymp\sqrt{N/\log N}=o(k_N)\).
The [integral agreement test in C345 v961](Yin_C_G0345_v961.md#statement) concerns agreement through a fixed positive fraction of the degree.

<a id="limits"></a>
## Remaining radial arrangements and the integer condition

For (19) every exterior depth equals \(v=o(a)\).
The exclusion for (18) implies that these real comparisons can be integral for at most finitely many \(N\).
The step requiring integrality is the use of (11) on the Euler exponents in (4).
The initial identities (19) and (20) alone supply no such condition through \(H\).

The two sums in (1) impose simultaneous requirements on an integral construction.
They leave open the possibility of many exterior roots at several depths and angles with total depth tending to zero.
For example, the numerical lower bound \(\mu\gg_B aL^2\) alone is consistent with \(\mu=1/\log N\) on the Farey scale.
For any fixed \(c\ge c_0\), (12) would require the exact expressions in (3) and (5) to satisfy
\[
       \left(\frac1H\sum_{H/4\le n\le H}
               |r_n+h_n+b_n+q_n|^2\right)^{1/2}
                          \ll V/\sqrt H=o(1).
\]
Whether a common choice of the radii and angles in (18) can meet this condition at every such \(c\) with positive total depth tending to zero remains open here.
Even such a choice would require separate control of all integer coefficients.
The argument gives no exclusion for arbitrary changes of direction inside the cluster, for unbounded displacement outside it, or for general reciprocal integer polynomials without the prescribed matching.

## Assessment history

### Decision moving-cluster

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:37 |
| status | proved |
| reason | I adopt the exterior bounds, simultaneous count restrictions, Farey example and real comparison after R2844. I checked the transition from the second angular moment to the power sums for either direction of motion, the positive averaging cost and the shrinking initial interval in the contraction argument relative to the degree. The matching assumption and the location of the exterior roots are essential. Arbitrary reciprocal integer polynomials remain outside the conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C997 v1](#statement) | Simultaneous restrictions on the deep exterior roots for one cluster moving in one direction, and separation from a real model agreeing on a growing initial interval. |
| argument | [Traces](#traces) | Separation of the angular and radial contributions. |
| argument | [Interpolation](#interpolation) | Measures for the reflected coefficients. |
| argument | [Poles](#poles) | Removing the exterior contribution at each cutoff. |
| argument | [First crossing](#crossing) | Control up to the prescribed order from the integer Euler exponents. |
| argument | [Concentration](#derivative) | Blaschke derivative near one and the first necessary inequality. |
| argument | [Positive coefficients](#elimination) | Eliminating powers away from the narrow arc for either sign of the motion. |
| argument | [Root counts](#counts) | Simultaneous depth and angle restrictions across the cutoffs. |
| argument | [Farey example](#farey) | Matching to primitive roots through the prescribed order. |
| argument | [Real comparison](#real) | Initial choice of radii and angles. |
| argument | [Moment equations](#contraction) | Solving for enough angles and verifying coefficient agreement. |
| argument | [Remaining condition](#limits) | Quadratic mean cancellation required of more general radial arrangements. |
| dependency | [C147 v198](Yin_C_G0147_v198.md#gap) | Formal integral expansion. |
| dependency | [C917 v105](Yin_C_G0917_v105.md#measure) | Interpolation norm. |
| dependency | [C917 v105](Yin_C_G0917_v105.md#bands) | Kernel estimates using smooth differences. |
| dependency | [C917 v105](Yin_C_G0917_v105.md#indices) | Column bound by halving the cutoff. |
| dependency | [C917 v109](Yin_C_G0917_v109.md#statement) | Quantitative lower estimate for large columns. |
| dependency | [C917 v109](Yin_C_G0917_v109.md#exterior) | First crossing with the exterior powers. |
| dependency | [C917 v104](Yin_C_G0917_v104.md#multiplier) | Smooth extensions of frequency multipliers. |
| dependency | [C917 v106](Yin_C_G0917_v106.md#bounds) | Coefficient comparison in the first crossing argument. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic measure with multiplicity. |
| dependency | [GMR18](../audits/literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke formula. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots and cyclotomic products. |
| support | [C993 v1](Yin_C_G0993_v1.md#example) | Comparison with a rational construction. |
| support | [C345 v1004](Yin_C_G0345_v1004.md#statement) | Earlier bounded length exclusion. |
| support | [C345 v934](Yin_C_G0345_v934.md#statement) | Aligned products. |
| support | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Rational pencils after common division. |
| support | [C345 v961](Yin_C_G0345_v961.md#statement) | Initial intervals of length proportional to the degree. |
| support | [R1691](../audits/reviews/Yin_R_G1691_v1.md#finding) | Review of the first crossing estimates. |
| review | [R2844](../audits/reviews/Yin_R_G2844_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-moving-cluster)
