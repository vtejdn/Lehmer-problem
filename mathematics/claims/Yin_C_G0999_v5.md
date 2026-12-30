---
author: Yin
---

# Replacing the two coefficient multipliers on an arbitrary occupied set

<a id="origin"></a>
## Which degree determines the error in the joint height?

On 30 December 2026 UTC I investigated the [kernel proposal](../strategies/Yin_S_G0004.md#next-discriminating-step-and-resumption-conditions) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate obtained [a bound for the joint height of two oriented kernels](Yin_C_G0999_v3.md#height) from a relation on a positive proportion of the indices.
The proof uses interpolation, positive real parts for logarithmic derivatives and a finite integral of the negative logarithm.
In its last step the whole degree enters the error at the end of the integral.

I interpolate each multiplier separately at precisely the indices where its value is needed.
The resulting polynomials have a common power of \(1+X\) which costs zero in the logarithmic integral.
The number of interpolation points then controls the remaining degree.
The same change of scale is needed in the estimate of exceptional small values on the finite interval.
These two changes permit an arbitrary nonempty set of occupied indices.
The proof bounds the height for the outputs and permits the original kernels themselves to have more terms than the interpolation requires.

<a id="statement"></a>
## Uniform control without a density hypothesis

Use probability arclength \(\nu\) on the unit circle, natural logarithms and
\[
  m(A)=\int\log|A|\,d\nu=\log|a|+\sum_j\log^+|\gamma_j|,
  \quad A(X)=a\prod_j(X-\gamma_j)\ne0,\qquad
  h(A,B)=\int\log\max(|A|,|B|)\,d\nu .
\]
This is the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with multiplicities and the joint integral of [C999 v1](Yin_C_G0999_v1.md#statement).
For \(t>0\) put \(\log^\pm t=\max(0,\pm\log t)\), with extended values at zero.
For polynomials \(R,K\) of degree at most \(N=2n\), \(n\ge1\), write
\[
            \beta_j(K)=\binom Nj^{-1}[X^j]K,\qquad
            R\star_N K=\sum_{j=0}^N \beta_j(K) r_j X^j,\qquad
            r_j=[X^j]R .
\]
Let \(K_0=(1+X)^N\).
As in [C917 v193](Yin_C_G0917_v193.md#operators), a kernel is a real monic polynomial of degree \(N\) with \(K(X)=X^N K(1/X)\) and all roots on the unit circle.

Take two kernels \(K_1,K_2\), signs \(\sigma_i=\pm1\) chosen to make the coefficient of degree one nonnegative in \(\widetilde K_i(X)=K_i(\sigma_i X)\), and a real \(0<\lambda<1\).
Suppose for fixed \(A\ge1,\ 0<\eta\le1/2\),
\[
             \eta\le T_i=N-[X]\widetilde K_i\le A,\qquad
             \eta\le\lambda\le1-\eta.                                \tag{1}
\]
Let \(I\subseteq\{0,\ldots,n\}\) contain zero and satisfy
\[
               \beta_j(K_1)=1-\lambda+\lambda\beta_j(K_2)
                                  \qquad(j\in I).                    \tag{2}
\]
Put \(M=|I|\).
There are monic real reciprocal polynomials \(V_i\) of degree \(N\) for which
\[
  \boxed{\begin{gathered}
          (1+X)^{N-2(M-1)}\mid V_i,\qquad
          \beta_j(V_i)=\beta_j(\widetilde K_i)
                       \quad(j\in I\text{ or }N-j\in I),\\
          h(K_0,V_i)\ll_{A,\eta}1\qquad (i=1,2).
  \end{gathered}}                                                     \tag{3}
\]
There is no assertion that \(V_i\) are kernels.
In particular, for any nonzero complex \(R\) of degree at most \(N\) with \(r_0\ne0\) and \(\min(j,N-j)\in I\) whenever \(r_j\ne0\),
\[
     \boxed{\quad h\big(R,(R\star_N K_i)(\sigma_i X)\big)
                              \le m(R)+O_{A,\eta}(1).\quad}           \tag{4}
\]
No further symmetry or integrality of \(R\) is needed here.

<a id="nodes"></a>
## Interpolation in the index

Use \(s=X/(1+X)^2\) and write
\[
     \widetilde K_i=K_0 H_i(s),\qquad
     H_i(s)=\prod_{\ell=1}^n(1-t_{i\ell}s),\qquad
     0\le t_{i\ell}\le4,\qquad \sum_\ell t_{i\ell}=T_i .
\]
Indeed pair the circle roots by conjugation as in [C999 v1](Yin_C_G0999_v1.md#statement).
For \(y_j=j(N-j)/N^2\), \(0\le j\le n\), form
\[
  W_i(y)=\sum_{k=0}^n c_k\,\big([s^k]H_i\big)\,p_k(y),
     \qquad c_k=\frac{N^{2k}}{(N)_{2k}},\qquad
     p_k(y)=\prod_{l=0}^{k-1}(y-y_l),
\]
where \((N)_m=N(N-1)\cdots(N-m+1)\), with both empty products equal to one.
Then
\[
          W_i(y_j)=\beta_j(\widetilde K_i),\qquad
          1\le c_k\le e^{2k},\qquad
          |W_i(y)|\le H_i\big(-e^2(|y|+1/4)\big)
                \le\exp\big(Ae^2(|y|+1/4)\big).                     \tag{5}
\]
For the evaluation, the term \(s^k\) contributes \(X^k(1+X)^{N-2k}\) before normalization.
Its normalized coefficient is \((j)_k(N-j)_k/(N)_{2k}=c_k p_k(y_j)\) when \(k\le j\), and both expressions are zero for \(k>j\).
The factorial estimate uses that the geometric mean of the largest \(2k\) factors of \(N!\) is at least \(N/e\).
The last bounds use the alternating coefficients of the product and \(0\le y_l\le1/4\).

Let \(U_i\) be the unique interpolation polynomial of degree at most \(M-1\) agreeing with \(W_i\) at the \(M\) distinct \(y_j,\ j\in I\).
Since \(p_k\) is monic of degree \(k\), define \(J_i\) of degree at most \(M-1\) by
\[
             U_i(y)=\sum_{k=0}^{M-1} c_k\,\big([s^k]J_i\big)\,p_k(y),
       \qquad V_i(X)=K_0(X) J_i\left(\frac{X}{(1+X)^2}\right).        \tag{6}
\]
Here the basis \(p_k\) uses the consecutive nodes \(y_l\), even across any missing indices of \(I\).
Both polynomials in the interpolation have value one at zero, hence \(J_i(0)=1\).
The claimed degrees, reciprocal symmetry, divisibility and coefficient equalities in (3) follow from (5)–(6), including the other end by symmetry.
It remains to bound
\[
             h(K_0,V_i)=\int\log^+|J_i(s)|\,d\nu(X),                 \tag{7}
\]
using \(m(K_0)=0\).

<a id="interpolation"></a>
## Remainders uniform in the locations of the occupied indices

For a polynomial \(W\) and its interpolant \(U\) of degree less than \(M\) at the \(M\) nodes, Cauchy's formula gives, for \(r>1/4,\ |y|<r\),
\[
 W(y)-U(y)=\frac{1}{2\pi i}
           \int_{|z|=r}\frac{W(z)}{z-y}
                  \frac{\prod_{j\in I}(y-y_j)}
                       {\prod_{j\in I}(z-y_j)}\,dz .                 \tag{8}
\]
Indeed the term of the pole at \(y\) is \(W(y)\) and the other residues give the negative of the Lagrange interpolation polynomial.
The formula extends to the nodes by continuity.
For a polynomial \(W=\sum_{k=0}^n d_k p_k(y)\) of degree at most \(n\), we also have
\[
             d_k=\frac{1}{2\pi i}\int_{|y|=a}
                  \frac{W(y)}{\prod_{l=0}^k(y-y_l)}\,dy
                            \qquad(a>1/4).                          \tag{9}
\]
Terms with larger index leave polynomials under the integral, the term of index \(k\) leaves \(d_k/(y-y_k)\), and terms with smaller index have all their poles inside the contour and decay at least quadratically at infinity.

For bounded \(M\), (5) and (8) with \(r=2,\ |y|=1\) give a uniform bound on \(U_i\).
Use (9) with \(a=1\) and \(c_k\ge1\) to bound the at most \(M\) coefficients of \(J_i\).
Since \(s=X/(1+X)^2\) has \(\log^+|s|\) integrable, (7) is then bounded independently of \(n\).
We may take \(M\) sufficiently large in terms of \(A,\eta\) from now on.

Let \(D(y)=W_1(y)-(1-\lambda)-\lambda W_2(y)\).
It vanishes at all even occupied nodes by (2).
It also vanishes at the odd ones when both signs are positive.
Otherwise the polynomial vanishing at all odd occupied nodes is
\[
                   \sigma_1 W_1-(1-\lambda)-\lambda\sigma_2 W_2 .
\]
Its value at zero has modulus at least \(2\eta\), and (5) bounds its maximum on the unit circle in the \(y\) variable.
Each odd occupied node lies in \((0,1/4]\).
The root formula or Jensen's formula bounds their number by a constant depending on \(A,\eta\), since each adds at least \(\log 4\) to the mean above the logarithm of the constant.
In every case \(D\) vanishes at at least \(M/2\) nodes for large \(M\).

Take \(\kappa=(\log2)/16\) and let \(L>0\) satisfy
\[
         \max_i\log H_i(-L)=\kappa M,\qquad
                  r=L/(2e^2),\qquad S=r/32.                          \tag{10}
\]
The two logarithms increase continuously from zero to infinity by \(T_i>0\).
Also \(L\ge\kappa M/A\), so \(r\) is large and \(S\ge1\) eventually.
By (5), \(|W_i(y)|\le e^{\kappa M}\) for \(|y|\le r\), as \(e^2(r+1/4)\le L\).
For \(|y|\le r/4\), the absolute ratio per node in (8) is at most \((r/4+1/4)/(r-1/4)\le1/2\).
Use (8) for each interpolant, and for \(D\) with its at least \(M/2\) zeros as nodes and the zero interpolant.
This gives
\[
       \sup_{|y|\le r/4}\left(|D(y)|+\sum_{i=1}^2|W_i(y)-U_i(y)|\right)
                                      \ll e^{-c M}                   \tag{11}
\]
for an absolute \(c>0\).

Put \(E=H_1-(1-\lambda)-\lambda H_2\).
The \(p_k\) coefficients of \(D\) and of \(W_i-U_i\) are \(c_k\) times the ordinary coefficients of \(E\) and of \(H_i-J_i\), respectively.
By (9) at \(a=r/4\), each of the latter coefficients at index \(k\) is \(O(e^{-cM}(8/r)^k)\), since \(c_k\ge1\) and \(a-1/4\ge r/8\).
Summing geometric series and the derivative for \(E\) gives
\[
         \sup_{|s|\le S}
          \left(|E(s)|+r |E'(s)|+\sum_{i=1}^2|H_i(s)-J_i(s)|\right)
                                 \ll e^{-cM}.                         \tag{12}
\]
The exponent uses the number \(M\) of distinct nodes in the half interval.
It can be much smaller than the degree.

<a id="values"></a>
## The finite interval and the exceptional set

For \(X=e^{i\theta}\ne-1\), \(s=1/(4\cos^2(\theta/2))\).
Use the [logarithmic derivative and distribution calculation in C999 v3](Yin_C_G0999_v3.md#circle), which for (1) gives
\[
 \begin{gathered}
   d\omega(s)=\frac{ds}{\pi s\sqrt{4s-1}}\quad(s>1/4),\qquad
   G_i(s)=-H_i'(s)/(T_i H_i(s)),\\
           \int (|G_i|^{1/4}+|G_i|^{-1/4})\,d\omega\ll1.             \tag{13}
 \end{gathered}
\]
Here \(\omega\) is the image of \(\nu\).
For clarity the calculation uses only that
\((1-X)G_i(s)/(1+X)\) is a convex combination with weights \(t_{i\ell}/T_i\) of the functions
\[
            \frac{1-X^2}{(1+X)^2-t_{i\ell}X}.
\]
Each is the average of the two fractions \((1-\zeta X)/(1+\zeta X)\) over conjugate \(\zeta\) with real part \(1-t_{i\ell}/2\) and modulus one, using two copies for a real \(\zeta\).
The combination and its reciprocal have positive real part in the disk and value one at zero.
Taking principal square roots, their moduli to the power \(1/2\) are bounded by \(\sqrt2\) times the real parts of these square roots.
Circular means and Fatou's inequality give the boundary bound on the half powers.
Cauchy–Schwarz removes the factor \((1-X)/(1+X)\) or its inverse at power \(1/4\), proving (13).
The density follows by differentiation on the upper semicircle.

We claim
\[
                 \int_{1/4}^S\log^-|H_i(s)|\,d\omega(s)\ll1 .         \tag{14}
\]
The following bound replaces the full-degree estimate in [the earlier comparison](Yin_C_G0999_v3.md#small),
\[
                  \|\mathbf1_{[1/4,S]}\log^-|H_i|\|_{L^2(\omega)}
                                          \ll M .                   \tag{15}
\]
By (10), \(\sum_\ell\log(1+t_{i\ell} L)\le\kappa M\).
There are \(O(M)\) parameters with \(t_{i\ell}S\ge1/2\) since \(S/L\) is a fixed constant.
Each contributes a uniformly bounded \(L^2\) norm.
Indeed for \(t=2(1-\Re\zeta)\) as above, \(\log|1-ts|\) is the sum of the two rotated logarithms \(\log|1+\zeta X|,\log|1+\bar\zeta X|\) minus \(2\log|1+X|\), each with square integrable singularities.
For the smaller parameters, \(-\log(1-t_{i\ell}s)\le 2t_{i\ell}S\ll \log(1+t_{i\ell}L)\) on this interval.
Sum the two bounds by the triangle inequality to get (15).

Take \(i=1\) or \(2\) and \(j=3-i\).
On the part of \([1/4,S]\) with \(|H_i|\le\eta/4\), (1) and (12) imply \(|H_j|\ge\eta/2\) for large \(M\).
Also
\[
           |T_1 H_1 G_1-\lambda T_2 H_2 G_2|=|E'|\ll e^{-cM}.
\]
Thus outside \(\{|G_j|\le e^{-cM/2}\}\), the term involving \(H_j\) is at least twice the error in modulus for large \(M\).
It follows that \(|H_i|^{-1}\ll_{A,\eta}|G_i/G_j|\).
The integral of the positive logarithm of this bound is \(O_{A,\eta}(1)\) by (13).
The exceptional set has \(\omega\)-measure \(O(e^{-cM/8})\) by the negative moment in (13), so its contribution is \(O(M e^{-cM/16})\) by (15).
On \(|H_i|>\eta/4\) the negative logarithm is bounded.
This proves (14).

<a id="length"></a>
## Positive logarithms and the size of the interval

On \(0<s<1/4\), convexity in \(t\in[0,4]\) gives
\[
              -\log(1-ts)\le (t/4)(-\log(1-4s)).
\]
The right side is integrable against \(s^{-3/2}ds\), with integral \(O(t)\).
Together with (14), \(T_i\le A\) and \(d\omega(s)\ge ds/(2\pi s^{3/2})\) above \(1/4\), this gives
\[
                      \int_0^S \log^-|H_i(s)|\,\frac{ds}{s^{3/2}}
                                                  \ll1.
\]
Use [the finite integral in C999 v3, (19)](Yin_C_G0999_v3.md#tail) separately for each \(t=t_{i\ell}\),
\[
         -\int_0^S\log|1-ts|\,\frac{ds}{s^{3/2}}
               \ge \frac2{\sqrt S}\log(1+tS)\qquad(t\ge0).
\]
The estimate is valid for any endpoint \(S>0\), including \(tS=1\), by the continuous endpoint value of the antiderivative.
After summing, both
\[
       \log H_i(-S)\ll\sqrt S,\qquad
       \int_0^S\log^+|H_i(s)|\,\frac{ds}{s^{3/2}}\ll1                \tag{16}
\]
follow, since the finite integral of \(\log|H_i|\) is nonpositive.
Concavity of \(\log H_i(-s)\) on \(s\ge0\), its value zero at zero and the maximizing index in (10) now give
\[
                 \sqrt S\gg \max_i\log H_i(-S)
                        \ge(S/L)\kappa M,\qquad S\gg M^2 .          \tag{17}
\]
Moreover the second bound of (16) gives \(\int_{1/4}^S\log^+|H_i|\,d\omega\ll1\).
Use the density in (13) above \(s=1\), and \(|H_i(s)|\le H_i(-1)\le e^A\) between \(1/4\) and one.
The approximation in (12) therefore gives
\[
                         \int_{1/4}^S\log^+|J_i|\,d\omega\ll1 .       \tag{18}
\]

<a id="tail"></a>
## The tail depends only on the interpolating degree

By (10), (12) and the nonnegative coefficients of \(H_i(-s)\), \(\max_{|s|\le S}|J_i(s)|\le e^{\kappa M}+O(e^{-cM})\).
The reciprocal polynomial of \(J_i\) at degree \(M-1\), or the maximum principle in the exterior disk, gives
\[
             \log^+|J_i(s)|\ll M(1+\log(s/S))\qquad (s\ge S).
\]
Integration using (13) and (17) costs \(O(M/\sqrt S)=O(1)\).
Together with (7) and (18) this proves (3).
Using the original \(H_i\) for the tail would have permitted the larger degree \(n\).

By the exact coefficients in (3),
\[
             R\star_N V_i=(R\star_N K_i)(\sigma_i X).
\]
For a uniform phase \(\xi\), apply the [multiplier inequality](../audits/literature/Pri08/readme.md#composition) to \(R\) and \(K_0+\xi V_i\) and integrate in the phase as in [C999 v1](Yin_C_G0999_v1.md#height).
The constant coefficients of the output and the multiplier are nonzero except possibly at \(\xi=-1\).
The phase means give \(h(R,R\star_N V_i)\le m(R)+h(K_0,V_i)\).
This proves (4).

The interpolation uses only the requested values on \(I\) and their reflected positions.
No conclusion on the size of the original kernels away from the finite interval or on the existence of integral outputs is needed.
The uniform bounds on \(T_i\) and the separation in (1) remain hypotheses.

## Assessment history

### Decision arbitrary-support

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:23 |
| status | proved |
| reason | I adopt (3) and (4) after R2855. I checked the exact multiplier identity with interpolation at the occupied positions, the distinction between those nodes and the basis used to recover the ordinary coefficients, and the error on a set of small values. The cost of the new tail uses the number of requested positions. The polynomial replacing a kernel need not itself have all roots on the circle. The hypotheses on separation and the two linear coefficients remain essential to this estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v5](#statement) | Replacement polynomials matching the required multipliers at arbitrary positions, with bounded joint height and an estimate for each oriented output. |
| argument | [Interpolation data](#nodes) | Quadratic nodes and the consecutive Newton basis. |
| argument | [Interpolation errors](#interpolation) | Bounds independent of the spacing and a disk depending on the number of nodes. |
| argument | [Logarithmic derivatives](#values) | Local square norm through the cutoff and treatment of exceptional small values. |
| argument | [Finite integral](#length) | Positive logarithm on the prescribed interval and its length. |
| argument | [Remaining degree](#tail) | Transfer to the replacement polynomials and the exact outputs. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Szegő composition. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#statement) | Parameters and joint integral. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#height) | Phase averaging. |
| dependency | [C999 v3](Yin_C_G0999_v3.md#circle) | Logarithmic derivative moments independent of the number of nodes. |
| dependency | [C999 v3](Yin_C_G0999_v3.md#tail) | Finite integral for a single factor. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md#composition) | Theorem 1.1 at printed p. 256. |
| support | [C999 v3](Yin_C_G0999_v3.md#height) | Earlier bound under a density condition. |
| support | [C999 v3](Yin_C_G0999_v3.md#small) | Earlier exceptional set argument. |
| review | [R2855](../audits/reviews/Yin_R_G2855_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arbitrary-support)
