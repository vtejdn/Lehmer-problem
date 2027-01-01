---
author: Yin
---

# Integral radical expansions with a squarefree first numerator or a prescribed cube divisor

<a id="origin"></a>
## Prescribing a factor while keeping the circle estimates

On 1 January 2027 UTC the coordinating researcher for Sheng Yin proposed both constructions for [S95](../strategies/Yin_S_G0095.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I developed this candidate as a research delegate for Yin.
It is a project deduction from the fixed inputs cited below.
The construction rounds a real Laurent polynomial after division by a prescribed fourth power.
A constant added after the division by \(P^n\) controls positivity and simplicity of the auxiliary polynomial while leaving its differentiated quotient unchanged.

<a id="statement"></a>
## Two choices for the same polynomial and parameters

Use natural logarithms and probability arclength \(\nu\) on the unit circle as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(\log^+x=\log\max(1,x)\) for \(x\ge0\) and \(I(f)=\int\log^+|f|\,d\nu\), omitting finite pole sets.
For nonzero Laurent polynomials use the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m\left(cX^s\prod_i(X-z_i)\right)
 =\int\log\left|cX^s\prod_i(X-z_i)\right|\,d\nu
 =\log|c|+\sum_i\log^+|z_i|.
\]
This counts multiplicities and allows zeros on the circle.
A Laurent monomial \(X^s\) has modulus one there.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of sufficiently large degree \(d=2g\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Take the power of two \(n\) and the integer \(k\) determined by
\[
 \begin{gathered}
 \frac{\log(3d)}{\sqrt\mu}\le n<\frac{2\log(3d)}{\sqrt\mu},
 \qquad q=nd,\qquad M=q^4,\qquad b=\lceil10q\log(2M)\rceil,\\
 k\in\{2dbM,2dbM+1\},\qquad h=k-g\ \text{odd}.
 \end{gathered}
\]
Put \(N=nk,\ m=nh=N-ng,\ p_c=X^{-g}P\) and \(\theta=X\,d/dX\).
The integer \(m\) denotes a shift whenever it occurs without a polynomial argument.

There are two pairs \(L,A\) of monic reciprocal integer polynomials of degrees \(2k,2N\) respectively with constant terms one.
For each pair \(A\) is squarefree over \(\mathbb Q\) and
\[
 L\equiv X^k\pmod{P^n},\qquad
 A\equiv L^n\pmod{2nP^n},\qquad A\equiv X^N\pmod{P^n},
 \qquad A_c=X^{-N}A>0\quad (|X|=1).
 \tag{1}
\]
The congruences hold in \(\mathbb Z[X]\).
The radical \(A^{1/n}\) has a series in \(1+X\mathbb Z[[X]]\) at zero and a series in \(X^{2k}(1+X^{-1}\mathbb Z[[X^{-1}]])\) at infinity.
There is a common branch in the \(P\)-adic completion \(\varprojlim_r(\mathbb Z[X]/(P^r))\) congruent to \(X^k\) modulo \(P^n\).
All three choices come from the same integral series in \((A/L^n-1)/(2n)\), multiplied by \(L\).

Set
\[
 Z=X^{-m}A/P^n=A_c/p_c^n,\qquad G_j=\frac{\theta^j Z}{nZ}\quad(j=1,2),
 \qquad F_1=P\frac{\theta A}{n}-(hP+\theta P)A.
\]
Then \(F_1\in\mathbb Z[X]\) has degree \(2N+d\), constant term \(-h\) and leading coefficient \(h\).
Uniformly in both constructions,
\[
 \begin{aligned}
 m(A)&=n\mu+O(\log q),\\
 I(A^{1/n}/P)&=\frac{m(A)-n\mu}{n}\asymp\frac{\log q}{n},\\
 I\big(nN^{7/2-j}G_j\big)&=O\left(\frac{d\log q}{M}\right)=O(1)
                  \qquad (j=1,2).
 \end{aligned}                                                    \tag{2}
\]
The radical in the integral uses only its modulus.
All constants are absolute.
The middle quantity is \(o(1)\) as \(d\to\infty\) with \(\mu\to0\), in particular along [shrinking strict records as in C1028 v1](Yin_C_G1028_v1.md#support).

In the first pair \(F_1\) is primitive and squarefree, with simple roots at \(1,-1\).
In the second pair there is a monic reciprocal \(D_o\in\mathbb Z[X]\) of degree \(2(d^5+2)\) with constant term one such that
\[
             \gcd(D_o,AP)=1,\qquad m(D_o)\ge\log d,\qquad D_o^3\mid F_1 .
 \tag{3}
\]
For this second pair and any \(B,C\in\mathbb Z[X^{\pm1}]\) for which \(H=P^2(BG_2+CG_1)\) is a nonzero Laurent polynomial over \(\mathbb Q\), one has
\[
           H\in D_o^2\mathbb Z[X^{\pm1}],\qquad
           I(BG_2+CG_1)\ge 2\log d-2\mu .
 \tag{4}
\]

<a id="factor"></a>
## The fourth power and its inverse modulo the prescribed power of \(P\)

Write \(\ell(V)\) for the sum of absolute coefficients of a Laurent polynomial.
We say its radius is at most \(s\) if its exponents lie in \([-s,s]\).
The coefficient sum of a product is bounded by the product of the sums by convolution.
For the first construction put \(u=0,\ D=1,\ e=0\).
For the second, apply [C1025 v5, (1)–(2)](Yin_C_G1025_v5.md#statement) with its \(L=d^5,\ a=b=1,\ A=B=1\), prescribing one coefficient at each end of the free block.
The total length there is \(d^5+2\), so the resulting integer multiple \(F\) of \(P\) is monic of degree \(d^5+1\) with \(F(0)=1\).
In that estimate \(E_1=10d^2\log d/(d^5-2d)=o(1)\) and both Taylor norms are at most \(\exp(\mu)\).
Thus the Euclidean coefficient norm can be taken at most \(3d^{10}\), giving \(\ell(F)\le3d^{10}\sqrt{d^5+2}\le d^{14}\).

Set
\[
 u=F(X)F(1/X)(d+2+X+X^{-1}),\qquad
 D=1+u,\qquad e=d^5+2,\qquad D_o=X^eD.
\]
The symmetric integral Laurent polynomial \(u\) is divisible by \(p_c\) and has coefficients one at its extreme exponents \(\pm e\).
This gives the degree and both ends of \(D_o\).
On the circle \(u\ge d|F|^2\), so integration gives
\[
                 m(D_o)=m(D)\ge\log d+2m(F)\ge\log d.
\]
Here the logarithm of \(|F|\) is integrable and \(F\) is monic.
In either construction \(D\equiv1\bmod p_c\) and \(\ell(D),\ell(u)\le d^{30}\), using \(1+(d+4)d^{28}\le d^{30}\).

Use the polynomial
\[
          \Phi(Y)=\sum_{j=0}^n(-1)^j\binom{j+3}{3}Y^j .
\]
Since \(n\) is even, cancellation of successive coefficients gives
\[
 \frac{d}{dY}\big((1+Y)^4\Phi(Y)\big)
      =(1+Y)^3(n+4)\binom{n+3}{3}Y^n .
\]
The product has constant term one, so \(D^4\Phi(u)\equiv1\bmod p_c^{n+1}\) and \(D^4\Phi(u)\ge1\) on the circle.
We will use
\[
       \ell(D^4)\le q^{120},\qquad
       \ell(D^4\Phi(u))\le d^{120+30n}(n+4)^4\le q^{100n}\le q^q .
 \tag{5}
\]
These inequalities hold for all sufficiently large \(d\), since \(n\ge2,\ n+4\le q\) and \(100n\le q\).

<a id="lift"></a>
## Symmetric interpolation and the two extreme coefficients

Adapt the [kernels in C1025 v6](Yin_C_G1025_v6.md#peaks) to the present \(M,b\) and to multiplicity \(n\).
For \(P(\gamma)=0,\ \gamma=r\omega,\ r>0,\ |\omega|=1\), put
\[
 a_M(z)=\frac1M\sum_{j=0}^{M-1}z^j,\qquad
 V_\gamma=\frac{a_M(X/\omega)a_M(\omega/X)}{a_M(r)a_M(1/r)},\qquad
 K_\gamma=V_\gamma^b,\qquad U=1-\prod_\gamma(1-K_\gamma)^n .
\]
The denominator is at least one by pairing \(r^i/r^j\) with \(r^j/r^i\) in the double sum.
Thus \(\ell(V_\gamma)\le1\) and on the circle its value lies in \([0,1]\) since the numerator is \(|a_M(X/\omega)|^2\).
Conjugation of coefficients and inversion of \(X\) each permute the factors by \(\gamma\mapsto\bar\gamma\).
Consequently \(U\) is real and symmetric with \(0\le U\le1\) on the circle.
Each \(K_\gamma(\gamma)=1\), and the roots of \(P\) are distinct since \(P\) is irreducible in characteristic zero.
It follows that \(U\equiv1\bmod p_c^n\) in the real Laurent ring.
Its radius is at most \(qb(M-1)<N/2\).

Write \(S_s=X^s+X^{-s}\) for positive integers \(s\).
The choices of parameters give
\[
 q^6\le N\le q^7,\qquad
 (n+4)e+ng<k/2,\qquad m=N-q/2 .
 \tag{6}
\]
Indeed \(2qbM\le N\le2qbM+n\) and \(b\) has order \(q\log q\), while \(k\ge20d q^5\log(2M)\) and \(e\le d^5+2\).
Take
\[
 \begin{aligned}
 L_c&=p_c+D^4\big((1-p_c)\Phi(u)+p_c^n S_{k-4e-ng}\big),
       &L&=X^kL_c,\\
 A_{0,c}&=p_c^n\big(1+D^4 S_{m-4e}\big)+D^4\Phi(u)U .
 \end{aligned}                                                    \tag{7}
\]
Both Laurent polynomials are symmetric.
In \(L_c\) the terms outside the summand involving \(S_{k-4e-ng}\) have radius at most \((n+4)e+g<k\).
In \(A_{0,c}\) the last term has radius at most \((n+4)e+N/2<N\).
The terms with \(S_s\) give the extreme coefficients one at \(\pm k,\pm N\) respectively, since \(p_c\) and \(D\) have extreme coefficients one.
Thus \(L\) is integral and reciprocal of degree \(2k\) with both end coefficients one.

Modulo \(p_c^n\), (7) gives \(L_c\equiv1\) integrally and \(A_{0,c}\equiv1\) over the reals.
Modulo \(D^4\) the corresponding residues are \(p_c,p_c^n\).
As \(D^4\) has inverse \(\Phi(u)\) modulo \(p_c^n\), the quotient
\[
                 J_0=\frac{A_{0,c}-L_c^n}{2n p_c^nD^4}
 \tag{8}
\]
is a real Laurent polynomial.
Its symmetry follows by inversion.
The numerator has radius at most \(N-1\) by cancellation at both extremes.
Since the denominator has nonzero coefficients at its extreme exponents \(\pm(ng+4e)\), the radius of \(J_0\) is at most \(N-1-ng-4e=m-4e-1\).
Round its coefficients to nearest integers in symmetric pairs, including one rounding at exponent zero, to obtain \(J\).
We allow the changes to \(J\) specified below within the same radius.

For integer \(t\) define
\[
 T=X^m(D^4J+t),\qquad
 A_c=L_c^n+2n p_c^n(D^4J+t),\qquad
 A=X^N A_c=L^n+2nP^nT .
 \tag{9}
\]
The support of \(T\) lies in \([1,2m-1]\).
Hence \(A\) is integral, monic and reciprocal of degree \(2N\) with constant term one.
The Laurent congruence for \(L_c\) implies \(P^n\mid L-X^k\) in \(\mathbb Z[X]\) because \(X\) is a unit modulo \(P^n\) by \(P(0)=1\).
This gives all congruences in (1).

<a id="branches"></a>
## One series for all three expansions

Use the [integral root test in C858 v4](Yin_C_G0858_v4.md#root-test), including its direct proof of sufficiency and the statement attribution there to PS24, arXiv 2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1–2.
For \(n=2^r\) the only modulus is \(2^{r+1}=2n\).
The witness one gives \(f(Y)=(1+2nY)^{1/n}\in1+Y\mathbb Z[[Y]]\).
Use
\[
                    L f(P^nT/L^n).
 \tag{10}
\]
The argument of \(f\) vanishes at zero and infinity by the support of \(T\) and \(2m+nd=2N\).
Both end coefficients of \(L\) are one, so the two expansions have the asserted integrality and leading terms.
In the \(P\)-adic completion \(L\) is a unit since \(L\equiv X^k\bmod P^n\) and \(X\) is a unit there.
Thus the argument lies in \((P^n)\) and (10) is one series valid simultaneously at all the roots of \(P\), congruent to \(L\) modulo \(P^n\).
In each case its \(n\)-th power equals \(L^n+2nP^nT=A\).

<a id="simple"></a>
## Choosing the coefficients for a primitive squarefree first numerator

In both cases (9) makes \(\theta A/n=L^{n-1}\theta L+2\theta(P^nT)\) integral.
The end coefficients of \(F_1\) are \(-h\) and \(2k-h-d=h\).
Differentiation gives
\[
           F_1=\frac{X^mP^{n+1}}{n}\theta Z,\qquad
           G_1=\frac{F_1}{AP}.
 \tag{11}
\]
Changing \(t\) adds a constant to \(Z\), leaving \(F_1\) fixed.

Take \(D=1\) for the next two choices.
Write \(A_1=[X]A,\ P_1=[X]P\).
Adding \(cS_{m-1}\) to \(J\) changes \(A_1/n\) by \(2c\).
Since \(h\) is odd, choose \(0\le c<h\) so that
\[
         [X]F_1=A_1/n-P_1-h(A_1+P_1)\equiv1\pmod h .
\]
This coefficient and the constant term force primitivity.
Next add \(aS_1\) to \(J\), where \(0\le a\le10N+10\) is an integer.
This preserves \(A_1\) since \(m-1>1\).
It adds \(2na S_1\) to \(Z\), so the change in \(F_1\) is \(2aX^{m-1}P^{n+1}(X^2-1)\).

Inversion fixes \(Z\) and negates \(\theta Z\).
As \(P(\pm1)\ne0\) by irreducibility, \(\theta Z\) vanishes at both fixed points.
We can therefore write
\[
 F_1=(X^2-1)(R+aQ),\qquad
 R=\frac{F_1|_{a=0}}{X^2-1},\qquad Q=2X^{m-1}P^{n+1}.
\]
The polynomials \(R,Q\) are coprime.
Indeed \(F_1(0)=-h\) and \(F_1(\gamma)=-(\theta P)(\gamma)\gamma^N\ne0\) at each root of \(P\) by (1).
Also \(\deg R=2N+d-2\) and \(\deg R-\deg Q=m-1>0\).

For coprime complex polynomials \(R,Q\) with \(\deg R>\deg Q\) and \(Q\ne0\), a multiple root \(z\) of \(R+aQ\) must satisfy
\[
             Q(z)\ne0,\qquad a=-R(z)/Q(z),\qquad
             (R'Q-RQ')(z)=0 .
\]
The last polynomial is nonzero by the degree difference, of degree at most \(\deg R+\deg Q-1\).
Thus fewer than \(2\deg R\) parameters can give a multiple root.
Here \(Q(\pm1)\ne0\), so at most two further values make \(R+aQ\) vanish at either fixed point.
Since \(2(2N+d-2)+2<10N+10\), a permitted \(a\) gives the required squarefree \(F_1\).

<a id="constant"></a>
## A common choice making both auxiliary polynomials squarefree

Keep the rounded \(J\) unchanged in the construction with nonconstant \(D\).
In both cases vary \(t\) over the integers in \([N^{1000},N^{1000}+10N]\).
In (9) the coefficient of \(t\) in \(A\) is \(2nX^mP^n\), of degree \(m+nd<2N\).
The polynomial at \(t=0\) has value one at zero and value \(\gamma^N\) at every root \(\gamma\) of \(P\).
The same multiple root count therefore excludes fewer than \(4N\) values for each construction.
Choose one \(t\) outside both exceptional sets.

<a id="multiple"></a>
## The forced divisor and the cost of removing the extra poles

For nonconstant \(D\), (7) and (9) give
\[
       A_c\equiv (1+2nt)p_c^n\pmod{D^4}.
\]
Since \(D\equiv1\bmod p_c\), the ordinary polynomial \(D_o\) is coprime to \(P\), and the displayed residue makes it coprime to \(A\) over \(\mathbb Q\).
In the Laurent ring with \(P\) inverted we have \(Z-(1+2nt)\in(D^4)\).
Applying \(\theta\) places \(\theta Z\) in \((D^3)\).
By (11), \(D_o^3\mid F_1\) over \(\mathbb Q[X]\) since both \(X\) and \(P\) are coprime to \(D_o\).
Division by the monic \(D_o^3\) has integral quotient, proving (3).

Differentiating (11) in the form \(\theta Z=nX^{-m}P^{-n-1}F_1\) gives
\[
 AH=B\big(P\theta F_1-(mP+(n+1)\theta P)F_1\big)+CPF_1 .
\]
The right side is divisible by \(D_o^2\) in the integer Laurent ring.
For the \(H\) of (4), \(\gcd(D_o,A)=1\) gives \(D_o^2\mid H\) over the rational Laurent ring.
After clearing a monomial, divide the integral right side by the monic \(AD_o^2\) to see that \(H/D_o^2\) is integral.
Thus \(m(H)\ge2m(D_o)\) by the root formula for the nonzero integer quotient.
Integrating the logarithm of \(|H/P^2|\) gives the lower bound \(m(H)-2\mu\) for \(I(BG_2+CG_1)\), proving (4).

<a id="bounds"></a>
## Positivity and estimates away from the root directions

Put \(E_J=J-J_0\) after all the changes to \(J\).
Its radius is at most \(m-4e-1\) and
\[
       \ell(E_J)\le(2N+1)/2+2h+2(10N+10)\le N^2 .
\]
Equations (7)–(9) give the identity
\[
 \begin{aligned}
 Z&=1+2nt+W+V,\\
 W&=D^4(S_{m-4e}+2nE_J),\qquad
 V=D^4\Phi(u)U p_c^{-n}.
 \end{aligned}                                                    \tag{12}
\]
The radius of \(W\) is at most \(m\), and (5)–(6) imply
\[
       \ell(W)\le q^{120}(2+2nN^2)\le N^{24},
       \qquad |\theta^j W|\le N^{24+j}\quad (0\le j\le2)
\]
on the circle, by multiplying each coefficient at exponent \(i\) by \(i^j\) for \(j>0\).
The symmetric Laurent polynomial \(p_c\) is real on the circle, \(n\) is even and \(D^4\Phi(u)U\ge0\).
At every circle point with \(P\ne0\) we therefore have \(V\ge0\) and \(Z\ge1+2nt-N^{24}\ge nt\).
Consequently \(A_c>0\) there, and \(A_c=1\) at the remaining circle points by (1).

Let \(E\) be the union of the arcs of angular radius \(2\pi/M\) about the \(d\) root directions, with \(\delta=\nu(E)\le2d/M\).
For \(0<|v|\le\pi\) we use the elementary inequalities from [C1025 v6](Yin_C_G1025_v6.md#peaks),
\[
       |a_M(e^{iv})|\le\frac{\pi}{M|v|},\qquad
       |e^{iv}-r|\ge |v|/\pi\quad(r>0).
\]
The first follows by summing the progression and using \(|1-e^{iv}|\ge2|v|/\pi\).
For the second, the distance to the nonnegative ray is \(|\sin v|\) through angle \(\pi/2\) and one thereafter.
Off \(E\) we have \(|P|\ge(2/M)^d\) and \(|V_\gamma|\le1/4\).
The radius and coefficient bound for \(V_\gamma\) give \(|\theta^j V_\gamma|\le M^j\) for \(j=1,2\).
Differentiating its \(b\)-th power therefore gives
\[
       |K_\gamma|\le4^{-b},\quad
       |\theta K_\gamma|\le4bM4^{-b},\quad
       |\theta^2 K_\gamma|\le16b^2M^2 4^{-b}.
\]
In the product defining \(1-U\) there are \(q\) factors in \([0,1]\).
Bound \(U\) by the sum of the \(q\) kernel values.
For the second derivative there are \(q\) choices of one factor and \(q(q-1)\) ordered choices of two distinct factors.
Hence off \(E\)
\[
       |U|\le q4^{-b},\qquad
       |\theta U|\le4qbM4^{-b},\qquad
       |\theta^2 U|\le16(qbM)^2 4^{-b}.
\]

Put \(Y=p_c^{-n}\), so \(|Y|\le (M/2)^q\) off \(E\).
Writing
\[
        \lambda=\frac{\theta Y}{Y}=ng-n\sum_\gamma\frac{X}{X-\gamma}
\]
gives \(|\lambda|\le qM\) and \(|\theta\lambda|\le qM^2\), since \(|\gamma|\le1+|X-\gamma|\) and \(|X-\gamma|\ge2/M\).
Using \(\theta^2Y=(\lambda^2+\theta\lambda)Y\) we get \(|\theta^jY|\le2N^2 q^{4q}\) for \(0\le j\le2\).
The corresponding bounds for \(D^4\Phi(u)\) are \(N^2q^q\) by (5) and its radius at most \((n+4)e\).
The product rule for the three factors of \(V\) now gives
\[
     |\theta^j V|\le 300 N^6 q^{5q}4^{-b}\le1
         \quad(0\le j\le2,\ X\notin E,\ |X|=1).
 \tag{13}
\]
Indeed \(qbM\le N/2,\ b\ge40q\log q\) and \(N\le q^7\).
By (12)–(13) and \(Z\ge nt\), off \(E\) we have
\[
       |nN^{7/2-j}G_j|
        \le N^{7/2-j}(N^{24+j}+1)/(nt)<1
        \qquad (j=1,2).
\]

<a id="arcs"></a>
## Integrals on the exceptional arcs

For any \(z\ne0\) and \(0<\epsilon\le1\) the angular distance bound gives
\[
       \int\log^+\frac{\epsilon}{|X-z|}\,d\nu
       \le \frac1\pi\int_0^{\pi\epsilon}\log\frac{\pi\epsilon}{v}\,dv
       =\epsilon .
\]
Using \(\epsilon=\delta\) separately at each root of the monic \(P\) yields
\[
       \int_E\log^+\frac1{|P|}\,d\nu
          \le d\delta(1+\log(1/\delta)).
 \tag{14}
\]
Indeed each positive logarithm is at most \(\log(1/\delta)+\log^+(\delta/|X-\gamma|)\).
By (5), (12) and (13), \(Z\le4nt\) off \(E\) and \(Z\le4nt+q^q|P|^{-n}\) on \(E\) away from the poles.
Thus
\[
 \log(nt)\le\int\log Z\,d\nu
 \le\log(8nt)+\delta q\log q+q\delta(1+\log(1/\delta))
 =O(\log q).
\]
Here \(s(1+\log(1/s))\) increases on \((0,1]\), so the terms involving \(\delta\) are \(O(qd\log q/M)\).
The lower bound has order \(\log q\) by (6) and the range of \(t\).
Since \(Z=|A|/|P|^n\ge1\) almost everywhere on the circle, the integral is both \(m(A)-n\mu\) and \(nI(A^{1/n}/P)\).
This proves the first two estimates of (2).
For the limiting assertion use
\[
              \frac{\log q}{n}
                =\frac{\log d}{n}+\frac{\log n}{n}
                \le\sqrt\mu+\frac{\log n}{n}.
\]
For the record specialization, take monic minimizers at strict decreases of the least positive total logarithmic measure up to degree \(d\), with the minima tending to zero.
We use only the eventual hypotheses on \(P\) in [C1028 v1](Yin_C_G1028_v1.md#statement).
In its reciprocity step [Smy71, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies to the monic irreducible minimizer since its roots are algebraic integers different from zero and one and \(\exp(\mu)\) eventually lies below the real root greater than one of \(X^3-X-1\).
The [inspection of pp. 169–175](../audits/literature/Smy71/Yin_U001.md#smy71-u001) records why the constant endpoint of the coefficient lemma is absent from that application.

For the derivatives put \(s=2N+d\) and take the minimum distance
\[
             \rho(X)=\min\big(1,\min_{(AP)(z)=0}|X-z|\big).
\]
Using \(\epsilon=\delta/s\) in the angular integral gives
\[
 \begin{aligned}
 \log(1/\rho)&\le\log(s/\delta)+
              \sum_{(AP)(z)=0}\log^+\frac{\delta}{s|X-z|},\\
 \int_E\log(1/\rho)\,d\nu&\le\delta(1+\log(s/\delta)).
 \end{aligned}                                                    \tag{15}
\]
All roots here are nonzero and the sum includes multiplicities.
By logarithmic differentiation,
\[
 \Lambda=\frac{\theta Z}{Z}
      =-m+\sum_{A(z)=0}\frac{X}{X-z}
                  -n\sum_{P(\gamma)=0}\frac{X}{X-\gamma}.
\]
On the circle away from these roots, \(|\Lambda|\le4N/\rho\) and \(|\theta\Lambda|\le6N/\rho^2\).
Indeed each differentiated fraction has modulus \(|z|/|X-z|^2\le2/\rho^2\), and \(2N+nd\le3N\).
As \(\theta^2Z/Z=\Lambda^2+\theta\Lambda\), we have
\[
          |nN^{7/2-j}G_j|\le22N^{7/2}\rho^{-j}\qquad(j=1,2).
\]
The positive logarithm vanishes off \(E\).
Integrating on \(E\) by (15) gives \(O(\delta(1+\log N+\log(1/\delta)))=O(d\log q/M)\), as claimed.

<a id="limits"></a>
## What remains after the construction

The bound for the radical tends to zero along shrinking inputs.
If \(\mu\) stays bounded away from zero then \(n\asymp\log d\), so the lower bound \(\log(nt)/n\) stays bounded away from zero as well.
The expansions in (10) prescribe local roots and give no rational \(n\)-th root of \(A\), since a simple zero of \(A\) has order one and \(n>1\).
For the second construction (4) obstructs bounded cost after removal of all extra poles, independently of the degrees of the multipliers.
For the first construction the simplicity of \(F_1\) leaves open the simultaneous choice of integral \(B,C\) removing the extra poles, retaining double poles at the roots of \(P\) and keeping the signed cost bounded.
The unrestricted positive gap and the existence of arbitrarily small positive total measures both remain open.

## Assessment history

### Decision prescribing-critical-multiplicity

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:37 |
| status | proved |
| reason | I accept (1) through (4) after R3308 and R3309. The fourth power and its truncated inverse allow interpolation on both divisors with the same extreme coefficients. The integral root construction and the estimates off the arcs work for both choices. The first gives a primitive squarefree derivative numerator, and the second forces a factor of large measure to at least the third power. Eliminating the additional poles in the second case therefore leaves at least its square for every nonzero integral output as stated. The required dyadic root step was checked directly in view of the older digest discrepancy with R1497. The first case gives no bound on the coefficients needed for the differential combination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v3](#statement) | Two auxiliary constructions with the same integral expansion and circle estimates, the two distinct critical multiplicities and the obstruction for the second family. |
| argument | [Prescribed factor](#factor) | Small multiple with two ends and the positive truncated inverse. |
| argument | [Integer interpolation](#lift) | Divisibility and rounding at the same leading terms. |
| argument | [Formal expansions](#branches) | Integral series at both ends and the common monomial at the original orbit. |
| argument | [First numerator](#simple) | Primitivity and simple roots after the two changes. |
| argument | [Constant choice](#constant) | Squarefreeness of the auxiliary polynomial in both cases. |
| argument | [Repeated divisor](#multiple) | Forced multiplicity and cost at every degree in the second family. |
| argument | [Complement of the arcs](#bounds) | Bounds on the kernels, factors and their derivatives. |
| argument | [Exceptional arcs](#arcs) | Logarithmic singularities and the uniform estimates. |
| argument | [Scope](#limits) | Dependence on the auxiliary construction and on shrinking measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict record hypotheses. |
| dependency | [C1025 v5](Yin_C_G1025_v5.md#statement) | Short multiple with both endpoints prescribed. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#peaks) | Positive kernels at all root directions. |
| dependency | [C858 v4](Yin_C_G0858_v4.md#root-test) | Integral dyadic extraction. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#statement) | Limits on the strict records. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity for small units. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Inspection scope and coefficient convention. |
| review | [R3308](../audits/reviews/Yin_R_G3308_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3309](../audits/reviews/Yin_R_G3309_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-prescribing-critical-multiplicity)
