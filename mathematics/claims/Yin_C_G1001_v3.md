---
author: Yin
---

# An upper bound for ordered quadratic returns from the first differing frequency coordinate

<a id="origin"></a>
## The question at large moduli

On 30 December 2026 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed it in a subsequent proof assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S1](../strategies/Yin_S_G0001.md#entropy-gap-route) concerns the [upper estimate left open in C1001 v1](Yin_C_G1001_v1.md#limits).
We ask how often two sign words with the same endpoint also have the same ordered quadratic sum modulo a large power of two, in the coordinates specified below.
The [adopted argument of C1001 v1](Yin_C_G1001_v1.md#decision-ordered-correlations) and [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding) give the earlier results and their checked scope.

At each frequency we retain the parity condition on the whole vector of equations.
The resulting signed product of cosines has a nonnegative mean over returns.
To estimate the sum of these means we compare two frequencies that agree in their first several coordinates.
At their first differing coordinate the quotient recurrence supplies a digit whose correlation with the phase detects the size and sign of the difference.
The squared increments of conditional means then bound the total error in predicting successive frequency coordinates.
An integral change of coordinates gives a separate obstruction to a small upper bound.

<a id="statement"></a>
## Conditional probabilities for the quotient of a difference word

Let \(P(X)=\sum_{k=0}^d p_kX^k\) be monic, irreducible and reciprocal in \(\mathbb Z[X]\), with \(p_0=1\) and \(d=2g\ge2\).
Use the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_i(X-\beta_i)\right)
   =\log|a|+\sum_i\log\max(1,|\beta_i|),\qquad \mu=m(P),
\]
with \(a\ne0\), natural logarithms and roots counted with multiplicity.
The integer \(m\) used as a modulus below is positive.

