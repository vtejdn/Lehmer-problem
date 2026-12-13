---
author: Yin
---

# Zeros of balanced collision polynomials for simultaneous powers of a unit

<a id="statement"></a>
## The reciprocal zeros and total logarithmic measure

Let \(\alpha\) be an algebraic unit of degree \(d\) such that every positive power still has degree \(d\).
Write \(P_a\) for the monic minimum of \(\alpha^a\) and assume \(\mu=m(P_1)>0\), with [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) and natural logarithms.
For a nonempty finite set \(A\) of positive integers put
\[
 F_A=\prod_{a\in A}P_a,\qquad H_A=(X-1)F_A,\qquad
 \sigma=\mu\sum_{a\in A}a .
\]
The full lists of powers give \(m(P_a)=a\mu\), so the factors of \(H_A\) are distinct and \(m(H_A)=\sigma\).

**Definition.**
For \(N\ge1\) set
\[
 \mathcal R_{A,N}=\left\{\epsilon\in\{-1,0,1\}^N:
              H_A\mid\sum_{j=0}^{N-1}\epsilon_j X^j\right\},
 \qquad
 Z_{A,N}(z)=\sum_{\epsilon\in\mathcal R_{A,N}}z^{|\operatorname{supp}\epsilon|}.
\]
Each word has the same number of positive and negative entries and vanishes at all the indicated powers simultaneously.

For a polynomial \(Z\) of degree at most \(N\) with \(Z(0)=1\) define
\[
 I_N(Z)=\frac1N\sum_{Z(\zeta)=0}|\operatorname{Im}(1/\zeta)|,\qquad
 J_N(Z)=\frac1N\sum_{Z(\zeta)=0}|\operatorname{Re}(1/\zeta)|.
\]
Zeros count with multiplicity and empty sums are zero.
For an absolute constant \(C\) and \(0<\sigma<1/8\),
\[
 \limsup_{N\to\infty}
 \left|I_N(Z_{A,N})-\frac4\pi\log(1/\sigma)\right|\le C .            \tag{1}
\]
For every \(A,N\),
\[
                         J_N(Z_{A,N})\le2 .                          \tag{2}
\]
Thus (1) also holds with the absolute reciprocal moduli in place of the imaginary parts and a possibly larger constant.
Any limit in \(N\) first fixes the unit and the powers.
All constants in (1) and (2) are independent of their choices.

