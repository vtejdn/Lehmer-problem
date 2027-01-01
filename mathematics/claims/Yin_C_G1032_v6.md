---
author: Yin
---

# Integral polynomial corrections to a square root on a slit disk

<a id="origin"></a>
## Can a delay give univalence up to the unit circle?

On 1 January 2027 UTC I developed this candidate argument as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked for an integral univalent germ built directly from the input polynomial in the [branch selection strategy](../strategies/Yin_S_G0097.md#criteria).
The [single inverse test of C1032 v5](Yin_C_G1032_v5.md#single) allows the first nonzero coefficient above degree one to occur at a large index.
Multiplying the [integral square root of C1032 v1](Yin_C_G1032_v1.md#trace) by a high power of the variable and adding a simple pole gives univalence on each centered disk whose radius is smaller than the distance to the nearest branch point.
Here I use the area left outside the image of the centered disk to test continuation along almost every radius.
This gives a restriction on the Fourier coefficients of the actual boundary values, even after an arbitrary integral polynomial correction.

<a id="statement"></a>
## The disk construction and the restrictions on the slit domain

Write \(\mathbb D_r=\{|X|<r\}\), \(\mathbb D=\mathbb D_1\) and \(\mathbb T=\{|\zeta|=1\}\).
Use natural logarithms, probability arclength \(d\nu=d\theta/(2\pi)\) on \(\mathbb T\) and the [integral normalization of Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) is
\[
  \mathrm m\left(c\prod_i(X-z_i)\right)
  =\int_{\mathbb T}\log\left|c\prod_i(\zeta-z_i)\right|\,d\nu
  =\log|c|+\sum_i\log\max(1,|z_i|).
\]
It follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing zeros at zero.
It counts multiplicities and includes circle zeros.
Use \(\|\cdot\|_2\) for the norm in \(L^2(\mathbb T,\nu)\), and a superscript \(*\) for radial boundary values.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with \(P(0)=1\), root set \(\Omega\) and \(\mu=\mathrm m(P)>0\).
Assume every positive power of a root has degree \(d\).
Set
\[
 B=\max_{x\in\Omega}\log|x|,\qquad
 P_\ell(X)=\prod_{x\in\Omega}(1-x^\ell X),\qquad
 D=P_2P_4,\qquad H=\sqrt D,\qquad H(0)=1 .
\]
In particular \(0<B\le\mu\).
For an integer \(N\ge1\) put \(t=4B/N\), \(\rho=e^{-t}\) and use the [slits of C1032 v5](Yin_C_G1032_v5.md#slits) in the variable \(X\).
Explicitly, put
\[
 S_N=\{\beta\in\mathbb D:\ \beta^N=x^{-\ell},\ x\in\Omega,\ \ell\in\{2,4\}\},\qquad
 U_N=\mathbb D\setminus\bigcup_{\beta\in S_N}
                   \{s\beta:1\le s<1/|\beta|\}.
\]
Thus \(\mathbb D_\rho\subset U_N\), and \(U_N\) contains the whole open radius in every direction except finitely many.

For any integer \(k\ge0\) and any \(L\in\mathbb Z[X]\) put
\[
 Y(X)=X^kH(X^N),\qquad f(X)=X^{-1}+Y(X)-L(X).
 \tag{1}
\]
The square root is continued from zero in \(U_1\), so (1) is single valued on \(U_N\).
The Laurent coefficients of \(f\) at zero are rational integers.
Univalence means injectivity as a meromorphic map to the sphere, including the value at zero.
For each fixed \(P,N\) and \(0<r<\rho\), the choice \(L=0\) gives univalence on \(\mathbb D_r\) for all sufficiently large \(k\).

**Boundary estimate.**
Write
\[
 f=X^{-1}+a_0+a_1X+h,\qquad
 h=Y-Q=\sum_{j\ge m}a_jX^j,\qquad Q=L+a_0+a_1X,\qquad
 m\ge2,\quad a_m\ne0 .
 \tag{2}
\]
Such an \(m\) always exists.
If \(f\) is univalent on \(U_N\), then
\[
 \boxed{\quad
 m e^{-(2m+2)t}\le1,\qquad
 \|h^*\|_2\le W(t,m)
 :=e^t-1+e^t\sqrt{1/m+t/2+(e^t-1)^2} .\quad}
 \tag{3}
\]
In particular,
\[
 \begin{aligned}
 t\le1/100&\ \Longrightarrow\quad \|h^*\|_2\le(5/2)\sqrt t\le1/4,\\
 t\le1/18&\ \Longrightarrow\quad \|h^*\|_2<1/3 .
 \end{aligned}
 \tag{4}
\]
More generally, take any \(t>0\), set \(\rho=e^{-t}\) and remove finitely many radial slits from points of modulus at least \(\rho\) to the unit circle in \(\mathbb D\).
Then (3) and (4) hold for every univalent meromorphic function on this domain with integral Laurent coefficients, principal part \(X^{-1}\) and nonzero remainder \(h\) of order \(m\ge2\) after subtracting \(X^{-1}+a_0+a_1X\).
The [rational power estimate](#powers) gives a competing lower bound when \(h^q=X^{mq}A/C\) for polynomials \(A,C\) with \(A(0)=C(0)=1\) and an integer \(q\ge1\).
For (1) with \(L=0\), univalence on \(U_N\) is impossible for \(t\le1/100\), including \(k=0,1\).

**Polynomial corrections.**
Define
\[
 b_j=\int_{\mathbb T}H^*(\zeta)\zeta^{-j}\,d\nu,\qquad
 \Delta(P)^2=\sum_{j\in\mathbb Z}\operatorname{dist}(b_j,\mathbb Z)^2.
\]
These numbers \(b_j\) are real and \(0<\Delta(P)<\infty\).
Univalence in (1) on \(U_N\) implies
\[
 \boxed{\quad \Delta(P)\le\|h^*\|_2,\qquad
      t\le1/100\ \Longrightarrow\quad N\Delta(P)^2\le25B .\quad}
 \tag{5}
\]
Whenever \(\|h^*\|_2<1/2\), the only possible \(Q\) is obtained by rounding every Fourier coefficient of \(Y^*\) to the nearest integer, including the negative indices.
All negative indices must round to zero, and the first two Taylor coefficients of \(Q\) must equal those of \(Y\).
For fixed \(P\) only finitely many pairs \((N,k)\) admit any such univalence on \(U_N\), without a restriction on \(t\).
For each pair there are only finitely many such rational integer polynomials \(L\) up to addition of a constant.

**One exterior root.**
If the only root of modulus greater than one is a real \(\alpha>1\), then
\[
             \boxed{\qquad \Delta(P)\ge\frac1{1+e^{4B}} .\qquad}
 \tag{6}
\]
Consequently on any sequence of these inputs with \(\mu\to0\), univalence on \(U_N\) is eventually impossible for every \(N,k,L\).
For the [degree-ten example below](#example) every \(N\ge12\) is excluded.
With \(L=0\) and \(k\ge2\) this example already excludes every \(N\ge2\).

**Coefficient fields.**
The versions with algebraic integers in a number field require simultaneous univalence at every complex embedding on the same domain.
For the general estimate assume that the embedded Laurent series at zero all have such continuations.
Then (3) and (4) hold at each embedding.
For (1) keep \(P\) rational and allow \(L\) to have algebraic integer coefficients.
The conclusions in (5) for \(t\le1/100\), the rounding rule when the remainder norms are all strictly below \(1/2\), the finiteness of the pairs and the exclusions from (6) still hold, even over varying fields.
The [coefficient argument](#rounding) specifies when the normalized polynomial \(Q\) must be rational.

<a id="disk"></a>
## The branch at zero and the effect of a high power

Inversion permutes \(\Omega\), so \(P_\ell\) is the minimal polynomial of \(x^\ell\) for any \(x\in\Omega\).
Indeed the powers of the conjugates are distinct by the degree hypothesis and the product defining \(P_\ell\) has leading coefficient one by reciprocity and \(P(0)=1\).
Here \(d\) is even since the inverse pairs have no fixed points.
The root formula gives \(\mathrm m(P_\ell)=\ell\mu\).
In particular \(P_2,P_4\) are distinct irreducibles, and \(D\) is squarefree.
Since \(D(0)=1\), every zero of \(D(X^N)\) is also simple.
This prevents \(Y\) from being a polynomial and proves the assertion about \(m\) in (2).

The [calculation of C1032 v1 at two](Yin_C_G1032_v1.md#trace) applies directly to these integral products.
It uses \(P_{2\ell}(X^2)=P_\ell(X)P_\ell(-X)\) to obtain \(P_4=P_2+4C\) with \(C\in X\mathbb Z[X]\).
Then \(H=P_2(1+4C/P_2)^{1/2}\) belongs to \(1+X\mathbb Z[[X]]\) by the integral binomial coefficients \(4^j\binom{1/2}{j}\) in that calculation.
This use requires no restriction on the Galois action on blocks of roots.

Each domain \(U_N\) contracts radially to zero.
The cuts remove all zeros of \(D(X^N)\) in \(\mathbb D\), and \(X\in U_N\) implies \(X^N\in U_1\) by the definition of the rays.
An analytic logarithm of \(D\) on \(U_1\) is obtained by integrating \(D'/D\) from zero with initial value zero.
Exponentiating half this logarithm gives the specified \(H\).
Its modulus is bounded by \(\max_{|z|\le1}|D(z)|^{1/2}\).
Along the circle away from the finitely many slit directions and zeros of \(D\), the branch extends locally by the nonvanishing of \(D\).
These facts give bounded radial values almost everywhere and convergence in \(L^2\) by dominated convergence.
Conjugation preserves \(U_1\) and the germ at zero, so \(H^*(\bar\zeta)=\overline{H^*(\zeta)}\) almost everywhere, giving \(b_j\in\mathbb R\).

On \(\mathbb D_\rho\) every \(|x^\ell X^N|\) for \(\ell=2,4\) is at most one, so \(|H(X^N)|\le2^d\).
For each \(|X|<r<\rho\), the function \(Z\mapsto H(Z^N)\) is analytic on a neighborhood of the closed disk of radius \(\rho-r\) about \(X\).
Integrating its Taylor series on that circle against the first negative power of the angular variable bounds its derivative at \(X\) by \(2^d/(\rho-r)\).
Differentiating \(Y\) now gives
\[
 \sup_{|X|<r}|Y'(X)|
       \le 2^d\left(kr^{k-1}+\frac{r^k}{\rho-r}\right)
                 \qquad(k\ge1).
\]
For fixed \(P,N,r\) this tends to zero.
When it is less than \(r^{-2}\), integration along the segment joining distinct nonzero \(X,Z\in\mathbb D_r\) gives
\[
 |Y(X)-Y(Z)|<r^{-2}|X-Z|
              < |X^{-1}-Z^{-1}|.
\]
Zero is the unique pole, proving the disk assertion.
For instance \(r=e^{-2t}\) tends to one along shrinking inputs, with \(k\) chosen after \(P,N,r\).

<a id="area"></a>
## Area available outside the centered disk

Let \(f\) be univalent on a slit disk \(U\) as in the general statement and write its Laurent expansion as in (2).
All coefficients in the next calculation refer to a single embedding.
Let \(dA\) denote planar area.
For \(0<v<\rho\) apply the [signed area calculation in C1032 v5](Yin_C_G1032_v5.md#area) to the image of \(|X|=v\) under \(f\).
The winding number of the image curve about a point off the curve is the number of its preimages inside \(\mathbb D_v\) minus one.
It is zero or minus one and equals minus one throughout \(f(U\cap\{|X|>\rho\})\) by injectivity.
The negative of its area integral is
\[
                 \pi\left(v^{-2}-\sum_{j\ge1}j|a_j|^2v^{2j}\right).
\]
The term \(v^{-2}\) agrees with the [Gro14 correction on printed p. 138 to p. 75, line 10](../audits/literature/Gro14/readme.md#area).
Gro14, pp. 74–75, (6) and (9), gives the classical one-function attribution.
The displayed integral uses the direct proof in C1032 v5.

The area of the indicated image is the integral of \(|f'|^2\) over its preimage.
It is bounded by the last display.
Letting \(v\) increase to \(\rho\) and using monotone convergence for the series gives
\[
 \boxed{\quad |a_1|^2\rho^2+T+J\le\rho^{-2},\qquad
 T=\sum_{j\ge m}j|a_j|^2\rho^{2j},\qquad
 J=\frac1\pi\int_{U\cap\{|X|>\rho\}}|f'(X)|^2\,dA(X).\quad}
 \tag{7}
\]
In particular \(|a_1|\le e^{2t}\) and \(m|a_m|^2\rho^{2m+2}\le1\).
For rational integer coefficients \(|a_m|\ge1\).
For algebraic integer coefficients the first index \(m\) is common to all embeddings.
Multiplying the inequalities for this index over all embeddings uses the squared absolute norm of the nonzero algebraic integer \(a_m\), which is at least one.
Taking the corresponding geometric mean proves the first inequality in (3).

<a id="boundary"></a>
## From the outer annulus to radial boundary values

For almost every \(\zeta\in\mathbb T\) the whole interval \([\rho,1)\zeta\) lies in \(U\), and \(\int_\rho^1|f'(s\zeta)|^2s\,ds<\infty\) by (7).
For \(\rho\le r<R<1\), integration along this interval gives
\[
 |f(R\zeta)-f(r\zeta)|^2
       \le\log(R/r)\int_r^R |f'(s\zeta)|^2s\,ds .
\]
This gives a finite radial limit \(f^*(\zeta)\) almost everywhere.
Let \(R\) tend to one and integrate in \(\zeta\).
The normalization of \(J\) and of \(\nu\) gives
\[
              \|f^*-f(r\,\cdot)\|_2^2\le \tfrac12\log(1/r)J .
 \tag{8}
\]
For \(r=\rho\) the finitely many missing values are immaterial.
By orthogonality on smaller circles and (7),
\[
             \|h(\rho\,\cdot)\|_2^2
              \le\sum_{j\ge m}|a_j|^2\rho^{2j}\le T/m .
\]
Indeed the integrals on each smaller circle are given by the convergent Taylor series, and passage to the limit uses the pointwise radial values at \(\rho\) off the slit directions and the lower limit inequality for nonnegative integrands.

Subtracting the pole and the linear term in (8) costs at most \(\rho^{-1}-1+|a_1|(1-\rho)\) in norm.
Consequently
\[
 \begin{aligned}
 \|h^*\|_2
 &\le \sqrt{T/m}+\sqrt{tJ/2}+\rho^{-1}-1+|a_1|(1-\rho)\\
 &\le \rho^{-1}-1+
       \rho^{-1}\left(\sqrt{1/m+t/2}\sqrt{1-u^2}
                                  +u(\rho^{-1}-1)\right),
       \qquad u=|a_1|\rho^2\in[0,1].
 \end{aligned}
\]
The second line uses \(T+J\le\rho^{-2}(1-u^2)\).
Bounding the scalar product with the unit vector \((\sqrt{1-u^2},u)\) by the norm of the other vector proves (3).

<a id="constants"></a>
## Two explicit ranges for the estimate

From (3) and \(m\ge2\) we obtain
\[
       \frac1m\le\frac{(2+2/m)t}{\log m}
                  \le\frac{3t}{\log2}<\frac92 t .
\]
Here \(\log2>2/3\) and \(\log3>13/12\) follow by integrating \(2/(1-s^2)\) from zero to \(1/3\) and \(1/2\), respectively, keeping \(2\) in the first integrand and \(2+2s^2\) in the second.
For \(t\le1/100\) use \(e^t\le1/(1-t)\le100/99\) and \(e^t-1\le(100/99)t\).
The radicand in (3) is at most \((5+100/99^2)t<(9/4)^2t\).
Thus \(W(t,m)\le(100/99)(1/10+9/4)\sqrt t<(5/2)\sqrt t\).

For \(t\le1/18\), the first inequality in (3) implies \(\log m\le(m+1)/9\).
Concavity gives \(\log x>(x+1)/9\) on \([2,27]\) by checking the two endpoints using \(\log 2>2/3\) and \(\log27=3\log3\).
Hence \(m\ge28\).
Using \(e^t\le18/17\) in (3) yields
\[
 W(t,m)\le \frac{1+18\sqrt{1/28+1/36+1/289}}{17}<\frac13 ,
\]
where \(1/28+1/36+1/289<49/729\).
This proves (4).

<a id="powers"></a>
## Remainders with a rational power

Suppose in the general estimate that \(h^q=X^{mq}A/C\) as germs for an integer \(q\ge1\) and polynomials \(A,C\) with \(A(0)=C(0)=1\).
The identity after clearing \(C\) continues throughout the slit disk.
Taking radial limits away from the finite zero sets gives
\[
 \log\|h^*\|_2
 \ \ge\ \int_{\mathbb T}\log|h^*|\,d\nu
 =\frac{\mathrm m(A)-\mathrm m(C)}q
 \ \ge\ -\frac{\mathrm m(C)}q .
 \tag{9}
\]
The first inequality is concavity of the logarithm applied to \(|h^*|^2\).
The equality uses the normalized root formula above, and \(A(0)=1\) gives \(\mathrm m(A)\ge0\).
Thus a bounded \(\mathrm m(C)/q\) is incompatible with (4) as \(t\to0\), even for growing \(q\).

For (1) with \(L=0\) and \(k\ge2\), we have \(h=Y\) and \(m=k\).
Taking \(q=2\), \(A=D(X^N)\), \(C=1\) gives \(\int\log|h^*|\,d\nu=3\mu\), since substitution by \(X^N\) preserves the circle mean and \(\mathrm m(D)=6\mu\).
This contradicts (4) for \(t\le1/100\).

A separate application concerns the [corrected construction in C1029 v5](Yin_C_G1029_v5.md#assembly) with the [parameters and integral expansions of C1029 v1, (1)–(2)](Yin_C_G1029_v1.md#statement).
Keep all its hypotheses and choices, using \(A,n,P\) there.
Here \(m\) denotes a new delay independent of the shifts in that construction.
For any \(m\ge2\) the germ \(h=X^m A^{1/n}/P\) has integral coefficients with leading term \(X^m\).
In (9) take \(q=n\) and \(C=P^n\), giving \(\mathrm m(C)/q=\mu\).
Thus for bounded \(\mu\) and \(t\to0\), (9) excludes univalent continuations of \(X^{-1}+a_0+a_1X+h\) with integral \(a_0,a_1\) to the slit disks in the general statement.
The construction supplies the germ and leaves the locations of the extra cuts to be accounted for.

<a id="normalization"></a>
## The constant and linear terms of the correction

Put \(c_i=[X^i]Y\) and \(\ell_i=[X^i]L\), taking absent coefficients to be zero.
In (2) we have \(a_i=c_i-\ell_i\) for \(i=0,1\), so
\[
              Q=c_0+c_1X+\sum_{j\ge2}\ell_j X^j .
 \tag{10}
\]
For \(k=0\) the pair \((c_0,c_1)\) is \((1,H'(0))\) if \(N=1\) and \((1,0)\) otherwise.
For \(k=1\) it is \((0,1)\), and for \(k\ge2\) it is \((0,0)\).
The linear coefficient of \(L\) can affect univalence through \(a_1\).
Changing the constant translates the image.

For \(L=0\), \(k=0,1\) and \(t\le1/100\), (7) gives \(|c_1|=|a_1|\le e^{2t}<2\).
Thus \(|c_1|\le1\) by integrality and \(\|Q\|_2\le\sqrt2\) on the circle.
The polynomial
\[
                    X^{2k}D(X^N)-Q^2
\]
is integral and nonzero by the simple nonzero roots of \(D(X^N)\).
Its circle \(L^1\) norm is at least one, since this norm dominates the absolute value of each coefficient.
Its boundary values equal \(h^*(h^*+2Q)\) almost everywhere.
The integral of their absolute value is at most
\[
      \|h^*\|_2\big(\|h^*\|_2+2\|Q\|_2\big)
           \le \tfrac14(\tfrac14+2\sqrt2)<1
\]
by (4).
This completes the exclusion for \(L=0\).

<a id="rounding"></a>
## Fourier coefficients of the unique possible normalized correction

For \(g\in L^2(\mathbb T,\nu)\) set \(\widehat g(j)=\int g(\zeta)\zeta^{-j}\,d\nu\) for \(j\in\mathbb Z\).
Subtracting the orthogonal projection onto any finite list of powers of \(\zeta\) gives \(\sum_{j\in\mathbb Z}|\widehat g(j)|^2\le\|g\|_2^2\) by increasing the lists.
In particular \(\sum_j |b_j|^2<\infty\), which bounds \(\Delta(P)^2\) from above.

If \(\Delta(P)=0\), every \(b_j\) is integral and only finitely many can be nonzero.
Let \(V=\sum_j b_j X^j\) in that case.
The bounded function \(H^*-V\) has all Fourier coefficients zero and is continuous outside a finite set after choosing its values on the regular arcs.
For completeness, use the [kernel formula of DTU17, arXiv 1601.03978v3, Section 2.1, p. 15](../audits/literature/DTU17/readme.md#edition),
\[
                  K_q(\zeta)=q^{-1}\left|\sum_{j=0}^{q-1}\zeta^j\right|^2 .
\]
This trigonometric polynomial is nonnegative, has integral one by orthogonality and is at most \(4/(q|1-\zeta|^2)\) away from one.
Its convolution with \(H^*-V\) vanishes by the zero coefficients.
At every point of continuity the convolution tends to the value there, by continuity on a small arc and the last bound on its complement.
Hence \(V^2=D\) almost everywhere on the circle and therefore as Laurent polynomials by equality of the coefficients.
This contradicts the simple nonzero roots of \(D\), proving \(\Delta(P)>0\).

On all regular radii \(Y^*(\zeta)=\zeta^k H^*(\zeta^N)\).
Splitting the angular integral into \(N\) equal intervals and summing the rotation factors gives
\[
  \widehat{Y^*}(i)=
  \begin{cases}
     b_{(i-k)/N},&N\mid i-k,\\
     0,&N\nmid i-k .
  \end{cases}
 \tag{11}
\]
For \(Q\in\mathbb Z[X]\) the sum of the squared distances of these coefficients to \(\mathbb Z\) is precisely \(\Delta(P)^2\).
It is bounded by the sum of squares of the Fourier coefficients of \(Y^*-Q=h^*\), hence by \(\|h^*\|_2^2\).
This proves (5) using (4) and \(t=4B/N\).

If \(\|h^*\|_2<1/2\), each coefficient of \(Q\), with zeros inserted at missing indices, lies strictly within \(1/2\) of the corresponding entry of (11).
This forces the unique nearest integer at every index.
The rounded sequence has finite support by square summability.
A nonzero rounded entry at a negative index or any failure of (10) at zero or one precludes the required correction.

For \(L\in\mathcal O_K[X]\) over a number field \(K\), \(Q\) also has algebraic integer coefficients by (10).
Suppose the norms of the remainders for all embeddings are strictly below \(1/2\).
Each conjugate of a given coefficient of \(Q\) lies strictly within \(1/2\) of the same number in (11), since \(Y\) has the same germ and continuation for all embeddings.
In a finite normal extension containing the conjugates, the difference of any two is an algebraic integer all of whose conjugates have modulus less than one.
Its norm forces the difference to be zero.
Thus \(Q\in\mathbb Z[X]\), and the rounding and distance arguments apply.
In particular this holds with the bound \(1/4\) in (4), and also with the bound for \(t\le1/18\).
A bound at one embedding alone does not give the needed control of conjugate differences.

<a id="finite"></a>
## Finitely many substitutions and delays for a fixed input

For fixed \(P\), either \(t>1/100\) and \(N<400B\), or (5) gives \(N\le25B/\Delta(P)^2\).
This bounds \(N\) also for simultaneous univalence over varying coefficient fields.

Fix such an \(N\), so \(\rho\) is fixed.
Choose \(j\in\mathbb Z\) with \(b_j\notin\mathbb Z\), possible by positivity of \(\Delta(P)\).
Suppose there were admissible delays \(k\to\infty\), allowing the polynomial \(L\) to change with \(k\).
Take \(r_k=e^{-1/k}\) and \(i_k=k+Nj\).
Eventually \(r_k>\rho\) and \(i_k\ge2\).
For \(0<s<1\) set
\[
             b_j(s)=\int_{\mathbb T}H(s\zeta)\zeta^{-j}\,d\nu .
\]
The finitely many missing directions may again be ignored.
We have \(b_j(s)\to b_j\) as \(s\uparrow1\) by bounded convergence.
At frequency \(i_k\), the pole makes zero contribution to \(f^*-f(r_k\,\cdot)\).
By (11) and the same calculation at the inner radius, (8) gives
\[
 \left| b_j-e^{-1}b_j(r_k^N)
           -(1-r_k^{i_k})\ell_{i_k}\right|
       \le \frac{\rho^{-1}}{\sqrt{2k}} .
 \tag{12}
\]
Indeed \(r_k^k=e^{-1}\), and \(J\le\rho^{-2}\) regardless of the polynomial or delay.
Since \(r_k^{i_k}\to e^{-1}\), the integers \(\ell_{i_k}\) would tend to \(b_j\), which is impossible.
In the extension to algebraic integers the same bound holds for every conjugate of \(\ell_{i_k}\), with the same center and radius in (12).
After division by \(1-r_k^{i_k}\) that radius tends to zero.
The [norm argument for conjugate differences](#rounding) forces \(\ell_{i_k}\in\mathbb Z\) eventually, giving the same contradiction.
This proves finiteness of the pairs without a smallness assumption on \(t\).

Finally fix \(P,N,k\) and take \(L\in\mathbb Z[X]\).
At each frequency \(i\ge1\) and each \(\rho<r<1\), (8) implies
\[
       (1-r^i)|\ell_i|
       \le \|Y^*-Y(r\,\cdot)\|_2
                    +\rho^{-1}\sqrt{\log(1/r)/2}.
 \tag{13}
\]
For \(i\to\infty\) use \(r=e^{-1/i}\), eventually greater than \(\rho\).
The right side tends to zero by bounded convergence for the fixed \(Y\), while \(1-r^i=1-e^{-1}\).
Thus all sufficiently high coefficients vanish uniformly over the choices of \(L\).
For each remaining positive index, fixing \(r=(1+\rho)/2\) in (13) bounds that integer coefficient.
This proves the stated finiteness up to translations.

<a id="interval"></a>
## The jump over a single real interval

Assume now that \(\alpha>1\) is the only exterior root of \(P\).
The only zeros of \(D\) in \(\mathbb D\) are
\[
                    a=\alpha^{-4},\qquad b=\alpha^{-2},\qquad 0<a<b<1 .
\]
Write \(D(X)=(1-X/a)(1-X/b)E(X)\).
The real polynomial \(E\) is zero-free in \(\mathbb D\) and \(E(0)=1\).
Its analytic square root with value one at zero is positive on \([0,1)\).
In \(U_1=\mathbb D\setminus[a,1)\) multiply this root by the two square roots of \(1-X/a\) and \(1-X/b\) with value one at zero and the respective cuts to the right.
The result agrees with \(H\) at zero and throughout \(U_1\).
For \(a<x<b\) the upper and lower limits are respectively
\[
                  H_+(x)=-\mathrm i\sqrt{-D(x)},\qquad
                  H_-(x)= \mathrm i\sqrt{-D(x)} .
\]
Indeed \(1-X/a\) approaches the negative axis from below when \(X\) approaches from above.
For \(b<x<1\) both linear factors change the signs of their square roots across the ray, so the two limits agree and equal \(-\sqrt{D(x)}\).
At each such point the two sides agree with the same local analytic square root of the nonvanishing polynomial.
This extends \(H\) across \((b,1)\) and leaves only the interval \([a,b]\) cut out of the disk.

Put \(u_j=[X^j]H\) for \(j\ge0\) and \(u_j=0\) for \(j<0\).
For any fixed \(j\in\mathbb Z\) integrate \(H(X)X^{-j-1}\) in the region between circles of radii \(0<r<a<b<R<1\) with a thin neighborhood of \([a,b]\) removed.
The integrand is analytic there.
In the positive boundary orientation the outer circle runs counterclockwise, the inner circle clockwise, the upper edge from \(a\) to \(b\) and the lower edge from \(b\) to \(a\).
The integrals on the small end arcs tend to zero since \(X^{-j-1}\) is bounded near the endpoints and \(H\) vanishes there in modulus like the square root of the distance.
The straight edges converge by bounded convergence, using \(|H|=|D|^{1/2}\) and \(a>0\).
With both circles below written counterclockwise, the boundary identity is
\[
 \int_{|X|=R}H(X)X^{-j-1}\,dX
 -\int_{|X|=r}H(X)X^{-j-1}\,dX
       =-\int_a^b (H_+(x)-H_-(x))x^{-j-1}\,dx .
\]
After division by \(2\pi\mathrm i\), the inner circle gives \(u_j\) by the Taylor series.
The outer circle gives \(R^{-j}b_j(R)\), which tends to \(b_j\) as \(R\uparrow1\).
In particular any zeros on the unit circle cause no problem for this limit.
We obtain
\[
 b_j-u_j=I_j,\qquad
 I_j=\frac1\pi\int_a^b x^{-j-1}\sqrt{-D(x)}\,dx>0,\qquad
 e^{2B}\le\frac{I_{j+1}}{I_j}\le e^{4B}.
 \tag{14}
\]
The ratio is an average of \(1/x\) with a positive weight.
Thus \(I_j\) tends to zero as \(j\to-\infty\) and to infinity as \(j\to+\infty\).
Let \(M=e^{4B}\) and take the least integer \(j\) with \(I_j\ge1/(1+M)\).
Then \(I_j\le M I_{j-1}<M/(1+M)\).
Since \(u_j\in\mathbb Z\), we have \(\operatorname{dist}(b_j,\mathbb Z)\ge1/(1+M)\), proving (6).
When \(\mu\to0\), \(t\le4\mu\) tends to zero uniformly in \(N\), and (5) contradicts (6).

<a id="example"></a>
## The degree-ten Lehmer polynomial

Take
\[
                 P(X)=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1 .
\]
The [root calculation in C858 v20](Yin_C_G0858_v20.md#input) gives irreducibility and the full degree of all powers.
It also shows that there is exactly one exterior root \(\alpha\) and that \(\alpha>1\).
The [rational comparisons in C1032 v4](Yin_C_G1032_v4.md#example) give \(1.1<\alpha<1.1763<e^{1/6}\).
Thus \(B=\mu=\log\alpha<1/6\) and \(e^{4B}<e^{2/3}<2\).
By (6) we have \(\Delta(P)>1/3\).
For \(N\ge12\) we have \(t=4B/N<1/18\), so the second bound of (4) and the Fourier coefficient comparison give \(\Delta(P)<1/3\), a contradiction for every delay and correction.

For \(L=0\), \(k\ge2\) and \(N\ge2\) we can use the [boundary calculation](#boundary) with \(u=0\), \(m=k\) and \(t\le2B\).
Then (9) and the upper estimate give
\[
 \alpha^3\le\|h^*\|_2
       \le \alpha^2\sqrt{1/2+B}+\alpha^2-1 .
\]
Dividing by \(\alpha^2\) gives \(\alpha\le\sqrt{1/2+B}+1-\alpha^{-2}<1.1\), since \(\sqrt{2/3}<0.82\) and \(1.1763^2<25/18\).
This contradicts the lower bound on \(\alpha\).
The example has fixed positive total measure.

<a id="limits"></a>
## Scope of the test

The [strict degree records of C933 v35, (9)](Yin_C_G0933_v35.md#records) in a hypothetical shrinking sequence satisfy the polynomial hypotheses eventually, with the reciprocity and norm descent inputs at the scope used there.
The estimates apply to the particular radial domains and functions described above.
The area argument needs access along almost every radius all the way to the unit circle.
Univalence on smaller centered disks alone gives no such access.

With several exterior directions the jump integrals can have different phases.
The positive average in (14) has no justification for their sum in general.
A bound \(\Delta(P)^2>25B\) on all sufficiently late shrinking records would exclude (1) on the slit domains by (5).
No such general bound is established here.
Even a successful rounding test leaves injectivity to be proved.
The construction gives no simultaneous inverse branches of one rational map and no conclusion on the unrestricted Lehmer problem.

The source uses above rely on the indicated local inspections of the circle normalization, the centered formula with boundary zeros and the kernel formula.
The one-function area attribution includes the printed correction, and the argument uses the signed integral proved in C1032 v5.
I have made no new audit of the general source proofs.

## Assessment history

### Decision boundary-values-and-rounded-corrections

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:42 |
| status | proved |
| reason | I accept (1) through (6) and the additional conclusions at the stated scopes after R3385 and R3388. The area available for the images of the outer annulus controls the difference of radial values. A single Fourier coefficient with nonintegral value rules out unbounded delays at fixed substitution, even if the correction varies and all its conjugates must work. In the case of one positive exterior root the two cuts leave a single interval carrying moments of one sign, which forces the discrepancy bound. This argument leaves cancellation across different directions open. The separate radical example uses only the parameters retained in the corrected v5 construction and still requires its analytic domain. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v6](#statement) | Univalence on smaller disks, restrictions on the full radial domain, finiteness at fixed input and the one exterior root exclusion. |
| argument | [Centered disks](#disk) | Univalence after a delay. |
| argument | [Area](#area) | Remaining integral on the outer annulus. |
| argument | [Boundary values](#boundary) | Radial comparison and Taylor coefficients. |
| argument | [Numerical ranges](#constants) | Explicit bounds for two values of the parameter. |
| argument | [Rational powers](#powers) | Consequence for a restricted remainder. |
| argument | [Low coefficients](#normalization) | Constant and linear terms. |
| argument | [Fourier coefficients](#rounding) | Uniqueness after normalization. |
| argument | [Fixed input](#finite) | Finiteness of pairs and rational integer corrections up to constants. |
| argument | [Real interval](#interval) | Contour formula and positive moments. |
| argument | [Degree ten](#example) | Explicit ranges. |
| argument | [Scope](#limits) | Restrictions on the analytic domain. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C858 v20](Yin_C_G0858_v20.md#input) | Degree-ten Salem polynomial. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#trace) | Integrality of the paired square root. |
| dependency | [C1032 v5](Yin_C_G1032_v5.md#single) | Coefficient test on one disk. |
| dependency | [C1032 v5](Yin_C_G1032_v5.md#slits) | Choice of the prescribed radial domains. |
| dependency | [C1032 v5](Yin_C_G1032_v5.md#area) | Area argument. |
| dependency | [C1029 v5](Yin_C_G1029_v5.md#assembly) | Corrected construction for the separate example. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#statement) | Parameters and integral expansions retained in v5. |
| dependency | [C1032 v4](Yin_C_G1032_v4.md#example) | Degree-ten bounds. |
| dependency | [Gro14](../audits/literature/Gro14/readme.md#area) | Classical attribution and correction. |
| dependency | [DTU17](../audits/literature/DTU17/readme.md#edition) | Kernel formula at the cited scope. |
| review | [R3385](../audits/reviews/Yin_R_G3385_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3388](../audits/reviews/Yin_R_G3388_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-boundary-values-and-rounded-corrections)
