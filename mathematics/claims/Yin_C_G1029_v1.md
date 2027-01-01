---
author: Yin
---

# Integral radical expansions and the height of a differential expression after cancellation

<a id="origin"></a>
## Prescribing the values at the original poles

On 1 January 2027 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the argument on assignment for [S95](../strategies/Yin_S_G0095.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [weighted construction in C933 v213](Yin_C_G0933_v213.md#statement) allows a numerator avoiding \(P\) over the denominator \(P^n\).
Here I prescribe a monomial modulo \(P^n\) and use the [kernels in C1025 v6](Yin_C_G1025_v6.md#peaks) to control the cost of extracting an integral radical.
Differentiation gives two rational functions with small logarithmic integrals and possible extra poles at the zeros of the radicand.
For some of these lifts the first possible degree for removing the extra poles already permits retention of the whole original orbit.
A choice of reduction at one prime forces a large joint height even at that degree and still gives an obstruction over a longer interval.

<a id="statement"></a>
## The construction and the two height bounds

Use natural logarithms and probability arclength \(\nu\) on the unit circle, as in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(\log^+x=\log\max(1,x)\) for \(x\ge0\).
For a nonzero polynomial use the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 \mathrm m(Q)=\int\log|Q|\,d\nu
     =\log|a|+\sum_i\log^+|\gamma_i|,\qquad
                  Q(X)=a\prod_i(X-\gamma_i).
\]
Count roots with multiplicity and remove monomials at zero without changing the integral.
The logarithms at circle roots are integrable.
Use \(I(f)=\int\log^+|f|\,d\nu\) at one complex embedding, ignoring finite pole sets, and let \(\|B\|_2\) be the Euclidean norm of the coefficients.

Take a monic irreducible reciprocal \(P\in\mathbb Z[X]\) of sufficiently large degree \(d=2g\), with \(P(0)=1\) and \(0<\mu=\mathrm m(P)\le1\).
In particular these hypotheses hold eventually on any shrinking sequence of [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
There the positive minimum through degree \(d\) is strictly smaller than the minimum through degree \(d-1\).
We use only the reduction to such records and their indicated properties, with the [strict nonreciprocal threshold of Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the scope of that argument.

Choose a power of two \(n\) in \([\log(3d)/\sqrt\mu,2\log(3d)/\sqrt\mu]\) and set
\[
 \begin{gathered}
 u=nd,\qquad M=u^4,\qquad b=\lceil10u\log(2M)\rceil,\qquad
 k=2dbM,\qquad N=nk,\qquad m=N-ng,\\
 L=X^k+P^n(1+X^{2k-nd}),\qquad \theta=X\,d/dX,\qquad
 S_i=nN^{7/2-i}\quad(i=1,2).
 \end{gathered}                                                       \tag{1}
\]
Choose any prime \(N^{12}<p<2N^{12}\).
Such a prime exists by [Erd32, pp. 197–198](../audits/literature/Erd32/Yin_U001.md#erd32-u001), used at the inspected statement and endpoint scope.
Bars denote reduction at \(p\).
All implied constants below are absolute.

**Integral polynomials and expansions.**
For every monic reciprocal \(W\in\mathbb F_p[X]\) of degree \(N\) with constant term one and \(W\equiv X^{N/2}\bmod\bar P^n\), there is a monic squarefree reciprocal \(A\in\mathbb Z[X]\) of degree \(2N\) such that
\[
 \begin{gathered}
 A(0)=1,\qquad A\equiv X^N\bmod P^n,\qquad
 A\equiv L^n\bmod 2nP^n,\qquad \bar A=W^2,\\
                         z^{-N}A(z)>0\quad(|z|=1).
 \end{gathered}                                                       \tag{2}
\]
For \(F=A^{1/n}/P\), both \(F(X)\) and \(X^{2k-d}F(1/X)\) have a choice of germ at zero in \(1+X\mathbb Z[[X]]\).
One formal choice of numerator \(A^{1/n}\) over the completion of \(\mathbb Z[X]\) along \((P)\) equals \(X^k\) modulo \(P^n\).
All local branches of \(F\) have a simple pole at every root of \(P\).
The radical has degree \(n\) over \(\mathbb C(X)\).

Put
\[
 Z=\frac{A}{X^mP^n},\qquad G_i=\frac{\theta^i Z}{nZ}\quad(i=1,2).
\]
The functions \(G_i\) are rational and \(AP^iG_i\in\mathbb Z[X]\).
With the common boundary modulus of the branches in the integral of \(F\), the construction gives
\[
 \boxed{\begin{aligned}
 \mathrm m(A)&=n\mu+\log(2npN^4)+O(1),\\
 I(F)&=\frac{\log(2npN^4)+O(1)}{n},\qquad I(S_iG_i)=O(1)\quad(i=1,2).
 \end{aligned}}                                                       \tag{3}
\]
In particular \(I(F)\to0\) when \(\mu\to0\) and \(d\to\infty\).

**Cancellation.**
For polynomials \(B,C\) over a number field \(K\), let
\[
 R=B G_2+C G_1,\qquad Y=P^2R .
\]
Then \(Y\) is a polynomial exactly when
\[
 \boxed{\quad
 A\mid B\big(P\theta^2 A-2(mP+n\theta P)\theta A\big)+CP\theta A .
 \quad}                                                               \tag{4}
\]
In that case integrality of \(B,C\) implies integrality of \(Y\) over the same ring of integers.
A root \(\alpha\) of \(P\) is a double pole of \(R\) precisely when \(B(\alpha)\ne0\).
When \(B(\alpha)=0\), it is a simple pole precisely when \(C(\alpha)\ne(n+1)\alpha B'(\alpha)\).

When (4) holds and \(Y\ne0\), use the [joint torus height of C904 v309](Yin_C_G0904_v309.md#statement) on the given pair, before any common division,
\[
 \begin{aligned}
 H=T(Y,P^2)
  &=\mathbb E_\sigma\int\log\max(|Y^\sigma|,|P|^2)\,d\nu
      +\frac1{[K:\mathbb Q]}\sum_{\mathfrak p}
                    \log\max(1,\|Y\|_{\mathfrak p})\\
  &=2\mu+\mathbb E_\sigma I(R^\sigma)
      +\frac1{[K:\mathbb Q]}\sum_{\mathfrak p}
                    \log\max(1,\|Y\|_{\mathfrak p}).
 \end{aligned}                                                        \tag{5}
\]
The mean counts all complex embeddings including both in a conjugate pair.
The finite norm is the maximum over coefficients, with \(|x|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}x}\) for nonzero \(x\) and \(|0|_{\mathfrak p}=0\).
Monicity and integrality give \(\|P^2\|_{\mathfrak p}=1\).
For the constructed \(A\) in (3), each embedding satisfies
\[
 I(R^\sigma)\le O(1)+
 \tfrac12\log(1+\|B^\sigma\|_2^2/S_2^2)
       +\tfrac12\log(1+\|C^\sigma\|_2^2/S_1^2).                        \tag{6}
\]

**Degrees and obstruction.**
For every squarefree \(W\) as above, any \(A\) in (2) admits no nonzero pair satisfying (4) with both degrees below \(N\).
At degrees at most \(N\) the rational solution space has dimension two and contains an integer pair with \(P\nmid B\).

For each \(P,n,p\) one can choose a single squarefree \(W\) as above with the following further properties for every \(A\) in (2).
Put \(h=\lfloor N/4\rfloor\).
For every integer \(t\ge0\) with \(t+1\le h/32\), over every number field, every nonzero solution pair of (4) with both degrees at most \(N+t\) gives \(R\ne0\).
The height in (5) satisfies
\[
 \boxed{\begin{aligned}
 t=0&\qquad H\ge \frac{\log p}{36}-\frac{\log 2}{18},\\
 t+1\le h/32&\qquad H\ge
             \frac18\log\log\!\left(\frac{N}{t+1}\right)-O(1).
 \end{aligned}}                                                       \tag{7}
\]
The second bound tends to infinity for \(t=o(N)\).
These lower bounds allow arbitrary coefficients in the field, including choices that lose some original poles.
For integral coefficients they bound the mean signed cost through (5).

<a id="lift"></a>
## Rounding in one residue class with a prescribed monomial

For each root \(\gamma=r\omega\) of \(P\), with \(r>0\) and \(|\omega|=1\), use the [real construction of C1025 v6](Yin_C_G1025_v6.md#peaks) with the parameters (1) and a product raised to the \(n\)-th power.
Set
\[
 D_M(z)=M^{-1}\sum_{l=0}^{M-1}z^l,\qquad
 H_\gamma(X)=\frac{D_M(X/\omega)D_M(\omega/X)}
                    {D_M(r)D_M(r^{-1})},\qquad
 K_\gamma=H_\gamma^b,\qquad U=1-\prod_\gamma(1-K_\gamma)^n .
\]
The two real averages in the denominator have product at least one by Cauchy–Schwarz applied to \(r^{l/2},r^{-l/2}\).
Thus \(H_\gamma\) has sum of absolute coefficients at most one, takes the value one at \(\gamma\), and lies in \([0,1]\) on the circle by the squared modulus formula for its numerator.
Conjugating coefficients or replacing \(X\) by \(1/X\) permutes the factors by \(\gamma\mapsto\bar\gamma\).
In particular \(U\) is real, \(U(1/X)=U(X)\) and \(0\le U\le1\) on the circle.
Its exponents have absolute values at most \(ub(M-1)<N/2\).
Every root of \(P\) is simple and nonzero, and \(1-U\) vanishes there to order at least \(n\).

The real polynomial
\[
 A_0=P^n(1+X^{2m})+X^N U
\]
is reciprocal of degree \(2N\) with both endpoints one, since \(nd+2m=2N\).
Also \(L\) is reciprocal of degree \(2k\) with both endpoints one, since \(2k>nd\).
Both \(A_0\) and \(L^n\) have residue \(X^N\) modulo \(P^n\).
Consequently
\[
 J_0=\frac{A_0-L^n}{2nP^n}
\]
is a real polynomial with zero endpoint coefficients at \(0,2m\) and is symmetric about \(m\).
Here and below symmetry follows by reversing the product at the indicated nominal degree and cancelling \(P^n\).
Over \(\mathbb F_p\) the polynomial \((W^2-\bar L^n)/(2n\bar P^n)\) has the same symmetry and zero endpoints by the hypothesis on \(W\) and \(p>2n\).
For each pair of reflected indices, round their common coefficient in \(J_0\) to a nearest integer in the prescribed residue class and use that value at both indices of \(J\).
Round the central coefficient by the same rule and keep the endpoints zero.
The coefficients of \(J-J_0\) have absolute values at most \(p/2\).

For an integer \(\ell\) put
\[
             A=L^n+2nP^n(J+\ell pX^m),\qquad
                     N^4\le\ell\le N^4+4N+2.                         \tag{8}
\]
The summand independent of \(\ell\) is coprime to \(X^mP^n\) by its endpoint and monomial residue.
A repeated zero must therefore be a zero of the derivative of the ratio of these two polynomials and determines \(\ell\) uniquely.
The numerator of that derivative before cancellation has degree at most \(4N-1\), since both polynomial degrees are at most \(2N\).
The ratio has a pole at zero, so the derivative is nonzero.
There are \(4N+3\) choices of \(\ell\), giving a squarefree choice with all congruences in (2).

<a id="circle"></a>
## Positivity and the total logarithmic measure

Write \(P_c=X^{-g}P\) and \(J_c=X^{-m}(J-J_0)\), both real on the circle.
From (8) we obtain
\[
 X^{-N}A=P_c^n V+U,\qquad
 V=2n\ell p+X^m+X^{-m}+2nJ_c,\qquad
 Z=V+U/P_c^n.                                                        \tag{9}
\]
Put \(D=2npN^4\).
The deviation of \(V\) from \(D\) is bounded by \(2np(4N+2)+2+np(2m+1)\), so \(D/2\le V\le2D\) for large \(N\).
We have \(P_c^n=|P|^n\) on the circle since \(n\) is even.
At every circle zero of \(P\) we have \(U=1\).
This gives strict positivity in (2) and \(Z\ge D/2\) wherever it is finite on the circle.

Let \(E\) be the union of the arcs of angular radius \(2\pi/M\) about the directions \(\omega\).
Its mass is \(\delta\le 2d/M\le2u^{-3}\).
We give the derivative estimates off \(E\) together with the bound on \(U\).
For \(0<|s|\le\pi\), summing the geometric progression gives \(|D_M(e^{is})|\le\pi/(M|s|)\).
Also \(|e^{is}-r|\ge |s|/\pi\) by minimizing over the nonnegative ray, with minimum \(|\sin s|\) up to \(\pi/2\) and one thereafter.
Thus on the complement of \(E\) each \(H_\gamma\) is at most \(1/4\) and \(|X-\gamma|\ge2/M\).

The coefficient bound gives \(|\theta^i H_\gamma|\le M^i\) on the circle for \(i=1,2\).
In \(i\) differentiations of the \(b\) factors in \(K_\gamma\) there are \(b^i\) ordered choices and at least \(b-i\) undifferentiated factors.
Off \(E\) we obtain
\[
 |\theta^i K_\gamma|\le (bM)^i4^{i-b}\quad(0\le i\le2),\qquad
 0\le U\le u4^{-b},\qquad
 |\theta^i U|\le (4ubM)^i4^{-b}\quad(i=1,2).
\]
Indeed \(1-\prod(1-K_\gamma)^n\le n\sum K_\gamma\) on the circle.
For positive derivative orders there are \(u^i\) choices in the product and each term differentiates at least one factor, with all untouched factors bounded by one.

Put \(D_0=P_c^{-n}\) off \(E\).
We have \(|D_0|\le(M/2)^u\) and
\[
 \frac{\theta D_0}{D_0}=n\left(g-\sum_\gamma\frac{X}{X-\gamma}\right).
\]
The displayed quotient has modulus at most \(n(g+dM/2)\le uM\).
Its Euler derivative has modulus at most \(nd\,e^\mu M^2/4\le uM^2\) since \(\theta(X/(X-\gamma))=-\gamma X/(X-\gamma)^2\) and \(|\gamma|\le e^\mu\le e<4\).
It follows that \(|\theta^i D_0|\le2(uM)^i(M/2)^u\) for \(0\le i\le2\).
In the product rule for \(UD_0\) we may bound \(|\theta^j U|\) by \(u(4ubM)^j4^{-b}\) also for \(j=0\).
Using \(4ubM+uM\le5ubM\) gives
\[
 |\theta^i(UD_0)|\le 2u(5ubM)^i4^{-b}(M/2)^u\le1
                     \qquad(0\le i\le2)                              \tag{10}
\]
for large \(u\).
The logarithm of \(4^{-b}(M/2)^u\) is at most \(-(10\log4-1)u\log(2M)\), whereas \(b=O(u\log u)\) and \(M=u^4\).

For each root the angular bound gives
\[
 \int_E\log^+(1/|z-\gamma|)\,d\nu
              \le\delta(1+\log(1/\delta)).
\]
Indeed the majorant \(\log(\pi/|s|)\) has its largest integral at this mass on \(|s|\le\pi\delta\), by moving any part outside into the missing part inside.
Therefore \(n\int_E\log^+(1/|P|)\,d\nu\le u\delta(1+\log(1/\delta))=O(u^{-2}\log u)\), using monotonicity in \(\delta\).
On \(E\) we have \(Z\le (2D+1)\max(1,|P|^{-n})\), and elsewhere \(Z\le2D+1\) by (10).
Together with \(Z\ge D/2\) this gives \(\int\log Z\,d\nu=\log D+O(1)\).
Since \(|A|=|P|^n Z\) and \(|F|=Z^{1/n}\) there almost everywhere, the first two formulas of (3) follow.
Now \(N=2ubM=O(u^6\log u)\) and \(p<2N^{12}\), so \(\log D=O(\log u)\).
On a shrinking sequence \(\log d/n\le\sqrt\mu\) and \((\log n)/n\to0\).

<a id="branches"></a>
## Local expansions of the radical

Use the [integral root test in C858 v4](Yin_C_G0858_v4.md#root-test), including its inspection of PS24, arXiv v1, Theorem 1.1 and Proposition 1.2, pp. 1–2, at statement depth.
Here \(n\) is a power of two and \(L(0)=1\) supplies the witness modulo \(2n\).
To see how the same calculation works in the two different completions, set \(J_*=J+\ell pX^m\) and use
\[
       L\sum_{s\ge0}\binom{1/n}{s}(2n)^s
                         (P^n J_*/L^n)^s.                            \tag{11}
\]
The scalar coefficients are integers.
At two the order for \(s>0\) is \(s-\operatorname{ord}_2(s!)\ge1\) by the odd factors \(1-in\) in the numerator and the sum of the floors \(\lfloor s/2^i\rfloor\) for \(i\ge1\).
At any odd prime the recursion for the constant-one root of \(1+2nT\) in a formal variable \(T\) only divides by the unit \(n\).

At zero \(J_*(0)=0\), so (11) gives the constant-one root in \(\mathbb Z[[X]]\), and division by \(P\) preserves this ring.
Reversal of \(A,P\) at degrees \(2N,d\) gives the asserted expansion at the other end.
In the inverse limit of \(\mathbb Z[X]/(P^l)\) for \(l\ge1\), \(X\) is a unit since \(P(0)=1\).
Thus \(L\equiv X^k\bmod P\) is invertible there, by lifting an inverse with a geometric series.
Now the series in (11) converges in this inverse limit and has value \(X^k\bmod P^n\).
At each \(\alpha\) with \(P(\alpha)=0\) it also gives a series in \(X-\alpha\) with algebraic integer coefficients because \(L(\alpha)=\alpha^k\) is a unit.
The analytic choice near \(\alpha\) is obtained by the same binomial series in a sufficiently small disk.
The other branches multiply this choice by \(n\)-th roots of unity.
Their principal parts after division by \(P\) are
\[
             \frac{\zeta\alpha^k}{P'(\alpha)(X-\alpha)},\qquad \zeta^n=1 .
\]
Integrality here concerns the numerator before this local division.

For the numerator there is also a choice on an annulus about the unit circle, using \(X^k\) times the root of \(X^{-N}A\) positive on the circle.
Indeed this Laurent polynomial \(X^{-N}A\) takes values in the right half-plane throughout a sufficiently narrow annulus by (2).
That choice has the prescribed value at the circle roots of \(P\).
For a simple zero \(\beta\) of \(A\), the order of \(F^n\) at \(\beta\) is one.
In a parameter \(s\) with \(X=\beta+s^n\), \(F\) is \(s\) times a unit by extracting the root of a series with nonzero constant term.
The nonzero terms of a relation among \(1,F,\ldots,F^{n-1}\) over \(\mathbb C(X)\) would have distinct orders modulo \(n\), so the least order could not cancel.
This proves degree \(n\) and explains why the local expansions and (3) alone give no rational function of the required height.

<a id="poles"></a>
## Orders of the rational functions and the cancellation equation

Set \(a=m+n\theta P/P\).
Direct differentiation, including the factor \(X^{-m}\), gives
\[
 \begin{aligned}
 nG_1&=\theta A/A-a,\\
 nG_2&=\theta^2 A/A-2a\,\theta A/A+a^2-\theta a,
             &G_2&=\theta G_1+nG_1^2.
 \end{aligned}                                                        \tag{12}
\]
In particular \(G_2\) has at most a simple pole at a zero \(\beta\) of \(A\), with residue
\[
        \frac{\beta}{n}
           \left(1+\frac{\beta A''(\beta)}{A'(\beta)}-2a(\beta)\right).
\]
The residue of \(G_1\) is \(\beta/n\).
In the last expression for \(G_2\) the coefficients of \((X-\beta)^{-2}\) are \(-\beta^2/n\) and \(\beta^2/n\).
A zero residue for \(G_2\) thus means regularity there.

At a root \(\alpha\) of \(P\) we have \(G_1=-\alpha/(X-\alpha)+O(1)\).
The contributions to the double coefficient of \(G_2\) are \(\alpha^2\) and \(n\alpha^2\).
Consequently the double coefficient of \(R\) is \((n+1)\alpha^2 B(\alpha)\).
When \(B(\alpha)=0\) its simple coefficient is \((n+1)\alpha^2B'(\alpha)-\alpha C(\alpha)\).
These calculations give all the stated pole conditions.

Because \(n\mid m\) and \(A\equiv L^n\bmod 2n\), we have \(n\mid\theta A\) coefficientwise.
Thus \(APG_1\) is integral and the last identity in (12) gives integrality of \(A^2P^2G_2\).
The simple pole calculation and monic division by \(A\) give \(AP^2G_2\in\mathbb Z[X]\).
Since \(A\) has simple zeros and \(P\) is nonzero there, (12) gives cancellation at all those zeros exactly when
\[
     B\theta^2 A+(C-2aB)\theta A
\]
vanishes there.
Clearing one factor \(P\), invertible modulo \(A\), gives (4).
There are no other possible finite poles of \(Y\).
In fact \(AY\) is a polynomial with coefficients in the ring generated by the coefficients of \(B,C\) over \(\mathbb Z\).
Division by the monic \(A\) gives \(Y\) in the same polynomial ring when (4) holds, including over any local ring of coefficients.
This also gives compatibility with reduction even if \(A\) acquires repeated roots.

At zero and infinity \(Z\) has poles of order \(m\), so \(G_1\) has respective values \(-m/n,m/n\) and \(G_2\) has value \(m^2/n\) at both.
When (4) holds and \(B,C\) have degrees at most \(l\), the growth of \(P^2R\) at infinity gives \(\deg Y\le l+2d\).
Its endpoint coefficients are
\[
       [X^0]Y=(m/n)(m B_0-C_0),\qquad
       [X^{l+2d}]Y=(m/n)(m B_l+C_l),                                \tag{13}
\]
where subscripts denote coefficients, including zeros.
For integral \(B,C\) each nonzero endpoint forces \(H\ge\log(m/n)\).
Indeed its second factor is a nonzero algebraic integer with absolute norm at least one, and the log modulus of either nonzero endpoint is at most the logarithmic measure at that embedding.
In particular a bounded height would force both endpoints in (13) to vanish as \(k-g\to\infty\).

<a id="estimates"></a>
## The signed circle integrals of the derivatives

Off \(E\) use (9) and (10).
For \(i=1,2\), integrating the monomials on the full circle gives
\[
 \|\theta^i J_c\|_{L^2(\nu)}^2
       \le (p/2)^2(2m+1)m^{2i}.
\]
This is the [full-circle convention of Sha23, top of p. 97](../audits/literature/Sha23/readme.md#fourier-scope), with the mixed terms integrating to zero.
The two monomials of \(V\) contribute at most \(2m^i\) to the norm and the constant disappears.
Thus
\[
 \|\theta^i Z\|_{L^2(E^c,\nu)}\ll npN^{i+1/2},\qquad
 \|S_iG_i\|_{L^2(E^c,\nu)}
       \ll \frac{nN^{7/2-i}\,npN^{i+1/2}}{nD}\ll1 .
\]
The positive logarithm is bounded by the square of the modulus.

On \(E\) let \(\rho(z)\) be the smaller of one and the distance from \(z\) to the nearest zero of \(AP\).
Each term \(z/(z-\lambda)\) of a logarithmic derivative has modulus at most \(1/\rho\) and its Euler derivative has modulus at most \(2/\rho^2\), since \(|\lambda|\le1+|z-\lambda|\).
The lists of \(A\) and \(P\) have sizes \(2N,d\), with weight \(n\) for the latter in \(nG_1\).
Thus (12) gives \(|nG_1|\ll N/\rho\), \(|n\theta G_1|\ll N/\rho^2\) and \(|nG_2|\ll N^2/\rho^2\).
In particular \(\log^+|S_iG_i|\le O(1)+(7/2)\log N+i\log(1/\rho)\).
For \(0<v<1\) the angular estimate used above gives \(\nu\{\rho<v\}\le(2N+d)v\), with no bound needed on the radii of the zeros of \(A\).
Integration of \(\min(\delta,(2N+d)e^{-s})\) for \(s>0\) now gives
\[
       \int_E\log(1/\rho)\,d\nu
        \le \delta\big(1+\log((2N+d)/\delta)\big).
\]
This is \(O(u^{-3}\log u)\) by the bounds on \(\delta,N\).
It completes (3).

At each embedding the triangle inequality gives
\[
 I(R^\sigma)\le\log 2+I(S_2G_2)+I(S_1G_1)
                  +I(B^\sigma/S_2)+I(C^\sigma/S_1).
\]
For a polynomial \(Q\), integration of \(\log^+|Q|\le\tfrac12\log(1+|Q|^2)\) and concavity give \(I(Q)\le\tfrac12\log(1+\|Q\|_2^2)\).
This proves (6).

<a id="degree"></a>
## Reduction at the square and the first feasible degree

Assume that \(W\) is squarefree.
It is coprime to \(\bar P\) by its prescribed residue and \(\bar P(0)=1\).
Squarefreeness and \(W(0)=1\) give \(\gcd(W,\theta W)=1\).
The system (4) is linear over \(\mathbb Z\) after taking the remainder modulo the monic \(A\).
With a degree cap \(l\) its matrix has \(2N\) rows and \(2(l+1)\) columns.
In any extension of \(\mathbb F_p\) its kernel is given by
\[
           \bar B=Wq,\qquad \bar C=-q\theta W+Wr .                    \tag{14}
\]
Indeed, use \(\bar A=W^2\), with
\[
       \theta(W^2)=2W\theta W,\qquad
       \theta^2(W^2)=2(\theta W)^2+2W\theta^2W .
\]
Reduction modulo \(W\) first gives \(2\bar P\bar B(\theta W)^2=0\bmod W\), hence \(W\mid\bar B\).
After substitution and division by \(W\), the remaining condition is \(2\bar P\theta W(q\theta W+\bar C)=0\bmod W\).
This gives (14) in both directions.
For \(l=N+t\), \(t\ge0\), the parameters \(q,r\) have degree at most \(t\), and every such pair works.
For \(l<N\) both entries must vanish.

At \(l=N\) the matrix has rank \(2N\) modulo \(p\), so a maximal minor is invertible over \(\mathbb Z_{(p)}\), the rationals with denominator prime to \(p\).
Solving in the corresponding columns leaves two free coordinates and lifts every modular solution over \(\mathbb F_p\) to this ring.
The rank is also \(2N\) over \(\mathbb Q\), and full column rank below this degree follows from the modular calculation.
Using \(q=1,r=0\) and clearing denominators prime to \(p\) gives an integer pair whose first member reduces to a nonzero scalar times \(W\).
Monic division by \(P\) shows that \(P\nmid B\).
Irreducibility over \(\mathbb Q\) now gives a double pole at every original root.

For integral reduction of any solution at a prime above \(p\), write \(\bar R=\bar Y/\bar P^2\).
Use the same notation for the following expression computed on a modular solution of (14).
In the residue field put \(a_p=m+n\theta\bar P/\bar P\) and
\[
 \begin{split}
 E_1(W)&=2\theta W-a_p W,\\
 E_2(W)&=2\theta^2 W-3a_p\theta W+(a_p^2-\theta a_p)W .
 \end{split}
\]
Then
\[
                     n\bar R=qE_2(W)+rE_1(W).                       \tag{15}
\]
To check the denominator, compute in the rational function field using (12) with \(\bar A=W^2\).
Both \(\bar P\) and \(W\) are nonzero and \(p\nmid n\).
The terms \(2q(\theta W)^2/W\) from \(\bar B\) and \(-2q(\theta W)^2/W\) from \(\bar C\) cancel.
The terms involving \(q a_p\theta W\) have coefficients \(-4\) and \(1\), giving \(-3\).
Reduction gives exactly \(\bar Y/\bar P^2\) by the polynomial identity for \(AY\) following (12).
All these functions are regular at zero, and taking Taylor coefficients there commutes with reduction since \(P(0)=A(0)=1\).

<a id="choice"></a>
## One square for the two finite tests

Write \(s=N-nd\), which is positive and even.
We have \(s/2>h\) since \(N=2ubM\) and \(h=\lfloor N/4\rfloor\).
Use
\[
             W=X^{N/2}+\bar P^n D_1,\qquad
           D_1\in\mathbb F_p[X]\ \text{monic reciprocal of degree }s
\]
with \(D_1(0)=1\).
The coefficients \(w_j=[X^j]W\) for \(1\le j\le h\) may be specified independently because the initial convolution is triangular with diagonal one, and their reflected positions in \(D_1\) are disjoint from these positions.
Temporarily choose \(w_1,\ldots,w_h\) uniformly and independently over \(\mathbb F_p\).

For fixed polynomials \(Q_2,Q_1\) over \(\mathbb F_p\) with constant terms \(q_0,r_0\) not both zero, the coefficient of degree \(j\) in \(Q_2E_2(W)+Q_1E_1(W)\) depends only on \(w_0=1,w_1,\ldots,w_j\).
For \(1\le j\le h\) the coefficient multiplying \(w_j\) is
\[
          q_0(2j^2-3mj+m^2)+r_0(2j-m).                              \tag{16}
\]
Indeed \(a_p(0)=m\) and \((\theta a_p)(0)=0\).
This polynomial in \(j\) is nonzero, since \(p>2\) and its quadratic coefficient is \(2q_0\), with linear coefficient \(2r_0\) if \(q_0=0\).
There are at most two exceptional positions because \(p>h\).
At every other position the output coefficient is uniform conditional on all earlier choices.

**Eight coefficients.**
For each fixed pair of constants \(q,r\) not both zero, apply (16) with \(Q_2=q,Q_1=r\).
The test concerns the coefficients of \((qE_2+rE_1)/n\) at degrees 1 through 8.
Multiplication by \(1/n\) preserves the conditional uniformity.
There are at most \(2\lfloor\sqrt p\rfloor+1\le3\sqrt p\) residues having a representative of absolute value at most \(\sqrt p\).
The probability that all eight coefficients have such representatives is at most \((3/\sqrt p)^6\), by conditioning successively and using the trivial bound at the two possible exceptions.
The union over \(p^2-1\) pairs has probability at most \(3^6/p\).

**Relations of small support.**
Write \(\#Q\) for the number of nonzero coefficients, with \(\#0=0\).
Exclude triples \(Q_2,Q_1,Q_0\) of polynomials of degree at most \(h\) satisfying
\[
 \begin{gathered}
  (Q_2(0),Q_1(0))\ne(0,0),\qquad \#Q_2+\#Q_1+\#Q_0\le h/8,\\
         Q_2E_2(W)+Q_1E_1(W)=Q_0\bmod X^{h+1}.
 \end{gathered}                                                       \tag{17}
\]
For each fixed triple, after dropping the test of its constant coefficient, the probability of agreement is at most \(p^{-h+2}\) by (16).
For a total of \(i\) terms there are at most \((3(h+1)p)^i\) choices by listing the row, the position from 0 to \(h\) and the coefficient of each term.
Since \(3(h+1)\le p\), the sum for \(1\le i\le\lfloor h/8\rfloor\) is at most \(h p^{h/4}<p^{h/3}\) for large \(h\).
The probability of either failure is at most \(3^6/p+p^{-2h/3+2}<1\) for sufficiently large \(d\).
Fix a single successful initial list.

Exclusion of (17) holds over every extension of the residue field.
For any fixed sets of permitted positions the coefficient equations are homogeneous linear equations over \(\mathbb F_p\) in all three rows.
If one of the first two constant coefficients can be nonzero over an extension, normalize it to one.
Elimination then gives a solution over \(\mathbb F_p\) with no increase of support.
The same reasoning gives injectivity over extensions of the map from the constant pair in (15) to the eight coefficients, since the first test excluded a zero vector over \(\mathbb F_p\).

To impose squarefreeness, fill the remaining symmetric coefficients except the middle of \(D_1\).
Varying this middle coefficient adds a scalar multiple of \(X^{s/2}\bar P^n\) to \(W\), leaving the initial list fixed.
The fixed summand and this polynomial are coprime by the constant term and the residue of \(W\) modulo \(\bar P^n\).
Their ratio has a pole of order \(s/2\) at zero, so its derivative is nonzero even in characteristic \(p\) because \(0<s/2<p\).
The derivative numerator has degree at most \(2N-1\).
Each repeated zero would have to be one of its roots and would determine the scalar uniquely.
Since \(p>2N\), some choice gives squarefree \(W\).
Apply (8) with this same \(W\) for both tests.

<a id="reduction"></a>
## Preserving the output and the presentation at the same prime

Take the square just chosen and any \(A\) in (2).
Use a prime \(\mathfrak p\) of the coefficient field above \(p\) and its [integer valuation convention](../audits/literature/BGH21/Yin_U001.md#normalization) as in (5).
Such a prime exists since \(1/p\) is not an algebraic integer and the proper ideal generated by \(p\) is contained in a maximal ideal.
The residue field contains \(\mathbb F_p\).
For a nonzero pair \(B,C\) satisfying (4) with degrees at most \(N+t\), divide both by a nonzero coefficient \(\lambda\) of minimum valuation among the two rows.
The resulting pair \(B_*,C_*\) is integral at \(\mathfrak p\) and has nonzero reduction as a pair.
By linearity the new output is \(R_*=R/\lambda\).
Its numerator \(Y_*=Y/\lambda\) is integral there by monic division.
By (14) the reduced pair gives \(q,r\) of degrees at most \(t\), not both zero.

Suppose \(t+1\le h/32\).
Then \(\bar R_*=\bar Y_*/\bar P^2\ne0\).
Indeed if it vanished, (15) would give a relation with rows \(q,r,0\) of total support at most \(2(t+1)\).
Dividing by the common monomial of the least occupied exponent of \(q,r\) and truncating through \(h\) would contradict (17), since \(E_2,E_1\) are regular at zero.
This also proves \(R\ne0\) before reduction.

Consider any presentation \(R=U_0/V_0\) by nonzero Laurent polynomials over \(K\), allowing common factors.
First multiply \(U_0,V_0\) by the same monomial to clear negative exponents, retaining their names and support sizes.
Use \(U_0/\lambda,V_0\) for \(R_*\) and divide both entries by one nonzero coefficient of minimum valuation in this new pair.
Call the resulting integral polynomials at \(\mathfrak p\) \(U_*,V_*\).
Then
\[
           V_*Y_*=U_*P^2 .
\]
Their reductions are not both zero.
Since \(\bar Y_*\) and \(\bar P^2\) are both nonzero, the identity forces both \(\bar U_*\) and \(\bar V_*\) to be nonzero.
The changes in scalar and monomial here are only for reduction.
All height estimates use \(Y,P^2\) from the initial pair, with no assumption that replacing \(R\) by \(R_*\) preserves this height.

By (15) there is an exact relation in the residue field
\[
       (\bar V_*q)E_2(W)+(\bar V_*r)E_1(W)=n\bar U_* .                 \tag{18}
\]
The two multipliers on the left are not both zero.
Let \(e\) be the smallest exponent in their combined support.
Regularity of \(E_2,E_1\) at zero forces \(X^e\mid n\bar U_*\).
Divide all three rows by \(X^e\), then keep just their terms of degrees \(0,\ldots,h\).
At least one constant term on the left survives.
No discarded term can affect the relation through degree \(h\), because the series of both functions have nonnegative exponents.
The right row may become zero.
The number of retained terms is bounded above by
\[
       (\#q+\#r)\#V_0+\#U_0
          \le 2(t+1)\#V_0+\#U_0 .
\]
Here reduction can delete terms, and each product has at most the product of the two support sizes even when exponents coincide.
The exclusion of (17) thus gives
\[
                    \#U_0+\#V_0>\frac{h}{16(t+1)} .                 \tag{19}
\]

Apply the [one-variable presentation in C904 v309](Yin_C_G0904_v309.md#box) to the nonzero polynomial pair \(Y,P^2\) at height \(H\).
That argument allows common factors and any number field.
It gives a presentation of this very quotient with both supports contained in a set of size \(s_0\) and \(\log(2s_0)\le C_0 e^{8H}\) for an absolute \(C_0\).
As \(h\ge N/5\) for large \(N\), (19) implies
\[
 \log\!\left(\frac{N}{t+1}\right)
       \le\log 80+C_0 e^{8H}
       \le(\log80+C_0)e^{8H}
\]
by (5).
Taking another logarithm proves the second inequality of (7).

<a id="height"></a>
## Descent from eight coefficients at degree \(N\)

Set \(t=0\) and let \(v=([X^j]R)_{1\le j\le8}\).
The rational solution space of (4) maps linearly to a rational subspace \(V_8\) in eight coordinates.
The invertible minor in the [degree calculation](#degree) gives two basis pairs with coefficients in \(\mathbb Z_{(p)}\) by using the two standard choices of free coordinates.
Their reductions form a basis of the modular kernel.
The Taylor map takes these pairs to vectors over \(\mathbb Z_{(p)}\) by (12), the monic divisions above and \(P(0)=1\).
Its two image columns remain independent modulo \(p\) by the eight-coefficient test.
Thus \(V_8\) has dimension two, and every nonzero solution over \(K\) has \(v\ne0\) in the scalar extension of \(V_8\).

For every primitive integer vector in \(V_8\), its coordinates in this basis lie in \(\mathbb Z_{(p)}\), by solving on a two-row minor invertible modulo \(p\).
They cannot both reduce to zero by primitivity.
The reduction is consequently one of the tested vectors for (15), with the division by \(n\) included.
Every such primitive integer vector has maximum modulus greater than \(\sqrt p\).

Let \(h_{\rm coeff}\) denote projective logarithmic height of a vector, using the same normalized sum as in (5) with the maximum of the coordinate moduli at each place.
We claim that
\[
                         h_{\rm coeff}(v)\le9H .                      \tag{20}
\]
Use rows 0 through 8 of the coefficient columns \(X^iP^2\) for \(0\le i\le8\), together with \(Y\).
The first nine columns form a triangular square matrix of determinant one since \(P(0)=1\).
Replacing column \(j\), indexed from zero, by \(Y\) has determinant \([X^j]R\), because solving this truncated system is division by \(P^2\) through degree eight.

Use the [analytic division in C904 v284](Yin_C_G0904_v284.md#rows) for this truncation.
At \(\sigma\), let \(H_\sigma=\int\log\max(|Y^\sigma|,|P|^2)\,d\nu\).
The common zero-free analytic denominator there has value \(e^{H_\sigma}\) at zero and the two divided polynomials have modulus at most one on the open disk.
The same is true of their nonnegative shifts.
Consequently each divided column truncated to nine entries has Euclidean norm at most one by integrating on circles of radius tending to one.
Division on these first nine rows is triangular with diagonal \(e^{-H_\sigma}\).
Every indicated determinant is therefore at most \(e^{9H_\sigma}\) in modulus by orthogonalization.
At a finite prime the corresponding bound is \(\max(1,\|Y\|_{\mathfrak p})^9\) by the determinant expansion.
Taking the normalized sum for the eight coordinates gives (20).

Apply the [rational row descent in C904 v309, (5)–(6)](Yin_C_G0904_v309.md#descent) to \(v\), in a finite Galois extension containing all its conjugates.
The heights are unchanged by extension as in [C904 v309](Yin_C_G0904_v309.md#statement).
Every conjugate lies in the same rational plane, so the rank \(r_0\) of their span satisfies \(1\le r_0\le2\).
The pivot rows in that argument are rational and their heights are at most \(r_0 h_{\rm coeff}(v)+\log(r_0!)\), using the maximal minors before dividing by the pivot minor.
A nonzero such row has a primitive integer representative in \(V_8\) with log maximum modulus at most \(18H+\log 2\).
Comparison with \(\tfrac12\log p\) proves the first inequality of (7).

<a id="limits"></a>
## What a simultaneous choice must supply

Suppose \(B,C\) have algebraic integer coefficients and satisfy (4) with \(B\) nonzero on every root of \(P\).
All roots of \(P\) are nontorsion by irreducibility and \(\mu>0\).
The nonvanishing persists at every embedding since coprimality with \(P\) is preserved.
The only nonzero nontorsion poles are the roots of \(P\), all of order two.
In [C904 v309, (7)](Yin_C_G0904_v309.md#orders) give weight one to this order class, obtaining
\[
                       \mu\gg(1+H)^3 e^{-36H}.
\]
This uses the quantitative order estimate at the [scope checked in R2861](../audits/reviews/Yin_R_G2861_v1.md#finding), independently of the bounded length factor theorem used for the other conclusion there.
In particular a uniform bound for \(\|B^\sigma\|_2/S_2\) and \(\|C^\sigma\|_2/S_1\) at all embeddings on the same integral choices in (3)–(4) would give a bounded \(H\) by (5)–(6).
Such choices along a subsequence of every hypothetical shrinking record sequence would suffice for the gap.

The lifting at degree \(N\) supplies integrality and retention of the orbit without an upper bound for these norms or for \(H\).
For the selected reductions, (7) obstructs even a bounded mean \(I(R^\sigma)\) for integral pairs throughout the stated asymptotic range \(t=o(N)\).
The proof uses the chosen square in (2) for both tests.
It leaves open the simultaneous choice of \(A,B,C\) at other reductions or degrees.

## Assessment history

### Decision local-remainder-needs-qualification

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:33 |
| status | open |
| reason | I withhold adoption of this first proof with its unqualified convention on implied constants. R3304 exhibits an unbounded regular term in the expansion of the first logarithmic derivative at a moving root. R3304 and R3305 verify the construction and the two height tests using only local regularity at that step. This finding concerns the local estimate and does not disprove (2) through (7). The corrected proof with an exact value and the affected interfaces is [C1029 v5](Yin_C_G1029_v5.md#statement). Both reviewers rechecked the integral root test directly because the historical working digest in R1497 did not match the current text. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v1](#statement) | First formulation of the integral radical construction, pole criteria and two obstructions, subject to the issue about a local remainder. |
| argument | [Integral approximation](#lift) | Monomial remainder and selection of squarefree integral lifts. |
| argument | [Boundary values](#circle) | Positivity and total logarithmic measure. |
| argument | [Expansions](#branches) | Local roots of the same polynomial and the radical degree. |
| argument | [Cancellation](#poles) | Equation for the auxiliary poles and the regular term requiring qualification at the original roots. |
| argument | [Signed cost](#estimates) | Control on the arcs and on their complement. |
| argument | [First degree](#degree) | Rank after reduction at the specified square. |
| argument | [Simultaneous choice](#choice) | One square satisfying both modular restrictions. |
| argument | [Common place](#reduction) | Compatibility with a presentation of the output in the same field. |
| argument | [Initial coefficients](#height) | Rational descent of a vector of positive degree coefficients. |
| argument | [Scope](#limits) | Remaining existence and simultaneous cost requirement. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#peaks) | Kernels for an orbit of roots. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima and degree. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity at sufficiently small total measure. |
| dependency | [Erd32](../audits/literature/Erd32/Yin_U001.md#erd32-u001) | Choice of a prime in the indicated interval. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Height and extension convention. |
| dependency | [C858 v4](Yin_C_G0858_v4.md#root-test) | Integral roots at powers of two. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Orthogonality on the full circle. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite and infinite weights. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#box) | Presentation of the output in the same field. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#rows) | Control of short Taylor lists. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#descent) | Rational vectors and maximal minors. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#orders) | Whole pole class with weight one. |
| support | [C933 v213](Yin_C_G0933_v213.md#statement) | Earlier optimized heights at a fixed numerator degree. |
| support | [R2861](../audits/reviews/Yin_R_G2861_v1.md#finding) | Scope of the pole input. |
| review | [R3304](../audits/reviews/Yin_R_G3304_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3305](../audits/reviews/Yin_R_G3305_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-local-remainder-needs-qualification)
