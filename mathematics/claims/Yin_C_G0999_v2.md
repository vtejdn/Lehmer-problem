---
author: Yin
---

# Szegő composition in a polynomial pencil with missing coefficients

<a id="origin"></a>
## Can a contraction supply two more lines?

I began this proof for Sheng Yin at 2026-12-30T09:41 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S68](../strategies/Yin_S_G0068.md#mechanism) is how to obtain three distinct lines of small total logarithmic measure from one shrinking record while retaining a nontorsion root after common division.
As strategy delegate I proposed composing one integral multiple with two polynomials whose roots lie on the unit circle.
The [convolution estimate in C917 v193](Yin_C_G0917_v193.md#transfer) controls each entire output.
Here we require both outputs to be integral and to span a pencil containing the input.
The coordinating researcher supplied the obstruction at an interior coefficient of modulus one and its application to two repeated blocks.
In this proof assignment I extended that argument to all embeddings and compared the two kernels by a derivative at \(-1\) and a finite Fourier approximation.
This gives a restriction even for wide gaps whose two edges have coefficients of modulus greater than one.

<a id="statement"></a>
## The coefficient conditions and the bounds

Use natural logarithms, probability arclength \(\nu\) on \(\mathbb T\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 m(A)=\int_{\mathbb T}\log|A|\,d\nu
     =\log|a|+\sum_j\log^+|\alpha_j|,\qquad
 A=a\prod_j(X-\alpha_j)\ne0.
\]
Roots count with multiplicity and \(\log^+x=\log\max(1,x)\) for \(x\ge0\).
For a pair write \(h(A,B)=\int_{\mathbb T}\log\max(|A|,|B|)\,d\nu\).
Use [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) including zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic irreducible reciprocal of even degree \(d\ge2\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Let \(C\) be any monic reciprocal product of cyclotomic polynomials, including the empty product.
Put
\[
 R=PC=\sum_{j=0}^N r_jX^j,\qquad N=2n,\qquad K_0=(1+X)^N.
\]
We take \(N\) even throughout the kernel estimates.
There is no bound on the degree or multiplicities of \(C\).
All constants below are absolute unless a dependence is indicated.
Asymptotic bounds involving \(x=\log(1/\mu)\) apply for sufficiently small \(\mu>0\).

A kernel is a monic real reciprocal polynomial \(K\) of degree \(N\) with all roots on \(\mathbb T\).
Reciprocity means \(X^NK(1/X)=K(X)\).
Write
\[
 \beta_j(K)=\binom Nj^{-1}[X^j]K,\qquad
 R\star_N K=\sum_{j=0}^N r_j\beta_j(K) X^j .
\]
Then \(R\star_N K_0=R\), and every kernel gives a monic reciprocal output with constant one and
\[
                    0\le m(R\star_N K)\le\mu .                       \tag{1}
\]
For \(i=1,2\) take \(B_i=R\star_N K_i\).
Require \(R,B_1,B_2\) pairwise distinct and
\[
             B_1-R=c(B_2-R),\qquad c\ne0,1.                          \tag{2}
\]
The common normalization makes distinctness equivalent to nonproportionality.
The relation is equivalent to vanishing of the coefficients of
\[
                    E=K_1-K_0-c(K_2-K_0)                             \tag{3}
\]
at every \(j\) with \(r_j\ne0\).
For outputs in \(\mathbb Z[X]\) the additional condition is \(r_j\beta_j(K_i)\in\mathbb Z\) at each such \(j\).
No arithmetic condition is imposed on a kernel coefficient that the input annihilates.

For a number field \(k\subset\mathbb C\) require \(B_i\in\mathcal O_k[X]\), and require realizations of both \(B_i^\sigma\) by kernels at every embedding \(\sigma:k\hookrightarrow\mathbb C\).
The kernels may be chosen separately at each embedding.
The scalar \(c\) belongs to \(k\) by taking any nonzero coefficient of \(B_2-R\) in (2).
Use \(\sigma c\) in (3) at that embedding.
We say that a root survives if some root \(\alpha\) of \(P\) satisfies \(B_1(\alpha)\ne0\), equivalently \(B_2(\alpha)\ne0\).
Indeed \(P\) has simple roots of infinite order and they are the only nontorsion roots of \(R\).
The monic greatest common divisor of the triple is \(\gcd(B_1,B_2)\).

**A quadratic change of the multipliers.**
Define
\[
 L=\sum_{j=0}^N j(N-j)r_jX^j,\qquad
 g=\operatorname{cont}L,
\]
where content is the positive gcd of the coefficients.
Then \(P\nmid L\), and
\[
 \begin{aligned}
 K(t)&=(1+X)^{N-2}\big((1+X)^2-tX\big),\qquad 0\le t\le4,\\
 R_t&=R\star_N K(t)=R-\frac{t}{N(N-1)}L,\\
 &\boxed{\quad \frac{g}{N(N-1)}\ll \mu^{1/12}x^{-1/4}.\quad}
 \end{aligned}                                                       \tag{4}
\]
In particular even a single nonzero \(t\) in this interval giving \(R_t\in\mathbb Z[X]\) is excluded eventually.
For algebraic integral outputs the same conclusion holds if every conjugate of \(t\) belongs to this interval.

**Width and agreement at the ends.**
Suppose that \([X^j]E=0\) for \(0\le j\le W\), where \(0\le W\le n\) is an integer.
This means its support lies in \(|j-n|<r\) for \(r=n-W\), by reciprocity.
For \(r=0\) the relation holds identically.
We have
\[
 \begin{aligned}
 h(B_1,B_2)&\le\mu+h(K_1,K_2),\\
 h(K_1,K_2)&\le 2(r+1)\log 2,\qquad
 h(K_1,K_2)\ll \frac{N}{W+1}.
 \end{aligned}                                                       \tag{5}
\]
Assume a rational direction and survival, meaning \(B_i=R+t_i S\) for a primitive \(S\in\mathbb Z[X]\) with \(P\nmid S\) and distinct nonzero real \(t_i\).
Before requiring integrality of \(B_i\),
\[
 \boxed{\quad |t_1-t_2|\ll
  \mu^{1/12}x^{-1/4}
   \min\{16^r,\exp(A N/(W+1))\}\quad}                                 \tag{6}
\]
for an absolute \(A\).
With integral outputs, including algebraic integral outputs in this rational direction with (3) vanishing through \(W\) at every embedding, it follows that
\[
      r\ge \frac{x}{48\log 2}+\frac{\log x}{16\log 2}-O(1),
      \qquad W+1\ll N/x.                                             \tag{7}
\]

**Coefficient fields.**
Allow a direction over \(k\), impose the integral conditions at all embeddings, and assume a root survives.
With a common \(W\) as in (5) at all embeddings, the absolute degree \(e=[k:\mathbb Q]\) satisfies
\[
                          e\,\frac{N}{W+1}\gg x.                     \tag{8}
\]
For the next assertion take [shrinking strict records](Yin_C_G0933_v35.md#records) and put \(E_\infty=\mathbb Q(\mu_\infty)\), where \(\mu_\infty\) denotes all roots of unity.
If \([k E_\infty:E_\infty]\le D_0\) and \(W\ge\eta N\) for fixed \(D_0\) and \(\eta>0\), the maximum degree \(l\) of the two outputs after common division must satisfy
\[
                           l\gg_{\eta,D_0}d/\mu .                     \tag{9}
\]
These estimates use the arithmetic of the pair before invoking any three-line gap.

**An interior coefficient and a central gap.**
For any monic integral reciprocal input of even degree, a strict interior coefficient of modulus one at an even index precludes (2) with the integral conditions at every embedding.
The same holds for such a coefficient at an odd index if there is any occupied even strict interior index.
More generally, [the comparison of two occupied indices](#indices) gives (16) with no field degree bound.
In particular the proposed input \(F(X)(1+X^{D+2r})\), for monic integral reciprocal \(F\) of degree \(D\) with a nontorsion root and \(r\ge1\) integral, never works.

More generally for \(R=PC\) write
\[
                        w=\max\{j\le n:r_j\ne0\}.
\]
Suppose the relation of the kernels is allowed to fail only in \(|j-n|<n-w\) at every embedding.
This is automatic when the two end intervals are fully occupied.
For sufficiently small \(\mu\), no such construction with a surviving root exists in a rational direction over any field or in any direction of bounded absolute field degree.
The threshold in the second assertion can depend on the degree bound.
The [examples below](#padding) show that the condition on a coefficient of modulus one can fail even with a growing central gap and the original \(P\) as the sole nontorsion factor.

<a id="composition"></a>
## Composition and the joint integral

For polynomials \(U,V\) of degree at most \(N\) with nonzero constant coefficients use the same coefficient formula for \(U\star_N V\).
The estimate
\[
                        m(U\star_N V)\le m(U)+m(V)                    \tag{10}
\]
is the de Bruijn–Springer inequality with the unsigned Szegő composition of [Pritsker, Pri08, printed pp. 255–256, (1.1) and Theorem 1.1](../audits/literature/Pri08/readme.md).
The [retained statement](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) gives the multiplicative inequality for complex coefficients.
The section [Sources and scope in L461](../ledger/Yin_L_G0461_v1.md) covers the original online text at statement level.
The chapter PDF was unavailable locally and I made no new inspection of its proof.
For clarity I give a direct argument for all the uses here, where the constant coefficients are nonzero.

Divide out the constants and write \(U=\prod_{i=1}^N(1+a_iX)\) and \(V=\prod_{i=1}^N(1+b_iX)\), allowing zero parameters.
The resulting composition has constant one and is affine separately in each parameter.
When all parameters have modulus one it has no zero in the open unit disk.
To see this, use the [symmetric polynomial of C917 v203](Yin_C_G0917_v203.md#polarization)
\[
 \mathcal V(z_1,\ldots,z_N)
   =\sum_{j=0}^N \binom Nj^{-1}[X^j]V\, e_j(z_1,\ldots,z_N)
\]
with \(e_j\) the elementary symmetric polynomial and \(e_0=1\).
The composition at \(X\) equals \(\mathcal V(a_1X,\ldots,a_NX)\).

For any symmetric polynomial affine in each of \(m\) remaining variables with diagonal \(Q(z)\), fixing one variable at \(u\) gives the new diagonal
\[
                         Q(z)+(u-z)Q'(z)/m.
\]
Indeed the \(m\) partial derivatives agree on the diagonal and sum to \(Q'\).
If \(Q\) has no zero in the open disk, this property persists for \(|u|<1\).
For \(|z|<1\) a zero of the new diagonal would require \(z\ne u\) and
\[
                \frac1{z-u}=\frac1m\sum_{Q(\gamma)=0}\frac1{z-\gamma}.
\]
Pad the sum by zeros to \(m\) terms.
Each summand belongs to the closed disk \(\{v:|zv-1|\ge |v|\}\), as is seen by squaring and using \(|z|<1\).
The left side lies outside it since \(|u|<1\).
This contradicts convexity.
Starting with \(V\) and fixing all variables proves the assertion, so the measure is zero by Jensen's formula.

For an affine function \(f\) of one parameter and \(|u|<1\) with \(f(u)\ne0\), apply Jensen's formula to \((1+\bar u Z)f((u+Z)/(1+\bar u Z))\).
The prefactor has measure zero, so \(\log|f(u)|\) is at most the mean of \(\log|f|\) for the corresponding image of circle probability.
For \(|u|>1\) apply this to \(Z f(1/Z)\) at \(1/u\), paying \(\log|u|\).
For \(|u|=1\) keep the parameter fixed, and at a zero of \(f\) use the trivial upper bound for \(-\infty\).
Apply these inequalities one parameter at a time to the value of the composition on the circle, integrating also in \(X\).
The log moduli are bounded above on the compact sets used, and the constant term one makes their means in \(X\) nonnegative.
Thus the iterated integrations are legitimate, with zeros allowed by integrating the negative parts.
The final mean is zero and the accumulated cost is \(\sum_i(\log^+|a_i|+\log^+|b_i|)\).
Restoring the constants gives (10).

Each kernel has measure zero, so (1) follows.
For two polynomials with constant one, Jensen's formula in \(\zeta\) gives
\[
                  h(U,V)=\int_{\mathbb T}m(U+\zeta V)\,d\nu(\zeta).
\]
The inner mean in \(\zeta\) at fixed \(X\) is \(\log\max(|U(X)|,|V(X)|)\) almost everywhere.
It is integrable since it dominates \(\log|U|\) and is bounded above.
Apply (10) with \(U=R\) and \(V=K_1+\zeta K_2\) for \(\zeta\ne-1\).
Integration proves the first inequality of (5).

<a id="poles"></a>
## The determinant and the scale of the separation

For integral polynomials \(S,R\) as in (6) the only nonzero nontorsion poles of \(S/R\) are the roots of \(P\), all simple.
The [pole classes of C147 v304](Yin_C_G0147_v304.md#models) allow common factors and any matrix \(M\in\mathrm{SL}_2(\mathbb C)\) acting on \((S,R)^{\mathsf T}\).
The [estimate of C147 v310](Yin_C_G0147_v310.md#poles) for \(m(R)\le1\) gives
\[
 H=\int_{\mathbb T}\log\|M(S,R)^{\mathsf T}\|_\infty\,d\nu\ge0,\qquad
                  \mu\gg(1+H)^3 e^{-24H}.                            \tag{11}
\]
Here the polynomial of the order-one class is \(P\).
The same inequality applies when \(P\) is the polynomial of a single other positive pole order and the denominator still has measure at most one.

Take \(M=(t_1-t_2)^{-1/2}\left(\begin{smallmatrix}t_1&1\\t_2&1\end{smallmatrix}\right)\), using either square root.
The determinant before rescaling is \(t_1-t_2\), so the new determinant is one and
\[
 H=h(B_1,B_2)-\tfrac12\log|t_1-t_2|.
\]
First (11) gives \(24H\ge x-O(1)\).
Taking a twelfth root in (11) and substituting this lower bound into the factor \(1+H\) gives
\[
 e^{-2H}\ll\mu^{1/12}(1+H)^{-1/4}\ll\mu^{1/12}x^{-1/4},\qquad
 |t_1-t_2|\ll e^{2h(B_1,B_2)}\mu^{1/12}x^{-1/4}.                    \tag{12}
\]
This calculation also allows one parameter to be zero.

<a id="content"></a>
## The content of the second order expression

The quadratic in \(K(t)\) has both roots on the circle for \(0\le t\le4\), including the repeated endpoints.
At \(1\le j<N\) we have
\(\binom{N-2}{j-1}/\binom Nj=j(N-j)/(N(N-1))\).
This gives the formula for \(R_t\) with both end coefficients unchanged.

We have \(L=(N-1)XR'-X^2R''\).
Choose a root \(\alpha\) of \(P\) of maximum modulus.
It is simple in \(R\) and \(|\alpha|>1\).
Counting all other roots \(\beta\) of \(R\) with multiplicity gives
\[
 \frac{L(\alpha)}{\alpha R'(\alpha)}
      =N-1-2\sum_{\beta\ne\alpha}\frac{\alpha}{\alpha-\beta}.
\]
For \(v=\beta/\alpha\) the real part of \(1/(1-v)\) is
\(\tfrac12+(1-|v|^2)/(2|1-v|^2)\).
Every term has real part at least \(1/2\), with strict inequality for \(\beta=\alpha^{-1}\).
Thus \(L(\alpha)\ne0\).

Take \(S=L/g\) in (12) and use the two outputs \(R_0,R_4\).
Their parameters in the direction \(S\) differ by \(4g/(N(N-1))\) in absolute value.
Their joint integral is at most
\[
 \mu+h\big((1+X)^N,(1+X)^{N-2}(1-X)^2\big)\le\mu+2\log2
\]
by factoring out the common power of measure zero.
This proves (4).
The output \(R_t\) is integral over \(\mathbb Z\) coefficientwise precisely when \(tg/(N(N-1))\) is an algebraic integer, by an integral linear combination of the coefficients of \(S\) giving one.
With \(t\) rational this means an ordinary integer.
If the output is integral and all conjugates of \(t\) lie in \([0,4]\), the resulting algebraic integer has every conjugate of modulus less than one for sufficiently small \(\mu\).
Its integer norm forces \(t=0\).
The argument for (4) also works in odd degree with the same \(P\) and reciprocal cyclotomic padding.

<a id="polar"></a>
## Removing the identity kernel and comparing Fourier coefficients

We first prove the estimate of order \(N/(W+1)\) in (5).
For a kernel \(K\ne K_0\) put
\[
 a=N-[X]K,\qquad
 T_K=\frac{NK-(1+X)K'}{a(1-X)} .
\]
The numerator is the polar derivative at \(-1\) in the [convention of C934 v13](Yin_C_G0934_v13.md#polar).
We give the calculation at this boundary point directly.

Group the roots into inverse pairs, including pairs at \(1\) and \(-1\).
The multiplicity at \(1\) is even by the constant term and that at \(-1\) is then even by the degree.
Thus
\[
 K=\prod_{j=1}^n Q_j,\qquad Q_j=(1+X)^2-u_jX,\quad 0\le u_j\le4,
 \qquad a=\sum_j u_j>0 .
\]
The identity \(2Q_j-(1+X)Q'_j=u_j(1-X)\) gives
\[
 T_K=\sum_j\frac{u_j}{a}\prod_{p\ne j}Q_p,\qquad
 V_K=\frac{(1-X^2)T_K}{K}=\sum_j\frac{u_j}{a}\frac{1-X^2}{Q_j}.
\]
Each fraction on the right is the average of \((1+\lambda X)/(1-\lambda X)\) over the two numbers of modulus one in \(Q_j=(1-\lambda X)(1-\bar\lambda X)\), with repetition.
Hence \(V_K(0)=1\) and \(\Re V_K>0\) in the disk.
The monic reciprocal \(T_K\) has degree \(N-2\), constant one and no zero in the disk, so all its roots are on \(\mathbb T\).
In degree zero \(T_K=1\).

For any rational \(V\) holomorphic in the open disk with \(\Re V>0\) and \(V(0)=1\), we have
\[
 \int\log^+|1/V|\,d\nu
     \le\int\log|1+1/V|\,d\nu=\log2 .                                \tag{13}
\]
Indeed \(1/V\) also has positive real part there and nonnegative real part at regular boundary values.
The rational function \(1+1/V\) has no poles or zeros inside, so Jensen applied to its reduced numerator and denominator gives the equality.
Consequently
\[
                  h(K_1,K_2)\le h(T_{K_1},T_{K_2})+2\log2             \tag{14}
\]
by factoring out \(1-X^2\) of measure zero and bounding each inverse separately.

For \(W\ge1\), the vanishing in (3) gives \(a_1=c a_2\), where \(a_i=N-[X]K_i>0\).
The operator \(K\mapsto NK-(1+X)K'\) kills \(K_0\) and lowers the order of the error by at most one.
Since \(1-X\) is a unit at zero,
\[
                            T_{K_1}-T_{K_2}=O(X^W).
\]
Write \(f_i=\log|T_{K_i}|\) on \(\mathbb T\).
Their Fourier coefficients agree at every \(|j|<W\).
Indeed the logarithms vanishing at zero agree through degree \(W-1\).
Taking real parts on concentric circles gives the assertion there and then on the boundary.
For a factor \(1-\lambda X\) with \(|\lambda|=1\), the logarithm on radius \(\rho<1\) has coefficients \(-\lambda^j\rho^j/j\) for \(j>0\).
Square summability gives the boundary limit in \(L^2\), with real part equal almost everywhere to the boundary log modulus by pointwise convergence off the root.

Use [C933 v183, (14)](Yin_C_G0933_v183.md#smoothing) with \(m_0=\lfloor(W+1)/2\rfloor\).
The same trigonometric polynomial \(J_{m_0}\) of degree at most \(2m_0-2<W\) gives
\[
 J_{m_0}*f_1=J_{m_0}*f_2,\qquad
 \|f_i-J_{m_0}*f_i\|_1\ll (N-2)/m_0.
\]
Both means vanish, so \(h(T_{K_1},T_{K_2})=\tfrac12\|f_1-f_2\|_1\ll N/(W+1)\).
This proves the assertion by (14).
For \(W=0\) the pointwise bound \(2^N\) on each kernel suffices.

<a id="width"></a>
## Removing a central interval by differentiation

In exact collinearity the two normalized polar derivatives coincide, so (14) costs at most \(2\log2\).
To retain an explicit constant for positive \(r\), write a kernel of degree \(2m\) as
\[
 F=X^m f(X+X^{-1}),\qquad
 F_* = X^{m-1}f'(X+X^{-1})/m .
\]
Here \(f\) is monic with roots in \([-2,2]\) by the inverse pairs.
For \(m\ge1\) the derivative has all roots in this interval by Rolle's theorem with multiplicities, so \(F_*\) is another kernel or the constant one.
Direct differentiation gives
\[
 \frac{m F-XF'}{m F}=\frac{(1-X^2)F_*}{F}
      =\frac1{2m}\sum_{\beta:F(\beta)=0}\frac{\beta+X}{\beta-X}.
\]
The last expression has positive real part in the disk and value one at zero.
By (13), applying this operation to both kernels costs at most \(2\log2\) in recovering the original joint integral.

In the coordinate \(Y=X+X^{-1}\), the Laurent polynomial \(X^{-n}E\) has degree less than \(r\) as a polynomial in \(Y\) if \(r>0\).
Indeed each \(X^j+X^{-j}\) for \(j>0\) is monic of degree \(j\) in \(Y\) by the two-term recurrence.
After \(r\) successive operations the error is zero and the image of \(K_0\) is \((1+X)^{2(n-r)}\), since its initial trace polynomial was \((Y+2)^n\).
If either new kernel equals this image, both do by (3) with \(c\ne0\).
Otherwise exact collinearity gives the bound \(2\log2\) just proved.
The constant case has joint integral zero.
This proves the remaining estimate of (5).

Combining (5) with (12) proves (6), since \(\exp(4(r+1)\log2)=16^{r+1}\) and \(\mu\le1\).
In a rational direction with integral outputs, both \(t_i\) are algebraic integers by primitivity of \(S\).
At every embedding (6) applies with the same \(S\).
The product of all moduli of the nonzero difference is at least one, so each uniform upper bound in (6) must be at least one.
The first choice in the minimum gives
\[
             r\log16\ge x/12+(\log x)/4-O(1),
\]
and the second gives \(AN/(W+1)\ge x/12+(\log x)/4-O(1)\).
This proves (7).

<a id="fields"></a>
## Recovering an integral pole over the rationals

We now allow coefficients in a number field throughout the direction polynomial.
Suppose \(B_1,B_2\) satisfy the field and survival hypotheses of (8).
Let \(\mathbb E_\sigma\) be the uniform average over the \(e\) embeddings of \(k\), counting complex conjugates separately.
By (1) the mean sum of the three measures is at most \(3\mu\).

Write \(R=aB_1+bB_2\) with \(a,b\in k^\times\), \(a+b=1\).
Apply [C972 v2, (2)](Yin_C_G0972_v2.md#statement) to the row \((R,B_1,B_2)\) and comparison row \((1,1,1)\).
All constants are one, the comparison entries are integral and zero-free, and the initial order of \(B_1\) is zero.
The discrepancy \(J=\operatorname{ord}_0(R-B_1)\) is positive and finite.
The three differences have this same order by (2).
Writing \(\delta_{UV}=[X^J]\,(U-V)\), the cited estimate gives \(\mathbb E_\sigma|\log|\sigma\delta_{UV}||\ll1\) for each pair.
In particular \(a=\delta_{R B_2}/\delta_{B_1 B_2}\) and \(b=\delta_{R B_1}/\delta_{B_2 B_1}\) satisfy
\(\mathbb E_\sigma\log^+(|\sigma a|+|\sigma b|)\ll1\).
Hence (5) gives
\[
                 \mathbb E_\sigma h(R,B_1^\sigma)\ll N/(W+1).        \tag{15}
\]

In the polynomial
\[
                  \prod_\sigma(R+ZB_1^\sigma)=\sum_{j=0}^e Z^j U_j
\]
all \(U_j\) have rational integer coefficients by Galois invariance and integrality.
Fix a surviving root \(\alpha\) and let \(q\) be the number of embeddings with \(B_1^\sigma(\alpha)\ne0\).
The chosen inclusion gives \(q\ge1\).
After taking out \(R^{e-q}\) in \(U_q\), exactly one summand is nonzero at \(\alpha\), the product over these \(q\) embeddings.
Thus \(U_q/R^e\) has a pole of order \(q\) at \(\alpha\) and by rationality at every root of \(P\).
All other poles are torsion.
Pointwise, both \(|U_q|\) and \(|R|^e\) are bounded by \(2^e\prod_\sigma\max(|R|,|B_1^\sigma|)\).
It follows that
\[
                     h(U_q,R^e)\ll e N/(W+1).
\]
For \(e\mu\le1\) use (11) with the identity matrix and the order-\(q\) class to prove (8).
For \(e\mu>1\) the bound follows from \(e>1/\mu\).

<a id="degree"></a>
## The degree remaining after common division

Now assume the additional hypotheses of (9).
A strict record attains the least positive logarithmic measure among all nonzero integer polynomials through degree \(d\), strictly below the minimum through degree \(d-1\).
By [C933 v35, (9) and the norm descent](Yin_C_G0933_v35.md#records), shrinking records eventually have the hypotheses on \(P\) above and every positive power of a root retains degree \(d\).
The [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of each root of \(P\) is \(\mu/d\).

Let \(G=\gcd(B_1,B_2)\) be monic over \(k\).
By (2) it divides \(R=(B_1-cB_2)/(1-c)\).
The monic factors \(G,B_1/G,B_2/G,R/G\) have algebraic integer coefficients because their roots are algebraic integers.
In particular \(m(G^\sigma)\ge0\).
The pair \((B_1/G,B_2/G)\) has no common nonunit Laurent factor and its finite coefficient maxima are one.
Its [joint height in C904 v287, (1)](Yin_C_G0904_v287.md#statement) is therefore at most \(\mathbb E_\sigma h(B_1^\sigma,B_2^\sigma)\ll_\eta1\) by (5).
Fix such an upper bound \(H_0\) and put \(s=N(H_0)\) from [C904 v284, (3)](Yin_C_G0904_v284.md#statement).

For a surviving root \(\alpha\) the combination \(R/G\) vanishes at \(\alpha\) because \(G(\alpha)\ne0\).
By the [supported permutations of C995 v1](Yin_C_G0995_v1.md#actions), the action over \(kE_\infty\) contains the alternating permutations of the inverse pairs in the block of \(\alpha\), for all sufficiently late records.
The hypothesis on the base field holds by \([kE_\infty:E_\infty]\le D_0\).
Thus the zero set of \(R/G\) meets at least the block size \(b_0\) of distinct inverse pairs, with \(b_0\to\infty\).
In [C904 v287, (6)](Yin_C_G0904_v287.md#simultaneous) take two entries of degrees at most \(l\), so the support parameter is \(s\) and the span bound is \(2sl\).
Eventually \(b_0-s+1\ge64s^2\log(2s)\).
If \(2sl\mu/d\le1/(16s^2)\), that estimate allows at most \(s-1\) inverse pairs for this one combination.
This proves (9) with \(l>d/(32s^3\mu)\).

<a id="endpoint"></a>
## An interior coefficient of modulus one

This argument needs only a monic integral reciprocal input of even degree \(N\).
Write \(K=\prod_{p=1}^N(1+\lambda_p X)\) with \(|\lambda_p|=1\).
Then \(\beta_j(K)\) is the mean of the products of \(j\) distinct indexed \(\lambda_p\), so \(-1\le\beta_j(K)\le1\) by reality.
If \(0<j<N\) and equality in modulus holds, all these products are equal.
Comparing two sets with the same \(j-1\) indices and interchanging one index gives equality of any two \(\lambda_p\).
Reality of \([X]K\) then forces \(K=(1+X)^N\) or \(K=(1-X)^N\).

Suppose \(|r_j|=1\) at a strict interior index.
For each output the ratio \(([X^j]B_i)/r_j\) is an algebraic integer with all conjugates in \([-1,1]\).
If nonzero, its norm forces every conjugate to have modulus one.
Thus both normalized coefficients belong to \(\{-1,0,1\}\).
If one is one, (2) forces both to be one.
Among the kernels attaining this value, at most \((1-X)^N\) can give an output different from \(R\), which contradicts pairwise distinctness.
If the two coefficients are equal and different from one, (2) gives \(c=1\), also impossible.

The remaining values are \(-1\) and zero.
The former requires \(j\) odd and gives the output \(R(-X)\).
The affine relation at \(j\) makes the other output \((R(X)+R(-X))/2\).
At any occupied even strict interior index the latter kernel must attain one, contradicting its zero at \(j\).
This proves the assertion including even \(j\), where the negative value was already impossible.

For \(R=F(X)(1+X^{D+2r})\) the coefficient at \(D\) is one.
If \(D\) is odd, \(F\) has a nonzero strict interior coefficient since \(1+X^D\) has only torsion roots.
Reciprocity pairs its index with one of opposite parity, giving a positive even occupied strict interior index of \(R\).
The same reasoning applies to a signed copy \(R=U(X)(1+\epsilon X^m)\) with \(m>\deg U\), \(\epsilon=\pm1\), \(R\) monic reciprocal of constant one and having a nontorsion root.
Indeed \(U(0)=1\), its leading coefficient is \(\epsilon\), and reversal gives \(U^*=\epsilon U\) with \(U^*(X)=X^{\deg U}U(1/X)\).
It has a nontorsion root, so \(U\ne1+\epsilon X^{\deg U}\) and \(\deg U>0\).

Return to \(R=PC\) and take \(W=w\) as in the statement.
Along a hypothetical shrinking sequence of such inputs, (7) forces \(w/N\to0\) for rational directions.
For arbitrary directions of bounded absolute degree this follows from (8).
The support is contained in \([0,w]\cup[N-w,N]\).
Use [C345 v337, (2)](Yin_C_G0345_v337.md#statement) with margin \(\tfrac12\log\theta\), where \(\theta>1\) satisfies \(\theta^3-\theta-1=0\).
Eventually \(w<N/2\), the required small relative width holds and \(m(R)=\mu\le\tfrac12\log\theta\).
That whole-polynomial estimate gives exactly the signed copy just excluded.

<a id="indices"></a>
## Comparing two occupied indices

Let \(0<i,j<N\) be occupied and suppose there is an occupied even strict interior index.
We prove the additional necessary conditions
\[
 q_s=\frac{s(N-s)}N,\qquad
 \boxed{\quad q_j\ll q_i |r_j|
     \begin{cases}
          |r_i|,&i\text{ even},\\
          |r_i|^2,&i\text{ odd}.
     \end{cases}\quad}                                               \tag{16}
\]
They apply to (2) with integral outputs at all embeddings, with arbitrary field degree and any monic integral reciprocal input of even degree.

Fix a kernel and abbreviate \(\beta_s=\beta_s(K)\).
Write \(b=|\beta_1|\), \(\delta=1-b\) and choose \(\epsilon=\pm1\) such that \(\epsilon\beta_1=b\).
We claim
\[
    0\le 1-\epsilon^i\beta_i\le \frac{N}{N-1}q_i\delta,\qquad
                    |\beta_j|\ll \exp(-q_j\delta/2).                  \tag{17}
\]
For the first inequality group the numbers \(\epsilon\lambda_p\) in the preceding proof into conjugate pairs with real parts \(v_a\).
Then \(2\sum_a(1-v_a)=N\delta\).
In a uniform subset of size \(i\), condition on the number of selected indices from each pair.
Within each pair represented once the two choices are equiprobable, independently of the other such pairs.
The conditional mean product is the product of the corresponding \(v_a\), since a complete pair has product one.
One minus this product is at most the sum of \(1-v_a\) over these pairs by telescoping and \(|v_a|\le1\).
Each pair is represented once with probability \(2i(N-i)/(N(N-1))\).
Averaging proves the bound.

For the other inequality adapt the [circle coefficient estimate of C872 v2](Yin_C_G0872_v2.md#concentration) by retaining the integral in the angular variable.
Put \(p=j/N\).
Extract the coefficient at \(j\) in \(\prod_a(1-p+p\epsilon\lambda_a X)\), now indexing all \(N\) numbers.
Since \(|1-p+p e^{iu}|^2=1-2p(1-p)(1-\cos u)\), we obtain
\[
 \binom Nj p^j(1-p)^{N-j}|\beta_j|
 \le\int_{-\pi}^{\pi} \exp\big(-q_j(1-b\cos t)\big)\,\frac{dt}{2\pi}.
\]
The binomial probability on the left is \(\gg q_j^{-1/2}\).
Indeed it is maximal by the ratio of adjacent probabilities.
The sum of \(N\) independent Bernoulli variables of parameter \(p\) has mean \(j\) and variance \(q_j\).
At least three quarters of its mass lies within \(2\sqrt{q_j}\) of the mean by the second moment, and \(q_j\ge1/2\).
If \(b\ge1/2\), use \(1-b\cos t\ge\delta+t^2/\pi^2\) on this interval of angles, giving an integral \(\ll q_j^{-1/2}e^{-q_j\delta}\).
If \(b<1/2\), the bound \(e^{-q_j\delta}\) suffices since \(\sqrt{q_j}e^{-q_j\delta/2}\ll1\).
This proves (17).

At index \(j\) at least one of the outputs has nonzero coefficient, since two zeros would give \(c=1\) in (2).
Choose that output \(B\) and write \(b_s=[X^s]B\).
Neither output can come from \((1-X)^N\), since at the occupied even index both kernels would have to attain one.
At each embedding, equality in modulus at \(i\) would force one of the two excluded kernels.
The nonzero algebraic integer
\[
               b_j(r_i-b_i)\quad(i\text{ even}),\qquad
               b_j(r_i^2-b_i^2)\quad(i\text{ odd})
\]
therefore has norm of modulus at least one.
For odd \(i\), \(1-\beta_i^2\le2(1-\epsilon^i\beta_i)\).
In each case (17) bounds the modulus at every embedding by an absolute constant times \(|r_j|\,|r_i|^{1+\mathbf 1_{i\text{ odd}}}q_i/q_j\), using \(\delta e^{-q_j\delta/2}\ll1/q_j\).
Taking the geometric mean proves (16).

<a id="models"></a>
## Two boundary checks

The identity of the outputs can hold without the same identity of the kernels.
In degree four take
\[
 R=1+2X+2X^3+X^4,\qquad K_1=(1+X+X^2)^2,\qquad K_2=(1+X^2)^2.
\]
The kernel difference is \(2K_1-K_0-K_2=-2X^2\).
Composition gives
\[
 B_1=1+X+X^3+X^4,\qquad B_2=1+X^4,\qquad 2B_1=R+B_2.
\]
Both new outputs have measure zero since \(B_1=(1+X)(1+X^3)\).
A common root of \(R,B_2\) would satisfy \(X(1+X^2)=0\), which is impossible there.
With \(Y=X+X^{-1}\), \(R/X^2=Y^2+2Y-2\), so \(m(R)=\operatorname{arcosh}((1+\sqrt3)/2)>0\) is fixed.
The trace polynomial of \((K_1+K_2)/2\) is \(Y^2+Y+1/2\), which has no real roots.
Thus even the midpoint can leave the class of kernels.

For the role of integrality take \(R=1-(2+1/q)X+X^2\) with \(q=3^j\), \(j\ge1\).
Its measure is \(\operatorname{arcosh}(1+1/(2q))\to0^+\).
The outputs at \(t=1,2\) in (4) have middle coefficients \(-1-1/(2q)\) and zero, so both measures vanish.
The differences are nonzero multiples of \(X\) and there is no common root.
Taking the primitive integer representative of \(R\) costs an additional \(\log q\).

<a id="padding"></a>
## A growing central gap without any interior unit coefficient

For every fixed \(P\) in the statement the following construction gives arbitrarily large degrees while keeping the measure exactly \(\mu\).
Use the cyclotomic product
\[
 J(X)=(1+X^2)(1+X+X^2+X^3+X^4)^2(1-X^3+X^6).
\]
The last factor times \(1+X^3\) equals \(1+X^9\).
Multiplication gives the coefficient list
\[
          (1,2,4,5,6,4,3,0,0,0,3,4,6,5,4,2,1).
\]
Take \(A_M=P(X)(1+X)^{M-d}\) for even \(M>d\) and set \(R=A_M J(X^M)\).
All added roots are torsion.

For a fixed polynomial \(U=\sum_{i=0}^h u_iX^i\) with integral coefficients and nonzero end coefficients, the strict interior coefficients of \(U(X)(1+X)^{m-h}\) are zero or have modulus greater than one for sufficiently large \(m\).
For \(1\le j\le h\) the coefficient is a polynomial in \(m\) with leading term \(u_0 m^j/j!\), and reversal treats the other end.
For \(h<j<m-h\) the coefficient equals
\[
 \frac{\binom mj}{(m)_h}\sum_{i=0}^h u_i(j)_i(m-j)_{h-i},
 \qquad (v)_i=v(v-1)\cdots(v-i+1),\quad (v)_0=1 .
\]
This follows by expanding the binomial coefficients.
The sum is integral and the prefactor is at least \((m-h)/(h+1)!\).

In fact \(A_M\) can be taken with every coefficient nonzero.
Divide the sum in the last display for \(U=P\) by \(M^d\), and write it as \(p(t,v)\) in \(t=j/M,\ v=1/M\).
This is a fixed polynomial with \(p(t,0)=(1-t)^dP(t/(1-t))\), interpreted by continuity at one.
Its zeros in \([0,1]\) are simple irrational interior points \(\rho\) by irreducibility and separability.
At a zero of \(p(t,1/M)\) in this interval, uniform approximation first gives \(t=\rho+O_P(1/M)\) for some such \(\rho\), by the nonzero derivative near each zero and compactness elsewhere.
Taylor expansion then gives
\[
                 j=M\rho-\frac{p_v(\rho,0)}{p_t(\rho,0)}+O_P(1/M).
\]
If there are \(a\) such \(\rho\), each excludes at most one \(M\) in any sufficiently late block of \(a+1\) successive even integers.
Two exclusions would put \(2b\rho\) arbitrarily close to an integer for some \(1\le b\le a\), contrary to the positive minimum of these finitely many distances.
Thus arbitrarily large even \(M\) work, including the case \(a=0\).

For \(0\le i\le16\) and \(0<j<M\) the coefficient of \(X^{iM+j}\) in \(R\) equals \([X^i]J\,[X^j]A_M\).
At an interior multiple of \(M\) it equals the sum of two adjacent coefficients of \(J\).
These sums are zero or at least two.
Consequently \(N=17M\), the occupied indices are precisely \([0,7M]\cup[10M,17M]\) in the integers, and there is no strict interior coefficient of modulus one.
The central gap has \(3M-1\) indices.
Thus the endpoint condition can be avoided on the actual inputs, while (5) with \(W=7M\) still gives a bounded joint integral.

<a id="holes"></a>
## An earlier missing coefficient on the same input

One can also arrange \(r_1=0\) while retaining the two edges, both parities and the absence of interior unit coefficients.
Write \(p_1=[X]P\), \(a=|p_1|\), and choose \(\epsilon=\pm1\) with \(\epsilon a=-p_1\).
Take
\[
 U=P(X)(1+\epsilon X)^a(1+\epsilon X^3)^b
\]
with \(b\ge0\) of the same parity as \(a\).
It is monic reciprocal of even degree \(h\) and \([X]U=0\).
Choose \(b\) sufficiently large that \(|[X^3]U|\ge2\) and \(h>6\), possible since this coefficient changes by \(\epsilon b\) from its value at \(b=0\).
Now set \(A_M=U(X)(1+X^2)^k\) with \(M=h+2k\), and again take \(R=A_M J(X^M)\).
The even part of \(U\) is \(U_0(X^2)\) with both end coefficients one.
The odd part is \(X^3U_1(X^2)\) with both end coefficients equal to \([X^3]U\).
Apply the preceding coefficient estimate to \(U_0,U_1\) separately with binomial power \(k\).
For large \(k\) every nonzero strict interior coefficient of \(A_M\) has modulus at least two.
The same is true of \(R\) by the adjacent sums.
Its coefficients at indices two and three are nonzero for large \(k\), and \(w=7M\) still holds.
The outputs cannot detect a failure of the kernel relation at index one.
Nevertheless (16) with \(i=3\) and \(j=7M\) rules out the integral pair for all sufficiently large \(k\) at fixed \(P,a,b\).
Indeed \(r_3=[X^3]U\) is fixed because \([X]U=0\), \(r_{7M}=3\), \(q_3\le3\) and \(q_{7M}=70M/17\).
When \(P,a,b\) vary as well, this test requires \(|[X^3]U|\gg\sqrt M\).

<a id="limits"></a>
## What a successful choice would require

The [rational three-line bound](Yin_C_G0345_v1036.md#statement) and the [bound over the field of roots of unity](Yin_C_G0978_v8.md#statement) explain why (1) would suffice with the missing arithmetic conditions.
For integral outputs the common monic divisor has constant coefficient a unit, since it divides a monic polynomial of constant one over the ring of integers.
After division normalize each constant back to one by the same unit.
At any embedding the common divisor normalized to have constant one has nonnegative measure by Jensen, so each reduced measure is still at most \(\mu\).
If a record root survives, some embedding of the reduced input has a root inside the disk, by extending an embedding taking that root to an interior conjugate.
Hence the maximum of the sums of the three measures is positive and at most \(3\mu\).
The three directions are distinct, coprime after division and defined over the same \(k\).
A supply on a subsequence of every shrinking record sequence with bounded \([k E_\infty:E_\infty]\) would contradict the applicable gap.

The estimates above were obtained without that last three-line comparison.
For rational outputs a remaining test would require an earlier missing index where the kernel relation actually fails, with the first such index \(O(N/x)\) by (7).
For algebraic integral outputs in a rational direction this is necessary at some embedding, using the largest common \(W\) in (7).
If a coefficient at an occupied index \(j\) with \(j/N\) bounded away from zero and one stays bounded, (16) requires every fixed occupied odd index to have coefficient of modulus \(\gg\sqrt N\) and every fixed occupied positive even index to have coefficient of modulus \(\gg N\), provided there is an occupied even strict interior index.
The constants here can depend on the fixed index, the distance from the ends and the bound at \(j\).
The bound through \(W\) uses agreement of the kernels at every index up to \(W\), including any holes there.
The relative field estimate (9) gives a lower bound on the reduced degree and allows larger degrees.
Neither the padding nor the individual contractions give the simultaneous integral choices needed for the unrestricted question.

## Assessment history

### Decision width-and-separation

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:17 |
| status | proved |
| reason | I adopt (1) through (17) and the examples after R2851. I checked the determinant normalization, the two distinct uses of field degree, suppression at an interior position and the need for integrality in the closing test. A small normalized content blocks the quadratic deformation, and the width test requires the kernel relation through the whole specified initial interval, including unoccupied indices. The estimate alone permits earlier failures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v2](#statement) | Content and width estimates under composition, coefficient field restrictions, and the necessary two-index inequality with no field degree bound. |
| argument | [Composition](#composition) | Direct proof in the nonzero constant case and phase averaging. |
| argument | [Separation](#poles) | Change of rows with determinant one. |
| argument | [Quadratic change](#content) | The primitive direction and the allowable segment. |
| argument | [Initial agreement](#polar) | Polar derivative preserving the kernel property and the Fourier bound. |
| argument | [Width of the interval](#width) | Differentiation and its cost. |
| argument | [Absolute field degree](#fields) | Descent of the rational function through embeddings. |
| argument | [Relative field degree](#degree) | Lower bound on the remaining degree after common division. |
| argument | [Unit coefficient](#endpoint) | Equality in the subset average at an internal index. |
| argument | [Two positions](#indices) | Decay and integrality at every embedding. |
| argument | [Boundary cases](#models) | Two comparisons for the identity and the required survival. |
| argument | [Growing central gap](#padding) | Inputs avoiding all strict interior unit coefficients. |
| argument | [Earlier holes](#holes) | Two-index cost for the specified padding. |
| argument | [Scope](#limits) | Restrictions on the remaining choices of integral output. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#transfer) | Earlier convolution inequality and normalization. |
| dependency | [C917 v203](Yin_C_G0917_v203.md#polarization) | Polarization argument. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Simple nontorsion pole class and joint height. |
| dependency | [C147 v310](Yin_C_G0147_v310.md#poles) | Improved logarithmic factor in the pole estimate. |
| dependency | [C934 v13](Yin_C_G0934_v13.md#polar) | Polar derivative convention. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#smoothing) | Approximation on the circle at a fixed Fourier cutoff. |
| dependency | [C972 v2](Yin_C_G0972_v2.md#statement) | Estimates over a number field. |
| dependency | [C904 v287](Yin_C_G0904_v287.md#statement) | Joint height normalized at all places. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Choice of the support bound. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Orbits retained over the coefficient field. |
| dependency | [C904 v287](Yin_C_G0904_v287.md#simultaneous) | Substitution with the reduced degree. |
| dependency | [C345 v337](Yin_C_G0345_v337.md#statement) | Two end intervals in the whole polynomial. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and retention of degree. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and absolute heights. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison at the center. |
| dependency | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Rational line criterion in the final conditional implication. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Bounded relative degree criterion in the same implication. |
| support | [C872 v2](Yin_C_G0872_v2.md#concentration) | Earlier coefficient bound. |
| support | [L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Earlier multiplier normalization. |
| support | [Pri08](../audits/literature/Pri08/readme.md#composition) | Independent source reading of the composition estimate. |
| review | [R2851](../audits/reviews/Yin_R_G2851_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-width-and-separation)