In particular, boundedness of \(\limsup_N I_N(Z_{\{1\},N})\) uniformly over the indicated units with \(0<\mu<1/8\) is equivalent to the [unrestricted positive gap](../tasks/Yin_T_G0001_v1.md#contract).
Indeed, for a polynomial of positive measure below \(\log 2\) one may discard zero roots and select an irreducible unit factor of no greater positive measure by the leading and constant coefficients and multiplicativity.
If a root \(\xi\) of this factor drops degree at exponent \(n\), take its relative norm \(\gamma\) to \(L=\mathbb Q(\xi^n)\).
With \(e=[\mathbb Q(\xi):L]>1\), one has \(\gamma^n=(\xi^n)^e\).
Taking logs of the exterior moduli and summing over embeddings of \(L\) gives \([L:\mathbb Q(\gamma)]m(\gamma)=m(\xi)>0\), since each embedding extends \(e\) times.
The degree strictly decreases, so [norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) terminates.
This use of descent concerns existence only.
No uniform bound for the statistic is established here.

**Provenance.**
This candidate argument is a project deduction developed by Yin's research delegate on 2026-12-12 UTC for the [companion lattice and collision investigation](../strategies/Yin_S_G0006.md#integral-minor-proliferation-2026-11-05).
It combines the [integral digit count](Yin_C_G0345_v560.md#count) and [dissociation argument](Yin_C_G0345_v570.md#matrix) with the real Coulson formula and a test of analytic reweighting.
The original sources and the scope of each use are given below.

<a id="torus"></a>
## Recurrence tori and complex weights

For a monic \(Q\in\mathbb Z[X]\) of degree \(D\ge1\) with constant term \(\pm1\), let
\[
 X_Q=\{x\in(\mathbb R/\mathbb Z)^{\mathbb Z}:Q(S)x=0\},\qquad (Sx)_j=x_{j+1}.
\]
The first \(D\) coordinates are free and the recurrence determines all other coordinates in both directions.
Thus Haar probability corresponds to independent uniform first coordinates.
Equivalently \(X_Q\) is the group of homomorphisms from the additive group of \(\mathbb Z[X]/(Q)\) to \(\mathbb R/\mathbb Z\), evaluated on \(X^j\).
In particular \(x\mapsto e(\sum c_jx_j)\), where \(e(t)=\exp(2\pi i t)\), is trivial exactly when \(Q\mid\sum c_jX^j\) for an integral polynomial.
A nontrivial character integrates to zero by translation.

For \(|\omega_j|=1\) put \(H=H_A\) and define
\[
 \begin{split}
 Z^\omega_{A,N}(z)
 &=\int_{X_H}\prod_{j<N}\big(1+2z\operatorname{Re}(\omega_j e(x_j))\big)\,dx\\
 &=\sum_{\epsilon\in\mathcal R_{A,N}}
             z^{|\operatorname{supp}\epsilon|}\prod_{j<N}\omega_j^{\epsilon_j},\\
 c_N(\omega)&=\max_{x\in X_H}
             \frac1N\left|\sum_{j<N}\omega_j e(x_j)\right|.
 \end{split}
\]
All sums and products over \(j<N\) start at zero.
Orthogonality gives the second line.
The polynomial is even by balance and real by negation of the words.
Taking all weights equal to one recovers \(Z_{A,N}\).
Since the constant sequences belong to \(X_H\), the maximum is unchanged on replacing the absolute value by the real part.

<a id="count"></a>
## Growth on the real axis

Put
\[
 E_N=\frac{\log(N+1)+d|A|\log(8N)}N .
\]
Then for \(0\le t\le1/2\),
\[
 \log(1+2t)-\sigma-E_N\le N^{-1}\log Z_{A,N}(t)\le\log(1+2t).       \tag{3}
\]
In fact choose \(0\le\theta\le1/2\) with \(\theta(1-\theta)=t/(1+2t)\).
The difference of two independent Bernoulli digits of parameter \(\theta\) has probabilities proportional to \(t,1,t\).
For independent digits at all positions the probability of equality of both the cardinality and every evaluation at the selected powers is \(Z_{A,N}(t)/(1+2t)^N\).

For each \(a\), at an embedding sending \(\alpha^a\) to \(\beta\), the modulus of a binary sum is bounded by \(N\max(1,|\beta|)^N\).
Partition the real coordinates and the two real components at one embedding of each complex pair into half-open intervals of length \(1/2\).
Two values in the same box differ by an algebraic integer of modulus less than one at every embedding, hence coincide by the integral norm.
There are at most \((8N)^d e^{Na\mu}\) values at this power.
Multiplying these bounds and \(N+1\) for the cardinality gives at most \(\exp(N(\sigma+E_N))\) joint outcomes.
The sum of the squared probabilities is at least the reciprocal of this number, proving (3).

<a id="density"></a>
## Dissociated indices for all the powers at once

Call a set of indices dissociated modulo \(Q\) if its binary subset sums of powers of \(X\) are distinct modulo \(Q\).
Equivalently it supports no nonzero signed word with coefficients in \(\{-1,0,1\}\) divisible by \(Q\).
Let \(D(Q)\) be the limiting maximum fraction of dissociated indices in \([0,M)\) as \(M\to\infty\).
The maxima of the cardinalities are subadditive by restriction to adjacent intervals and invertibility of \(X\), so the limit is their infimum after division by \(M\).
We claim
\[
               D(H_A)\ge D(F_A)\ge c_0\min(1,\sigma)
\]
for an absolute \(c_0>0\).
In particular this gives \(D(P_b)\ge c_0\min(1,b\mu)\) for any positive \(b\).

Here is the extension of the [contracting matrix and shattering proof](Yin_C_G0345_v570.md#matrix) to distinct minima.
Let \(g\) be the monic product of the linear factors of \(F_A\) with roots in the open unit disk.
It is real, of positive degree \(s\), since the unit has positive measure.
Multiplication by \(X\) on \(\mathbb R[X]/(g)\) gives an invertible operator \(T\) of spectral radius less than one with \(|\det T|=e^{-\sigma}\) and \(F_A(T)=0\).
These facts use every contracting root with its multiplicity in the product.
If \(L\) reads the coefficient of degree \(s-1\), then \(\sum_{i\ge0}|L(T^iv)|^2\) is a positive definite quadratic form.
Convergence follows from the spectral radius, and a nonzero representative of degree \(j\) is detected at \(i=s-1-j\).
In Euclidean coordinates for this form the matrix \(B\) of \(T\) satisfies \(I-B^tB=L^tL\) in the same coordinates.
Its singular values are one with multiplicity \(s-1\) and \(e^{-\sigma}\) once.

We use the Gaussian comparison of Breuillard and Varjú, [BV20, arXiv:1510.04043v4, Lemma 9(ii)–(iv), p. 8](https://arxiv.org/pdf/1510.04043v4#page=8), with the [Gaussian scale conventions](../audits/literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) and [analytic qualifications](../audits/literature/BV20/Yin_U001.md#bv20-u001).
The [proof of Proposition 13 on pp. 14–16](https://arxiv.org/pdf/1510.04043v4#page=14) supplies the telescoping method and the metric construction for one orbit.
For the product of orbits the input from Lemma 9 consists of subadditivity under independent convolution, decrease with increasing noise covariance and increase of the scale difference under independent convolution, all for bounded vectors and invertible scales.
Write \(J(V,C)=h(V+CG)-h(CG)\), with \(h\) differential entropy in nats and \(G\) an independent standard Gaussian of the appropriate dimension.
Let \(V=\sum_{i\ge0}\xi_i B^i v\) with fair independent binary digits, and let \(V_M\) have the first \(M\) terms.
These variables are bounded for fixed \(B,v\).
For an independent copy \(V'\) we have \(V\overset{d}=V_M+B^M V'\), so
\[
 J(V,B^M)-J(V,I)\le J(V_M,B^M)\le \mathcal H(V_M)
\]
by convolution subadditivity, \(J(B^M V',B^M)=J(V,I)\), and the entropy bound for a finite mixture.
Here \(\mathcal H\) is discrete Shannon entropy in nats.
In the telescoping sum on the left each difference
\(J(V,B^i)-J(V,B^{i-1})\) for \(1\le i\le M\) is at least \(J(\xi_0v,B)-J(\xi_0v,I)\).
Indeed the covariance difference is \(B^{i-1}(I-BB^t)(B^{i-1})^t\ge0\), so the scale difference increases under addition of independent summands.
Keep just the digit at \(i-1\) and change coordinates by \(B^{1-i}\).

Take \(v=t u\) for a unit left singular vector \(u\) corresponding to \(e^{-\sigma}\).
The one-digit difference is \(f(e^\sigma t)-f(t)\) with \(f(t)=h(t\xi_0+G_1)\) for a standard real Gaussian \(G_1\).
Indeed the orthogonal Gaussian coordinates perpendicular to \(u\) cancel.
The scale comparison gives monotonicity of \(f\) for \(t>0\) by rescaling to noise \(G_1/t\).
Strict concavity of entropy applied to the two distinct conditional Gaussian densities gives \(f(t)>h(G_1)\) for \(t>0\).
Also \(f(t)-h(G_1)\le\tfrac12\log(1+t^2/4)\), by comparison with the Gaussian of the same mean and variance.
Indeed for the mixture density \(p\) and this Gaussian density \(q\), \(\int p\log q=\int q\log q\) by the two moments and \(\int p\log(p/q)\ge0\) by \(\log u\le u-1\).
Hence \(f(t)\to h(G_1)\) as \(t\downarrow0\).
Thus some fixed \(t>0\) has \(f(2t)-f(t)=\gamma>0\), by iteration towards zero.
When \(\sigma\ge1\), the number of binary residues modulo \(F_A\) is at least \(\exp(\gamma M)\), since evaluation at \(B\) followed by application to \(v\) factors through these residues.

We also use the following elementary form of the [shattering argument and its attribution](Yin_C_G0345_v570.md#shattering).
For this form of Pajor's inequality see [van Handel, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221).
For a list of \(M\) elements of any abelian group, take the lexicographically least binary representative of each subset sum.
If all patterns on a set of indices occur among those representatives, that set is dissociated.
Otherwise replacing the larger of two equal-sum patterns by the smaller contradicts minimality.
A binary family shatters at least as many sets as its cardinality.
Indeed for its two last-bit sections the union contributes shattered sets omitting the last index and the intersection contributes shattered sets including it, proving the bound by induction from the empty list.
For \(0<\delta<1/2\) the binomial theorem gives
\[
 \sum_{j\le\delta M}\binom Mj\le
 \exp\big(M[-\delta\log\delta-(1-\delta)\log(1-\delta)]\big).
\]
Choose \(\delta\) so the displayed exponent per index is less than \(\gamma\).
This gives a dissociated set of size greater than \(\delta M\) when \(\sigma\ge1\).

If \(0<\sigma<1\), take the least power of two \(q\) with \(q\sigma\ge1\).
A dissociated set modulo \(F_{qA}\), where \(qA=\{qa:a\in A\}\), remains dissociated modulo \(F_A\) upon multiplying its indices by \(q\).
Indeed any forbidden word on the dilated indices is \(R(X^q)\) and would imply \(R(\alpha^{qa})=0\) for every \(a\in A\).
The powered minima stay distinct and their total measure is \(q\sigma\).
Thus the limiting density is at least \(\delta/q>\delta\sigma/2\).
This proves the claim with \(c_0=\delta/2\).

<a id="moment"></a>
## Exponential moments without a loss at the ends of the interval

If \(D(Q)\ge\eta>0\), then for every real \(s\) and fixed phases,
\[
 \int_{X_Q}\exp\left(s\sum_{j<N}\operatorname{Re}(\omega_j e(x_j))\right)dx
          \le \exp(s^2N/(2\eta)).
\]
On a dissociated subset \(I\) the same bound holds with \(N/\eta\) replaced by \(|I|\).
This is the exponential estimate in the proof of Rudin's inequality in [Sanders, Theorem 5.13, p. 57](https://people.maths.ox.ac.uk/~sanders/acha/notes.pdf#page=57).
Use \(e^{su}\le\cosh s+u\sinh s\) for \(-1\le u\le1\).
Every nonconstant term in the product integrates to zero by dissociation, and \(\cosh s\le e^{s^2/2}\).
For the full interval take a dissociated subset of \([0,M)\) of size \(l\ge\eta M\).
Translate it by each integer from \(1-M\) to \(N-1\), intersecting with \([0,N)\).
Each position is covered \(l\) times, and translation preserves dissociation.
Hölder with \(M+N-1\) equal exponents bounds the log integral by \(s^2 N(M+N-1)/(2l)\).
Let \(M\to\infty\).

Taking all phases one and using \(1+u\le e^u\) on the nonnegative factors gives, for \(0<\sigma<1/8\),
\[
 0\le N^{-1}\log Z_{A,N}(t)\le 2t^2/(c_0\sigma)
                   \qquad(0\le t\le1/2).                            \tag{4}
\]
The lower bound follows from the constant term and nonnegative coefficients.
The upper bound holds also for the twisted integrals on this interval, with the convention \(\log0=-\infty\).

<a id="zeros"></a>
## Integration along the two axes

For any even polynomial \(Z\) with \(Z(0)=1\) and degree at most \(N\),
\[
 I_N(Z)=\frac{2}{\pi N}\int_0^\infty\frac{\log|Z(t)|}{t^2}\,dt,
 \qquad
 J_N(Z)=\frac{2}{\pi N}\int_0^\infty\frac{\log|Z(it)|}{t^2}\,dt.
\]
These are the real Coulson formula for the reversed polynomial and its rotation.
For attribution see Jia-Yu Shao, Fei Gong and Ivan Gutman, [SGG11, *New Approaches for the Real and Complex Integral Formulas of the Energy of a Polynomial*](https://match.pmf.kg.ac.rs/electronic_versions/Match66/n3/match66_849-861.pdf#page=8), MATCH **66** (2011), pp. 851 and 856–857, (1.3) and (3.9).
Here is a direct proof in the even case.

Each opposite pair of roots contributes a factor \(1-u^2t^2\), with \(u\) a reciprocal root.
Changing variables to \(s=1/t\) gives
\[
 \int_0^\infty\frac{\log|1-u^2t^2|}{t^2}\,dt
   =\lim_{R\to\infty}\int_{-R}^R(\log|s-u|-\log|s|)\,ds
   =\pi|\operatorname{Im}u|.
\]
To see the last equality, translate by \(\operatorname{Re}u\) in the first term.
The two changes at the ends cancel up to \(O_u(1/R)\), since the integrand there is \(\log R+O_u(1/R)\).
For \(v=|\operatorname{Im}u|>0\) the remaining integral is \(\int_0^\infty\log(1+v^2/s^2)\,ds=\pi v\) by integration by parts.
For \(v=0\) it vanishes.
The paired integral converges at both ends and any finite logarithmic singularities are integrable.
Replace \(u\) by \(iu\) for the other axis.

For twisted and untwisted polynomials the torus integral bounds \(|Z(it)|\) by \((1+4t^2)^{N/2}\).
Integration gives (2) also for every twist.
For (1), the integral of \(N^{-1}\log Z_{A,N}(t)/t^2\) up to \(\sigma\) is bounded by (4).
Between \(\sigma\) and \(1/2\), (3) and \(\log(1+2t)=2t+O(t^2)\) give \(2\log(1/\sigma)+O(1)+O(E_N/\sigma)\).
On the remaining half-line use \(1\le Z_{A,N}(t)\le(1+2t)^N\).
Since \(E_N/\sigma\to0\) at each fixed input, these estimates prove (1).

<a id="annuli"></a>
## Zeros in annuli at every admissible scale

There are absolute \(0<c<1<B\) such that, if \(E_N\le\sigma\), then for every \(4\sigma\le r\le1/4\),
\[
 \#\{\zeta: Z_{A,N}(\zeta)=0,\ cr\le|\zeta|\le Br\}\ge cNr .          \tag{5}
\]
Indeed, if \(n(s)\) counts the zeros of \(Z_{A,N}\) of modulus at most \(s\), the circular mean of \(\log|Z_{A,N}|\) at radius \(2s\) is at least \(n(s)\log2\).
This follows by averaging each factor \(1-z/\zeta\), whose log modulus has mean \(\log^+(2s/|\zeta|)\), including equality of the radii by integrability of the log sine.
The coefficient bound gives \(n(s)\le4Ns/\log2\).
By (3), \(\log(1+2r)\ge2r-2r^2\) and pairing opposite zeros,
\[
 Nr\le\log Z_{A,N}(r)\le
            \tfrac12\sum_\zeta\log(1+r^2/|\zeta|^2).
\]
In the dyadic shells \((2^{-j-1}\epsilon r,2^{-j}\epsilon r]\) with \(j\ge0\), the sum is \(O(Nr\epsilon\sum_{j\ge0}2^{-j}(1+j+\log(1/\epsilon)))\) for \(0<\epsilon<1\).
In \((2^jBr,2^{j+1}Br]\) the corresponding bound totals \(O(Nr/B)\).
Choose \(\epsilon\) small and \(B\) large so these two contributions leave at least \(Nr/2\) in the middle.
Each remaining term is bounded in terms of \(\epsilon\), giving (5) after decreasing \(c\).

<a id="weights"></a>
## Dependence on the phases

The same real-axis argument gives a uniform estimate for the weighted polynomial.
For \(0<\sigma<1/8\) and every \(N,\omega\),
\[
 I_N(Z^\omega_{A,N})\le C+\frac4\pi c_N(\omega)\log(1/\sigma).       \tag{6}
\]
Use the twisted upper bound in (4) up to \(\sigma\).
For \(\sigma\le t\le1/2\) the product is nonnegative and at most \(\exp(2tN c_N(\omega))\).
For larger \(t\), \(|Z^\omega_{A,N}(t)|\le(1+2t)^N\).
The absolute value inside the logarithm in the integral formula allows real zeros beyond the interval of positivity.

In fact there is an absolute \(C'\) such that at each fixed input with \(0<\sigma<1/8\)
\[
 \limsup_{N\to\infty}\ \sup_{|\omega_j|=1}
 \left|I_N(Z^\omega_{A,N})-\frac4\pi c_N(\omega)\log(1/\sigma)\right|
 \le C'.
\]
We give details because the phases can depend on \(N\).
For any squarefree monic integral unit polynomial \(Q\) of degree \(D\), the Haar measure of
\[
 \{x\in X_Q:\max_{j<N}\|x_j\|_{\mathbb R/\mathbb Z}\le\epsilon\}
\]
is at least \(c_Q\epsilon^D e^{-Nm(Q)}\) for \(0<\epsilon<1/4\).
In the initial \(D\) real coordinates the shift is diagonalizable over \(\mathbb C\).
In real block coordinates take intervals and disks of radii \(c'_Q\epsilon\max(1,|\beta|)^{-N}\) on the real roots and complex pairs respectively.
For small enough \(c'_Q\) the initial vector lies in the injective cube and all the indicated observations have modulus at most \(\epsilon\).
Taking volumes counts each complex pair twice, as in the [single-orbit body calculation](Yin_C_G0277_v1.md#argument).
Disjoint translates of the body of radius \(\epsilon/2\) around a maximal \(\epsilon\)-separated set also give a cover of this torus in the observation metric by at most \(C_Q\epsilon^{-D}e^{Nm(Q)}\) balls of radius \(\epsilon\).

Center the body for \(H\) of radius \(\sigma\) at a maximizer of the real part defining \(c_N\).
For \(t\in[\sigma,1/4]\), on this body the log product divided by \(N\) is at least \(2t(c_N-2\pi\sigma)-O(t^2)\) by Taylor's inequality.
Integration over the body costs at most \(\sigma+O_H((1+|\log\sigma|)/N)\) in normalized log.
For \(0\le t\le\sigma\), Jensen's inequality for the logarithm gives a lower bound \(-O(t^2)\) since each character has mean zero.
For the rest of the Coulson integral the negative contribution divided by \(N\) is bounded absolutely.
Indeed for each factor \(1-t/\zeta\), write \(u=|\zeta|\) and use \(|1-t/\zeta|\ge|1-t/u|\).
Below \(u/2\) the integral of the negative log part against \(dt/t^2\) from \(1/4\) is at most \(2\log(2u)/u\) when the interval is nonempty.
On \([u/2,2u]\) it is \(O(1/u)\) and this interval matters only for \(u\ge1/8\).
Above \(2u\) the negative part vanishes.
This proves the stated lower estimate after integration, since \(\sigma|\log\sigma|\) is bounded.

<a id="coherence"></a>
## Twisting by a higher power of the same unit

Let \(b\ge1\) lie outside \(A\), let \(\nu=b\mu\) and take one Haar point \(y\in X_{P_b}\) with \(\omega_j=e(y_j)\).
For every \(N\), orthogonality in the expansion over signed words gives
\[
                  \mathbb E_y Z^\omega_{A,N}(z)= Z_{A\cup\{b\},N}(z). \tag{7}
\]
Indeed \(P_b\) is coprime to \(H\) over \(\mathbb Q\), and all factors are monic integral.
The original word must satisfy the additional equation, with its signs unchanged.

For the same twists we have
\[
 \limsup_{N\to\infty}\mathbb E_y c_N(\omega)
      \le \min\left(1,C\sqrt{\frac{\sigma}{\min(1,\nu)}}\right).      \tag{8}
\]
Fix \(0<t\le1\) and take the [observation cover](#weights) for \(X_H\) at radius \(t/(4\pi)\).
If \(c_N\ge t\), at some center the real sum divided by \(N\) is at least \(t/2\).
Use the [exponential moment bound](#moment) for \(X_{P_b}\) at this center with \(\eta=c_0\min(1,\nu)\) and \(s=\eta t/2\).
The probability is bounded by
\[
 C_{H,t}\exp\big(N(\sigma-\eta t^2/8)\big)
\]
after summing over the cover.
When \(t>\sqrt{8\sigma/\eta}\) this tends to zero.
Use \(0\le c_N\le1\) and decrease \(t\) to the threshold whenever it is below one.
This proves (8) without a uniform covering constant in \(H\).

<a id="separation"></a>
## One choice of powers with opposite effects on the two averages

For \(0<\mu\le1/16\) choose
\[
 k=\max\{2^j:j\ge0,\ 2^j\le\mu^{-1/4}\},\qquad
 A=\{1,\ldots,k\},\qquad b=k^3 .
\]
Then \((2k)^{-4}<\mu\le k^{-4}\), \(\sigma=\mu k(k+1)/2\asymp k^{-2}\) and \(\nu=b\mu\asymp k^{-1}\).
These inequalities do not change the order of the limits.
For all sufficiently large \(k\), (1), (6), (7) and (8) give
\[
 \limsup_{N\to\infty}\mathbb E_y I_N(Z^\omega_{A,N})\le C,\qquad
 \limsup_{N\to\infty}
 \left|I_N(\mathbb E_y Z^\omega_{A,N})-\frac4\pi\log k\right|\le C .
\]
The expectation of \(I_N\) exists since the zeros of the monic reversed polynomial of degree \(N\), padded by zeros, vary continuously as an unordered multiset.
For the first bound the extra term in (6) is \(O(k^{-1/2}\log k)\).
The second uses \(\sigma+\nu\) at the joint evaluation.
For independent uniform phases on the full \(N\)-torus, the mean polynomial is one and the mean of \(|Z^\omega_{A,N}(z)|^2\) is exactly \(Z_{A,N}(|z|^2)\) by orthogonality of distinct words.

Every nonzero word in \(\mathcal R_{A,N}\) has at least \(2k+2\) terms.
Otherwise its two sides would have equal sizes \(l\le k\) and identical power sums of the \(\alpha^j\) through order \(l\).
Use [Newton's identities](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution) in logarithmic form.
For a list \(u_i\) the coefficients through degree \(l\) of \(\log\prod_i(1-u_i z)\) are the negatives of these sums divided by their indices.
Exponentiation therefore identifies the two polynomials of degree \(l\), hence both lists as multisets.
Distinct powers of the nontorsion unit cannot agree across disjoint supports.

<a id="reweighting"></a>
## Cost of analytic reweighting

The comparison comes from Ferenc Bencs, Brice Huang, Daniel Z. Lee, Kuikui Liu and Guus Regts, [BHLLR25, *On Zeros and Algorithms for Disordered Systems: Mean-Field Spin Glasses*, arXiv:2507.15616v2](https://arxiv.org/pdf/2507.15616v2#page=7), §§2.1–2.3, pp. 7–10, Theorem 2.1, Lemma 2.2 and (9).
Those passages motivate counting zeros by Jensen's formula after multiplication by an analytic random factor and estimating the resulting second moment.
The following lower bound uses the arithmetic average (7) and requires no spin glass theorem.

Write \(\tau=\sigma+\nu\), and choose \(c,B\) as in (5).
For \(8B\tau\le R\le B/2\) and \(N\) with the error \(E_N\) for \(A\cup\{b\}\) at most \(\tau\), write \(z=Re^{i\theta}\) and let \(d\theta/(2\pi)\) be the averaging measure.
For a measurable random factor \(G_y\) analytic on a neighborhood of the closed disk, with \(G_y(0)=1\), one has
\[
 \int\log\mathbb E_y|G_y(z)Z^\omega_{A,N}(z)|^2\,\frac{d\theta}{2\pi}
 +\int\log\mathbb E_y|G_y(z)^{-1}|^2\,\frac{d\theta}{2\pi}
 \ \ge\ \frac{c\log2}{B}NR
\]
whenever the two logarithms are integrable and both moments are finite almost everywhere.
In particular the bound holds with \(G_y=1\), interpreting isolated common zeros by integration.
Indeed finiteness of the inverse moment permits Cauchy–Schwarz pointwise almost everywhere, so the sum of the two log integrands is at least \(2\log|Z_{A\cup\{b\},N}(z)|\).
By (5) with \(r=R/(2B)\) there are at least \(cNr\) zeros within \(R/2\).
Each contributes at least \(\log2\) to the circular log mean, proving the bound.
Consequently reducing the first integral to \(o(NR)\) along any such choices forces a cost of order at least \(NR\) in the second.
This leaves open reweightings with large reciprocal moments and provides no uniform exclusion of the zero populations in (5).

## Assessment history

### Decision simultaneous-collision-zeros

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:21 |
| status | proved |
| reason | Counting one word at every selected power and comparing real integral formulas identifies the divergent contribution of the reciprocal zeros. The weighted estimate at the same small total measure separates a random phase from the average polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reciprocal zeros](#statement) | Both sums and the order of the input and length limits, annular counts, both weighted estimates for \(0<\sigma<1/8\) and the cost of analytic reweighting. |
| argument | [Recurrence tori](#torus) | Orthogonality, phase invariance and balanced words. |
| argument | [Counting](#count) | Integral embeddings and the joint image bound. |
| argument | [Dissociation](#density) | Gaussian comparison for the joint evaluation, shattering and substitution. |
| argument | [Exponential moments](#moment) | Single subset, translated cover and interval endpoints. |
| argument | [Zeros](#zeros) | Reciprocal integral formulas and small and large radii. |
| argument | [Annuli](#annuli) | Jensen count and upper bounds for the inner and outer tails. |
| argument | [Weights](#weights) | One-sided and two-sided estimates, including the observation volume and covering bound in the same window. |
| argument | [Coherence](#coherence) | Joint powers and covering for fixed centers. |
| argument | [Separation](#separation) | Phase averaging, opposite orders of growth and support constraint. |
| argument | [Reweighting](#reweighting) | Common lower cost for analytic reweightings and reciprocal factors. |
| dependency | [Norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Existence of degree-preserving inputs. |
| dependency | [Digit count](Yin_C_G0345_v560.md#count) | The embedding boxes. |
| dependency | [Dissociation](Yin_C_G0345_v570.md#matrix) | Contracting realization and shattering method. |
| dependency | [Gaussian scale comparison](../audits/literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Only the stated directions with the recorded analytic qualifications. |
| review | [Independent review](../audits/reviews/Yin_R_G1506_v1.md#finding) | All eight formulas and applications. The window after (6) is now repeated explicitly and the attributions identified by the reviewer were supplied. |

## Current assessment

[Selected decision](#decision-simultaneous-collision-zeros)
