---
author: Yin
---

# The linear coefficient of a differential equation for a power substitution of a strict record

<a id="origin"></a>
## The first difference from the cyclotomic rational function

On 30 December 2026 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed it in a subsequent proof assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S71](../strategies/Yin_S_G0071.md#extent) asks what equation one can force on a shrinking record.
The [coefficient test in C1004 v5](Yin_C_G1004_v5.md#statement) gives a cyclotomic rational function agreeing with the polynomial at zero when the normalized linear coefficient is sufficiently large.
The [signed cyclotomic comparison in C933 v192](Yin_C_G0933_v192.md#statement) bounds the length of this agreement in terms of a Gram determinant of the original record.
I use the differential equation on the first coefficients after the agreement ends.
Clearing a denominator only for the lower derivatives gives an error estimate uniform in the order of the equation.

<a id="statement"></a>
## Bounds in terms of the original record

Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), with roots counted with multiplicity,
\[
 m(F)=\log|c|+\sum_j\log\max(1,|\alpha_j|),
 \qquad F(z)=c\prod_j(z-\alpha_j)\ne0 .
\]
Let \(\mathfrak m_d\) denote the least positive measure among nonzero integer polynomials of degree at most \(d\).
Consider any sequence of monic [strict records as in C933 v35, (9)](Yin_C_G0933_v35.md#records) of degree \(d\) with
\[
 P\in\mathbb Z[z],\qquad 0<\mu=m(P)=\mathfrak m_d<\mathfrak m_{d-1},
 \qquad \mu\longrightarrow0 .
\]
Write \(D_{2d}(P)\) for the [Gram determinant](Yin_C_G0933_v183.md#statement) of the coefficient vectors of \(z^jP\), \(0\le j<d\), in the Euclidean space of dimension \(2d\), and set
\[
                       G=d^{-1}\log D_{2d}(P)-2\mu .
\]

Fix integers \(h\ge0,\ \ell\ge1\) and a real \(A\ge1\).
Write \(\Psi_s=\Phi_s/\Phi_s(0)\) for the cyclotomic polynomial of order \(s\) normalized at zero, including \(\Psi_1=1-z\).
For each record take an integer \(q\ge1\) and a product \(C\) of the \(\Psi_s\), allowing repetitions and the empty product.
Require
\[
 R(z)=P(z^q)C(z),\qquad \deg C\le Aqd,\qquad
 N=\deg R=qd+\deg C,\qquad
 \max_{\xi:\,R(\xi)=0}\operatorname{ord}_{\xi}R\le\ell .
\]
There is no upper bound on \(q\).
For a polynomial \(a\) let \(\|a\|\) be the sum of the absolute values of its coefficients.
Put \(\theta=z\,d/dz,\ D=\theta/N\) and suppose
\[
 \mathcal L R=\sum_{i=0}^r a_i(z)D^iR=0,\qquad
 r\ge1,\qquad a_i\in\mathbb C[z],\quad \deg a_i\le h,\quad
                       \max_{0\le i\le r}\|a_i\|=1 .                  \tag{1}
\]
Each \(D^i\) acts only on the argument to its right.
The order bound \(r\) may vary arbitrarily.
Then for all sufficiently late inputs we have
\[
                  \boxed{\quad \|a_1\|\ll_{h,\ell,A} G^{-1} .\quad}   \tag{2}
\]

More precisely, put \(e=\max(1,3h)\), \(\kappa=1/(12(e+1))\) and \(g_R=\max_{R(\xi)=0}\big|\log|\xi|\big|\).
On any infinite subsequence with \(\|a_1\|\ge N^{-\kappa}\), choose any positive integers \(m\) satisfying
\[
           \log N=o(m),\qquad m=N^{o(1)},\qquad mg_R=o(\log N).
\]
For \(L=L(h)\) as in C1004 v5, take the function given there,
\[
 U=\prod_{b\mid L}(1-z^b)^{u_b},\qquad u_b\in\mathbb Z,\qquad
 \sum_{b\mid L} b|u_b|\ll_{h,\ell}\sqrt{N\log N},\qquad
 R-U\in z^{m-2e+1}\mathbb Z[[z]].                                    \tag{3}
\]
For all sufficiently late members of this subsequence, the first difference \(n=\operatorname{ord}_0(R/U-1)\) is finite and satisfies
\[
 m-2e+1\le n\ll_{h,\ell,A} qd/G,\qquad
 \boxed{\quad
 \left\|\sum_{i=1}^r a_i(z)(n/N)^{i-1}\right\|
             \ll_{h,\ell,A} N^{-1/2}\log^2 N .\quad}                 \tag{A}
\]
The constants are independent of \(r,q,d\) and the equation.
The [large dilation](#dilation) meets the threshold and \(r=o(m)\) with \(U=1\).
The [six-term family](#family) has a positive limiting measure and admits an equation of order six with constant coefficients.
For this family [the supremum of the linear coefficient norm](#size) at any fixed coefficient degree is \(N^{-2+o(1)}\).

<a id="traces"></a>
## The length of agreement after substitution

By [C933 v35](Yin_C_G0933_v35.md#records), we have \(d\to\infty\).
Eventually \(P\) is irreducible and reciprocal with \(P(0)=1\), and every positive power of a root has degree \(d\).
Thus [C933 v186, (1)](Yin_C_G0933_v186.md#statement) gives
\[
          (1/512-o(1))(2/\mu)^{1/3}\le G\le\log(2d)+2\mu .           \tag{4}
\]
In particular \(G\to\infty\) and \(d/G\to\infty\).
Each root \(\alpha\) of \(P\) contributes \(q\) roots of modulus \(|\alpha|^{1/q}\) to \(P(z^q)\).
All roots of \(C\) have modulus one.
Consequently \(R(0)=1\), its leading coefficient is \(1\) or \(-1\), and \(m(R)=\mu\) with \(g_R\le\mu/q\) since the product of the root moduli of \(P\) is one.
For example, one can take \(m=\lfloor\log N\min(\log N,\mu^{-1/2})\rfloor\).
On the subsequence with \(\|a_1\|\ge N^{-\kappa}\), these facts and the multiplicity bound verify the hypotheses of [C1004 v5, (1)–(3) and (5)](Yin_C_G1004_v5.md#statement).
We obtain (3) and
\[
                  \log\max_{|z|=1}|R(z)|\ll_\ell\sqrt N\log N .      \tag{5}
\]
The positive measure of \(R\) gives a root outside the unit circle.
Every finite zero or pole of \(U\) is a root of unity.
Hence \(R/U-1\ne0\), and (3) gives \(n\ge m-2e+1\), so \(\log N=o(n)\).

For a formal series \(X\) with constant term one, write \(t_j(X)=-j[z^j]\log X\) for \(j\ge1\).
These coefficients add under multiplication and \(t_j(\prod_\gamma(1-\gamma z))=\sum_\gamma\gamma^j\).
Comparing the formal logarithms at indices \(qj<n\) gives
\[
                     t_j(P)=q^{-1}t_{qj}(U/C).                      \tag{6}
\]
Indeed \(t_{qj}(P(z^q))=q\,t_j(P)\), and \(\log(R/U)\) has order \(n\).

By the [cyclotomic factorization in Bel17, 12 April 2017, pp. 3 and 6, Theorem 7](../audits/literature/Bel17/Yin_U001.md#bel17-u001), \(1-z^b=\prod_{s\mid b}\Psi_s(z)\) and \(\deg\Psi_s=\varphi(s)\).
Thus \(U/C\) is a signed product of these polynomials with sum of absolute exponents times degrees at most \(\deg C+\sum_{b\mid L} b|u_b|\).
The bases in the product for \(\Psi_s\) are the inverses of the primitive \(s\)-th roots, which form the same list.
Raising the primitive \(s\)-th roots to the \(q\)-th power gives the primitive roots of order \(s'=s/\gcd(s,q)\), each with multiplicity \(\varphi(s)/\varphi(s')\).
Indeed the \(q\)-th power of a primitive generator has order \(s'\), and reduction of the units modulo \(s\) onto the units modulo \(s'\) is surjective by lifting at each prime power.
All fibers have the same size.
It follows that there are finitely supported real \(c_s\) such that for every \(j\ge1\)
\[
 \frac{t_{qj}(U/C)}{q}=\sum_s c_s t_j(\Psi_s),\qquad
 \sum_s |c_s|\varphi(s)
 \le\frac{\deg C+\sum_{b\mid L} b|u_b|}{q}\le (A+1)d                 \tag{7}
\]
eventually, since \(N\le(1+A)qd\) and \(\sqrt{N\log N}=o(N)\).

Apply the ordinary power sum estimate of [C933 v192, (1), (3) and (4)](Yin_C_G0933_v192.md#statement) to \(P\) with these signed coefficients, both auxiliary polynomials one and the other comparison family empty.
Its degree, measure and auxiliary bounds can be taken to be \(A+1,1,0\), respectively, and the sum over distinct interior points is empty.
For some fixed \(K>0\), \(J=\lceil Kd/G\rceil\le d\) eventually and
\[
           \sum_{1\le j<J}\frac{|t_j(P)-\sum_s c_s t_j(\Psi_s)|^2}{j}
                         \gg_A dG .
\]
If \(n\ge qJ\), equations (6) and (7) make every summand zero.
Thus \(n<qJ\ll_A qd/G\), in particular \(n=o(N)\).

<a id="residual"></a>
## Clearing the denominator for part of the equation

Put
\[
 H=R/U-1,\qquad F_i=U^{-1}D^i U,\qquad
 B=U^{-1}\mathcal L U=\sum_{i=0}^r a_i F_i .
\]
Here \(F_0=1\) and \(H\in z^n\mathbb Z[[z]]\) has a nonzero coefficient at \(n\), since both \(U\) and \(1/U\) have integral series at zero.
The product rule for \(R=U(1+H)\) gives
\[
 0=B(1+H)+\sum_{i=1}^r a_i\sum_{j=1}^i\binom ij F_{i-j}D^jH .         \tag{8}
\]
Every \(D^jH\) vanishes below \(n\), so \(B\) vanishes below \(n\) as well.

Let
\[
 w=\lceil\sqrt N\log^2 N\rceil,\qquad T=n+w,\qquad
 |V|_{T,\rho}=\sum_{j=0}^T |[z^j]V|\rho^j,\qquad 1/4\le\rho\le1/2 .
\]
In this section and the next write \(|V|_T=|V|_{T,\rho}\).
This norm on series modulo \(z^{T+1}\) is submultiplicative and \(|DV|_T\le(T/N)|V|_T\).
By logarithmic differentiation,
\[
 F_1=-\frac1N\sum_{b\mid L}\frac{b u_b z^b}{1-z^b},\qquad
 |F_1|_T\le\eta=\frac1N\sum_{b\mid L} b|u_b|
                   \ll_{h,\ell}\sqrt{\log N/N}.
\]
The bound uses \(\rho^b/(1-\rho^b)\le1\).
With \(\beta=T/N+\eta=o(1)\), the identity \(F_{i+1}=DF_i+F_1F_i\) gives
\[
                        |F_i|_T\le\eta\beta^{i-1}\le\beta^i
                               \qquad(i\ge1).                         \tag{9}
\]

Set \(E=1-z^L\).
The [denominator calculation in C1004 v5](Yin_C_G1004_v5.md#solution) gives a polynomial \(E^i F_i\) of degree at most \(iL\).
Indeed \(EF_1\) has degree at most \(L\), and for \(F_i=V/E^i\) the numerator of \(F_{i+1}\) over \(E^{i+1}\) is \(E DV-iV DE+(EF_1)V\).
Take \(k=\lfloor(n-h-1)/L\rfloor\), positive eventually.
The part of \(E^k B\) with \(i\le k\) has degree at most \(h+kL<n\).
Since \(E^k B\) vanishes below \(n\), its truncation through \(T\) is obtained by keeping degrees \(n,\ldots,T\) of \(E^k\sum_{i>k}a_iF_i\), with an empty sum allowed.
Using (9) and then dividing by \(E^k\) gives
\[
 |B|_T\le
 \left(\frac{1+\rho^L}{1-\rho^L}\right)^k
                   \frac{\beta^{k+1}}{1-\beta}
       \le 3^k\frac{\beta^{k+1}}{1-\beta}.                           \tag{10}
\]
For every fixed \(s>0\) the right side is \(o(N^{-s}\rho^n)\) uniformly in \(\rho\).
In fact \(k/n\to1/L\), \(\log(1/\beta)\to\infty\), \(\rho^{-n}\le4^n\) and \(\log N=o(n)\).
This is the step that allows \(r\) to exceed the length of agreement.

<a id="symbol"></a>
## Evaluating the coefficients at the first difference

Put \(x=n/N\), \(Y=DH\) and \(Q(z)=\sum_{i=1}^r a_i(z)x^{i-1}\).
We have
\[
          |Y|_T\ge (n/N)\rho^n,\qquad |H|_T\le (N/n)|Y|_T            \tag{11}
\]
by integrality at the first difference and the support of \(H\).
Thus \(|B(1+H)|_T=o(N^{-1})|Y|_T\) by (10).
For the terms of (8) with \(1\le j<i\), use (9) and \(|D^jH|_T\le\beta^{j-1}|Y|_T\).
Their total norm is at most
\[
              \eta |Y|_T\sum_{i\ge2}2^i\beta^{i-2}\ll\eta |Y|_T .
\]
For the terms with \(j=i\), each coefficient of \(Y\) at an index \(n\le v\le T\) is multiplied by \((v/N)^{i-1}\) under \(D^{i-1}\).
When \(i\ge2\),
\[
 \left|(v/N)^{i-1}-x^{i-1}\right|
                    \le (i-1)\beta^{i-2}w/N .
\]
For \(i=1\) the difference is zero.
Using \(\sum_{i\ge2}(i-1)\beta^{i-2}=(1-\beta)^{-2}\) and \(|a_i|_T\le1\) in (8) yields
\[
             |QY|_{T,\rho}\ll_{h,\ell} (w/N)|Y|_{T,\rho}             \tag{12}
\]
uniformly for the whole interval of radii, since \(\eta=O_{h,\ell}(w/N)\).

We pass from (12) to the norm of \(Q\).
For a polynomial \(V\) write \(|V|_\rho=\sum_j|[z^j]V|\rho^j\) without truncation and let \(Y_T\) be the polynomial of terms of \(Y\) through \(T\).
Only the last \(h\) coefficients of \(Y_T\) can contribute to degrees above \(T\) in \(QY_T\).
To bound them set \(s_0=1-1/N\).
Each coefficient of \(R\) is bounded by \(\max_{|z|=1}|R(z)|\) by integrating against the corresponding character on the circle.
For each factor \((1-z^b)^{-u_b}\) of \(1/U\) the absolute series sum at \(s_0\) is at most \(N^{|u_b|}\), using \(1+s_0^b\le2\) for polynomial powers and \(1-s_0^b\ge1/N\) for reciprocal powers.
It follows from (3) and (5) that
\[
 \sum_{j\ge0}|[z^j]H|s_0^j
 \le 1+(N+1)\max_{|z|=1}|R(z)|\,N^{\sum_{b\mid L}|u_b|}
 \le \exp\big(O_{h,\ell}(\sqrt N(\log N)^{3/2})\big).
\]
Since \(T=o(N)\), \(s_0^{-T}=O(1)\) and \(v/N\le1\) for \(0\le v\le T\) eventually.
Hence
\[
 \sum_{T-h<v\le T}|[z^v]Y|\rho^v
 \le \rho^n 2^{-(w-h)}
             \exp\big(O_{h,\ell}(\sqrt N(\log N)^{3/2})\big)
 =o(N^{-1})|Y_T|_\rho                                               \tag{13}
\]
by (11) and the choice of \(w\).
For \(h=0\) the sum is empty.
With \(\|Q\|\le (1-x)^{-1}\le2\) eventually, (12) and (13) give
\[
                         |QY_T|_\rho\ll_{h,\ell}(w/N)|Y_T|_\rho .
\]

If \(Q\ne0\), write \(Q=c\prod_{j=1}^p(z-\lambda_j)\) with \(p\le h\).
Choose \(\rho\in[1/4,1/2]\) at distance at least \(1/(16(h+1))\) from all \(|\lambda_j|\).
The excluded intervals have total length less than \(1/4\).
For this radius and every polynomial \(V\), the reverse triangle inequality gives
\[
 |(z-\lambda_j)V|_\rho\ge
             \big|\rho-|\lambda_j|\big|\,|V|_\rho
              \gg_h(1+|\lambda_j|)|V|_\rho ,
\]
using also \(|\lambda_j|-\rho\ge|\lambda_j|/2\) for \(|\lambda_j|\ge1\).
Iteration gives \(|QY_T|_\rho\gg_h\|Q\||Y_T|_\rho\) since \(\|Q\|\le|c|\prod_j(1+|\lambda_j|)\).
By (11) we may divide by \(|Y_T|_\rho\), proving (A).
The case \(Q=0\) is immediate.

Finally
\[
 \|a_1\|\le\|Q\|+\frac{x}{1-x}
       \ll_{h,\ell,A} N^{-1/2}\log^2 N+G^{-1}\ll_{h,\ell,A}G^{-1}
\]
by (4) and \(x\ll_A G^{-1}\).
On the complementary indices \(\|a_1\|<N^{-\kappa}\), which also gives (2) by (4).

<a id="dilation"></a>
## A large dilation that gives the constant solution

On the tail of the strict record sequence, take \(q=\lceil\exp(d^2)\rceil\), \(C=1\), \(N=qd\) and \(R=P(z^q)\).
The roots of \(R\) are simple since \(P\) has distinct nonzero roots.
Let \(S=\{j:[z^j]P\ne0\}\) and put
\[
 V(X)=\prod_{j\in S}(X-j/d),\qquad
 M_V=\max_i|[X^i]V|,\qquad \mathcal L=V(D)/M_V .
\]
Then \(\mathcal L R=0\) since \(D z^{qj}=(j/d)z^{qj}\).
This gives (1) at \(h=0\) and \(r=|S|\le d+1\).
The factor indexed by zero gives
\[
  \|a_1\|=\frac{\prod_{j\in S,\ j>0}(j/d)}{M_V}
        \ge 2^{-d-1}d^{-d},
\]
because \(M_V\le\prod_{j\in S}(1+j/d)\le2^{d+1}\).
Since \(\log N\sim d^2\) and \(d\log d=o(d^2)\), this eventually exceeds the threshold \(N^{-1/24}\) at \(h=0\).

Take \(m=\lfloor(\log N)^2\rfloor\).
Then \(r=o(m)\), the length conditions hold since \(g_R\le\mu/q\), and \(m<q\) eventually.
By [C1004 v5, (3)–(4)](Yin_C_G1004_v5.md#statement) the recovered function satisfies \(\mathcal L U=0\).
Here \(R-1\) vanishes through \(m\), forcing \(U=1\).
Indeed if \(b\) is the smallest divisor of \(L\) with \(u_b\ne0\), then \([z^b]U=-u_b\ne0\).
This contradicts (3) since \(b\le L\le m-2e\) eventually.
Thus the additional equation is just \(V(0)=0\).
The first difference has index \(n=q\min(S\setminus\{0\})\), and the sum in (A) is exactly zero since \(V(n/N)=V(0)=0\).

<a id="family"></a>
## Six terms with all power degrees preserved

We construct a sequence of positive coprime integers \(a,b\) with \(b\to\infty\), \(a\asymp(\log b)^2\).
Use the polynomials
\[
 g(X)=X^3-X-1,\qquad B_0(X)=1-X^2-X^3,\qquad
 W(z)=-g(z^a)-z^b B_0(z^a),\qquad N=b+3a .
\]
The two cubic polynomials are reversals of one another, so \(W\) is monic reciprocal with constant term one.
We choose the sequence so that \(W\) is irreducible, every positive power of each root has degree \(N\), and
\[
 m(W)\longrightarrow\log\lambda>0,\qquad
 \max_{W(\xi)=0}\big|\log|\xi|\big|=O(1/a),                                   \tag{14}
\]
where \(\lambda>1\) is the real root of \(g\).

To exclude torsion roots on a progression, we adapt the three choices of conjugate in [C345 v131](Yin_C_G0345_v131.md#torsion) to two odd exponents.
The cubics are coprime over \(\mathbb C\), since \(g+B_0=-X(X+1)\) and neither zero nor \(-1\) is a root of \(g\).
Put \(f=-g/B_0\).
If \(a,b\) are odd and a root of unity \(\zeta\) of order \(t\) satisfies \(W(\zeta)=0\), then \(u=\zeta^a,\ v=\zeta^b\) satisfy \(v=f(u)\).
The denominator is nonzero by coprimality.
By [cyclotomic irreducibility over the rationals, Mil22, Kea Books edition, Chapter 5, Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), \(\zeta^j\) also satisfies the equation for every \(j\) prime to \(t\).
Use \(j=2\) for odd \(t\), \(j=1+t/2\) for \(4\mid t\), and \(j=2+t/2\) for \(t\equiv2\bmod4\).
The last two choices are odd and prime to \(t/2\).
As \(a,b\) are odd, the three choices give, respectively,
\[
 f(u^2)=f(u)^2,\qquad f(-u)=-f(u),\qquad f(-u^2)=-f(u)^2 .
\]
Each gives finitely many possible \(u\).
Indeed \(f(0)=f'(0)=1\), so the derivatives at zero differ in the first identity and the values at zero differ in the other two.
After clearing denominators each equation thus gives a nonzero polynomial.
There are only finitely many resulting torsion pairs \((u,v)\).

Fix an even common multiple \(M\) of the orders of both coordinates of all these pairs.
Impose \(a\equiv1\bmod M\) and \(b\equiv-1\bmod Ma\).
Then \(a,b\) are odd and coprime, and any such pair would satisfy \(v=v^a=u^b=u^{-1}\).
It would follow that
\[
 0=u g(u)+B_0(u)=u^4-u^3-2u^2-u+1,\qquad
 (u+u^{-1})^2-(u+u^{-1})-4=0 .
\]
The quadratic is irreducible over \(\mathbb Q\) since its discriminant is \(17\), and one of its roots exceeds two.
Every conjugate of \(u+u^{-1}\) for a root of unity \(u\) belongs to \([-2,2]\), which excludes this possibility.

For large real \(X\) choose \(a\equiv1\bmod M\) in \([(\log X)^2,(\log X)^2+M]\).
There are \(X/M+O(1)\) choices of \(b\equiv-1\bmod Ma\) in \([aX,2aX]\).
Apply [C345 v401, (1)](Yin_C_G0345_v401.md#statement) at seed degree three and slope parameter \(X\).
The condition \(a\le c_3\sqrt{X/\log(2X)}\) holds eventually.
At most \(O(a^2\log(2aX))=o(X)\) choices have a reducible noncyclotomic part.
Since we have excluded every cyclotomic factor, we can choose \(b\) with \(W\) itself irreducible.
Then \(\log b\sim\log X\), as required.

The measure estimate of the same result gives \(m(W)=m(B_0)+O(e^{-cX})\) for some \(c>0\).
The two stationary values of \(g\) at \(\pm1/\sqrt3\) are negative, so \(g\) has just one real root \(\lambda>1\).
Its nonreal roots have modulus \(\lambda^{-1/2}\) by the product of the roots.
Hence \(m(B_0)=\log\lambda\).
For a root \(\xi\) of \(W\) with \(|\xi|\ge1\) put \(u=\xi^a\).
If \(|u|\ge3\), then
\[
 3^{b/a}\le|\xi|^b=\left|\frac{g(u)}{B_0(u)}\right|
       \le\frac{|u|^3+|u|+1}{|u|^3-|u|^2-1}\le2 ,
\]
which fails for large \(X\).
Thus \(|\xi|<3^{1/a}\), and reciprocity gives the other bound in (14).

For power degrees use [C345 v251, (1)](Yin_C_G0345_v251.md#statement) on the fixed curve \(g(U)+V B_0(U)=0\).
The polynomial is primitive and linear in \(V\) over \(\mathbb C[U]\) by coprimality, so it is absolutely irreducible, also after inverting the two variables since neither divides it.
The support contains \((0,0),(1,0),(0,1)\), giving rank two and projected difference gcd \(\gcd(a,b)=1\).
The directions are primitive with \(b\to\infty\), and all roots are nontorsion.
For every sufficiently late member the result gives \(\mathbb Q(\xi^j)=\mathbb Q(\xi)\) simultaneously for all \(j\ge1\) and all roots \(\xi\) of \(W\).
Their power degrees are therefore \(N\) by irreducibility.

<a id="size"></a>
## The largest possible linear coefficient for the six terms

For each fixed \(h\), over all equations (1) with \(W\) in place of \(R\) and arbitrary finite \(r\), we have
\[
                       \sup\|a_1\|\asymp (a/N)^2 .                    \tag{15}
\]
Indeed the support is
\[
                         S=\{0,a,3a,b,b+2a,b+3a\}.
\]
The intervals \([v,v+h]\) for \(v\in S\) are disjoint eventually since \(a\to\infty\) and \(b/a\to\infty\).
Writing \(V(X)=\sum_{i=0}^r a_i(z)X^i\), the part of \(\mathcal L W\) in such an interval is \(([z^v]W)z^v V(v/N)\).
Hence \(V(v/N)=0\) as a polynomial in \(z\) for every \(v\in S\).
In particular \(a_0=0\).
Set \(t=a/N\) and \(J(X)=V(X)/X\).
Then
\[
 0=3J(t)-J(3t)=2a_1+\sum_{i=3}^r \big(3t^{i-1}-(3t)^{i-1}\big)a_i .
\]
The sum has norm \(O(t^2)\) uniformly in \(r\) by the geometric series.
For the reverse bound use the constant coefficient equation given by \(\prod_{v\in S}(D-v/N)\), normalized as in (1).
The largest absolute coefficient before normalization is at most \(2^6\), and the absolute linear coefficient is \(3t^2(b/N)((b+2a)/N)\sim3t^2\).
This proves (15).

<a id="limits"></a>
## Scope of the two tests

In the six-term family \(m=4a\) satisfies the length conditions by (14), and the order six is \(o(m)\).
The bound (15) is \(N^{-2+o(1)}\), below \(N^{-\kappa}\) for every fixed \(h\).
Thus small order, radial deviations tending to zero and preservation of all power degrees together do not force the coefficient threshold.
The positive limit in (14) excludes this family from the shrinking record hypothesis.

For shrinking records (2) forces the linear coefficient to tend to zero.
By (4) the scale \(G^{-1}\) still exceeds \(N^{-\kappa}\) by an unbounded factor.
The dilation gives an equation above the threshold whose recovered solution describes only the initial constant.
It remains open how to force an equation on the actual records that contradicts (A) or (2).

## Assessment history

### Decision gram-bound-for-dilations

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:25 |
| status | proved |
| reason | I adopt the two coefficient bounds and the examples after R2981. I checked the division of the traces by the substitution exponent, the use of the original Gram determinant, the high order tail estimate and the progression excluding torsion in the six-term family. The large substitution attains the numerical threshold but supplies only the constant solution at the tested length. The positive limiting measure in the comparison family does not give a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v9](#statement) | A quantitative estimate for the linear coefficient on substituted and padded strict records, a stronger estimate at the first discrepancy and two tests of applicability. |
| argument | [Agreement length](#traces) | Comparison against signed cyclotomic data for the original record. |
| argument | [Residual](#residual) | Bound through the truncation after clearing part of the denominator. |
| argument | [Polynomial at the scaled index](#symbol) | Uniform estimate without a bound on the order. |
| argument | [Power substitution](#dilation) | Recovery at a length shorter than the substitution exponent. |
| argument | [Six exponents](#family) | Excluding torsion and verifying the irreducible family and its measures. |
| argument | [Optimal size](#size) | Upper and lower bounds on the linear coefficient. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#statement) | Recovery of the finite product. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#statement) | Length of matching power sums with signed data. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree preservation. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#statement) | Gram convention. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Bounds for the Gram cost. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization of one minus a power and the degrees of the factors. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#solution) | Clearing the denominators at finite order. |
| dependency | [C345 v131](Yin_C_G0345_v131.md#torsion) | Choice of conjugates at a torsion point. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Primitive conjugates over the rationals. |
| dependency | [C345 v401](Yin_C_G0345_v401.md#statement) | Specializations of the reciprocal family. |
| dependency | [C345 v251](Yin_C_G0345_v251.md#statement) | Power degrees under specialization. |
| review | [R2981](../audits/reviews/Yin_R_G2981_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-gram-bound-for-dilations)
