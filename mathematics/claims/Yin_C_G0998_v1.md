---
author: Yin
---

# The height of a sum over all subsets of conjugate roots of a given size

<a id="origin"></a>
## Preserving the initial coefficients

On 30 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the proof in a subsequent assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [separate averages in C993 v1](Yin_C_G0993_v1.md#statement) reproduce initial coefficients at individual powers.
The [agreement estimate in C993 v2, (3)](Yin_C_G0993_v2.md#statement), checked in [R2835](../audits/reviews/Yin_R_G2835_v1.md#finding), suggests seeking a single polynomial over a number field that agrees with the input through a fixed fraction of its coefficients.
Here a common algebraic parameter specifies the weight of each subset of roots.
I use evaluation at that parameter and interpolation at its conjugates to bound the height from below.
The estimate includes a parameter equal to a root of the input and allows the scalar multiplying the sum to vary over arbitrary number fields.

<a id="statement"></a>
## A lower bound proportional to the degree

Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b\prod_i(z-\beta_i)\right)
   =\log|b|+\sum_i\log^+|\beta_i|
   =\int_{\mathbb T}\log\left|b\prod_i(z-\beta_i)\right|\,d\nu(z)
\]
for \(b\ne0\), with multiplicities and probability arclength \(\nu\).
Here \(\log^+u=\log\max(1,u)\) for \(u\ge0\).
Let \(P\) run through monic irreducible reciprocal integer polynomials with \(P(0)=1\), degree \(d\) and \(0<\mu=m(P)\to0\).
Assume \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for one root \(\alpha\) and every integer \(n\ge1\).
These hypotheses hold eventually on any shrinking sequence of [strict degree records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
In particular \(d\to\infty\) by finiteness at bounded degree and bounded measure.
The roots occur in inverse pairs without fixed points, so \(d\) is even and we can write
\[
 P(z)=\prod_{i=1}^d(1-\alpha_i z)=\sum_{j=0}^d p_j z^j
\]
with \(\alpha_i\) the roots of \(P\).

Fix \(0<\eta\le1/2\) and \(\epsilon>0\).
For integers \(\eta d\le k\le d/2\) put \(L=d-k\) and form
\[
 \begin{aligned}
 F_T(z)
 &=\sum_{\substack{S\subseteq\{1,\ldots,d\}\\ |S|=k}}
     \prod_{i\in S}(1-T\alpha_i)
     \prod_{i\notin S}(1-z\alpha_i)\\
 &=[y^k]\left((1+y)^d P\left(\frac{z+Ty}{1+y}\right)\right).
 \end{aligned}                                                       \tag{1}
\]
Indeed each factor in the product before extracting the coefficient is \(1-z\alpha_i+y(1-T\alpha_i)\).
Thus \(F_T\in\mathbb Z[T,z]\) with degrees at most \(k,L\) in \(T,z\), respectively.
For an algebraic \(x\) write \(F_x\) for the specialization at \(T=x\).

For a nonzero polynomial \(V\) over a number field \(K\), let \(\|V\|_v\) be the largest absolute value of a coefficient at \(v\).
Use the [absolute values and weights of BGH21 v5, §2](../audits/literature/BGH21/Yin_U001.md#normalization), extending the usual absolute values of \(\mathbb Q\) with \(w_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) for \(v\mid v_0\).
For \(x\in K\) and \(V\in K[z]\setminus\{0\}\) write
\[
 \begin{aligned}
 h(x)&=\sum_v w_v\log^+|x|_v,\\
 h_{\rm coeff}(V)&=\sum_v w_v\log\|V\|_v,\\
 \mathfrak m(V)&=\mathbb E_\sigma m(V^\sigma)
                      +\sum_{v\nmid\infty}w_v\log\|V\|_v .
 \end{aligned}                                                       \tag{2}
\]
The mean counts all embeddings \(K\hookrightarrow\mathbb C\), including both members of each complex pair.
The last two quantities are the [projective coefficient height of C904 v279](Yin_C_G0904_v279.md#statement) and the [absolute Mahler height of C904 v285, (1)](Yin_C_G0904_v285.md#statement).
Indeed for \(v\) corresponding to \(\mathfrak p\) above \(p\), \(w_v\log|u|_v=-\operatorname{ord}_{\mathfrak p}(u)\log\mathrm N\mathfrak p/[K:\mathbb Q]\) for \(u\ne0\).
The product formula and local degree count give invariance under extending \(K\) and under multiplying \(V\) by a nonzero scalar.
Multiplication by a monomial preserves both polynomial heights as well.

Suppose \(x\) varies with the input and satisfies
\[
        [\mathbb Q(x):\mathbb Q]\ge(1+\epsilon)k,\qquad h(x)=o(1).
                                                                    \tag{3}
\]
Then \(F_x\ne0\) and, for every \(\lambda\in\overline{\mathbb Q}^{\times}\),
\[
 \boxed{\quad Q=P+\lambda z^k F_x
                 \quad\Longrightarrow\quad
                 \mathfrak m(Q)\gg_{\eta,\epsilon} d .\quad}          \tag{4}
\]
The implied constant depends only on \(\eta,\epsilon\), and the starting point along a sequence can depend on the convergence in (3) and that of \(\mu\).
In particular one can take \(x=\alpha_i^u\) for any positive integers \(u\) with \(u\mu=o(d)\), using \(\epsilon=1\).
Indeed the power assumption gives degree \(d\ge2k\).
The \(d\) images of \(\alpha_i^u\) are the powers of the original roots and are units at all finite places, giving \(h(\alpha_i^u)=u\mu/d\) by (2).

More generally, let \(Q=P+z^k\sum_{\ell=1}^r\lambda_\ell F_{x_\ell}\) with any finite number of algebraic scalars and parameters.
Suppose an automorphism over \(\mathbb Q\) of a common number field fixes all \(x_\ell\) and all the scalars except \(\lambda_i\), which it moves.
If the selected \(x_i\) satisfies (3), the same lower bound holds independently of \(r\).
In both assertions \(\deg Q\le d\), \(Q(0)=1\) and \(z^k\mid Q-P\).
Common factors of \(P\) and \(Q\) are allowed.

<a id="disk"></a>
## Coefficient height from agreement on a small disk

For any polynomial \(V\) with algebraic coefficients, \(V(0)=1\), \(\deg V\le d\) and \(z^k\mid V-P\), we show
\[
 \mathfrak m(V)=o(d)
 \quad\Longrightarrow\quad
 h_{\rm coeff}(V)=o(d),\qquad h_{\rm coeff}(V-P)=o(d)
                   \quad\text{if }V\ne P.                            \tag{A}
\]
The first conclusion includes \(V=P\).
The finite estimate below also gives a constant in (4).

Write \(T_j=\sum_i\alpha_i^j\) for \(j\ge1\).
For each fixed \(j\),
\[
                             |T_j|/d\longrightarrow0 .                \tag{5}
\]
In fact [C993 v1, (3)–(4)](Yin_C_G0993_v1.md#angles) at power one gives this for the phases by applying (4) there to the polynomial taking \(2\cos\theta\) to \(2\cos(j\theta)\).
Each inverse pair contributes this cosine sum, whose limiting integral vanishes.
The power and measure hypotheses hold with the power range parameter one and a fixed measure ceiling one eventually.
The change on restoring the moduli is at most \(2j e^{j\mu}\mu\), since \(\sum_i|\log|\alpha_i||=2\mu\).

Fix an embedding \(\sigma\), write \(V^\sigma(z)=\prod_i(1-\gamma_i z)\) and put \(m_\sigma=m(V^\sigma)=\sum_i\log^+|\gamma_i|\).
This follows from [Hay59, Part I, §1.2, centered formula (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
The empty product is allowed.
In particular \(|[z^j]V^\sigma|\le e^{m_\sigma}\binom dj\) by expanding the product.

Take \(R=e^{-4/\eta}\).
When \(m_\sigma\le d\), on \(|z|\le R\) the vanishing of the first \(k\) coefficients of \(V^\sigma-P\) gives
\[
 |V^\sigma(z)-P(z)|
   \le (e^{m_\sigma}+e^\mu)2^dR^k
   \le 2\exp((\log 2-3)d)<2^{-d}
\]
eventually.
Here the rational coefficients of \(P\) remain fixed at each embedding.
Since \(|\alpha_i|\le e^\mu\le2\) eventually and \(R<1/4\), we have \(|P(z)|\ge(1-2R)^d\ge2^{-d}\) on this disk.
Thus \(V^\sigma\) has no zero there and each \(|\gamma_i|\le R^{-1}\).

The [power sums from logarithms at zero](Yin_C_G0933_v188.md#statement) give \(\sum_i\gamma_i^j=T_j\) for \(1\le j<k\), by taking the two logarithms with zero constant term modulo \(z^k\).
Put \(b_i=\gamma_i/\max(1,|\gamma_i|)^2\).
When \(m_\sigma\le d\), a term with \(s_i=\log|\gamma_i|>0\) satisfies \(|\gamma_i^j-b_i^j|=e^{js_i}-e^{-js_i}\le2jR^{-j}s_i\), and every other term stays fixed.
Hence for \(m_\sigma\le d\),
\[
             \left|\sum_i b_i^j\right|
                   \le |T_j|+2jR^{-j}m_\sigma\qquad(1\le j<k).        \tag{6}
\]

On \(|z|=1\) we have \(|V^\sigma(z)|=e^{m_\sigma}\prod_i|1-b_i z|\) by factoring out the exterior moduli.
For \(s>0\) and \(|w|\le1\) use the [factor inequality in C933 v192](Yin_C_G0933_v192.md#pair)
\[
      |1-e^{-s}w|^2-e^{-s}|1-w|^2
                      =(1-e^{-s})(1-e^{-s}|w|^2)\ge0 .
\]
Apply it to each \(b_i z\), then expand \(\log|1-e^{-s}b_i z|\) by the absolutely convergent logarithmic series.
For \(1\le N<k\) define
\[
 E_{s,N}=\sum_{j>N}\frac{e^{-sj}}j
       \le\frac{e^{-s(N+1)}}{(N+1)(1-e^{-s})},\qquad
 C_{s,N}=1+\log 2+2\sum_{j=1}^N(e^{-s}/R)^j .
\]
For \(m_\sigma\le d\), (6) controls the first \(N\) sums and \(|\sum_i b_i^j|\le d\) controls the tail.
Thus
\[
 \begin{aligned}
 \log\max_{|z|=1}|V^\sigma(z)|
 &\le m_\sigma+\frac{ds}{2}
        +\sum_{j\ge1}\frac{e^{-sj}}{j}\left|\sum_i b_i^j\right|\\
 &\le d(s/2+E_{s,N})
        +\sum_{j=1}^{N}\frac{e^{-sj}|T_j|}{j}+C_{s,N}m_\sigma .
 \end{aligned}
\]
For \(m_\sigma>d\) the final upper bound follows from the coefficient sum bound \(2^d e^{m_\sigma}\), since \(d\log 2\le m_\sigma\log 2\).
Each coefficient is a Fourier coefficient of the restriction to the circle.
Average the last display and add the finite contribution in (2), which is nonnegative by \(V(0)=1\).
As \(C_{s,N}\ge1\), this proves
\[
 h_{\rm coeff}(V)
 \le d(s/2+E_{s,N})
        +\sum_{j=1}^{N}\frac{e^{-sj}|T_j|}{j}
        +C_{s,N}\mathfrak m(V).                                      \tag{7}
\]
For fixed \(s,N\), divide by \(d\) and take the upper limit along the sequence, using (5) and \(k>N\) eventually.
If \(\mathfrak m(V)=o(d)\), let \(N\to\infty\) first and then \(s\downarrow0\).
This gives the first assertion of (A), including \(h_{\rm coeff}(P)=\log\max_j|p_j|=o(d)\) since integrality and \(P(0)=1\) give \(\mathfrak m(P)=\mu\) and zero finite contribution.

For any distinct \(V_1,V_2\) of constant term one, both coefficient maxima are at least one at every place.
The two triangle inequalities at the infinite and finite places therefore give
\[
 h_{\rm coeff}(V_1-V_2)
       \le\log 2+h_{\rm coeff}(V_1)+h_{\rm coeff}(V_2).               \tag{8}
\]
Take \(V_1=V,\ V_2=P\) to finish (A).

<a id="interior"></a>
## Two binomial coefficients from the same sum

Let \(\theta>1\) satisfy \(\theta^3-\theta-1=0\).
Use [C345 v337, (2)](Yin_C_G0345_v337.md#statement) with margin \(\delta=(\log\theta)/2\).
Choose an absolute \(0<c<1/2\) no larger than the corresponding \(\epsilon_\delta\).
Eventually there is an integer \(j\) such that
\[
                        cd\le j\le d/2,\qquad p_j\ne0 .               \tag{9}
\]
Otherwise reciprocity places the support in \([0,W]\cup[d-W,d]\) with \(W=\lfloor cd\rfloor<d/2\).
We have \(\mu\le\log\theta-\delta\) eventually.
For the whole polynomial the cited conclusion gives \(P=U(1\pm z^{d-\deg U})\), where \(U=\sum_{i=0}^W p_i z^i\).
The exponent uses the actual degree of \(U\), which can be smaller than \(W\).
If \(U\) is nonconstant this violates irreducibility.
If \(U\) is constant then \(U=1\) and \(\mu=0\).
These cases also cover \(W=0\), as in [the review of the two end blocks](../audits/reviews/Yin_R_G0562_v337.md#sharp-two-band-threshold-review).

For any algebraic \(x\) put \(a=0\) when \(P(x)\ne0\) and \(a=1\) when \(P(x)=0\).
Use superscript \((0)\) for the function itself and \((1)\) for differentiation in \(z\).
Differentiating (1) with \(T\) fixed and setting \(z=T=x\) gives
\[
           F_x^{(a)}(x)=B P^{(a)}(x),\qquad B=\binom{d-a}{k}.          \tag{10}
\]
Indeed the \(a\)-th derivative before coefficient extraction evaluates to \((1+y)^{d-a}P^{(a)}(x)\).
Each root of \(P\) is simple by irreducibility in characteristic zero and \(k\le d-1\).
Thus the right side is nonzero even for \(x\) a root, proving \(F_x\ne0\).
In the root case \(F_x(x)=0\), so \(P+\lambda z^k F_x\) actually shares this root with \(P\).

Take \(j\) from (9), so \(j\le L\), and set \(A(T)=[z^j]F_T(z)\).
At \(T=0\) formula (1) gives \(A(0)=p_j\binom{d-j}{k}\ne0\).
Since \(B\ge\frac12\binom dk\) and
\[
     \frac{\binom{d-j}{k}}{\binom dk}
       =\prod_{u=0}^{k-1}\left(1-\frac{j}{d-u}\right)
       \le e^{-kj/d},
\]
we obtain uniformly in \(a,k\)
\[
 \boxed{\quad \log\frac{B}{|A(0)|}
       \ge c\eta d-\log2-h_{\rm coeff}(P)
       \ge (c\eta-o(1))d .\quad}                                     \tag{B}
\]

<a id="places"></a>
## Interpolation at the finite places

Choose any \(n\) distinct conjugates \(x_1,\ldots,x_n\) of \(x\) over \(\mathbb Q\) with \(k<n\le[\mathbb Q(x):\mathbb Q]\).
Use one number field containing the conjugates and the coefficients under consideration.
The same \(a,B\) in (10) work for every \(x_i\) since \(P\) has rational coefficients.
We prove the finite estimate
\[
 \boxed{\begin{aligned}
 h_{\rm coeff}(F_x)+(L+2n-2)h(x)
 &\ge\left(1-\frac{k}{n}\right)\log\frac{B}{|A(0)|}\\
 &\hspace{12mm}{}-\log n-2\log(L+1).
 \end{aligned}}                                                     \tag{C}
\]
This bound only uses \(A(0)\ne0\) from the choice of \(j\).

At each place \(v\) put \(M_{i,v}=\max(1,|x_i|_v)\) and define
\[
 \begin{aligned}
 D_{i\ell,v}&=\log\frac{M_{i,v}M_{\ell,v}}{|x_i-x_\ell|_v}
                         &&(i\ne\ell),\\
 J_{i,v}&=\log\frac{\|F_{x_i}\|_v M_{i,v}^L}{|B P^{(a)}(x_i)|_v}.
 \end{aligned}
\]
At a finite place both quantities are nonnegative by the ultrametric inequality and (10), since differentiation multiplies coefficients by integers.
At infinity, the value and the first derivative of a polynomial of degree at most \(L\) at \(x_i\) are bounded in modulus by \((L+1)^2\) times its coefficient maximum times \(M_{i,v}^L\).
Thus \(J_{i,v}\ge-2\log(L+1)\) there.

At a finite place put
\[
 R_{i,v}=k\log M_{i,v}-\log\|F_{x_i}\|_v\ge0
\]
by integrality in (1) and the degree bound in \(T\).
For every set \(I\) of \(k+1\) indices the [Lagrange formula, Nat26, DLMF 1.2.8, (3.3.1)–(3.3.2)](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) gives
\[
             A(0)=\sum_{i\in I} A(x_i)
                   \prod_{\ell\in I\setminus\{i\}}
                        \frac{-x_\ell}{x_i-x_\ell}.
\]
Indeed replacing each numerator \(-x_\ell\) on the right by \(T-x_\ell\) gives a polynomial over the common field of degree at most \(k\) that agrees with \(A(T)\) at every node.
It remains valid when some nodal values vanish.
As \(|A(x_i)|_v\le\|F_{x_i}\|_v\), the ultrametric inequality yields
\[
 \log|A(0)|_v
 \le\max_{i\in I}\left(-R_{i,v}
                  +\sum_{\ell\in I\setminus\{i\}} D_{i\ell,v}\right).
\]
Indeed each of the \(k\) factors satisfies \(|x_\ell|_v/|x_i-x_\ell|_v\le \exp(D_{i\ell,v})/M_{i,v}\).
Since \(D_{i\ell,v}\ge0\), at least \(n-k\) indices satisfy
\[
 R_{i,v}\le-\log|A(0)|_v+\sum_{\ell\ne i}D_{i\ell,v}.
\]
Indeed any \(k+1\) exceptions could be used for \(I\).

Use \(|P^{(a)}(x_i)|_v\le M_{i,v}^d\) and \(L+k=d\) to obtain \(J_{i,v}\ge-R_{i,v}-\log|B|_v\).
Choose exactly \(n-k\) of the preceding indices at this place, use \(J_{i,v}\ge0\) on the rest and extend the sum of the \(D_{i\ell,v}\) in the loss to all ordered pairs.
This gives
\[
 \sum_i J_{i,v}
     \ge(n-k)\big(\log|A(0)|_v-\log|B|_v\big)
                       -\sum_{i\ne\ell}D_{i\ell,v}.                  \tag{11}
\]
The chosen indices may differ at every prime.

<a id="average"></a>
## Averaging the distances and evaluations

Use the [ordered pair calculation of C975 v1, (2)](Yin_C_G0975_v1.md#discriminant) with the [arbitrary list argument of C975 v4](Yin_C_G0975_v4.md#places).
For the selected conjugates the squared product of the pair differences belongs to the common field and is nonzero.
The product formula applied there cancels the denominators in the sum of the \(D_{i\ell,v}\), even when our list is a proper subset of the orbit.
Each \(\log M_{i,v}\) occurs \(2(n-1)\) times, giving
\[
           \sum_v w_v\sum_{i\ne\ell}D_{i\ell,v}=2n(n-1)h(x).
\]
At each infinite place the Vandermonde row at \(x_i\) has Euclidean norm at most \(\sqrt n M_{i,v}^{n-1}\).
Bounding the squared determinant by the product of the squared row norms gives \(\sum_{i\ne\ell}D_{i\ell,v}\ge-n\log n\).
This is [Mahler's discriminant bound, Mah64, Theorem 1](../audits/reviews/Yin_R_G2643_v1.md#finding) for the monic complex polynomial on the selected list, with the [row calculation in Smy08, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The infinite weights sum to one, so
\[
 \frac1n\sum_{v\nmid\infty} w_v\sum_{i\ne\ell}D_{i\ell,v}
                    \le 2(n-1)h(x)+\log n .                          \tag{12}
\]

For each \(i\), (10) has nonzero right side, and the product formula gives
\[
       \sum_v w_v J_{i,v}
                  = h_{\rm coeff}(F_x)+L h(x).
\]
Indeed \(F_{x_i}\) and \(F_x\) are conjugate by (1).
In a finite Galois extension containing all the data, [Mil22, Remark 3.14](../audits/literature/Mil22/readme.md#finite-splitting-field) gives an automorphism taking \(x\) to \(x_i\).
It permutes the embeddings and the finite places with their weights, preserving both heights.
Finally
\[
 \sum_{v\nmid\infty}w_v\big(\log|A(0)|_v-\log|B|_v\big)
                           =\log\frac{B}{|A(0)|}
\]
by the product formula for the two nonzero rational integers.
Divide (11) by \(n\), sum over the finite places with their weights and apply (12).
Adding the lower bound for the infinite places proves (C).

<a id="scalars"></a>
## Arbitrary scalars and a sum of several terms

Take \(n=\min(2k,[\mathbb Q(x):\mathbb Q])\).
Then \(1-k/n\ge\rho=\min(1/2,\epsilon/(1+\epsilon))\) under (3).
Also \(L+2n-2\le d+3k\le5d/2\).
By (B) and (C),
\[
                h_{\rm coeff}(F_x)\ge (b-o(1))d,\qquad
                         b=\rho c\eta>0 .                             \tag{13}
\]
Here the losses \(\log n+2\log(L+1)\le3\log(d+1)\) and \((5d/2)h(x)\) are \(o(d)\).
For a single term \(Q-P=\lambda z^k F_x\ne0\), scalar and monomial invariance and (8) give
\[
              h_{\rm coeff}(F_x)
                    \le\log 2+h_{\rm coeff}(Q)+h_{\rm coeff}(P).
                                                                    \tag{14}
\]
For the sum in the statement let \(\tau\) be the specified automorphism.
Using (1) to fix each \(F_{x_\ell}\) gives
\[
             Q^\tau-Q=(\tau\lambda_i-\lambda_i)z^k F_{x_i}\ne0 .
\]
Thus \(Q\ne P\), and applying (8) to these two conjugate polynomials gives
\[
              h_{\rm coeff}(F_{x_i})\le\log 2+2h_{\rm coeff}(Q).       \tag{15}
\]
This estimate allows cancellation among all the other terms, including at the finite places.

In (7) take \(s=b/16\) and fix \(N\ge1\) large enough that \(E_{s,N}\le b/32\).
Then \(N<k\) eventually, and (5) gives
\[
           h_{\rm coeff}(Q)\le (b/16+o(1))d+C_{s,N}\mathfrak m(Q).
\]
Use (13) for the selected parameter, (14) or (15), and \(h_{\rm coeff}(P)=o(d)\).
In both cases \((b-o(1))d\le (b/8+o(1))d+2C_{s,N}\mathfrak m(Q)\), so \(b/(4C_{s,N})\) is a valid eventual constant in (4).

<a id="boundary"></a>
## A cyclotomic input with complete cancellation of the binomial factor

Let \(d\) tend to infinity through powers of two, take \(P=1+z^d\), and choose a primitive \(2d\)-th root of unity \(x\).
Here \(P=\Phi_{2d}\) since the odd powers of \(x\) give its \(d\) roots.
By [Bel17, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001), \(x\) has degree \(\varphi(2d)=d\), and \(h(x)=0\).
The degree condition in (3) holds for \(\epsilon=1\) and \(1\le k\le d/2\).
For these values (1) gives
\[
    F_x(z)=\binom dk(1+x^kz^{d-k}),\qquad
    P+\binom{d}{k}^{-1}z^k F_x=1+z^k+(1+x^k)z^d .
\]
Its coefficients are algebraic integers and its constant term is one, so its finite contribution is zero.
Its coefficient moduli sum to at most four at every embedding.
Thus its absolute Mahler height is at most \(\log4\).
The input has zero measure and fails the power-degree hypothesis.
Every interior \(p_j\) vanishes, so the coefficient needed for (B) is absent.
This example tests the use of (9) even for a parameter of degree \(d\).

<a id="trace"></a>
## A remaining question about the trace

Return to the shrinking inputs and \(\eta d\le k\le d/2\).
Consider the integral polynomial
\[
 W_k(z)=\sum_{i=1}^d F_{\alpha_i}(z),\qquad
 [z^j]W_k=\sum_{t=0}^k
     \binom{j+t}{t}\binom{d-j-t}{k-t}p_{j+t}T_t
                  \qquad(0\le j\le L),
\]
where \(T_0=d\).
Indeed the term of index \(j+t\) in (1) contributes \(p_{j+t}(z+Ty)^{j+t}(1+y)^{d-j-t}\) before extraction.
The traces \(T_t\) are integers by the expansion of \(-zP'/P\) at zero for \(t\ge1\) and reciprocity.
Every automorphism over \(\mathbb Q\) fixes \(W_k\), so subtracting conjugates of \(P+z^k W_k\) gives zero.
With a varying scalar, subtraction can retain the entire trace and (15) supplies no individual summand.

For \(W_k\ne0\), let \(g_k>0\) be the gcd of its coefficients.
It remains open here whether
\[
         h_{\rm coeff}(W_k)
          =\log\frac{\max_j|[z^j]W_k|}{g_k}\gg_\eta d
\]
on the shrinking inputs, uniformly for the specified \(k\).
The equality follows from (2) by passing to the primitive integer polynomial.
A linear lower bound would exclude \(\mathfrak m(P+\lambda z^k W_k)=o(d)\) by (A) and invariance under rescaling and shifting, for every nonzero algebraic \(\lambda\).
A sublinear coefficient height alone would leave the absolute Mahler height of the resulting polynomial to be controlled.

For the original problem let \(G=d^{-1}\log D_{2d}(P)-2\mu\) with \(D_{2d}(P)\) the Gram determinant of the \(d\) coefficient columns of \(z^jP\), \(0\le j<d\), in length \(2d\).
By [C993 v2, (1) and (3)](Yin_C_G0993_v2.md#statement), \(G\to\infty\), \(G=O(\log(2d))\), and agreement to order at least \(\eta d\) forces \(1+\mathfrak m(Q)\gg_\eta G\) for any algebraic polynomial \(Q\ne P\) of degree at most \(d\) and constant term one.
A construction of such a \(Q\) with \(\mathfrak m(Q)=o(G)\) on a subsequence of every hypothetical shrinking record sequence would contradict that estimate.
The general construction remains unresolved.

## Assessment history

### Decision subsets-and-scaling

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:37 |
| status | proved |
| reason | I adopt the height estimates and their consequences through the trace test after R2845. I checked the small disk implication, the evaluation at a root by the first derivative, the count of interpolation indices at each finite place and the use of projective height under scaling. For the trace an output of sublinear height need not have height negligible relative to the normalized Gram bound. The actual content of the trace remains undetermined. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C998 v1](#statement) | A linear height cost for the coupled subset sum under arbitrary rescaling, with the single-summand separation test and a boundary example. |
| argument | [Small disk](#disk) | Passage from a small output to coefficient height using agreement. |
| argument | [Binomial coefficients](#interior) | Interior coefficient and evaluation at the common parameter. |
| argument | [Finite places](#places) | Interpolation on all eligible subsets of conjugates. |
| argument | [Global heights](#average) | Pairwise distance estimates and the averaged lower bound. |
| argument | [Scalars and sums](#scalars) | Projective invariance and separation by one automorphism. |
| argument | [Cyclotomic case](#boundary) | Complete cancellation of the binomial factor without the interior coefficient. |
| argument | [Trace](#trace) | Formula after summing and the different size requirements. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Projective height and product formula. |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | All-place polynomial height. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#angles) | Angular convergence. |
| dependency | [C933 v188](Yin_C_G0933_v188.md#statement) | Power sums from logarithms at zero. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#pair) | Factor estimate at the smaller radius. |
| dependency | [C345 v337](Yin_C_G0345_v337.md#statement) | A nonzero interior coefficient. |
| dependency | [C975 v1](Yin_C_G0975_v1.md#discriminant) | Mean of pair distances. |
| dependency | [C975 v4](Yin_C_G0975_v4.md#places) | Distances on an arbitrary list of conjugates. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#statement) | All-place agreement obstruction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite absolute values. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison at a smaller radius. |
| dependency | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Lagrange interpolation. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Separation by the Vandermonde determinant. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Automorphisms in a finite Galois field. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degrees. |
| support | [R2835](../audits/reviews/Yin_R_G2835_v1.md#finding) | Review of the earlier agreement bound. |
| support | [R562 v337](../audits/reviews/Yin_R_G0562_v337.md#sharp-two-band-threshold-review) | Review of the interior coefficient input. |
| review | [R2845](../audits/reviews/Yin_R_G2845_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-subsets-and-scaling)
