---
author: Yin
---

# A pencil over the Gaussian integers from periodic power traces

<a id="origin"></a>
## Can the traces supply the other two lines?

On 30 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the proof in a subsequent assignment under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S68](../strategies/Yin_S_G0068.md#mechanism) asks how one strict record could supply three distinct lines of small measure in a pencil after division by their common factor.
I use the [congruence of C345 v999, (4)](Yin_C_G0345_v999.md#congruence) with a binomial auxiliary polynomial.
There the quotient \(Y/H\) of the correction by the auxiliary polynomial is purely imaginary wherever it is defined on the circle.
Multiplication by \(i\) makes that quotient real and permits cancellation in each of two conjugate polynomials.
The resulting upper bound involves the eigenvalues of a cyclic shift with one row changed by the chosen representatives of the traces.

<a id="statement"></a>
## The pencil, the eigenvalues and two restrictions on the representatives

Use natural logarithms and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(d\nu\) on the unit circle \(\mathbb T\).
For a nonzero polynomial \(F(X)=b\prod_j(X-\gamma_j)\) we have
\[
 m(F)=\int_{\mathbb T}\log|F(z)|\,d\nu(z)
     =\log|b|+\sum_j\log^+|\gamma_j|,
 \qquad \log^+x=\log\max(1,x)\quad(x\ge0).
\]
We count roots and eigenvalues with algebraic multiplicity.
We use [Jensen's formula, Hay59, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including its convention for zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Write \(t_n=\sum_{P(\beta)=0}\beta^n\) for \(n\in\mathbb Z\).
Fix an integer \(D>2d\) and any positive period \(T\) of the traces modulo \(D\).
Choose a \(T\)-periodic sequence of integers \(r_n\) satisfying
\[
 r_0=d,\qquad r_{-n}=r_n,\qquad r_n\equiv t_n\pmod D.                \tag{1}
\]
Such periods and representatives always exist.
Put
\[
\begin{aligned}
 H&=1-X^T, & W&=XP'-gP,\\
 Y&=-g(1+X^T)-\sum_{j=1}^{T-1}r_jX^j, &
 L&=(HW-PY)/D,\\
 A&=PH, & B_\pm&=A\pm iL .
\end{aligned}                                                       \tag{2}
\]
Then \(L\in\mathbb Z[X]\) and
\[
 \frac L A=\sum_{n\ge1}\frac{r_n-t_n}{D}X^n.                        \tag{3}
\]
The polynomials \(A,B_+,B_-\) have constant one, represent three distinct lines in \(\operatorname{span}_{\mathbb Q(i)}\{A,L\}\) and satisfy \(2A=B_++B_-\).
Their greatest common divisor \(G\) normalized by \(G(0)=1\) divides \(H\).
After division all three entries are in \(\mathbb Z[i][X]\) with constant one, and \(P\) still divides \(A/G\).
Taking both embeddings \(\tau\) of \(\mathbb Q(i)\) into \(\mathbb C\), we have
\[
 \max_\tau \sum_{F\in\{A,B_+,B_-\}}m\big((F/G)^\tau\big)
           =\mu+2m(B_+)\ge\epsilon_1,                              \tag{4}
\]
where \(\epsilon_1>0\) is the constant for relative degree one in [C978 v8](Yin_C_G0978_v8.md#statement).

For a real \(\delta>0\) define
\[
 S_\delta=(1+i\delta)H-iY/D,\qquad c_\delta=1+i(\delta+g/D).
\]
On the standard basis \(e_0,\ldots,e_{T-1}\) of \(\mathbb C^T\) let \(Ue_j=e_{(j+1)\bmod T}\).
Define the row \(w^\top\) by \(w^\top e_j=r_{j+1}\) and put
\[
 V=U-\frac{i}{Dc_\delta}e_0w^\top .
\]
Then
\[
\begin{aligned}
 m(B_+)&\le\mu+m(S_\delta)+\log\left(1+\frac{g}{D\delta}\right),\\
 S_\delta(X)&=c_\delta\det(I-XV),\\
 m(S_\delta)&=\log|c_\delta|+\sum_{\lambda\in\operatorname{spec}V}
                                             \log^+|\lambda|.
\end{aligned}                                                       \tag{5}
\]
More precisely, for \(z\in\mathbb T\) with \(P(z)H(z)\ne0\) the [pointwise estimate](#circle) gives
\[
 |B_+(z)|\le |P(z)S_\delta(z)|
       \sqrt{1+\frac{|W(z)/P(z)|^2}{D^2\delta^2}} .
\]
The mean of the logarithm of the square root is at most \(\log(1+g/(D\delta))\).

For \(\xi^T=1\) use the real weights
\[
 a_\xi=\frac1T\sum_{j=0}^{T-1}r_j\xi^j,\qquad
 k=\#\{\xi:\xi^T=1,\ a_\xi<0\}.
\]
Exactly \(k\) eigenvalues of \(V\) have modulus greater than one.
The eigenvalues of modulus one are precisely the reciprocals of the \(\xi\) with \(a_\xi=0\), each simple.

Consider any sequence of the stated integral inputs with \(\mu\to0^+\).
All parameters may vary, and \(C\ge1\) in the following bounds is fixed.
We have
\[
 \frac1D\sum_{a_\xi<0}|a_\xi|\gg\mu^{-1/18},\qquad
 \max_j |r_j|\le CD\quad\Longrightarrow\quad
                      k\gg_C\mu^{-1/9}.                            \tag{6}
\]
For the restriction at the first discrepancy set
\[
 J=\min\{n\ge1:r_n\ne t_n\},\qquad
 \eta=\max_{P(\beta)=0}\log|\beta|,\qquad
 h=\#\{\beta:P(\beta)=0,\ \log|\beta|>\eta/2\}.
\]
Then \(J\) is finite and \(h\ge1\).
A necessary condition for \(m(B_+)\to0\), obtained from [C978 v5](Yin_C_G0978_v5.md#triples) before using the gap in (4), is
\[
       \sum_{1\le n\le MJ}\left|\frac{r_n-t_n}{D}\right|
                       =O_M(1)\qquad\text{for every fixed integer }M\ge2.
                                                                    \tag{7}
\]
For \(\max_j |r_j|\le CD\), condition (7) implies
\[
                      J\eta=o(\log D+h).                            \tag{8}
\]
In particular, for \(D=5^d\) the nearest representatives, characterized by \(|r_j|\le D/2\), fail (7) for every choice of period.
The [rational perturbation](#rational) below satisfies the congruence in \(\mathbb Z[1/3]\) at this modulus and gives three measures tending to zero with a denominator at three surviving common division.

<a id="period"></a>
## Periodicity and the coefficient at the end of a period

Inversion permutes the roots of \(P\), so \(t_{-n}=t_n\) and \(P(X)=\prod_\beta(1-\beta X)\).
Taking a formal logarithmic derivative gives
\[
 -XP'/P=\sum_{n\ge1}t_n X^n .
\]
This series is integral since \(P(0)=1\).
Together with \(t_0=d\) this gives integrality in both directions.
Writing \(P=\sum_{j=0}^d p_jX^j\), we have \(\sum_{j=0}^d p_j t_{n+j}=0\) for every \(n\), by summing \(\beta^n P(\beta)=0\).
The shift on successive \(d\)-tuples modulo \(D\) is invertible since \(p_0=p_d=1\).
Every orbit in this finite set is periodic.
Since \(t_{-j}=t_j\), for each period \(T\) we may choose a common representative for each orbit of \(j\mapsto-j\) modulo \(T\), taking \(d\) at zero.
For even \(T\) the class \(T/2\) occurs only once, and at a tie either nearest representative works for the whole orbit.

The identity
\[
 -Y=gH+\sum_{j=1}^T r_j X^j,\qquad
 -Y/H=g+\sum_{n\ge1}r_nX^n
\]
uses \(r_T=d=2g\).
In the polynomial on the right of the first identity the coefficient at \(T\) is \(-g+d=g\).
For \(T=1\) the sum consists only of \(dX\), so \(-Y=g(1+X)\) as required.
Subtracting the series for \(g-XP'/P\) gives \(W/P-Y/H=\sum_{n\ge1}(r_n-t_n)X^n\), proving (3).
With \(p_j=0\) outside \([0,d]\), multiplication by \(A\) yields for every \(m\ge0\)
\[
 [X^m]\big(HW-PY\big)=\sum_{j=0}^m(p_j-p_{j-T})(r_{m-j}-t_{m-j}).
\]
Each difference of trace values on the right is divisible by \(D\), including \(r_0-t_0=0\).
This accounts for overlapping coefficients when \(T\le d\) and works for composite and even \(D\).

For reversal in grade \(b\) write \(F^{\#_b}(X)=X^bF(1/X)\).
We have \(H^{\#_T}=-H\), \(Y^{\#_T}=Y\) by (1), and \(W^{\#_d}=-W\) by differentiating \(P^{\#_d}=P\) and using \(d=2g\).
Thus \(A^{\#_{d+T}}=-A\) and \(L^{\#_{d+T}}=L\).
The constant and the coefficient at \(d+T\) in \(L\) both vanish by (3) and reversal.
The polynomials \(A,B_+,B_-\) all have constant one and leading coefficient \(-1\) in degree \(d+T\).

<a id="division"></a>
## The surviving roots and the field of the pencil

Every root of \(P\) is simple by irreducibility in characteristic zero.
If any were a root of unity, irreducibility would put all the roots on the circle, contradicting \(\mu>0\).
At each root \(\alpha\) of \(P\) we therefore have
\[
            D L(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0.              \tag{9}
\]
In particular \(L\ne0\), so (3) proves the finiteness of \(J\).
The constants are all one and the three differences are nonzero multiples of \(L\), so the entries are pairwise nonproportional.

The common divisor over \(\mathbb C\) is the gcd of \(A,L\) since \(B_+-A=iL\) and \(B_--A=-iL\).
By (9) all its roots are simple zeros of \(H\), since \(P,H\) are coprime and \(X^T-1\) has simple roots.
At a zero \(\xi\) of \(H\) we have \(D L(\xi)=-P(\xi)Y(\xi)\) with \(P(\xi)\ne0\).
Thus \(G\) is the gcd of \(H,Y\) with constant one.
The Euclidean algorithm over \(\mathbb Q\) gives the same gcd up to scalar over \(\mathbb C\).
The monic gcd is integral since it divides \(X^T-1\) over \(\mathbb Q\), by [Gauss's lemma, Hun74, III.6.11](../audits/literature/Hun74/readme.md#primitive-products).
Indeed clearing denominators to primitive integral factors gives a primitive product, so the scalar is a sign and the leading coefficients are units.
Its constant is also a unit, so \(G\) has leading coefficient \(\pm1\).
Division by \(G\) preserves the Gaussian integer coefficients and all three constant terms.
We retain \(P\) in \(A/G\), and \(m(G)=m(H)=0\).

Complex conjugation interchanges \(B_+\) and \(B_-\), which have the same measure by invariance of \(d\nu\) under \(z\mapsto\bar z\).
Both embeddings of \(\mathbb Q(i)\) therefore give the sum in (4), unchanged by removing \(G\).
The reduced polynomials have no common nonconstant factor.
Their coefficients lie in \(\mathbb Q(\mu_\infty)\), so the relative degree in C978 v8 is one for every modulus \(D\).
All three scalars in the relation \(2A=B_++B_-\) are nonzero, and division preserves the relation and pairwise nonproportionality.
Jensen's formula gives nonnegative measures from the unit constants, and \(m(A/G)=\mu>0\).
This gives (4).

<a id="circle"></a>
## Estimating the conjugate polynomials on the circle

Write \(R=W/P\).
Following the [boundary calculation of C345 v999](Yin_C_G0345_v999.md#boundary), put
\[
 b_\beta=\frac{\beta}{\max(1,|\beta|)^2},\qquad
 K(z)=\frac1d\sum_\beta
                  \frac{1+\overline{b_\beta}z}{1-\overline{b_\beta}z}.
\]
The real part of each summand is \((1-|b_\beta z|^2)/|1-\overline{b_\beta}z|^2\).
Consequently \(K(0)=1\), \(\Re K>0\) in the disk and \(\Re K\ge0\) at regular boundary points.

On \(\mathbb T\) away from the poles, \(R\) and \(Y/H\) are purely imaginary by the reversal identities and reality of the coefficients.
In \(R(z)=\sum_\beta z/(z-\beta)-g\), a term with \(|\beta|\le1\) is the conjugate of \(1/(1-\bar\beta z)\).
For \(|\beta|>1\) the term is \(1-1/(1-z/\beta)\).
In both cases the imaginary part equals that of \(-1/(1-\overline{b_\beta}z)\).
Since each summand of \(dK\) equals \(2/(1-\overline{b_\beta}z)-1\), we obtain \(\Im R=-g\Im K\) and \(|R|=g|\Im K|\).

At \(z\in\mathbb T\) with \(P(z)H(z)\ne0\), the number \(u=1-iY/(DH)\) is real and \(S_\delta=H(u+i\delta)\).
Since \(B_+=PH(u+iR/D)\), Cauchy–Schwarz gives
\[
\begin{aligned}
 |B_+(z)|
 &\le |PH|\sqrt{u^2+\delta^2}
                   \sqrt{1+\frac{|R|^2}{D^2\delta^2}}\\
 &\le |P(z)S_\delta(z)|\left|1+\frac{g}{D\delta}K(z)\right|.
\end{aligned}                                                       \tag{10}
\]
Indeed with \(q=g/(D\delta)>0\) we have
\[
  1+\frac{|R|^2}{D^2\delta^2}
       =1+q^2(\Im K)^2\le (1+q\Re K)^2+q^2(\Im K)^2=|1+qK|^2 .
\]
The rational function \(1+qK\) has neither zeros nor poles in the open disk.
Applying Jensen's formula to its numerator and denominator separately gives logarithmic mean \(\log(1+q)\).
The logarithmic singularities at boundary zeros or poles are integrable and contribute zero radial weight.
Integrating (10) proves the first inequality of (5).
These boundary arguments work for any real monic reciprocal \(P\) of degree \(2g\) with constant one, including repeated roots counted with multiplicity.

<a id="matrix"></a>
## A cyclic shift and the logarithmic measure

The vectors \(e_0,Ue_0,\ldots,U^{T-1}e_0\) form a basis and \(U^T=I\), so the characteristic polynomial is \(X^T-1\).
Thus \(\det(I-XU)=1-X^T=H\).
Over \(\mathbb C(X)\) we have
\[
              (I-XU)^{-1}e_0=H^{-1}\sum_{j=0}^{T-1} X^j e_j
\]
by multiplying by \(I-XU\).
Factoring \(I-XU\) from \(I-XV\) now gives
\[
 c_\delta\det(I-XV)=c_\delta H+\frac{i}{D}\sum_{j=1}^T r_jX^j
                   =(1+i\delta)H-iY/D.
\]
Here we use the [matrix determinant lemma, KS20, §2, p. 4](../audits/literature/KS20/readme.md#rank-one) in the form \(\det(I+uv^\top)=1+v^\top u\) with \(u=iX(I-XU)^{-1}e_0/(Dc_\delta)\) and \(v=w\).
Indeed in the column expansion the terms selecting at least two columns from \(uv^\top\) vanish, and the terms selecting one sum to \(v^\top u\).
For \(T=1\) the changed row uses \(r_1=d\), giving the same identity.
Factoring the determinant as \(\prod_\lambda(1-\lambda X)\) gives the last identity of (5), since \(m(1-\lambda X)=\log^+|\lambda|\) also for \(|\lambda|=1\) or \(\lambda=0\).
In particular the scalar \(\log|c_\delta|\) remains in the total measure.

<a id="crossings"></a>
## Which eigenvalues leave the disk?

Use the [finite Fourier convention](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) with the character \(j\mapsto\xi^{-j}\).
Symmetry gives \(a_{\bar\xi}=a_\xi=\overline{a_\xi}\).
Summing the geometric series over \(\xi^T=1\) shows that
\[
       r_n=\sum_{\xi^T=1}a_\xi\xi^{-n}
           =\sum_{\xi^T=1}a_\xi\xi^n,\qquad
       \sum_{\xi^T=1}a_\xi=d.
\]
By the series for \(-Y/H\) this gives the rational identity
\[
        -\frac YH=\frac12\sum_{\xi^T=1}a_\xi
                                     \frac{\xi+X}{\xi-X}.            \tag{11}
\]
Indeed the constant is \(d/2=g\) and every coefficient of positive order \(n\) is \(r_n\).

We vary the residues as in the [sign argument for a different family in C147 v139](Yin_C_G0147_v139.md#signs).
For \(0\le s\le1\) put \(S_{\delta,s}=(1+i\delta)H-isY/D\).
Its constant and leading coefficients have real parts \(1\) and \(-1\), respectively.
The degree is \(T\) throughout.
On the circle away from \(H=0\) each fraction on the right of (11) is purely imaginary.
Thus \(S_{\delta,s}/H\) has imaginary part \(\delta>0\) there.
At \(\xi^T=1\) we have
\[
        -Y(\xi)=T a_\xi,\qquad
        S_{\delta,s}(\xi)=isT a_\xi/D .
\]
When \(a_\xi=0\), (11) extends across \(\xi\) with the term of weight zero omitted.
The quotient still has imaginary part \(\delta\) there, so \(S_{\delta,s}\) has a simple zero at \(\xi\) for all \(s\).
By the [gcd calculation](#division) these fixed zeros are exactly the roots of \(G\).
For \(a_\xi\ne0\) and \(s>0\) we have \(S_{\delta,s}(\xi)\ne0\).

At \(s=0\) all zeros are simple.
For small positive \(s\) denote the zero near \(\xi\) by \(z_\xi(s)\).
The zeros vary continuously as a multiset since the coefficients are continuous and the leading coefficient stays away from zero.
Indeed the roots stay bounded by comparison of the leading term with the remaining terms, and along any converging sequence of parameters each convergent subsequence of ordered root lists gives the limiting factorization with multiplicities.
Using \(H'(\xi)=-T/\xi\) in \(S_{\delta,s}(z_\xi(s))=0\) gives
\[
  \lim_{s\downarrow0}\frac{z_\xi(s)-\xi}{s\xi}
        =\frac{i a_\xi}{D(1+i\delta)},\qquad
  \lim_{s\downarrow0}\frac{\log|z_\xi(s)|}{s}
        =\frac{\delta a_\xi}{D(1+\delta^2)} .
\]
For the first limit write \(H=(X-\xi)H_\xi\), so \((z_\xi(s)-\xi)/s=iY(z_\xi(s))/(D(1+i\delta)H_\xi(z_\xi(s)))\) with \(H_\xi(\xi)=-T/\xi\).
The second is the real part of the first.
Hence negative weights move zeros inside the disk and positive weights move them outside for small positive \(s\).
After the fixed simple zeros are removed, there are no boundary zeros for \(0<s\le1\).
The number of interior zeros is therefore constant on this interval, even if some zeros coalesce away from the boundary.
At \(s=1\) this number is \(k\).
By (5) each zero of \(S_\delta\) is the reciprocal of an eigenvalue of \(V\), with the same multiplicity.
This proves the count and the assertion about the unit circle.

<a id="mass"></a>
## The variation forced by the integral moments

Write \(\delta_x\) for unit point mass at \(x\).
On the closed unit disk take the signed measure
\[
       \sigma=\frac1D\sum_{|\beta|\le1}\delta_\beta
                  -\frac1D\sum_{\xi^T=1}a_\xi\delta_\xi .
\]
The remaining roots \(\beta\) of \(P\) are distinct exterior points, each with weight \(1/D\).
The list is nonempty since \(\mu>0\) and \(P\) is monic, which also gives \(\eta>0\) and \(h\ge1\).
All moments exist, and for every \(n\ge0\) we have
\[
  \int z^n\,d\sigma(z)+\frac1D\sum_{|\beta|>1}\beta^n
                       =\frac{t_n-r_n}{D}\in\mathbb Z .
\]
In particular the zeroth moment of the combined measure is zero.
No root of \(P\) is a root of unity, so the two supports in \(\sigma\) are disjoint.
The variation including the exterior weights is
\[
 \mathcal B=\|\sigma\|_{\rm TV}+\frac{\#\{\beta:|\beta|>1\}}{D}
     =\frac{d+\sum_\xi|a_\xi|}{D}
     =\frac{2d}{D}+\frac2D\sum_{a_\xi<0}|a_\xi| .
\]
The sum of the exterior logarithms in [C147 v295, (5)](Yin_C_G0147_v295.md#moments) is precisely \(\mu\), with each exterior point counted once independently of its weight.
That bound gives \(\mu\gg(1+\mathcal B)^{-18}\).
Since \(2d/D<1\), we have
\[
       2+\frac2D\sum_{a_\xi<0}|a_\xi|>1+\mathcal B\gg\mu^{-1/18}.
\]
Absorbing the constant two as \(\mu\to0^+\) gives the first estimate in (6).

For \(\max_j|r_j|\le CD\), character orthogonality also gives
\[
        \sum_{\xi^T=1}\frac{|a_\xi|^2}{D^2}
                   =\frac1{TD^2}\sum_{j=0}^{T-1}|r_j|^2\le C^2 .
\]
Cauchy–Schwarz bounds the negative mass in (6) by \(C\sqrt{k}\), proving the second estimate.

<a id="prefix"></a>
## The first interval of coefficients

Assume \(\mu\to0^+\) and \(m(B_+)\to0\) for the purpose of testing the necessary conditions.
We derive (7) directly from [C978 v5, (2)](Yin_C_G0978_v5.md#statement) and its [second application, (5)](Yin_C_G0978_v5.md#triples).
Use the original row \(x=(A,B_+,B_-)\) over \(\mathbb Q(i)\), the relation coefficients \(2,1,1\) and comparison polynomials all equal to one, so \(y=(1,1,1)\).
Both rows have unit constants, the second entry has order \(r=0\) in that application, and the same relation holds on the comparison row.
The comparison measures vanish.
The original coefficients are algebraic integers by (3), and the sum of the three measures tends to zero at both embeddings.
We have
\[
  \operatorname{ord}_0(B_+/A-1)=J>2r,\qquad
  b=[X^J]L=(r_J-t_J)/D\in\mathbb Z\setminus\{0\}.
\]
In the order \(12,13,23\), the coefficients at \(J\) of \(x_jy_l-x_ly_j\) for \(j<l\) are
\[
                      -ib,\qquad ib,\qquad 2ib .
\]
Their product \(Z=2ib^3\) has modulus at least two at both embeddings.
The second application of C978 v5 gives a uniform upper bound for the house \(\max_\tau|\tau Z|\) and allows the pair \(B_+,A\) in (2) there with discrepancy order \(J\).
Indeed \(\log^-|\tau Z|=\max(0,-\log|\tau Z|)=0\) at each embedding \(\tau\), so (5) there bounds the [radial logarithmic maximum](Yin_C_G0917_v20.md#determinant) at \(s=1/(MJ)\) by
\[
 \int_{\mathbb T}\log\max\big(|B_+^\tau(e^{-s}z)|,|A^\tau(e^{-s}z)|\big)\,d\nu(z)
                      \ll 1+\log M .
\]
The pair maximum is bounded by the maximum over the full row and the comparison row has radial logarithmic maximum zero.
For every fixed integer \(M\ge2\) it follows on a tail depending on \(M\) that
\[
              \sum_{n=1}^{MJ}\left|[X^n]\log(B_+/A)\right|
                                      \le C_M
\]
for a constant depending only on \(M\).
The formal logarithm has constant zero.
In the ring truncated after degree \(MJ\), the sum of the absolute coefficients is submultiplicative by convolution.
Exponentiating and subtracting one therefore bounds the sum of the absolute coefficients of \(iL/A\) through \(MJ\) by \(\exp(C_M)-1\).
Equation (3) gives (7).

<a id="growth"></a>
## A large trace in the same interval

We next use only \(\mu\to0^+\), (7) and \(\max_j |r_j|\le CD\) under the hypotheses on \(P,D,T\) and (1).
For every fixed integer \(M\ge2\) we obtain
\[
                    \max_{1\le n\le MJ}|t_n|\ll_{M,C}D .            \tag{12}
\]
This inference also covers \(MJ\ge T\), since (3) uses the periodic representatives at every index.

Suppose along a subsequence \(J\eta\ge c_0(\log D+h)\) for some fixed \(c_0>0\).
The \(h\) selected roots have total logarithmic modulus at most \(\mu\), so \(h\eta\le2\mu\).
Consequently \(J/h\ge c_0(\log D+h)/(2\mu)\to\infty\).
Also \(d\to\infty\), since in bounded degree a bound on \(\mu\) bounds all coefficients by expansion of the root product, giving only finitely many integer polynomials.
In particular \(D\to\infty\).
Fix an integer \(M\ge2\) with \(Mc_0/4\ge10\).
Set \(u=\lfloor MJ/(2h)\rfloor\), so eventually \(u\ge MJ/(4h)\).

We use the stride argument of [C904 v190](Yin_C_G0904_v190.md#phases) on just the selected roots \(\beta_1,\ldots,\beta_h\).
Apply [Turán's second main theorem, MV25, Appendix K, Theorem K.3, p. 350](../audits/literature/MV25/Yin_U001.md#mv25-u001) to \(z_j=(\beta_j e^{-\eta})^u\) with coefficients all one.
Take both the number of terms and the starting index in that theorem equal to \(h\).
The recorded inspection of Montgomery and Vaughan's author manuscript covers the statement and the treatment of repeated bases at the start of the proof on p. 351.
The full source proof was not audited.
Order the bases so \(1=|z_1|\ge\cdots\ge|z_h|\), which is possible by the definition of \(\eta\).
The minimum modulus of a nonempty coefficient prefix sum is one.
The theorem permits repeated bases.
Thus for some integer \(h<v\le2h\),
\[
 \left|\sum_{j=1}^h z_j^v\right|
       \ge 2\left(\frac{h}{8e(2h)}\right)^h=2(16e)^{-h}.
\]
With \(n=uv\) we have \(MJ/4\le n\le MJ\) and \(n\eta\ge10(\log D+h)\).
All other roots have modulus at most \(e^{\eta/2}\).
Consequently
\[
             |t_n|\ge 2e^{n\eta-h\log(16e)}-d e^{n\eta/2}.
\]
Since \(\log(16e)<4\) and \(d<D\), we have \(d e^{-n\eta/2+h\log(16e)}\le D^{-4}e^{-h}\).
It follows that \(|t_n|\ge e^{n\eta-h\log(16e)}\ge D^{10}\) eventually, contradicting (12).
This proves (8).

For nearest representatives a nonzero multiple \(r_J-t_J\) of \(D\) implies \(|t_J|\ge D/2\), including either choice at a tie.
The bound \(|t_J|\le d e^{J\eta}\) gives
\[
                         J\eta\ge\log(D/(2d)).
\]
Whenever this lower bound is at least a fixed positive multiple of \(\log D+h\) on a subsequence, (7) fails there.
For \(D=5^d\) this holds since \(h\le d\).
This exclusion allows arbitrary arguments of the exterior roots.

<a id="example"></a>
## A period with one common root and two negative weights

For an exact example take \(P=1-X-X^2-X^3+X^4\) and \(D=13\).
Reduction modulo two gives \(1+X+X^2+X^3+X^4\).
This polynomial has no root in \(\mathbb F_2\).
The only monic quadratic without a root there is \(X^2+X+1\), and modulo this quadratic \(X^3=1\) gives the nonzero remainder \(X^2=X+1\).
Thus the reduction is irreducible, and so is \(P\) by monicity and Gauss's lemma.
Since \(P(1)=-1\) and \(P(2)=3\), there is a real root in \((1,2)\) and \(m(P)>0\).

Expanding \(4-XP'/P\) at zero gives \((t_0,t_1,t_2,t_3)=(4,1,3,7)\).
Applying \(t_{n+4}=t_{n+3}+t_{n+2}+t_{n+1}-t_n\) gives
\[
  (t_4,\ldots,t_{10})=(7,16,27,43,79,133,228).
\]
Thus \((t_7,t_8,t_9,t_{10})\equiv(t_0,t_1,t_2,t_3)\pmod{13}\), so the recurrence gives the period \(T=7\).
The nearest list \((4,1,3,-6,-6,3,1)\) gives
\[
 W=-2+X-X^3+2X^4,\qquad
 Y=-2-X-3X^2+6X^3+6X^4-3X^5-X^6-2X^7 .
\]
Multiplying gives \(HW-PY=13(-X^3+X^5+X^6-X^8)=-13X^3(1-X^2)(1-X^3)\).
Since \(\gcd(7,2)=\gcd(7,3)=1\), the only common root of \(H,L\) is \(1\), simple in \(H\), and (9) gives \(G=1-X\).

The sum of the representatives is zero, so \(a_1=0\).
For a nontrivial seventh root \(\xi\) put \(x=\xi+\xi^{-1}\).
Summing the seven powers of \(\xi\) gives \(x^3+x^2-2x-1=0\), and
\[
       7a_\xi=4+x+3(x^2-2)-6(x^3-3x)=9x^2+7x-8 .
\]
The three inverse pairs yield distinct \(x\) since the two members solve \(Z^2-xZ+1=0\).
The cubic takes the values \(-1,7/8,1/8,-1,-1,7\) at \(-2,-3/2,-1/2,0,1,2\), respectively.
Its three roots therefore lie one each in \((-2,-3/2),(-1/2,0),(1,2)\).
The quadratic is negative on the middle interval.
It is positive on the other two by monotonicity there and its positive values at \(-3/2\) and \(1\).
Thus \(k=2\) for every \(\delta>0\).

<a id="rational"></a>
## A perturbation integral away from three

Adapt the [rational perturbation in C979 v6](Yin_C_G0979_v6.md#real) to the same modulus as in the nearest representative test.
Let \(g\ge3\) tend to infinity through odd integers, \(d=2g\), \(D=5^d\), \(b=6g\), \(t=D/3^b\) and \(a=D/3^l\) with an integer \(l>b\) chosen below.
Take
\[
 P_{\mathbb R}(X)=(1-X^g)^2-tX^g+a(X^{g-1}+X^{g+1}).
\]
This polynomial is monic and reciprocal with constant one.
At \(z=e^{i\theta}\),
\[
 z^{-g}P_{\mathbb R}(z)=2\cos(g\theta)-2-t+2a\cos\theta<0
\]
since \(2a<t\).
It has no circle roots and therefore has positive measure by reciprocity.
Its modulus on the circle is bounded by \(2+t+2a-2\cos(g\theta)\).
By invariance of \(d\nu\) under \(z\mapsto z^g\) and the root formula, the logarithmic mean of this majorant is \(\log\lambda\), where \(\lambda>1\) satisfies \(\lambda+\lambda^{-1}=2+t+2a\).
Since \(t=(25/729)^g\to0\), we have \(m(P_{\mathbb R})\to0^+\).
Clearing denominators gives the primitive integer polynomial \(3^l P_{\mathbb R}\), since its leading coefficient \(3^l\) and coefficient \(D\) at \(g-1\) are coprime.
Its total logarithmic measure is \(l\log 3+m(P_{\mathbb R})\).

For each fixed \(g,t\) we can choose \(l\) so that the roots are simple and no quotient of distinct roots is a root of unity.
Indeed write \(F=X^g+X^{-g}-2-t\) and \(Q=X+X^{-1}\).
At a zero of \(F+aQ\) we have \(Q\ne0\) since the zeros of \(Q\) lie on the circle.
A repeated zero would annul \(F'Q-FQ'\), whose highest term is \((g-1)X^g\), giving only finitely many possible zeros and values of \(a\).
Any torsion quotient \(\omega\ne1\) has degree at most \(d^2\) over \(\mathbb Q\) since the two roots generate a field of degree at most \(d^2\).
There are finitely many such roots of unity by the integral coefficient bounds on their monic minimal polynomials with all roots on the circle.
If \(\omega^g=1\), simultaneous zeros \(x,\omega x\) imply \(Q(x)=Q(\omega x)\), hence \(x^2=\omega^{-1}\), contradicting the absence of circle roots.
Otherwise \(F(X)Q(\omega X)-F(\omega X)Q(X)\) must vanish at \(x\).
It is nonzero at every root \(y\) of \(F\), since \(y^g\) is one of two positive reciprocal numbers of distinct moduli, \(\omega^g y^g\) is neither, and \(Q(y)\ne0\).
Only finitely many values of \(a\) are excluded for each \(\omega\).
The allowed \(D/3^l\) form an infinite set.

Now \(P_{\mathbb R}\equiv(1-X^g)^2\pmod D\) in \(\mathbb Z[1/3][X]\), since \(3\) is invertible modulo \(D\).
The constant term is one, so \(-XP_{\mathbb R}'/P_{\mathbb R}\) reduces as a formal series to \(2gX^g/(1-X^g)\).
Thus \(T=g\) is a trace period modulo \(D\) with \(r_0=d\) and \(r_j=0\) for \(0<j<g\).
Each Fourier weight is \(a_\xi=d/g=2\), so \(k=0\).
Use (2) with \(P_{\mathbb R}\) in place of \(P\), for which the series argument gives \(L\in\mathbb Z[1/3][X]\).
We obtain \(Y=-g(1+X^g)\) and
\[
 S_\delta=1+i(\delta+g/D)+\big(-1-i(\delta-g/D)\big)X^g .
\]
The constant has larger modulus than the other coefficient, so \(m(S_\delta)=\log|c_\delta|\).
Taking \(\delta=\sqrt{g/D}\) makes \(g/(D\delta)=\delta\to0\) and \(\log|c_\delta|\to0\).
Integrating (10) gives \(m(B_+)=m(B_-)\to0\) by nonnegativity at constant one.
We also have \(m(A)=m(P_{\mathbb R})\to0^+\).

Equation (9) holds at each root of \(P_{\mathbb R}\) by simplicity and absence of circle roots.
At \(\xi^g=1\) we have \(DL(\xi)=2gP_{\mathbb R}(\xi)\ne0\).
Hence there is no common factor to remove.
Expanding \(HW-P_{\mathbb R}Y=(1-X^g)XP_{\mathbb R}'+2gX^gP_{\mathbb R}\) at order \(g\) gives
\[
 [X^g]A=-3-t,\qquad
 [X^g]L=\frac{g(-2-t)+2g}{D}=-g/3^b.
\]
The coefficient of \(X^g\) in either \(B_\pm\) has trace \(2(-3-t)\) from \(\mathbb Q(i)\) to \(\mathbb Q\), which is nonintegral at three since \(3\nmid 2D\).
Thus these coefficients fail to be algebraic integers.
The first positive order in \(-XP_{\mathbb R}'/P_{\mathbb R}\) gives \(t_{g-1}=-(g-1)a\).
Thus \((t_{g-1}-r_{g-1})/D=-(g-1)3^{-l}\notin\mathbb Z\), violating the moment condition as well.
This example separates the congruence and the small archimedean measures from the integrality required in (4), (6) and (7).

<a id="limits"></a>
## Which estimate would supply the three lines?

A [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records) is monic and attains the least positive logarithmic measure among nonzero integer polynomials through degree \(d\) with strict improvement over all smaller degrees.
Failure of the unrestricted gap would supply a sequence of these records with \(\mu\to0^+\), eventually satisfying the hypotheses on \(P\) and retaining degree \(d\) under every positive power of a root.
For these inputs the [divergence in C345 v999, (6)](Yin_C_G0345_v999.md#congruence) applies to \(m(H+Y/D)\).
Indeed \(P\nmid H\), \(D\ge g\), the congruence and reversal conditions hold in grade \(T\), and \(H\) has no nontorsion roots.
The expression in (5) allows cancellation between \(H\) and \(-iY/D\).

It would suffice on a subsequence of every hypothetical shrinking record sequence to choose (1) and \(\delta>0\) with
\[
             \delta\to0,\qquad \frac{g}{D\delta}\to0,\qquad
             \sum_{\lambda\in\operatorname{spec}V}\log^+|\lambda|\to0 .
\]
Indeed (4) and (5) would give
\[
 \epsilon_1\le 3\mu+2\log|c_\delta|
         +2\sum_{\lambda\in\operatorname{spec}V}\log^+|\lambda|
         +2\log\left(1+\frac{g}{D\delta}\right)\longrightarrow0,
\]
since \(g/D\to0\) also implies \(\log|c_\delta|\to0\) when \(\delta\to0\).
The unproved step is to obtain a small sum over the eigenvalues from the actual residue data of the records.

For a concrete open test take \(D=5^d\), the least positive trace period \(T\) modulo \(D\), and \(\delta=\sqrt{g/D}\).
For \(j\not\equiv0\pmod T\), let \(u_j\) be the unique representative of \(t_j\) in \([-(D-1)/2,(D-1)/2]\).
Allow \(r_j\in\{u_j-D,u_j,u_j+D\}\), with the same choice at opposite classes and \(r_0=d\).
These choices satisfy \(|r_j|\le3D/2\).
With \(\rho(V)=\max_{\lambda\in\operatorname{spec}V}|\lambda|\), can one obtain
\[
                       k\log^+\rho(V)\longrightarrow0
\]
on a subsequence of every hypothetical shrinking record sequence by using the nonnearest choices?
Equation (6) forces \(k\) to grow.
The eigenvalue count gives \(\sum_{\lambda\in\operatorname{spec}V}\log^+|\lambda|\le k\log^+\rho(V)\), so the proposed estimate would suffice.
Failure of this stronger estimate would leave the sum to be controlled separately.

## Assessment history

### Decision pencil-from-periodic-traces

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:59 |
| status | proved |
| reason | I adopt (1) through (8), the spectrum count, the two checks and the conditional implication after R2829. I checked the coefficient at the end of the period, the simple common zeros, the sign of the initial velocity and the stride estimate including the other roots. The modulus and the period may vary. The rational example loses integrality at three. The proposed estimate on the total logarithmic expansion and the concrete test with three choices remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v1](#statement) | Construction of three lines over the Gaussian integers, eigenvalue formula, necessary estimates and examples. |
| argument | [Representatives](#period) | All periods and the formal expansion at zero. |
| argument | [Division](#division) | Nonzero evaluations and the remaining noncyclotomic roots. |
| argument | [Boundary](#circle) | Comparison of the logarithmic means on the circle. |
| argument | [Matrix](#matrix) | Determinant and leading scalar in (5). |
| argument | [Exterior eigenvalues](#crossings) | Signs of the Fourier weights and stability of the count through collisions. |
| argument | [Variation](#mass) | Forced negative mass and the lower bound on the number of negative weights. |
| argument | [Initial coefficients](#prefix) | Necessary condition up to a fixed multiple of the first discrepancy. |
| argument | [Trace growth](#growth) | Stride choice and exclusion of the nearest representatives in the indicated range. |
| argument | [Quartic](#example) | One common root and two negative weights. |
| argument | [Rational example](#rational) | Small archimedean costs and the remaining denominator at three. |
| argument | [Scope](#limits) | Upper estimate that would supply three lines and the more specific sufficient condition. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Positive alternative of the gap for three normalized lines. |
| dependency | [C147 v295](Yin_C_G0147_v295.md#moments) | Total variation required for integral moments. |
| dependency | [C978 v5](Yin_C_G0978_v5.md#statement) | Absolute coefficient sum for a pair of rows. |
| dependency | [C978 v5](Yin_C_G0978_v5.md#triples) | Application to a comparison with three constants. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Passage to degree preserving records. |
| dependency | [C345 v999](Yin_C_G0345_v999.md#congruence) | Earlier congruence and the different sign in the boundary comparison. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula for the boundary estimate. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors of a monic polynomial. |
| dependency | [MV25](../audits/literature/MV25/Yin_U001.md#mv25-u001) | Theorem K.3 on power sums with repeated bases. |
| support | [C345 v999](Yin_C_G0345_v999.md#boundary) | Method of the positive real part estimate. |
| support | [KS20](../audits/literature/KS20/readme.md#rank-one) | Attribution for the rank one determinant computation. |
| support | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Finite Fourier convention. |
| support | [C147 v139](Yin_C_G0147_v139.md#signs) | Method for counting zeros by varying the residues. |
| support | [C917 v20](Yin_C_G0917_v20.md#determinant) | Radial height convention. |
| support | [C904 v190](Yin_C_G0904_v190.md#phases) | Earlier choice of a stride. |
| support | [C979 v6](Yin_C_G0979_v6.md#real) | Rational perturbation adapted to the specified modulus. |
| review | [R2829](../audits/reviews/Yin_R_G2829_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-pencil-from-periodic-traces)