Take a root \(\alpha\) of \(P\) and independent uniform sign words \(x,y\) of length \(n\ge d\), indexed from zero and identified with their polynomials in ascending powers.
In the [notation of C1001 v1](Yin_C_G1001_v1.md#statement) put
\[
 E(x)=x(\alpha),\qquad
 R(x)=\sum_{0\le j<i<n}x_jx_i\alpha^{i-j},\qquad
 \mathcal E=\{E(x)=E(y)\}.
\]
Write \(\Pr_{\mathcal E}\) and \(\mathbb E_{\mathcal E}\) for probability and expectation conditional on this event.
Let \(W=(x-y)/2,\ U=(x+y)/2\) and \(J=\{j:W_j=0\}\).
On \(\mathcal E\) the polynomial \(Q=W/P\) is integral by monic division, with \(q_i=[X^i]Q\) extended by zero outside \(0\le i<n-d\).
Define the columns \(v_j\) of \(V\) by
\[
 V_{hj}=
 \begin{cases}
 q_{j-h}+q_{j-d+h},&1\le h<g,\\
 q_{j-g},&h=g
 \end{cases}
 \qquad(j\in J).
\]
With \(U_J=(U_j)_{j\in J}\) a column and \(\mathbf1\) the column of ones indexed by \(J\), set
\[
 \begin{aligned}
 D&=\{V\mathbf1\equiv0\bmod2\},&
 \rho_m&=\Pr_{\mathcal E}(VU_J\equiv0\bmod 2m),\\
 F(m)&=m^g\rho_m,&
 \rho_\infty&=\Pr_{\mathcal E}(VU_J=0).
 \end{aligned}
\]
By [C1001 v1, (2)](Yin_C_G1001_v1.md#statement) and [the parity calculation following (9)](Yin_C_G1001_v1.md#parity), \(\rho_\infty=\Pr_{\mathcal E}(R(x)=R(y))\) and \(\rho_1=\Pr_{\mathcal E}(D)\ge1/2\).

**Upper bound.**
Suppose that \(d\to\infty,\ \mu\to0\) and \(d\log(4n)=o(n)\).
There is an absolute constant \(C\) such that eventually, simultaneously for \(1\le m\le64n\),
\[
 \rho_\infty\le\rho_m\le
 \left[C\left(\frac1m+
 \sqrt{\frac{1+d\mu+d^2\log(4n)/n}{n}}\right)\right]^g.
 \tag{1}
\]
In particular, for \(n=d^2\) this gives
\[
 \boxed{\displaystyle
 \rho_m\le\left[C\left(\frac1m+
       \sqrt{\frac{\mu}{d}+\frac{\log d}{d^2}}\right)\right]^g.}
 \tag{A}
\]
Absolute constants denoted by \(C\) may increase from line to line.

**Fourier coefficients and changes of coordinates.**
For every finite input above let \(G_m=(\mathbb Z/m\mathbb Z)^g\) and put
\[
 a_m(t)=\mathbb E_{\mathcal E}
   \left[\mathbf1_D\prod_{j\in J}\cos(\pi t\cdot v_j/m)\right],
 \qquad t\in G_m.
\]
These quantities are well defined and satisfy
\[
 a_m(t)\ge0,\qquad F(m)=\sum_{t\in G_m}a_m(t),\qquad
 F(2m)-F(m)=\sum_{t\in G_{2m}\setminus 2G_m}a_{2m}(t),
 \tag{2}
\]
where \(2G_m\) denotes the image of doubling into \(G_{2m}\).
For every power of two \(m\ge4\) and every fixed integral \(g\times g\) matrix \(A\) of odd determinant,
\[
 \boxed{\displaystyle
 F(m)-F(m/2)\ge
 3^g\left(\rho_1-\frac{\pi^2}{3m^2}
                   \mathbb E_{\mathcal E}\|AV\|_F^2\right)-\rho_1.}
 \tag{D}
\]
Here \(\|AV\|_F^2=\sum_{j\in J}|Av_j|^2\) with the Euclidean norm on columns.
For \(P=X^d+1\) with \(d\ge2\) a power of two, \(n=d^2\) and \(m\ge32n\) a power of two, the right side for \(A=I\) is at least \(0.49\cdot3^g-1\).
This example has \(\mu=0\).

<a id="parity"></a>
## A sum of squares with the parity condition on all coordinates

Use the [integral basis in C1001 v1, (8)](Yin_C_G1001_v1.md#basis) consisting of \(b_0=-1\) and \(b_{d-1},\ldots,b_1\), where \(b_h=\sum_{k=h+1}^d p_k\alpha^{k-h}\).
For a single word write \(r_h(x)\) for the \(b_h\)-coordinate of \(R(x)\) and put
\[
 Y(x)=(r_1(x)/2,\ldots,r_{g-1}(x)/2,r_g(x)/4).
\]
The [expansion (7)](Yin_C_G1001_v1.md#endpoints) and (8) give \(Y(x)-Y(y)=VU_J\) on \(\mathcal E\).
Before rescaling, the coordinate differences are
\[
 \begin{aligned}
 r_h(x)-r_h(y)&=2\sum_{j\in J}U_j(q_{j-h}+q_{j-d+h}) &&(1\le h<g),\\
 r_g(x)-r_g(y)&=4\sum_{j\in J}U_jq_{j-g}.
 \end{aligned}
\]
For \(g=1\) only the central coordinate enters \(Y\).

Given the returned word \(W\), the entries of \(U_J\) are independent uniform signs since each zero of \(W\) allows the two common letters with equal probabilities.
In particular \(VU_J\equiv V\mathbf1\bmod2\).
For an integral lift of \(t\), averaging \(\exp(\pi\mathrm i\,t\cdot VU_J/m)\) over the signs gives the cosine product.
On \(D\) the exponential is unchanged on replacing \(t\) by \(t+mk\) for any integral vector \(k\).
There \(VU_J/2\) is integral, so summing the exponential over \(G_m\) gives \(m^g\) times the indicator of the required congruence by the finite geometric series.
Off \(D\) that congruence is impossible.
This gives the formula for \(F(m)\) in (2).

Partition single words by the pair \((E(x),Y(x)\bmod 2\mathbb Z^g)\).
The two labels agree for \(x,y\) exactly on \(\mathcal E\cap D\).
Independence of the original words gives
\[
 a_m(t)=\frac{1}{\Pr(\mathcal E)}
  \sum_{e,r}
   \left|\mathbb E\left[
     \mathbf1_{\{E(x)=e,\ Y(x)\bmod 2\mathbb Z^g=r\}}
       \exp(\pi\mathrm i\,t\cdot Y(x)/m)\right]\right|^2,
 \tag{3}
\]
where the sum uses the finitely many labels and the expectation on the right is unconditional.
This proves nonnegativity, and \(a_{2m}(2t)=a_m(t)\) gives the last identity of (2).
Cancellation can occur in the average over returns at a fixed frequency.
All the frequency contributions to (2) have the same sign.

For comparison, the [normalization in C1001 v2](Yin_C_G1001_v2.md#statement) keeps modulus \(2m\) only in the central coordinate and sums to \(2F(m)\).
The relation follows directly from [C1001 v1, (9)](Yin_C_G1001_v1.md#parity).
All coordinates of \(V\mathbf1\) before the last are even, and adding \(m e_g\) to \(t\) multiplies the cosine product by \((-1)^{(V\mathbf1)_g}\), where \(e_g\) is the last coordinate vector.
Averaging these two products inserts \(\mathbf1_D\).
The argument for (2) uses only the first version.

<a id="digits"></a>
## Two averages involving the first differing coordinate

We prove (1) without conditioning the signs on any previous congruence.
Before imposing \(\mathcal E\) use the [formal series of C1001 v1](Yin_C_G1001_v1.md#holes) to define \(q_i=[X^i]\bigl(W/P\bigr)\) at zero, with \(q_i=0\) for \(i<0\).
The constant term of \(P\) is one, so these coefficients are integers and agree with the polynomial coefficients on \(\mathcal E\).
Form \(v'_j\) by the same formula as \(v_j\) at every \(0\le j<n\).

Fix \(1\le b\le g\) and \(u\in G_m\) with \(u_1=\cdots=u_{b-1}=0\).
Let \([w]_m\) denote the representative in \((-m/2,m/2]\), set \(a=[u_b]_m/m\), and use phases in \(\mathbb R/\mathbb Z\).
Writing \(A_j(u)=u\cdot v'_j/m\), we have
\[
 A_j(u)=0\quad(j<b),\qquad
 A_j(u)=aW_{j-b}+B_j\quad(j\ge b),
 \tag{4}
\]
where \(B_j\) depends only on the digits strictly before \(j-b\).
Indeed \(q_i=W_i+\sum_{k=1}^i [X^k]\bigl(1/P\bigr)\,W_{i-k}\) for \(i\ge0\).
The offset \(b\) occurs once, including when \(b=g\), and every other offset with a possibly nonzero coefficient is larger.

Write
\[
 \begin{aligned}
 C_u&=\frac1n\sum_{j\in J}\cos(2\pi A_j(u)),\\
 D_{b,u}&=\frac1n\sum_{\substack{j\in J\\j\ge b}}
                 W_{j-b}\sin(2\pi A_j(u)),\\
 H_{b,u}&=\frac1n\sum_{j=b}^{n-1}\cos(2\pi B_j),\qquad
 \eta=16\sqrt{\mu+\frac{d\log(4n)}{n}}.
 \end{aligned}
\]
Eventually, outside a set of conditional probability at most \((4n)^{-10d}\), we have \(\big||J|/n-1/2\big|\le\eta\) and simultaneously for all the indicated \(b,u\) and \(1\le m\le64n\),
\[
 \begin{aligned}
 \left|C_u-\frac{b}{2n}-\frac12\cos^2(\pi a)H_{b,u}\right|&\le2\eta,\\
 \left|D_{b,u}-\frac14\sin(2\pi a)H_{b,u}\right|&\le2\eta.
 \end{aligned}
 \tag{B}
\]

For the probability estimate start with the unconditional digits, independent with masses \(1/4,1/2,1/4\) on \(-1,0,1\).
In each of the first two averages replace \(\mathbf1_{\{j\in J\}}\) by \(1/2\).
The multiplier is measurable before \(W_j\) since \(b\ge1\).
Thus the errors before summing and dividing by \(n\) have conditional mean zero given the preceding digits.
For \(j\ge b\) take the next conditional means given the digits strictly before \(j-b\).
By (4) they are
\[
 \mathbb E[\cos(2\pi A_j(u))\mid W_i,\ i<j-b]
      =\cos^2(\pi a)\cos(2\pi B_j),
\]
\[
 \mathbb E[W_{j-b}\sin(2\pi A_j(u))\mid W_i,\ i<j-b]
      =\tfrac12\sin(2\pi a)\cos(2\pi B_j).
\]
Here the errors form martingale differences in increasing order of \(j-b\).
The indices \(j<b\) in the first average contribute \(b/(2n)\) after the first replacement.

In each of these four sums there are at most \(n\) differences of absolute value at most two.
For such a difference \(X\), convexity between \(-2\) and \(2\) bounds the conditional mean of \(e^{tX}\) by \(\cosh(2t)\).
Integrating \(\tanh v\le v\) for \(v\ge0\) gives \(\cosh(2t)\le e^{2t^2}\).
Successive conditioning and Markov's inequality at \(t=\pm\eta/4\) bound the probability of absolute error exceeding \(n\eta\) by \(2e^{-n\eta^2/8}\).
The same bound applies to the centered hole count.
The total factor before the exponential is at most \(8g(64n)^{g+1}+2\le(4n)^{4d}\) eventually.
By [C1001 v1, (1)](Yin_C_G1001_v1.md#endpoints),
\(\Pr(\mathcal E)\ge(4n)^{-d}e^{-(n-1)\mu}\).
Dividing by this lower bound gives the asserted conditional exception probability since \(n\eta^2/8=32n\mu+32d\log(4n)\).

<a id="phase"></a>
## Recovering the sign and size of a coordinate difference

Fix a returned word satisfying the simultaneous bounds just proved.
For \(z\in\mathbb R/\mathbb Z\) let \(\|z\|\) be its distance to zero.
For the chosen modulus define
\[
 S(t)=\sum_{j\in J}\|A_j(t)\|^2,\qquad
 T_s=\{t\in G_m:S(t)\le s\}.
\]
Take \(c_0=1/200\), \(0<s\le c_0^2 n\), and \(K=\lfloor c_0\sqrt{n/s}\rfloor\ge1\).
Suppose \(t,t'\in T_s\) agree up to coordinate \(b-1\).
Put \(u=t-t'\) and \(a=[u_b]_m/m\).
The triangle inequality gives \(S(u)\le4s\), so for \(1\le k\le K\) the bound \(1-\cos(2\pi z)\le2\pi^2\|z\|^2\) gives
\[
 C_{ku}\ge |J|/n-8\pi^2 k^2s/n\ge0.49
\]
eventually, since \(\eta\to0\).
We may take \(\eta\le10^{-3}\) and \(g/n\le10^{-3}\).
The first line of (B) gives
\[
 \cos^2(\pi k a) H_{b,ku}
     \ge 2(0.49-b/(2n)-2\eta)>0.95.
\]
Both factors are at most one, so \(H_{b,ku}>0.95\) and \(\|ka\|<1/8\).
Equation (4) allows \(u_b=0\), so the estimates also apply when \(ku_b\equiv0\bmod m\).
For \(k=1\) we have \(|a|<1/8\).
If \((k-1)|a|<1/8\), then \(k|a|<1/4\), so \(\|ka\|=k|a|\).
Induction yields \(K|a|<1/8\).

Since \(\sin(2\pi z)\ge4z\) for \(0\le z\le1/8\), the second line of (B) now gives
\[
 \operatorname{sgn}(a)D_{b,Ku}\ge\tfrac12 K|a|-2\eta
 \tag{5}
\]
with \(\operatorname{sgn}(0)=0\).
The orientation in (5) depends only on the two digits at position \(b\).
This permits averaging over both remaining parts of the frequencies.

<a id="means"></a>
## Conditional means and centered digit predictions

All expectations in this section concern a uniform frequency \(\tau\) on \(T_s\) for the fixed returned word.
The set contains zero.
Equip \(\mathbb C^n\) with the norm \(\|f\|_2^2=n^{-1}\sum_j|f(j)|^2\) and put
\[
 f_t(j)=\mathbf1_{\{j\in J\}}\exp(2\pi\mathrm i K A_j(t)),\qquad
 M_b=\mathbb E[f_{\tau}\mid \tau_1,\ldots,\tau_b],\qquad M_0=\mathbb E f_{\tau}.
\]
At a prefix \(p\) of length \(b-1\) having positive probability, write \(M_{p,r}\) for the value of \(M_b\) when the next digit is \(r\).
Consider two possible next digits \(r,r'\).
Take independent frequencies \(t,t'\) uniform on the respective sets of extensions of \((p,r)\) and \((p,r')\).
For this pair the mean of \(D_{b,K(t-t')}\) is
\[
 \operatorname{Im}\frac1n\sum_{j=b}^{n-1}
         W_{j-b} M_{p,r}(j)\overline{M_{p,r'}(j)}.
\]
Subtracting \(M_{p,r'}(j)\) from \(M_{p,r}(j)\) leaves the imaginary part unchanged.
The absolute value is at most \(\|M_{p,r}-M_{p,r'}\|_2\) by Cauchy–Schwarz and \(|M_{p,r'}(j)|\le1\).
In (5) the signed difference \(a=[r-r']_m/m\) is fixed throughout this average.
Consequently
\[
 K\frac{|[r-r']_m|}{m}\le
    2\|M_{p,r}-M_{p,r'}\|_2+4\eta.
 \tag{6}
\]

For each \(p\) choose a digit \(h(p)\) among its possible next digits minimizing the conditional mean of \([\tau_b-h(p)]_m^2\).
Use the same choice whenever that prefix occurs.
For \(t\in T_s\) record the centered prediction errors
\[
 z_b(t)=[t_b-h(t_1,\ldots,t_{b-1})]_m,\qquad 1\le b\le g.
\]
The map \(t\mapsto z(t)\in\mathbb Z^g\) is injective since the successive digits are recovered by adding the prediction to the error modulo \(m\), starting with the empty prefix.

Given \(p\), draw \(r,r'\) independently with the conditional law of \(\tau_b\).
The conditional mean squared prediction error is at most the mean of \([r-r']_m^2\) by the minimizing choice.
The mean squared distance of the two vectors in (6) is twice the conditional mean of \(\|M_b-M_{b-1}\|_2^2\), by expansion and independence.
Squaring (6) using \((x+y)^2\le2x^2+2y^2\) and averaging over prefixes yields
\[
 \mathbb E z_b(\tau)^2\le
 \frac{m^2}{K^2}\left(16\mathbb E\|M_b-M_{b-1}\|_2^2+32\eta^2\right).
\]
The difference \(M_b-M_{b-1}\) has conditional mean zero given the first \(b-1\) coordinates.
It is therefore orthogonal in mean square to all earlier differences and to \(M_0\).
Since \(M_g=f_{\tau}\), summing gives
\[
 \sum_{b=1}^g\mathbb E\|M_b-M_{b-1}\|_2^2
   =\mathbb E\|f_{\tau}\|_2^2-\|M_0\|_2^2\le1.
\]
Using \(K\ge(c_0/2)\sqrt{n/s}\) we conclude that
\[
 \boxed{\displaystyle
 \frac1{|T_s|}\sum_{t\in T_s}|z(t)|^2
   \le\frac{m^2}{K^2}(16+32g\eta^2)\le B s,\qquad
 B=\frac{128m^2}{c_0^2 n}(1+g\eta^2).}
 \tag{C}
\]
The predictions may depend on \(s,m,W\).
The constant \(B\) is independent of \(s\) and \(W\).

<a id="count"></a>
## Counting the frequencies and summing the products

For \(B>0\) put \(\Theta(B)=\sum_{r\in\mathbb Z}e^{-r^2/B}\).
By convexity of the exponential, (C) and injectivity give
\[
 |T_s|e^{-s}\le\sum_{t\in T_s} e^{-|z(t)|^2/B}
     \le\Theta(B)^g .
 \tag{7}
\]
When \(s>c_0^2n\), the same bound follows eventually from \(|T_s|\le m^g\le e^s\), since \(g\log(64n)=o(n)\).
Thus (7) holds for every \(s>0\).
Comparison of the sum over positive integers with the integral on the positive half-line gives \(\Theta(B)\le1+4\sqrt B\), using \(\int_0^\infty e^{-x^2}\,dx\le1+e^{-1}\).

The finite [cosine estimate in C1001 v1, (16)](Yin_C_G1001_v1.md#uniform) uses \(|\cos(\pi z)|\le e^{-2\|z\|^2}\).
On \(D\) the conditional Fourier formula preceding (3) therefore gives
\[
 \begin{aligned}
 m^g\Pr(VU_J\equiv0\bmod 2m\mid W)
 &\le\sum_{t\in G_m}e^{-2S(t)}\\
 &=\int_0^\infty 2e^{-2s}|T_s|\,ds
 \le 2\Theta(B)^g .
 \end{aligned}
 \tag{8}
\]
The integral identity sums \(\int_{S(t)}^\infty 2e^{-2s}\,ds\) over the finite group.
Off \(D\) the probability is zero.
Averaging over returns adds at most \(m^g(4n)^{-10d}\le1\) for the exceptional words in (B).
It follows that
\[
 F(m)\le3\Theta(B)^g\le3(1+4\sqrt B)^g .
\]
Substitution of \(\eta\) and \(g=d/2\) proves (1), and \(n=d^2\) gives (A).

For \(n=d^2\) and \(32n\le m<64n\) a power of two, retaining only the [uniform estimate (4) of C1001 v1](Yin_C_G1001_v1.md#statement) at the largest power of two at most \(2^{-8}\sqrt{n/g}\) gives \(\rho_m\le(C/\sqrt d)^g\) by inclusion of congruences when \(0<\mu\to0\).
The base in (A) is \(o(d^{-1/2})\) in this range.
For longer words with \(n\ge d^2\log(4d)\), the decreasing function \(\log(4n)/n\) gives \(d^2\log(4n)/n=O(1)\).
For those lengths (1) gives \(\rho_\infty\le[C\sqrt{(1+d\mu)/n}]^g\) by taking \(m=64n\).
Changing the length also changes the return event and the conditional probabilities.

<a id="cube"></a>
## A lower bound after an integral change of coordinates

Fix \(m\ge4\) a power of two and an integral matrix \(A\) of odd determinant independently of the words.
The vectors \(A^\top w\) for \(w\in\{-1,0,1\}^g\) are distinct modulo \(m\), since \(A^\top\) is invertible modulo \(m\) and the three digits have distinct residues.
For \(w\ne0\) the image has a nonzero coordinate modulo two by invertibility there.
Thus all these nonzero images occur in \(F(m)-F(m/2)\) in (2).
The other summands are nonnegative.

For real \(x_j\), telescoping the product and using \(|\cos x_j|\le1\) gives
\[
 1-\prod_j\cos x_j\le\sum_j(1-\cos x_j)\le\tfrac12\sum_j x_j^2 .
\]
Apply this pointwise with \(x_j=\pi w\cdot Av_j/m\), multiply by \(\mathbf1_D\) and average over returns.
For a uniform \(w\) on the cube, the coordinates are independent with mean zero and second moment \(2/3\).
Averaging over the cube consequently gives
\[
 3^{-g}\sum_w a_m(A^\top w)
 \ge \rho_1-\frac{\pi^2}{3m^2}
         \mathbb E_{\mathcal E}\left[\mathbf1_D\|AV\|_F^2\right].
\]
Dropping the indicator inside the subtracted term and removing \(a_m(0)=\rho_1\) from the sum proves (D).

<a id="example"></a>
## The quotient for a cyclotomic polynomial

Take \(P=X^d+1\) with \(d\ge2\) a power of two and \(n=d^2\).
This is a monic reciprocal polynomial with all roots on the unit circle.
The translate \(P(X+1)\) reduces to \(X^d\) modulo two by repeated squaring and has constant term two.
In a nontrivial monic integral factorization both factors would reduce to positive powers of \(X\), so their constant terms would both be even.
This contradicts the constant term and proves irreducibility.

At a return the formal series gives
\[
 q_s=\sum_{\substack{r\ge0\\rd\le s}}(-1)^rW_{s-rd}.
\]
For \(s<0\) the sum is empty.
For \(s<n\) it uses at most \(d\) digits.
The offsets \(h\) and \(d-h\) for \(1\le h<g\) have distinct residues modulo \(d\), so the two sums in a column entry use disjoint sets of digits.
The central entry uses just one sum.
In each case all indices are strictly below \(j\).

Apply [C1001 v1, (10)](Yin_C_G1001_v1.md#moment) to these coefficients, each zero or a sign.
Since the conditional probability of two holes is at most one, the expected square of each entry multiplied by \(\mathbf1_{\{j\in J\}}\) is at most \(2d\), using the formula for \(v'_j\) also outside \(J\).
Summing over \(g\) rows and \(n\) positions gives
\[
 \mathbb E_{\mathcal E}\|V\|_F^2\le2dng=n^2.
\]
For \(m\ge32n\) a power of two, (D) with \(A=I\) now gives
\[
 F(m)-F(m/2)\ge
  3^g\left(\tfrac12-\frac{\pi^2}{3072}\right)-1
  \ge0.49\cdot3^g-1 .
\]
This loss occurs in one step with the actual quotient and the conditional sign law.
Here \(\alpha^d=-1\), so the example also loses degree under powering.

<a id="limits"></a>
## The missing estimate on shrinking strict records

A strict record \(P\) of degree \(d\) attains the least positive logarithmic measure among all nonzero integral polynomials of degree at most \(d\), strictly below the minimum through degree \(d-1\).
By [C933 v35, (9) and the power argument](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies a sequence of such records with \(0<\mu\to0\), eventually satisfying the hypotheses above, for which every positive power of \(\alpha\) retains degree \(d\).
The proof of (1) uses the return probability from integrality and the smallness of \(\mu\).
It makes no comparison with competitors of degree at most \(d\).
For instance, on this hypothetical sequence the minimal polynomial of \(\alpha^2\) is again monic, integral and reciprocal, with the same degree and all power degrees preserved.
Its roots are the distinct squares of the original roots, so its measure is \(2\mu\).
It satisfies the hypotheses of (1) and fails strict minimality since \(P\) is a competitor of the same degree.

Take \(n=d^2\), let \(m_0\) be the largest power of two at most \(d^{1/3}\), and take the power of two \(32n\le m_*<64n\).
The [dyadic sum in C1001 v1](Yin_C_G1001_v1.md#lifts) equals \(\log(F(m_*)/F(m_0))\).
Its lower bound is at least \(g\log8-\log2-o(1)\).
The [proposed upper bound](Yin_C_G1001_v1.md#limits) would follow from \(F(m_*)\le2^g F(m_0)\) on a subsequence of every shrinking strict record sequence.
By (2) we have \(F(m_0)\ge\rho_1\ge1/2\), and (4) of C1001 v1 gives \(F(m_0)\le1+o(1)\).
In particular (D) shows that the proposed upper bound would require
\[
 \inf_{\substack{A\in M_g(\mathbb Z)\\\det A\ \mathrm{odd}}}
 \frac{\mathbb E_{\mathcal E}\|AV\|_F^2}{m_*^2}
 \ge \frac{3}{\pi^2}\bigl(\rho_1-o(1)\bigr)
\]
on the same subsequence, since \(F(m_*)-F(m_*/2)\le F(m_*)\).
The cyclotomic example violates this necessary condition outside the record hypotheses.

Even deleting the \(g\eta^2\) term from (C) leaves a coefficient of order \(m_*^2/n\) multiplying \(s\).
The resulting estimate from (7)–(8) would still have a factor of order \(n^{-1/2}\) in the base of the upper bound for \(\rho_{m_*}\).
The proposed upper bound requires order \(n^{-1}\) with control of the constant.

<a id="test"></a>
## A sufficient bound on the prediction errors

Here is a test of the additional information needed from strict minimality.
Use the sets \(T_s\) and the minimizing centered predictions of [the conditional mean argument](#means) at \(m=m_*\).
For \(s>0\) these predictions are defined by the uniform law on \(T_s\) alone, including for words outside the bounds in (B).
Put \(G=g\log m_*\).
Fix \(0<\varepsilon<\log(2/\Theta(1))\), possible since
\(\Theta(1)\le1+2e^{-1}/(1-e^{-3})<2\) by successive differences of the positive squares.
Suppose that along a subsequence of every shrinking strict record sequence, for each sufficiently large degree on that subsequence, every returned word satisfying \(D\) outside a single set of conditional probability at most \(m_*^{-g}\) obeys
\[
 \frac1{|T_s|}\sum_{t\in T_s}|z(t)|^2\le 2s+\varepsilon g
 \qquad(0<s\le G).
 \tag{9}
\]
Applying convexity as in (7) with denominator one gives
\(|T_s|\le e^{2s+\varepsilon g}\Theta(1)^g\) in this interval.
For \(s>G\) use \(|T_s|\le m_*^g\).
The integral in (8) and the exceptional probability then give
\[
 F(m_*)\le
  2G\bigl(e^\varepsilon\Theta(1)\bigr)^g
   +m_*^{-g}+1.
\]
Since \(G=O(g\log g)\) and \(e^\varepsilon\Theta(1)<2\), this is eventually at most \(2^{g-1}\le2^g F(m_0)\).
The first unsupported implication in this test is from shrinking strict minimality to (9).
The first differing digit supplies (C), and the later coefficients of the quotient recurrence enter (B) only through an average of cosines.
The argument leaves open whether those coefficients and the comparison with integral competitors can give the required further control.

## Assessment history

### Decision conditional-predictions

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:52 |
| status | proved |
| reason | I adopt the bounds (1), (A) and (D), the auxiliary estimates and sufficiency test after R2882. The parity indicator is inside the frequency average. I checked the common sign for descendants with fixed next digits, the variance sum for conditional means and the use of one exceptional set. The test (9) is sufficient and remains unproved on strict records. The example has zero measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v3](#statement) | Upper bound on simultaneous congruences using the first differing coordinate, an obstruction from small integral changes of basis and a test at large moduli. |
| argument | [Full parity condition](#parity) | Positivity after averaging at each frequency. |
| argument | [Two conditional sums](#digits) | Detecting the first different coordinate. |
| argument | [Signed separation](#phase) | Keeping track of the sign for all descendants. |
| argument | [Prediction](#means) | Summing the variances over successive coordinates. |
| argument | [Aggregation](#count) | From prediction errors to a sum over all frequencies. |
| argument | [Integer change of basis](#cube) | Lower bound for new characters using an odd determinant. |
| argument | [Power of two](#example) | Cyclotomic calculation. |
| argument | [Comparison](#limits) | Distance from the necessary scale. |
| argument | [Sufficient estimate](#test) | Required prediction errors and exceptional probability. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#statement) | Conditional word notation. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#parity) | Central parity and its probability. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#basis) | Integral coordinates of the ordered difference. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#endpoints) | Endpoint count and ordered product. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#holes) | Triangular coefficients at common letters. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#uniform) | Congruence expansion and bound on the first range. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#moment) | Conditional second moment. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#lifts) | Required accumulated excess. |
| support | [C1001 v1](Yin_C_G1001_v1.md#limits) | Origin of the question. |
| support | [C1001 v2](Yin_C_G1001_v2.md#statement) | Different index set for the central parity. |
| support | [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding) | Original ordered calculation. |
| review | [R2882](../audits/reviews/Yin_R_G2882_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-conditional-predictions)
