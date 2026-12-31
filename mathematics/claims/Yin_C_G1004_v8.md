---
author: Yin
---

# A Mahler gap from the linear coefficient of a differential equation of arbitrary order

<a id="origin"></a>
## The first discrepancy with a rational function

On 30 December 2026 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed it under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [differential equation in S71](../strategies/Yin_S_G0071.md#mechanism) led to the [initial agreement in C1004 v5](Yin_C_G1004_v5.md#statement) with a rational product \(U\) of signed powers of binomials.
The exact equation for \(U\) in that result uses a restriction on the differential order.
Here the first discrepancy determines how many derivatives to keep when clearing denominators.
A geometric estimate for the others allows the order to grow arbitrarily.
The conclusion constrains all coefficients in \(z\) at the same value of the normalized exponent.

<a id="statement"></a>
## A uniform gap and a necessary estimate on shrinking sequences

Use natural logarithms, probability arclength \(\nu\) on the unit circle and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(F(z)=a\prod_j(z-\alpha_j)\ne0\) the [circle formula of Hay59, Part I, Section 1.2](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\int\log|F|\,d\nu=\log|a|+\sum_j\log\max(1,|\alpha_j|).
\]
Roots count with multiplicity and boundary logarithms are taken almost everywhere.
Write \(\|a\|=\sum_j|[z^j]a|\) for a polynomial and \(\theta=z\,d/dz\).

Fix integers \(h\ge0\) and \(\ell\ge1\).
Let \(P\in\mathbb Z[z]\) have degree \(N\ge1\), constant coefficient one, leading coefficient \(1\) or \(-1\) and every root of multiplicity at most \(\ell\).
Consider an equation
\[
 \mathcal L P=0,\qquad
 \mathcal L=\sum_{i=0}^r a_i(z)D^i,\qquad D=\theta/N,\qquad
 \deg a_i\le h,\quad \max_{0\le i\le r}\|a_i\|=1,                    \tag{1}
\]
where \(r\ge1\) is any finite integer and each \(a_i\) is a complex polynomial, possibly zero.
The derivatives act on the argument to their right.

**Uniform gap.**
For every \(0<\kappa\le1\) there is an \(\varepsilon(h,\ell,\kappa)>0\) such that every \(P\) admitting (1) with \(\|a_1\|\ge\kappa\) satisfies
\[
                  m(P)=0\quad\text{or}\quad m(P)\ge\varepsilon(h,\ell,\kappa).
                                                                    \tag{2}
\]
This is uniform in \(N,r\) and the coefficients subject to these conditions.
Reciprocity is unnecessary.

**Necessary estimate.**
Set \(e=\max(1,3h)\) and \(\gamma=1/(12(e+1))\).
Consider any sequence as in (1) with
\[
 N\longrightarrow\infty,\qquad 0<\mu=m(P)\longrightarrow0,\qquad
 \|a_1\|\ge N^{-\gamma},\qquad
 g=\max_{P(\alpha)=0}\big|\log|\alpha|\big|.
\]
We have \(g\le\mu\) since the product of the root moduli is one.
Choose any positive integers \(m=m_N\) with
\(\log N=o(m)\), \(m=N^{o(1)}\) and \(mg=o(\log N)\).
Such a choice is given eventually by the integer part of \(\log N\min(\log N,g^{-1/2})\).
By [C1004 v5, (1)–(3)](Yin_C_G1004_v5.md#statement), eventually there is a product
\[
 U=\prod_{b\mid L}(1-z^b)^{u_b},\qquad u_b\in\mathbb Z,\qquad
 M=\sum_{b\mid L}b|u_b|\ll_{h,\ell}\sqrt{N\log N},\qquad
 P-U\in z^{m-2e+1}\mathbb Z[[z]]
\]
with a fixed positive integer \(L\) depending only on \(h\).
For any such choice put
\[
 H=P/U,\qquad q=\operatorname{ord}_0(H-1),\qquad x=q/N,\qquad
 C_x(z)=\sum_{i=1}^r a_i(z)x^{i-1}.
\]
Then \(q\) is finite and along the sequence
\[
 \boxed{\quad x\longrightarrow0,\qquad
 \|C_x\|\ll_h\frac{M+\log N+qg}{N},\qquad
 q\ge(1-o(1))N\|a_1\|.\quad}                                      \tag{3}
\]
The bound holds eventually with a constant depending only on \(h\).
The threshold for its use may depend on the sequence.
The argument uses the initial agreement in v5 for every \(r\).

<a id="agreement"></a>
## A long agreement with a signed product

We first give the comparison used to bound \(q/N\).
Take any \(P\in\mathbb Z[z]\) of degree \(N\ge1\) with \(P(0)=1\).
Let \(U=U_+/U_-\) with \(U_\pm\in\mathbb Z[z]\) of constant term one and measure zero.
Fix \(0<c\le1\) and \(K\ge0\).
Suppose \(\deg U_++\deg U_-\le KN\) and \(P/U-1\) vanishes through degree \(s-1\) for some integer \(s\ge cN\), allowing \(P=U\).
Then
\[
 \int\big|\log|P/U|\big|\,d\nu\ll_{c,K}1+m(P),\qquad
 m(P)=0\quad\text{or}\quad m(P)\ge\eta(c,K)>0.                     \tag{4}
\]

Indeed take \(X=PU_-\), \(Y=U_+\) and \(d=\max(N,\deg X,\deg Y)\).
We have
\[
 z^s\mid X-Y,\qquad s\ge\frac{c}{1+K}d,\qquad
 m(X)+m(Y)=m(P),\qquad X(0)=Y(0)=1.
\]
Use [C345 v961, (1)–(2)](Yin_C_G0345_v961.md#statement) for \(X,Y\) with both approximating polynomials equal to one, so their joint height is zero.
The [integral case](Yin_C_G0345_v961.md#integer) permits common factors.
Its joint height bound and the identity
\[
 2\int\log\max(|X|,|Y|)\,d\nu
       =m(P)+\int\big|\log|P/U|\big|\,d\nu
\]
give the first assertion.
For \(m(P)\) below the positive threshold in (2) there, \(X/Y\) is a finite product of integer powers of binomials \(1-z^j\) with \(j\ge1\).
Its mean log modulus is zero, and this mean equals \(m(X)-m(Y)=m(P)\).
This proves (4).

The earlier reviews [R2167](../audits/reviews/Yin_R_G2167_v1.md#finding) and [R2168](../audits/reviews/Yin_R_G2168_v1.md#finding) cover C345 v961, including its integral case.
Applying that result as above gives a shorter alternative proof of [C1004 v4, (4)](Yin_C_G1004_v4.md#statement).
In v4 separate the positive and negative binomial powers to form \(U_+,U_-\).
Their degree sum is at most \(A\sqrt N\log N\le K_A N\) for a fixed \(K_A\), and the order is at least \(N/A\).
Thus (4) here applies with \(c=1/A\) and \(m(P)\le1\).
The extra circle maximum and rational approximation hypotheses used in the proof of v4 can be omitted for that conclusion.

For (3) the same separation gives degree sum \(M=o(N)\).
Since \(\mu>0\), equality \(P=U\) is impossible by the circle formula.
We have \(q\ge m-2e+1\) since \(U(0)=1\), so \(\log N=o(q)\).
A subsequence with \(q\ge cN\) for a fixed \(0<c\le1\) would satisfy (4) with \(K=1\) eventually, contradicting \(\mu\to0^+\).
This proves \(x\to0\).

<a id="tail"></a>
## Clearing denominators through a chosen order

For \(1/4\le\rho\le1/2\) and a positive integer \(n\), put
\[
 |F|_{\rho,n}=\sum_{0\le j<n}|[z^j]F|\,\rho^j,\qquad
 |F|_\rho=\sum_{j\ge0}|[z^j]F|\,\rho^j
\]
using the second norm for polynomials or absolutely convergent series.
The first is a submultiplicative norm modulo \(z^n\) by coefficient convolution.
Both \(D\) and multiplication by any power series preserve the ideal \((z^n)\).
All bounds below are uniform for these \(\rho\).

Conjugating \(D\) by multiplication by \(U\) gives
\[
 S(F)=U^{-1}D(UF)=DF+tF,\qquad
 t=\frac{\theta U}{NU}=-\frac1N\sum_{b\mid L}\frac{b u_b z^b}{1-z^b}.
\]
Thus \(|t|_\rho\le M/N\) since \(\rho^b/(1-\rho^b)\le1\).
Write
\[
 B=\sum_{i=0}^r a_i S^i,\qquad R=B(1),\qquad \lambda=(2q+M)/N=o(1).
\]
We have \(BH=U^{-1}\mathcal LP=0\) and \(R\in z^q\mathbb C[[z]]\) because \(H-1\) belongs to that ideal.
On series modulo \(z^{2q}\), \(D\) has norm at most \(2q/N\), hence \(S\) has norm at most \(\lambda\).
In particular \(|S^i(1)|_{\rho,2q}\le\lambda^i\).

Let \(E=1-z^L\) and \(k=\lfloor(q-h-1)/L\rfloor\), which is positive eventually.
As in the [denominator calculation in C1004 v5](Yin_C_G1004_v5.md#solution), \(V_i=E^i S^i(1)\) is a polynomial of degree at most \(iL\).
Indeed \(Et\) is a polynomial of degree at most \(L\) since every \(b\) divides \(L\).
Starting with \(V_0=1\), use
\[
 V_{i+1}=E D V_i-i(DE)V_i+(Et)V_i .
\]
It follows that \(E^k\sum_{0\le i\le\min(k,r)}a_i S^i(1)\) has degree at most \(h+kL<q\).
All coefficients of \(E^kR\) below \(q\) vanish.
Those at indices from \(q\) to \(2q-1\) therefore come entirely from the terms \(i>k\) after multiplication by \(E^k\).
The latter sum is empty if \(r\le k\).

Since \(|a_i|_\rho\le1\), \(|E^k|_\rho\le2^k\) and \(|E^{-k}|_\rho\le(1-\rho^L)^{-k}\le2^k\), we obtain
\[
 \begin{aligned}
 |E^kR|_{\rho,2q}&\le 2^k\lambda^{k+1}/(1-\lambda),\\
 |z^{-q}R|_{\rho,q}
    &=\rho^{-q}|R|_{\rho,2q}
      \le \rho^{-q}4^k\lambda^{k+1}/(1-\lambda)
      =o(N^{-A})\qquad(A>0\ \text{fixed}).
 \end{aligned}                                                      \tag{5}
\]
Indeed the logarithm of the upper bound divided by \(q\) tends to \(-\infty\), since \(k/q\to1/L\) and \(\lambda\to0\).
Now use \(\log N=o(q)\).
This estimate allows any finite number of derivatives above \(k\).

<a id="window"></a>
## The next \(q\) coefficients after the agreement

Write \(H=1+z^qY\) and put
\[
 W=(D+x)Y,\qquad S_x=S+x,\qquad
 \omega=\frac{M+\log N+qg}{N}.
\]
Both \(U\) and \(1/U\) have integral series at zero by the geometric series for each reciprocal binomial.
Thus \(Y(0)\) is a nonzero integer.
In the rest of the proof write \(|F|_* = |F|_{\rho,q}\).
We have
\[
                         |W|_*\ge |W(0)|=x|Y(0)|\ge x.               \tag{6}
\]

Write \(w_j=[z^j]W\).
The formal identity \(\log H\equiv z^qY\bmod z^{2q}\) and \(P(z)=\prod_\alpha(1-z/\alpha)\) give, for \(0\le j<q\),
\[
 w_j=\frac{q+j}{N}[z^{q+j}]\log H
     =\frac1N\left(-\sum_{P(\alpha)=0}\alpha^{-(q+j)}
                     +\sum_{\substack{b\mid L\\ b\mid q+j}}b u_b\right).
\]
Hence \(|w_j|\le \exp(2qg)+M/N\le2\exp(2qg)\) eventually.
Set \(J=\lceil12(\log N+qg)\rceil\).
We have \(J=o(q)\) since \(\log N=o(q)\) and \(g\le\mu\to0\).
The coefficient tail satisfies
\[
 \sum_{J\le j<q}|w_j|\rho^j\le4\exp(2qg)2^{-J}\ll N^{-8},            \tag{7}
\]
as \(12\log2>8\).
For \(j<J\) the multiplier of \(D\) is bounded by \(J/N\), and for \(J\le j<q\) it is at most one eventually.
Equations (6)–(7) and \(x\ge1/N\) give
\[
 |DW|_*\le (J/N)|W|_*+O(N^{-8})\ll\frac{\log N+qg}{N}|W|_*,
 \qquad |SW|_*\ll\omega |W|_*.                                     \tag{8}
\]

<a id="powers"></a>
## Estimating all derivative orders in the same norm

The identity \(S(z^qF)=z^q S_xF\) gives
\[
 \sum_{i=0}^r a_i S_x^iY=-z^{-q}R,\qquad
 \sum_{i=0}^r a_i (S^i(1))Y=RY\equiv0\bmod z^q.
\]
For \(i\ge1\) define
\[
 \Delta_i=S_x^iY-(S^i(1))Y-x^{i-1}W .
\]
The product rule \(S_x(FY)=(SF)Y+FW\) yields \(\Delta_1=0\) and
\[
 \Delta_{i+1}=S_x\Delta_i+x^{i-1}SW+(S^i(1))W.
\]
On series modulo \(z^q\), \(S_x\) has norm at most \(q/N+M/N+x=\lambda\).
Also \(|S^i(1)|_*\le\lambda^{i-1}M/N\) for \(i\ge1\), by \(S(1)=t\).
Since \(x\le\lambda\), (8) and induction give
\[
 |\Delta_i|_*\le C(i-1)\lambda^{i-2}\omega |W|_*
                 \qquad(i\ge2)
\]
for an absolute \(C\).
The infinite sum of \((i-1)\lambda^{i-2}\) from \(i=2\) is \((1-\lambda)^{-2}\), bounded eventually.
Subtract the two displayed identities for the sums over \(i\) modulo \(z^q\).
The \(i=0\) terms cancel, so
\[
 |C_xW|_*\le |z^{-q}R|_*+\sum_{i=1}^r |a_i|_\rho|\Delta_i|_*
                    \ll \omega |W|_* .                              \tag{9}
\]
Here (5) with \(A=3\) suffices because \(\omega |W|_*\ge(\log N)/N^2\).

<a id="product"></a>
## Recovering the polynomial from the truncated product

If \(C_x=0\) the norm estimate in (3) holds immediately.
Otherwise choose \(\rho\in[1/4,1/2]\) at distance at least \(\delta_h=1/(16(h+1))\) from the modulus of every root of \(C_x\).
The excluded intervals have total length at most \(2h\delta_h<1/4\).
For a root \(\beta\) and any polynomial \(F\), the reverse triangle inequality gives
\[
 |(z-\beta)F|_\rho\ge\big|\rho-|\beta|\big|\,|F|_\rho
                 \ge (\delta_h/2)(1+|\beta|)|F|_\rho .
\]
For \(|\beta|\le1\) use the choice of \(\rho\), and for \(|\beta|\ge1\) use \(|\beta|-\rho\ge|\beta|/2\).
Factor \(C_x\) with leading coefficient \(a\).
Since \(\|C_x\|\le |a|\prod_\beta(1+|\beta|)\), iteration gives
\[
 |C_xF|_\rho\ge(\delta_h/2)^h\|C_x\|\,|F|_\rho .
\]
The bound includes a constant \(C_x\) by the empty product.

Take \(F=\sum_{0\le j<q}w_jz^j\), so \(|F|_\rho=|W|_*\).
Only the terms of \(F\) with \(j\ge q-h\) can contribute to the coefficients of \(C_xF\) omitted in (9).
Since \(q-h\ge J\) eventually, (7) gives
\[
 |C_xF|_\rho\le |C_xW|_*+
                \|C_x\|\sum_{q-h\le j<q}|w_j|\rho^j
          \le |C_xW|_*+O(N^{-8})\|C_x\|.
\]
For \(h=0\) the sum is empty.
By (6) the last error is at most \(\tfrac12(\delta_h/2)^h\|C_x\|\,|W|_*\) eventually.
Use (9) and divide by the positive \(|W|_*\) to obtain the norm bound in (3).

<a id="gap"></a>
## The lower bound on the first discrepancy and the uniform gap

By (1) and the norm bound just obtained,
\[
 \|a_1\|\le\|C_x\|+\sum_{i=2}^r x^{i-1}
       \le O_h\left(\frac{M+\log N}{N}+xg\right)+\frac{x}{1-x}.
\]
Since \(\gamma<1/2\), the bound on \(M\) and \(\|a_1\|\ge N^{-\gamma}\) give \((M+\log N)/N=o(\|a_1\|)\).
Also \(g\to0\) and \(x\to0\).
Absorbing the first error gives \(x\ge(1-o(1))\|a_1\|\), completing (3).

If (2) fails for fixed \(h,\ell,\kappa\), take a sequence of positive measures tending to zero with \(\|a_1\|\ge\kappa\).
The degrees tend to infinity because for bounded \(N\) and \(m(P)\le1\) the elementary symmetric functions bound \(|[z^{N-j}]P|\) by \(\binom Nj\exp(1)\), leaving finitely many integer polynomials.
Eventually \(\kappa\ge N^{-\gamma}\), so (3) applies.
The inequalities \(x\to0\) and \(x\ge(1-o(1))\kappa\) contradict each other.
This proves (2) for the stated fixed parameters.

<a id="signed"></a>
## Corollary on signed multiplicities at roots of unity

There is a separate way to verify the degree condition in (4) from the initial moments.
Here let \(P\) be a real monic polynomial of degree \(N\ge1\) with \(P(z)=z^NP(1/z)\).
Write \(\mu=m(P)\) and take any
\[
 U=\prod_{b\mid L}(1-z^b)^{u_b},\qquad L\ge1,\qquad u_b\in\mathbb Z,
 \qquad P/U-1\in z^s\mathbb R[[z]],\qquad s>L
\]
with integers \(L,s\).
Let \(k_\xi=\operatorname{ord}_\xi U\) for \(\xi^L=1\), counting poles negatively.
Then
\[
 \boxed{\qquad \sum_{\xi^L=1}|k_\xi|\le 3N+3(\exp(L\mu)-1).\qquad}  \tag{10}
\]
In particular, for integral \(P\), fixed \(0<c\le1\) and \(B_0\ge1\), both conclusions of (4) hold with constants depending only on \(c,B_0\) if \(s\ge cN\) and \(\exp(L\mu)\le B_0N\).
This permits \(L\) to vary.

To prove (10), put \(s_0=\sum_\xi k_\xi\).
The constant term of \(P\) is one.
Comparing the formal logarithms of \(P\) and \(U=\prod_\xi(1-z/\xi)^{k_\xi}\) gives
\[
 \sum_\alpha\alpha^{-j}=\sum_\xi k_\xi\xi^{-j}\qquad(1\le j\le L).
\]
Here \(\alpha\) runs through the roots of \(P\).
The same identities hold for \(-L\le j\le-1\) by inversion of both root lists, since \(P\) is reciprocal and \(k_{\xi^{-1}}=k_\xi\).
At \(j=0\) the two sums are \(N\) and \(s_0\).

Use the Laurent polynomial for the [Fejér kernel of C1004 v4](Yin_C_G1004_v4.md#kernels),
\[
 F_L(w)=L^{-1}\sum_{a,b=0}^{L-1} w^{a-b}
       =L^{-1}w^{1-L}\left(\sum_{a=0}^{L-1}w^a\right)^2
                  \qquad(w\ne0).
\]
On the circle this is the squared modulus of the geometric sum divided by \(L\).
For \(L\ge2\) the normalization corresponds to multiplying the identity in [Smy08, Section 4.1, p. 325, display before (10)](../audits/literature/Smy08/Yin_U001.md#smy08-u001) by two with \(K=L-1\).
For \(L=1\) we have \(F_1=1\) directly.
The finite sum has constant coefficient one and takes value \(L\) at one and zero at every other \(L\)-th root.
Thus at \(\xi^L=1\) the moments through \(L-1\) give
\[
                 \sum_\alpha F_L(\xi/\alpha)=N-s_0+Lk_\xi .
\]
For \(v=|\alpha|^{-1}\), taking the modulus in the squared sum and averaging over \(\xi\) gives
\[
 \frac1L\sum_{\xi^L=1}|F_L(\xi/\alpha)|
       =\frac1L\sum_{a=0}^{L-1} v^{2a-L+1}
       \le \exp\big(L\big|\log|\alpha|\big|\big).
\]
Indeed the mixed terms of the squared modulus vanish because the average of \(\xi^{a-b}\) is zero for \(0<|a-b|<L\).

The sums of the positive and negative logarithmic depths of the roots of \(P\) are both \(\mu\).
For nonnegative \(d_j\) one has \(\sum_j(\exp(Ld_j)-1)\le\exp(L\sum_jd_j)-1\) by multiplying out the factors \(1+(\exp(Ld_j)-1)\).
Apply this separately to both lists of depths.
The sum over \(\alpha\) of the last exponential bound is at most \(N+2(\exp(L\mu)-1)\).
At \(j=L\) the moment identity gives \(|s_0|\le\sum_\alpha|\alpha|^{-L}\le N+\exp(L\mu)-1\) using only the interior depths.
Consequently
\[
 \sum_\xi|k_\xi|
 \le |N-s_0|+\frac1L\sum_{\xi^L=1}\sum_\alpha|F_L(\xi/\alpha)|
 \le 3N+3(\exp(L\mu)-1).
\]

For the integral consequence, first separate positive and negative exponents and then divide both polynomials by their common factor of constant term one.
The two quotients are integral by [Gauss's lemma, Hun74, Lemma III.6.11](../audits/literature/Hun74/readme.md#primitive-products).
Indeed a primitive integral greatest common divisor divides each polynomial integrally, and its constant coefficient divides one, so its sign can be fixed as required.
The quotients still have measure zero since the original products and the common factor have only circle roots and constant term one.
Their degree sum is \(\sum_\xi|k_\xi|\), which is at most \(3(1+B_0)N\).
Apply (4) with \(K=3(1+B_0)\).

The inequality \(s>L\) supplies the moment that controls \(s_0\).
At \(s=L\) the choice \(P=1+z^L\), \(U=(1-z^L)^t\) for arbitrary positive integers \(t\) has \(\operatorname{ord}_0(P/U-1)=L\), \(\mu=0\) and \(\sum_\xi|k_\xi|=Lt\).
Thus the multiplicity bound fails at that endpoint.

<a id="zero"></a>
## Exact cancellation at measure zero and the remaining question

For a fixed \(h\) take \(N=4n+2\) tending to infinity and a positive multiple \(k\) of four with \(k\sim N^{1-\gamma/2}\).
Eventually \(k<N/2\).
Set
\[
       P=(1+z^k)(1+z^{N-k}),\qquad U=1,\qquad q=k,\qquad x=k/N .
\]
This polynomial is monic, integral, reciprocal and of measure zero.
Each binomial has simple roots.
A common root \(\zeta\) would satisfy \(\zeta^N=1\), so \(\zeta^2\) would have odd order.
This contradicts \((\zeta^2)^{k/2}=-1\).
Thus \(P\) is squarefree.
It has the indicated initial agreement even for \(m=\lfloor(\log N)^2\rfloor\) in the conditions of v5.

The operator in (1) with constant coefficients given by the polynomial
\[
 \sum_{i=0}^4 a_i T^i
 =\tfrac12 T(T-x)(T-1+x)(T-1)
 =\tfrac12\big(T^4-2T^3+(1+x(1-x))T^2-x(1-x)T\big)
\]
kills \(P\) because its four normalized exponents are the four displayed roots.
The maximum coefficient norm is one and \(\|a_1\|=x(1-x)/2\ge N^{-\gamma}\) eventually.
We have \(C_x=0\) exactly since \(x>0\) is a root and \(a_0=0\).
This example realizes simultaneous cancellation with \(q=o(N)\) and a vanishing normalized linear coefficient.

The proof of (2) uses the fixed lower bound on \(\|a_1\|\).
For shrinking positive measures, (3) leaves open the possibility of simultaneous small values of the coefficients of \(C_x\) when \(\|a_1\|\to0\).
The argument also leaves open the [existence of suitable equations on general records](../strategies/Yin_S_G0071.md#extent).

## Assessment history

### Decision arbitrary-order

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:25 |
| status | proved |
| reason | I adopt (1)–(10) and the two boundary checks after R2980. I checked the cutoff after clearing the denominator, the two uses of the weighted coefficient norm, the omitted highest coefficients and the dependence on the lower bound for the linear coefficient. For the attribution left by R2980 I checked the rendered Smy08 preprint p. 325. In the display before (10) the squared sum has prefactor 1 divided by twice the length, so doubling with K equal to L minus one gives the normalization used here. The proof of the identity is local. The uniform bound assumes fixed coefficient degree, bounded root multiplicities and a fixed positive lower bound for the normalized linear coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v8](#statement) | An arbitrary order gap under the linear coefficient threshold, a necessary estimate at the first discrepancy and a bound on signed grid multiplicities. |
| argument | [Initial agreement](#agreement) | Comparison using a fixed fraction of the degree. |
| argument | [High derivatives](#tail) | Uniform estimate on the terms omitted in the finite clearing. |
| argument | [First discrepancy](#window) | Truncation and the weighted sum of the derivatives. |
| argument | [All orders](#powers) | Controlling the replacement of the Euler operator by the scaled index. |
| argument | [Multiplication](#product) | Recovering the norm of the polynomial with the omitted terms accounted for. |
| argument | [Gap](#gap) | Final lower bound for the order of agreement. |
| argument | [Signed orders](#signed) | Multiplicity budget from the Laurent kernel. |
| argument | [Boundary](#zero) | Examples at zero measure. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#statement) | Finite recovery and exponent bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#statement) | Proportional agreement and the integral extension. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#integer) | Cancellation of the nontorsion factors. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#solution) | Degree of the cleared part. |
| dependency | [C1004 v4](Yin_C_G1004_v4.md#kernels) | Fejér kernel normalization. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Attribution of the doubled identity on p. 325. |
| support | [C1004 v4](Yin_C_G1004_v4.md#statement) | Earlier boundary approximation test. |
| review | [R2980](../audits/reviews/Yin_R_G2980_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-order)
