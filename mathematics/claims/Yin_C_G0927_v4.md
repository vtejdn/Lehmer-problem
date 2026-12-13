---
author: Yin
---

# Coherence of phase corrections on prime-power torsion fibers

<a id="statement"></a>
## A bound on the number of inputs with one output class

Fix an algebraic unit \(\alpha\) of degree \(d\) such that \(\deg(\alpha^a)=d\) for every positive integer \(a\).
Write \(P_a\) for the monic minimal polynomial of \(\alpha^a\) and assume \(\mu=m(P_1)>0\) in the [total logarithmic normalization](../tasks/Yin_T_G0002_v1.md#contract).
Let \(A\) be a nonempty finite set of positive integers and let \(b\ge1\) be an integer outside \(A\).
Put
\[
 F=\prod_{a\in A}P_a,\qquad H=(X-1)F,\qquad D=\deg H,\qquad
 Q=HP_b,\qquad Q_0=FP_b,\qquad \sigma=m(F)=\mu\sum_{a\in A}a .
\]
This includes the [powers used for the distortion estimate](Yin_C_G0927_v2.md#statement).
The counting bound below needs no small upper bound on \(\mu\).

Use \(\mathbb T=\mathbb R/\mathbb Z\), \(e(u)=\exp(2\pi iu)\), and let \(\|u\|_{\mathbb T}\) be the distance to the nearest integer.
On bilateral circle sequences write \((Sx)_j=x_{j+1}\) and use the [recurrence groups](Yin_C_G0927_v1.md#torus) \(X_P=\ker P(S)\), with \(X_P[m]=\ker(m:X_P\to X_P)\).
For the polynomials above the initial \(\deg P\) coordinates are free and identify the shift with an integral unimodular matrix.
For \(y\in X_{P_b}\) and \(x\in X_H\) define the cost
\[
                   E_N(y,x)=\frac1N\sum_{j=0}^{N-1}
                                           \|y_j+x_j\|_{\mathbb T}^2 .
\]

Fix a prime \(p\), real \(A_0>0\) and \(\delta>0\).
There are finite \(K,N_0\) depending only on \(\alpha,A,b,p,A_0,\delta\) such that for every \(N\ge N_0\), every integer \(s\ge0\) with \(p^s\le N^{A_0}\), and every \(u\in X_{P_b},v\in X_H\),
\[
 \boxed{\#\left\{y\in X_{P_b}:
  \ p^sy=u,\quad
  \exists x\in X_H\ \text{with}\ p^sx=v,\quad
  |E_N(y,x)-1/12|\ge\delta\right\}\le K.}                          \tag{F}
\]
Both conditions after the existential quantifier concern the same \(x\).
The source fiber has exactly \(p^{sd}\) elements.
The choices of \(x\) may vary arbitrarily with all observations.

The [consequences for selection rules](#selection) include nonlinear maps that respect reductions to lower precision.
In the [integer minimization](#gram), the different output classes can be read in a finite Gram quotient.
For the [two iterated limits](#limits) we give the input and correction grids separately.
The [dyadic examples](#examples) exhibit exact cancellation through a finite precision.

**Provenance.**
Yin's research delegate developed this candidate argument on 2026-12-12 UTC.
The [affine exclusion](Yin_C_G0927_v2.md#affine) treats subexponential families of prescribed affine torus maps.
Here we compare two possibly nonlinear choices on the same fiber and test how much information about the input is retained by \(p^s x\).
The argument uses the [fixed-input spanning bound](Yin_C_G0927_v2.md#span) and, for the conclusions about exact optimizers, the [simultaneous correction](Yin_C_G0927_v3.md#correction).

<a id="orders"></a>
## Orders under differences of shifts

All roots of \(Q\) are simple and their positive \(r\)-th powers remain distinct for every \(r\).
Indeed the full lists of powers in each \(P_a\) have degree \(d\) by hypothesis, and across the factors the measures of the resulting minima are the distinct numbers \(ar\mu,br\mu,0\), with \(a\in A\).
No root of \(Q_0\) is a root of unity.

Take \(L\ge1\) such that \(B=S^L\) is congruent to the identity modulo \(p^2\) in the initial coordinates on \(X_Q,X_{Q_0},X_{P_b}\).
This is possible by finiteness of the three invertible matrix groups over \(\mathbb Z/p^2\mathbb Z\).
For a point \(z\in X_Q\), let \(w=(B-I)z\).
Since \(X-1\) divides \(X^L-1\), we have \(w\in X_{Q_0}\).
When \(w\) has order \(p^t\) write \(t=t(z)\), including \(t=0\) for \(w=0\).
The point \(z\) may have a constant component of infinite order.

Assume \(w\) has order \(p^t\).
For every positive integer \(m\),
\[
       (B^m-I)z=\sum_{i=0}^{m-1}B^i w=p^{v_p(m)} U_m w,             \tag{1}
\]
where \(U_m\) acts by an invertible matrix over \(\mathbb Z_p\) on the \(p\)-primary torsion of \(X_{Q_0}\).
Indeed in its initial coordinates
\[
 \frac1m\sum_{i=0}^{m-1}B^i
   =I+\sum_{j=1}^{m-1}\frac{\binom{m-1}{j}}{j+1}(B-I)^j
      \equiv I\pmod p .
\]
The \(j\)-th summand has entries of valuation at least \(2j-v_p(j+1)\ge1\), also for \(p=2\).
Multiply by the unit \(m/p^{v_p(m)}\) to obtain \(U_m\), acting by reduction at the order of \(w\).
In particular \((B^m-I)z\) has order \(p^{\max(0,t-v_p(m))}\), and \(Lp^t\) is a period of \(z\).

For a nonsingular integral square matrix \(T\), its action on a point of order \(p^r\) gives order at least \(p^{r-v_p(\det T)}\) by the adjugate identity.
Define
\[
  \kappa_0=v_p\big(\det((B-I)|_{X_{Q_0}})\big),\qquad
  \kappa_b=v_p\big(\det((H(S)(B-I))|_{X_{P_b}})\big),
\]
where determinants refer to the real matrices on initial coordinates.
Both are nonzero before taking valuations, by the root conditions and \(H(\alpha^b)\ne0\).
Thus if \(z'=(B^m-I)z\), then
\[
           t-v_p(m)-\kappa_0\le t(z')\le\max(0,t-v_p(m)).         \tag{2}
\]
If instead \(z=y+x\) with \(y\in X_{P_b}[p^s]\) of exact order \(p^r\) and \(x\in X_H[p^s]\), we have
\[
                           r-\kappa_b\le t(z)\le s .              \tag{3}
\]
For the lower bound apply \(H(S)\) to \(w\).
The result is \(H(S)(B-I)y\) since \(H(S)x=0\), and its order divides that of \(w\).

<a id="separation"></a>
## Exponential sums for windows of polynomially bounded modulus

For every fixed \(A_0>0\) we claim, with the sum starting at zero,
\[
 \frac1N\sum_{j<N}e(z_j)\longrightarrow0
 \quad\text{as }N,t(z)\to\infty,\qquad p^{t(z)}\le N^{A_0}.         \tag{G}
\]
This means convergence uniformly over all \(z\in X_Q\) with the indicated order of \((B-I)z\).
For each tolerance there are lower thresholds on \(N,t(z)\) depending on the fixed data and the tolerance.
The same is true with \(e(\ell z_j)\) for any fixed positive integer \(\ell\), since \(t(\ell z)=\max(0,t(z)-v_p(\ell))\).

For comparison, László Mérai and Igor E. Shparlinski, [*Distribution of recursive matrix pseudorandom number generator modulo prime powers*, arXiv:2302.03964v1, Theorem 1.1, pp. 3–4](https://arxiv.org/pdf/2302.03964v1#page=3), assume no multiple root modulo \(p\) and a proper pair of vectors.
Subham Bhakta and Igor E. Shparlinski, [*On quantum ergodicity for higher-dimensional cat maps modulo prime powers*, §1.2 and §3.2, Lemma 3.3](https://doi.org/10.1112/blms.70300), work with a split prime and distinct eigenvalues modulo \(p\).
These comparisons concern the stated hypotheses and exponential sums.
Here modulo \(p\) even two different factors can coincide, and \(Q\) also has the root \(1\).
We prove the convergence directly without a quantitative exponential-sum theorem.

<a id="period"></a>
### A window containing many periods

Write \(t=t(z)\) and first suppose \(p^t\le\sqrt N\).
Take \(h=\lceil t/2\rceil\) and \(w'=(B^{p^h}-I)z\).
By (1) the order of \(w'\) is \(p^{t-h}\).
Since \(B^{p^h}-I=(\sum_{i<p^h}B^i)(B-I)\) is divisible by \(p^h\) on \(X_{Q_0}\), it kills \(w'\).
Consequently
\[
               z_{j+iLp^h}=z_j+i w'_j\quad(i\ge0)
\]
on the circle.
In an average over the period \(Lp^t\), average also over these translations with \(0\le i<p^{t-h}\).
Their geometric sum cancels unless \(w'_j=0\).
The modulus of the period average is bounded by the proportion of zeros of \(w'\) in the period.

To control that proportion let \(m_Q=\deg Q\) and \(v_j=X^j\bmod Q\) in the power basis.
By [the spanning calculation for \(Q\)](Yin_C_G0927_v2.md#span), any set of more than \(K_Q\) distinct nonnegative indices gives columns spanning \(\mathbb Q^{m_Q}\).
That argument uses only the distinctness of the powered roots and unimodularity proved above.
It uses the auxiliary prime three for every \(p\), adapting the zero-count method of A. J. van der Poorten and H. P. Schlickewei, [PS91, Lemma 1, pp. 217–218](../audits/literature/PS91/Yin_U001.md#ps91-u001).

Fix an integer \(W>K_Q\).
Among the nonsingular \(m_Q\)-column submatrices of \([v_0,\ldots,v_{W-1}]\) let \(a_W\) be the largest \(p\)-adic valuation of a determinant.
More than \(K_Q\) zeros in a window of length \(W\) would annihilate the shifted initial row of \(w'\) against such a submatrix.
The adjugate would give \(t-h\le a_W\), because shifting preserves its order and \(w'\in X_{Q_0}\subset X_Q\).
Once \(t-h>a_W\), every length-\(W\) window has at most \(K_Q\) zeros.
Averaging these windows over all starting positions modulo the period gives a zero fraction at most \(K_Q/W\).
The difference between the length-\(N\) average and the period average has modulus at most \(2Lp^t/N\le2L/\sqrt N\).
First choose \(W\) large and then take \(t,N\) large.
This proves (G) in this range with no uniform bound on \(a_W\) as \(Q\) varies.

<a id="differences"></a>
### Windows shorter than the period

Use induction for the upper exponents \(1/2+j/8\), \(j=0,1,\ldots\), which cover any fixed \(A_0\).
Suppose (G) holds with exponent \(a-1/8\), where \(a\ge5/8\).
It remains to consider \(\tfrac12\log_p N<t\le a\log_p N\).
Set \(h=\lfloor(\log_p N)/4\rfloor\) and \(D_N=Lp^h\).
For a fixed integer \(R\ge2\) average \(e(z_j)\) over the shifts \(iD_N\), \(0\le i<R\).
This changes the original average by at most \(2RD_N/N\).
Cauchy–Schwarz bounds the squared modulus of the shifted average by
\[
 \frac1R+\frac{2}{R^2}\sum_{0\le i<i'<R}
       \left|\frac1N\sum_{j<N}e(z_{j+i'D_N}-z_{j+iD_N})\right|.
\]
This is the shifted-average proof of the van der Corput inequality, adapted to the growing stride \(D_N\).
See Terence Tao, [*The van der Corput trick, and equidistribution on nilmanifolds*, Lemma 1, (3) and its proof, 14 June 2008](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/).

Each difference is a shift of \(z'=(B^{(i'-i)p^h}-I)z\).
Writing \(T=\log_p N\), (2) yields
\[
        T/4-\log_p R-\kappa_0<t(z')\le (a-1/4)T+1
                                              \le (a-1/8)T
\]
for \(T\ge8\), with the upper estimate using \(t> T/2\).
Shifting does not change this order.
For fixed \(R\) the induction hypothesis applies uniformly to all these differences, and \(2RD_N/N\to0\).
The limiting upper bound on the squared modulus is at most \(1/R\).
Letting \(R\) increase proves (G).

<a id="count"></a>
## Separation of successful inputs in a fiber

It suffices to take \(0<\delta\le1/6\) in (F), since \(0\le E_N\le1/4\).
Take \(m=\lceil 2/(\pi^2\delta)\rceil\).
The [squared-distance series](Yin_C_G0927_v2.md#distortion) has coefficients \((-1)^\ell/(\pi^2\ell^2)\) at \(\cos(2\pi\ell z)\) and constant \(1/12\).
Its tail beyond \(m\) has norm at most \(1/(\pi^2m)\le\delta/2\).
The sum of absolute coefficients at all positive harmonics is \(1/6\).
Hence every successful pair in (F) has some \(1\le\ell\le m\) and a sign \(\varepsilon\) with
\[
           \varepsilon\Re\frac1N\sum_{j<N}e(\ell(y_j+x_j))
                                      \ge \lambda,\qquad \lambda=3\delta .
\]

For each successful input choose one witness, one harmonic and one sign.
Group the chosen pairs by the latter two values.
Within a group use the unit vectors
\[
                V(y)=N^{-1/2}\big(e(\ell(y_j+x_j))\big)_{j<N}
\]
in \(\mathbb C^N\).
Their real inner products with the constant vector of entries \(\varepsilon/\sqrt N\) are at least \(\lambda\).
For two pairs, \(y-y'\) and \(x-x'\) are killed by \(p^s\).
If \(y-y'\) has order \(p^r\), then (3) gives
\[
       r-\kappa_b\le t\big((y-y')+(x-x')\big)\le s .
\]
By (G) choose integers \(R_0\ge0,N_0\ge1\) so that for \(r>R_0\) and \(N\ge N_0\) the modulus of the inner product of the two vectors is at most \(\lambda^2/2\).
This choice works simultaneously for the finitely many harmonics and all \(s\) with \(p^s\le N^{A_0}\).

Take one representative in the group from each occupied coset of \(X_{P_b}[p^{R_0}]\).
If there are \(q>0\) representatives, their sum has squared norm at least \(q^2\lambda^2\) by projection on the constant vector and at most \(q+q(q-1)\lambda^2/2\) by pairwise separation.
Thus \(q\le2/\lambda^2\).
There are at most \(p^{dR_0}\) inputs in each coset.
This proves (F) with
\[
                      K=2m\left\lceil2/\lambda^2\right\rceil p^{dR_0}.
\]
The bound does not count the number of possible witnesses for a single input.

<a id="selection"></a>
## What a nonlinear selection must distinguish

For any given \(u\), allowing a list of \(B_0\) possible values of \(p^sx\) in (F) permits at most \(K B_0\) successful inputs.
The list may depend on \(u,N,s\).
Under Haar measure on \(X_{P_b}\), conditional on \(p^sY=u\) the \(p^{sd}\) inputs are uniform, by the free initial coordinates.
The same is true on a uniform grid \(X_{P_b}[p^r]\) for \(r\ge s\) and \(u\) in its image.
Indeed, above each initial coordinate \(u_i\) the choices \((\widetilde u_i+j)/p^s\) modulo one, \(0\le j<p^s\), have equal weights by translation, independently over the initial coordinates.
Thus any measurable selection from these lists satisfies
\[
          \Pr\{|E_N(Y,x)-1/12|\ge\delta\}\le K B_0 p^{-sd}.        \tag{4}
\]
If \(s=s(N)\to\infty\), \(p^s\le N^{A_0}\) and \(B_0=o(p^{sd})\), the cost tends to \(1/12\) in probability and in mean, by boundedness.
In particular the bound allows arbitrary nonlinear dependence on the higher digits whenever \(p^s x\) depends only on \(p^sY\).
On a grid of denominator \(p^r\), this property holds if the input numerators modulo \(p^{r-s}\) determine the output numerators modulo \(p^{r-s}\) in the initial coordinates.
Integral polynomial maps on those numerators have this property regardless of their degrees.
A family respecting reduction at every precision encounters (4) even for arbitrarily large \(r=r(N)\to\infty\), by taking \(s=\min\{r,\lfloor\log_p N\rfloor\}\).

For the [small-measure powers](Yin_C_G0927_v3.md#statement), every exact minimizer achieves a saving of at least \(c_*\sigma\) by [the simultaneous correction (A)](Yin_C_G0927_v3.md#correction).
Consequently for \(N\ge N_0\) and \(p^s\le N^{A_0}\), on every source fiber every selection of minimizers uses at least \(p^{sd}/K\) distinct values of \(p^sx\), taking \(\delta=c_*\sigma\).
For fixed consecutive powers \(A=\{1,\ldots,k\}\), \(k\ge2\), this conclusion also holds at any \(\mu>0\) with an input-dependent positive saving.
Indeed the same proof uses a dissociated set of density at least \(\eta=c_0\min(1,\sigma)\) by the [general density bound](Yin_C_G0927_v1.md#density).
Taking \(t=\min\{1/2,(\eta/4)^{1/(2k)}\}\) in that Riesz product gives saving at least \(\eta t/(8\pi^2)\) for every \(y,N\).

<a id="gram"></a>
## Classes in the integer minimization

For \(N>D\), let \(T=T_H\) consist of the \(N-D\) coefficient rows of the shifts of \(H\) fitting in the window, in ascending order, and put \(G=TT^t\).
Here \(t\) as a superscript denotes transpose.
Given a real representative \(\widetilde y\) of the observations, the [integer minimization formula](Yin_C_G0927_v2.md#lifting) uses
\[
        z=T^tG^{-1}(T\widetilde y+n),\qquad n\in\mathbb Z^{N-D}.
\]
Its corresponding correction is \(x=z-\widetilde y\bmod1\) on the window, extended by the recurrence.
The unit end coefficients make this extension unique.
Every minimizing \(n\) gives a minimizing correction, and every minimizing correction is obtained this way.
Indeed for the latter choose centered representatives \(z\) of the residual, so \(T(z-\widetilde y)\) is integral.
If \(z\) were not the least-norm real solution for that integer vector, the least-norm solution would produce a strictly smaller circle cost.

On the fiber \(p^sy=u\), choose one real representative \(\widetilde u\) for the window and form the class
\[
      a(y,n)=T(p^s\widetilde y-\widetilde u)+p^sn
                       \pmod{G\mathbb Z^{N-D}}.                    \tag{5}
\]
The vector is integral since \(p^s\widetilde y-\widetilde u\in\mathbb Z^N\).
Changing \(\widetilde y\) by \(m\in\mathbb Z^N\) and \(n\) by \(-Tm\) preserves the vector, and changing \(\widetilde u\) translates every class by the same amount.
For two choices on the fiber,
\[
                     p^s(z-z')=T^tG^{-1}(a-a')
\]
with the actual representatives in (5).
Equality of \(p^sx,p^sx'\) on the torus is equivalent to integrality of this difference, because the scaled inputs agree modulo one and the window determines the correction.
The last \(N-D\) columns of \(T\) form a triangular integer matrix with diagonal one.
It follows that \(T^tv\) is integral exactly when \(v\) is integral.
Thus the two output values agree exactly when the classes in (5) agree.
The lower bound \(p^{sd}/K\) therefore applies to the number of distinct classes used by any choice of minimizing integer vectors under the preceding positive-saving hypotheses.

<a id="limits"></a>
## The order of the two limits

For the fixed consecutive powers just considered and any \(b\notin A\), let
\[
 D_{N,r}=\frac1{p^{rd}}\sum_{y\in X_{P_b}[p^r]}
                      \min_{x\in X_H[p^r]} E_N(y,x),\qquad
 \Delta=\lim_{N\to\infty}\mathbb E_{Y\ {\rm Haar}}\min_{x\in X_H} E_N(Y,x).
\]
The continuous limit exists by [superadditivity](Yin_C_G0927_v2.md#distortion), which uses only stationarity and compactness.
Then
\[
 \boxed{\lim_{r\to\infty}\lim_{N\to\infty}D_{N,r}=\frac1{12},
       \qquad
       \lim_{N\to\infty}\lim_{r\to\infty}D_{N,r}=\Delta<\frac1{12}.}
\]
For fixed \(r\) there is a common period on the two finite grids since both shifts are permutations, so all finitely many long averages and their minima converge.
Use (F) with \(s=r\), \(u=v=0\) and \(A_0=1\) for sufficiently large \(N\).
For each fixed \(\delta>0\), the fraction of inputs whose minimum differs from \(1/12\) by at least \(\delta\) is at most \(Kp^{-rd}\), with \(K\) independent of \(r\).
Thus the first iterated limit follows by boundedness.
The same conclusion holds along any \(r=r(N)\to\infty\) with \(p^r\le N^{A_0}\) for a fixed \(A_0\).
For fixed \(N\) the cost is uniformly continuous on the product of the initial coordinate tori \(\mathbb T^d\times\mathbb T^D\).
The correction grids approximate the continuous minimum uniformly, and averaging over the source grids converges to the Haar integral by Riemann sums.
This proves the second limit, with strictness from the [pointwise saving](#selection).
In the small-measure setting the latter limit is at most \(1/12-c_*\sigma\).

<a id="dyadic"></a>
## Common dyadic torsion from several powers

Take \(k=2^l\) with \(l\ge1\), \(A=\{1,\ldots,k\}\), \(b=k^3\), and \(\beta=\alpha^b\).
For \(U=F\) or \(H\), one has the exact criterion
\[
 X_{P_b}[2^s]\subset X_U
       \quad\Longleftrightarrow\quad U(\beta)\in2^s\mathbb Z[\beta]. \tag{6}
\]
Indeed the zeroth observation of \(U(S)y\) pairs the initial coordinates with the coefficient vector of \(U\bmod P_b\).
It vanishes for all inputs of denominator \(2^s\) exactly when all these coefficients are divisible by \(2^s\).
Shifting the inputs gives the other observations, and the power basis identifies coefficient divisibility with the displayed order condition.

For \(0\le j\le l\), telescoping the [power congruence, (3)](Yin_C_G0911_v1.md#digits) from level \(j\) to \(3l\) gives \(P_{2^j}\equiv P_b\bmod 2^{j+1}\).
All full power polynomials are minima here by degree preservation.
Multiplying the evaluations at \(\beta\) in the same order gives
\[
                 F(\beta)\in2^{(l+1)(l+2)/2}\mathbb Z[\beta].
\]
This retains the individual congruences used in the [cross-resultant comparison](Yin_C_G0147_v121.md#square) before taking norms.
Hence throughout those precisions the correction \(x=-y\) is available even in \(X_F[2^s]\).
The largest possible \(s\) in (6) is finite for each input because \(U(\beta)\ne0\).
It need not equal the displayed lower bound.

<a id="examples"></a>
## Exact controls in degrees two and four

Use \(k=2,\ b=8\) in both examples, independently of the size of \(\mu\).
These choices test (6) and the fixed-input limits outside the small-measure window.
The following power-basis calculations give the certificates directly.

<a id="quadratic"></a>
### A quadratic unit

Let \(\alpha>1\) be the larger root of \(P_1=X^2-3X+1\), irreducible since its discriminant is five.
The conjugates of every power are distinct by their moduli, so every power has degree two.
The trace recursion \(u\mapsto u^2-2\) gives successively \(7,47,2207\).
Thus \(P_2=X^2-7X+1\), \(P_8=X^2-2207X+1\), and
\[
    P_1(\beta)=2204\beta,\qquad P_2(\beta)=2200\beta,\qquad
    H(\beta)=2204\cdot2200\,\beta^2(\beta-1).
\]
Since \(2204=4\cdot551\) and \(2200=8\cdot275\), their product has valuation five.
The element \(\beta\) is a unit of \(\mathbb Z[\beta]\), and \(\beta-1\) has coefficients \((-1,1)\) in the power basis.
Therefore the largest common exponent in (6) is five for both polynomials.

<a id="quartic"></a>
### A Salem unit and the first failed precision

Take the exterior root of the [quartic Salem minimum](Yin_C_G0901_v208.md#example)
\[
                     P_1=X^4-X^3-X^2-X+1 .
\]
Dividing by \(X^2\) gives the trace equation \(u^2-u-3=0\) for \(u=X+X^{-1}\).
One trace is above two and the other lies in \((-2,2)\).
The quadratic extension over the trace field has degree two since \(u^2-4\) is negative at the second real place, so the quartic is irreducible.
The exterior root is the unique conjugate of largest modulus.
Any degree drop for a positive power would repeat every conjugate of that power in the full list, contradicting uniqueness of the largest modulus.

For the reciprocal quartic \(X^4+aX^3+cX^2+aX+1\), multiplying the values at \(X,-X\) and reading a polynomial in \(X^2\) changes the pair to \((2c-a^2,c^2+2-2a^2)\).
Thus the successive pairs are
\[
             (-1,-1),\quad(-3,1),\quad(-7,-15),\quad(-79,129).
\]
Subtracting \(P_8\) at \(\beta\) gives
\[
           P_1(\beta)=78\beta-130\beta^2+78\beta^3,\qquad
           P_2(\beta)=76\beta-128\beta^2+76\beta^3 .
\]
Modulo two the polynomial \(P_8\) is \(X^4+X^3+X^2+X+1\).
It has neither a linear factor nor the irreducible quadratic \(X^2+X+1\), since a root of that quadratic has order three whereas the quartic roots have order five.
Thus the residue ring is the field of sixteen elements.
The reductions of \(P_1(\beta)/2,\ P_2(\beta)/4,\ \beta-1\) are respectively \(\beta+\beta^2+\beta^3,\ \beta+\beta^3,\ \beta+1\) in that field, all nonzero.
Consequently \(F(\beta)/8\) and \(H(\beta)/8\) are units modulo two and the largest common exponent in (6) is three.

For denominator sixteen, the four initial numerators modulo two form a vector in \(\mathbb F_2^4\).
The input has exact order sixteen precisely for a nonzero vector.
The sequence \(H(S)y\) takes values in \(\{0,1/2\}\).
Identify these values with the bits \(0,1\), respectively.
The first four bits are an invertible linear function of that parity vector, since the four observation rows correspond modulo two to \(\beta^j H(\beta)/8\), \(0\le j<4\), a basis of the residue field.
The recurrence modulo two says that every five consecutive bits sum to zero.
Successive equations give period dividing five, and the fifth bit is determined by the first four.
The fifteen nonzero input classes therefore give all nonzero even-weight words of length five exactly once.
There are \(\binom52=10\) of weight two and \(\binom54=5\) of weight four.
Every such defect prevents exact cancellation by any \(x\in X_H\) on the whole orbit, since \(H(S)(y+x)=H(S)y\).

<a id="scope"></a>
## Dependence on the input

The spanning determinants, periods modulo \(p^2\), valuation losses and thresholds in (G) depend on the fixed recurrence.
For the optimizer consequence the saving \(\delta\) is also chosen at that fixed input.
The bounds do not assert that the [finite test window](Yin_C_G0927_v3.md#grids) for a varying input has crossed these thresholds.
The argument leaves open selections distinguishing sufficiently many output classes, including rules with no coherence across precisions.
It supplies no uniform positive lower bound for the [unrestricted measure problem](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision fixed-input-lifting

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:35 |
| status | proved |
| reason | Period averaging and repeated differencing separate all sufficiently high orders at the fixed input. This bounds the number of inputs sharing one scaled correction, and gives the two limits and the stated restriction on minimizing lifts. Thresholds depend on the input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed-input bounds](#statement) | All stated counting, selection and grid assertions at their individual ranges. |
| argument | [Orders](#orders) | Matrix factorization including residue characteristic two. |
| argument | [Separation](#separation) | Uniform meaning at fixed data and preservation of harmonics. |
| argument | [Periods](#period) | Complete-period cancellation, zeros and the short-period range. |
| argument | [Differences](#differences) | Reduction of the exponent bound with bounded loss in the fixed data. |
| argument | [Count](#count) | Fourier tail and separation for one output. |
| argument | [Selections](#selection) | Simultaneous lists, positive savings and exact minimizers. |
| argument | [Gram quotient](#gram) | Exact congruence classes of lifts and the number required on a fiber. |
| argument | [Two limits](#limits) | Grid restriction, continuous limit and order of limits. |
| argument | [Shared torsion](#dyadic) | Integral power congruences and the obstruction at fixed precision. |
| argument | [Examples](#examples) | The quadratic and quartic verifications, including exact orders and parity classes. |
| argument | [Scope](#scope) | No uniform threshold in the varying-input comparison. |
| dependency | [Spanning](Yin_C_G0927_v2.md#span) | Fixed-window observation matrices for the recurrence with distinct roots. |
| dependency | [Integer lifts](Yin_C_G0927_v2.md#lifting) | Projection lattice and minimizers. |
| dependency | [Simultaneous correction](Yin_C_G0927_v3.md#correction) | A fixed positive saving on every window of each eligible input. |
| dependency | [Congruence](Yin_C_G0911_v1.md#digits) | Depth at the dyadic powers. |
| review | [Independent finding](../audits/reviews/Yin_R_G1519_v1.md#finding) | Whole proof, both limits, all reductions and exact example calculations. |

## Current assessment

[Selected decision](#decision-fixed-input-lifting)
