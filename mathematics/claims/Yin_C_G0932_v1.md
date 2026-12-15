---
author: Yin
---

# Optimal prediction of relative bits for a dyadic pair of integral polynomials

A research delegate for Yin developed this proof draft as a project deduction on 2026-12-15T05:22 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
Agent-S proposed the two noisy outputs, the bit experiment, the information upper bound and the cyclotomic test.
We compute the maximum over all measurable predictors and prove a converse by combining the entropy at several noise levels with a finite determinant bound.
The joint likelihood can overcome the size of the coefficients.
At exponential precision its success is equivalent, up to changing the absolute exponent, to the [pair height bound sought in S8](../strategies/Yin_S_G0008.md#signed-frobenius).

<a id="statement"></a>
## Prediction from two noisy polynomial images

Let \(A,B\in\mathbb Z[z]\) be monic reciprocal polynomials of the same even degree \(d\ge2\), coprime over \(\mathbb Q\), with constant terms one and \(A\equiv B\bmod 2\).
Use natural logarithms, probability arclength \(\nu\) on the unit circle and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Put
\[
 W=|A|^2+|B|^2,\qquad K=\exp\left(\tfrac12\int\log W\,d\nu\right),
 \qquad Q_{st}=\int z^{t-s}W(z)\,d\nu(z)\quad(0\le s,t<d).
\]
In particular \(K\ge\sqrt2\) by the arithmetic-geometric mean inequality and \(m(A),m(B)\ge0\).
The matrix \(Q\) is real symmetric and positive definite, since \(W>0\).

<a id="experiment"></a>
**Definition.**
Represent the additive torus \(\mathbb T=\mathbb R/\mathbb Z\) by \([0,1)\).
For \(C(z)=\sum_\ell C_\ell z^\ell\) write \((C(S)x)_i=\sum_\ell C_\ell x_{i+\ell}\), using the forward shift.
Take \(3d\) independent Haar coordinates \(X_0,\ldots,X_{3d-1}\) and two independent standard real Gaussian vectors \(G,G'\) of length \(2d\), independent of \(X\).
At noise level \(\sigma\ge0\) put, for \(0\le i<2d\),
\[
 Y_i=\{(A(S)X)_i+\sigma G_i\},\qquad
 Z_i=\{(B(S)X)_i+\sigma G'_i\},
\]
\[
 U_i=\{2Y_i\},\qquad V_i=\{2Z_i\},\qquad
 D_i=\lfloor2Y_i\rfloor-\lfloor2Z_i\rfloor\bmod 2 .
\]
Braces denote fractional parts.
For \(0\le t<d\), let \(a_{\sigma,t}\) be the maximum of
\[
 \Pr\{f(U,V,D_0,\ldots,D_{d+t-1})=D_{d+t}\}-\tfrac12
\]
over measurable binary functions \(f\), and set \(a_\sigma=d^{-1}\sum_t a_{\sigma,t}\).
The previous bits are their true values.
This experiment measures successive conditional prediction, with no assertion about propagating guesses.

Both output vectors have product Haar marginals and are dependent on each other at every finite noise level.
Conditional on \(U,V\), every consecutive block of \(d\) relative bits is uniform, even at zero noise.
With the stipulated past, \(a_{0,t}=1/2\).
For \(\sigma>0\) let \(g_\sigma\) be the probability density of \(N(0,\sigma^2 Q)\) modulo \(\mathbb Z^d\) relative to Haar probability.
Let \(g_{\sigma,t}\) be its average over translations by half a unit in any subset of the coordinates strictly after \(t\), and let \(\tau_t\) translate by \(e_t/2\).
Then
\[
 \boxed{\quad a_{\sigma,t}=\tfrac14
             \|g_{\sigma,t}-\tau_t g_{\sigma,t}\|_1 .\quad}              \tag{1}
\]
Every such advantage decreases weakly with \(\sigma\).
For mutual information \(I_\sigma=I(Y;Z)\) in nats and \(\Theta(u)=\sum_{n\in\mathbb Z}e^{-4\pi^2u^2 n^2}\), one has
\[
 2a_\sigma^2\ \le\ \frac{I_\sigma-I_{2\sigma}}d
     \ \le\ 2(\log 2)a_\sigma,\qquad
 0\le\frac{I_\sigma}d\le\log\Theta(\sigma K).                         \tag{2}
\]
The following converse is uniform in \(d\) and in both coefficient lists.
With \(H=(\det Q)^{1/(2d)}\), for each integer \(r\ge1\),
\[
 a_\sigma\ \ge\
 \frac{\log(1/(\sqrt{2\pi e}\,\sigma H))-\log\Theta(2^r\sigma K)}
      {2r\log 2},
 \qquad
 \boxed{\quad a_{1/(256K^3)}\ge\tfrac14 .\quad}                         \tag{3}
\]
Assign parameters \(j\to\infty\) to any sequence of these pairs.
On each fixed infinite subsequence the following two conditions are equivalent.
\[
 \log K=O(j)
 \quad\Longleftrightarrow\quad
 \exists C>0\ \ \forall\text{ sufficiently late terms}\quad
 \max_{\sigma\ge e^{-Cj}}a_\sigma\ge 1/100 .                          \tag{4}
\]
The maximum is at the left endpoint.
The implied constant and \(C\) may change in passage between the two assertions.

For the [dyadic powers](#arithmetic) of one reciprocal input, even the matrix \(Q\) detects every coefficient denominator prime.
The [two parity classes](#phases) enter one likelihood.
On the [Salem example](#separation) the best prediction using just the current scalar residual has vanishing advantage while the joint advantage tends to \(1/2\).
The [cyclotomic example](#torsion) has vanishing joint advantage throughout every allowed exponential noise range.
Neither example is a shrinking family of positive measures.
The [precise test for such families](#criterion) remains conditional.

<a id="argument"></a>
## The common input and the conditional translations

Define the integral torus map
\[
 M(y,z)=B(S)y-A(S)z\pmod1
\]
on the first \(d\) output positions, and write \(T=M(Y,Z)\).
The input contributions commute on these positions, so
\[
 T=\sigma(B(S)G-A(S)G')\pmod1 .                                        \tag{5}
\]
The covariance before scaling and reduction is \(Q\), the Gram matrix of the \(d\) shifts of the pair \((B,-A)\) in Euclidean coefficient space.
Under the reference law of two independent Haar vectors of length \(2d\), \(M\) has Haar image, since its last \(d\) columns in the first vector form a triangular block with unit diagonal.

To identify the actual joint law, represent a character by two integer polynomials \(h,k\) of degrees less than \(2d\), using coefficients as frequencies with exponential \(e^{2\pi i x}\).
Averaging over \(X\) kills it unless
\[
 Ah+Bk=0.
\]
There is no truncation since the degrees are less than \(3d\).
Coprimality over \(\mathbb Q\) and division by the monic \(B\) give exactly
\[
 (h,k)=(Bc,-Ac),\qquad c\in\mathbb Z[z],\quad \deg c<d,
\]
including the zero vector.
Its expectation is \(\exp(-2\pi^2\sigma^2 c^{\mathsf T}Qc)\), identifying \(c\) with its coefficient column.
Only the trivial character survives on either vector alone.
The character with \(c=1\) has positive expectation and nonzero frequencies on both vectors, proving dependence.
The same assertions hold for \(U,V\) by doubling the frequencies.
Conditional on \(G,G'\), each individual output is still Haar by translation, so \(T\) is independent of each output separately.

For positive noise the joint density relative to the reference law is \(g_\sigma(M(y,z))\).
Indeed the Fourier series of \(g_\sigma\) has the coefficients just found and converges absolutely by positive definiteness.
Pulling it back gives all the required character integrals, which determine the law by trigonometric approximation.
Thus, writing \(\mathcal E(g)=\int g\log g\) with Haar probability on the appropriate torus, we obtain
\[
 I_\sigma=\mathcal E(g_\sigma),\qquad I(U;V)=\mathcal E(g_{2\sigma})=I_{2\sigma}.
                                                                         \tag{6}
\]
Here mutual information is relative entropy of the joint law against the product of its marginals.
The densities are positive continuous functions by Gaussian periodization.

Take \(b\in\mathbb F_2^{2d}\) with \(B(S)b=0\) on the first \(d\) positions over \(\mathbb F_2\).
The translation \(Y\mapsto Y+b/2\) fixes each surviving character, hence preserves the law even for \(\sigma=0\).
It fixes \(U,V,T\) and adds \(b\) to \(D\).
Any \(d\) consecutive values of \(b\) determine a unique such vector by forward and backward recurrence, since \(B_d=B_0=1\).
For any event measured by \(U,V,T\), its intersections with all assignments to the chosen block therefore have equal probabilities.
This proves conditional uniformity even given \(U,V,T\).
In particular no single relative bit has an advantage given just \(U,V\).

<a id="likelihood"></a>
## The two possible lifts at one step

Use the real representatives of \(U,V\) to compute \(m_s=(B(S)U-A(S)V)_s\) without reduction.
The coefficient congruence gives
\[
 2T_s\equiv m_s+\sum_{\ell=0}^d B_\ell D_{s+\ell}\pmod 2,              \tag{7}
\]
where \(T_s\) is represented in \([0,1)\).
Indeed the discarded bits of \(Y,Z\) enter with coefficients \(B_\ell,-A_\ell\), respectively.
At step \(t\), the right sides for \(s<t\) are known.
At \(s=t\) only the last bit is unknown, with coefficient one.
This gives exact prediction for \(\sigma=0\) by (5).

For positive noise define \(x\in\mathbb T^d\) from the data at step \(t\).
For \(s<t\) take half the right side of (7) modulo one.
For \(s=t\) do the same setting \(D_{d+t}=0\), and for \(s>t\) take \(m_s/2\) modulo one.
Under the reference law, \(U,V\) and all the relative bits are mutually independent with their uniform laws.
In fact the two lists of discarded bits are independent uniform lists independent of both doubled vectors.
For fixed past and candidate \(D_{d+t}=b\), the remaining relative bits run bijectively through all remaining lift choices in (7), in increasing order of \(s\) by monicity.
Averaging the actual density over these reference choices gives the two likelihoods
\[
 L_0=g_{\sigma,t}(x),\qquad L_1=g_{\sigma,t}(x+e_t/2).
\]
The posterior probabilities are \(L_b/(L_0+L_1)\).
Choosing the larger likelihood, breaking ties in favor of zero, is measurable and maximizes success pointwise.
Its advantage is one quarter of the reference expectation of \(|L_0-L_1|\), since the past data have relative density \((L_0+L_1)/2\).
The absolute difference is unchanged by the target half shift or any later half shifts, so we can replace \(x\) by the full reference value of \(M\).
This value is Haar, proving (1).

Increasing the variance convolves \(g_\sigma\) with the wrapped Gaussian of the additional variance times \(Q\).
Convolution commutes with the translations and averaging in (1), and contracts the integral of the absolute value by the triangle inequality.
This proves monotonicity, including the endpoint by \(a_{0,t}=1/2\).

<a id="bits"></a>
## Information in the successive choices

Set \(g_{\sigma,-1}(x)=g_{2\sigma}(2x)\), the average of \(g_\sigma\) over all half shifts, as follows by keeping only its even frequencies.
Then \(g_{\sigma,d-1}=g_\sigma\) and
\[
 g_{\sigma,t-1}=\tfrac12(g_{\sigma,t}+\tau_t g_{\sigma,t}).
\]
The entropy difference \(\mathcal E(g_{\sigma,t})-\mathcal E(g_{\sigma,t-1})\) is the Jensen-Shannon divergence of the two translated densities with equal weights, since translation preserves \(\mathcal E\).
By the likelihood calculation it is also
\[
 \log 2-H_{\rm bin}(D_{d+t}\mid U,V,D_0,\ldots,D_{d+t-1})
 =\mathbb E\,\psi(b_t),
\]
where \(H_{\rm bin}\) is the average entropy of the binary posterior,
\(b_t=|L_0-L_1|/(2(L_0+L_1))\) under the actual law and
\[
 \psi(b)=(\tfrac12+b)\log(1+2b)+(\tfrac12-b)\log(1-2b).
\]
Indeed with \(p=g_{\sigma,t}\), \(q=\tau_t p\), and \(h=(p+q)/2\), the integrand of the divergence is
\[
 \tfrac12\big(p\log(p/h)+q\log(q/h)\big)
 =h\,\psi\left(\frac{|p-q|}{2(p+q)}\right).
\]
It is invariant under the target and later half shifts, so its Haar integral equals its reference expectation at the observed \(x\) as in (1).
The factor \(h(x)\) changes this expectation to the actual law of the past data.
Now \(\mathbb E b_t=a_{\sigma,t}\), and on \(0\le b\le1/2\),
\[
 2b^2\le\psi(b)\le2b\log 2 .
\]
The lower bound follows from \(\psi(0)=\psi'(0)=0\) and \(\psi''(b)=4/(1-4b^2)\ge4\) in the interior.
Convexity gives the upper chord bound, with \(0\log0=0\) at the endpoint.
Sum the differences, use Haar invariance under doubling in the initial term and average the squares before applying Jensen's inequality.
This gives the first two inequalities in (2).

<a id="converse"></a>
## Recovering advantage from the finite determinant

By Jensen's inequality under \(g_\sigma\,dx\) and Parseval,
\[
 0\le I_\sigma\le\log\int g_\sigma^2
     =\log\sum_{c\in\mathbb Z^d}e^{-4\pi^2\sigma^2 c^{\mathsf T}Qc}.
\]
Order the shifts of \((B,-A)\) by increasing exponent.
The squared Gram-Schmidt length at position \(s\) is the minimum of \(\int W|V|^2\,d\nu\) over monic polynomials of degree \(s\), by subtracting combinations of the earlier shifts.
Every such integral is at least \(K^2\) by Jensen's inequality and \(m(V)\ge0\), equivalently the [constant-term prediction bound after reversal](Yin_C_G0147_v84.md#section).
Writing the lengths as \(\ell_s\), expansion in the orthogonalized rows gives
\[
 c^{\mathsf T}Qc=\sum_{s=0}^{d-1}\ell_s^2
       \left(c_s+\sum_{v>s}\gamma_{sv}c_v\right)^2,\qquad
       \gamma_{sv}\in\mathbb R,\quad \ell_s\ge K.
\]
Sum first over \(c_0\), then \(c_1\) and so on.
At each step the [centered maximum in C926 v5](Yin_C_G0926_v5.md#duality) on the lattice \(\mathbb Z\) bounds the shifted sum by \(\Theta(\sigma K)\).
In its convention the scale at length \(\ell\) is \(1/(2\sqrt\pi\,\sigma\ell)\).
This proves the last bound of (2) without treating the shifted sums as independent laws.

For a lower estimate let \(\phi\) be the real \(N(0,\sigma^2Q)\) density.
Its periodization satisfies \(g_\sigma(\{x\})\ge\phi(x)\).
Unfolding the expectation of the bounded periodic logarithm gives
\[
 \frac{I_\sigma}{d}
 =\frac1d\int_{\mathbb R^d}\phi(x)\log g_\sigma(\{x\})\,dx
 \ge\frac1d\int_{\mathbb R^d}\phi\log\phi
 =\log\frac1{\sqrt{2\pi e}\,\sigma H}.
\]
The last equality uses the normalizing determinant and the mean \(d\) of the standardized squared length.
Summing (2) at \(2^u\sigma\), \(0\le u<r\), and using monotonicity now gives
\[
 2r(\log 2)a_\sigma\ge \frac{I_\sigma-I_{2^r\sigma}}d .
\]
This proves the first part of (3) at the original noise level.

For \(R=|\operatorname{Res}(A,B)|\), the [root energy estimate](Yin_C_G0147_v84.md#energy) and [finite covariance determinant estimate](Yin_C_G0147_v84.md#section) apply to this coprime real monic reciprocal pair with equal degrees and constant terms one.
In the notation there \(L=\log(K/\sqrt2)\), and \(Q\) is exactly the [section \(T_{d-1}\)](Yin_C_G0147_v77.md#determinant).
The inequality for \(\Delta_N\) in the proof of (2) of C147 v84, with \(N+1=d\), gives
\[
 \det Q\le K^{2d}e^{2dL}/R,\qquad
 H\le K^2/(\sqrt2\, R^{1/(2d)})\le K^2 ,
\]
where the last step uses \(R\in\mathbb Z_{\ge1}\).
This use of the whole determinant controls the entropy of the joint noise without a bound on any individual diagonal entry.

Take \(\sigma=1/(256K^3)\) and \(r=\lceil\log_2(256K^2)\rceil\).
Then \(2^r\sigma K\ge1\), \(\Theta(1)<2\) by geometric summation and \(\sqrt{2\pi e}<5\).
Hence
\[
 a_\sigma\ge\frac{\log(128K/5)}{2\log(512K^2)}\ge\frac14
\]
since \((128/5)^2>512\).
This proves (3).
If \(\log K\le C_1j\), then \(\log(256K^3)\le\log256+3C_1j\), giving the forward implication of (4).
Conversely \(\Theta(u)\to1\) as \(u\to\infty\), so (2) and advantage at least \(1/100\) imply \(\sigma K\le C_0\) for an absolute \(C_0\).
At \(\sigma\ge e^{-Cj}\) this gives \(\log K\le Cj+\log C_0\).

<a id="arithmetic"></a>
## The complete dyadic pair and the denominator test

For a monic reciprocal \(P\) of even degree \(d\) with constant term one, count every root with multiplicity and put
\[
 F_n(z)=\prod_{\beta:P(\beta)=0}(1-\beta^n z),\qquad
 j=2^k,\quad k\ge1,\qquad A=F_j,\quad B=F_{j/2}.
\]
Reciprocity and the endpoint coefficients give \(F_1=P\) and make each \(F_n\) monic reciprocal of degree \(d\).
Multiplying the two factors for each \(\beta\) gives the identity
\[
                   F_{2n}(z^2)=F_n(z)F_n(-z).                         \tag{8}
\]
On integral inputs the [power congruence in C911 v1, (3)](Yin_C_G0911_v1.md#digits) at \(p=2,\ a=j/2\) gives \(A\equiv B\bmod j\), also for lists with collisions.
For a reciprocal nontorsion unit minimum with degree preserved under every positive power, both polynomials are irreducible, with respective positive measures \(j\,m(P)\) and \(j\,m(P)/2\).
They are therefore coprime.
Here and below preservation of degree refers to the minimum of a powered root.

The observation starts from all \(d/2\) free rational coefficients of \(P\) in [C910 v16](Yin_C_G0910_v16.md#observations).
In fact the denominator information survives passage to \(Q\).
Allow rational coefficients for this algebraic calculation only.
If the exponent of a prime \(q\) in the least common coefficient denominator of \(P\) is \(s>0\), then
\[
                 \min_{u,v}v_q(Q_{uv})=-2js,\qquad v_q(q)=1.         \tag{9}
\]
Indeed the minimum coefficient valuation doubles at each step of (8).
After rescaling both factors to have integral coefficients at \(q\) with nonzero reductions, their product has nonzero reduction, even for \(q=2\).
Substitution of \(z^2\) leaves the minimum unchanged.
This is the dyadic case of the [full powered coefficient calculation](Yin_C_G0928_v2.md#denominator), applied one prime at a time.
For the multiplicative coefficient norm see also [the source check of Fab13b, Part I, v4, §§2.1–2.2.1, pp. 4–5](../audits/reviews/Yin_R_G1672_v1.md#sources-and-application-limits).
The minima for \(A^2,B^2\) are thus \(-2js,-js\), respectively, so their sum has minimum \(-2js\).
On the circle \(W(z)=z^{-d}(A(z)^2+B(z)^2)\).
The entries of \(Q\) contain all coefficients of \(A^2+B^2\) of indices \(1,\ldots,2d-1\).
The omitted two coefficients are both two, proving (9).

In particular the [rational input of C917 v174](Yin_C_G0917_v174.md#statement) with [one excluded place](Yin_C_G0917_v174.md#exception) gives minimum \(-6j\) there.
Neither powered filter with a genuine denominator induces the stated torus homomorphism, since changing one input representative by an integer exposes each coefficient.
A real Gaussian with the corresponding covariance can still be defined.
Equation (9) concerns the matrix itself and makes no claim that one scalar advantage identifies its denominator.

<a id="phases"></a>
## Using both parity classes

For each filter write \(C(z)=E_C(z^2)+zO_C(z^2)\).
Then (8) gives \(A(w)=E_B(w)^2-wO_B(w)^2\).
Grouping even and odd coordinates of the input to \(C(S)\) in this order gives the matrix of filters
\[
 \mathcal C(w)=
 \begin{pmatrix} E_C(w)&O_C(w)\\ wO_C(w)&E_C(w)\end{pmatrix}
\]
in the shift of the grouped sequence.
The first row computes the even outputs and the second the odd outputs.
In particular \(\det\mathcal B=A\).
For \(w=z^2\) on the circle, the two orthonormal columns \((1,\pm z)^{\mathsf T}/\sqrt2\) diagonalize both \(\mathcal A,\mathcal B\), with eigenvalues \(A(\pm z),B(\pm z)\).
Thus the covariance symbol
\[
 \mathcal W(w)=\mathcal B(w)\mathcal B(w)^*+\mathcal A(w)\mathcal A(w)^*
\]
has eigenvalues \(W(z),W(-z)\).
For \(0\le s,t<d/2\) and \(a,b\in\{0,1\}\), taking inner products of the complete shifted rows in (5) gives
\[
 Q_{2s+a,2t+b}=\int w^{s-t}\mathcal W_{ab}(w)\,d\nu(w).
\]
Indeed multiplication of the two filter rows by \(w^s,w^t\) implements their respective shifts, and the inputs in (5) cover every coefficient.
Diagonalization at each frequency alone does not justify treating the two parity classes as independent.
For example, if \(Q_{01}\ne0\) the Fourier coefficient of \(T\) at \(e_0+e_1\) differs from the product at \(e_0,e_1\) by a factor \(e^{-4\pi^2\sigma^2Q_{01}}\) for \(\sigma>0\).
Formula (1) averages over the later bits of both parities with their full joint density.

<a id="separation"></a>
## A strict gain over prediction from the current residual

At position \(t\), the current equation alone supplies
\[
 R_t=\left(m_t+\sum_{\ell<d} B_\ell D_{t+\ell}\right)\bmod 2
     = (2T_t-D_{d+t})\bmod 2 .
\]
Under the actual law the target bit is fair and independent of \(T\) by the conditional translations.
Thus observing just \(R_t/2\) gives the two equally likely translates by \(0,1/2\) of the scalar wrapped Gaussian with variance
\[
                 \sigma^2 Q_{tt}=\sigma^2(\|A\|_2^2+\|B\|_2^2),
\]
where the norms are Euclidean coefficient norms.
For a score \(f\) with \(|f|\le1\) measurable from the available data, the maximum advantage is at least \(\mathbb E[(-1)^{D_{d+t}}f]/2\), by taking the absolute conditional mean of the sign.
The score \(\cos(\pi R_t)\) therefore gives the elementary lower bound \(\tfrac12\exp(-2\pi^2\sigma^2Q_{tt})\).
Conversely the maximum using just \(R_t\) tends to zero if \(\sigma^2Q_{tt}\to\infty\), since the scalar density differs from one uniformly by at most \(2\sum_{n\ge1}e^{-2\pi^2\sigma^2Q_{tt}n^2}\).

For \(t\ge1\) the past gives \(T_{t-1}\) exactly by (7).
Use instead the score \(\cos(\pi R_t-2\pi T_{t-1})\).
Multiplying by the target sign gives \(\cos(2\pi(T_t-T_{t-1}))\), so that
\[
 a_{\sigma,t}\ \ge\ \tfrac12\exp\left(-2\pi^2\sigma^2
       \big(\|(1-z)A\|_2^2+\|(1-z)B\|_2^2\big)\right).                 \tag{10}
\]
This uses adjacent positions of opposite parity with their actual shared Gaussian inputs.

Take \(j\to\infty\) dyadic and \(d\) a multiple of \(6j\) with \((\log d)/j\to\infty\).
Use the [positive sign in C345 v682](Yin_C_G0345_v682.md#statement) with \(n=d\).
By its [cofactor and root calculation](Yin_C_G0345_v682.md#roots),
\[
 P(z)=z^d+1-\sum_{i=1}^{d-1}z^i,\qquad
 (1-z)P(z)=(2z^d+1)-z(z^d+2)
\]
is an irreducible Salem minimum with \(m(P)\to\log 2\).
The unique exterior conjugate has a singleton fiber under every power, so the extension of its powered field to the original field has degree one.
This verifies degree preservation independently of any assertion about substituting powers into the variable.

For every dyadic \(h\mid j\), repeated use of the two signs in (8) gives
\[
 (1-z)F_h(z)=(2z^{d/h}+1)^h-z(z^{d/h}+2)^h .                         \tag{11}
\]
Indeed when \(2h\mid j\), the exponent \(d/h\) is even, so multiplying the two numerators at \(z,-z\) gives the numerator for \(2h\) at \(z^2\).
The denominators multiply to \(1-z^2\).
The coefficient one-norm in (11) is at most \(2\cdot3^h\).
At \(\sigma=4^{-j}\), (10) tends to \(1/2\) uniformly for \(1\le t<d\), hence \(a_\sigma\to1/2\).
Yet differentiation of (11) at one gives \(F_j(1)=(3-d)3^{j-1}\).
Thus \(\|A\|_2\ge (d-3)3^{j-1}/\sqrt{d+1}\) and \(\sigma^2 Q_{tt}\to\infty\).
Every predictor restricted to \(R_t\) loses its advantage on these very pairs.
In particular \(Q_{01}\ne0\) eventually, since \(2\sigma^2(Q_{00}-Q_{01})\to0\) while \(\sigma^2Q_{00}\to\infty\).
The separation is attained by a single character of two adjacent residuals in (10).
It gives no separation from all integer combinations, and \(j\,m(P)\) is unbounded here.

<a id="torsion"></a>
## Failure of a bound using integrality and the two signs alone

Let \(N\) run over the separated odd squarefree products in [C917 v147, (7) and its estimate](Yin_C_G0917_v147.md#obstruction).
The [ratio convention there](Yin_C_G0917_v147.md#data) gives
\[
 t_N=\int\log^+|\Phi_N/\Phi_{2N}|\,d\nu\longrightarrow\infty
\]
by choosing the separation sufficiently large for each increasing number of primes.
For any dyadic \(j\to\infty\) take \(P=\Phi_{jN}\).
By the [primitive-root description and irreducibility](../audits/literature/Bel17/Yin_U001.md#bel17-u001), the original polynomial is monic reciprocal irreducible of degree \(d=(j/2)\varphi(N)\).
The \(j/2\)-th and \(j\)-th powers of its roots cover the primitive \(2N\)-th and \(N\)-th roots, respectively, each with multiplicity \(j/2\).
Indeed the odd component is permuted, and all primitive \(j\)-th roots map to \(-1\) and \(1\), respectively.
Thus \(B=\Phi_{2N}^{j/2}\), \(A=\Phi_N^{j/2}\) satisfy the pair hypotheses, (8) and the congruence modulo \(j\).
Since \(m(B)=0\), integrating the log maximum gives
\[
             \log K\ge m(B)+\int\log^+|A/B|\,d\nu=(j/2)t_N .
\]
By (2), \(\max_{\sigma\ge e^{-Cj}}a_\sigma\to0\) for every fixed \(C>0\).
The input is torsion and the powers lose degree as minima for \(j>2\).
This disproves recovery under the relaxed hypotheses even with the two signs available.

<a id="criterion"></a>
## The same-pair criterion and its negation

Fix \(0<M_0<(\log 2)/8\).
An admissible sequence here consists of monic reciprocal minima \(P_n\) of nontorsion algebraic units preserving degree under every positive power, with \(\mu_n=m(P_n)\to0^+\).
For all sufficiently large \(n\), choose the largest dyadic \(j_n\ge2\) with \(3j_n\mu_n/2\le M_0\).
Then \(M_0/3<j_n\mu_n\le 2M_0/3\), so \(j_n\to\infty\).
All quantities at \(n\) use the single pair \((F_{j_n},F_{j_n/2})\) of \(P_n\).
The [reduction in C911 v1](Yin_C_G0911_v1.md#digits) supplies such a sequence if the unrestricted gap fails.
It uses factor selection, degree descent and the nonreciprocal gap once the original positive measures are below both fixed cutoffs there.

For fixed \(C>0\) the proposed assertion is that every admissible sequence has infinitely many \(n\) with \(a_{e^{-Cj_n}}\ge1/100\).
By monotonicity this is equivalent to asking, at each of those indices, for the advantage at some \(\sigma\ge e^{-Cj_n}\).
Its exact negation is the existence of an admissible sequence and \(n_0\) with
\[
       \forall n\ge n_0,\qquad
       \max_{\sigma\ge e^{-Cj_n}}a_\sigma=a_{e^{-Cj_n}}<1/100 .         \tag{12}
\]
This negation requires no uniform margin below the threshold.
If the assertion asks for some absolute \(C\), its negation requires (12) for every \(C>0\), allowing the sequence to depend on \(C\).

In fact on any hypothetical admissible sequence,
\[
 m(A-B)\le\log K+\tfrac12\log 2,\qquad
                 \frac{m(A-B)}{j_n}\longrightarrow\infty .
\]
The first inequality follows pointwise from \(|A-B|\le\sqrt{2W}\) and coprimality ensures \(A-B\ne0\).
The second is exactly [C917 v111, (1)–(2)](Yin_C_G0917_v111.md#statement) for \(p=2\), with the specified bound on \((j_n+j_n/2)\mu_n\).
Thus (2) forces the maximum in (12) to tend to zero on that very sequence for every fixed \(C\).
A proof of the proposed positive advantage for every admissible sequence would therefore prove the uniform gap.
Conversely the gap leaves no admissible sequence.
The substantive missing step is to force the advantage from the small positive integral input and preservation of degree, or equivalently by (4) to force the corresponding subsequential upper bound on \(\log K\) with uniform constants.
The conditional decay does not construct an admissible sequence.
The two controls above decide neither alternative of the unrestricted problem.

<a id="sources"></a>
## Attribution and scope of the proof

The linked fixed arguments supply the mathematical inputs at their indicated steps.
Only Gaussian periodization and the centered maximum are taken from [C926 v5](Yin_C_G0926_v5.md#duality).
The determinant bound uses [C147 v84](Yin_C_G0147_v84.md#section) for the actual section of length \(d\).
The paired translation formula and the lower estimate (3) do not assume decodability of any auxiliary lattice or independence of the two parity classes.

For source attribution, the following passages were checked on 2026-12-15 UTC for the binary experiment and the entropy difference.
The argument above derives the needed identities and inequalities directly.

- [Gun11, arXiv:1002.0042v2, pp. 3–4, Corollary II.3 and Example II.4](https://arxiv.org/pdf/1002.0042v2#page=3) gives the equal-prior testing identity for half the \(L^1\) distance and the lower Jensen-Shannon bound.
  The two laws here have densities \(g_{\sigma,t},\tau_t g_{\sigma,t}\), so their total variation is \(2a_{\sigma,t}\).
- [MTB+22, arXiv:1805.11257v2, p. 12, Definition III.10 and Corollary III.11](https://arxiv.org/pdf/1805.11257v2#page=12) gives the upper bound by \(\log 2\) times total variation for two probability measures, used here in its elementary binary form.
- [LYLW19, arXiv:1411.0187v7, p. 7, (5)–(7) and (10)](https://arxiv.org/pdf/1411.0187v7#page=7) records the mod-lattice entropy formula, differences for nested lattices, their addition along a chain and comparison with unwrapped Gaussian entropy.
  After applying \(Q^{-1/2}\) to the real noise, our lattices are \(\Lambda'=Q^{-1/2}\mathbb Z^d\subset\Lambda=\tfrac12\Lambda'\).
  Relative to uniform measure on each quotient, the two log density integrals are \(I_\sigma,I_{2\sigma}\) by linear change of variables and scaling, in nats.
  No coding theorem or asymptotic error guarantee is used.

These references identify the standard comparisons at statement scope.
No source proof audit, assessment or resolution of [G0001](../tasks/Yin_T_G0001_v1.md#contract) is supplied here.

## Assessment history

### Decision dyadic-prediction

| Field | Value |
| --- | --- |
| date | 2026-12-15T05:38 |
| status | proved |
| reason | The maximum prediction advantage has the likelihood formula (1). The positive-noise bounds (2) and (3) give the equivalence at exponential precision in (4), with a change of the constant in the exponent. The required upper bound on the pair height remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C0932 v1 statement](#statement) | Lines 13–91, all pair hypotheses, normalizations, assertions (1)–(4), examples and conditional limits. |
| argument | [Experiment](#experiment) | Input lengths, distributions, fractional parts, true past, measurable maxima, translations and noise domains. |
| argument | [Common input](#argument) | Complete character lattice, (5)–(6), marginals, dependence, recurrence and uniformity for every block. |
| argument | [Likelihood](#likelihood) | Lift congruence (7), zero noise, triangular averaging, reference measure, optimum and monotonicity. |
| argument | [Information](#bits) | All entropy differences, posterior law, endpoint chord, squares and telescoping in (2). |
| argument | [Converse](#converse) | Both Gaussian estimates, determinant normalization, constants in (3), uniformity and both directions of (4). |
| argument | [Arithmetic](#arithmetic) | Full power lists, (8)–(9), all denominator primes, exceptional place and torus restriction. |
| argument | [Parity](#phases) | Both filter rows, determinant, eigenvectors, finite covariance and dependence test. |
| argument | [Separation](#separation) | Scalar optimum in the large-variance limit, (10)–(11), degree preservation and both limits at the specified scale. |
| argument | [Torsion](#torsion) | Separated products, multiplicities, integrality, height lower bound and uniform loss of advantage. |
| argument | [Criterion](#criterion) | Descent, dyadic endpoints, divergence on the same pair, (12), order of quantifiers and lack of an existence conclusion. |
| dependency | [Total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1 §1, pp. 1–2, circle probability, integrability at zeros and the unnormalized root formula. |
| dependency | [Gaussian conventions](Yin_C_G0926_v5.md#gaussians) | Real span, dual, translate and scale in the exponential. |
| dependency | [Gaussian periodization](Yin_C_G0926_v5.md#duality) | Unfolding, convergence, positive Fourier coefficients and centered maximum only. |
| dependency | [Prediction determinant](Yin_C_G0147_v77.md#determinant) | Size, index order and weighted norm for the full Toeplitz section. |
| dependency | [Folded energy](Yin_C_G0147_v84.md#energy) | Real reciprocal pair, resultant, normalization and (1) with multiplicities. |
| dependency | [Finite compression](Yin_C_G0147_v84.md#section) | Lower residual bound and determinant inequality inside the proof of (2) at size d. |
| dependency | [Power congruence and descent](Yin_C_G0911_v1.md#digits) | Full-list (3) at prime two and reduction to reciprocal unit minima preserving every power degree. |
| dependency | [Norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit preservation and the positive log measure at the new endpoint. |
| dependency | [Primary theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, algebraic integer endpoint below the plastic number. |
| dependency | [Kronecker theorem](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integer polynomials with nonzero constant term and all roots in the closed disk, applied to the Salem cofactor and positivity for nontorsion units. |
| dependency | [Observation rank](Yin_C_G0910_v16.md#observations) | Rational perturbation space and combined rank at the original degree only. |
| dependency | [Powered coefficients](Yin_C_G0928_v2.md#denominator) | Local multiplicativity and full-list norm at one prime at a time, without tensor estimates. |
| dependency | [Rational control](Yin_C_G0917_v174.md#statement) | Existence and exact denominator of the monic reciprocal input only. |
| dependency | [Rational mesh](Yin_C_G0917_v174.md#mesh) | Equation (3), valuation of the correction and triangular basis. |
| dependency | [Exceptional place](Yin_C_G0917_v174.md#exception) | Which prime is excluded and what clearing the denominator costs. |
| dependency | [Salem family](Yin_C_G0345_v682.md#statement) | Positive sign, n divisible by six, exterior root, cofactor and limiting measure. |
| dependency | [Salem roots](Yin_C_G0345_v682.md#roots) | Winding, simplicity, reciprocal pair, cyclotomic exclusions and limit at two. |
| dependency | [Ratio convention](Yin_C_G0917_v147.md#data) | Order of numerator and denominator and positive logarithmic integral. |
| dependency | [Separated cyclotomic products](Yin_C_G0917_v147.md#obstruction) | Equation (7), separation, truncation, moment bound and diagonal choice. |
| dependency | [Cyclotomic polynomials](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Bell 2017, pp. 3 and 6–7, primitive roots, degree, integrality, divisor factorization and irreducibility. |
| dependency | [Prime-power divergence](Yin_C_G0917_v111.md#statement) | First limit of (2) under (1) at fixed prime two, without corrections. |
| support | [Sources](#sources) | Gun11 v2 pp. 3–4, MTB+22 v2 pp. 2 and 12, LYLW19 v7 p. 7, precise conventions and attribution only. |
| support | [Congruence attribution](Yin_C_G0345_v206.md#congruence) | Mazur and Petrenko, Theorem 1.1(ii), printed p. 184, for the integral companion matrix at two. The proof uses the project argument in C911 v1. |
| support | [Gauss norm attribution](../audits/reviews/Yin_R_G1672_v1.md#sources-and-application-limits) | Fab13b Part I v4, §§2.1–2.2.1, pp. 4–5, coefficient maximum and unit disk. |
| support | [Height comparison](Yin_C_G0147_v199.md#height) | Definition (1) only, for the actual uncorrected pair. |
| support | [Other height criterion](Yin_C_G0147_v206.md#alternative) | Comparison of quantifiers for arbitrary signed combinations only. |
| review | [R1800](../audits/reviews/Yin_R_G1800_v1.md#finding) | Independent whole proof at the stated noise levels and ranges, including both examples and the conditional limits. The statement heading was disambiguated after review. |

## Current assessment

[Selected decision](#decision-dyadic-prediction)
