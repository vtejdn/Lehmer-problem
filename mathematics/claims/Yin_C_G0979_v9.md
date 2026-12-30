---
author: Yin
---

# Odd Euler exponents in a moving interval and the degree of a cyclotomic correction

<a id="origin"></a>
## Odd powers beyond the degree

I proposed the power sum comparison as a strategy delegate for Sheng Yin and developed this argument on 30 December 2026 UTC for [the rotation test in S68](../strategies/Yin_S_G0068.md#product-order).
The assignment follows the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question concerns the original polynomial in a pencil whose second entry uses the substitution \(X\mapsto-X\).
The [determinant in C979 v6](Yin_C_G0979_v6.md#statement) can lose the common input when it compares two products of rotations.
The odd part of the logarithm retains that input.

The [weighted estimate in C933 v210, (22)](Yin_C_G0933_v210.md#euler) and the [count in C979 v5, (10)](Yin_C_G0979_v5.md#indices) apply to initial segments.
We ask how much of the sum of absolute Euler exponents must come from \(N<j\le16N\) when \(N\) is at least the degree.
We compare a Hankel matrix of the original power sums with the matrices contributed by the proper divisors in Möbius inversion.
This comparison gives an explicit threshold beyond which every such interval has a large sum.
A separate finite calculation gives the degree cost of cancelling the odd exponents and relates it to the error in predicting power sums from earlier indices.

<a id="statement"></a>
## Degree cost, prediction error and lower bounds on late intervals

Use natural logarithms and the [total logarithmic Mahler measure of Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_i(X-\alpha_i)\right)=\log|a|+\sum_i\log^+|\alpha_i|,
 \qquad \log^+ x=\log\max(1,x)\quad(x\ge0).
\]
Here \(a\ne0\) and roots count with multiplicity.
Write \(\mu_{\rm M}\) for the Möbius function and \(\varphi\) for Euler's totient.

For \(F\in\mathbb Z[X]\) with \(F(0)=1\) use the [formal Euler exponents of C917 v22](Yin_C_G0917_v22.md#euler) and put
\[
 F(X)=\prod_{j\ge1}(1-X^j)^{a_j(F)},\qquad
 t_n(F)=-n[X^n]\log F,\qquad
 I_N=\{j\in\mathbb Z:N<j\le16N,\ j\ {\rm odd}\}
\]
for real \(N\ge1\) and positive integral \(n\).
The logarithm has constant term zero.
Set
\[
 A_N(F)=\sum_{j\in I_N}|a_j(F)|,\qquad
 B_N(F)=\sum_{j\in I_N}\varphi(j)|a_j(F)|.
\]
Let \(D_N(F)\) be the least degree of a product \(C\) of cyclotomic polynomials for which \(a_j(FC)=0\) on \(I_N\).
Use constant term one, including \(1-X\) at order one, and allow repetitions and the empty product.
The correction may change any other indices.

For odd \(v\ge1\) and \(n\in I_N\) define
\[
 \begin{aligned}
 b_v(F,N)&=\sum_{\substack{1\le j\le N\\j\ {\rm odd},\ v\mid j}}a_j(F),
 & c_v(n)&=\sum_{\operatorname{ord}\zeta=v}\zeta^n,\\
 R_N(n,F)&=t_n(F)-\sum_{\substack{v\le N\\v\ {\rm odd}}}b_v(F,N)c_v(n).
 \end{aligned}
\]
The second term predicts the power sum using the full sets of primitive roots in the earlier binomials.
We suppress \(F\) when it is understood.

**Finite comparisons.**
Put \(\ell(x)=1+\log\log(e^2x)\) for \(x\ge1\).
For every such \(F,N\) we have
\[
 \boxed{\quad
 \frac{B_N}{48\sqrt2}\le D_N\le 8B_N,\qquad
 \frac{A_N}{e^8\ell(16N)}\le\frac{B_N}{N}\le16 A_N .
 \quad}                                                               \tag{1}
\]
The construction for the upper degree bound leaves all odd indices above \(16N\) unchanged.
For either \(w(j)=1\) or \(w(j)=\varphi(j)\),
\[
 \boxed{\quad
 \frac18\sum_{j\in I_N}w(j)|a_j|
 \le\sum_{n\in I_N}w(n)\frac{|R_N(n)|}{n}
 \le8\sum_{j\in I_N}w(j)|a_j| .
 \quad}                                                               \tag{2}
\]
The [comparison under negation](#negation) gives the precise contribution of a prescribed first difference at \(N\).

**Arithmetic hypotheses for the lower bound.**
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\ge2\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Assume \([\mathbb Q(\alpha^a):\mathbb Q]=d\) for a root \(\alpha\) and every integer \(a\ge1\).
A [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records) attains the least positive measure among nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
Every hypothetical sequence of such records with \(\mu\to0^+\) satisfies the hypotheses eventually, by the reduction there.

List the roots \(\alpha_i\) so that \(h_i=\log^+|\alpha_i|\) decrease weakly.
Let \(s=\#\{i:h_i>0\}\), so \(1\le s\le d/2\) by reciprocity.
For \(1\le r\le s\) put
\[
 H_r=\sum_{i=1}^r h_i,\qquad Q_r=\sum_{i=1}^r h_i^2,\qquad
 \chi_r=\frac{rQ_r}{H_r^2},\qquad H_s=\mu .
\]

**Late intervals.**
For any even integer \(K\ge2\) and any \(1\le r\le s\) satisfying one of the conditions below,
\[
 \boxed{\quad
 N\ge \frac{64K d\log(2d)}{H_r}
 \quad\Longrightarrow\quad
 A_N(P)\ge \frac{2\varphi(K)}{K}\,Nd\,
                          \exp\left(\frac{N H_r}{2r}\right).
 \quad}                                                               \tag{3}
\]
Here \(K\) is the step of an arithmetic progression.

* For real \(p>2\) let \(\beta=1-1/p\).
  Take any maximizer \(r\) of \(H_j/j^\beta\) over \(1\le j\le s\), provided
  \[
       \theta_{p,K}=\left(\sum_{\substack{q\ge2\\(q,K)=1}}q^{1-p}\right)^{1/p}
                       \le 7/8 .
  \]
* Any \(r\) with \(\chi_r\le9/8\) works with \(K=2\).
  More generally, for a fixed \(C\ge1\), every \(r\) with \(\chi_r\le C\) works with the same \(K=K(C)\) given in the [estimate for the largest depths](#depths).

For every \(\epsilon>0\) take \(p=2+4\epsilon\) and set
\[
 Z=\left\lceil\max\left(2,(2^p/(p-2))^{1/(p-2)}\right)\right\rceil,
 \qquad K_\epsilon=\prod_{\substack{l\le Z\\l\ {\rm prime}}} l .
\]
Then
\[
 \boxed{\quad
 N\ge\frac{64K_\epsilon d\,s^{1/2+\epsilon}\log(2d)}{\mu}
 \quad\Longrightarrow\quad
 A_N(P)\ge\frac{2\varphi(K_\epsilon)}{K_\epsilon}\,Nd\,
                             \exp\left(\frac{N\mu}{2s}\right).
 \quad}                                                               \tag{4}
\]
In particular one can replace \(s^{1/2+\epsilon}\) in the threshold by \(d^{1/2+\epsilon}\).
One can also take \(K=2\) with \(s^{3/5}\) in the threshold and prefactor \(2\varphi(2)/2=1\).
If \(\chi_s\le C\), (3) gives a threshold \(64K(C)d\log(2d)/\mu\).
These estimates have no upper cutoff in \(N\).
For each fixed choice of \(K\) in (3), both \(B_N(P)/N\) and \(D_N(P)/N\) tend to infinity as \(d\to\infty\) in its range.
Indeed \(\varphi(j)\ge\sqrt{j/2}\) as proved [below](#degree), so \(B_N/N\ge A_N/\sqrt{2N}\).

<a id="divisors"></a>
## Recovering the exponents from the prediction error

Divide \(F\) successively by the factors already determined through degree \(j-1\).
The negative of the coefficient at \(j\) in the result is \(a_j(F)\), since \((1-X^j)^a=1-aX^j+O(X^{2j})\).
This gives unique integer exponents by induction, including for negative powers of the binomials.
The same recursion gives real exponents for real Taylor coefficients.
Each exponent depends continuously on the coefficients through its index by the finite binomial expansion.
Formal logarithmic differentiation and Möbius inversion give
\[
 t_n(F)=\sum_{j\mid n}j a_j(F),\qquad
 n a_n(F)=\sum_{q\mid n}\mu_{\rm M}(q)t_{n/q}(F).                       \tag{5}
\]
If \(F=\prod_i(1-\gamma_i X)\), then \(t_n(F)=\sum_i\gamma_i^n\).
The bases are the inverses of the roots of \(F\).
For \(P\), reciprocity gives \(P(X)=X^d P(1/X)=\prod_i(1-\alpha_iX)\), so \(t_n(P)=\sum_i\alpha_i^n\).

For odd \(j\), summing powers over all \(j\)-th roots of unity gives \(\sum_{v\mid j}c_v(n)=j\mathbf1_{j\mid n}\).
Every divisor of an odd \(n\) is odd.
Consequently
\[
 R_N(n)=\sum_{\substack{j\mid n\\j>N}}j a_j,\qquad
 \frac{R_N(n)}n=\sum_{\substack{k\mid n\\n/k>N}}\frac{a_{n/k}}k,\qquad
 a_n=\sum_{\substack{k\mid n\\n/k>N}}\frac{\mu_{\rm M}(k)}k
                                     \frac{R_N(n/k)}{n/k}.              \tag{6}
\]
The last formula follows by interchanging the two divisor sums and using \(\sum_{k\mid b}\mu_{\rm M}(k)=\mathbf1_{b=1}\).
All intermediate indices between \(j\) and \(n\) in that inversion lie in \(I_N\).
In both sums \(k\) is odd and strictly less than \(16\), even when \(n=16N\).
For either weight in (2), \(w(kj)\le k w(j)\), by the prime product for the totient in the weighted case.
Sum the two absolute value bounds in (6) by writing \(n=kj\).
Each \(j\) then has at most eight possible multipliers, proving (2).

Let \(L=\operatorname{lcm}(1,3,5,7,9,11,13,15)\).
For integral \(F\), (6) gives \(L R_N(n)/n\in\mathbb Z\).
Thus for \(0<\delta\le1\),
\[
 \frac{B_N}{N}\ge\frac{\delta}{8L}
 \#\{n\in I_N:R_N(n)\ne0,\ \varphi(n)\ge\delta n\}.                     \tag{7}
\]
Each index counted contributes at least \(\delta N/L\) to the middle sum of (2) with weight \(\varphi\).

<a id="degree"></a>
## The least degree needed to cancel the interval

Write \(\Psi_m=\Phi_m/\Phi_m(0)\), so \(\Psi_1=1-X\).
The [factorization in Bel17, pp. 3 and 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) gives \(1-X^j=\prod_{m\mid j}\Psi_m\) with \(\deg\Psi_m=\varphi(m)\).
By [the binomial coordinates in C147 v130](Yin_C_G0147_v130.md#coordinates),
\[
             a_j(\Psi_m)=
             \begin{cases}
              \mu_{\rm M}(m/j)&\text{if }j\mid m,\\
              0&\text{otherwise}.
             \end{cases}
\]
For \(j,r\ge1\) the prime product gives \(\varphi(jr)\ge\varphi(j)\varphi(r)\) and \(\varphi(j)\le\varphi(jr)\).
Also \(\varphi(b)^2/b\ge1/2\), since a prime power \(l^a\) contributes \(l^{a-2}(l-1)^2\), at least one except for \(2^1\), which contributes \(1/2\).

For every real \(x>0\),
\[
 \begin{aligned}
 \sum_{x/16\le r\le x}\frac1{\varphi(r)}
 &\le \frac{16}{x}\sum_{r\le x}\frac r{\varphi(r)}
  =\frac{16}{x}\sum_{b\le x}\frac{\mu_{\rm M}(b)^2}{\varphi(b)}
                                      \left\lfloor\frac xb\right\rfloor\\
 &\le16\sqrt2\sum_{b\ge1} b^{-3/2}\le48\sqrt2 .
 \end{aligned}
\]
The equality expands \(\prod_{l\mid r,\ l\ {\rm prime}}(1+1/(l-1))\).
The last sum is at most \(1+\int_1^\infty t^{-3/2}\,dt\).
Take \(x=m/N\) and \(r=m/j\).
The relation \(\varphi(j)\le\varphi(m)/\varphi(m/j)\) for \(j\mid m\) then gives
\[
 B_N(\Psi_m)\le\sum_{\substack{j\mid m\\j\in I_N}}\varphi(j)
                          \le48\sqrt2\,\varphi(m).
\]
Since exponents add under multiplication, \(B_N(C)\le48\sqrt2\deg C\) for any cyclotomic product.
Cancellation on \(I_N\) gives \(B_N(C)=B_N(F)\).

Conversely, for each \(m\in I_N\) put \(u_m=-\sum_{j\in I_N,\ m\mid j} a_j(F)\).
For \(n\in I_N\) the contribution of the signed list is
\[
 \sum_{\substack{m\in I_N\\n\mid m}}\mu_{\rm M}(m/n)u_m
 =-\sum_{\substack{j\in I_N\\n\mid j}}a_j(F)\sum_{n\mid m\mid j}\mu_{\rm M}(m/n)
 =-a_n(F).
\]
For \(u_m\ge0\) use \(\Psi_m^{u_m}\) and for \(u_m<0\) use \(\Psi_{2m}^{-u_m}\).
Indeed for odd \(m,n\) the conditions \(n\mid2m\) and \(n\mid m\) coincide, and \(\mu_{\rm M}(2m/n)=-\mu_{\rm M}(m/n)\) when \(n\mid m\).
Also \(\varphi(2m)=\varphi(m)\).
Every affected odd index divides some \(m\in I_N\).
The degree is at most
\[
 \sum_{j\in I_N}|a_j(F)|\sum_{\substack{m\mid j\\m\in I_N}}\varphi(m)
 \le8B_N(F)
\]
because \(j/m\) is odd and less than \(16\).
This proves existence and the first comparison in (1).

<a id="primes"></a>
## The weight lost by counting exponents alone

For comparison, [Williams, Theorem 1 at modulus one](../audits/literature/Wil74/Yin_U001.md#prime-product) gives an asymptotic for the finite prime product.
We give elementary bounds sufficient here.
For \(x\ge2\) let \(P_*(x)=\prod_{l\le x,\ l\ {\rm prime}}(1-1/l)^{-1}\).
Then
\[
                \log x\le P_*(x)\le e^4(1+\log x).                    \tag{8}
\]
The expansion contains \(\sum_{j\le x}1/j\ge\log(\lfloor x\rfloor+1)\).
For \(b=\lfloor x\rfloor\), each prime \(l\le b\) divides \(b!\) to exponent at least \(\lfloor b/l\rfloor\ge b/(2l)\).
Hence \(\sum_{l\le x,\ l\ {\rm prime}}(\log l)/l\le2\log x\) by \(\log b!\le b\log b\).
Put \(v=1+1/\log x\).
The logarithm of \(P_*(x)\prod_{l\le x,\ l\ {\rm prime}}(1-l^{-v})\) is at most
\[
 \sum_{\substack{l\le x\\l\ {\rm prime}}}
          \frac{l^{-1}-l^{-v}}{1-l^{-1}}
 \le\frac{2}{\log x}\sum_{\substack{l\le x\\l\ {\rm prime}}}\frac{\log l}{l}
 \le4
\]
by \(1-e^{-u}\le u\) for \(u\ge0\).
The remaining inverse product is at most \(\sum_{j\ge1}j^{-v}\le1+1/(v-1)\), proving (8).

For \(j\ge1\) apply (8) with \(x=2+\log j\).
Each prime divisor above \(x\) contributes at most \(2/x\) to \(\log(j/\varphi(j))\), and there are at most \(\log j/\log2\) such primes.
Their total logarithmic contribution is at most four.
It follows that \(j/\varphi(j)\le e^8\ell(j)\).
This proves the remaining inequalities of (1) by \(N<j\le16N\).

<a id="negation"></a>
## The residual logarithm under negation

For odd \(j\) write \(f_j(X)=(1-X^j)/(1+X^j)\) and put
\[
 U_N(F)=\frac{F(-X)}{F(X)}
          \prod_{\substack{j\le N\\j\ {\rm odd}}} f_j(X)^{a_j(F)}.
\]
Only the odd binomials change under negation, so formally \(U_N(F)=\prod_{j>N,\ j\ {\rm odd}} f_j^{-a_j(F)}\).
The expansion \(-\log f_j=2\sum_{k\ge1,\ k\ {\rm odd}}X^{jk}/k\) gives
\[
           \tfrac12[X^n]\log U_N(F)=R_N(n,F)/n\qquad(n\in I_N).        \tag{9}
\]
For odd integral \(N\), lowering the prescribed exponent at \(N\) by one replaces \(U_N(F)\) by \(U_N(F)/f_N\) and adds \(\mathbf1_{N\mid n}N/n\) to the right side.
Thus the adjustment affects only \(3N,5N,\ldots,15N\) in this interval.

For cyclotomic products \(Q_1,Q_2\) take \(F=P^2 Q_1 Q_2\).
Then \(F(-X)/F(X)\) is the quotient of \(P(-X)Q_2(-X)/(P(X)Q_1(X))\) by its value at \(-X\).
The degree estimate for a single product and (2) give
\[
 2B_N(P)
 \le 48\sqrt2\,(\deg Q_1+\deg Q_2)
           +4\sum_{n\in I_N}\varphi(n)\big|[X^n]\log U_N(F)\big|.        \tag{10}
\]
Indeed \(2a_j(P)=a_j(F)-a_j(Q_1Q_2)\), and (9) evaluates the middle sum of (2).
This comparison charges both cofactors and leaves their degrees unrestricted.

There is an exact formula when the odd part of the cofactor quotient is prescribed.
Let \(N\) be an odd integer and suppose
\[
 \frac{Q_2(-X)}{Q_1(X)}
   =W(X)\prod_{\substack{j\le N\\j\ {\rm odd}}} f_j(X)^{a_j(P)-\mathbf1_{j=N}},
 \qquad W(-X)=W(X),\qquad W(0)=1
\]
for a rational function \(W\).
Put \(S(X)=F(-X)/F(X)\).
The ratio \(P(-X)Q_2(-X)/(P(X)Q_1(X))\) equals \(W U_N(P)/f_N\).
Since \(f_j(-X)=1/f_j(X)\) for odd \(j\), we have \(U_N(P)(-X)=1/U_N(P)(X)\).
Dividing this ratio by its value at \(-X\) cancels \(W\) and gives
\[
 S=(U_N(P)/f_N)^2,\qquad
 \frac14[X^n]\log S=\frac{R_N(n,P)}n+\mathbf1_{N\mid n}\frac Nn
                                     \qquad(n\in I_N).                  \tag{10a}
\]
In particular \(S=1+4X^N+O(X^{N+1})\) since \(U_N(P)=1+O(X^{N+1})\).
For both weights in (2) we obtain
\[
 \left|
 \frac14\sum_{n\in I_N} w(n)\big|[X^n]\log S\big|
       -\sum_{n\in I_N}w(n)\frac{|R_N(n,P)|}n
 \right|\le 7w(N).                                                     \tag{10b}
\]
Indeed the reverse triangle inequality leaves at most \(w(kN)/k\le w(N)\) for each of the seven odd multipliers \(3\le k\le15\).
Thus the exact prescription isolates the original exponents regardless of the cofactor degrees.

<a id="matrices"></a>
## Power sums sampled on one progression

Keep the arithmetic hypotheses on \(P\).
Take even \(K\ge2\) and an integer \(M\) coprime to \(K\) with
\[
 8N<M\le16N,\qquad M-2K(d-1)>N .
\]
Put \(J=\{M-Kb:0\le b\le2d-2,\ b\in\mathbb Z\}\) and \(A(J)=\sum_{n\in J}|a_n(P)|\).
Every member of \(J\) is odd, positive and coprime to \(K\).
For \(0\le i,j<d\), set \(n_{ij}=M-K(i+j)\) and form the two Hankel matrices
\[
 T_{ij}=t_{n_{ij}}(P),\qquad E_{ij}=n_{ij}a_{n_{ij}}(P).
\]
Use the Euclidean operator norm and decreasing singular values \(\sigma_j\), numbered from one.
Each fixed sum \(i+j\) selects an antidiagonal.
The matrix with ones on this antidiagonal and zeros elsewhere has norm one because it maps the corresponding coordinate vectors to distinct coordinate vectors and annihilates the rest.
Thus \(\|E\|\le M A(J)\), with each distinct index charged once.

For \(1\le l\le d\) let \(V_{il}=\alpha_l^{-Ki}\).
By (5) and reciprocity,
\[
                 T=V\operatorname{diag}(\alpha_l^M)V^{\mathsf T}.       \tag{11}
\]
The transpose is ordinary.
Since the inverse list is the original list, the bases \(\alpha_l^{-K}\) are the roots of the full power polynomial \(P_{[K]}(X)=\prod_l(X-\alpha_l^K)\).
Its coefficients are integral by symmetry.
The degree hypothesis gives \(d\) distinct bases, since the images of \(\alpha^K\) under the \(d\) embeddings of \(\mathbb Q(\alpha)\) are all distinct.
In particular \(V\) is invertible and \(|\det V|^2=|\operatorname{disc}P_{[K]}|\ge1\) by the [polynomial discriminant formula](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).

Set \(z_j=\log^+\sigma_j(V^{-1})\) and \(L_K=d\log(1+d)+2K(d-1)\mu\).
The inverse singular values are the reciprocals in reverse order.
Consequently
\[
 \begin{aligned}
 2\sum_{j=1}^d z_j
 &=2\sum_{j=1}^d\log^+\sigma_j(V)-2\log|\det V|\\
 &\le\log\det(I+V^*V)
 \le\sum_{l=1}^d\log\left(1+\sum_{i=0}^{d-1}|\alpha_l|^{-2Ki}\right)
 \le L_K .
 \end{aligned}                                                         \tag{12}
\]
The first bound uses \(\max(1,x)^2\le1+x^2\).
The second bounds the squared volume of the columns of the vertical stack of \(I,V\) by the product of their squared lengths.
For the last bound, each logarithm is at most \(\log(1+d)+2K(d-1)\log^+(|\alpha_l|^{-1})\), and the sum of these inverse depths is \(\mu\).

<a id="ranks"></a>
## How the proper divisors change the singular values

Form a decreasing list \(y\) from \(q\) copies of \(h_l/q\) for each \(1\le l\le d\) and each \(2\le q\le16N\) with \((q,K)=1\).
Append zeros as needed and write \(Y_r=\sum_{j=1}^r y_j\).
This list is common to all the chosen progressions.
For every \(1\le r\le s\) we claim
\[
 \boxed{\quad
 M(H_r-Y_r)\le 2\sum_{j=1}^r z_j + r\log\big(M(d^2+A(J))\big).
 \quad}                                                               \tag{13}
\]

For each \(q\ge2\), the average of \(\lambda^n\) over \(\lambda^q=\alpha_l\) vanishes if \(q\nmid n\) and equals \(\alpha_l^{n/q}\) otherwise.
Indeed the \(q\) roots form one translate of the \(q\)-th roots of unity.
With \(v(\lambda)=(\lambda^{-Ki})_{0\le i<d}\), (5) gives the exact matrix identity
\[
 E-T=\sum_{\substack{2\le q\le M\\(q,K)=1}}
 \frac{\mu_{\rm M}(q)}q\sum_{l=1}^d\sum_{\lambda^q=\alpha_l}
                 \lambda^M v(\lambda)v(\lambda)^{\mathsf T}.           \tag{14}
\]
Every divisor of every \(n_{ij}\) is at most \(M\) and coprime to \(K\).
For each allowed \(q\) the entry in position \(i,j\) uses \(\lambda^{M-K(i+j)}\) and the factor \(1/q\) averages over exactly \(q\) roots.
Since the functional \(v^{\mathsf T}\) has Euclidean norm \(\|\overline v\|_2=\|v\|_2\), each outer product with its scalar \(\lambda^M\) has rank one and norm
\[
             \sum_{i=0}^{d-1}|\lambda|^{M-2Ki}
                      \le d\exp(Mh_l/q).
\]
All exponents \(M-2Ki\) are positive, which controls the terms with \(|\lambda|<1\) as well.

For each \(l,q\) assign the \(q\) copies of \(h_l/q\) to the \(q\) roots \(\lambda\) in any order.
For \(1\le j\le d\) remove the terms of (14) corresponding to the first \(j-1\) positions in \(y\), allowing absent terms for \(q>M\) or zero Möbius coefficient.
The removed sum has rank at most \(j-1\).
Every remaining term before division by \(q\) has norm at most \(d\exp(My_j)\).
For each \(q\) at most \(dq\) terms remain, so their total norm after division is at most \(d^2\exp(My_j)\).
Thus \(T\) differs from a matrix of rank at most \(j-1\) by a matrix of norm at most \(M(d^2+A(J))\exp(My_j)\).
The kernel of the low rank matrix meets the span of the first \(j\) right singular vectors of \(T\) in a nonzero vector.
Testing a unit vector there gives
\[
                \log^+\sigma_j(T)\le My_j+\log\big(M(d^2+A(J))\big).
\]

By the [exterior power comparison in C917 v83](Yin_C_G0917_v83.md#matrix-sums), the product of the first \(r\) singular values is the norm on the \(r\)-th exterior power.
In singular vector bases the diagonal entries on that power are products over the \(r\)-element subsets, proving the formula.
Apply submultiplicativity to \(V^{-1}T(V^{-1})^{\mathsf T}\).
The ordinary transpose preserves singular values, as follows by transposing a singular value decomposition and conjugating the two unitary bases.
By (11) the logarithm on the diagonal side is \(M H_r\) for \(r\le s\).
Replacing the logarithms on the other side by positive parts and using the last bound proves (13).

One can also retain the full \(p\)-norm of the depths.
For \(p>2\) and \(\theta_{p,K}<1\),
\[
 M(1-\theta_{p,K})\left(\sum_{i=1}^s h_i^p\right)^{1/p}
 \le 2\left(\sum_{j=1}^s z_j^p\right)^{1/p}
                  +s^{1/p}\log\big(M(d^2+A(J))\big).                    \tag{14a}
\]
To see this, move \(M Y_r\) to the right in (13) for each \(1\le r\le s\).
Multiply by \(h_r^{p-1}-h_{r+1}^{p-1}\ge0\), with \(h_{s+1}=0\), and sum.
The left side is \(M\sum_{j=1}^s h_j^p\).
On the right the terms are \(h_j^{p-1}\) times \(M y_j+2z_j+\log(M(d^2+A(J)))\).
Hölder's inequality bounds each of these three sums by the \(p\)-norm of its second factor times \((\sum_{j=1}^s h_j^p)^{1-1/p}\).
The \(p\)-th power sum of the entire list \(y\) is at most \(\theta_{p,K}^p\sum_{j=1}^s h_j^p\) because order \(q\) contributes \(q\) copies of each \(h_j/q\).
Dividing by the common positive factor proves (14a).

<a id="selection"></a>
## Choosing how many depths to retain

For \(p>2\), \(\beta=1-1/p\), take a maximizer \(r\) from the first condition of (3).
Linearly interpolate \(H_j\) between the integers from \(H_0=0\) to \(H_s=\mu\), writing the result \(H(t)\).
By maximality at the integers and concavity of \(t^\beta\) between consecutive integers,
\[
                H(t)\le H_r(t/r)^\beta\qquad(0\le t\le s).
\]
If \(k_q\) of the largest \(r\) entries of \(y\) are taken from order \(q\), their sum is at most \(H(k_q/q)\).
In fact the first \(k_q\) entries at that order include \(\lfloor k_q/q\rfloor\) full groups of \(q\) and the corresponding fraction of the next group when there is a remainder.
We have \(k_q/q\le s\) and \(\sum_q k_q\le r\).
Hölder's inequality with exponents \(1/\beta\) and \(p\) now gives
\[
 Y_r\le\frac{H_r}{r^\beta}\sum_q k_q^\beta q^{-\beta}
 \le\frac{H_r}{r^\beta}\left(\sum_q k_q\right)^\beta
                     \left(\sum_q q^{1-p}\right)^{1/p}
 \le\theta_{p,K}H_r.                                                   \tag{15}
\]
The sums here use \(q\ge2\) coprime to \(K\).
The exponent is \(-p\beta=1-p\), accounting for all \(q\) copies.

For \(K_\epsilon\) every such \(q\) exceeds \(Z\), so the sum of \(q^{1-p}\) is at most \(\int_Z^\infty t^{1-p}\,dt=Z^{2-p}/(p-2)\le2^{-p}\).
Also \(\beta=1/2+\epsilon/(1+2\epsilon)\le1/2+\epsilon\).
Since \(H_r\ge\mu(r/s)^\beta\) and \(H_r/r\ge\mu/s\), (3) implies (4).
For \(p=5/2,\ K=2\), convexity bounds \(q^{-3/2}\) by the mean of \(t^{-3/2}\) on \([q-1,q+1]\) for every odd \(q\ge3\).
These intervals have disjoint interiors, giving
\[
         \theta_{5/2,2}^{5/2}\le\tfrac12\int_2^\infty t^{-3/2}\,dt
                 =2^{-1/2},\qquad \theta_{5/2,2}\le 2^{-1/5}<7/8 .
\]
Here \(\beta=3/5\), proving the other stated specialization of (3).

<a id="depths"></a>
## A bound using the largest depths directly

For \(K=2\) and \(1\le r\le s\) set \(u=\sqrt{Q_r/(8r)}\).
By Cauchy–Schwarz, \(u\ge H_r/(\sqrt8\,r)>h_r/3\).
All entries from \(l>r\) are at most \(h_r/3\), since \(q\ge3\).
Write \(x_+=\max(x,0)\).
Charging \(u\) per selected entry and summing all the excess gives
\[
 \begin{aligned}
 Y_r
 &\le ru+\sum_{l=1}^r\sum_{\substack{q\ge3\\q\ {\rm odd}}}(h_l-qu)_+\\
 &\le ru+\sum_{l=1}^r\frac{(h_l-2u)_+^2}{4u}
 \le 2ru-H_r+\frac{Q_r}{4u}
 =(\sqrt{2\chi_r}-1)H_r .
 \end{aligned}                                                         \tag{16}
\]
The first sum uses \(q(h_l/q-u)_+=(h_l-qu)_+\).
The second bound again uses convexity on \([q-1,q+1]\) and integrates \((h_l-tu)_+/2\) from \(2\) to infinity.
The last inequality replaces the squared positive parts by full squares.
In particular \(\chi_r\le9/8\) gives \(Y_r\le H_r/2\).

For a general \(C\ge1\), let \(b\) be the product of primes through \(\lceil\exp(128C)\rceil\), and \(K(C)\) the product of primes through \(b\).
By (8), \(\varphi(b)/b\le1/(128C)\).
For \(x\le b\) there is no \(2\le q\le x\) coprime to \(K(C)\).
For \(x>b\), counting in complete and partial periods modulo \(b\) gives at most \(2x\varphi(b)/b\) such \(q\), since \(b\mid K(C)\).
Their sum is at most \(2x^2\varphi(b)/b\).

Keep the entries of \(y\) coming from \(l\le r\) and sort them separately.
For \(t>0\) the number above \(t\) is at most \(2Q_r\varphi(b)/(bt^2)\), by summing \(q\) for \(q<h_l/t\) at each \(l\).
The \(j\)-th largest is therefore at most \(\sqrt{2Q_r\varphi(b)/(bj)}\), by letting \(t\) increase to that value of the entry when it is positive.
Since \(\sum_{j\le r}j^{-1/2}\le2\sqrt r\), the first \(r\) contribute at most \(2\sqrt{2rQ_r\varphi(b)/b}\le H_r/4\) if \(\chi_r\le C\).
Every entry from \(l>r\) is at most \(h_r/(b+1)\), so at most \(r\) of them contribute at most \(H_r/(b+1)\le H_r/4\).
Thus \(Y_r\le H_r/2\) for this step as well.

<a id="size"></a>
## A uniform lower estimate for the input measure

To control the logarithm of the endpoint explicitly we use only
\[
                        \mu\ge 1/(512d^2).                             \tag{17}
\]
We specialize the [determinant of C230 v1](Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) to \(k=S=1\), using one prime and simple nodes throughout.
Take \(b=64d^2\).
A prime \(l>4d\) divides \(\binom b{b/2}\).
Indeed for each prime the exponent in this binomial coefficient is
\(\sum_{a\ge1}(\lfloor b/l^a\rfloor-2\lfloor b/(2l^a)\rfloor)\), by counting multiples in each factorial.
Each summand is zero or one and vanishes for \(l^a>b\), so the largest power of that prime dividing the binomial coefficient is at most \(b\).
If all prime divisors were at most \(4d\), the binomial coefficient would be at most \(b^{4d}\).
As the largest coefficient of \((1+X)^b\) it is at least \(2^b/(b+1)>b^{4d}\).
For the strict inequality use \(\log_2 b=6+2\log_2 d\le5d\) and \(1+(4d+1)5d<64d^2\).

Use \(4d<l\le64d^2\) as above.
The full \(l\)-th power polynomial is integral and irreducible of degree \(d\) by symmetry and preservation of degree.
Its measure is \(l\mu\), so it has no common root with \(P\).
The [corrected full power resultant in Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) uses every conjugate.
Here \(P_{[l]}\equiv P\bmod l\) since the elementary symmetric polynomials of the \(l\)-th powers reduce to the \(l\)-th powers of the original integral coefficients with their signs.
Thus the product of \(P_{[l]}(\alpha_i)\) is a nonzero multiple of \(l^d\), by writing \(P_{[l]}=P+lB\) and using integrality and symmetry of \(\prod_i B(\alpha_i)\).

In the Vandermonde determinant on the two lists \((\alpha_i)\) and \((\alpha_i^l)\), the cross differences give precisely this product up to sign.
Both internal Vandermonde determinants have modulus at least one by their nonzero integral discriminants.
Bounding the full volume by the product of column norms gives
\[
       l^d\le (2d)^d\exp\big((2d-1)(1+l)\mu\big),
\]
since a column at \(z\) has norm at most \(\sqrt{2d}\max(1,|z|)^{2d-1}\).
We obtain \(\mu\ge d\log2/((2d-1)(1+64d^2))\ge1/(512d^2)\), using \(\log2\ge1/2\).

<a id="windows"></a>
## Summing over disjoint progressions

In both cases of (3) we have \(Y_r\le7H_r/8\).
For a progression as in (11), \(M>8N\) gives \(M(H_r-Y_r)\ge NH_r\).
Since \(M\le16N\), (12) and (13) therefore imply
\[
             N H_r\le L_K+r\log\big(16N(d^2+A(J))\big).               \tag{18}
\]
Set \(T_0=64K d\log(2d)/H_r\).
For every \(N\ge T_0\),
\[
                L_K+r\log(32Nd^2)\le N H_r/2 .                         \tag{19}
\]
Indeed \(H_r\ge h_1\ge\mu/s\ge\mu/d\ge1/(512d^3)\) by (17), and \(\mu\le1\).
Consequently
\[
 \begin{aligned}
 L_K&\le(1+2K)d\log(2d),\\
 \log(32T_0d^2)&\le\log\big(2^{20}K d^6\log(2d)\big)
                                      \le(27+K)\log(2d).
 \end{aligned}
\]
Since \(r\le d\) and \(28+3K\le32K\), these bounds prove (19) at \(T_0\).
The derivative of \(NH_r/2-r\log(32Nd^2)\) is \(H_r/2-r/N>0\) for \(N\ge T_0\).
This gives (19) even when \(N\) grows arbitrarily fast.
From (18) and (19),
\[
 d^2+A(J)\ge 2d^2\exp(NH_r/(2r)),\qquad
 A(J)\ge d^2\exp(NH_r/(2r)).
\]

We have \(N\ge Kd\) by \(H_r\le\mu\le1\).
In each reduced residue class modulo \(K\), take the largest integer \(M_0\le16N\) in the class.
For \(0\le j< b_0=\lfloor4N/(Kd)\rfloor\) take
\[
                  M_j=M_0-K(2d-1)j .
\]
Each progression ending at \(M_j\) uses \(2d-1\) indices.
The smallest of all the indices in the class exceeds \(16N-K(2d-1)b_0\ge8N\), since \(M_0>16N-K\).
Thus the progressions satisfy the conditions at (11) and are disjoint both within and across classes.
Since \(b_0\ge2N/(Kd)\), their contributions prove (3).

<a id="primorial"></a>
## A correction of linear degree with many odd exponents

Let \(Q\) be the product of the odd primes up to \(x\), with \(x\to\infty\), and take \(F=\Phi_Q\), \(N=\varphi(Q)\).
Write \(t=Q/N=P_*(x)/2\).
By (8), \(t\to\infty\) and \(t/2\le x\) eventually.
Every odd squarefree integer \(r\in[t/8,t/2]\) divides \(Q\).
There are at least \(t/96\) of them for all sufficiently large \(t\).
Indeed the interval has length \(3t/8\) and at least \(3t/16-1\) odd integers.
The count divisible by a square \(k^2\) for some \(k\ge3\) is at most
\[
          (3t/8)\sum_{k\ge3}k^{-2}+\sqrt{t/2}
                  \le t/6+\sqrt{t/2},
\]
using \(1/9+\int_3^\infty v^{-2}\,dv=4/9\).
Each such squarefree \(r\) gives a distinct \(j=Q/r\in[2N,8N]\) with \(|a_j(F)|=1\).
Since \(N\le Q\le x^x\), we have \(\ell(16N)\le3\log x\) for large \(x\).
Thus
\[
                   A_N(F)\ge\ell(16N)/576,\qquad D_N(F)\le N .
\]
The correction \(\Phi_{2Q}\) cancels every odd exponent by the sign calculation in the [degree comparison](#degree).
This shows the logarithmic loss in (1) is needed in order of magnitude for general inputs.
Here \(m(F)=0\).

<a id="mesh"></a>
## What one missing finite place allows

We give a second control in which the early primitive multiplicities have large total degree.
Let \(h\) run through sufficiently large positive integers.
Form a squarefree \(Q\) by multiplying successive primes greater than \(h^2\), stopping at the first product for which \(Q/\varphi(Q)\ge h\).
The lower bound in (8) ensures termination after deleting the fixed initial prime set for each \(h\).
The last factor increases the ratio by at most \(1+1/(h^2-1)\), so \(Q/\varphi(Q)<2h\).
Put \(d=\varphi(Q)+4\).
Every proper divisor of \(Q\) is less than \(2\varphi(Q)/h<d\), and \(Q>16d\) eventually since \(\varphi(Q)\ge h^2\).

For real \(F\) of constant term one define \(V_d(F)=\sum_{v\le d,\ v\ {\rm odd}}\varphi(v)|b_v(F,d)|\).
With \(u=1/h\), start at the real monic reciprocal polynomial
\[
         F_0(X)=\Phi_Q(X)(1-e^{2u}X^2)(1-e^{-2u}X^2).
\]
The even factor has only even Euler indices, by applying the recursion in \(X^2\).
The exponents of \(\Phi_Q\) are \(\mu_{\rm M}(Q/j)\) on the divisors of \(Q\) and zero elsewhere.
Consequently \(A_d(F_0)=0\).
Also \(A_{d^4}(F_0)=0\) since \(Q<2h\varphi(Q)<d^4\).
For every proper divisor \(v\mid Q\) the sum of \(\mu_{\rm M}(Q/j)\) over \(v\mid j\mid Q\) is zero.
Truncation at \(d\) removes exactly the term \(j=Q\), giving \(b_v(F_0,d)=-1\).
All other \(b_v(F_0,d)\) vanish.
As \(\sum_{v\mid Q}\varphi(v)=Q\), we obtain
\[
               V_d(F_0)=Q-\varphi(Q),\qquad m(F_0)=2u .
\]

First replace the negative root pair \(-e^u,-e^{-u}\) by \(-e^{u+\delta},-e^{-u-\delta}\) with \(\delta>0\), retaining monicity.
This preserves reciprocity and constant term one and gives a unique root of largest modulus.
The four real roots are distinct and off the unit circle, and the roots of \(\Phi_Q\) are simple on the circle.
For a monic reciprocal approximation \(F\) of the same degree denote by \(V(F)\) the matrix in (11) at step \(K=2\), with its own roots.
For each fixed \(h\), a sufficiently small \(\delta\) and then all sufficiently close such real approximations \(F\) satisfy
\[
 \begin{aligned}
 |m(F)-2/h|&<h^{-2}, & A_d(F)+A_{d^4}(F)&<1/h,\\
 V_d(F)&>(Q-\varphi(Q))/2, & |\det V(F)|&<e^{-d^3},
 \end{aligned}                                                         \tag{20}
\]
and the unique largest modulus persists in the second perturbation.

All neighborhood sizes here may depend on the degree and on the already selected perturbation.
The finite exponent lists are continuous by the recursion at (5).
For continuity of the roots, the zeros of a monic polynomial with lower coefficients of modulus at most \(B\) have modulus at most \(1+B\), by comparison of the leading term with a geometric sum.
From every convergent coefficient sequence one can thus extract a subsequence of ordered root lists converging coordinatewise.
The product formula identifies the limiting multiset with the roots of the limiting polynomial, with multiplicities.
This proves continuity of the sum of positive log moduli, as in the [fixed degree comparison in C904 v28](Yin_C_G0904_v28.md#contraction).
It also proves that disjoint small disks about the simple roots after the first perturbation each contain exactly one root eventually, since any contrary subsequence has the same multiset limit.
The disks can preserve the strict gap between the largest modulus and all the others.
The absolute determinant varies continuously by the same subsequence argument, since permutations preserve its modulus and all limiting roots are nonzero.
It vanishes at \(F_0\) because \(e^u,-e^u\) have equal inverse squares.
This proves the last bound in (20) by taking both perturbations sufficiently small at the fixed degree.

Adapt the [rounding argument in C917 v31](Yin_C_G0917_v31.md#mesh) to this even degree.
For large \(f\) take \(F=D/3^f\), where \(D\) is reciprocal integral of degree \(d\) with leading and constant coefficients \(3^f\).
Round each interior coefficient below the middle of the scaled target to an integer of parity \(\binom dj\bmod2\) at index \(j\), then reflect it.
Choose the middle coefficient so that \(D(1)\equiv2\bmod4\) and the coefficient is \(1\bmod3\).
The other coefficients contribute an even sum to \(D(1)\), so the middle coefficient is even, as is \(\binom d{d/2}=2\binom{d-1}{d/2-1}\).
The two conditions give a residue class modulo twelve, with rounding error at most six.
Thus \(F\) approaches the target as \(f\to\infty\) for fixed \(h,\delta\), and we can enforce (20).

The middle coefficient is prime to the leading coefficient, so \(D\) is primitive and \(F\) has exact denominator \(3^f\).
We have \(D(X)\equiv(1+X)^d\bmod2\), hence \(D(X+1)\equiv X^d\bmod2\), and \(D(1)\equiv2\bmod4\).
These are the shifted Eisenstein conditions with odd leading coefficient.
Indeed a rational factorization into positive degrees would give integer factors by clearing denominators and taking primitive parts, since the product of primitive polynomials is primitive by reduction modulo each prime.
Both factors would retain their degrees modulo two and reduce to positive powers of \(X\).
Their constant terms would make the constant of \(D(X+1)\) divisible by four.
Thus \(D(X+1)\), and hence \(F\), is irreducible over \(\mathbb Q\).

As in the [unique largest conjugate argument of C345 v142](Yin_C_G0345_v142.md#family), a torsion quotient of two distinct roots would persist under an automorphism of the splitting field sending the first to the root of largest modulus.
Such an automorphism exists by irreducibility.
The second image would be a different root of that same modulus.
It follows that the powers of the \(d\) roots stay distinct for each positive exponent, so each power of a root retains degree \(d\).
At each finite place away from three the monic \(F\) has integral coefficients, so its roots are integral there and reciprocity gives the same for their inverses.
Here \(V_d(F)/d\to\infty\), \(A_d(F)+A_{d^4}(F)\to0\) and \(m(F)\to0^+\).
The primitive integer representative has \(m(D)=f\log3+m(F)\).
For \(F\) we have \(s\le d\), \(m(F)\ge1/h\) and \(h\le\sqrt d\), so
\[
 128d\,s^{3/5}\log(2d)/m(F)\le128d^{21/10}\log(2d)<d^4
\]
eventually.
Thus even the late conclusion for \(K=2,\ p=5/2\) would fail on these monic rational inputs.
Preservation of degree gives \(0<|\det V(F)|<e^{-d^3}\), so \(\sum_j\log^+\sigma_j(V(F)^{-1})>d^3\).
This violates the upper bound in (12) for large \(d\), precisely where integrality supplied the lower bound on the discriminant.

<a id="limits"></a>
## What remains near the degree

There is also an integral control with all powers retaining degree.
Use [C345 v142, (2) and the Perron family](Yin_C_G0345_v142.md#family) with \(n=3^j\), \(j\ge1\), and
\[
 P_n(X)=1-2X^{n-1}-X^n-2X^{n+1}+X^{2n},\qquad d=2n .
\]
That result gives irreducibility, reciprocity, a unique largest conjugate and a positive lower bound on \(m(P_n)\) as \(n\to\infty\).
The coefficients of \(\log P_n\) through \(16d=32n\) come only from the first \(48\) powers of \(P_n-1\), since \(32n/(n-1)\le48\).
The sum of absolute coefficients of \(P_n-1\) is six.
By convolution and the triangle inequality the sum of absolute coefficients of the logarithm through \(32n\) is at most \(\sum_{k=1}^{48}6^k/k\).
In (5) the terms with \(n'\le32n\) and \(t_{n'/q}(P_n)\ne0\) have \(q\le48\), since \(n'/q\ge n-1\).
Using \(t_{n'/q}(P_n)/n'=-([X^{n'/q}]\log P_n)/q\) and summing first at fixed \(q\) gives
\[
             A_d(P_n)\le
             \left(\sum_{q=1}^{48}\frac1q\right)
             \left(\sum_{k=1}^{48}\frac{6^k}{k}\right).
\]
Thus integrality, reciprocity and preservation of degree alone permit bounded sums on this interval.

For the arithmetic inputs of (3), the discrepancy defining \(R_N(n,P)\) also makes sense at all positive odd \(n\), and is zero for \(n\le N\).
As a sequence in \(j\ge0\) with \(n=2j+1\), it has the distinct bases
\[
        \alpha_i^2,\qquad
        \zeta^2\quad(\operatorname{ord}\zeta=v,\ v\le N\ {\rm odd},
                                            \ b_v(P,N)\ne0).
\]
The coefficients are \(\alpha_i\) and \(-b_v(P,N)\zeta\), respectively.
The first bases are distinct by the degree of the square and nontorsion by irreducibility and positive measure.
Squaring is injective on the union of the odd order roots of unity.
Consequently the shortest recurrence has order
\[
               d+\sum_{\substack{v\le N,\ v\ {\rm odd}\\ b_v(P,N)\ne0}}
                                                     \varphi(v).
\]
Indeed the product of the linear factors at these bases annihilates the sequence, and evaluating any recurrence on as many successive shifts as there are bases gives an invertible Vandermonde system forcing its polynomial to vanish at each base.
The same system excludes that many consecutive zeros.
The order involves all the earlier primitive sets.
A bound forcing discrepancies by this argument would need to control their combined size relative to the available interval.

For \(N=d\) the step \(K=2\) permits the progressions at (11).
The left side of (13) is at most \(16d\mu\) there, and the allowance \(L_K\) in (12) already includes \(d\log(1+d)\).
The proof gives no growing lower bound at \(N=d\) or on a guaranteed interval with \(N/d\) bounded as \(\mu\to0^+\).
An initial lower bound leaves open the contribution from indices at most \(N\).
None of the examples supplies a shrinking sequence of integral strict records.

One sufficient test in the remaining range is to force the count in (7) to tend to infinity for some fixed \(\delta>0\) on the actual records.
By (1) and (7) this would preclude cancellation of the interval at degree \(O(N)\).
For the prescription in (10a), (2) and (10b) transfer such growth to the odd logarithm of \(S\).
Passing from the logarithm on this interval to the measure of a third line remains a separate question.
The more general comparison (10) also charges the cofactor degrees.

## Assessment history

### Decision cost-of-odd-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:40 |
| status | proved |
| reason | I adopt (1) through (20) and the scope examples after R2827. I checked the divisor inversion on the same interval for both weights, the multiplicity of the auxiliary roots in (14) and the loss in the determinant estimate (12). The lower bounds are on late intervals with the stated dependence on the depth sums and progression step. The rational example retains a denominator at three. It supplies no shrinking integer family. The range near the degree and a general upper bound on the measure of a third line remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C979 v9](#statement) | Degree cost and prediction error for odd Euler exponents in a moving interval and growth in the indicated late ranges. |
| argument | [Prediction error](#divisors) | Inversion in the two weighted sums. |
| argument | [Least degree](#degree) | Signed cancellation using the two possible cyclotomic indices. |
| argument | [Unweighted count](#primes) | Elementary comparison of the totient with the index. |
| argument | [Negation](#negation) | Residual logarithm, the cofactor contribution and the change at the prescribed order. |
| argument | [Progressions](#matrices) | Vandermonde factors and the inverse bound. |
| argument | [Divisors](#ranks) | Rank comparison for all proper divisors and the sampled exponents. |
| argument | [Choice of rank](#selection) | Power sums of depths and the step for each exponent. |
| argument | [Concentration](#depths) | Alternative steps for the same rank. |
| argument | [Measure](#size) | Explicit preliminary lower bound. |
| argument | [Disjoint progressions](#windows) | Endpoint size, constants and thresholds. |
| argument | [Cyclotomic control](#primorial) | The logarithmic loss for counting without the totient. |
| argument | [One missing place](#mesh) | Reciprocal rational approximations and the loss at three. |
| argument | [Scope](#limits) | Fixed positive examples, recurrence and the unresolved initial range. |
| dependency | [C917 v22](Yin_C_G0917_v22.md#euler) | Formal Euler recursion for normalized polynomials. |
| dependency | [C147 v130](Yin_C_G0147_v130.md#coordinates) | Binomial coordinates of a normalized cyclotomic polynomial. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation for shrinking strict records. |
| dependency | [C917 v83](Yin_C_G0917_v83.md#matrix-sums) | Matrix norms on exterior powers. |
| dependency | [C345 v142](Yin_C_G0345_v142.md#family) | Integral control using the explicit Perron polynomials. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with total logarithmic measure. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, degrees and binomial factorization. |
| support | [Wil74](../audits/literature/Wil74/Yin_U001.md#prime-product) | Comparison with the fixed-modulus asymptotic only. |
| support | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde normalization after powering. |
| support | [C230 v1](Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | Method of the simple-node determinant proved here. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Full power resultant convention. |
| support | [C904 v28](Yin_C_G0904_v28.md#contraction) | Fixed degree root continuity. |
| support | [C917 v31](Yin_C_G0917_v31.md#mesh) | Earlier rounding construction adapted to the reciprocal setting. |
| support | [C933 v210](Yin_C_G0933_v210.md#euler) | Earlier estimate on an initial segment. |
| support | [C979 v5](Yin_C_G0979_v5.md#indices) | Earlier support count before a cutoff. |
| review | [R2827](../audits/reviews/Yin_R_G2827_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cost-of-odd-intervals)
